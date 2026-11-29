"""Run declared mechanical TW/QV/CAP comparisons on a collected real-vote dataset."""
import argparse
import csv
import hashlib
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'research/chapter4/mechanisms/quadratic_voting'))
sys.path.insert(0, str(ROOT / 'research/chapter4/mechanisms/vote_escrow_capping'))
from qv_mechanism import radical_sign, root_display
from policies import CappingWeightPolicy
from collect_dao_live import write_csv, write_json
from dao_report import render_report


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--data', required=True, type=Path)
    ap.add_argument('--cap-vp', default='100000')
    args = ap.parse_args()
    cap = Decimal(args.cap_vp)
    if not cap.is_finite() or cap <= 0:
        raise ValueError('cap-vp must be finite and positive')
    data = args.data.resolve()
    manifest = json.loads((data / 'MANIFEST.json').read_text(encoding='utf-8'))
    if manifest.get('status') != 'COLLECTED':
        raise ValueError('The collector has not completed')
    proposals = json.loads((data / 'proposals.json').read_text(encoding='utf-8'))
    votes = json.loads((data / 'votes.json').read_text(encoding='utf-8'))
    cutoff = int(datetime.fromisoformat(manifest['config']['cutoff_utc']).timestamp())
    by_proposal = defaultdict(list)
    for v in votes:
        by_proposal[v['proposal']['id']].append(v)
    cap_policy = CappingWeightPolicy(cap)
    results, audit = [], []
    for p in proposals:
        vs = by_proposal[p['id']]
        choices = [str(x).strip().casefold() for x in p['choices']]
        reasons = []
        if (p['type'] not in ('single-choice', 'basic') or len(choices) != len(set(choices))
                or set(choices) not in ({'yes', 'no'}, {'yes', 'no', 'abstain'})):
            reasons.append('REQUIRES_YES_NO_WITH_OPTIONAL_ABSTAIN')
        if int(p['end']) > cutoff or p['state'] != 'closed':
            reasons.append('NOT_CLOSED_AT_CUTOFF')
        if len(vs) != int(p['votes']):
            reasons.append('VOTE_COUNT_MISMATCH')
        if len({v['voter'].lower() for v in vs}) != len(vs):
            reasons.append('DUPLICATE_WALLET_PROPOSAL')
        if p.get('scores_state') != 'final':
            reasons.append('PROPOSAL_SCORES_NOT_FINAL')
        if not vs:
            reasons.append('NO_RETAINED_VOTES')
        for v in vs:
            try:
                vp = Decimal(str(v['vp']))
                if not vp.is_finite() or vp < 0:
                    raise ValueError()
                if type(v['choice']) is not int or not 1 <= v['choice'] <= len(choices):
                    raise ValueError()
                if v.get('vp_state') != 'final':
                    reasons.append('VOTE_VP_NOT_FINAL')
                if not int(p['start']) <= int(v['created']) <= int(p['end']):
                    reasons.append('VOTE_OUTSIDE_PROPOSAL_WINDOW')
            except (ValueError, TypeError, ArithmeticError):
                reasons.append('INVALID_CHOICE_OR_VP')
        # Source score reconciliation is a data check, never the experimental outcome rule.
        if not reasons:
            with localcontext() as ctx:
                ctx.prec = 120
                totals = [sum((Decimal(str(v['vp'])) for v in vs if v['choice'] == i + 1), Decimal(0))
                          for i in range(len(choices))]
                scores = [Decimal(str(x)) for x in p['scores']]
                if len(scores) != len(totals) or any(
                    abs(a - b) > max(Decimal('0.000001'), abs(b) * Decimal('0.00000001'))
                    for a, b in zip(totals, scores)
                ):
                    reasons.append('SNAPSHOT_SCORE_RECONCILIATION_MISMATCH')
        row = dict(snapshot_id=p['id'], title=p['title'], year=datetime.fromtimestamp(p['created'], timezone.utc).year,
                   votes=len(vs), status='EXCLUDED' if reasons else 'ASSESSED',
                   reason=';'.join(sorted(set(reasons))))
        if reasons:
            audit.append(row)
            continue
        # One retained wallet ballot, one source VP value. No wallet is labelled an attacker.
        # Declared experiment: abstentions contribute to neither side; invalid-question
        # or other semantic choices exclude the entire proposal rather than being remapped.
        weighted = [(1 if choices[v['choice'] - 1] == 'yes' else -1, Decimal(str(v['vp'])))
                    for v in vs if choices[v['choice'] - 1] in ('yes', 'no')]
        row['abstain_votes'] = sum(choices[v['choice'] - 1] == 'abstain' for v in vs)
        raw_gap = sum((sign * Fraction(vp) for sign, vp in weighted), Fraction(0))
        cap_gap = sum((sign * cap_policy.exact_weight(SimpleNamespace(vp=vp)) for sign, vp in weighted), Fraction(0))
        qv_sign, certificate = radical_sign([(sign, Fraction(vp)) for sign, vp in weighted])
        if qv_sign is None:
            row.update(status='EXCLUDED', reason='QV_NUMERIC_CERTIFICATION_UNRESOLVED')
            audit.append(row)
            continue
        outcomes = dict(TW='ACCEPTED' if raw_gap > 0 else 'REJECTED',
                        QV='ACCEPTED' if qv_sign > 0 else 'REJECTED',
                        CAP='ACCEPTED' if cap_gap > 0 else 'REJECTED')
        for mechanism in ('TW', 'QV', 'CAP'):
            with localcontext() as ctx:
                ctx.prec = 120
                def weight(vp):
                    return (root_display(vp) if mechanism == 'QV' else
                            cap_policy.weight(SimpleNamespace(vp=vp)) if mechanism == 'CAP' else vp)
                yes = sum((weight(vp) for sign, vp in weighted if sign == 1), Decimal(0))
                no = sum((weight(vp) for sign, vp in weighted if sign == -1), Decimal(0))
            results.append(dict(**row, mechanism=mechanism, yes_weight=str(yes), no_weight=str(no),
                                weight_unit='SQRT_VP_POINT' if mechanism == 'QV' else 'VP',
                                outcome=outcomes[mechanism], changed_vs_tw=outcomes[mechanism] != outcomes['TW'],
                                cap_vp=str(cap) if mechanism == 'CAP' else None,
                                qv_certificate=certificate if mechanism == 'QV' else None,
                                evidence='REAL_RETAINED_VOTES_DECLARED_MECHANICAL_COUNTERFACTUAL',
                                rule='YES_GT_NO_ABSTAIN_NEUTRAL_NO_QUORUM_TIES_REJECT',
                                production_governance_replay_verified=False))
        audit.append(row)
    out = data / 'results'
    out.mkdir(exist_ok=True)
    write_csv(out / 'proposal_audit.csv', audit)
    write_csv(out / 'mechanism_results.csv', results)
    assessed = sum(r['status'] == 'ASSESSED' for r in audit)
    summary = []
    for mechanism in ('TW', 'QV', 'CAP'):
        rows = [r for r in results if r['mechanism'] == mechanism]
        summary.append(dict(mechanism=mechanism, assessed_proposals=len(rows),
                            accepted=sum(r['outcome'] == 'ACCEPTED' for r in rows),
                            rejected=sum(r['outcome'] == 'REJECTED' for r in rows),
                            changed_vs_tw=sum(r['changed_vs_tw'] for r in rows)))
    write_csv(out / 'summary.csv', summary)
    report = dict(run_utc=datetime.now(timezone.utc).isoformat(),
                  input_manifest_sha256=hashlib.sha256((data / 'MANIFEST.json').read_bytes()).hexdigest(),
                  input_hashes={name: hashlib.sha256((data / name).read_bytes()).hexdigest()
                                for name in ('proposals.json', 'votes.json')},
                  code_hashes={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                               for p in (Path(__file__), ROOT / 'tools/dao_report.py', ROOT / 'research/chapter4/mechanisms/quadratic_voting/qv_mechanism.py',
                                         ROOT / 'research/chapter4/mechanisms/vote_escrow_capping/policies.py')},
                  cap_vp=str(cap), total_proposals=len(proposals), assessed=assessed, excluded=len(audit) - assessed,
                  exclusion_reasons=dict(Counter(reason for r in audit for reason in r['reason'].split(';') if reason)),
                  summary=summary, rule='Strict Yes > No; abstain contributes to neither side; no quorum; ties reject. '
                                       'Basic/single-choice proposals with only Yes, No and optional Abstain; '
                                       'invalid-question choices exclude the proposal. Same rule for all mechanisms.',
                  semantics='Mechanical weighting comparison on retained votes; not observed adoption of QV/Capping, '
                            'not an attack simulation or estimated probability of attack.')
    write_json(out / 'RUN_MANIFEST.json', report)
    compared = {}
    for row in results:
        compared.setdefault(row['snapshot_id'], {})[row['mechanism'].lower() + '_outcome'] = row['outcome']
    render_report(out / 'comparison.html', summary=summary, comparisons=list(compared.values()),
                  total=len(proposals), votes=manifest['votes'], wallets=manifest['wallets'], cap=cap)
    print(json.dumps(report, ensure_ascii=True, indent=2))


if __name__ == '__main__':
    main()

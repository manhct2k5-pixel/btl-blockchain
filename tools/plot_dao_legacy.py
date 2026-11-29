"""Visualize the saved historical comparison without rerunning or modifying research."""
import argparse
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from dao_report import render_report

from collect_dao_live import write_csv, write_json

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'datasets/decentraland_legacy/results')
    out = parser.parse_args().output.resolve()
    source = ROOT / 'research/chapter4/mechanisms/vote_escrow_capping/CAPPING_RESULTS.csv'
    saved_summary = source.with_name('SUMMARY.json')
    with source.open(encoding='utf-8-sig', newline='') as f:
        all_rows = list(csv.DictReader(f))
    rows = [r for r in all_rows if r['status'] == 'ASSESSED']
    if len({r['snapshot_id'] for r in all_rows}) != len(all_rows):
        raise ValueError('Duplicate proposals in saved comparison')
    saved = json.loads(saved_summary.read_text(encoding='utf-8'))['historical']
    if len(all_rows) != saved['proposals'] or len(rows) != saved['assessed']:
        raise ValueError('Saved proposal counts disagree with the source table')
    caps = {r['cap_vp'] for r in rows}
    if len(caps) != 1:
        raise ValueError('Multiple cap configurations require separate charts')
    summary = []
    for mechanism in ('TW', 'QV', 'CAP'):
        key = mechanism.lower() + '_outcome'
        if any(r[key] not in ('ACCEPTED', 'REJECTED') for r in rows):
            raise ValueError('Assessed proposal has an unknown outcome')
        record = dict(mechanism=mechanism, assessed_proposals=len(rows),
                      accepted=sum(r[key] == 'ACCEPTED' for r in rows),
                      rejected=sum(r[key] == 'REJECTED' for r in rows),
                      changed_vs_tw=sum(r[key] != r['tw_outcome'] for r in rows))
        expected = saved[mechanism.lower() + '_common_outcomes' if mechanism != 'CAP' else 'cap_outcomes']
        if record['accepted'] != expected['ACCEPTED'] or record['rejected'] != expected['REJECTED']:
            raise ValueError('Outcome counts disagree with the saved summary')
        summary.append(record)
    out.mkdir(parents=True, exist_ok=True)
    write_csv(out / 'summary.csv', summary)
    write_json(out / 'CHART_MANIFEST.json', dict(
        created_utc=datetime.now(timezone.utc).isoformat(),
        operation='VISUALIZE_SAVED_RESULTS_NO_MODEL_RERUN',
        inputs={p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in (source, saved_summary)},
        historical_proposals=len(all_rows), assessed=len(rows), excluded=len(all_rows) - len(rows),
        votes=saved['votes'], wallets=saved['wallets'], cap_vp=next(iter(caps)),
        rule='Saved common policy: strict Yes > No, no quorum; ties reject.',
        summary=summary,
        evidence='Mechanical counterfactual on retained historical votes; not observed QV/Capping deployment.',
        comparison_note='This cohort and eligibility screen differ from the 2023-onward dataset.'))
    render_report(out / 'comparison.html', summary=summary, comparisons=rows,
                  total=len(all_rows), votes=saved['votes'], wallets=saved['wallets'],
                  cap=next(iter(caps)), legacy=True)
    print(json.dumps(dict(chart=str(out / 'comparison.html'), summary=summary), ensure_ascii=True, indent=2))


if __name__ == '__main__':
    main()

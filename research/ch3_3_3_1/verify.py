"""Offline certificates, regression tests and byte-identical replay."""
import csv
import io
import json
import socket
import unittest
from collections import Counter
from pathlib import Path
from unittest.mock import patch

from run_analysis import ROOT, WORKSPACE, protected_check, main, sha
from margins import Problem, frac, changed_totals, evaluate_ray
from catalog import load_catalog


def verify():
    log = io.StringIO()
    suite = unittest.defaultTestLoader.discover(str(ROOT / 'tests'))
    result = unittest.TextTestRunner(stream=log, verbosity=2).run(suite)
    (ROOT / 'TEST_LOG.txt').write_text(log.getvalue(), encoding='utf-8')
    assert result.wasSuccessful()
    rules = {r.commit: r for r in load_catalog(WORKSPACE / 'data_enrichment')}
    metadata = {}
    for name in ('proposal_metadata.csv', 'recent/proposal_metadata.csv'):
        with (WORKSPACE / 'data_enrichment' / name).open(encoding='utf-8-sig', newline='') as f:
            metadata.update({r['snapshot_id']: r for r in csv.DictReader(f)})
    with (ROOT / 'CH3_3_3_1_VP_MARGIN_RESULTS.csv').open(encoding='utf-8', newline='') as f:
        records = list(csv.DictReader(f))
    assert len(records) == 8556
    assert len({(r['snapshot_id'], r['scenario']) for r in records}) == len(records)
    pools = {}
    for name in ('votes_recovered.csv', 'recent/votes_recovered.csv'):
        with (WORKSPACE / 'data_enrichment' / name).open(encoding='utf-8-sig', newline='') as f:
            for vote in csv.DictReader(f):
                key = (vote['snapshot_id'], int(vote['choice_index']))
                pools.setdefault(key, Counter())[frac(vote['vp'])] += 1
    checked = 0
    for r in records:
        assert r['money_cost_usd'] == ''
        if r['target_verified_by_govern'] != 'True':
            continue
        m = metadata[r['snapshot_id']]
        # The metadata choices column is parsed by the same public Proposal parser.
        from engine import Proposal
        p = Proposal.parse(m)
        problem = Problem(tuple(p.choices), tuple(map(frac, json.loads(r['original_option_vp_json']))),
                          int(r['original_votes']), frac(r['threshold_vp']) if r['threshold_vp'] else None,
                          rules[r['candidate_rule_commit']])
        assert problem.evaluate().outcome == r['original_outcome']
        src = int(r['source_choice_index']) - 1 if r['source_choice_index'] else None
        dst = int(r['destination_choice_index']) - 1
        x = frac(r['witness_vp'])
        assert evaluate_ray(problem, src, dst, x).outcome == r['target_outcome']
        assert changed_totals(problem, src, dst, x) == tuple(map(frac, json.loads(r['witness_option_vp_json'])))
        if r['scenario'] == 'WHOLE_WALLETS_ONE_SOURCE':
            weights = list(map(frac, json.loads(r['selected_vp_values_json'])))
            assert sum(weights) == x and len(weights) == int(r['selected_wallet_count'])
            assert not (Counter(weights) - pools[(r['snapshot_id'], src + 1)])
        elif r['status'] == 'INFIMUM_ONLY':
            assert evaluate_ray(problem, src, dst, frac(r['vp_margin'])).outcome != r['target_outcome']
            assert x > frac(r['vp_margin'])
        else:
            assert x == frac(r['vp_margin'])
        checked += 1
    with patch.object(socket, 'socket', side_effect=RuntimeError('Network disabled for replay')):
        main(['--output', str(ROOT / 'replay')])
    manifest = json.loads((ROOT / 'OUTPUT_MANIFEST.json').read_text(encoding='utf-8'))
    for name, digest in manifest.items():
        assert sha(ROOT / name) == digest == sha(ROOT / 'replay' / name), name
    audit = {str(p.relative_to(WORKSPACE)): sha(p) for p in sorted(WORKSPACE.glob('CH3_*.md'))}
    for name in ('BASELINE_DESIGN.md', 'BASELINE_RESULTS.md', 'ABM_INPUT_SPEC.md'):
        p = WORKSPACE / 'baseline' / name
        p.read_text(encoding='utf-8')
        audit[str(p.relative_to(WORKSPACE))] = sha(p)
    report = dict(tests=result.testsRun, failures=len(result.failures), errors=len(result.errors),
                  replay_csv_files_identical=len(manifest), independently_rechecked_witness_rows=checked,
                  source_files_unchanged=protected_check(), network_disabled_during_replay=True,
                  prior_document_audit=audit)
    (ROOT / 'VERIFICATION.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({k:v for k,v in report.items() if k != 'prior_document_audit'}, indent=2))


if __name__ == '__main__':
    verify()

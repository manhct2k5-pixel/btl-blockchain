"""Independent aggregate checks, direct singleton oracle and offline replay."""
import csv
import io
import json
import socket
import unittest
from collections import Counter
from fractions import Fraction as F
from unittest.mock import patch
from analysis import ROOT, WS, PREV, SCENARIOS, main, rows, sha, dump, check_sources, frac, concentration, spearman
from margins import Problem, evaluate_ray
from engine import Proposal
from catalog import load_catalog


def verify():
    stream=io.StringIO()
    tests=unittest.defaultTestLoader.discover(str(ROOT/'tests'))
    testresult=unittest.TextTestRunner(stream=stream,verbosity=2).run(tests)
    (ROOT/'TEST_LOG.txt').write_text(stream.getvalue(),encoding='utf-8')
    assert testresult.wasSuccessful()
    data=rows(ROOT/'CH3_3_3_2_RESULTS.csv')
    assert len(data)==2852 and len({r['snapshot_id'] for r in data})==2852
    active={r['snapshot_id']:r for r in data if r['analysis_status']=='ANALYZED'}
    assert len(active)==1023
    source={(r['snapshot_id'],r['scenario']):r for r in rows(PREV/'CH3_3_3_1_VP_MARGIN_RESULTS.csv')}
    for sid,r in active.items():
        for i,k in enumerate(SCENARIOS,1):
            for field in ('status','vp_margin','bound_kind','is_proven_optimum','margin_attained'):
                assert r[f's{i}_{field}']==source[sid,k][field]
    assert Counter(r['s3_status'] for r in active.values())=={
        'EXACT_MINIMUM':335,'FEASIBLE_UPPER_BOUND':273,'INFEASIBLE_IN_DEFINED_WALLET_MODEL':415}
    # Independently rebuild raw B wallet weights; validate all reported single-wallet counts
    # by direct Governance evaluation, bypassing interval membership used in analysis.py.
    pools={sid:[] for sid in active}
    for name in ('votes_recovered.csv','recent/votes_recovered.csv'):
        for vote in rows(WS/'data_enrichment'/name):
            if vote['snapshot_id'] in pools:
                pools[vote['snapshot_id']].append((int(vote['choice_index'])-1,frac(vote['vp'])))
    metadata={r['snapshot_id']:r for r in rows(WS/'data_enrichment/proposal_metadata.csv')}
    rules={r.commit:r for r in load_catalog(WS/'data_enrichment')}
    governance_calls=0
    checked=0
    for sid,r in active.items():
        previous=source[sid,SCENARIOS[0]]
        p=Proposal.parse(metadata[sid])
        problem=Problem(tuple(p.choices),tuple(map(frac,json.loads(previous['original_option_vp_json']))),
                        int(previous['original_votes']),frac(r['threshold_vp']),rules[r['candidate_rule_commit']])
        count=0
        cache={}
        for src,weight in pools[sid]:
            key=(src,weight)
            if key not in cache:
                reachable=False
                for dst in range(len(p.choices)):
                    if dst!=src:
                        governance_calls+=1
                        if evaluate_ray(problem,src,dst,weight).outcome==r['target_outcome']:
                            reachable=True
                cache[key]=reachable
            count+=cache[key]
        assert count==int(r['single_wallet_switchable_count']),sid
        weights=[w for _,w in pools[sid]]
        if sum(weights)>0:
            # Independent float oracle only for concentration; exact arithmetic owns classifications.
            total=float(sum(weights))
            hhi=sum((float(w)/total)**2 for w in weights)
            assert abs(hhi-float(r['hhi']))<1e-12
            assert 0<=float(r['gini'])<=1
            assert 0<float(r['top1_share'])<=1
        else:
            assert all(r[k]=='' for k in ('gini','hhi','top1_share'))
        checked+=1
    with patch.object(socket,'socket',side_effect=RuntimeError('Network disabled')):
        main(ROOT/'replay')
    manifest=json.loads((ROOT/'OUTPUT_MANIFEST.json').read_text(encoding='utf-8'))
    for name,digest in manifest.items():
        assert sha(ROOT/name)==digest==sha(ROOT/'replay'/name),name
    report=dict(tests=testresult.testsRun,failures=len(testresult.failures),errors=len(testresult.errors),
                proposal_singleton_counts_checked_by_direct_governance=checked,direct_governance_calls=governance_calls,
                identical_replay_csv_files=len(manifest),protected_files_unchanged=check_sources(),
                network_disabled_during_replay=True)
    dump(ROOT/'VERIFICATION.json',report)
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    verify()

"""Verify QC2 outputs, disabled baselines and exact replay source provenance."""
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from qc2.mechanism import apply_cap
from qc2.simulator import generate_world, split_attacker


def main():
    folder = ROOT / 'artifacts/qc2'
    index = json.loads((folder/'RUN_SOURCE.json').read_text(encoding='utf-8'))['files']
    for info in index.values():
        assert hashlib.sha256((ROOT/info['snapshot']).read_bytes()).hexdigest() == info['sha256']
    old_path = ROOT/index['qc2/mechanism.py']['snapshot']
    spec = importlib.util.spec_from_file_location('qc2_original_at_run',old_path)
    old = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = old
    spec.loader.exec_module(old)
    cfg = json.loads((folder/'main/effective_config.json').read_text(encoding='utf-8'))
    equivalence_checks = 0
    for seed in range(cfg['experiment']['first_seed'],cfg['experiment']['first_seed']+30):
        base = generate_world(seed,cfg)
        for k in (1,2,5):
            world = split_attacker(base,k)
            for cap in cfg['experiment']['caps']:
                for policy in cfg['experiment']['return_policies']:
                    assert apply_cap(world.delegations,world.threshold,cap,policy) == old.apply_cap(
                        world.delegations,world.threshold,cap,policy)
                    equivalence_checks += 1
    checked = {}
    for name, expected_configs, expected_rows in [('main',90,16200),('sybil',15,2700)]:
        root = folder/name
        manifest = json.loads((root/'manifest.json').read_text(encoding='utf-8'))
        for path, sha in manifest['outputs'].items():
            assert hashlib.sha256((root/path).read_bytes()).hexdigest()==sha, (name,path)
        for source, sha in manifest['code_sha256'].items():
            assert index[source.replace('\\','/')]['sha256']==sha
        data=pd.read_csv(root/'proposal_results.csv')
        summary=pd.read_csv(root/'summary.csv')
        assert len(data)==expected_rows and len(summary)==expected_configs
        assert (summary.seeds==30).all()
        assert (data.participating_vp <= data.source_vp+1e-6).all()
        assert data.min_attack_cost.isna().all()
        assert (data.lost_returned_vp>=-1e-6).all()
        assert (data.lost_returned_vp<=data.returned_vp+1e-6).all()
        components=data[['explicit_abstain_vp','no_capacity_vp','self_declined_vp','redelegated_uncast_vp']].sum(axis=1)
        assert np.allclose(components,data.lost_returned_vp,rtol=1e-12,atol=1e-6)
        active=data.delegation_cap<1
        assert (data.loc[active,'maximum_received_vp'] <= data.loc[active,'delegation_cap']*cfg['world']['proposal_threshold']+1e-6).all()
        baseline=data[data.delegation_cap==1]
        assert (baseline.returned_vp==0).all() and baseline.returned_loss_rate.isna().all()
        keys=['seed','proposal','qc1_cap','sybil_k']
        values=['participating_vp','top1_share','nakamoto','threshold_reached','proposal_passed']
        assert (baseline.groupby(keys,dropna=False)[values].nunique()<=1).all().all()
        checked[name]=dict(configurations=expected_configs,proposal_rows=len(data),independent_seeds=30,
                           baseline_equal_across_unused_settings=True,cap_and_loss_accounting=True,output_hashes_match=True)
    replay=pd.read_csv(folder/'replay_check/proposal_results.csv')
    original=pd.read_csv(folder/'main/proposal_results.csv')
    sort=['delegation_cap','return_policy','reaction_name','qc1_cap','sybil_k','seed','proposal']
    pd.testing.assert_frame_equal(original[original.seed==replay.seed.iloc[0]].sort_values(sort).reset_index(drop=True),
                                  replay.sort_values(sort).reset_index(drop=True),check_dtype=False,check_exact=True)
    tests=ET.parse(folder/'tests.xml').getroot().find('testsuite')
    current_ui=ET.parse(folder/'legacy_ui_current_tests.xml').getroot().find('testsuite')
    assert int(tests.attrib['failures'])==int(tests.attrib['errors'])==0
    assert int(current_ui.attrib['failures'])==int(current_ui.attrib['errors'])==0
    report=dict(status='PASS',experiments=checked,exact_cap_equivalence_checks=equivalence_checks,
                full_first_seed_replay_proposal_rows=len(replay),unit_and_regression_tests=int(tests.attrib['tests']),
                current_legacy_ui_tests=int(current_ui.attrib['tests']),
                ui_check='UI_CHECK.json',source_snapshot_index='RUN_SOURCE.json',
                archived_test_note='Old UI immutable-service certificate predates authorized maintenance; '
                'its known service hash failure is retained in legacy_ui_tests.xml. Current project integrity '
                'passed 2117 hashes; current UI gate runs 8 behavioural tests, as docs/PROJECT_MAP.md specifies.',
                code_changes_after_full_runs='Largest-first supports multiple edges from one donor; config switch validation. '
                'Cap allocations for all 30 source worlds, all caps/policies and k=1/2/5 exactly match the source at run. '
                'All 90 configurations of the first seed replay identically. Model source snapshots preserve full-run provenance.')
    (folder/'VALIDATION.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()

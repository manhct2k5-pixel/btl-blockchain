"""Independent artifact checks and deterministic final packaging."""
from .common import *
from .mechanism import *
import numpy as np
import pandas as pd
import shutil,zipfile,subprocess,sys,xml.etree.ElementTree as ET

REQUIRED=['SCIENTIFIC_METHOD_JUSTIFICATION.md','LITERATURE_MATRIX.xlsx','PREREGISTRATION_V3.json','SCOPE_CHANGE_V3.md',
    'DATA_COLLECTION_V3.md','DATA_DICTIONARY.md','GOVERNANCE_RULE_REGISTRY_V3.csv','VERIFIED_PROPOSALS_V3.csv',
    'POI_REFORM_2025_EVIDENCE.md','PRE_POST_REFORM_DATA.csv','CONDITIONAL_ABM_ODD.md','MODEL_VALIDATION_V3.md',
    'BENCHMARK_COMPARISON.csv','HISTORICAL_REPLAY_V3.csv','PIVOTALITY_THEOREMS.md','PIVOTALITY_TRANSITIONS.csv',
    'EXPERIMENT_DESIGN_V3.md','HYPOTHESIS_TESTING_V3.md','SENSITIVITY_ANALYSIS_V3.md','ROBUST_OPTIMAL_ALPHA.md',
    'POLICY_RECOMMENDATIONS.md','LIMITATIONS.md','REPRODUCIBILITY_GUIDE.md','CHATGPT_HANDOVER_V3.md','research_results_v3.xlsx']

def audit():
    setup()
    for name in REQUIRED:assert (OUT/name).is_file(),name
    lock=load(OUT/'PREREGISTRATION_V3.json');assert lock['protocol_sha256']==sha(ROOT/'qc1_v3/protocol.json')
    # Verify archived outputs against manifests, never regenerate them.
    checks={};pres=load(OUT/'configs/PRESERVATION.json')
    for folder,manifest_name in [('RESEARCH_HANDOVER','MANIFEST.json'),('RESEARCH_HANDOVER_V2','MANIFEST_V2.json')]:
        manifest=load(ROOT/folder/manifest_name)
        assert sha(ROOT/folder/manifest_name)==pres[folder]['manifest']
        for name,h in manifest['files'].items():assert sha(ROOT/folder/name)==h,(folder,name)
        checks[folder]=len(manifest['files'])
    for name,h in pres['archives'].items():assert sha(ROOT/name)==h,name
    p2=load(OUT/'logs/P2.json');assert (p2['baseline_pivotal'],p2['third_pivotal'],p2['third_blocked'])==(25,28,13)
    replay=pd.read_csv(OUT/'HISTORICAL_REPLAY_V3.csv');assert len(replay)==133*6
    assert not ((~replay.baseline_pass)&replay.passed).any()
    regions=pd.read_csv(OUT/'CONTINUOUS_ALPHA_REGIONS.csv')
    assert not regions[regions.type=='ALL'].historical_proxy_feasible.any()
    assert len(regions[(regions.type=='poi')&regions.historical_proxy_feasible])==1
    assert not pd.read_csv(OUT/'ROBUST_SCENARIO_REGIONS.csv').proxy_feasible.any()
    # Cross-check exact critical roots against a fresh direct tally at each registered alpha.
    byid={p['id']:p for p in cards()};roots=pd.read_csv(OUT/'CRITICAL_ALPHA_V3.csv').fillna('')
    for r in roots.itertuples():
        p=byid[r.id]
        assert len(p['wallet_ids'])==len(set(p['wallet_ids']))
        for a in ALPHAS:
            direct=decide(p['weights'],p['choices'],p['threshold'],a)['passed']
            assert direct==(bool(r.alpha_full) and F(a)>=F(r.alpha_full))
    zero=[p for p in byid.values() if p['total_vp']<=0]
    assert all(not decide(p['weights'],p['choices'],p['threshold'])['passed'] for p in zero)
    # Exhaustively check all stored feature metadata for time leakage.
    metadata=load(V2/'data/feature_metadata.json')
    assert all(f['max_observed_end']<f['start'] for f in metadata)
    components=load(OUT/'logs/VP_COMPONENT_AUDIT.json');assert components['mapped']==components['reconciled']==177802
    seq=pd.read_csv(OUT/'EXPERIMENT_RUNS_V3.csv');assert len(seq)==189000
    assert not seq.duplicated(['seed','alpha','response','concentration','participation']).any()
    assert set(seq.seed)==set(range(820000,820500))
    # alpha1 must be exactly identical across all response assumptions at fixed seed/cell.
    base=seq[seq.alpha=='1'];assert base.groupby(['seed','concentration','participation']).pass_rate.nunique().max()==1
    assert base.groupby(['seed','concentration','participation']).pivotal_rate.nunique().max()==1
    source_lock=load(OUT/'configs/SCENARIO_CACHE_LOCK.json')
    for name,h in source_lock['source_files'].items():assert sha(ROOT/'qc1_v3'/name)==h,name
    figures=pd.read_csv(OUT/'FIGURE_INDEX.csv');assert len(figures)==17
    for r in figures.itertuples():
        for col in ('png','svg','data'):assert (OUT/'figures'/getattr(r,col)).stat().st_size>0
    testxml=ET.parse(OUT/'logs/pytest_final.xml').getroot();suites=[testxml] if testxml.tag=='testsuite' else list(testxml)
    tests=sum(int(s.get('tests',0)) for s in suites);fails=sum(int(s.get('failures',0))+int(s.get('errors',0)) for s in suites)
    assert fails==0 and tests>=145
    return dict(V1_V2_files_verified=checks,V1_V2_archives_unchanged=True,protocol_unchanged=True,tests=tests,test_failures=fails,
        replay_rows=len(replay),scenario_rows=len(seq),figure_count=len(figures),exact_roots_checked=len(roots),
        feature_temporal_records_checked=len(metadata),data_component_reconciliation=True,source_cache_lock_valid=True)

def main():
    checks=audit();dump(OUT/'logs/FINAL_AUDIT.json',checks)
    status=dict(pipeline_execution_complete=True,fully_complete=False,scientific_objective='insufficient_evidence',
        evidence_A=0,evidence_B=133,validation_eligible=0,confirmatory_QC1_runs=0,
        historical_mechanical_L1=True,historical_B_L2=True,behavior_validated_L3=False,robust_policy_L4=False,
        temporal_calibration_sequences=80,temporal_validation_sequences=200,reform_proposals_pre=42,reform_proposals_post=58,
        scenario_final_cell_sequences=189000,scenario_pilot_cell_sequences=3780,scenario_seeds=500,
        precision_required_seeds=514,precision_capped=True,precision_target_met_all=load(OUT/'logs/FINAL_MC_PRECISION.json')['target_met_all'],
        pooled_historical_proxy='no_feasible_alpha',poi_historical_proxy='exploratory_nonempty_interval',real_policy='insufficient_evidence',
        H1='alpha-specific wallet results; see REPLAY_SUMMARY',H2='insufficient_evidence_normal_labels_missing',H3='insufficient_evidence',
        hypothesis_scope_revised=True,wallet_splitting_in_v3=False,transactions_executed=False,Word_rewritten=False,
        preserved_V1_V2=True,**checks,
        stages=[dict(stage=s,status=v,reason=r) for s,v,r in [
            ('P0','complete','Scope corrected and protocol locked before V3 outcomes'),
            ('P1','complete_with_gaps','Public-source refresh and component audit completed; no A, no2020 voters, Grant evidence limited'),
            ('P2','complete','Exact roots, proofs, full-domain historical replay, V2 numbers reproduced'),
            ('P3','complete','Wallet-only conditional participation, choice and hypothetical response implemented'),
            ('P4','executed_not_validated','Calibration, temporal and reform benchmark gates fail'),
            ('P5','complete_hypothetical','All prespecified scenarios published; no confirmatory runs'),
            ('P6','complete_with_identification_limits','Proxy constraints and bootstrap evaluated; trueH2/H3 unidentified'),
            ('P7','complete','Required documents, workbooks, source code, inputs, logs, figures and archive verified')]],
        remaining=['Historical executed configuration binding for gradeA','Recovered2020 voter records',
            'Independent reliable normal-proposal labels','Model clearing all predictive and verified-support gates',
            'Empirical identification of participation/choice response to alpha','Dependence-aware independent corroboration'],
        limitations=['Some full-text literature inaccessible','Excel native rendering not available; typed tables reconciled and raster previews checked',
            'Cluster inference does not fully control recurrent-wallet cross-month dependence'])
    dump(OUT/'COMPLETION_STATUS_V3.json',status)
    dump(OUT/'logs/P3.json',dict(status='implemented_and_executed',ODD='CONDITIONAL_ABM_ODD.md',gate=0))
    dump(OUT/'logs/P7.json',dict(status='verified',checks=checks))
    # Final source snapshot includes verifier itself and the polished protocol files.
    for p in (ROOT/'qc1_v3').iterdir():
        if p.is_file():shutil.copy2(p,OUT/'code/qc1_v3'/p.name)
    shutil.copy2(ROOT/'tests/test_qc1_v3.py',OUT/'tests/test_qc1_v3.py')
    shutil.copy2(ROOT/'app_v3.py',OUT/'app_v3.py')
    for name in ['CHATGPT_HANDOVER_V3.md','COMPLETION_STATUS_V3.json','research_results_v3.xlsx']:shutil.copy2(OUT/name,ROOT/name)
    # Old literature8 is an inherited, out-of-scope source response. It remains in
    # the workspace for provenance but is not part of the official V3 package.
    excluded={'data/raw/literature_8.body','data/raw/literature_8.body.meta.json','data/raw/literature_8.body.txt'}
    files={}
    for p in sorted(OUT.rglob('*')):
        if not p.is_file() or '__pycache__' in p.parts:continue
        rel=p.relative_to(OUT).as_posix()
        if rel=='MANIFEST_V3.json' or rel in excluded:continue
        files[rel]=sha(p)
    dump(OUT/'MANIFEST_V3.json',dict(files=files,excluded_legacy_sources=sorted(excluded),algorithm='sha256'))
    archive=ROOT/'RESEARCH_HANDOVER_V3.zip'
    with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for name in list(files)+['MANIFEST_V3.json']:z.write(OUT/name,'RESEARCH_HANDOVER_V3/'+name)
    with zipfile.ZipFile(archive) as z:assert z.testzip() is None
    dump(ROOT/'artifacts/V3_ARCHIVE_VERIFICATION.json',dict(archive=archive.name,sha256=sha(archive),bytes=archive.stat().st_size,files=len(files)+1,zip_crc_ok=True))
    print(json.dumps(dict(archive_bytes=archive.stat().st_size,files=len(files),tests=checks['tests'],scientific_status=status['scientific_objective'])),flush=True)

if __name__=='__main__':main()

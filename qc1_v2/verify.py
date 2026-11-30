"""V2 tests and evidence checks. Does not overwrite any V1 certificates."""
from pathlib import Path
import json
import os
import re
import subprocess
import sys
import zipfile
import numpy as np
import pandas as pd
from .common import ROOT,OUT,V1,load,dump,sha,setup
from .data import cards
from .models import inputs,forecast,legacy_forecast,score,summarize_scores


def main():
    setup()
    proc=subprocess.run([sys.executable,'-m','pytest','tests/test_qc1_v2.py','tests/test_qc1_research.py','-q','-p','no:cacheprovider'],
        cwd=ROOT,capture_output=True,text=True,encoding='utf-8',env={**os.environ,'PYTHONIOENCODING':'utf-8','PYTHONDONTWRITEBYTECODE':'1'})
    (OUT/'tests/TEST_LOG_V2.txt').write_text(proc.stdout+proc.stderr,encoding='utf-8')
    count=re.search(r'(\d+) passed',proc.stdout)
    assert proc.returncode==0 and count,proc.stdout+proc.stderr
    test_result=dict(passed=int(count[1]),failed=0,scope='New V2 and related QC1 invariant tests; V1 full certificate remains historical',
        source_hashes={str(p.relative_to(ROOT)):sha(p) for p in [ROOT/'tests/test_qc1_v2.py',ROOT/'tests/test_qc1_research.py']})
    dump(OUT/'tests/RESULTS_V2.json',test_result)
    v1=load(V1/'MANIFEST.json');assert all(sha(V1/name)==digest for name,digest in v1['files'].items())
    preserve=load(OUT/'configs/V1_PRESERVATION.json')
    assert all(sha(ROOT/name)==digest for name,digest in preserve['archives'].items())
    assert sha(ROOT/'qc1_research/core.py')==preserve['v1_core_sha256']
    assert sha(ROOT/'qc1_research/pipeline.py')==preserve['v1_pipeline_sha256']
    features,book=inputs();card_list=list(book.values());ends=np.array([p['end'] for p in card_list])
    assert sha(OUT/'data/past_only_features.npz')==load(OUT/'logs/COMPACT_FEATURES.json')['npz_sha256']
    for f in features:
        assert f['max_observed_end']<f['start']
        for pool in f['pools'].values():assert np.max(ends[pool])<f['start']
    checked=0;reproduced=0;source_lock=load(OUT/'configs/MODEL_SOURCE_LOCK.json')
    assert sha(ROOT/'qc1_v2/models.py')==source_lock['models_sha256']
    for path in (OUT/'data/model_runs').glob('*/*/RESULT.json'):
        result=load(path);assert result['model_source_sha256']==source_lock['models_sha256']
        fold=result['fold'];split=__import__('qc1_v2.data',fromlist=['timestamp']).timestamp
        target=[f for f in features if split(fold['select_end'])<=f['start']<split(fold['test_end'])]
        dev=[p for p in book.values() if p['end']<split(fold['train_end'])]
        for candidate in result['tested_candidates']:
            df=pd.read_csv(path.parent/f"predictions_config_{candidate['config_id']}.csv.gz")
            assert len(df)==candidate['validation_seeds']*len(target)
            assert df.seed.nunique()==candidate['validation_seeds']
            assert (df.total_vp>=0).all() and (df.wallets>=0).all()
            # Recompute a full sequence from each model/fold/config, no network or cached outputs.
            seed=int(df.seed.min())
            actual=legacy_forecast(target,book,seed,dev) if result['model']=='V1' else forecast(target,book,result['model'],candidate['config'],seed)
            expected=df[df.seed==seed].reset_index(drop=True)
            new=pd.DataFrame(actual).reset_index(drop=True)
            for col in ('total_vp','wallets','yes','no','threshold'):
                assert np.allclose(expected[col].to_numpy(float),new[col].to_numpy(float),rtol=1e-12,atol=1e-8),(path,col)
            for col in ('passed','withdrawal','majority_wallet'):
                assert (expected[col].to_numpy()==new[col].to_numpy()).all(),(path,col)
            reproduced+=len(actual);checked+=1
    replay=pd.read_csv(OUT/'tables/Historical_Replay_V2.csv',dtype={'alpha':str})
    assert set(replay.evidence)<=set(['A','B'])
    one=replay[replay.alpha=='1']
    assert (one.baseline_pass==one.qc1_pass).all()
    assert not ((~replay.baseline_pass)&replay.qc1_pass).any()
    evidence=load(OUT/'configs/EVIDENCE_DECISION_LOCK.json')
    assert evidence['registry_sha256']==sha(OUT/'GOVERNANCE_RULE_REGISTRY.csv') and evidence['selected_before_replay']
    dump(OUT/'logs/REPRODUCIBILITY_V2.json',dict(all_passed=True,V1_handover_files_preserved=len(v1['files']),
        V1_archives_preserved=True,completed_feature_rows_checked=len(features),model_fold_configs_recomputed=checked,
        forecast_rows_recomputed=reproduced,model_batches=16,metric_tolerance_relative=1e-12,metric_tolerance_absolute=1e-8,
        final_tests=test_result,registry_classification_before_replay=True))
    print(json.dumps(dict(tests=test_result['passed'],recomputed_configurations=checked,recomputed_forecasts=reproduced,V1_preserved=True)))


if __name__=='__main__':main()

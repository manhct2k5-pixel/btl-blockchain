"""Reproduce the prespecified full grid and its portable offline outputs."""
import gzip
import json
from pathlib import Path
import sys
import time
import hashlib

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
from dao_demo.batch import DEFAULT_CONFIG, run_batch, export_batch_zip
from dao_demo.cases import get_featured_case
from dao_demo.engine import export_json, replay_history, ALPHAS


def run():
    config={**DEFAULT_CONFIG,'seeds':list(range(2026,2076)),'n_proposals':30,'responses':[-.5,0,.5]}
    out=ROOT/'artifacts/demo_upgrade_20261202/experiments'
    out.mkdir(parents=True,exist_ok=True)
    (out/'prespecified_config.json').write_text(export_json(config),encoding='utf-8')
    start=time.perf_counter()
    last=[-1]
    def progress(done,total,label):
        decile=done*10//total
        if decile!=last[0]:
            print(f'{done}/{total} {label}',flush=True)
            last[0]=decile
    result=run_batch(config,progress)
    seconds=time.perf_counter()-start
    result['metadata']['runtime_seconds']=round(seconds,3)
    result['metadata']['protocol_sha256']=hashlib.sha256((ROOT/'docs/EXPERIMENT_T_ALPHA_PROTOCOL.md').read_bytes()).hexdigest()
    data=ROOT/'dao_demo/data'
    data.mkdir(exist_ok=True)
    with gzip.GzipFile(filename=str(data/'reference_rounds.csv.gz'),mode='wb',mtime=0) as f:
        f.write(result['rounds'].to_csv(index=False).encode('utf-8-sig'))
    summary={k:v for k,v in result.items() if k!='rounds'}
    (data/'reference_summary.json').write_text(export_json(summary),encoding='utf-8')
    (out/'all_results.zip').write_bytes(export_batch_zip(result))
    for key in ['seed_results','scenario_results','cells','recommendations']:
        result[key].to_csv(out/(key+'.csv'),index=False,encoding='utf-8-sig')
    case=get_featured_case()
    case['analysis'].to_csv(out/'real_case_all_alphas.csv',index=False,encoding='utf-8-sig')
    case['matched'].to_csv(out/'real_case_matched_simulation.csv',index=False,encoding='utf-8-sig')
    (out/'real_case.json').write_text(export_json(case),encoding='utf-8')
    hist=[]
    for a in ALPHAS:
        s=replay_history(a)['summary']
        hist.append(dict(alpha=a,**s,R=1-s['qc1_pivotal']/s['m0_pivotal'],L=(s['m0_pass']-s['qc1_pass'])/s['n']))
    (out/'historical_regression.json').write_text(export_json(hist),encoding='utf-8')
    manifest={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in out.iterdir() if p.is_file() and p.name!='MANIFEST_SHA256.json'}
    (out/'MANIFEST_SHA256.json').write_text(export_json(manifest),encoding='utf-8')
    print(f'Grid complete in {seconds:.2f}s: {len(result["rounds"]):,} rows, {len(result["scenario_results"])} scenario cells',flush=True)
    print(result['recommendations'].to_string(index=False),flush=True)
    return result


if __name__=='__main__':
    run()

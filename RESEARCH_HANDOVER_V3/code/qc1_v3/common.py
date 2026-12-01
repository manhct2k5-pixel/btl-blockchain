from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, gzip, os
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
OUT=Path(os.environ.get('QC1_V3_OUTPUT',ROOT/'RESEARCH_HANDOVER_V3'))
V2=Path(os.environ.get('QC1_V3_INPUTS',ROOT/'RESEARCH_HANDOVER_V2'))
DATA=Path(os.environ.get('QC1_V3_RAW_INPUTS',ROOT/'datasets/decentraland_2020_2026_research'))
def sha(p):
    with Path(p).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def load(p):
    p=Path(p)
    if not p.exists() and p.with_suffix(p.suffix+'.gz').exists():p=p.with_suffix(p.suffix+'.gz')
    if p.suffix=='.gz':
        with gzip.open(p,'rt',encoding='utf-8-sig') as f:return json.load(f)
    return json.loads(p.read_text(encoding='utf-8-sig'))
def dump(p,x):
    p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(x,ensure_ascii=False,indent=2,default=str)+'\n',encoding='utf-8')
def table(name,x):
    df=x if isinstance(x,pd.DataFrame) else pd.DataFrame(x)
    df.to_csv(OUT/(name if name.endswith('.csv') else name+'.csv'),index=False,encoding='utf-8-sig')
    return df
def cards():
    with gzip.open(V2/'data/proposal_cards.json.gz','rt',encoding='utf-8') as f:return json.load(f)
def setup():
    for d in ['data/raw','configs','logs','tests','code','figures']:(OUT/d).mkdir(parents=True,exist_ok=True)
    path=OUT/'PREREGISTRATION_V3.json';protocol=ROOT/'qc1_v3/protocol.json'
    if path.exists():assert load(path)['protocol_sha256']==sha(protocol)
    else:
        dump(path,dict(locked_at_utc=datetime.now(timezone.utc).isoformat(),publicly_registered=False,
            previously_inspected_data=True,protocol_sha256=sha(protocol),protocol=load(protocol)))
    preservation=OUT/'configs/PRESERVATION.json'
    if not preservation.exists():
        files={}
        for folder in ['RESEARCH_HANDOVER','RESEARCH_HANDOVER_V2']:
            manifest=ROOT/folder/('MANIFEST.json' if folder=='RESEARCH_HANDOVER' else 'MANIFEST_V2.json')
            m=load(manifest)
            for name,h in m['files'].items():
                assert sha(ROOT/folder/name)==h,(folder,name)
            files[folder]={'manifest':sha(manifest),'verified_files':len(m['files'])}
        files['archives']={n:sha(ROOT/n) for n in ['RESEARCH_HANDOVER.zip','RESEARCH_RAW_DATA.zip','RESEARCH_HANDOVER_V2.zip','research_results_v2.xlsx']}
        dump(preservation,files)

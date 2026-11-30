from pathlib import Path
from datetime import datetime,timezone
import csv
import hashlib
import json
import time
import requests
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'RESEARCH_HANDOVER_V2'
V1=ROOT/'RESEARCH_HANDOVER'
DATA=ROOT/'datasets/decentraland_2020_2026_research'
GIT=ROOT/'artifacts/v2_governance'


def sha(path):
    with Path(path).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def load(path):return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def dump(path,value):
    Path(path).parent.mkdir(parents=True,exist_ok=True)
    Path(path).write_text(json.dumps(value,ensure_ascii=False,indent=2,default=str)+'\n',encoding='utf-8')


def table(name,rows,columns=None):
    d=rows if isinstance(rows,pd.DataFrame) else pd.DataFrame(rows,columns=columns)
    d.to_csv(OUT/'tables'/f'{name}.csv',index=False,encoding='utf-8-sig')
    return d


def setup():
    for sub in ('data/raw','tables','figures','configs','logs','tests','code'):(OUT/sub).mkdir(parents=True,exist_ok=True)
    lock=OUT/'configs/PREREGISTRATION_V2.json'
    digest=sha(ROOT/'qc1_v2/protocol.json')
    if lock.exists():assert load(lock)['protocol_sha256']==digest,'Protocol changed after registration'
    else:dump(lock,dict(recorded_utc=datetime.now(timezone.utc).isoformat(),protocol_sha256=digest,
                        protocol=load(ROOT/'qc1_v2/protocol.json'),publicly_registered=False))
    preservation=OUT/'configs/V1_PRESERVATION.json'
    if not preservation.exists():
        manifest=load(V1/'MANIFEST.json')
        verified=all(sha(V1/name)==h for name,h in manifest['files'].items())
        assert verified
        dump(preservation,dict(manifest_sha256=sha(V1/'MANIFEST.json'),files_verified=len(manifest['files']),
             archives={p.name:sha(p) for p in [ROOT/'RESEARCH_HANDOVER.zip',ROOT/'RESEARCH_RAW_DATA.zip']},
             v1_core_sha256=sha(ROOT/'qc1_research/core.py'),v1_pipeline_sha256=sha(ROOT/'qc1_research/pipeline.py')))
    return load(ROOT/'qc1_v2/protocol.json')


def fetch(label,url,payload=None):
    key=hashlib.sha256(json.dumps([url,payload],sort_keys=True).encode()).hexdigest()[:12]
    path=OUT/'data/raw'/f'{label}_{key}.body'
    meta=path.with_suffix('.meta.json')
    if path.exists() and meta.exists() and load(meta)['http_status']==200:
        assert sha(path)==load(meta)['sha256']
        return path.read_bytes()
    records=[]
    for attempt in range(3):
        try:
            r=requests.post(url,json=payload,timeout=35) if payload is not None else requests.get(url,timeout=35)
            path.write_bytes(r.content)
            m=dict(url=url,method='POST' if payload is not None else 'GET',payload=payload,
                   retrieved_utc=datetime.now(timezone.utc).isoformat(),http_status=r.status_code,
                   sha256=sha(path),raw_file=path.relative_to(OUT).as_posix(),link_header=r.headers.get('Link'),attempt=attempt)
            dump(meta,m);records.append(m)
            if r.status_code==200:return r.content
            if r.status_code in (401,403,404,422):break
        except requests.RequestException as e:
            records.append(dict(url=url,error=str(e),attempt=attempt,retrieved_utc=datetime.now(timezone.utc).isoformat()))
        time.sleep(attempt+1)
    dump(path.with_suffix('.failures.json'),records)
    return None

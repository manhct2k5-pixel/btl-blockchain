from pathlib import Path
import requests, json, time, hashlib, csv, datetime, concurrent.futures
import pandas as pd
import numpy as np

ROOT=Path(__file__).resolve().parent
RAW=ROOT/'raw_downloads'; RAW.mkdir(parents=True,exist_ok=True)
OLD=ROOT.parent/'Decentraland/dao-delegation-replication-main/dao-delegation-replication-main'
LOG=ROOT/'source_log.csv'
def utc():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def fetch(label,url,method='GET',payload=None,params=None,timeout=35):
    ident=hashlib.sha256(json.dumps([url,method,payload,params],sort_keys=True).encode()).hexdigest()[:12]
    path=RAW/(label+'_'+ident+'.json')
    if path.exists():
        try:return json.loads(path.read_text(encoding='utf-8'))
        except Exception:return {'_text':path.read_text(encoding='utf-8',errors='replace')}
    now=utc();status='';error='';body=b'';headers={}
    try:
        resp=requests.request(method,url,json=payload if method=='POST' else None,params=params,timeout=timeout,headers={'User-Agent':'DAOResearchDataAudit/1.0','Accept':'application/json'})
        status=resp.status_code;body=resp.content;headers=dict(resp.headers)
        try:obj=resp.json()
        except Exception:obj={'_text':resp.text}
        if resp.status_code>=400:error=str(obj)[:500]
    except Exception as exc:
        error=str(exc);obj={'_error':error}
    path.write_bytes(body if body else json.dumps(obj).encode())
    record={'label':label,'url':url,'method':method,'request_json':json.dumps(payload or params,ensure_ascii=False),'retrieved_at_utc':now,'http_status':status,'error':error,'raw_file':path.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'response_headers':json.dumps(headers)}
    with LOG.open('a',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(record));
        if f.tell()==0:w.writeheader()
        w.writerow(record)
    return obj

def probe():
    tests=[('snapshot_schema','https://hub.snapshot.org/graphql','POST',{'query':'{ __schema { queryType { fields { name } } } }'}),
       ('snapshot_get','https://hub.snapshot.org/graphql','GET',None),
       ('transparency_repo','https://api.github.com/repos/Decentraland-DAO/transparency','GET',None),
       ('transparency_tree','https://api.github.com/repos/Decentraland-DAO/transparency/git/trees/master?recursive=1','GET',None),
       ('governance_repo','https://api.github.com/repos/decentraland/governance','GET',None),
       ('governance_api','https://governance.decentraland.org/api/proposals?limit=1','GET',None)]
    for label,url,m,payload in tests:
        obj=fetch(label,url,m,payload,params={'query':'{ __typename }'} if label=='snapshot_get' else None)
        print(label,json.dumps(obj,ensure_ascii=True)[:2500],flush=True)

if __name__=='__main__':probe()

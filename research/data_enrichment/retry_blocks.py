import enrich as e
import json,time
p=json.loads((e.ROOT/'snapshot_proposals_collected.json').read_text(encoding='utf-8'))
b=json.loads((e.ROOT/'ethereum_blocks_collected.json').read_text(encoding='utf-8'))
missing=sorted({p['snapshot'] for p in p}-{int(x['number'],16) for x in b})
for i in range(0,len(missing),3):
    chunk=missing[i:i+3]
    payload=[{'jsonrpc':'2.0','id':x,'method':'eth_getBlockByNumber','params':[hex(x),False]} for x in chunk]
    d=e.fetch('retry_drpc_headers_'+str(i),'https://eth.drpc.org','POST',payload,timeout=25)
    if isinstance(d,list):b.extend(x['result'] for x in d if x.get('result'))
    print(i,len(b),flush=True);time.sleep(2)
(e.ROOT/'ethereum_blocks_collected.json').write_text(json.dumps(b),encoding='utf-8')

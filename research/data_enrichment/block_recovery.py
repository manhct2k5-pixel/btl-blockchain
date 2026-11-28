import enrich as e
import json,re,time,concurrent.futures

props=json.loads((e.ROOT/'snapshot_proposals_collected.json').read_text(encoding='utf-8'))
gov=json.loads((e.ROOT/'governance_collected.json').read_text(encoding='utf-8'))
txs=sorted({tx.lower() for g in gov for tx in re.findall(r'0x[0-9a-fA-F]{64}',g.get('enacting_tx') or '')})
rpc='https://eth.drpc.org'
receipts=[];transactions=[]
for kind,method,result in [('receipt','eth_getTransactionReceipt',receipts),('transaction','eth_getTransactionByHash',transactions)]:
    for i in range(0,len(txs),3):
        chunk=txs[i:i+3];payload=[{'jsonrpc':'2.0','id':i+j,'method':method,'params':[tx]} for j,tx in enumerate(chunk)]
        d=e.fetch('drpc_'+kind+'_'+str(i),rpc,'POST',payload)
        if isinstance(d,list):result.extend(d)
        time.sleep(.35)
    print(kind,len(result),sum(bool(x.get('result')) for x in result),flush=True)
(e.ROOT/'execution_receipts_collected.json').write_text(json.dumps(receipts),encoding='utf-8')
(e.ROOT/'execution_transactions_collected.json').write_text(json.dumps(transactions),encoding='utf-8')
blocks=sorted({p['snapshot'] for p in props if p['network']=='1'}|{int(x['result']['blockNumber'],16) for x in receipts if x.get('result')})
old=[b for b in blocks if b<15500000];new=[b for b in blocks if b>=15500000]
jobs=[('drpc_headers_'+str(i),rpc,old[i:i+3]) for i in range(0,len(old),3)]
jobs += [('publicnode_headers_'+str(i),'https://ethereum-rpc.publicnode.com',new[i:i+50]) for i in range(0,len(new),50)]
def work(job):
    label,url,chunk=job
    payload=[{'jsonrpc':'2.0','id':b,'method':'eth_getBlockByNumber','params':[hex(b),False]} for b in chunk]
    d=e.fetch(label,url,'POST',payload,timeout=25)
    time.sleep(.4)
    return [x['result'] for x in d if x.get('result')] if isinstance(d,list) else []
results=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    for i,rows in enumerate(pool.map(work,jobs)):
        results.extend(rows)
        if i%25==0:print('headers',i,'/',len(jobs),'retrieved',len(results),flush=True)
(e.ROOT/'ethereum_blocks_collected.json').write_text(json.dumps(results),encoding='utf-8')
print('DONE blocks',len(results),'of',len(blocks),flush=True)

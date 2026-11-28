import enrich as e
import json,datetime,re,time
import pandas as pd

def main():
    # Published snapshots are kept separate from proposal-time holdings.
    tree=e.fetch('transparency_pages_tree','https://api.github.com/repos/Decentraland-DAO/transparency/git/trees/gh-pages?recursive=1')
    sha=tree['sha']
    for path in ['members.json','financials.json']:
        d=e.fetch('published_'+path.replace('.','_'),f'https://raw.githubusercontent.com/Decentraland-DAO/transparency/{sha}/{path}',timeout=60)
        print(path,len(d) if isinstance(d,list) else str(d)[:100],flush=True)
    a=int(datetime.datetime(2023,5,1,tzinfo=datetime.timezone.utc).timestamp());b=int(datetime.datetime(2026,11,18,tzinfo=datetime.timezone.utc).timestamp())
    tests=[('mana_yahoo','https://query1.finance.yahoo.com/v8/finance/chart/MANA-USD',{'period1':a,'period2':b,'interval':'1d'}),
      ('mana_coingecko','https://api.coingecko.com/api/v3/coins/decentraland/market_chart/range',{'vs_currency':'usd','from':a,'to':b}),
      ('mana_orderbook','https://api.binance.com/api/v3/depth',{'symbol':'MANAUSDT','limit':1000})]
    for label,url,params in tests:
        d=e.fetch(label,url,params=params);print(label,str(d)[:120],flush=True)
    for label,url in [('delegation_subgraph','https://api.thegraph.com/subgraphs/name/snapshot-labs/snapshot'),('rental_subgraph','https://subgraph.decentraland.org/rentals-ethereum-mainnet'),('marketplace_subgraph','https://subgraph.decentraland.org/marketplace')]:
        d=e.fetch(label,url,'POST',{'query':'{ __typename }'});print(label,str(d)[:160],flush=True)
    rpc='https://eth.drpc.org'
    d=e.fetch('archive_chain_probe',rpc,'POST',{'jsonrpc':'2.0','id':1,'method':'eth_chainId','params':[]});print('rpc',d,flush=True)
    if d.get('result')!='0x1':return
    gov=json.loads((e.ROOT/'governance_collected.json').read_text(encoding='utf-8'))
    txs=sorted({tx.lower() for g in gov for tx in re.findall(r'0x[0-9a-fA-F]{64}',g.get('enacting_tx') or '')})
    payload=[{'jsonrpc':'2.0','id':i,'method':'eth_getTransactionReceipt','params':[tx]} for i,tx in enumerate(txs)]
    d=e.fetch('archive_execution_receipts',rpc,'POST',payload,timeout=60);print('receipts',len(d) if isinstance(d,list) else str(d)[:200],flush=True)
    payload=[{'jsonrpc':'2.0','id':i,'method':'eth_getTransactionByHash','params':[tx]} for i,tx in enumerate(txs)]
    d=e.fetch('archive_execution_transactions',rpc,'POST',payload,timeout=60);print('transactions',len(d) if isinstance(d,list) else str(d)[:200],flush=True)
    props=json.loads((e.ROOT/'snapshot_proposals_collected.json').read_text(encoding='utf-8'))
    blocks=sorted({int(p['snapshot']) for p in props if p['network']=='1' and p['snapshot']>0})
    receipts=json.loads(next(e.RAW.glob('archive_execution_receipts_*.json')).read_text(encoding='utf-8'))
    if isinstance(receipts,list):blocks=sorted(set(blocks)|{int(x['result']['blockNumber'],16) for x in receipts if x.get('result')})
    blockrows=[]
    for start in range(0,len(blocks),50):
        chunk=blocks[start:start+50];payload=[{'jsonrpc':'2.0','id':j,'method':'eth_getBlockByNumber','params':[hex(block),False]} for j,block in enumerate(chunk)]
        d=e.fetch('archive_ethereum_blocks_'+str(start).zfill(5),rpc,'POST',payload,timeout=60)
        if isinstance(d,list):blockrows.extend(x['result'] for x in d if x.get('result'))
        print('blocks',start,len(blockrows),flush=True);time.sleep(.5)
    (e.ROOT/'ethereum_blocks_collected.json').write_text(json.dumps(blockrows),encoding='utf-8')

if __name__=='__main__':main()

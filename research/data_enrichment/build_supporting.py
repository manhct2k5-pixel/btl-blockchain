import enrich as e
import json,hashlib,datetime,re
import pandas as pd

log=pd.read_csv(e.LOG,keep_default_na=False)
def provenance(label):
    r=log.loc[log.label.eq(label)].iloc[-1].to_dict()
    return {'source_url':r['url'],'source_raw_file':r['raw_file'],'retrieved_at_utc':r['retrieved_at_utc'],'source_sha256':r['sha256']}
def getraw(label):return json.loads((e.ROOT/provenance(label)['source_raw_file']).read_text(encoding='utf-8'))
def iso(x):return datetime.datetime.fromtimestamp(int(x),datetime.timezone.utc).isoformat()

price=getraw('mana_yahoo')['chart']['result'][0]
ts=price['timestamp'];quote=price['indicators']['quote'][0];adj=price['indicators'].get('adjclose',[{}])[0].get('adjclose',[])
rows=[]
for i,t in enumerate(ts):
    rows.append({'timestamp':t,'timestamp_utc':iso(t),'date_utc':iso(t)[:10],'symbol':'MANA-USD','quote_currency':price['meta']['currency'],
      **{c:quote[c][i] for c in ['open','high','low','close','volume']},'adj_close':adj[i] if adj else None,
      'is_partial_daily_candle':iso(t)[:10]>=provenance('mana_yahoo')['retrieved_at_utc'][:10],**provenance('mana_yahoo')})
pd.DataFrame(rows).to_csv(e.ROOT/'mana_usd_daily.csv',index=False)
depth=getraw('mana_orderbook');book=[]
for side in ['bids','asks']:
    for level,(price,quantity) in enumerate(depth[side]):book.append({'symbol':'MANAUSDT','side':side,'level':level+1,'price_usdt':price,'quantity_mana':quantity,'last_update_id':depth['lastUpdateId'],**provenance('mana_orderbook')})
pd.DataFrame(book).to_csv(e.ROOT/'mana_orderbook_observation.csv',index=False)
members=getraw('published_members_json');memberrows=[dict(m,observation_basis='published current scores of selected past voters; not historical eligible population',**provenance('published_members_json')) for m in members]
for m in memberrows:
    for k,v in list(m.items()):
        if isinstance(v,(dict,list)):m[k+'_json']=json.dumps(v);del m[k]
pd.DataFrame(memberrows).to_csv(e.ROOT/'member_current_observations.csv',index=False)
edges=[]
for m in members:
    if m.get('delegate'):edges.append({'delegator':m['address'],'delegate':m['delegate'],'observation_type':'given_delegation_field',**provenance('published_members_json')})
    for delegator in m.get('delegators',[]):edges.append({'delegator':delegator,'delegate':m['address'],'observation_type':'received_delegators_field',**provenance('published_members_json')})
pd.DataFrame(edges).to_csv(e.ROOT/'delegation_current_observations.csv',index=False)
fin=getraw('published_financials_json')
pd.DataFrame([dict(f,evidence_level='published financial record; not independently verified payment',**provenance('published_financials_json')) for f in fin]).to_csv(e.ROOT/'financial_records.csv',index=False)
for label,collection in [('nft_sales','sales'),('land_rentals','rentals')]:
    out=[]
    for r in log.to_dict('records'):
        if not r['label'].startswith(label+'_page_'):continue
        d=json.loads((e.ROOT/r['raw_file']).read_text(encoding='utf-8'))
        for row in d.get('data',{}).get(collection,[]):
            row=dict(row)
            if 'nft' in row:row['nft_json']=json.dumps(row.pop('nft'))
            row.update(source_url=r['url'],source_raw_file=r['raw_file'],retrieved_at_utc=r['retrieved_at_utc'],source_sha256=r['sha256'],price_unit_status='raw integer; payment currency and unit must be verified before conversion')
            out.append(row)
    pd.DataFrame(out).to_csv(e.ROOT/(label+'.csv'),index=False)
# Store grant-request economics as requested amounts, not private benefits or payments.
archive=getraw('transparency_archive_proposals_json');gov=json.loads((e.ROOT/'governance_collected.json').read_text(encoding='utf-8'))
grants=[]
for basis,source,proposals in [('archive_2023',provenance('transparency_archive_proposals_json'),archive),('current_api',None,gov)]:
    for p in proposals:
        if p.get('type')!='grant':continue
        config=p.get('configuration',{});rsource=source
        if not rsource:
            rsource={'source_url':'https://governance.decentraland.org/api/proposals','source_raw_file':'governance_collected.json','retrieved_at_utc':log.loc[log.label.str.startswith('governance_page_'),'retrieved_at_utc'].max()}
        grants.append({'snapshot_id':p['snapshot_id'],'governance_proposal_id':p['id'],'basis':basis,'requested_size':config.get('size'),'funding':config.get('funding'),'payment_token':config.get('paymentToken'),'tier':config.get('tier'),'status':p['status'],'interpretation':'requested grant amount; not attacker payoff or independently confirmed disbursement',**rsource})
pd.DataFrame(grants).to_csv(e.ROOT/'grant_request_economics.csv',index=False)
# Link block headers to exact raw responses used for verification.
blocksources={}
receiptsources={}
for r in log.to_dict('records'):
    if not any(r['label'].startswith(x) for x in ['drpc_headers_','publicnode_headers_','retry_drpc_headers_','execution_missing_header_','drpc_receipt_']):continue
    d=json.loads((e.ROOT/r['raw_file']).read_text(encoding='utf-8'))
    for x in d if isinstance(d,list) else [d]:
        if x.get('result') and isinstance(x['result'],dict):
            pr={'raw_file':r['raw_file'],'url':r['url'],'retrieved_at_utc':r['retrieved_at_utc']}
            if 'number' in x['result']:blocksources[int(x['result']['number'],16)]=pr
            if 'transactionHash' in x['result']:receiptsources[x['result']['transactionHash'].lower()]=pr
for file in [e.ROOT/'proposal_metadata.csv',e.ROOT/'recent/proposal_metadata.csv']:
    d=pd.read_csv(file,keep_default_na=False,float_precision='round_trip')
    d['snapshot_block_source_raw_file']=[blocksources.get(b,{}).get('raw_file','') for b in d.snapshot_block]
    d['snapshot_block_source_url']=[blocksources.get(b,{}).get('url','') for b in d.snapshot_block]
    d.to_csv(file,index=False)
receipts=json.loads((e.ROOT/'execution_receipts_collected.json').read_text(encoding='utf-8'))
txs=json.loads((e.ROOT/'execution_transactions_collected.json').read_text(encoding='utf-8'))
txby={x['result']['hash'].lower():x['result'] for x in txs if x.get('result')}
blocks=json.loads((e.ROOT/'ethereum_blocks_collected.json').read_text(encoding='utf-8'));bm={int(x['number'],16):x for x in blocks}
recby={x['result']['transactionHash'].lower():x['result'] for x in receipts if x.get('result')}
erows=[]
for g in gov:
    for txhash in re.findall(r'0x[0-9a-fA-F]{64}',g.get('enacting_tx') or ''):
        rec=recby.get(txhash.lower());tx=txby.get(txhash.lower());block=int(rec['blockNumber'],16) if rec else None;b=bm.get(block)
        erows.append({'snapshot_id':g['snapshot_id'],'governance_proposal_id':g['id'],'enacting_tx_declared':txhash,'governance_status':g['status'],'governance_enacted_flag':g.get('enacted'),
          'receipt_found':bool(rec),'transaction_success':int(rec['status'],16)==1 if rec else None,'block_number':block,
          'block_timestamp_utc':iso(int(b['timestamp'],16)) if b else '',
          'transaction_to':tx['to'] if tx else '', 'gas_used':int(rec['gasUsed'],16) if rec else None,
          'effective_gas_price_wei':int(rec['effectiveGasPrice'],16) if rec and rec.get('effectiveGasPrice') else None,
          'governance_finish_at':g.get('finish_at'),'queue_time_verified':False,'timelock_duration_verified':False,
          'evidence_limit':'declared transaction and successful receipt do not establish all intended proposal actions or queue time',
          'receipt_source_file':receiptsources.get(txhash.lower(),{}).get('raw_file',''),'transaction_source_file':'execution_transactions_collected.json','block_source_file':blocksources.get(block,{}).get('raw_file',''),
          'source_url':receiptsources.get(txhash.lower(),{}).get('url',''),'retrieved_at_utc':receiptsources.get(txhash.lower(),{}).get('retrieved_at_utc','')})
pd.DataFrame(erows).to_csv(e.ROOT/'execution_observations.csv',index=False)
print('Supporting files:',len(rows),'price days',len(book),'book levels',len(edges),'delegation observations',len(fin),'financial records',len(erows),'execution links')

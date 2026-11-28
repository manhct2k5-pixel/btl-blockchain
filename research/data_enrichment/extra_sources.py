import enrich as e
import json,re,time,concurrent.futures
import pandas as pd

ps=json.loads((e.ROOT/'snapshot_proposals_collected.json').read_text(encoding='utf-8'))
missing=set(pd.read_csv(e.ROOT.parent/'audit_dao/unmatched_raw_votes.csv')['Snapshot ID'])
orphans=[]
def orphan(p):
    ids=re.findall(r'id=([0-9a-fA-F-]{36})',p['body'])
    if not ids:return {'snapshot_id':p['id'],'governance_id_from_body':'','api_result':'no_link'}
    ident=ids[-1];url='https://governance.decentraland.org/api/proposals/'+ident
    d=e.fetch('orphan_'+ident,url)
    time.sleep(.3)
    return {'snapshot_id':p['id'],'governance_id_from_body':ident,'api_result':'retrieved' if d.get('ok') else d.get('code',str(d)[:100]),'source_url':url}
with concurrent.futures.ThreadPoolExecutor(3) as pool:
    orphans=list(pool.map(orphan,[p for p in ps if p['id'] in missing]))
pd.DataFrame(orphans).to_csv(e.ROOT/'orphan_governance_lookup.csv',index=False)
print('orphans',pd.Series(x['api_result'] for x in orphans).value_counts().to_dict(),flush=True)
end=1794934799
for label,url,collection,fields,where in [
    ('nft_sales','https://subgraph.decentraland.org/marketplace','sales','id type buyer seller price timestamp txHash searchTokenId searchContractAddress searchCategory nft{id category contractAddress tokenId}',{'timestamp_gte':'1621814400','timestamp_lte':str(end),'searchCategory_in':['parcel','estate','ens']}),
    ('land_rentals','https://subgraph.decentraland.org/rentals-ethereum-mainnet','rentals','id contractAddress tokenId lessor tenant rentalDays startedAt endsAt pricePerDay isExtension rentalContractAddress',{'startedAt_gte':'1621814400','startedAt_lte':str(end)})]:
    meta=e.fetch(label+'_meta',url,'POST',{'query':'{_meta {block {number hash} hasIndexingErrors}}'})
    block=meta['data']['_meta']['block']['number'];rows=[];cursor='';page=0
    while True:
        filt=dict(where,id_gt=cursor)
        query='query($w:'+('Sale_filter' if collection=='sales' else 'Rental_filter')+'!,$b:Int!){'+collection+'(first:1000,where:$w,orderBy:id,orderDirection:asc,block:{number:$b}){'+fields+'}}'
        d=e.fetch(label+'_page_'+str(page),url,'POST',{'query':query,'variables':{'w':filt,'b':block}},timeout=50)
        if d.get('errors') or 'data' not in d:
            print('ERROR',label,str(d)[:500],flush=True);break
        batch=d['data'][collection];rows.extend(batch)
        print(label,page,len(rows),flush=True)
        if len(batch)<1000:break
        cursor=batch[-1]['id'];page+=1;time.sleep(.5)
    (e.ROOT/(label+'_collected.json')).write_text(json.dumps({'indexed_block':block,'data':rows,'complete':not d.get('errors') and 'data' in d and len(batch)<1000}),encoding='utf-8')

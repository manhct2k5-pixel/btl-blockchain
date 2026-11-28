import enrich as e
import json,time,datetime
import pandas as pd

API='https://hub.snapshot.org/graphql'
PF='id ipfs author created updated space{id} network symbol type title body discussion choices start end snapshot state strategies{name network params} validation{name params} plugins quorum quorumType scores scores_total scores_by_strategy scores_state votes flagged'
VF='id ipfs voter created choice vp vp_by_strategy vp_state proposal{id} space{id}'
CUTOFF=int(datetime.datetime(2026,11,17,23,59,59,tzinfo=datetime.timezone(datetime.timedelta(hours=7))).timestamp())
def gql(label,q):
    for attempt in range(3):
        d=e.fetch(label+('' if attempt==0 else '_retry'+str(attempt)),API,'POST',{'query':q},timeout=55)
        if d and 'data' in d and not d.get('errors'):return d['data']
        print('retry',label,str(d)[:300],flush=True);time.sleep(3+attempt*3)
    raise RuntimeError(label)

def main():
    # Read every original CSV to preserve the exact starting population and schemas.
    original=[]
    for p in (e.OLD/'data').rglob('*.csv'):
        d=pd.read_csv(p,keep_default_na=False,low_memory=False)
        original.append({'file':str(p.relative_to(e.OLD)),'rows':len(d),'columns':list(d)})
    (e.ROOT/'original_data_manifest.json').write_text(json.dumps(original,indent=2),encoding='utf-8')
    gv=[]
    for skip in range(0,10000,100):
        d=e.fetch(f'governance_page_{skip:05d}',f'https://governance.decentraland.org/api/proposals?limit=100&offset={skip}')
        assert d.get('ok') is True,d
        batch=d['data'];gv.extend(batch)
        print('governance',skip,len(batch),flush=True)
        if len(batch)<100:break
        time.sleep(.2)
    (e.ROOT/'governance_collected.json').write_text(json.dumps(gv),encoding='utf-8')
    pp=[]
    for skip in range(0,20000,1000):
        q='{proposals(first:1000,skip:'+str(skip)+',where:{space:"snapshot.dcl.eth",created_lte:'+str(CUTOFF)+'},orderBy:"created",orderDirection:asc){'+PF+'}}'
        d=gql(f'space_metadata_{skip:05d}',q)['proposals']
        pp.extend(d);print('space proposals',skip,len(d),flush=True)
        if len(d)<1000:break
        time.sleep(.7)
    v=pd.read_csv(e.OLD/'data/raw/votes.csv');p=pd.read_csv(e.OLD/'data/raw/proposals.csv')
    ids=set(v['Snapshot ID'])|set(p['Snapshot ID'])|{g['snapshot_id'] for g in gv}
    missing=sorted(ids-{d['id'] for d in pp})
    for i in range(0,len(missing),100):
        chunk=missing[i:i+100]
        d=gql(f'missing_metadata_{i:05d}','{proposals(first:100,where:{id_in:'+json.dumps(chunk)+'}){'+PF+'}}')['proposals']
        pp.extend(d);print('missing metadata',i,len(d),flush=True);time.sleep(.7)
    (e.ROOT/'snapshot_proposals_collected.json').write_text(json.dumps(pp),encoding='utf-8')
    # Grouped proposal-specific offset pagination. The request asks for id order;
    # inspected Hub code falls back to created ASC plus id ASC as a tiebreaker.
    # Never use created_gt alone: that can omit votes sharing a page-boundary second.
    ids=sorted(ids|{d['id'] for d in pp})
    groups=[ids[i:i+32] for i in range(0,len(ids),32)]
    todo=[(group,0) for group in groups];allv=[];pages=[]
    while todo:
        chunk=todo[:5];todo=todo[5:]
        q='{'+ ' '.join(f'p{i}:votes(first:1000,skip:{skip},where:{{proposal_in:'+json.dumps(group)+f',created_lte:{CUTOFF}'+'},orderBy:"id",orderDirection:asc){'+VF+'}' for i,(group,skip) in enumerate(chunk))+'}'
        label='votes_batch_'+str(len(pages)).zfill(5)
        data=gql(label,q)
        for i,(group,skip) in enumerate(chunk):
            rows=data['p'+str(i)];allv.extend(rows)
            pages.append({'snapshot_ids_json':json.dumps(group),'skip':skip,'rows':len(rows),'label':label})
            if len(rows)==1000:todo.append((group,skip+1000))
        print('votes',len(pages),'pages',len(allv),'rows; remaining',len(todo),flush=True)
        time.sleep(.75)
    (e.ROOT/'votes_collected.json').write_text(json.dumps(allv),encoding='utf-8')
    pd.DataFrame(pages).to_csv(e.ROOT/'vote_pagination_manifest.csv',index=False)
    print('DONE',len(pp),len(allv),len(gv),flush=True)

if __name__=='__main__':main()

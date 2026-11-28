import enrich as e
import json,pandas as pd

schema=next(e.RAW.glob('graphql_full_schema_*.json'))
s=json.loads(schema.read_text(encoding='utf-8'))['data']['__schema']['types']
print('vote fields', [x['name'] for t in s if t['name']=='Vote' for x in t['fields']])
repo=e.fetch('transparency_repo','https://api.github.com/repos/Decentraland-DAO/transparency')
branch=repo['default_branch']; tree=e.fetch('transparency_tree_'+branch,f'https://api.github.com/repos/Decentraland-DAO/transparency/git/trees/{branch}?recursive=1')
print('tree',tree.get('sha'),[x['path'] for x in tree.get('tree',[])])
for path in ['README.md','package.json']:
    d=e.fetch('transparency_'+path.replace('.','_'),f'https://raw.githubusercontent.com/Decentraland-DAO/transparency/{tree["sha"]}/{path}')
    print(path,str(d)[:15000])
r=pd.read_csv(e.ROOT.parent/'audit_dao/proposal_reconciliation.csv')
ids=list(dict.fromkeys([r.loc[r.votes_difference.idxmin(),'Snapshot ID'],r.loc[r.vp_difference.idxmin(),'Snapshot ID'],r.iloc[0]['Snapshot ID'],r.loc[r.votes_difference.eq(0)&r.observed_votes.gt(0),'Snapshot ID'].iloc[0],'QmfAdm4kP578M4VL9ENdZhW4wBt7FuRxQXX81drBNnQKUG',pd.read_csv(e.ROOT.parent/'audit_dao/unmatched_raw_votes.csv')['Snapshot ID'].iloc[0]]))
q='query { proposals(first:20,where:{id_in:'+json.dumps(ids)+'}) { id space{id} title created start end snapshot network type choices strategies{name network params} validation{name params} quorum quorumType state scores scores_total scores_by_strategy scores_state votes ipfs } }'
d=e.fetch('pilot_metadata','https://hub.snapshot.org/graphql','POST',{'query':q});print('pilot metadata',json.dumps(d,ensure_ascii=True)[:15000])
q='query {'+' '.join('p'+str(i)+': votes(first:1000,skip:0,where:{proposal:'+json.dumps(pid)+'},orderBy:"id",orderDirection:asc){id voter created choice vp vp_by_strategy vp_state proposal{id} ipfs}' for i,pid in enumerate(ids))+'}'
d=e.fetch('pilot_votes','https://hub.snapshot.org/graphql','POST',{'query':q});print('pilot votes', {k:len(v) for k,v in d.get('data',{}).items()},d.get('errors'))
(e.ROOT/'pilot_ids.json').write_text(json.dumps(ids,indent=2),encoding='utf-8')

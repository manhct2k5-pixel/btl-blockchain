import enrich as e
import json,pandas as pd

history=json.loads(next(e.RAW.glob('jobs_history_*.json')).read_text(encoding='utf-8'))
history+=json.loads(next(e.RAW.glob('outcome_history_*.json')).read_text(encoding='utf-8'))
rows=[]
for c in history:
    sha=c['sha'];date=c['commit']['committer']['date']
    path='src/entities/Proposal/outcome.ts' if date>='2023-02-27T18:56:02Z' else 'src/entities/Proposal/jobs.ts'
    url=f'https://raw.githubusercontent.com/decentraland/governance/{sha}/{path}'
    d=e.fetch('historical_rule_'+sha,url)
    text=d.get('_text','')
    rows.append({'commit':sha,'commit_date_utc':date,'path':path,'source_url':url,'source_status':'retrieved' if text else 'unavailable','message':c['commit']['message'],'deployment_verified':False})
    print(date,sha[:8],text[:70].replace('\n',' '),flush=True)
pd.DataFrame(rows).drop_duplicates('commit').sort_values('commit_date_utc').to_csv(e.ROOT/'rule_source_versions.csv',index=False)
# Historical strategy implementations and vote-change semantics.
extra=[('snapshot_hub_repo','https://api.github.com/repos/snapshot-labs/snapshot-hub'),
 ('snapshot_strategies_repo','https://api.github.com/repos/snapshot-labs/snapshot-strategies'),
 ('snapshot_vote_docs','https://raw.githubusercontent.com/snapshot-labs/snapshot-docs/master/user-guides/voting/vote.md'),
 ('snapshot_change_vote_docs','https://docs.snapshot.box/user-guides/voting'),
 ('governance_current_outcome','https://raw.githubusercontent.com/decentraland/governance/master/src/entities/Proposal/outcome.ts')]
for label,url in extra:
    d=e.fetch(label,url);print(label,str(d)[:100],flush=True)

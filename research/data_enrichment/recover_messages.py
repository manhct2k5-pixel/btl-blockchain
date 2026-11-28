import enrich as e
import json,time,datetime
import pandas as pd

old=pd.read_csv(e.OLD/'data/raw/proposals.csv')
since=int(pd.to_datetime(old.loc[old.Status.eq('active'),'Started'],utc=True).min().timestamp())
until=1682850399
messages=[]
for skip in range(0,20000,1000):
    q='{messages(first:1000,skip:'+str(skip)+',where:{space:"snapshot.dcl.eth",type:"vote",timestamp_gte:'+str(since)+',timestamp_lte:'+str(until)+'},orderBy:"mci",orderDirection:asc){mci id ipfs address timestamp space type}}'
    d=e.fetch('historical_vote_messages_'+str(skip),'https://hub.snapshot.org/graphql','POST',{'query':q})
    if d.get('errors') or 'data' not in d:print(d,flush=True);break
    batch=d['data']['messages'];messages.extend(batch)
    print('messages',skip,len(messages),flush=True)
    if len(batch)<1000:break
    time.sleep(.8)
(e.ROOT/'historical_vote_messages_collected.json').write_text(json.dumps(messages),encoding='utf-8')
current=json.loads((e.ROOT/'votes_collected.json').read_text(encoding='utf-8'));currentids={v['id'] for v in current}
superseded=[m for m in messages if m['id'] not in currentids]
print('not current',len(superseded),flush=True)
for i,m in enumerate(superseded):
    d=e.fetch('superseded_message_'+m['id'],'https://ipfs.io/ipfs/'+m['ipfs'],timeout=25)
    print('message body',i,str(d)[:100],flush=True);time.sleep(.4)


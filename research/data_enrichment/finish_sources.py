import enrich as e
import json

d=e.fetch('mana_decimals','https://eth.drpc.org','POST',{'jsonrpc':'2.0','id':1,'method':'eth_call','params':[{'to':'0x0f5d2fb29fb7d3cfee444a200298f468908cc942','data':'0x313ce567'},'latest']})
print('mana decimals',d,flush=True)
tree=e.fetch('snapshot_hub_tree','https://api.github.com/repos/snapshot-labs/snapshot-hub/git/trees/master?recursive=1')
sha=tree.get('sha')
if sha:
    for path in ['src/graphql/operations/vote.ts','src/graphql/operations/votes.ts']:
        d=e.fetch('hub_'+path.replace('/','_').replace('.','_'),f'https://raw.githubusercontent.com/snapshot-labs/snapshot-hub/{sha}/{path}')
        print(path,str(d)[:2500],flush=True)
d=e.fetch('messages_recent_probe','https://hub.snapshot.org/graphql','POST',{'query':'{messages(first:1,where:{space:"snapshot.dcl.eth"},orderBy:"mci",orderDirection:desc){mci id ipfs timestamp type}}'})
print('message recent availability',d,flush=True)
blocks=json.loads((e.ROOT/'ethereum_blocks_collected.json').read_text(encoding='utf-8'));have={int(b['number'],16) for b in blocks}
receipts=json.loads((e.ROOT/'execution_receipts_collected.json').read_text(encoding='utf-8'))
missing={int(x['result']['blockNumber'],16) for x in receipts if x.get('result')}-have
for block in missing:
    d=e.fetch('execution_missing_header_'+str(block),'https://eth.drpc.org','POST',{'jsonrpc':'2.0','id':block,'method':'eth_getBlockByNumber','params':[hex(block),False]})
    if d.get('result'):blocks.append(d['result'])
print('execution missing headers attempted',len(missing),flush=True)
(e.ROOT/'ethereum_blocks_collected.json').write_text(json.dumps(blocks),encoding='utf-8')

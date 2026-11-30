"""Read-only recovery probe for the actual 2020 Aragon application addresses."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
import json
import re
from .common import OUT,fetch,dump,table,sha
from .sources import git


def main():
    commit=git('rev-parse','5931210').strip()
    sources={}
    dest=OUT/'data/aragon_2020';dest.mkdir(exist_ok=True)
    for path in ('src/modules/app/types.ts','src/modules/organization/types.ts','src/modules/common/contracts.ts'):
        text=git('show',commit+':'+path);sources[path]=text
        (dest/path.split('/')[-2]).mkdir(exist_ok=True)
        p=dest/path.split('/')[-2]/path.split('/')[-1];p.write_text(text,encoding='utf-8')
    app=sources['src/modules/app/types.ts']
    matches=re.findall(r'export const (\w+)\s*=\s*\{\s*\[Network.MAINNET\]:\s*[\x27\x22](0x[0-9a-fA-F]{40})',app)
    table('Aragon_2020_Contract_Sources',[dict(app=name,address=address,commit=commit,
        source_url=f'https://github.com/decentraland/governance/blob/{commit}/src/modules/app/types.ts') for name,address in matches])
    graph='https://api.thegraph.com/subgraphs/name/aragon/aragon-mainnet'
    fetch('aragon_legacy_graph',graph,dict(query='{organizations(first:5){id}}'))
    # Block number is a probe only: its timestamp must be read and verified before
    # any response can be labeled as a 2020 chain observation.
    target_block=hex(11565000)
    addresses=dict(matches)
    community=addresses.get('COMMUNITY')
    batch=[dict(jsonrpc='2.0',id=1,method='eth_getBlockByNumber',params=[target_block,False])]
    if community:batch.append(dict(jsonrpc='2.0',id=2,method='eth_getCode',params=[community,target_block]))
    batch.append(dict(jsonrpc='2.0',id=3,method='web3_sha3',params=['0x'+b'votesLength()'.hex()]))
    urls=['https://ethereum-rpc.publicnode.com','https://eth.llamarpc.com']
    with ThreadPoolExecutor(max_workers=2) as pool:
        responses=list(pool.map(lambda u:fetch('aragon_rpc_probe',u,batch),urls))
    probes=[]
    for url,body in zip(urls,responses):
        if not body:probes.append(dict(url=url,status='unavailable'));continue
        try:obj=json.loads(body)
        except ValueError:probes.append(dict(url=url,status='non_json'));continue
        probes.append(dict(url=url,response=obj,status='retained_for_inspection'))
        if not isinstance(obj,list):continue
        by={r['id']:r for r in obj}
        block=by.get(1,{}).get('result')
        selector=by.get(3,{}).get('result')
        if community and block and selector and by.get(2,{}).get('result') not in ('0x',None):
            stamp=int(block['timestamp'],16)
            if datetime.fromtimestamp(stamp,timezone.utc).year!=2020:continue
            call=dict(jsonrpc='2.0',id=4,method='eth_call',params=[dict(to=community,data=selector[:10]),target_block])
            result=fetch('aragon_votes_length',url,call)
            if result:dump(dest/'votes_length_response.json',json.loads(result))
    dump(OUT/'logs/ARAGON_2020_PROBE.json',dict(source_commit=commit,contract_addresses=addresses,block_probe=target_block,
         probes=probes,transaction_or_vote_sent=False,historical_voter_records_recovered=False,
         note='Aragon vote semantics differ from Snapshot absolute Yes quorum. No fabricated 2020 ballots.'))
    print('Aragon addresses recovered',len(matches),'RPC probes completed',flush=True)


if __name__=='__main__':main()

"""Collect primary evidence, full Git source history and conservative rule registry."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
import json
import re
import subprocess
from pathlib import Path
from .common import ROOT,OUT,V1,DATA,GIT,load,dump,table,fetch,setup,sha


def git(*args):
    return subprocess.check_output(['git','-C',str(GIT),*args],text=True,encoding='utf-8',errors='replace')


def main():
    setup()
    urls={
      'committee16':'https://decentraland.org/blog/project-updates/dao-committee-report-16-2',
      'poi_thread':'https://forum.decentraland.org/t/24018.json',
      'governance_docs':'https://docs.decentraland.org/dao/dao/what-can-you-do-with-the-dao',
      'userguide':'https://docs.decentraland.org/dao/dao-userguide',
      'aragon_2020':'https://decentraland.org/blog/announcements/the-decentraland-dao-explained/',
      'committee1':'https://decentraland.org/blog/project-updates/dao-committee-report-1',
      'deployments':'https://api.github.com/repos/decentraland/governance/deployments?per_page=100',
      'releases':'https://api.github.com/repos/decentraland/governance/releases?per_page=100',
      'tags':'https://api.github.com/repos/decentraland/governance/tags?per_page=100',
      'transparency_tree':'https://api.github.com/repos/Decentraland-DAO/transparency/git/trees/main?recursive=1',
      'deploy_runs':'https://api.github.com/repos/decentraland/governance/actions/workflows/deploy.yml/runs?per_page=100',
      'archive2020':'https://web.archive.org/cdx/search/cdx?url=governance.decentraland.org/&output=json&filter=statuscode:200&filter=mimetype:text/html&from=2020&to=2020&collapse=timestamp:6',
    }
    with ThreadPoolExecutor(max_workers=6) as pool:
        list(pool.map(lambda item:fetch(*item),urls.items()))
    # Request link pagination, retaining all retrieved responses; not just the first page.
    for label in ('deployments','releases','tags','deploy_runs'):
        metas=list((OUT/'data/raw').glob(label+'_*.meta.json'))
        visited=set()
        while metas:
            m=load(metas.pop(0));url=m['url']
            if url in visited:continue
            visited.add(url)
            link=m.get('link_header') or ''
            next_url=re.search(r'<([^>]+)>; rel="next"',link)
            if next_url:
                fetch(label,next_url[1])
                metas=[p for p in (OUT/'data/raw').glob(label+'_*.meta.json') if load(p)['url'] not in visited]
    # Successful CI alone is insufficient: deployment evidence must bind prod configuration.
    dep_records=[]
    status_access_blocked=any(load(p).get('http_status') in (401,403,429) for p in (OUT/'data/raw').glob('deployment_status_*.meta.json'))
    for p in (OUT/'data/raw').glob('deployments_*.body'):
        try:items=json.loads(p.read_text(encoding='utf-8'))
        except ValueError:continue
        if not isinstance(items,list):continue
        for d in items:
            body=None if status_access_blocked else fetch('deployment_status_'+str(d['id']),d['statuses_url']+'?per_page=100')
            if body is None:status_access_blocked=True
            status=json.loads(body) if body else []
            dep_records.append(dict(id=d['id'],created_at=d['created_at'],sha=d['sha'],environment=d['environment'],
                                    statuses=json.dumps(status),configuration_bound=False,
                                    A_eligible=False,reason='Need executed artifact and historical config binding, not merely deployment status'))
    table('Deployment_Evidence',dep_records,columns=None if dep_records else ['id','created_at','sha','environment','A_eligible','reason'])
    history=[]
    master_ancestors=set(git('rev-list','HEAD').splitlines())
    for source in ('src/entities/Proposal/jobs.ts','src/entities/Proposal/outcome.ts','src/entities/Proposal/outcomeUtils.ts','.env.example','.github/workflows/deploy.yml'):
        output=git('log','--all','--format=%H%x09%cI%x09%s','--',source)
        for line in output.splitlines():
            commit,date,message=line.split('\t',2)
            history.append(dict(commit=commit,date=date,path=source,message=message,ancestor_of_master=commit in master_ancestors,
                                branch_scope='master ancestry' if commit in master_ancestors else 'other branch; no production inference'))
    table('Git_Rule_History',history)
    dest=OUT/'data/git_sources';dest.mkdir(exist_ok=True)
    selected=[('HEAD','src/entities/Proposal/outcome.ts'),('HEAD','.github/workflows/deploy.yml'),
              ('4a5e4078','src/entities/Proposal/jobs.ts'),('4a5e4078','.env.example'),
              ('8aa5fa4','src/entities/Proposal/outcome.ts'),('8aa5fa4^','src/entities/Proposal/outcome.ts'),
              ('HEAD','src/entities/Proposal/outcomeUtils.ts')]
    refs=[]
    for revision,path in selected:
        commit=git('rev-parse',revision).strip()
        p=dest/f'{commit}_{Path(path).name}'
        p.write_text(git('show',commit+':'+path),encoding='utf-8')
        refs.append(dict(commit=commit,path=path,file=p.relative_to(OUT).as_posix(),sha256=sha(p),
                         ancestor_of_master=commit in master_ancestors,
                         url=f'https://github.com/decentraland/governance/blob/{commit}/{path}'))
    table('Git_Source_Artifacts',refs)
    # Verify implementation statements before constructing any outcome comparison.
    report=fetch('committee16',urls['committee16']).decode('utf-8')
    assert 'completed roll-out' in report and '500k' in report
    forum=json.loads(fetch('poi_thread',urls['poi_thread']))
    posts=forum['post_stream']['posts']
    confirmations=[p for p in posts if 'has been implemented' in p['cooked'] and p['username']=='ginoct']
    assert len(confirmations)==1
    confirmed=confirmations[0]['created_at']
    cutoff=load(DATA/'MANIFEST.json')['config']['cutoff_utc']
    rules=[dict(rule_id='B-POI-500K-2025',effective_lower_bound=confirmed,effective_upper_bound=cutoff,
                proposal_types='poi',majority='Yes > No (abstain excluded)',threshold=500000,
                additional_conditions='standard binary choices; stored threshold must match; administrative actions separated',
                sources=urls['poi_thread']+';'+refs[0]['url']+';https://governance.decentraland.org/api/proposals',
                confidence='B',timing_semantics='Implemented by confirmation timestamp; earlier approval does not define start'),
           dict(rule_id='B-THREE-STAGE-2022-DRAFT',effective_lower_bound='2022-02-07T03:00:01Z',effective_upper_bound='2023-02-27T18:56:02Z',
                proposal_types='draft',majority='Yes > No',threshold=1000000,
                additional_conditions='binary choices; stored threshold matches; stop before source regime transition',
                sources=urls['committee16']+';'+refs[2]['url']+';https://governance.decentraland.org/api/proposals',
                confidence='B',timing_semantics='Rollout known complete by report; approval 2021-12-20 is not deployment date'),
           dict(rule_id='B-THREE-STAGE-2022-GOV',effective_lower_bound='2022-02-07T03:00:01Z',effective_upper_bound='2023-02-27T18:56:02Z',
                proposal_types='governance',majority='Yes > No',threshold=6000000,
                additional_conditions='binary choices; stored threshold matches; stop before source regime transition',
                sources=urls['committee16']+';'+refs[2]['url']+';https://governance.decentraland.org/api/proposals',
                confidence='B',timing_semantics='Conservative report bound'),
           dict(rule_id='C-POLL-500K-PROMOTION',effective_lower_bound='2022-02-07T03:00:01Z',effective_upper_bound=cutoff,
                proposal_types='poll',majority='poll promotion may occur without majority; do not equate to QC1 M0',threshold=500000,
                additional_conditions='promotion and pure vote outcome differ; outside verified QC1 sample',
                sources=urls['committee16']+';'+urls['governance_docs'],confidence='C',timing_semantics='Threshold confirmed, outcome semantics not fully bound'),
           dict(rule_id='C-OTHER-API',effective_lower_bound='2021-01-01T00:00:00Z',effective_upper_bound=cutoff,
                proposal_types='other',majority='candidate code only',threshold=None,additional_conditions='No historical config/deployment binding',
                sources='https://governance.decentraland.org/api/proposals',confidence='C',timing_semantics='No deployment inference from outcome match')]
    for rule in rules:
        rule['threshold_comparison']=('Math.round(winning Yes VP) >= stored T; strict raw Yes > No' if rule['rule_id']=='B-POI-500K-2025'
                                      else 'Raw winning Yes VP >= stored T for supported binary rule')
    registry=table('GOVERNANCE_RULE_REGISTRY',rules)
    registry.to_csv(OUT/'GOVERNANCE_RULE_REGISTRY.csv',index=False,encoding='utf-8-sig')
    decision_path=OUT/'configs/EVIDENCE_DECISION_LOCK.json'
    if decision_path.exists():
        assert load(decision_path)['registry_sha256']==sha(OUT/'GOVERNANCE_RULE_REGISTRY.csv'), 'Registry source changed: create a new evidence version'
    else:dump(decision_path,dict(recorded_utc=datetime.now(timezone.utc).isoformat(),
         registry_sha256=sha(OUT/'GOVERNANCE_RULE_REGISTRY.csv'),selected_before_replay=True,
         A_rules=0,B_rules=3,poi_confirmation_post=confirmations[0]['post_number'],poi_confirmation_timestamp=confirmed,
         source_history_fix='Full Git includes an unmerged November 2025 branch; do not infer a V1 master-history omission or deployment from it',
         poll_exclusion='Policy promotion threshold is not synonymous with acceptance; exclude from B QC1'))
    all_sources=[load(p) for p in (OUT/'data/raw').glob('*.meta.json')]
    table('Data_Sources',all_sources)
    dump(OUT/'logs/SOURCE_COLLECTION.json',dict(records=len(all_sources),http_statuses={str(code):sum(r['http_status']==code for r in all_sources) for code in set(r['http_status'] for r in all_sources)},
         full_git_head=git('rev-parse','HEAD').strip(),github_deployments=len(dep_records),aragon2020_data_recovered=False))
    print('Registry written before replay; source records',len(all_sources),flush=True)


if __name__=='__main__':main()

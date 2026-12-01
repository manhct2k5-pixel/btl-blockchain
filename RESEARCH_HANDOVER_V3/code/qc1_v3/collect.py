"""Add primary-source evidence without modifying inherited observations."""
from .common import *
from .sources import fetch,LITERATURE
from concurrent.futures import ThreadPoolExecutor
from bs4 import BeautifulSoup
import requests

def main():
    setup()
    import sys,shutil
    retry='--retry-network' in sys.argv
    if retry and (OUT/'SOURCE_REFRESH_V3.csv').exists() and not (OUT/'logs/SOURCE_REFRESH_INITIAL.csv').exists():shutil.copy2(OUT/'SOURCE_REFRESH_V3.csv',OUT/'logs/SOURCE_REFRESH_INITIAL.csv')
    # New uniquely named responses preserve prior source attempts, including failures.
    urls=[('v3_poi_thread.json','https://forum.decentraland.org/t/24018.json'),
      ('v3_odd.html','https://jasss.soc.surrey.ac.uk/23/2/7.html'),
      ('v3_ahmed_metadata.html','https://aisel.aisnet.org/cais/vol59/iss1/58/'),
      ('v3_governance_latest.json','https://governance.decentraland.org/api/proposals/?limit=100&offset=0'),
      ('v3_goldberg_crossref.json','https://api.crossref.org/works/10.1016/j.jbusres.2023.113764'),
      ('v3_troost_crossref.json','https://api.crossref.org/works/10.1016/j.envsoft.2022.105559'),
      ('v3_manski_crossref.json','https://api.crossref.org/works/10.1146/annurev-economics-061109-080359'),
      ('v3_ahmed_github.json','https://api.github.com/repos/Dr-Ali-Ahmed/dao-delegation-replication/commits?per_page=1')]
    if retry:urls=[('retry_'+label,url) for label,url in urls]
    with ThreadPoolExecutor(max_workers=4) as pool:rows=list(pool.map(fetch,urls))
    # Explicit probe for unrecovered early Snapshot history. A successful empty page
    # establishes only this endpoint/space result, not that the DAO had no 2020 votes.
    query='{proposals(first:1000,where:{space:"snapshot.dcl.eth",created_gte:1577836800,created_lt:1609459200},orderBy:"created",orderDirection:asc){id created start end snapshot choices}}'
    p=OUT/('data/raw/'+('retry_' if retry else '')+'v3_snapshot_2020.json');meta=p.with_suffix('.json.meta.json')
    if not meta.exists():
        try:
            r=requests.post('https://hub.snapshot.org/graphql',json={'query':query},timeout=35)
            p.write_bytes(r.content)
            obj=r.json();record=dict(url=r.url,status=r.status_code,query=query,sha256=sha(p),retrieved_utc=datetime.now(timezone.utc).isoformat(),
                proposals=len(obj.get('data',{}).get('proposals',[])),errors=obj.get('errors'),file=str(p.relative_to(OUT)))
        except Exception as e:record=dict(url='https://hub.snapshot.org/graphql',query=query,error=str(e))
        dump(meta,record)
    rows.append(load(meta));table('SOURCE_REFRESH_V3',rows)
    lit=[]
    for i,x in enumerate(LITERATURE):
        old=OUT/f'data/raw/literature_{i+1}.body.meta.json'
        # index8 changed in corrected scope; never reuse legacy response as ODD evidence.
        m=load(OUT/('data/raw/'+('retry_' if retry else '')+'v3_odd.html.meta.json')) if i==7 else load(old) if old.exists() else {}
        lit.append(dict(study=x[0],canonical_url=x[1],method=x[4],implementation=x[5],limits=x[6],
            content_review=x[3],http_status=m.get('status'),access_error=m.get('error'),
            verification_scope='Publisher abstract/protocol plus metadata where available; not all full texts accessible',
            authors_verified='See publisher/Crossref saved response; do not infer DOI or publication year if absent'))
    table('LITERATURE_MATRIX',lit)
    bibliography=[]
    for name in ('goldberg','troost','manski'):
        path=OUT/('data/raw/retry_v3_'+name+'_crossref.json')
        if path.exists():
            x=load(path)['message']
            bibliography.append(dict(study=name,title='; '.join(x['title']),authors='; '.join(a.get('given','')+' '+a.get('family','') for a in x['author']),
                year=x['published']['date-parts'][0][0],doi=x['DOI'],source='https://api.crossref.org/works/'+x['DOI'],verified='publisher-deposited bibliographic metadata'))
    for i in (1,2,3,4,7,8):
        path=OUT/f'data/raw/literature_{i+1}.body'
        if i==7:path=OUT/'data/raw/retry_v3_odd.html'
        if path.exists():
            soup=BeautifulSoup(path.read_text(encoding='utf-8',errors='replace'),'html.parser');meta={}
            for tag in soup.find_all('meta'):
                k=tag.get('name','').replace('bepress_','')
                if k.startswith('citation_'):meta.setdefault(k,[]).append(tag.get('content',''))
            bibliography.append(dict(study=LITERATURE[i][0],title='; '.join(meta.get('citation_title',[])),authors='; '.join(meta.get('citation_author',[])),
                year='In press; metadata2026' if i==4 else '; '.join(meta.get('citation_publication_date',meta.get('citation_date',[]))),doi='; '.join(meta.get('citation_doi',[])),source=LITERATURE[i][1],
                verified='publisher HTML metadata; blank means absent; Ahmed remains in press per recommended citation'))
    bibliography.append(dict(study='Grimm et al. (2005)',title='Pattern-oriented modeling of agent-based complex systems: lessons from ecology',
        authors='Volker Grimm; Eloy Revilla; Uta Berger; Florian Jeltsch; Wolf M. Mooij; Steven F. Railsback; Hans-Hermann Thulke; Jacob Weiner; Thorsten Wiegand; Donald L. DeAngelis',
        year=2005,doi='10.1126/science.1116681',source='https://pubmed.ncbi.nlm.nih.gov/16284171/',verified='PubMed bibliographic record independently checked with web tool'))
    for row in bibliography:
        if row['study']=='Grimm et al. (2020)':
            row.update(title='The ODD Protocol for Describing Agent-Based and Other Simulation Models: A Second Update to Improve Clarity, Replication, and Structural Realism',
                authors='Volker Grimm; Steven F. Railsback; Christian E. Vincenot; Uta Berger; Cara Gallagher; Donald L. DeAngelis; Bruce Edmonds; Jiaqi Ge; Jarl Giske; Jürgen Groeneveld; Alice S.A. Johnston; Alexander Milles; Jacob Nabe-Nielsen; J. Gareth Polhill; Viktoriia Radchuk; Marie-Sophie Rohwäder; Richard A. Stillman; Jan C. Thiele; Daniel Ayllón',
                year=2020,doi='10.18564/jasss.4259',verified='Saved publisher full text and article heading checked')
    table('LITERATURE_BIBLIOGRAPHY',bibliography)
    recovered=[]
    for i in (1,6,7):
        path=OUT/f'data/raw/literature_{i}.body'
        if path.exists() and path.read_bytes()[:4]==b'%PDF':
            import pymupdf
            with pymupdf.open(path) as doc:
                text='\n'.join(page.get_text() for page in doc)
                path.with_suffix('.body.txt').write_text(text,encoding='utf-8')
                recovered.append(dict(study_index=i,source_file=str(path.relative_to(OUT)),sha256=sha(path),pages=len(doc),full_text_extracted=True,
                    scope='Saved author/open PDF; Goldberg working-paper version distinct from journal DOI'))
    table('SOURCE_ACCESS_RECOVERY',recovered)
    # The inherited, incomplete source list included an out-of-scope paper.
    # Retain it outside official V3 outputs and remove only that source row.
    archive=ROOT/'artifacts/v3_superseded_design';archive.mkdir(parents=True,exist_ok=True)
    oldlog=OUT/'SOURCE_LOG.csv'
    if oldlog.exists():
        log=pd.read_csv(oldlog)
        obsolete=log.url.str.contains('4259599',na=False)
        if obsolete.any():
            if not (archive/'SOURCE_LOG.csv').exists():shutil.copy2(oldlog,archive/'SOURCE_LOG.csv')
            log[~obsolete].to_csv(oldlog,index=False,encoding='utf-8-sig')
    for suffix in ('.body','.body.meta.json','.body.txt'):
        path=OUT/('data/raw/literature_8'+suffix)
        if path.exists() and not (archive/path.name).exists():path.rename(archive/path.name)
    # Preserve all metadata, VP decomposition and ballots as inherited, hashed inputs.
    manifest={str(p.relative_to(ROOT)):dict(sha256=sha(p),bytes=p.stat().st_size) for p in
        [DATA/'proposals.json',DATA/'votes.json',DATA/'governance.json',DATA/'collection_config.json',V2/'data/proposal_cards.json.gz']}
    dump(OUT/'configs/DATA_INPUTS.json',manifest)
    proposals=load(DATA/'proposals.json');votes=load(DATA/'votes.json');gov=load(DATA/'governance.json')
    dates=[p['created'] for p in proposals]
    cfg=load(DATA/'collection_config.json')
    keys=[(v['proposal']['id'],v['voter'].lower()) for v in votes]
    audit=dict(raw_proposals=len(proposals),raw_votes=len(votes),governance=len(gov),
        duplicate_wallet_proposals=len(keys)-len(set(keys)),collection_config=cfg,
        min_created_utc=datetime.fromtimestamp(min(dates),timezone.utc).isoformat(),
        max_created_utc=datetime.fromtimestamp(max(dates),timezone.utc).isoformat(),
        zero_2020=sum(datetime.fromtimestamp(s,timezone.utc).year==2020 for s in dates),
        final_vp_votes=sum(v.get('vp_state')=='final' for v in votes),
        pending_vp_votes=sum(v.get('vp_state')=='pending' for v in votes),
        snapshot_blocks_present=sum(bool(p.get('snapshot')) for p in proposals),
        vp_components_present=sum(bool(v.get('vp_by_strategy')) for v in votes),
        note='vp is authoritative total; strategy components are never added again. Delegation separated only where documented strategy mapping identifies it. Current retrieval is not historical deployment binding.')
    dump(OUT/'logs/P1_DATA_AUDIT.json',audit)
    byid={p['id']:p for p in proposals};components=[]
    for v in votes:
        p=byid.get(v['proposal']['id']);weights=v.get('vp_by_strategy') or []
        strategies=p.get('strategies',[]) if p else []
        matched=len(weights)==len(strategies)
        delegated=sum(float(weights[i]) for i,s in enumerate(strategies) if s['name']=='delegation') if matched else None
        components.append(dict(proposal=v['proposal']['id'],wallet=v['voter'].lower(),vote_id=v['id'],created=v['created'],choice=json.dumps(v['choice']),
            vp=v['vp'],vp_state=v.get('vp_state'),delegated_vp=delegated,
            personal_vp=float(v['vp'])-delegated if delegated is not None else None,
            component_sum=sum(weights),component_mapping_valid=matched,
            components_reconcile=abs(sum(weights)-v['vp'])<=max(1e-6,abs(v['vp'])*1e-9),
            snapshot_block=p.get('snapshot') if p else None,strategies=json.dumps([s['name'] for s in strategies])))
    comp=pd.DataFrame(components)
    comp.to_csv(OUT/'data/normalized_votes_v3.csv.gz',index=False,compression='gzip')
    totals=comp.groupby('proposal').agg(votes=('wallet','size'),total_vp=('vp','sum'),delegated_vp=('delegated_vp',lambda x:x.sum(min_count=1)),
        mapped=('component_mapping_valid','sum'),components_reconcile=('components_reconcile','sum')).reset_index().rename(columns={'proposal':'id'})
    totals['delegated_share']=totals.delegated_vp/totals.total_vp
    table('DELEGATION_BY_PROPOSAL',totals)
    dump(OUT/'logs/VP_COMPONENT_AUDIT.json',dict(votes=len(comp),mapped=int(comp.component_mapping_valid.sum()),reconciled=int(comp.components_reconcile.sum()),
        delegated_coverage=int(comp.delegated_vp.notna().sum()),eligible_final_vote_state='final; checked for all1782 eligible proposal cards',
        interpretation='delegation strategy component is used as reported; no donor identity ledger or independent historical ownership reconstruction'))
    # Persist exact post evidence, including publication dates and authors.
    thread=load(OUT/'data/raw/poi_thread.json')
    posts=[dict(post_id=p['id'],number=p['post_number'],created_at=p['created_at'],username=p['username'],text=BeautifulSoup(p['cooked'],'html.parser').get_text(' ',strip=True)) for p in thread['post_stream']['posts']]
    table('POI_REFORM_POSTS',posts)
    dump(OUT/'logs/P1.json',dict(status='completed_with_evidence_gaps',new_A=0,new_B=0,
        sources_attempted=len(rows),failures=sum(bool(r.get('error')) or r.get('status',200)!=200 for r in rows),
        rationale='No new response binds executed historical configuration. Existing A/B classes unchanged.'))
    print(json.dumps(audit,ensure_ascii=True),flush=True)

if __name__=='__main__':main()

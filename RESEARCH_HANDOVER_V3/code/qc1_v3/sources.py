"""Primary sources retained with response hashes; no remote code is executed."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
import requests, subprocess, shutil, re
from bs4 import BeautifulSoup
from .common import *

LITERATURE=[
('Goldberg & Schär (2023)','https://doi.org/10.1016/j.jbusres.2023.113764','https://golmit.github.io/assets/pdf/governance.pdf','Empirical Decentraland voting concentration; author working paper checked, journal DOI metadata distinct.','Ballot concentration','VP shares/HHI/Nakamoto per proposal','Wallets do not identify owners; working paper may differ from journal'),
('Appel & Grennan (2023)','https://www.aeaweb.org/articles?id=10.1257/pandp.20231119','https://www.aeaweb.org/articles?id=10.1257/pandp.20231119','Publisher abstract: control examined across 151 DAOs and 10639 proposals.','Decision control','Withdrawal counterfactual distinct from VP holdings','Our largest-wallet indicator is not their full control estimator'),
('Peña Calvín et al. (2025)','https://aisel.aisnet.org/hicss-58/dg/digital_democracy/2/','https://aisel.aisnet.org/hicss-58/dg/digital_democracy/2/','Publisher abstract distinguishes concentrated holdings from limited exercise of votes.','Separate held/exercised/outcome power','Separate observed VP, usage and pivotality','No causal QC1 response identified'),
('Lu et al. (2023)','https://aisel.aisnet.org/pacis2023/159/','https://aisel.aisnet.org/pacis2023/159/','Publisher abstract describes ERGM participation analysis and unequal activity.','Agent heterogeneity','Wallet participation/recency/choice histories','V3 does not reproduce their ERGM or infer causal wealth effects'),
('Ahmed (in press; checked 2026-12-01)','https://aisel.aisnet.org/cais/vol59/iss1/58/','https://aisel.aisnet.org/cais/vol59/iss1/58/','Publisher abstract links delegated VP and leading-outcome alignment. Replication Stata sources inspected.','Delegation and information timing','Retain VP components; simulated current tally only','Association does not estimate response to alpha; do not import coefficients'),
('Troost et al. (2023)','https://doi.org/10.1016/j.envsoft.2022.105559','https://literatur.thuenen.de/digbib_extern/dn065643.pdf','Open paper gives a twelve-step context-adequacy protocol.','Validity tied to purpose and premises','Separate exact mechanical, predictive and conditional scenario claims','New narrower gate does not repair failed V2 global forecasting'),
('Grimm et al. (2005)','https://pubmed.ncbi.nlm.nih.gov/16284171/','https://todd.bendor.org/upload/Grimm%20et%20al%202005.pdf','Original paper advocates multiple patterns at different scales.','Multi-pattern falsification','Seven post-period diagnostics not conditioned initial targets','Matching final ballots cannot count as behavioral validation'),
('Grimm et al. (2020)','https://doi.org/10.18564/jasss.4259','https://jasss.soc.surrey.ac.uk/23/2/7.html','Publisher protocol describes purpose, entities, process, design concepts and details.','ODD model specification','Document conditional population, sequential information and stochastic rules','Documentation standard does not establish empirical validity'),
('Manski (2011)','https://doi.org/10.1146/annurev-economics-061109-080359','https://www.annualreviews.org/content/journals/10.1146/annurev-economics-061109-080359','Publisher abstract discusses policy choice with partial knowledge and ambiguity.','Explicit uncertainty sets','Proxy/conditional/full policy regions separated','Sensitivity ranges are not empirically estimated confidence sets')]

def fetch(item):
    label,url=item;p=OUT/'data/raw'/label
    meta=p.with_suffix(p.suffix+'.meta.json')
    if meta.exists():return load(meta)
    try:
        r=requests.get(url,timeout=45,headers={'User-Agent':'QC1-academic-reanalysis/3.0'})
        p.write_bytes(r.content)
        record=dict(url=url,retrieved_utc=datetime.now(timezone.utc).isoformat(),status=r.status_code,file=str(p.relative_to(OUT)),sha256=sha(p),bytes=len(r.content))
        if r.status_code==200:
            if r.content.startswith(b'%PDF'):
                import fitz
                doc=fitz.open(stream=r.content,filetype='pdf');s='\n'.join(page.get_text() for page in doc)
            else:s=BeautifulSoup(r.text,'html.parser').get_text(' ',strip=True)
            p.with_suffix(p.suffix+'.txt').write_text(s,encoding='utf-8')
    except Exception as e:record=dict(url=url,error=str(e),file=str(p.relative_to(OUT)))
    dump(meta,record);return record

def main():
    setup()
    urls=[(f'literature_{i+1}.body',x[2]) for i,x in enumerate(LITERATURE)]
    urls += [('poi_thread.json','https://forum.decentraland.org/t/24018.json'),
             ('governance_docs.html','https://docs.decentraland.org/dao/dao/what-can-you-do-with-the-dao'),
             ('grants_docs.html','https://docs.decentraland.org/dao/dao/grants/'),
             ('committee1.html','https://decentraland.org/blog/project-updates/dao-committee-report-1')]
    with ThreadPoolExecutor(max_workers=5) as pool:rows=list(pool.map(fetch,urls))
    table('SOURCE_LOG',rows)
    table('LITERATURE_MATRIX',[dict(study=x[0],canonical_url=x[1],inspected_url=x[2],verified=x[3],inherited_method=x[4],implementation=x[5],limits=x[6]) for x in LITERATURE])
    clone=ROOT/'artifacts/v3_ahmed'
    if not clone.exists():subprocess.run(['git','clone','--depth=1','https://github.com/Dr-Ali-Ahmed/dao-delegation-replication',str(clone)],check=True,capture_output=True)
    dest=OUT/'data/ahmed_replication'
    for sub in ['README.md','DATA.md','LICENSE','run_all.do','code']:
        src=clone/sub
        if src.is_dir():shutil.copytree(src,dest/sub,dirs_exist_ok=True)
        elif src.exists():dest.mkdir(exist_ok=True,parents=True);shutil.copy2(src,dest/sub)
    dump(OUT/'logs/AHMED_PROVENANCE.json',dict(commit=subprocess.check_output(['git','-C',str(clone),'rev-parse','HEAD'],text=True).strip(),executed=False,raw_data_not_imported=True))
    # Evidence classification is frozen before new outcome replay.
    registry=pd.read_csv(V2/'GOVERNANCE_RULE_REGISTRY.csv')
    registry['V3_change']='retained; no new execution/config binding'
    registry.loc[registry.rule_id=='B-POI-500K-2025','timing_semantics']='Conservative post-confirmation sample; transition lies after 2025-03-31T16:30:26.199Z and by 2025-04-11T03:07:40.822Z; not exact deployment timestamp'
    table('GOVERNANCE_RULE_REGISTRY_V3',registry)
    dump(OUT/'configs/RULE_LOCK.json',dict(sha256=sha(OUT/'GOVERNANCE_RULE_REGISTRY_V3.csv'),A=0,B_proposals_inherited=133,new_verified_proposals=0,reason='Additional docs and source history do not bind historical executed configuration; Grant and later Governance remain C'))
    # Source inspection covers master ancestry only, no inference of deployment.
    gitdir=ROOT/'artifacts/v2_governance'
    for label,args in [('threshold_history',['log','HEAD','--format=%H %cI %s','-i','--grep=threshold']),('poi_window_history',['log','HEAD','--since=2025-03-01','--until=2025-05-01','--format=%H %cI %s','--','.env.example','src/entities/Proposal'])]:
        (OUT/'data'/f'{label}.txt').write_text(subprocess.check_output(['git','-C',str(gitdir),*args],text=True,encoding='utf-8'),encoding='utf-8')
    shutil.copytree(V2/'data/git_sources',OUT/'data/git_sources',dirs_exist_ok=True)
    print('Sources and rule decision saved; no unearned evidence upgrade',flush=True)
if __name__=='__main__':main()

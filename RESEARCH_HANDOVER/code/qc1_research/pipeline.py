"""Reproducible QC1 research pipeline. Old research files are read-only inputs."""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
from dataclasses import asdict, replace
from datetime import datetime, timezone
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from pathlib import Path
import platform
import subprocess
import sys
import time

import numpy as np
import pandas as pd
import requests
from scipy.stats import ks_2samp, t as student_t

from .core import ALPHAS, Config, aggregate, decide, latest_votes, metrics, simulate

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'RESEARCH_HANDOVER'
DATA = ROOT/'datasets/decentraland_2020_2026_research'


def sha(p):
    with Path(p).open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def dump(p,obj):
    Path(p).parent.mkdir(parents=True,exist_ok=True)
    Path(p).write_text(json.dumps(obj,ensure_ascii=False,indent=2,default=str)+'\n',encoding='utf-8')


def load(p):
    return json.loads(Path(p).read_text(encoding='utf-8-sig'))


def table(name,rows,columns=None):
    df = rows if isinstance(rows,pd.DataFrame) else pd.DataFrame(rows,columns=columns)
    df.to_csv(OUT/'tables'/f'{name}.csv',index=False,encoding='utf-8-sig')
    return df


def setup():
    for name in ('data','tables','figures','configs','logs','tests'):
        (OUT/name).mkdir(parents=True,exist_ok=True)
    protocol = load(ROOT/'qc1_research/protocol.json')
    lock=OUT/'configs/PREREGISTRATION.json'
    code={p.relative_to(ROOT).as_posix():sha(p) for p in (ROOT/'qc1_research').glob('*.py')}
    if not lock.exists():
        dump(lock,dict(recorded_utc=datetime.now(timezone.utc).isoformat(),protocol=protocol,
                       protocol_sha256=sha(ROOT/'qc1_research/protocol.json'),code_at_registration=code,
                       note='Recorded before pilot/main outcomes; local timestamp is not an external registry.'))
    else:
        assert load(lock)['protocol_sha256']==sha(ROOT/'qc1_research/protocol.json'), 'Protocol changed after registration'
    return protocol


def source_fetch():
    """Snapshot current primary rule evidence and history without equating commits with deployment."""
    dest=OUT/'data/rule_sources'
    dest.mkdir(exist_ok=True)
    sources={
        'outcome_history':'https://api.github.com/repos/decentraland/governance/commits?path=src/entities/Proposal/outcome.ts&per_page=100',
        'outcome_utils_history':'https://api.github.com/repos/decentraland/governance/commits?path=src/entities/Proposal/outcomeUtils.ts&per_page=100',
        'proposal_utils_history':'https://api.github.com/repos/decentraland/governance/commits?path=src/entities/Proposal/utils.ts&per_page=100',
        'repo_head':'https://api.github.com/repos/decentraland/governance/commits/master',
        'userguide':'https://docs.decentraland.org/dao/dao-userguide',
        'snapshot_docs':'https://docs.snapshot.box/tools/api',
        'odd':'https://www.jasss.org/23/2/7.html',
    }
    records=[]
    s=requests.Session()
    for name,url in sources.items():
        p=dest/f'{name}.txt'
        if p.exists():
            continue
        for attempt in range(3):
            try:
                r=s.get(url,timeout=30)
                p.write_bytes(r.content)
                records.append(dict(name=name,url=url,status=r.status_code,retrieved_utc=datetime.now(timezone.utc).isoformat(),
                                    sha256=sha(p),file=p.relative_to(OUT).as_posix(),attempt=attempt))
                if r.ok: break
            except requests.RequestException as exc:
                records.append(dict(name=name,url=url,status='error',error=str(exc),attempt=attempt))
            time.sleep(attempt+1)
    if records:
        dump(dest/'retrieval_log.json',records)
    history=load(dest/'outcome_history.txt')
    refs=[]
    for c in history:
        commit=c['sha']
        for file in ('outcome.ts','outcomeUtils.ts','utils.ts'):
            name=f'{commit}_{file}'
            p=dest/name
            url=f'https://raw.githubusercontent.com/decentraland/governance/{commit}/src/entities/Proposal/{file}'
            if not p.exists():
                for attempt in range(3):
                    try:
                        r=s.get(url,timeout=30)
                        p.write_bytes(r.content)
                        if r.ok: break
                    except requests.RequestException:
                        pass
            refs.append(dict(commit=commit,commit_date=c['commit']['committer']['date'],path=file,url=url,
                             file=p.relative_to(OUT).as_posix(),sha256=sha(p) if p.exists() else None,
                             retrieved_filewrite_utc=datetime.fromtimestamp(p.stat().st_mtime,timezone.utc).isoformat() if p.exists() else None,
                             content_status='source_text' if p.exists() and not p.read_text(encoding='utf-8').startswith('404:') else 'not_found',
                             deployment_verified=False,meaning='Repository code evidence, not deployment proof'))
    table('Rule_History',refs)


def prepare_data():
    manifest=load(DATA/'MANIFEST.json')
    source_log=pd.read_csv(DATA/'source_log.csv').fillna('')
    checksum_errors=[r.raw_file for r in source_log.itertuples() if sha(DATA/r.raw_file)!=r.sha256]
    if checksum_errors:raise ValueError('Raw response checksum mismatch: '+str(checksum_errors[:3]))
    dump(OUT/'logs/COLLECTION_INTEGRITY.json',dict(source_records_verified=len(source_log),checksum_mismatches=checksum_errors))
    cutoff=datetime.fromisoformat(manifest['config']['cutoff_utc']).timestamp()
    proposals=load(DATA/'proposals.json')
    raw_votes=load(DATA/'votes.json')
    governance=load(DATA/'governance.json')
    bygov=defaultdict(list)
    for g in governance: bygov[g['snapshot_id']].append(g)
    normalized=[dict(id=v['id'],proposal=v['proposal']['id'],wallet=v['voter'],created=v['created'],
                     vp=v['vp'],choice=v['choice'],components=v['vp_by_strategy'],state=v['vp_state']) for v in raw_votes]
    retained=latest_votes(normalized,cutoff)
    votes=defaultdict(list)
    for v in retained: votes[v['proposal']].append(v)
    spec=importlib.util.spec_from_file_location('qc1_historical_engine',ROOT/'research/baseline/engine.py')
    engine=importlib.util.module_from_spec(spec)
    sys.modules[spec.name]=engine
    spec.loader.exec_module(engine)
    catalog=load(ROOT/'research/baseline/RULE_CATALOG.json')
    rules=[engine.Rule(**{k:r[k] for k in ('commit','commit_timestamp','family','source_path','source_sha256','source_url','helper_path','default_definition_verified')}) for r in catalog]
    rules.sort(key=lambda r:r.commit_timestamp)
    features,replay,outcome_rows=[],[],[]
    for p in proposals:
        vs=votes[p['id']]
        choices=[x.strip().lower() for x in p['choices']]
        binary=(choices in (['yes','no'],['yes','no','abstain']))
        gs=bygov[p['id']]
        g=gs[0] if len(gs)==1 else {}
        threshold=g.get('required_to_pass')
        totals=[sum(float(v['vp']) for v in vs if v['choice']==i+1) for i in range(len(choices))]
        valid_choice=all(type(v['choice']) is int and 1<=v['choice']<=len(choices) for v in vs)
        count_match=len(vs)==p['votes']
        score_match=(len(totals)==len(p['scores']) and all(np.isclose(x,y,rtol=1e-8,atol=1e-5) for x,y in zip(totals,p['scores'])))
        components_match=all(np.isclose(sum(v['components']),v['vp'],rtol=1e-8,atol=1e-5) for v in vs)
        in_window=all(p['start']<=v['created']<=min(p['end'],cutoff) for v in vs)
        final=p['end']<=cutoff and p['state']=='closed' and all(v['state']=='final' for v in vs)
        tally_valid=count_match and score_match and components_match and in_window and valid_choice and final
        threshold_verified=threshold is not None and isinstance(threshold,(int,float)) and np.isfinite(threshold) and threshold>=0
        candidate_eligible=tally_valid and binary and threshold_verified and p['type'] in ('basic','single-choice')
        reasons=[]
        if not tally_valid: reasons.append('incomplete_or_nonfinal_tally')
        if not binary: reasons.append('unsupported_choices')
        if not threshold_verified: reasons.append('threshold_unavailable')
        # Strict formal E1 gate: do not pretend source commit dates establish historical deployment.
        reasons.append('production_rule_deployment_unverified')
        vals=[v['vp'] for v in vs]
        m=metrics(vals)
        delegated_indices=[i for i,s in enumerate(p['strategies']) if s['name']=='delegation']
        delegated=sum(sum(v['components'][i] for i in delegated_indices if i<len(v['components'])) for v in vs)
        total=sum(vals)
        known_own_strategy=sum(1 for s in p['strategies'] if 'decentraland' in s['name'])
        row=dict(snapshot_id=p['id'],year=datetime.fromtimestamp(p['created'],timezone.utc).year,
                 created=p['created'],start=p['start'],end=p['end'],snapshot_block=p['snapshot'],
                 type=g.get('type','unknown'),snapshot_type=p['type'],wallets=len(vs),total_vp=total,
                 **m,delegated_vp_explicit_strategy=delegated,
                 delegated_share=delegated/total if total and delegated_indices else None,
                 delegation_coverage='explicit_strategy_only' if delegated_indices else 'unknown_not_zero',
                 integrated_strategy_present=bool(known_own_strategy),
                 official_status=g.get('status'),official_pass={'passed':True,'enacted':True,'rejected':False}.get(g.get('status')),
                 threshold=threshold,tally_valid=tally_valid,count_match=count_match,score_match=score_match,
                 components_match=components_match,final=final,candidate_eligible=candidate_eligible,
                 formal_eligible=False,exclusion_reason=';'.join(reasons),majority_wallet=m['top1']>.5 if m['top1'] is not None else None,
                 concentration_band='high' if m['top1'] is not None and m['top1']>.5 else 'lower',
                 whale_threshold_dependency=None,whale_withdrawal_pivotal=None,whale_switch_pivotal=None,
                 rule_candidate_commit=None,rule_candidate_family=None,candidate_rule_result=None,
                 candidate_rule_official_match=None,m0_official_match=None,data_kind='observed')
        candidate=next((r for r in reversed(rules) if r.commit_timestamp<=p['end']),None)
        # Extend history with retrieved post-April 2023 code. Core binary formula is
        # directly inspected; budget/tender/application layers remain unverified.
        history=load(OUT/'data/rule_sources/outcome_history.txt')
        newer=[h for h in history if datetime.fromisoformat(h['commit']['committer']['date'].replace('Z','+00:00')).timestamp()<=p['end']]
        if newer:
            h=max(newer,key=lambda h:h['commit']['committer']['date'])
            if not candidate or datetime.fromisoformat(h['commit']['committer']['date'].replace('Z','+00:00')).timestamp()>candidate.commit_timestamp:
                candidate=engine.Rule(h['sha'],int(datetime.fromisoformat(h['commit']['committer']['date'].replace('Z','+00:00')).timestamp()),'abstain_legacy','', '',
                                      f"https://github.com/decentraland/governance/blob/{h['sha']}/src/entities/Proposal/outcome.ts",'',False)
        if candidate:
            row.update(rule_candidate_commit=candidate.commit,rule_candidate_family=candidate.family)
        if tally_valid and threshold_verified and candidate:
            try:
                decision=engine.govern(tuple(p['choices']),[engine.number(x) for x in totals],len(vs),engine.number(threshold),candidate)
                row['candidate_rule_result']=decision.outcome
                official={'passed':'ACCEPTED','enacted':'ACCEPTED','rejected':'REJECTED','finished':'FINISHED'}.get(g.get('status'))
                row['candidate_rule_official_match']=decision.outcome==official if official else None
                outcome_rows.append(dict(snapshot_id=p['id'],year=row['year'],type=row['type'],rule_commit=candidate.commit,
                                         candidate_result=decision.outcome,official_status=g.get('status'),match=row['candidate_rule_official_match'],
                                         eligibility='conditional_unverified_deployment',
                                         mismatch_reason='manual_or_budget_or_deployment_layer_unresolved' if official and decision.outcome!=official else None))
            except engine.UnknownRule:
                pass
        if candidate_eligible:
            yes=[F(str(v['vp'])) for v in vs if v['choice']==choices.index('yes')+1]
            no=[F(str(v['vp'])) for v in vs if v['choice']==choices.index('no')+1]
            base=decide(yes,no,threshold)
            row['m0_official_match']=base['passed']==row['official_pass'] if row['official_pass'] is not None else None
            whale_v=max(vs,key=lambda v:v['vp'],default=None)
            if whale_v and total and whale_v['vp']/total>=.1:
                y2,n2=list(yes),list(no)
                w=F(str(whale_v['vp']))
                is_yes=whale_v['choice']==choices.index('yes')+1
                is_no=whale_v['choice']==choices.index('no')+1
                if is_yes:y2.remove(w)
                elif is_no:n2.remove(w)
                withdrawn=decide(y2,n2,threshold)['passed']
                y3,n3=list(y2),list(n2)
                if is_yes:n3.append(w)
                elif is_no:y3.append(w)
                row.update(whale_threshold_dependency=bool(base['passed'] and is_yes and sum(y2)<F(str(threshold))),
                           whale_withdrawal_pivotal=bool(withdrawn!=base['passed']),
                           whale_switch_pivotal=bool(decide(y3,n3,threshold)['passed']!=base['passed']))
            for a in ALPHAS:
                d=decide(yes,no,threshold,a)
                replay.append(dict(snapshot_id=p['id'],year=row['year'],type=row['type'],alpha=a,
                                   baseline_pass=base['passed'],qc1_pass=d['passed'],changed=d['passed']!=base['passed'],
                                   threshold_failure=d['majority'] and not d['threshold_met'],effective_yes=float(d['effective_yes']),
                                   threshold=threshold,formal_eligible=False,scope='exploratory_fixed_ballots_unverified_rule'))
        features.append(row)
    df=table('Concentration_Metrics',features)
    table('Historical_Replay',replay)
    table('Historical_Rule_Reconstruction',outcome_rows)
    annual=[]
    for y in range(2020,2027):
        sub=df[df.year==y]
        ids=set(sub.snapshot_id)
        v=[v for v in retained if v['proposal'] in ids]
        annual.append(dict(year=y,proposals=len(sub),votes=len(v),wallets=len({x['wallet'].lower() for x in v}),
                           tally_valid=int(sub.tally_valid.sum()),candidate_eligible=int(sub.candidate_eligible.sum()),
                           formal_valid=0,excluded=len(sub),reason='no records in this Snapshot space; earlier DAO system not recovered' if not len(sub) else 'historical production deployment unverified',
                           gini_mean=sub.gini.mean(),hhi_mean=sub.hhi.mean(),top1_mean=sub.top1.mean(),
                           majority_wallet_rate=sub.majority_wallet.mean(),delegated_share_explicit=sub.delegated_share.mean(),
                           observed_pass_rate=sub.official_pass.dropna().mean(),
                           observed_pass_denominator=int(sub.official_pass.notna().sum()),
                           delegated_share_denominator=int(sub.delegated_share.notna().sum()),
                           whale_metric_denominator=int(sub.whale_withdrawal_pivotal.notna().sum()),
                           whale_threshold_dependency=sub.whale_threshold_dependency.dropna().mean(),
                           whale_withdrawal_pivotal=sub.whale_withdrawal_pivotal.dropna().mean(),
                           whale_switch_pivotal=sub.whale_switch_pivotal.dropna().mean()))
    table('Annual_Statistics',annual)
    table('Proposal_Types',df.groupby(['year','type'],dropna=False).agg(proposals=('snapshot_id','size'),wallets_mean=('wallets','mean'),
                         top1=('top1','mean'),hhi=('hhi','mean'),candidate_eligible=('candidate_eligible','sum')).reset_index())
    table('Concentration_Groups',df.groupby(['year','concentration_band']).agg(proposals=('snapshot_id','size'),hhi=('hhi','mean'),
                         top1=('top1','mean'),candidate_eligible=('candidate_eligible','sum')).reset_index())
    table('Data_Funnel',[dict(stage='Snapshot proposals',n=len(proposals)),dict(stage='Unique retained votes',n=len(retained)),
                       dict(stage='Final complete proposal tallies',n=int(df.tally_valid.sum())),
                       dict(stage='Exploratory binary threshold available',n=int(df.candidate_eligible.sum())),
                       dict(stage='Formal historical rule and deployment verified',n=0)])
    table('Data_Overview',[dict(key=k,value=v) for k,v in manifest.items() if not isinstance(v,dict)])
    dump(OUT/'data/collection_manifest.json',manifest)
    dump(OUT/'data/checksums_collected.json',{p.relative_to(DATA).as_posix():sha(p) for p in DATA.rglob('*') if p.is_file()})
    return df


def fit_validate(df):
    cutoff=int(datetime(2024,1,1,tzinfo=timezone.utc).timestamp())
    train=df[(df.created<cutoff)&df.candidate_eligible]
    hold=df[(df.created>=cutoff)&df.candidate_eligible]
    # Scale fit only. Turnout, utility, ownership, concentration are assumptions.
    owners=max(20,int(round(float(train.wallets.median())/.7))) if len(train) else 80
    threshold=float((train.threshold/train.total_vp).replace([np.inf,-np.inf],np.nan).dropna().median()) if len(train) else .25
    threshold=float(np.clip(threshold*.7,.02,.8))
    cfg=Config(owners=owners,threshold=threshold)
    dump(OUT/'configs/FITTED_PARAMETERS.json',dict(config=asdict(cfg),train_n=len(train),holdout_n=len(hold),
         training_ids=train.snapshot_id.tolist(),holdout_ids=hold.snapshot_id.tolist(),
         calibrated=['owners scale = median training wallet count / assumed .7 turnout',
                     'threshold scale = .7 * median observed threshold/participating VP clipped [.02,.8]'],
         assumed=['turnout .7','quality .8/.2','owner identification','concentration interventions','utility','budget','reaction','learning']))
    sims=[row for seed in range(800000,800050) for row in simulate(replace(cfg,seed=seed))]
    sim=pd.DataFrame(sims)
    records=[]
    for pattern,col,simcol in [('MH1','total_vp','participating_vp'),('MH2','nakamoto','wallet_nakamoto'),('MH4','wallets',None)]:
        observed=hold[col].dropna().astype(float).to_numpy()
        if pattern=='MH1':
            # Shape test normalized by training median; does not claim absolute VP calibration.
            observed=observed/float(train.total_vp.median()) if len(train) else observed
            generated=sim.participating_vp.to_numpy()/.7
        elif pattern=='MH4':generated=sim.participation.to_numpy()*owners
        else:generated=sim[simcol].to_numpy()
        statistic=float(ks_2samp(observed,generated).statistic) if len(observed) else None
        records.append(dict(pattern=pattern,statistic=statistic,criterion=.2,passed=statistic is not None and statistic<=.2,
                            note='KS descriptive diagnostic; simulation rounds clustered, no independent-round p-value'))
    for pattern,col,simcol in [('MH3','majority_wallet','whale_majority'),('MH5','official_pass','passed'),('MH6','whale_withdrawal_pivotal','pivotal')]:
        vals=hold[col].dropna()
        obs=float(vals.astype(float).mean()) if len(vals) else None
        generated=float(sim[simcol].mean())
        error=abs(generated-obs) if obs is not None else None
        records.append(dict(pattern=pattern,observed=obs,simulated=generated,statistic=error,criterion=.05,
                            passed=error is not None and error<=.05,note='proxy mismatch: owners unknown; MH5 normal/harmful mixture assumed'))
    records.append(dict(pattern='MH7',statistic=None,criterion='type and governance period support >=30, verified rules',passed=False,
                        note='No type-specific behavioral fit; historical deployment unverified'))
    records.append(dict(pattern='Overall',passed=False,note='M0 not empirically validated; all ABM inference conditional on assumptions'))
    table('Model_Validation',records)
    return cfg


def run_grid(cfg,seeds,tag,changes=None,save_rounds=True):
    changes=changes or {}
    target=OUT/'data'/tag
    target.mkdir(parents=True,exist_ok=True)
    results=[]
    failures=[]
    config_hash=hashlib.sha256(json.dumps(dict(config=asdict(cfg),changes=changes,seeds=list(seeds),
                           core_sha256=sha(ROOT/'qc1_research/core.py')),sort_keys=True).encode()).hexdigest()
    for seed in seeds:
        path=target/f'seed_{seed}.json'
        if path.exists():
            checkpoint=load(path)
            if checkpoint['config_hash']!=config_hash:raise ValueError('Checkpoint config mismatch')
            results.extend(checkpoint['runs']);failures.extend(checkpoint.get('failures',[]));continue
        seed_rows=[];detail=[];seed_errors=[]
        for concentration in ('low','medium','high'):
            for k in (1,2,4,8,16):
                for a in ALPHAS:
                    c=replace(cfg,seed=seed,concentration=concentration,wallets=k,alpha=a,**changes)
                    meta=dict(alpha=a,concentration=concentration,wallets=k,seed=seed,experiment=tag)
                    try:
                        rr=simulate(c)
                        seed_rows.append({**meta,**aggregate(rr)})
                        if save_rounds: detail.extend({**meta,**r} for r in rr)
                    except Exception as exc:
                        seed_errors.append({**meta,'error':repr(exc)})
        if detail:pd.DataFrame(detail).to_csv(target/f'rounds_{seed}.csv.gz',index=False,compression='gzip')
        dump(path,dict(config_hash=config_hash,runs=seed_rows,failures=seed_errors))
        results.extend(seed_rows);failures.extend(seed_errors)
        if (seed-seeds[0]+1)%10==0:print(tag,'seeds',seed-seeds[0]+1,'runs',len(results),flush=True)
    frame=pd.DataFrame(results)
    frame.to_csv(OUT/'data'/f'{tag}_runs.csv',index=False)
    dump(OUT/'logs'/f'{tag}_execution.json',dict(config_hash=config_hash,successful_runs=len(results),failed_runs=len(failures),
          failures=failures,rounds_per_run=changes.get('rounds',cfg.rounds),seeds=list(seeds),config=asdict(cfg),changes=changes))
    return frame


def pilot(cfg,protocol):
    df=run_grid(cfg,list(range(900000,900020)),'pilot',save_rounds=False)
    widths=[]
    for _,g in df.groupby(['concentration','wallets']):
        base=g[g.alpha=='1'].set_index('seed')
        for a in ALPHAS[1:]:
            q=g[g.alpha==a].set_index('seed')
            for col in ('dominance','normal_pass','manipulation'):
                d=q[col]-base[col]
                widths.append(float(student_t.ppf(.975,len(d)-1)*d.std(ddof=1)/np.sqrt(len(d))))
    width=max(widths)
    # Pilot width is at 20 seeds; extrapolate the anticipated halfwidth at 50.
    at50=width*np.sqrt(20/50)
    n=max(50,math_ceil(50*(at50/.05)**2))
    dump(OUT/'configs/PILOT_DECISION.json',dict(pilot_runs=len(df),max_pilot_halfwidth=width,
          projected_halfwidth_at_50=at50,selected_main_seeds=n,criterion=.05,method='precision only; pilot excluded from formal inference'))
    return n


def math_ceil(x):
    import math
    return math.ceil(x)


def inference(df,protocol):
    out=[];summary=[]
    rng=np.random.default_rng(1234567)
    n=df.seed.nunique()
    indices=rng.integers(0,n,size=(protocol['bootstrap_draws'],n))
    tail=.05/(2*protocol['family_comparisons'])
    for (concentration,k),g in df.groupby(['concentration','wallets']):
        base=g[g.alpha=='1'].sort_values('seed')
        for a in ALPHAS:
            q=g[g.alpha==a].sort_values('seed')
            for col in ('dominance','normal_pass','manipulation','paralysis','participation','wallet_hhi','owner_hhi','wallet_nakamoto','owner_nakamoto'):
                x=q[col].astype(float).to_numpy();b=base[col].astype(float).to_numpy()
                diff=x-b
                boot=diff[indices].mean(axis=1)
                summary.append(dict(concentration=concentration,wallets=k,alpha=a,metric=col,n=n,mean=x.mean(),median=np.median(x),
                                    sd=x.std(ddof=1),difference=diff.mean(),relative_difference=diff.mean()/b.mean() if b.mean() else None,
                                    effect_size_dz=diff.mean()/diff.std(ddof=1) if diff.std(ddof=1)>0 else None,
                                    ci_low=np.quantile(x[indices].mean(axis=1),.025),ci_high=np.quantile(x[indices].mean(axis=1),.975),
                                    paired_diff_ci_low=np.quantile(boot,.025),paired_diff_ci_high=np.quantile(boot,.975)))
            for hypothesis,col,margin,direction in [('H1','dominance',.2,1),('H2','normal_pass',-.05,1),('H3','manipulation',.05,-1)]:
                x=q[col].to_numpy();b=base[col].to_numpy()
                xb=x[indices].mean(axis=1);bb=b[indices].mean(axis=1)
                if hypothesis=='H1':
                    estimate=1-x.mean()/b.mean() if b.mean()>0 else np.nan
                    boot=np.divide(bb-xb,bb,out=np.full_like(bb,np.nan),where=bb>0)
                else:
                    estimate=(x-b).mean();boot=xb-bb
                if np.isnan(boot).any() or not np.isfinite(estimate):
                    lo=hi=lo95=hi95=np.nan;state='inconclusive'
                else:
                    lo,hi=np.quantile(boot,[tail,1-tail]);lo95,hi95=np.quantile(boot,[.025,.975])
                    state=('meets' if lo>margin else 'fails' if hi<margin else 'inconclusive') if direction==1 else (
                           'meets' if hi<margin else 'fails' if lo>margin else 'inconclusive')
                # Centered paired bootstrap test at the practical boundary.
                centered=boot-estimate
                p=(float((np.sum(centered >= estimate-margin)+1)/(len(boot)+1)) if direction==1 else float((np.sum(centered<=estimate-margin)+1)/(len(boot)+1))) if np.isfinite(estimate) and not np.isnan(boot).any() else np.nan
                out.append(dict(concentration=concentration,wallets=k,alpha=a,hypothesis=hypothesis,estimate=estimate,
                                margin=margin,ci95_low=lo95,ci95_high=hi95,simultaneous_low=lo,simultaneous_high=hi,
                                p_bootstrap=p,p_bonferroni=min(1,p*protocol['family_comparisons']),status=state,
                                evidence_scope='conditional_synthetic_ABM',seeds=n))
    h=table('Hypothesis_Testing',out)
    table('ABM_Results',summary)
    table('Confidence_Intervals',h)
    feasible=[]
    for (c,k,a),g in h.groupby(['concentration','wallets','alpha']):
        feasible.append(dict(concentration=c,wallets=k,alpha=a,all_meet=bool((g.status=='meets').all()),
                             any_fail=bool((g.status=='fails').any()),inconclusive=bool((g.status=='inconclusive').any())))
    feasible_df=table('Optimal_Alpha',feasible)
    table('Robust_Alpha',feasible_df.groupby(['concentration','alpha']).agg(
          all_wallet_counts_meet=('all_meet','all'),any_wallet_count_fails=('any_fail','any'),
          wallet_counts_evaluated=('wallets','size')).reset_index())
    sybil=[]
    for (c,a),g in df.groupby(['concentration','alpha']):
        one=g[g.wallets==1].set_index('seed')
        base1=df[(df.concentration==c)&(df.alpha=='1')&(df.wallets==1)].set_index('seed')
        defense=base1.manipulation-one.manipulation
        for k in (1,2,4,8,16):
            q=g[g.wallets==k].set_index('seed')
            b=df[(df.concentration==c)&(df.alpha=='1')&(df.wallets==k)].set_index('seed')
            loss=q.manipulation-one.manipulation
            sybil.append(dict(concentration=c,alpha=a,wallets=k,manipulation=q.manipulation.mean(),
                              defense_one=defense.mean(),absolute_defense_loss=loss.mean(),
                              defense_at_k=(b.manipulation-q.manipulation).mean(),
                              adjusted_defense_loss=(defense-(b.manipulation-q.manipulation)).mean(),
                              relative_defense_loss=loss.mean()/defense.mean() if defense.mean()>0 else None,
                              baseline_adaptive_split_change=(b.manipulation-base1.manipulation).mean(),
                              wallet_hhi=q.wallet_hhi.mean(),owner_hhi=q.owner_hhi.mean(),
                              wallet_nakamoto=q.wallet_nakamoto.mean(),owner_nakamoto=q.owner_nakamoto.mean()))
    table('Sybil_Results',sybil)
    # Pareto is descriptive within concentration and wallet scenario.
    means=df.groupby(['concentration','wallets','alpha'])[['dominance','normal_pass','manipulation']].mean().reset_index()
    frontier=[]
    for (c,k),g in means.groupby(['concentration','wallets']):
        for _,r in g.iterrows():
            dominates=((g.dominance<=r.dominance)&(g.normal_pass>=r.normal_pass)&(g.manipulation<=r.manipulation)
                       &((g.dominance<r.dominance)|(g.normal_pass>r.normal_pass)|(g.manipulation<r.manipulation)))
            frontier.append({**r.to_dict(),'pareto':not dominates.any()})
    table('Pareto_Frontier',frontier)
    return h


def sensitivity(cfg,n,main,h):
    records=[]
    variations=[('participation_low',dict(participation=.4)),('participation_high',dict(participation=.9)),
                ('reaction_zero',dict(reaction=0.)),('reaction_high',dict(reaction=.3)),
                ('whale_cutoff_20',dict(whale_cutoff=.2)),('whale_cutoff_50',dict(whale_cutoff=.5)),
                ('rounds_12',dict(rounds=12)),('rounds_48',dict(rounds=48))]
    for name,changes in variations:
        df=run_grid(cfg,list(range(100000,100000+n)),name,changes,save_rounds=True)
        for (c,k),g in df.groupby(['concentration','wallets']):
            b=g[g.alpha=='1']
            for a in ALPHAS:
                q=g[g.alpha==a]
                records.append(dict(variation=name,concentration=c,wallets=k,alpha=a,seeds=n,
                                   dominance=q.dominance.mean(),normal_pass=q.normal_pass.mean(),manipulation=q.manipulation.mean(),
                                   relative_dominance_reduction=1-q.dominance.mean()/b.dominance.mean() if b.dominance.mean() else None,
                                   normal_pass_difference=q.normal_pass.mean()-b.normal_pass.mean(),
                                   manipulation_difference=q.manipulation.mean()-b.manipulation.mean(),
                                   scope='descriptive_sensitivity_not_new_confirmatory_test'))
    table('Sensitivity_Analysis',records)
    margins=[]
    for h1 in (.1,.2,.3):
        for h2 in (.025,.05,.1):
            for h3 in (.025,.05,.1):
                count=0
                for _,g in h.groupby(['concentration','wallets','alpha']):
                    by=g.set_index('hypothesis')
                    count+=int(by.loc['H1','simultaneous_low']>h1 and by.loc['H2','simultaneous_low']>-h2 and by.loc['H3','simultaneous_high']<h3)
                margins.append(dict(H1=h1,H2=h2,H3=h3,feasible_grid_cells=count,scope='exploratory_margin_sensitivity'))
    table('Margin_Sensitivity',margins)
    prefixes=[]
    for count in (25,n):
        sub=main[main.seed<100000+count]
        for (c,k,a),g in sub.groupby(['concentration','wallets','alpha']):
            prefixes.append(dict(seeds=count,concentration=c,wallets=k,alpha=a,dominance=g.dominance.mean(),
                                 normal_pass=g.normal_pass.mean(),manipulation=g.manipulation.mean()))
    table('Seed_Sensitivity',prefixes)


def structural_stress():
    rows=[]
    # Fixed ballots and fixed owner resources: demonstrates structural H3 and cap evasion.
    for vp in (40,100,200,400):
        for a in ALPHAS:
            for k in (1,2,4,8,16):
                yes=[F(20),F(20)]+[F(vp,k)]*k
                d=decide(yes,[50],100,a)
                m=decide(yes,[50],100)
                rows.append(dict(whale_vp=vp,alpha=a,wallets=k,passed=d['passed'],m0_pass=m['passed'],
                                 effective_yes=float(d['effective_yes']),wallet_hhi=metrics(yes+[F(50)])['hhi'],
                                 owner_hhi=metrics([40,vp,50])['hhi'],
                                 scope='synthetic_fixed_ballots_structural_test'))
    table('Structural_Sybil_Stress',rows)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('stage',choices=['sources','data','pilot','main','sensitivity','all'])
    args=ap.parse_args()
    protocol=setup()
    if args.stage in ('sources','all'):source_fetch()
    if args.stage in ('data','all'):
        df=prepare_data();fit_validate(df)
    if args.stage in ('pilot','main','sensitivity','all'):
        cfg=Config(**load(OUT/'configs/FITTED_PARAMETERS.json')['config'])
        if args.stage in ('pilot','all'):pilot(cfg,protocol)
        n=load(OUT/'configs/PILOT_DECISION.json')['selected_main_seeds']
        if args.stage in ('main','all'):
            df=run_grid(cfg,list(range(100000,100000+n)),'main')
            inference(df,protocol);structural_stress()
        if args.stage in ('sensitivity','all'):
            df=pd.read_csv(OUT/'data/main_runs.csv',dtype={'alpha':str})
            h=pd.read_csv(OUT/'tables/Hypothesis_Testing.csv',dtype={'alpha':str})
            sensitivity(cfg,n,df,h)


if __name__=='__main__':main()

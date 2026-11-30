"""Joint resampling and observed-wallet ABMs under a strict past-only interface."""
from collections import Counter,defaultdict
from datetime import datetime,timezone
from functools import lru_cache
from pathlib import Path
import gzip
import hashlib
import heapq
import json
import math
from dataclasses import replace
import numpy as np
import pandas as pd
from scipy.special import expit,logit
from scipy.stats import ks_2samp,t as student_t
from qc1_research import core as old
from .common import ROOT,OUT,load,dump,table,setup,sha
from .data import cards,measure,timestamp

COLS={'MH1':'total_vp','MH2':'nakamoto','MH3':'majority_wallet','MH4':'wallets','MH5':'passed','MH6':'withdrawal'}
LIMITS={'MH1':.2,'MH2':.2,'MH3':.05,'MH4':.2,'MH5':.05,'MH6':.05,'MH7':1.}


def rng(seed,ident,kind):
    key=int(hashlib.sha256(f'V2:{seed}:{ident}:{kind}'.encode()).hexdigest()[:16],16)
    return np.random.default_rng(key)


def build_features():
    allcards=cards();features=[];observations=[]
    for index,target in enumerate(allcards):
        past=[p for p in allcards if p['end']<target['start']]
        if not past:continue
        recent=[p for p in past if p['end']>=target['start']-365*86400]
        pools={}
        for lookback in (365,730,10000):
            window=[p for p in past if p['end']>=target['start']-lookback*86400]
            typed=[p for p in window if p['type']==target['type']]
            matched=[p for p in typed if p['threshold']==target['threshold']]
            pool=matched if len(matched)>=5 else typed if typed else window or past
            pools[str(lookback)]=[p['id'] for p in pool]
        # Risk set is conditional on observed past binary voters, not all token holders.
        history=defaultdict(list)
        ordered=sorted(recent,key=lambda p:(p['end'],p['id']))
        typed_indices=[i for i,p in enumerate(ordered) if p['type']==target['type']]
        for i,p in enumerate(ordered):
            for wallet,w,c in zip(p['wallet_ids'],p['weights'],p['choices']):
                history[wallet].append((i,w,c,p['end'],p['type']))
        ids=sorted(history)
        if not ids:continue
        lastvp=np.array([history[w][-1][1] for w in ids],float)
        counts=np.array([len(history[w]) for w in ids],float)
        trials=np.array([len(ordered)-history[w][0][0] for w in ids],float)
        typecounts=np.array([sum(e[4]==target['type'] for e in history[w]) for w in ids],float)
        first_indices=np.array([history[w][0][0] for w in ids])
        typetrials=(len(typed_indices)-np.searchsorted(typed_indices,first_indices,side='left')).astype(float)
        yescounts=np.array([sum(e[2]==1 for e in history[w] if e[4]==target['type']) for w in ids],float)
        abstaincounts=np.array([sum(e[2]==2 for e in history[w] if e[4]==target['type']) for w in ids],float)
        lastage=np.array([(target['start']-history[w][-1][3])/86400 for w in ids],float)
        qtiles=np.quantile(lastvp,[1/3,2/3])
        vpgroup=np.searchsorted(qtiles,lastvp,side='right')
        frequency=(counts>=np.median(counts)).astype(int)
        group=vpgroup*2+frequency
        group_rates=[]
        for g in range(6):
            mask=group==g
            rate=(typecounts[mask].sum()+1)/(typetrials[mask].sum()+2) if typetrials[mask].sum() else (counts[mask].sum()+1)/(trials[mask].sum()+2)
            group_rates.append(float(rate))
        f=dict(id=target['id'],start=target['start'],end=target['end'],type=target['type'],threshold=target['threshold'],
               pools=pools,risk_ids=ids,last_vp=lastvp.tolist(),counts=counts.tolist(),trials=trials.tolist(),
               typecounts=typecounts.tolist(),typetrials=typetrials.tolist(),yescounts=yescounts.tolist(),
               abstaincounts=abstaincounts.tolist(),
               last_age=lastage.tolist(),group=group.tolist(),group_rates=group_rates,
               max_observed_end=max(p['end'] for p in past),risk_set='observed_365day_binary_voters',
               development_type_count=sum(p['type']==target['type'] for p in past))
        assert f['max_observed_end']<f['start']
        features.append(f)
        if index%200==0:print('past-only features',index,flush=True)
    write_compact(features)
    feature_path=OUT/'data/past_only_features.npz'
    # Empirical probability heterogeneity is an observed-wallet conditional quantity.
    last=features[-1]
    for g in range(6):
        mask=np.asarray(last['group'])==g
        observations.append(dict(group=g,n_wallets=int(mask.sum()),conditional_participation=last['group_rates'][g],
            risk_set='previous 365-day observed binary voters',known_at_start=last['start']))
    table('Participation_Heterogeneity',observations)
    dump(OUT/'logs/FEATURES.json',dict(targets=len(features),maximum_risk_set=max(len(f['risk_ids']) for f in features),data_sha256=sha(feature_path),
          no_current_ballots_in_features=True,all_history_closed_before_start=True,
          eligible_population_unknown=True,prequential_updates='Previously closed observed proposals update state; hyperparameters frozen in test'))


@lru_cache(maxsize=1)
def inputs():
    assert (OUT/'logs/FEATURES.json').exists(),'Feature builder has not completed; do not read its partial output'
    meta=load(OUT/'data/feature_metadata.json')
    arrays=np.load(OUT/'data/past_only_features.npz',allow_pickle=False)
    offsets=arrays['risk_offsets'];features=[]
    numeric=('last_vp','counts','trials','typecounts','typetrials','yescounts','abstaincounts','last_age','group','risk_ids')
    flat={name:arrays[name] for name in numeric}
    pool_offsets={k:arrays['pool_offsets_'+k] for k in ('365','730','10000')}
    pool_values={k:arrays['pool_'+k] for k in ('365','730','10000')}
    for i,record in enumerate(meta):
        f={**record,**{k:flat[k][offsets[i]:offsets[i+1]] for k in numeric}}
        f['pools']={k:pool_values[k][pool_offsets[k][i]:pool_offsets[k][i+1]] for k in pool_values}
        f['pools_indexed']=True;features.append(f)
    data=cards()
    book=IndexedBook({p['id']:p for p in data});book.card_list=data
    return features,book


class IndexedBook(dict):
    pass


class PastPool:
    def __init__(self,indices,book,start):self.indices,self.book,self.start=indices,book,start
    def __len__(self):return len(self.indices)
    def __getitem__(self,i):
        p=self.book.card_list[int(self.indices[i])]
        if p['end']>=self.start:raise ValueError('Future or unclosed donor')
        return p


def write_compact(features):
    data=cards();card_index={p['id']:i for i,p in enumerate(data)}
    wallets=sorted({w for f in features for w in f['risk_ids']});wallet_index={w:i for i,w in enumerate(wallets)}
    keys=('last_vp','counts','trials','typecounts','typetrials','yescounts','abstaincounts','last_age','group')
    offsets=np.r_[0,np.cumsum([len(f['risk_ids']) for f in features])]
    arrays={'risk_offsets':offsets,'risk_ids':np.concatenate([np.array([wallet_index[w] for w in f['risk_ids']],dtype=np.int32) for f in features])}
    for key in keys:
        dtype=np.float64 if key in ('last_vp','last_age') else np.uint8 if key=='group' else np.int32
        arrays[key]=np.concatenate([np.asarray(f[key],dtype=dtype) for f in features])
    for k in ('365','730','10000'):
        arrays['pool_offsets_'+k]=np.r_[0,np.cumsum([len(f['pools'][k]) for f in features])]
        arrays['pool_'+k]=np.concatenate([np.array([card_index[x] for x in f['pools'][k]],dtype=np.int32) for f in features])
    meta=[{k:v for k,v in f.items() if k not in keys+('risk_ids','pools')} for f in features]
    dest=OUT/'data/past_only_features.npz';temp=OUT/'data/past_only_features.tmp.npz'
    np.savez_compressed(temp,**arrays);temp.replace(dest)
    dump(OUT/'data/feature_metadata.json',meta);dump(OUT/'data/wallet_index.json',wallets)
    dump(OUT/'logs/COMPACT_FEATURES.json',dict(targets=len(features),risk_entries=int(offsets[-1]),
        npz_sha256=sha(dest),exact_float64_vp=True,counts_int32=True,source_fields_unchanged=True))


def compact_existing():
    assert (OUT/'logs/FEATURES.json').exists()
    with gzip.open(OUT/'data/past_only_features.json.gz','rt',encoding='utf-8') as f:features=json.load(f)
    write_compact(features)
    print('Compact features written',flush=True)


def templates(feature,lookback,book):
    if feature.get('pools_indexed'):
        return PastPool(feature['pools'][str(lookback)],book,feature['start'])
    pool=[book[pid] for pid in feature['pools'][str(lookback)]]
    if any(p['end']>=feature['start'] for p in pool):raise ValueError('Future or unclosed proposal in information set')
    return pool


def forecast(features,book,model,config,seed):
    rows=[];states={};pending=[];serial=0
    for f in features:
        assert f['max_observed_end']<f['start']
        while pending and pending[0][0]<f['start']:
            _,_,updates=heapq.heappop(pending)
            states.update(updates)
        pool=templates(f,config.get('lookback',365),book)
        gen=rng(seed,f['id'],'proposal')
        donor=pool[int(gen.integers(len(pool)))]
        if model=='M0-A':
            weights=np.asarray(donor['weights']);choices=np.asarray(donor['choices'])
        else:
            ids=f['risk_ids'];vp=np.asarray(f['last_vp']);group=np.asarray(f['group'])
            prior=config['prior'];scale=config['scale']
            count=np.asarray(f['typecounts']);trials=np.asarray(f['typetrials'])
            rates=np.asarray(f['group_rates'])[group]
            p=(count+prior*rates)/(trials+prior)
            p=expit(logit(np.clip(p,1e-6,1-1e-6))+math.log(scale))
            latent=donor['yes_wallet_share']
            latent=.5 if latent is None else latent
            individual=(np.asarray(f['yescounts'])+5*latent)/(count+5)
            latent_abstain=float(np.mean(np.asarray(donor['choices'])==2)) if len(donor['choices']) else 0.
            individual_abstain=(np.asarray(f['abstaincounts'])+5*latent_abstain)/(count+5)
            q=.7*latent+.3*individual
            qabstain=.7*latent_abstain+.3*individual_abstain
            if model=='M0-C':
                age=np.asarray(f['last_age'])
                recency=np.exp(-age/config['half_life'])
                # Heterogeneous one-step state is updated only after simulated close.
                trace=np.array([states.get(wallet,0.) for wallet in ids])
                p=expit(logit(np.clip(p,1e-6,1-1e-6))+config['adaptation']*(recency-.5+trace))
                q=.5*latent+.5*individual
                qabstain=.5*latent_abstain+.5*individual_abstain
            active=rng(seed,f['id'],'participation').random(len(ids))<p
            choice_draw=rng(seed,f['id'],'choice').random(len(ids))
            ballot=np.where(choice_draw<q,1,np.where(choice_draw<q+qabstain,2,0))
            weights=vp[active];choices=ballot[active]
            if model=='M0-C':
                serial+=1
                updates={wallet:float(z-prob) for wallet,z,prob in zip(ids,active.astype(float),p)}
                heapq.heappush(pending,(f['end'],serial,updates))
        # All models condition on proposal metadata only; current VP/turnout/choices are hidden.
        row=measure(weights,choices,f['threshold'])
        rows.append(dict(id=f['id'],type=f['type'],seed=seed,model=model,**row))
    return rows


def legacy_forecast(features,book,seed,development):
    count=max(20,round(np.median([p['wallets'] for p in development])/.7))
    scale=np.median([p['total_vp'] for p in development])/.7
    threshold=float(np.clip(.7*np.median([p['threshold']/p['total_vp'] for p in development if p['total_vp']]),.02,.8))
    c=old.Config(owners=count,threshold=threshold,seed=seed,rounds=max(2,len(features)))
    resource=old._stream(seed,'resources');vp=np.r_[.4,resource.dirichlet(np.full(c.owners-1,2.))*.6]
    budget=np.full(c.owners,c.budget,dtype=float)
    pref=old._stream(seed,'preferences').random((c.rounds,c.owners))
    draw=old._stream(seed,'participation').random((c.rounds,c.owners))
    private=.3+old._stream(seed,'utility').random(c.owners)
    effective=np.minimum(vp,c.threshold)/vp
    previous=.5;rows=[]
    for r,f in enumerate(features):
        normal=r%2==0;quality=.8 if normal else .2
        p=old.participation_probability(.7,effective,previous,.15,.1)
        yes=pref[r]<quality
        if not normal:yes[0]=True
        utility=private*(quality if normal else 1-quality)-.05
        active=(draw[r]<p)&(budget>=.05)&(utility>0)
        budget[active]-=.05
        record=measure(vp[active]*scale,yes[active].astype(int),c.threshold*scale)
        previous=float(record['passed'])
        rows.append(dict(id=f['id'],type=f['type'],seed=seed,model='V1',**record))
    return rows


def diagnostic(obs,pred):
    if not obs or not pred:return {m:np.nan for m in COLS}
    result={}
    for m,col in COLS.items():
        a=np.asarray([p[col] for p in obs if p[col] is not None and np.isfinite(p[col]) and (m!='MH6' or p['total_vp']>0)],float)
        b=np.asarray([p[col] for p in pred if p[col] is not None and np.isfinite(p[col]) and (m!='MH6' or p['total_vp']>0)],float)
        if not len(a) or not len(b):result[m]=np.nan
        else:result[m]=float(ks_2samp(a,b).statistic) if m in ('MH1','MH2','MH4') else abs(float(a.mean()-b.mean()))
    return result


def score(obs,pred,development):
    result=diagnostic(obs,pred)
    type_scores=[];supported=[]
    for typ in sorted(set(p['type'] for p in obs)):
        a=[p for p in obs if p['type']==typ];b=[p for p in pred if p['type']==typ]
        dev=[p for p in development if p['type']==typ]
        if len(a)>=30 and len(dev)>=30:
            err=diagnostic(a,b);supported.append(typ)
            type_scores.extend(err[m]/LIMITS[m] for m in COLS)
    result['MH7']=max(type_scores) if type_scores else np.nan
    normalized=[result[m]/LIMITS[m] for m in COLS]+type_scores
    result['objective']=float(np.mean(np.square(normalized))) if normalized and np.isfinite(normalized).all() else np.inf
    result['supported_types']=';'.join(supported)
    return result


def configurations(model):
    if model=='M0-A':return [dict(lookback=n) for n in (365,730,10000)]
    if model=='M0-B':return [dict(lookback=365,prior=p,scale=s) for p in (5,20) for s in (.1,.3,.6,1.,1.4)]
    return [dict(lookback=365,prior=p,scale=s,half_life=h,adaptation=a)
            for p in (5,20) for s in (.3,.6,1.4) for h in (90,365) for a in (-.5,.5)]


def summarize_scores(rows):
    summary={}
    for m in list(COLS)+['MH7']:
        vals=np.array([r[m] for r in rows],float)
        vals=vals[np.isfinite(vals)]
        if not len(vals):summary[m]=dict(mean=None,ci_low=None,ci_high=None,passed=False,n=0)
        else:
            mean=float(vals.mean());sd=float(vals.std(ddof=1)) if len(vals)>1 else 0.
            half=float(student_t.ppf(.975,len(vals)-1)*sd/np.sqrt(len(vals))) if len(vals)>1 else 0.
            summary[m]=dict(mean=mean,ci_low=max(0.,mean-half),ci_high=mean+half,passed=bool(mean+half<=LIMITS[m]),n=len(vals))
    return summary


def run_fold(fold,model):
    setup()
    output=OUT/'data/model_runs'/fold['name']/model
    output.mkdir(parents=True,exist_ok=True)
    checkpoint=output/'RESULT.json'
    if checkpoint.exists():
        saved=load(checkpoint)
        assert saved['model_source_sha256']==sha(Path(__file__)), 'Model code changed; use a new version/output'
        return saved
    allfeatures,book=inputs()
    train_end,select_end,test_end=map(timestamp,[fold['train_end'],fold['select_end'],fold['test_end']])
    development=[p for p in book.values() if p['end']<train_end]
    selection=[f for f in allfeatures if train_end<=f['start']<select_end]
    test=[f for f in allfeatures if select_end<=f['start']<test_end]
    assert all(p['end']<train_end for p in development)
    selection_obs=[book[f['id']] for f in selection];test_obs=[book[f['id']] for f in test]
    grid=[];select_runs=[]
    if model!='V1':
        for index,config in enumerate(configurations(model)):
            scores=[]
            for seed in range(10):
                pred=forecast(selection,book,model,config,seed+2000000)
                s=score(selection_obs,pred,development);scores.append(s)
                select_runs.append(dict(fold=fold['name'],model=model,config=index,seed=seed+2000000,phase='selection',**s))
            summary=summarize_scores(scores)
            grid.append(dict(config_id=index,config=config,objective=float(np.mean([s['objective'] for s in scores])),
                    selection_pass=all(summary[m]['passed'] for m in summary),summary=summary))
        feasible=[r for r in grid if r['selection_pass']]
        chosen=min(grid,key=lambda r:(r['objective'],r['config_id']))
        retained=feasible or [chosen]
        selected_config=chosen['config_id']
    else:
        grid=[];retained=[dict(config_id=0,config={},selection_pass=False)];selected_config=0
    pd.DataFrame(select_runs).to_csv(output/'selection_runs.csv',index=False)
    test_runs=[];tests=[];pilot_runs=[]
    for candidate in retained:
        precision_scores=[]
        for pilot_seed in range(4000000,4000010):
            if model=='V1':pred=legacy_forecast(test,book,pilot_seed,development)
            else:pred=forecast(test,book,model,candidate['config'],pilot_seed)
            s=score(test_obs,pred,development);precision_scores.append(s)
            pilot_runs.append(dict(fold=fold['name'],model=model,config=candidate['config_id'],seed=pilot_seed,phase='precision_pilot',**s))
        halfwidths=[float(student_t.ppf(.975,9)*np.std([s[m]/LIMITS[m] for s in precision_scores],ddof=1)/np.sqrt(10)) for m in COLS]
        validation_n=max(50,math.ceil(10*(max(halfwidths)/.1)**2))
        allpred=[];scores=[]
        for seed in range(validation_n):
            seed+=3000000
            if model=='V1':pred=legacy_forecast(test,book,seed,development)
            else:pred=forecast(test,book,model,candidate['config'],seed)
            s=score(test_obs,pred,development);scores.append(s)
            test_runs.append(dict(fold=fold['name'],model=model,config=candidate['config_id'],seed=seed,phase='test',**s))
            allpred.extend(pred)
        frame=pd.DataFrame(allpred)
        frame.to_csv(output/f"predictions_config_{candidate['config_id']}.csv.gz",index=False,compression='gzip')
        summary=summarize_scores(scores)
        tests.append(dict(config_id=candidate['config_id'],config=candidate['config'],selection_pass=candidate['selection_pass'],
                    diagnostic_test_pass=all(summary[m]['passed'] for m in summary),summary=summary,
                    selected_by_development=candidate['config_id']==selected_config,
                    validation_seeds=validation_n,pilot_max_normalized_halfwidth=max(halfwidths),precision_target=.1))
    pd.DataFrame(test_runs).to_csv(output/'test_runs.csv',index=False)
    pd.DataFrame(pilot_runs).to_csv(output/'precision_pilot_runs.csv',index=False)
    result=dict(fold=fold,model=model,development_n=len(development),selection_n=len(selection),test_n=len(test),
          model_source_sha256=sha(Path(__file__)),
          selection_grid=grid,tested_candidates=tests,selection_seed_count=10,test_seed_count='precision pilot determined, min 50',
          selection_successful_runs=len(select_runs),test_successful_runs=len(test_runs),failed_runs=0,
          precision_pilot_successful_runs=len(pilot_runs),
          untouched_confirmatory_holdout=False,metadata_conditioning='type/start/retrospectively stored threshold',
          fit_basis='nested temporal selection; online features use only closed observations; no test-based hyperparameter selection')
    dump(checkpoint,result)
    print(fold['name'],model,'selection',len(select_runs),'test',len(test_runs),'done',flush=True)
    return result


def collect(results):
    rows=[];params=[];runs=[]
    for r in results:
        for candidate in r['selection_grid']:
            params.append(dict(fold=r['fold']['name'],model=r['model'],config=candidate['config_id'],
                   parameters=json.dumps(candidate['config']),selection_objective=candidate['objective'],selection_pass=candidate['selection_pass']))
        for candidate in r['tested_candidates']:
            for m,s in candidate['summary'].items():
                rows.append(dict(fold=r['fold']['name'],model=r['model'],config=candidate['config_id'],metric=m,limit=LIMITS[m],
                                **s,selection_pass=candidate['selection_pass'],test_pass=candidate['diagnostic_test_pass'],
                                selected_by_development=candidate['selected_by_development'],test_proposals=r['test_n']))
        for phase in ('selection','test'):
            path=OUT/'data/model_runs'/r['fold']['name']/r['model']/f'{phase}_runs.csv'
            if path.stat().st_size>2:runs.append(pd.read_csv(path))
    table('Temporal_Validation',rows);table('Calibration_Parameters',params)
    table('Model_Run_Results',pd.concat(runs,ignore_index=True))
    best=pd.DataFrame(rows).query('selected_by_development')
    table('Model_Comparison',best.groupby(['model','metric']).agg(mean_error=('mean','mean'),worst_error=('mean','max'),folds_passed=('passed','sum'),folds=('fold','size')).reset_index())
    validated=[dict(fold=r['fold']['name'],model=r['model'],config=c['config_id'],selection_pass=c['selection_pass'],
                   test_pass=c['diagnostic_test_pass'],eligible_for_confirmation=c['selection_pass'] and c['diagnostic_test_pass'])
               for r in results for c in r['tested_candidates'] if r['model']!='V1']
    table('Validation_Gate',validated)
    dump(OUT/'logs/MODEL_EXECUTION.json',dict(successful_selection_runs=sum(r['selection_successful_runs'] for r in results),
          successful_test_runs=sum(r['test_successful_runs'] for r in results),failed_runs=sum(r['failed_runs'] for r in results),
          successful_precision_pilot_runs=sum(r['precision_pilot_successful_runs'] for r in results),
          eligible_model_fold_configurations=sum(v['eligible_for_confirmation'] for v in validated),
          no_fresh_holdout=True,calibration_method='Pattern-oriented simulated method of moments over fixed finite grids',
          inferential_limit='Intervals quantify simulation seed uncertainty; do not include all observed-sample or ownership uncertainty'))


def main():
    import sys
    protocol=setup()
    if 'features' in sys.argv:build_features();return
    if 'compact' in sys.argv:compact_existing();return
    lock=OUT/'configs/CANDIDATE_GRIDS.json'
    grids={m:configurations(m) for m in ('M0-A','M0-B','M0-C')}
    if lock.exists():assert load(lock)['grids']==grids,'Candidate grid changed after fitting began'
    else:dump(lock,dict(registered_utc=datetime.now(timezone.utc).isoformat(),grids=grids,
                        rationale='Broad participation log-odds calibration for the observed-wallet risk set; selected by patterns, never QC1 outcome'))
    from concurrent.futures import ProcessPoolExecutor
    tasks=[(f,m) for f in protocol['validation_folds'] for m in protocol['models']]
    # Protocol model labels include descriptions; canonical names are kept in files.
    tasks=[(f,m) for f in protocol['validation_folds'] for m in ('V1','M0-A','M0-B','M0-C')]
    with ProcessPoolExecutor(max_workers=8) as pool:
        futures=[pool.submit(run_fold,f,m) for f,m in tasks]
        results=[f.result() for f in futures]
    collect(results)


if __name__=='__main__':main()

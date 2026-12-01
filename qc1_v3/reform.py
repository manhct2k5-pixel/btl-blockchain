"""A real threshold reform is a forecast check, not identification of QC1 response."""
from collections import defaultdict
import numpy as np
import pandas as pd
from .common import *
from .behavior import predict,fast_measure,probabilities

LOW=pd.Timestamp('2025-03-31T16:30:26.199Z').timestamp()
HIGH=pd.Timestamp('2025-04-11T03:07:40.822Z').timestamp()
METRICS=('wallets','total_vp','yes_share','top1','nakamoto','withdrawal','passed')

def frozen_feature(ps,start,typ='poi'):
    past=sorted([p for p in ps if start-365*86400<=p['end']<start],key=lambda p:(p['end'],p['id']))
    history=defaultdict(list);typed=[i for i,p in enumerate(past) if p['type']==typ]
    for i,p in enumerate(past):
        for wallet,v,c in zip(p['wallet_ids'],p['weights'],p['choices']):history[wallet].append((i,v,c,p['end'],p['type']))
    ids=sorted(history);vp=np.array([history[w][-1][1] for w in ids]);q=np.quantile(vp,[1/3,2/3]);group=np.searchsorted(q,vp,side='right')
    count=np.array([sum(e[4]==typ for e in history[w]) for w in ids],float)
    trials=np.array([sum(i>=history[w][0][0] for i in typed) for w in ids],float)
    rates=[(count[group==i].sum()+1)/(trials[group==i].sum()+2) for i in range(3)]
    return dict(id='pre_reform',start=start,max_observed_end=max(p['end'] for p in past),type=typ,threshold=4000000,
        risk_ids=ids,last_vp=vp,typecounts=count,typetrials=trials,group=group,group_rates=rates,
        yescounts=np.array([sum(e[2]==1 and e[4]==typ for e in history[w]) for w in ids]),
        abstaincounts=np.array([sum(e[2]==2 and e[4]==typ for e in history[w]) for w in ids]),
        last_age=np.array([(start-history[w][-1][3])/86400 for w in ids]))

def main():
    setup();ps=cards();pre=[p for p in ps if p['type']=='poi' and LOW-365*86400<=p['start'] and p['end']<LOW]
    post=[p for p in ps if p['type']=='poi' and p['start']>HIGH and p['end']<HIGH+365*86400]
    data=[]
    for period,group in [('pre',pre),('post',post)]:
        for p in group:data.append(dict(id=p['id'],period=period,start=p['start'],end=p['end'],threshold=p['threshold'],evidence=p['evidence'],
            delegated_vp=None,delegation_status='not identified from frozen proposal cards',**fast_measure(p['weights'],p['choices'],p['threshold'])))
    d=pd.DataFrame(data)
    path=OUT/'DELEGATION_BY_PROPOSAL.csv'
    if path.exists():
        delegation=pd.read_csv(path)[['id','delegated_vp','delegated_share']]
        d=d.drop(columns=['delegated_vp','delegation_status']).merge(delegation,on='id',how='left',validate='one_to_one')
        d['delegation_status']='Reported Snapshot delegation strategy component; no double counting'
    table('PRE_POST_REFORM_DATA',d);f=frozen_feature(ps,LOW)
    # Choose scale using only pre-reform POI forecasts, never post outcomes.
    from .features import inputs
    features,_=inputs();byid={x['id']:x for x in features};cal=[]
    for scale in (.3,.6,1.,1.4):
        z=[predict(byid[p['id']],scale,900000+s)['wallets'] for s in range(5) for p in pre if p['id'] in byid]
        target=np.mean([len(p['weights']) for p in pre])
        cal.append((abs(np.mean(z)-target),scale))
    scale=min(cal)[1]
    dump(OUT/'configs/REFORM_MODEL_LOCK.json',dict(scale=scale,pre_n=len(pre),risk_wallets=len(f['risk_ids']),
        max_observed_end=f['max_observed_end'],cutoff=LOW,source_sha256=sha(Path(__file__)),post_used_for_fit=False,
        threshold_elasticity=0,threshold_elasticity_reason='No causally identified elasticity; model mechanism changes only, behavioral T response unestimated'))
    predictions=[];v2_features=[]
    for p in post:
        ff={**f,'id':p['id'],'start':p['start'],'end':p['end'],'threshold':p['threshold'],
            'last_age':f['last_age']+(p['start']-LOW)/86400,'pools':{'365':[q['id'] for q in pre]}}
        v2_features.append(ff)
        for seed in range(50):
            pred=predict(ff,scale,920000+seed)
            pred_fixed=predict({**ff,'threshold':float(np.median([x['threshold'] for x in pre]))},scale,920000+seed)
            for name,v in [('V3 frozen agents actual T',pred),('V3 frozen agents prior T',pred_fixed)]:
                predictions.append(dict(id=p['id'],seed=920000+seed,model=name,**v))
    # Same pre-only information set for V2 B/C; fixed representative parameters,
    # not V2's year-specific selected configurations or a claim of direct comparability.
    for name,config in [('M0-B frozen pre',dict(prior=5,scale=1.,lookback=365)),
                        ('M0-C frozen pre',dict(prior=5,scale=1.,lookback=365,half_life=180,adaptation=.5))]:
        for seed in range(50):
            for r in v2_frozen_forecast(v2_features,pre,name[:4],config,920000+seed):
                r['model']=name;r['yes_share']=r['yes']/(r['yes']+r['no']) if r['yes']+r['no'] else None
                predictions.append(r)
    preds=table('REFORM_PREDICTIONS',predictions)
    predata=d[d.period=='pre'];postdata=d[d.period=='post'];bench=[];forecast_values={}
    for metric in METRICS:
        y=predata[metric].astype(float);valid=y.notna();x=(predata.start-LOW)/86400
        design=np.c_[np.ones(valid.sum()),x[valid]];coef=np.linalg.lstsq(design,y[valid],rcond=None)[0]
        for model in ['Frozen pre mean','Pre-only OLS','V3 frozen agents actual T','V3 frozen agents prior T','M0-B frozen pre','M0-C frozen pre']:
            if model=='Frozen pre mean':forecast=np.full(len(postdata),y.mean())
            elif model=='Pre-only OLS':
                forecast=coef[0]+coef[1]*(postdata.start.to_numpy()-LOW)/86400
                forecast=np.clip(forecast,0,1) if metric in ('yes_share','top1','withdrawal','passed') else np.maximum(forecast,0)
            else:forecast=preds[preds.model==model].groupby('id')[metric].mean().reindex(postdata.id).to_numpy()
            actual=postdata[metric].astype(float).to_numpy();mask=np.isfinite(actual)&np.isfinite(forecast)
            forecast_values[(model,metric)]=np.asarray(forecast)
            tol=.05 if metric in ('yes_share','top1','withdrawal','passed') else .2*max(1.,float(y.mean()))
            bench.append(dict(model=model,metric=metric,pre_n=len(predata),post_n=len(postdata),coverage=int(mask.sum()),
                observed_post=float(np.nanmean(actual)),predicted_post=float(np.nanmean(forecast)),
                mean_bias=float(np.nanmean(forecast-actual)),MAE=float(np.mean(abs(forecast[mask]-actual[mask]))),tolerance=tol,
                mean_pattern_pass=abs(float(np.nanmean(forecast-actual)))<=tol,normal_label_available=False))
    b=table('BENCHMARK_COMPARISON',bench)
    tests=[];months=pd.to_datetime(postdata.start,unit='s',utc=True).dt.strftime('%Y-%m').to_numpy();unique=np.unique(months)
    gen=np.random.default_rng(980000);indices=gen.integers(len(unique),size=(5000,len(unique)))
    for metric in METRICS:
        actual=postdata[metric].astype(float).to_numpy();model=forecast_values[('V3 frozen agents actual T',metric)]
        for benchmark in ('Frozen pre mean','Pre-only OLS'):
            other=forecast_values[(benchmark,metric)];diff=abs(model-actual)-abs(other-actual);valid=np.isfinite(diff)
            chunks=np.array([[np.nansum(diff[(months==m)&valid]),sum((months==m)&valid)] for m in unique])
            sums=chunks[indices].sum(axis=1);delta=np.divide(sums[:,0],sums[:,1],out=np.full(5000,np.nan),where=sums[:,1]>0)
            upper=float(np.nanquantile(delta,1-.05/14));lower=float(np.nanquantile(delta,.05/14))
            tests.append(dict(metric=metric,benchmark=benchmark,mean_MAE_difference=float(np.nanmean(diff)),lower=lower,upper=upper,
                superiority=upper<0,months=len(unique),adjustment='Bonferroni14 one-sided monthly paired cluster bootstrap',
                scope='Temporal reanalysis, serial dependence and parameter uncertainty not fully covered'))
    testsdf=table('REFORM_BENCHMARK_TESTS',tests)
    monthly=d.copy();monthly['month']=pd.to_datetime(monthly.start,unit='s',utc=True).dt.strftime('%Y-%m')
    table('REFORM_MONTHLY',monthly.groupby(['period','month']).agg(proposals=('id','size'),wallets=('wallets','mean'),total_vp=('total_vp','mean'),
        top1=('top1','mean'),nakamoto=('nakamoto','mean'),pass_rate=('passed','mean'),pivotal_rate=('withdrawal','mean')).reset_index())
    # Interval timing and actual observed metadata remain separate.
    low500=[p for p in ps if p['type']=='poi' and p['threshold']==500000 and p['start']>LOW]
    metadata_first=min(low500,key=lambda p:p['start']) if low500 else None
    occupied=monthly.groupby('period').month.nunique().to_dict()
    dump(OUT/'logs/REFORM_GATE.json',dict(pre_n=len(pre),post_n=len(post),occupied_months=occupied,
        earliest_observed_500k=cohort_date(metadata_first),transition_lower=LOW,transition_upper=HIGH,
        mean_patterns_pass=bool(b[b.model=='V3 frozen agents actual T'].mean_pattern_pass.all()),
        benchmark_superiority_certified=bool(testsdf.superiority.all()),eligible=False,
        reason='No identified behavioral T elasticity; superiority criterion not certified. T reform is not QC1 field validation.',
        ITS_status='not_run_insufficient_occupied_months' if min(occupied.values())<12 else 'requires_confounding_identification',causal_identified=False))
    print('POI reform',len(pre),len(post),occupied,flush=True)

def cohort_date(p):
    return None if p is None else dict(id=p['id'],start_utc=pd.to_datetime(p['start'],unit='s',utc=True).isoformat(),threshold=p['threshold'],
        meaning='Current API metadata for a historical proposal, not proof of deployment time or non-retroactivity')

def v2_frozen_forecast(features,pre,model,config,seed):
    """Reimplement V2 B/C choice/participation equations on the identical frozen risk set.

    Donors are pre-reform only; adaptation state uses simulated earlier closed
    proposals. No observed post ballots enter any equation.
    """
    from .behavior import rng
    from scipy.special import expit,logit
    import heapq
    states={};pending=[];serial=0;rows=[]
    for f in features:
        while pending and pending[0][0]<f['start']:
            _,_,updates=heapq.heappop(pending);states.update(updates)
        gen=rng(seed,f['id']+model);donor=pre[int(gen.integers(len(pre)))];count=np.asarray(f['typecounts']);trials=np.asarray(f['typetrials'])
        rate=np.asarray(f['group_rates'])[np.asarray(f['group'])]
        prob=(count+config['prior']*rate)/(trials+config['prior'])
        prob=expit(logit(np.clip(prob,1e-6,1-1e-6))+np.log(config['scale']))
        latent=float(np.mean(np.asarray(donor['choices'])==1));abstain=float(np.mean(np.asarray(donor['choices'])==2))
        individual=(np.asarray(f['yescounts'])+5*latent)/(count+5);individual_ab=(np.asarray(f['abstaincounts'])+5*abstain)/(count+5)
        blend=.7 if model=='M0-B' else .5;y=blend*latent+(1-blend)*individual;ab=blend*abstain+(1-blend)*individual_ab
        if model=='M0-C':
            trace=np.array([states.get(wallet,0.) for wallet in f['risk_ids']]);recency=np.exp(-np.asarray(f['last_age'])/config['half_life'])
            prob=expit(logit(np.clip(prob,1e-6,1-1e-6))+config['adaptation']*(recency-.5+trace))
        active=gen.random(len(prob))<prob;u=gen.random(len(prob));choice=np.where(u<y,1,np.where(u<y+ab,2,0))
        if model=='M0-C':
            serial+=1;heapq.heappush(pending,(f['end'],serial,{wallet:float(z-p) for wallet,z,p in zip(f['risk_ids'],active,prob)}))
        w=np.asarray(f['last_vp'])[active];c=choice[active];m=fast_measure(w,c,f['threshold'])
        rows.append(dict(id=f['id'],seed=seed,yes=float(w[c==1].sum()),no=float(w[c==0].sum()),**m))
    return rows

if __name__=='__main__':main()

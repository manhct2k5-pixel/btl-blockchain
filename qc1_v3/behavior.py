"""Conditional wallet model with strictly closed-past features and no new agents."""
import hashlib,math
import numpy as np
import pandas as pd
from scipy.special import expit,logit
from scipy.stats import ks_2samp
from .common import *
from .mechanism import concentration

PATTERNS={'MH1':('total_vp',.2,'ks'),'MH2':('nakamoto',.2,'ks'),'MH3':('majority_wallet',.05,'rate'),
    'MH4':('wallets',.2,'ks'),'MH5':('passed',.05,'rate'),'MH6':('withdrawal',.05,'rate')}

def rng(seed,key):return np.random.default_rng(int(hashlib.sha256(f'V3:{seed}:{key}'.encode()).hexdigest()[:16],16))

def fast_measure(w,c,t,a=1.,cutoff=.1):
    from fractions import Fraction
    exact_a=str(a);a=float(Fraction(exact_a))
    w=np.asarray(w,float);c=np.asarray(c,int);y=float(w[c==1].sum());n=float(w[c==0].sum())
    e=float(np.minimum(w[c==1],a*t).sum());passed=bool(y>n and e>=t);total=float(w.sum())
    m=concentration(w);j=int(w.argmax()) if len(w) and total>0 else None;piv=False;dep=False
    if j is not None and w[j]/total>=cutoff:
        y2=y-(w[j] if c[j]==1 else 0);n2=n-(w[j] if c[j]==0 else 0)
        e2=e-(min(w[j],a*t) if c[j]==1 else 0)
        piv=passed!=bool(y2>n2 and e2>=t);dep=bool(passed and c[j]==1 and e2<t)
    # Fraction fallback when any decision can be affected by binary rounding.
    scale=max(1.,total,t)
    boundaries=[abs(y-n),abs(e-t)]
    if j is not None:boundaries.extend([abs(y2-n2) if w[j]/total>=cutoff else scale,abs(e2-t) if w[j]/total>=cutoff else scale])
    if min(boundaries)<1e-12*scale:
        from .mechanism import evaluate
        d=evaluate(w.tolist(),c.tolist(),t,exact_a,cutoff);passed=d['passed'];piv=d['withdrawal'];dep=d['threshold_dependency']
    return dict(wallets=len(w),total_vp=total,yes_share=y/(y+n) if y+n else None,
        passed=passed,withdrawal=piv,threshold_dependency=dep,majority_wallet=bool(m['top1']>.5) if total else False,**m)

def probabilities(f,scale=1.):
    count=np.asarray(f['typecounts'],float);trials=np.asarray(f['typetrials'],float)
    rates=np.asarray(f['group_rates'])[np.asarray(f['group'],int)]
    p=(count+5*rates)/(trials+5)
    p=expit(logit(np.clip(p,1e-7,1-1e-7))+math.log(scale)-math.log(2)*np.asarray(f['last_age'])/180)
    y=(np.asarray(f['yescounts'])+2.5)/(count+5)
    ab=(np.asarray(f['abstaincounts'])+1)/(count+5)
    return p,y,ab

def predict(f,scale,seed,alpha=1.,response=0.,sign=1):
    assert f['max_observed_end']<f['start']
    gen=rng(seed,f['id']);vp=np.asarray(f['last_vp'],float);p,y,ab=probabilities(f,scale)
    if response:
        loss=1-np.minimum(vp,alpha*f['threshold'])/np.maximum(vp,1e-30)
        # Relative to alpha=1: no policy response at M0.
        loss-=1-np.minimum(vp,f['threshold'])/np.maximum(vp,1e-30)
        p=expit(logit(np.clip(p,1e-7,1-1e-7))+sign*response*loss)
    active=gen.random(len(vp))<p;u=gen.random(len(vp));c=np.where(u<y,1,np.where(u<y+ab,2,0))
    return fast_measure(vp[active],c[active],f['threshold'],alpha)

def errors(obs,pred,development):
    results=[]
    def compare(oo,pp,prefix=''):
        for name,(col,limit,kind) in PATTERNS.items():
            a=np.array([p[col] for p in oo if p.get(col) is not None],float)
            b=np.array([p[col] for p in pp if p.get(col) is not None],float)
            value=float(ks_2samp(a,b).statistic) if kind=='ks' and len(a) and len(b) else abs(float(a.mean()-b.mean())) if len(a) and len(b) else None
            results.append(dict(metric=prefix+name,error=value,limit=limit,passed=value is not None and value<=limit))
    compare(obs,pred)
    for typ in sorted({p['type'] for p in obs}):
        oo=[p for p in obs if p['type']==typ];pp=[p for p in pred if p['type']==typ]
        if len(oo)>=30 and sum(p['type']==typ for p in development)>=30:compare(oo,pp,'MH7:'+typ+':')
        else:results.append(dict(metric='MH7:'+typ,error=None,limit=None,passed=False))
    return results

def main():
    setup()
    from .features import inputs
    features,book=inputs();allcards=list(book.values());rows=[];params=[];forecasts=[]
    for year in range(2023,2027):
        start=pd.Timestamp(f'{year}-01-01',tz='UTC').timestamp();before=pd.Timestamp(f'{year-1}-01-01',tz='UTC').timestamp();end=pd.Timestamp(f'{year+1}-01-01',tz='UTC').timestamp()
        selection=[f for f in features if before<=f['start']<start];test=[f for f in features if start<=f['start']<end]
        dev=[p for p in allcards if p['end']<before];scores=[]
        for scale in (.3,.6,1.,1.4):
            ss=[]
            for seed in range(5):
                pred=[dict(id=f['id'],type=f['type'],**predict(f,scale,610000+seed)) for f in selection]
                es=errors([book[f['id']] for f in selection],pred,dev)
                ss.append(np.mean([(e['error']/e['limit'])**2 for e in es if e['error'] is not None]))
            scores.append((float(np.mean(ss)),scale))
            params.append(dict(test_year=year,scale=scale,selection_loss=float(np.mean(ss)),selection_n=len(selection),train_end=before))
        scale=min(scores)[1]
        dump(OUT/f'configs/MODEL_LOCK_{year}.json',dict(year=year,scale=scale,prior=5,half_life_days=180,selection_end=start,test_start=start,
            data_previously_inspected=True,source_sha256=sha(Path(__file__)),locked_before_test=True))
        observed=[book[f['id']] for f in test]
        for seed in range(50):
            pred=[dict(id=f['id'],type=f['type'],seed=710000+seed,test_year=year,**predict(f,scale,710000+seed)) for f in test]
            forecasts.extend(pred)
            for e in errors(observed,pred,[p for p in allcards if p['end']<start]):rows.append(dict(year=year,seed=710000+seed,scale=scale,**e))
        print('Temporal V3',year,'scale',scale,'targets',len(test),flush=True)
    table('CALIBRATION_V3',params);d=table('MODEL_VALIDATION_METRICS',rows)
    pd.DataFrame(forecasts).to_csv(OUT/'data/behavior_predictions.csv.gz',index=False,compression='gzip')
    summaries=[]
    for (year,metric),g in d.groupby(['year','metric']):
        valid=g.error.dropna();lim=g.limit.iloc[0];mean=valid.mean() if len(valid) else None
        upper=mean+1.96*valid.std(ddof=1)/np.sqrt(len(valid)) if len(valid)>1 else None
        summaries.append(dict(year=year,metric=metric,mean_error=mean,MC_upper_95=upper,limit=lim,
            passed=upper is not None and pd.notna(lim) and upper<=lim,
            inference='Monte Carlo uncertainty only; temporal reanalysis of previously inspected data'))
    summary=table('TEMPORAL_VALIDATION_V3',summaries)
    gates=[]
    for year in range(2023,2027):
        s=summary[summary.year==year]
        sel=[p for p in allcards if p['year']==year-1 and p['evidence'] in ('A','B')]
        test=[p for p in allcards if p['year']==year and p['evidence'] in ('A','B')]
        support=len(sel)>=30 and len(test)>=30 and all(sum(p['type']==typ for p in sel)>=30 and sum(p['type']==typ for p in test)>=30 for typ in {p['type'] for p in test})
        gates.append(dict(year=year,patterns_pass=bool(s.passed.all()),selection_AB=len(sel),test_AB=len(test),verified_support=support,
            eligible=bool(s.passed.all() and support),QC1_response_identified=False))
    table('VALIDATION_GATE_V3',gates)
    old=pd.read_csv(V2/'tables/Model_Comparison.csv');old['version']='V2';old['same_task_as_v3']=False
    table('V2_MH_REFERENCE',old)
    dump(OUT/'logs/P4.json',dict(status='executed',eligible=sum(g['eligible'] for g in gates),validation_sequences=4*50,
        calibration_sequences=4*4*5,confirmed_QC1_field_response=False))

if __name__=='__main__':main()

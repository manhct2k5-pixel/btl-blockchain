"""Exact historical counterfactuals and proposal-clustered paired inference."""
from .common import *
from .mechanism import *
from datetime import datetime,timezone

def cohort(p):return {k:p[k] for k in ('id','type','year','evidence','start','end','threshold')}

def bootstrap(g,replicates=5000,block=1):
    # Calendar blocks include empty months; all proposals in a month travel together.
    months=pd.to_datetime(g.start,unit='s',utc=True).dt.tz_localize(None).dt.to_period('M').astype('int64')
    lo,hi=int(months.min()),int(months.max());K=hi-lo+1
    x=np.zeros((K,5))
    for i,m in enumerate(months):
        r=g.iloc[i];x[m-lo]+=[r.baseline_pivotal,r.withdrawal,r.baseline_pass,r.passed,1]
    gen=np.random.default_rng(73000+block)
    starts=gen.integers(K,size=(replicates,int(np.ceil(K/block))))
    idx=((starts[:,:,None]+np.arange(block))%K).reshape(replicates,-1)[:,:K]
    s=x[idx].sum(axis=1);s=s[s[:,4]>0]
    base,new,bp,np_,den=s.T
    R=np.divide(base-new,base,out=np.full(len(base),np.nan),where=base>0)
    L=(bp-np_)/den
    scores=np.c_[.8*base/den-new/den,.05-L]
    tail=.05/(2*12)
    return dict(R_low=float(np.nanquantile(R,tail)) if np.isfinite(R).any() else None,
        R_high=float(np.nanquantile(R,1-tail)) if np.isfinite(R).any() else None,
        L_low=float(np.quantile(L,tail)),L_high=float(np.quantile(L,1-tail)),
        H1_score_low=float(np.quantile(scores[:,0],tail)),H1_score_high=float(np.quantile(scores[:,0],1-tail)),
        H2_proxy_score_low=float(np.quantile(scores[:,1],tail)),H2_proxy_score_high=float(np.quantile(scores[:,1],1-tail)),
        bootstrap_valid=len(s),zero_baseline_bootstrap=int((base==0).sum()),calendar_months=K,
        bootstrap_R_median=float(np.nanmedian(R)) if np.isfinite(R).any() else None,
        bootstrap_R_sd=float(np.nanstd(R,ddof=1)) if np.isfinite(R).sum()>1 else None)

def summarize(g):
    b=int(g.baseline_pivotal.sum());n=len(g);bp=int(g.baseline_pass.sum());p=int(g.passed.sum())
    return dict(proposals=n,baseline_pivotal=b,pivotal=int(g.withdrawal.sum()),baseline_pass=bp,passed=p,
        pass_rate=p/n,whale_pivotal_rate=float(g.withdrawal.mean()),relative_reduction=1-g.withdrawal.sum()/b if b else None,
        pass_loss=(bp-p)/n,outcome_retention=float((g.baseline_pass==g.passed).mean()),
        approved_retention=p/bp if bp else None,blocked=int(g.blocked.sum()),new_pivotal=int(g.new_pivotal.sum()),
        pivotal_lost_blocked=int(g.pivotal_lost_blocked.sum()),majority_failure_rate=float(g.majority_failure.mean()),
        threshold_failure_rate=float(g.threshold_failure.mean()),vp_limited_mean=float(g.vp_limited.mean()))

def main():
    setup();ps=cards();verified=[p for p in ps if p['evidence'] in ('A','B') and p['total_vp']>0]
    data=[];roots=[];transitions=[]
    for p in verified:
        w,c,t=p['weights'],p['choices'],p['threshold'];b=evaluate(w,c,t);j=whale_index(w)
        full=critical(w,c,t)
        rem=critical([v for i,v in enumerate(w) if i!=j],[z for i,z in enumerate(c) if i!=j],t) if j is not None else full
        roots.append({**cohort(p),'alpha_full':str(full) if full is not None else None,
            'alpha_without':str(rem) if rem is not None else None,'whale_choice':c[j] if j is not None else None,
            'whale_wallet':p['wallet_ids'][j] if j is not None else None,'baseline_pass':b['passed'],'baseline_pivotal':b['withdrawal']})
        for a in ALPHAS:
            d=evaluate(w,c,t,a);r={**cohort(p),'alpha':a,**{k:float(v) if isinstance(v,F) else v for k,v in d.items()},
                'baseline_pass':b['passed'],'baseline_pivotal':b['withdrawal'],'blocked':b['passed'] and not d['passed'],
                'new_pivotal':not b['withdrawal'] and d['withdrawal'],
                'pivotal_removed':b['withdrawal'] and not d['withdrawal'],
                'pivotal_lost_blocked':b['withdrawal'] and not d['withdrawal'] and b['passed'] and not d['passed']}
            data.append(r)
            transitions.append({k:r[k] for k in ('id','type','year','evidence','alpha','baseline_pivotal','withdrawal','new_pivotal','pivotal_removed','pivotal_lost_blocked','blocked')})
    frame=table('HISTORICAL_REPLAY_V3',data);table('PIVOTALITY_TRANSITIONS',transitions);table('CRITICAL_ALPHA_V3',roots)
    summaries=[]
    for (e,a),g in frame.groupby(['evidence','alpha'],sort=False):
        s={**dict(evidence=e,alpha=a),**summarize(g),**bootstrap(g)}
        for h in ('H1','H2_proxy'):
            s[h+'_status']='sufficient_support' if s[h+'_score_low']>=0 else 'sufficient_failure' if s[h+'_score_high']<0 else 'insufficient_evidence'
        s['H2_normal_status']='insufficient_evidence'
        summaries.append(s)
    summary=table('REPLAY_SUMMARY',summaries)
    robustblocks=[]
    for (e,a),g in frame.groupby(['evidence','alpha'],sort=False):robustblocks.append(dict(evidence=e,alpha=a,block_months=3,**bootstrap(g,block=3)))
    table('BOOTSTRAP_BLOCK_SENSITIVITY',robustblocks)
    # Structural dependence diagnostic: shared-wallet components, without pretending seeds repair it.
    parent={p['id']:p['id'] for p in verified};first={}
    def find(k):
        while parent[k]!=k:parent[k]=parent[parent[k]];k=parent[k]
        return k
    for p in verified:
        for wallet in p['wallet_ids']:
            if wallet in first:parent[find(p['id'])]=find(first[wallet])
            else:first[wallet]=p['id']
    counts=pd.Series([find(p['id']) for p in verified]).value_counts()
    dump(OUT/'logs/DEPENDENCE.json',dict(components=len(counts),largest_component=int(counts.max()),proposals=len(verified),
        inference_limit='Month blocks do not fully control cross-month dependence through recurrent wallets; giant component precludes independent-component asymptotics.'))
    # Exact continuous partition, independently by evidence/type plus pooled.
    intervals=[]
    for grade in ('A','B'):
        for typ in ['ALL']+sorted({p['type'] for p in verified if p['evidence']==grade}):
            rr=[r for r in roots if r['evidence']==grade and (typ=='ALL' or r['type']==typ)]
            if not rr:continue
            points=sorted({F(0),F(1)}|{F(r[k]) for r in rr for k in ('alpha_full','alpha_without') if r[k] is not None})
            base=sum(r['baseline_pivotal'] for r in rr);bp=sum(r['baseline_pass'] for r in rr)
            for l,h in list(zip(points[:-1],points[1:]))+[(F(1),F(1))]:
                a=l if l else h/2
                passed=[r['alpha_full'] is not None and a>=F(r['alpha_full']) for r in rr]
                without=[r['alpha_without'] is not None and a>=F(r['alpha_without']) for r in rr]
                pivotal=sum(x!=y for x,y in zip(passed,without));R=1-pivotal/base if base else None;L=(bp-sum(passed))/len(rr)
                intervals.append(dict(evidence=grade,type=typ,left=str(l),right=str(h),left_inclusive=l>0,right_inclusive=l==h,
                    n=len(rr),baseline_pivotal=base,pivotal=pivotal,passed=sum(passed),R=R,L=L,
                    historical_proxy_feasible=bool(R is not None and R>=.2 and L<=.05),H2_normal_identified=False))
    table('CONTINUOUS_ALPHA_REGIONS',intervals)
    grouped=[]
    meta=pd.DataFrame([{**cohort(p),**concentration(p['weights']),'wallets':len(p['weights'])} for p in verified])
    for col in ('hhi','wallets'):
        meta[col+'_tercile']=pd.qcut(meta[col].rank(method='average'),3,labels=False,duplicates='drop')
    merged=frame.merge(meta[['id','hhi_tercile','wallets_tercile']],on='id',validate='many_to_one')
    for col in ('year','type','hhi_tercile','wallets_tercile'):
        for (value,a),g in merged.groupby([col,'alpha']):grouped.append(dict(group=col,value=value,alpha=a,**summarize(g),inferential=False))
    table('REPLAY_SUBGROUPS',grouped)
    sens=[]
    for cutoff in (.05,.1,.2):
        for a in ALPHAS:
            for p in verified:
                b=evaluate(p['weights'],p['choices'],p['threshold'],'1',cutoff);d=evaluate(p['weights'],p['choices'],p['threshold'],a,cutoff)
                sens.append(dict(id=p['id'],cutoff=cutoff,alpha=a,base=b['withdrawal'],new=d['withdrawal']))
    sf=pd.DataFrame(sens);table('WHALE_SENSITIVITY',sf.groupby(['cutoff','alpha']).agg(n=('id','size'),baseline=('base','sum'),pivotal=('new','sum')).reset_index())
    thresholds=[]
    for r in summary.to_dict('records'):
        for h1 in (.1,.2,.3):
            for h2 in (.025,.05,.1):thresholds.append(dict(evidence=r['evidence'],alpha=r['alpha'],H1_target=h1,loss_margin=h2,
                proxy_feasible=r['relative_reduction'] is not None and r['relative_reduction']>=h1 and r['pass_loss']<=h2))
    table('CRITERIA_SENSITIVITY',thresholds)
    table('VERIFIED_PROPOSALS_V3',pd.DataFrame([{k:v for k,v in p.items() if k not in ('weights','choices','wallet_ids')} for p in ps]))
    table('DATA_YEAR_COVERAGE',pd.DataFrame([dict(year=y,eligible=sum(p['year']==y for p in ps),A=sum(p['year']==y and p['evidence']=='A' for p in ps),B=sum(p['year']==y and p['evidence']=='B' for p in ps)) for y in range(2020,2027)]))
    row=summary[(summary.evidence=='B')&(summary.alpha=='1/3')].iloc[0]
    dump(OUT/'logs/P2.json',dict(status='complete',A=sum(p['evidence']=='A' for p in verified),B=sum(p['evidence']=='B' for p in verified),
        baseline_pivotal=int(row.baseline_pivotal),third_pivotal=int(row.pivotal),third_blocked=int(row.blocked),
        matches_V2_reference=bool((row.baseline_pivotal,row.pivotal,row.blocked)==(25,28,13)),protocol_sha256=sha(ROOT/'qc1_v3/protocol.json')))
    print(summary[['alpha','proposals','baseline_pivotal','pivotal','blocked','relative_reduction','pass_loss']].to_string(index=False),flush=True)

if __name__=='__main__':main()

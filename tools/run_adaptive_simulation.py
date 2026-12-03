"""Empirical-template conditional ABM; participation stresses are assumptions."""
from pathlib import Path
from itertools import product
from fractions import Fraction as F
import sys
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from dao_demo.engine import load_history
from dao_demo.adaptive import metrics
from qc1_v3.mechanism import decide,concentration

def measure(w,c,t,a,target):
    yes=c==1;no=c==0;y=(w*yes).sum(1);n=(w*no).sum(1)
    cap=np.minimum(w,float(F(str(a)))*t);e=(cap*yes).sum(1)
    ix=np.arange(len(w));safe=np.maximum(target,0);valid=target>=0
    vy=valid&yes[ix,safe];vn=valid&no[ix,safe]
    y2=y-vy*w[ix,safe];n2=n-vn*w[ix,safe];e2=e-vy*cap[ix,safe]
    passed=(y>n)&(e>=t);without=(y2>n2)&(e2>=t)
    near=np.minimum.reduce([abs(y-n),abs(e-t),abs(y2-n2),abs(e2-t)])<=1e-10*np.maximum(1,w.sum(1))
    for j in np.where(near)[0]:
        active=c[j]>=0;ww=w[j,active].tolist();cc=c[j,active].tolist()
        passed[j]=decide(ww,cc,t,a)['passed']
        keep=active.copy()
        if valid[j]:keep[safe[j]]=False
        without[j]=decide(w[j,keep].tolist(),c[j,keep].tolist(),t,a)['passed']
    return passed,passed^without

def run():
    out=ROOT/'artifacts/adaptive_governance';best=pd.read_csv(out/'best_by_type.csv',dtype={'beta':str,'alpha':str})
    rows=[];profiles=[]
    for typ in ['poi','draft','governance']:
        cards=sorted([p for p in load_history() if p['type']==typ],key=lambda p:(p['start'],p['id']))
        train=cards[:len(cards)*2//3];maxw=max(len(p['weights']) for p in train);t=cards[0]['threshold']
        for p in train:profiles.append(dict(type=typ,id=p['id'],wallets=len(p['weights']),vp=sum(p['weights']),
            T_ratio=t/sum(p['weights']),yes_wallet_share=np.mean(np.array(p['choices'])==1),**concentration(p['weights'])))
        policies=[('M0','1','1')]+[(r.mechanism,r.beta,r.alpha) for r in best[(best.scope==typ)&(best.L_budget==.02)].itertuples()]
        for seedset,start in [('reference',2026),('independent',9000)]:
            seeds=np.repeat(np.arange(start,start+50),30);W=[];C=[];U=[]
            for seed in range(start,start+50):
                rng=np.random.default_rng(seed)
                for k in rng.integers(0,len(train),30):
                    p=train[k];n=len(p['weights']);W.append(np.pad(p['weights'],(0,maxw-n)));C.append(np.pad(p['choices'],(0,maxw-n),constant_values=-1));U.append(rng.random(maxw))
            original=np.array(W,float);choices=np.array(C,int);u=np.array(U)
            for power,participation,response in product([.8,1,1.2],[.7,.85,1],[-.2,0,.2]):
                w=original if power==1 else np.power(original,power)/np.maximum(np.power(original,power).sum(1,keepdims=True),1)*original.sum(1,keepdims=True)
                baseline_c=np.where(u<participation,choices,-1);active=baseline_c>=0
                total=(w*active).sum(1);j=np.argmax(np.where(active,w,-1),axis=1)
                j=np.where((total>0)&(w[np.arange(len(w)),j]*10>=total),j,-1)
                wc=baseline_c[np.arange(len(w)),np.maximum(j,0)];wc=np.where(j>=0,wc,-1)
                bp,bv=measure(w,baseline_c,t,'1',j)
                for family,beta,alpha in policies:
                    nt=float(F(beta)*t);delta=(np.minimum(w,t)-np.minimum(w,float(F(alpha))*nt))/np.maximum(w,1)
                    pc=np.clip(participation+response*delta,0,1) if family!='M0' else participation
                    c=np.where(u<pc,choices,-1)
                    qp,qv=measure(w,c,nt,alpha,j)
                    for seed in range(start,start+50):
                        m=seeds==seed
                        rows.append(dict(type=typ,seedset=seedset,seed=seed,power=power,participation=participation,
                            response=response,mechanism=family,beta=beta,alpha=alpha,**metrics(bp[m],bv[m],qp[m],qv[m],wc[m])))
            print(typ,seedset,'done',flush=True)
    frame=pd.DataFrame(rows);frame.to_csv(out/'simulation_seed_results.csv.gz',index=False)
    keys=['type','seedset','power','participation','response','mechanism','beta','alpha'];agg=[]
    for key,g in frame.groupby(keys,sort=False):
        n=g.n.sum();b=g.m0_pivotal.sum();p=g.pivotal.sum();bl=g.blocked.sum();new=g.new_pass.sum()
        agg.append(dict(zip(keys,key),n=n,R=1-p/b if b else np.nan,L=(bl-new)/n,blocked=int(bl),new_pass=int(new),
            genuine_relief=int(g.genuine_relief.sum()),lost_blocked=int(g.lost_blocked.sum()),
            m0_pivotal=int(b),pivotal=int(p),seed_feasible_fraction=float(g.feasible.mean()),
            feasible=bool(b and 5*p<=4*b and 20*(bl-new)<=n)))
    pd.DataFrame(agg).to_csv(out/'simulation_conditions.csv',index=False)
    pd.DataFrame(agg).to_csv(ROOT/'dao_demo/data/adaptive_simulation.csv.gz',index=False)
    pd.DataFrame(profiles).to_csv(out/'empirical_training_profiles.csv',index=False)
if __name__=='__main__':run()

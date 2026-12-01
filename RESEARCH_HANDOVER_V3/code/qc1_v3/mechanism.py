"""Wallet-only QC1, exact arithmetic at all decision boundaries."""
from fractions import Fraction as F
import numpy as np

ALPHAS=('1','1/2','1/3','1/4','1/5','1/10')
def number(x):
    if isinstance(x,(bool,np.bool_)): raise ValueError('Boolean VP')
    return x if isinstance(x,F) else F(str(x))

def decide(weights,choices,threshold,alpha='1'):
    w=list(map(number,weights)); c=list(choices); t=number(threshold); a=number(alpha)
    if len(w)!=len(c) or any(v<0 for v in w) or t<0 or not 0<a<=1 or any(z not in (0,1,2) for z in c):raise ValueError('Invalid ballot')
    y=sum((v for v,z in zip(w,c) if z==1),F());n=sum((v for v,z in zip(w,c) if z==0),F())
    e=sum((min(v,a*t) for v,z in zip(w,c) if z==1),F())
    return dict(passed=y>n and e>=t,majority=y>n,threshold_met=e>=t,yes=y,no=n,effective_yes=e)

def critical(weights,choices,threshold):
    w=list(map(number,weights));c=list(choices);t=number(threshold)
    if len(w)!=len(c) or t<0 or any(v<0 for v in w) or any(z not in (0,1,2) for z in c):raise ValueError('Invalid ballot')
    y=[v for v,z in zip(w,c) if z==1];n=sum((v for v,z in zip(w,c) if z==0),F())
    if sum(y,F())<=n or sum(y,F())<t:return None
    if t==0:return F(0)
    z=sorted(v/t for v in y if v);prefix=F()
    for i,v in enumerate(z):
        a=(1-prefix)/(len(z)-i)
        if a<=v:return a
        prefix+=v
    raise AssertionError('Missing feasible root')

def whale_index(w,cutoff=.1):
    if not len(w) or sum(w)<=0:return None
    j=max(range(len(w)),key=lambda i:w[i])
    return j if number(w[j])/sum(map(number,w))>=number(cutoff) else None

def evaluate(w,c,t,a='1',cutoff=.1):
    d=decide(w,c,t,a);j=whale_index(w,cutoff);without=d
    if j is not None:without=decide([v for i,v in enumerate(w) if i!=j],[z for i,z in enumerate(c) if i!=j],t,a)
    return {**d,'withdrawal':bool(d['passed']!=without['passed']),
        'threshold_dependency':bool(j is not None and c[j]==1 and d['passed'] and without['effective_yes']<number(t)),
        'majority_failure':not d['majority'],'threshold_failure':not d['threshold_met'],
        'vp_limited':float(d['yes']-d['effective_yes']) if number(t)>0 else 0.}

def concentration(values):
    x=np.asarray(values,float)
    if np.any(~np.isfinite(x)) or np.any(x<0):raise ValueError('Invalid VP')
    if not len(x) or x.sum()==0:return dict(hhi=None,gini=None,nakamoto=None,top1=None,top5=None)
    s=np.sort(x);p=s[::-1]/s.sum()
    return dict(hhi=float(p@p),gini=float(2*(np.arange(1,len(s)+1)@s)/(len(s)*s.sum())-(len(s)+1)/len(s)),
        nakamoto=min(len(s),int(np.searchsorted(np.cumsum(p),.5,side='right')+1)),top1=float(p[0]),top5=float(p[:5].sum()))

def deduplicate(votes,cutoff):
    out={}
    for v in votes:
        if v['created']>cutoff:continue
        k=(v['proposal'],v['wallet'].lower())
        if k not in out or (v['created'],v['id'])>(out[k]['created'],out[k]['id']):out[k]=v
    return list(out.values())

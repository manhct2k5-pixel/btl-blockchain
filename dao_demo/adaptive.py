"""Exact continuous-alpha historical search with a fixed historical baseline."""
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import pandas as pd
from .engine import load_history
from qc1_v3.mechanism import critical,decide,whale_index,concentration

BETAS=['1','0.95','0.9','0.85','0.8','0.75','0.7','0.6','0.5']
DATA=Path(__file__).parent/'data'

def roots(card,beta):
    w,c=card['weights'],card['choices'];j=whale_index(w);t=F(str(card['threshold']))*F(str(beta))
    full=critical(w,c,t)
    rem=critical([v for i,v in enumerate(w) if i!=j],[v for i,v in enumerate(c) if i!=j],t) if j is not None else full
    return full,rem

def flags(root,alpha):
    return np.array([v is not None and v<=alpha for v in root],dtype=bool)

def metrics(bp,bv,qp,qv,whale_choices):
    n=len(bp)
    if not n:raise ValueError('Cannot evaluate empty cohort')
    b=int(bv.sum());blocked=bp&~qp;new=~bp&qp;lost=bv&~qv
    return dict(n=n,m0_pass=int(bp.sum()),passed=int(qp.sum()),m0_pivotal=b,pivotal=int(qv.sum()),
        R=1-int(qv.sum())/b if b else np.nan,L=float((blocked.sum()-new.sum())/n),
        pivotal_change_pp=float((qv.sum()-bv.sum())/n*100),blocked=int(blocked.sum()),new_pass=int(new.sum()),
        retained=int((bp&qp).sum()),retention=float((bp&qp).sum()/bp.sum()) if bp.any() else np.nan,
        genuine_relief=int((lost&bp&qp).sum()),lost_blocked=int((lost&blocked).sum()),
        new_pivotal=int((~bv&qv).sum()),pass_to_pass=int((bp&qp).sum()),pass_to_fail=int(blocked.sum()),
        fail_to_pass=int(new.sum()),fail_to_fail=int((~bp&~qp).sum()),
        changed_rate=float((blocked|new).mean()),pivotal_yes=int((qv&(whale_choices==1)).sum()),pivotal_no=int((qv&(whale_choices==0)).sum()),
        feasible=bool(b and 5*qv.sum()<=4*b and 20*(blocked.sum()-new.sum())<=n),
        blocked_rate=float(blocked.mean()),strict_no_new=bool(not new.any()))

def masks(cards):
    result={'ALL':np.ones(len(cards),dtype=bool)}
    for typ in ['poi','draft','governance']:
        m=np.array([p['type']==typ for p in cards])
        if not m.any():continue
        result[typ]=m
        if m.sum()<3:continue
        for key,getter in [('HHI',lambda p:concentration(p['weights'])['hhi']),('wallets',lambda p:len(p['weights']))]:
            vals=np.array([getter(p) for p in cards]);q=np.quantile(vals[m],[1/3,2/3])
            bins=np.searchsorted(q,vals,side='right')
            for k in range(3):
                if (m&(bins==k)).any():result[f'{typ}:{key}:{k+1}']=m&(bins==k)
    return result

def search(cards=None,betas=BETAS,alphas=None,progress=None):
    cards=load_history() if cards is None else cards
    if not cards:raise ValueError('Empty historical sample')
    betas=list(dict.fromkeys(str(F(str(b))) for b in betas))
    if any(not 0<F(b)<=2 for b in betas):raise ValueError('beta in (0,2]')
    base=[roots(p,1) for p in cards];bp=flags([p[0] for p in base],F(1));bv=bp^flags([p[1] for p in base],F(1))
    wc=np.array([p['choices'][j] if (j:=whale_index(p['weights'])) is not None else -1 for p in cards])
    groups=masks(cards);rows=[]
    for bi,beta in enumerate(betas):
        rr=[roots(p,beta) for p in cards]
        points=sorted({F(0),F(1),*(x for r in rr for x in r if x is not None and 0<x<=1)})
        candidates={a:(points[i+1] if i+1<len(points) else a) for i,a in enumerate(points) if a>0}
        if len(points)>1:candidates[points[1]/2]=points[1]
        for a in (alphas if alphas is not None else ['1','1/2','1/3','1/4','1/5','1/10','.8']):
            a=F(str(a))
            if not 0<a<=1:raise ValueError('alpha in (0,1]')
            candidates.setdefault(a,next((x for x in points if x>a),F(1)))
        for a,end in sorted(candidates.items()):
            qp=flags([r[0] for r in rr],a);qv=qp^flags([r[1] for r in rr],a)
            mechanism='M0' if beta=='1' and a==1 else 'QC1' if beta=='1' else 'T_only' if a==1 else 'QC-T'
            for scope,mask in groups.items():
                interval_start=max(x for x in points if x<=a)
                rows.append(dict(scope=scope,beta=beta,alpha=str(a),alpha_value=float(a),interval_start=str(interval_start),left_closed=interval_start>0,interval_end=str(end),
                    mechanism=mechanism,**metrics(bp[mask],bv[mask],qp[mask],qv[mask],wc[mask])))
        if progress:progress(bi+1,len(betas))
    frame=pd.DataFrame(rows)
    frame['pareto']=False
    for _,g in frame.groupby('scope'):
        states=g[['R','L']].dropna().drop_duplicates().to_numpy()
        valid=[]
        for r,l in g[['R','L']].to_numpy():
            valid.append(bool(np.isfinite(r) and not np.any((states[:,0]>=r)&(states[:,1]<=l)&((states[:,0]>r)|(states[:,1]<l)))))
        frame.loc[g.index,'pareto']=valid
    return frame

def select(frame):
    rows=[]
    for scope in ['ALL','poi','draft','governance']:
        for family in ['QC1','T_only','QC-T']:
            for limit in [.05,.02]:
                g=frame[(frame.scope==scope)&(frame.mechanism==family)&(frame.L<=limit)&frame.R.notna()].copy()
                if g.empty:continue
                g['beta_distance']=g.beta.map(lambda b:abs(1-float(F(b))))
                r=g.sort_values(['R','blocked','new_pass','beta_distance','alpha_value'],ascending=[False,True,True,True,False]).iloc[0].to_dict()
                rows.append(dict(**r,L_budget=limit))
    return pd.DataFrame(rows)

def policy_replay(cards,beta,alpha):
    rows=[]
    for p in cards:
        j=whale_index(p['weights']);r=roots(p,beta);b=roots(p,1)
        bp=b[0] is not None and b[0]<=1;bw=b[1] is not None and b[1]<=1
        qp=r[0] is not None and r[0]<=F(str(alpha));qw=r[1] is not None and r[1]<=F(str(alpha))
        rows.append(dict(id=p['id'],type=p['type'],T0=p['threshold'],T_new=float(F(str(p['threshold']))*F(str(beta))),
            beta=beta,alpha=alpha,m0_pass=bp,passed=qp,m0_without=bw,without=qw,
            m0_pivotal=bp!=bw,pivotal=qp!=qw,genuine_relief=bp and qp and bp!=bw and qp==qw,
            whale_id=p['wallet_ids'][j] if j is not None else None))
    return pd.DataFrame(rows)

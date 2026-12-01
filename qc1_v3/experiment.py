"""Paired conditional scenarios. No creation, splitting or reassignment of wallets/VP."""
from .common import *
from .mechanism import ALPHAS,F
from .behavior import rng,probabilities,fast_measure
from scipy.special import expit,logit
import numpy as np
import pandas as pd

RESPONSES=[('none',0.,1)]+[(f'{strength:g}_{sign:+d}',strength,sign) for strength in (.25,.5,1.) for sign in (-1,1)]

def prepare():
    from .features import inputs
    features,_=inputs();lookup={f['id']:f for f in features};ps=[p for p in cards() if p['evidence'] in ('A','B') and p['total_vp']>0]
    m=pd.DataFrame([dict(id=p['id'],hhi=p['hhi'],wallets=p['wallets']) for p in ps])
    for col in ('hhi','wallets'):
        cuts=np.quantile(m[col],[1/3,2/3]);m[col+'_level']=np.searchsorted(cuts,m[col],side='right')
    table('SCENARIO_EMPIRICAL_CELLS',m)
    prepared=[]
    for p in ps:
        f=lookup.get(p['id']);w=np.asarray(p['weights'],float)
        if f is None:continue
        prob,y,ab=probabilities(f,1.);ix={int(k):i for i,k in enumerate(f['risk_ids'])}
        walletindex=load(V2/'data/wallet_index.json')
        # IDs in cards are address strings; V2 compact risk IDs index the frozen address dictionary.
        addr={walletindex[int(k)]:i for i,k in enumerate(f['risk_ids'])}
        fallback=float(np.mean(prob));fallback_y=float(np.mean(y));fallback_ab=float(np.mean(ab))
        pp=np.array([prob[addr[k]] if k in addr else fallback for k in p['wallet_ids']])
        yy=np.array([y[addr[k]] if k in addr else fallback_y for k in p['wallet_ids']])
        aa=np.array([ab[addr[k]] if k in addr else fallback_ab for k in p['wallet_ids']])
        row=m[m.id==p['id']].iloc[0]
        prepared.append(dict(p=p,w=w,prob=pp,y=yy,ab=aa,concentration=int(row.hhi_level),participation=int(row.wallets_level)))
    return prepared

def simulate(env,a,strength,sign,seed):
    p,w=env['p'],env['w'];t=p['threshold'];af=float(F(a));gen=rng(seed,p['id'])
    up,uc,coord=gen.random((3,len(w)));order=gen.permutation(len(w))
    loss=(np.minimum(w,t)-np.minimum(w,af*t))/np.maximum(w,1e-30)
    probability=expit(logit(np.clip(env['prob'],1e-7,1-1e-7))+sign*strength*loss)
    active=up<probability;c=np.where(uc<env['y'],1,np.where(uc<env['y']+env['ab'],2,0))
    yes=no=0.
    for i in order:
        if not active[i]:continue
        if a!='1' and coord[i]<strength*loss[i]/2 and yes!=no:c[i]=int(yes>no)
        yes+=w[i] if c[i]==1 else 0;no+=w[i] if c[i]==0 else 0
    d=fast_measure(w[active],c[active],t,a)
    return dict(passed=d['passed'],pivotal=d['withdrawal'],wallets=d['wallets'],total_vp=d['total_vp'])

def sequence(envs,seed,response):
    name,strength,sign=response;out=[]
    for a in ALPHAS:
        cell={}
        for env in envs:
            key=(env['concentration'],env['participation']);d=simulate(env,a,strength,sign,seed)
            cell.setdefault(key,[]).append(d)
        for (c,p),values in cell.items():
            out.append(dict(seed=seed,response=name,alpha=a,concentration=c,participation=p,n_proposals=len(values),
                pass_rate=float(np.mean([v['passed'] for v in values])),pivotal_rate=float(np.mean([v['pivotal'] for v in values])),
                turnout=float(np.mean([v['wallets'] for v in values])),total_vp=float(np.mean([v['total_vp'] for v in values]))))
    return out

def paired(d):
    base=d[d.alpha=='1'].drop(columns=['alpha']).rename(columns={'pass_rate':'base_pass','pivotal_rate':'base_pivotal'})
    keys=['seed','response','concentration','participation']
    return d.merge(base[keys+['base_pass','base_pivotal']],on=keys,validate='many_to_one')

def main():
    setup();envs=prepare();pilot=[]
    source_lock=OUT/'configs/SCENARIO_CACHE_LOCK.json'
    signature={name:sha(ROOT/'qc1_v3'/name) for name in ('experiment.py','behavior.py','mechanism.py','features.py')}
    if source_lock.exists():assert load(source_lock)['source_files']==signature,'Cached results belong to different source; use a new output directory'
    for response in RESPONSES:
        for seed in range(10):pilot.extend(sequence(envs,810000+seed,response))
    d=paired(pd.DataFrame(pilot));half=[]
    for _,g in d.groupby(['response','alpha','concentration','participation']):
        half.extend([1.96*(g.base_pass-g.pass_rate).std(ddof=1)/np.sqrt(len(g)),1.96*(g.base_pivotal-g.pivotal_rate).std(ddof=1)/np.sqrt(len(g))])
    maxhalf=max(half);required=max(50,int(np.ceil(10*(maxhalf/.02)**2)));N=min(500,required)
    table('PILOT_RUNS_V3',d)
    dump(OUT/'configs/PRECISION_V3.json',dict(pilot_seeds=10,max_paired_halfwidth=maxhalf,target=.02,required_seeds=required,final_seeds=N,cap=500,
        predicted_target_reached=required<=500,normal_labels=False,confirmed=False))
    final=[]
    for response in RESPONSES:
        path=OUT/f'data/scenario_{response[0]}.csv.gz'
        if path.exists():rows=pd.read_csv(path).to_dict('records')
        else:
            rows=[]
            for seed in range(N):rows.extend(sequence(envs,820000+seed,response))
            pd.DataFrame(rows).to_csv(path,index=False,compression='gzip')
        final.extend(rows)
        print('Scenario',response[0],'seeds',N,'rows',len(rows),flush=True)
    f=paired(pd.DataFrame(final));table('EXPERIMENT_RUNS_V3',f)
    summaries=[]
    for keys,g in f.groupby(['response','alpha','concentration','participation']):
        bp=g.base_pivotal.mean();R=1-g.pivotal_rate.mean()/bp if bp else None;L=(g.base_pass-g.pass_rate).mean()
        dif=g.base_pivotal-g.pivotal_rate;loss=g.base_pass-g.pass_rate
        summaries.append(dict(response=keys[0],alpha=keys[1],concentration=keys[2],participation=keys[3],seeds=len(g),
            proposals=int(g.n_proposals.iloc[0]),base_pivotal=bp,pivotal=g.pivotal_rate.mean(),base_pass=g.base_pass.mean(),pass_rate=g.pass_rate.mean(),
            R=R,L=L,paired_pivotal_diff_mean=dif.mean(),paired_pivotal_diff_median=dif.median(),paired_pivotal_diff_sd=dif.std(ddof=1),
            MC_halfwidth_pivotal=1.96*dif.std(ddof=1)/np.sqrt(len(g)),MC_halfwidth_loss=1.96*loss.std(ddof=1)/np.sqrt(len(g)),
            H1_proxy=R is not None and R>=.2,H2_proxy=L<=.05,normal_H2='insufficient_evidence',confirmed=False,
            standardized_paired_effect=dif.mean()/dif.std(ddof=1) if dif.std(ddof=1)>0 else None))
    s=table('EXPERIMENT_SUMMARY_V3',summaries);robust=[]
    for a,g in s.groupby('alpha'):
        defined=bool(g.R.notna().all());feasible=bool(defined and g.H1_proxy.all() and g.H2_proxy.all())
        robust.append(dict(alpha=a,scenarios=len(g),R_defined_all=defined,worst_R=g.R.min(),worst_L=g.L.max(),
            joint_proxy_scenarios=int((g.H1_proxy&g.H2_proxy).sum()),proxy_feasible=feasible,
            real_policy_status='insufficient_evidence',scope='Conditional assumptions, finite alpha grid'))
    r=table('ROBUST_SCENARIO_REGIONS',robust)
    dump(source_lock,dict(source_files=signature,protocol_sha256=sha(ROOT/'qc1_v3/protocol.json'),seeds=N))
    dump(OUT/'logs/P5_P6.json',dict(status='hypothetical_scenarios_executed',environments=len(envs),responses=len(RESPONSES),final_seeds=N,
        occupied_cells=len({(e['concentration'],e['participation']) for e in envs}),
        final_cell_sequences=len(final),pilot_cell_sequences=len(pilot),confirmatory_runs=0,normal_labels_available=False,
        reason='Failed or unverified behavior gate and no normal-proposal labels. Seeds describe conditional uncertainty only.'))

if __name__=='__main__':main()

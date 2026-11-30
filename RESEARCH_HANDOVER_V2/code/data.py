"""One wallet-level diagnostic definition shared by observation and all models."""
from collections import defaultdict
from datetime import datetime,timezone
from fractions import Fraction as F
import gzip
import json
import math
import numpy as np
import pandas as pd
from qc1_research.core import decide,metrics
from .common import OUT,V1,DATA,load,dump,table,setup,sha


def timestamp(s):return datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()


def measure(weights,choices,threshold):
    w=np.asarray(weights,dtype=float);c=np.asarray(choices,dtype=int)
    if len(w)!=len(c) or np.any(w<0) or not np.isfinite(w).all() or threshold<0:raise ValueError('Invalid ballot')
    y=float(w[c==1].sum());n=float(w[c==0].sum());total=float(w.sum())
    m=metrics(w)
    passed=y>n and y>=threshold
    withdrawal=False;switch=False;dependency=False
    if total and len(w):
        j=int(w.argmax());v=w[j]
        if v/total>=.1:
            y2=y-(v if c[j]==1 else 0);n2=n-(v if c[j]==0 else 0)
            without=y2>n2 and y2>=threshold
            withdrawal=passed!=without
            y3=y2+(v if c[j]==0 else 0);n3=n2+(v if c[j]==1 else 0)
            switch=passed!=(y3>n3 and y3>=threshold)
            dependency=bool(passed and c[j]==1 and y2<threshold)
    return dict(total_vp=total,nakamoto=m['nakamoto'],majority_wallet=bool(m['top1']>.5) if total else False,
                wallets=len(w),passed=bool(passed),withdrawal=bool(withdrawal),switch=bool(switch),
                threshold_dependency=bool(dependency),hhi=m['hhi'],gini=m['gini'],top1=m['top1'],
                yes=y,no=n,threshold=threshold,yes_wallet_share=float(np.mean(c==1)) if len(w) else None)


def critical_alpha(yes,no,threshold):
    y=[F(str(v)) for v in yes];n=sum((F(str(v)) for v in no),F());t=F(str(threshold))
    if t<0 or any(v<0 for v in y):raise ValueError('Invalid threshold/VP')
    if sum(y,F())<=n or sum(y,F())<t:return None
    if t==0:return F(0)
    z=sorted(v/t for v in y if v>0);prefix=F()
    for i,v in enumerate(z):
        a=(1-prefix)/(len(z)-i)
        if a<=v:return max(a,F())
        prefix+=v
    raise AssertionError('Feasible proposal must have critical alpha')


def build():
    setup()
    lock=load(OUT/'configs/EVIDENCE_DECISION_LOCK.json')
    assert lock['registry_sha256']==sha(OUT/'GOVERNANCE_RULE_REGISTRY.csv')
    registry=pd.read_csv(OUT/'GOVERNANCE_RULE_REGISTRY.csv').fillna('')
    p=load(DATA/'proposals.json');v=load(DATA/'votes.json');g=load(DATA/'governance.json')
    groups=defaultdict(list)
    for x in v:groups[x['proposal']['id']].append(x)
    gov={x['snapshot_id']:x for x in g}
    eligible=set(pd.read_csv(V1/'tables/Concentration_Metrics.csv').query('candidate_eligible').snapshot_id)
    cards=[];verified=[]
    for x in sorted(p,key=lambda p:(p['start'],p['id'])):
        if x['id'] not in eligible:continue
        votes=groups[x['id']];meta=gov[x['id']]
        labels=[s.lower().strip() for s in x['choices']]
        weights=[z['vp'] for z in votes]
        choices=[1 if labels[z['choice']-1]=='yes' else 0 if labels[z['choice']-1]=='no' else 2 for z in votes]
        t=meta['required_to_pass'];grade='C';rule_id='C-OTHER-API'
        for r in registry.itertuples():
            if (r.confidence=='B' and meta['type']==r.proposal_types and t==float(r.threshold)
                and x['start']>=timestamp(r.effective_lower_bound) and x['end']<timestamp(r.effective_upper_bound)):
                grade='B';rule_id=r.rule_id;break
        adjusted=bool(meta.get('passed_by') or meta.get('rejected_by'))
        administrative=meta['status'] not in ('passed','enacted','rejected')
        rawstatus={'passed':True,'enacted':True,'rejected':False}.get(meta['status'])
        card=dict(id=x['id'],start=x['start'],end=x['end'],created=x['created'],year=datetime.fromtimestamp(x['start'],timezone.utc).year,
                  type=meta['type'],threshold=t,wallet_ids=[z['voter'].lower() for z in votes],weights=weights,choices=choices,
                  evidence=grade,rule_id=rule_id,manual_intervention=adjusted,administrative_status=administrative,
                  official_status=meta['status'],official_vote_pass=rawstatus,
                  grants_budget_layer=meta['type']=='grant',enacted=meta.get('enacted'),enacting_tx=meta.get('enacting_tx'))
        card.update(measure(weights,choices,t))
        cards.append(card)
        verified.append({k:val for k,val in card.items() if k not in ('wallet_ids','weights','choices')})
    with gzip.open(OUT/'data/proposal_cards.json.gz','wt',encoding='utf-8') as f:json.dump(cards,f)
    df=table('VERIFIED_PROPOSALS',verified)
    df.to_csv(OUT/'VERIFIED_PROPOSALS.csv',index=False,encoding='utf-8-sig')
    table('Empirical_Distributions',df.groupby(['year','type']).agg(n=('id','size'),vp_median=('total_vp','median'),
        wallets_median=('wallets','median'),nakamoto_median=('nakamoto','median'),majority_rate=('majority_wallet','mean'),
        pass_rate=('passed','mean'),withdrawal_rate=('withdrawal','mean'),hhi_mean=('hhi','mean'),threshold_median=('threshold','median')).reset_index())
    table('Metric_Alignment',[dict(metric='MH6',V1='Historical withdrawal-only on nonmissing whale subset versus synthetic withdrawal-or-switch owner rate',
        V2='Largest participating wallet >=.1 share; withdrawal-only outcome change; denominator all eligible binary positive-total proposals',
        old_v1_unchanged=True,criterion=.05)])
    dump(OUT/'logs/DATA_BUILD.json',dict(eligible_cards=len(cards),grades=df.evidence.value_counts().to_dict(),
        zero_threshold=int((df.threshold==0).sum()),V1_raw_unchanged=True,definition_locked_before_validation=True))
    print('cards',len(cards),'grades',df.evidence.value_counts().to_dict(),flush=True)


def cards():
    with gzip.open(OUT/'data/proposal_cards.json.gz','rt',encoding='utf-8') as f:return json.load(f)


def replay():
    data=cards();original=load(OUT/'configs/PREREGISTRATION_V2.json')['protocol']['alphas_original']
    alphas=list(dict.fromkeys(original+[str(F(i,20)) for i in range(1,21)]))
    rows=[];critical=[]
    for p in data:
        if p['evidence'] not in ('A','B'):continue
        yes=[v for v,c in zip(p['weights'],p['choices']) if c==1];no=[v for v,c in zip(p['weights'],p['choices']) if c==0]
        acrit=critical_alpha(yes,no,p['threshold'])
        critical.append(dict(id=p['id'],type=p['type'],year=p['year'],evidence=p['evidence'],baseline_pass=p['passed'],
            critical_alpha=str(acrit) if acrit is not None else None,critical_alpha_float=float(acrit) if acrit is not None else None,
            threshold=p['threshold'],threshold_zero_noop=p['threshold']==0,manual_intervention=p['manual_intervention']))
        for a in alphas:
            d=decide(yes,no,p['threshold'],a)
            w=np.asarray(p['weights']);c=np.asarray(p['choices']);j=int(w.argmax()) if len(w) else None
            withdrawal=False;dependency=False
            if j is not None and w.sum()>0 and w[j]/w.sum()>=.1:
                removed=np.arange(len(w))!=j
                dd=decide(w[(c==1)&removed],w[(c==0)&removed],p['threshold'],a)
                withdrawal=d['passed']!=dd['passed']
                dependency=bool(d['passed'] and c[j]==1 and dd['effective_yes']<p['threshold'])
            rows.append(dict(id=p['id'],type=p['type'],year=p['year'],evidence=p['evidence'],alpha=a,
                baseline_pass=p['passed'],qc1_pass=d['passed'],outcome_retained=d['passed']==p['passed'],
                approved_blocked=p['passed'] and not d['passed'],withdrawal=withdrawal,threshold_dependency=dependency,
                manual_intervention=p['manual_intervention'],pure_official_match=p['passed']==p['official_vote_pass'] if p['official_vote_pass'] is not None else None,
                scope='main_A' if p['evidence']=='A' else 'supplementary_B'))
    df=table('Historical_Replay_V2',rows,columns=None if rows else ['id','type','year','evidence','alpha','baseline_pass','qc1_pass'])
    table('Critical_Alpha',critical)
    groups=[]
    if len(df):
        for keys,g in df.groupby(['evidence','type','alpha']):
            base=int(g.baseline_pass.sum())
            groups.append(dict(evidence=keys[0],type=keys[1],alpha=keys[2],proposals=len(g),baseline_approved=base,
                retained_outcome_rate=g.outcome_retained.mean(),approved_retained_rate=(base-g.approved_blocked.sum())/base if base else None,
                blocked_approved=int(g.approved_blocked.sum()),withdrawal_rate=g.withdrawal.mean(),threshold_dependency_rate=g.threshold_dependency.mean()))
    table('Historical_Tradeoff',groups)
    # All B proposals remain in the pure-vote reconstruction even if official status was changed.
    comparisons=[]
    for p in data:
        if p['evidence'] not in ('A','B'):continue
        comparisons.append(dict(id=p['id'],evidence=p['evidence'],type=p['type'],year=p['year'],
             pure_vote_pass=p['passed'],official_vote_pass=p['official_vote_pass'],match=p['passed']==p['official_vote_pass'] if p['official_vote_pass'] is not None else None,
             manual=p['manual_intervention'],administrative_status=p['administrative_status'],grant_budget_layer=p['grants_budget_layer'],
             execution=p['enacted'],execution_tx=p['enacting_tx'],execution_receipt_verified=False))
    table('Pure_Vote_Status_Separation',comparisons)
    dump(OUT/'logs/REPLAY_V2.json',dict(A_proposals=sum(p['evidence']=='A' for p in data),B_proposals=sum(p['evidence']=='B' for p in data),
        rows=len(rows),alphas=alphas,outcome_matching_not_used_for_selection=True,formal_A_complete=False))


if __name__=='__main__':
    import sys
    build() if 'build' in sys.argv else replay()

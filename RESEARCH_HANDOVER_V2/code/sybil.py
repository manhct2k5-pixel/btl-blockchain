"""Analytical wallet-cap bounds, not a newly calibrated attack experiment."""
from fractions import Fraction as F
import math
import numpy as np
import pandas as pd
from qc1_research.core import decide,split_resource,metrics
from .common import OUT,V1,load,dump,table


def allocation(vp,locked_fraction,k):
    w,f=F(vp),F(locked_fraction)
    if not 0<=f<=1 or w<0 or type(k) is not int or k<1:raise ValueError('Invalid owner resources')
    transferable=w*(1-f)
    parts=[transferable/k]*k;parts[0]+=w*f
    assert sum(parts)==w
    return parts


def max_effective(vp,threshold,alpha,k,locked_fraction=F(0)):
    w,t,a,f=map(F,(vp,threshold,alpha,locked_fraction))
    if not 0<a<=1 or t<0 or not 0<=f<=1:raise ValueError('Invalid mechanism domain')
    if k=='unlimited':return min(w*f,a*t)+w*(1-f) if t>0 else F(0)
    return sum((min(v,a*t) for v in allocation(w,f,k)),F())


def affordable_k(requested,budget_cost_ratio):
    if budget_cost_ratio=='unlimited':return requested
    affordable=1+int(F(budget_cost_ratio))
    return affordable if requested=='unlimited' else min(requested,affordable)


def run():
    alphas=list(dict.fromkeys(load(OUT/'logs/REPLAY_V2.json')['alphas']))
    rows=[];cases=[]
    for alpha in alphas:
        a=F(alpha)
        for locked in (F(0),F(1,2),F(1)):
            for cost in (0,1,3,15,'unlimited'):
                for requested in (1,2,4,8,16,'unlimited'):
                    actual=affordable_k(requested,cost)
                    feasible=success0=success1=successk=0
                    for w in (F(1,2),F(1),F(2),F(5),F(10)):
                        for n in (F(1,2),F(1),F(2)):
                            honest_yes=[F(1,64)]*16  # Total .25*T, never reaches T without owner.
                            m0=decide(honest_yes+[w],[n],1)['passed']
                            e_honest=sum(min(v,a) for v in honest_yes)
                            y=sum(honest_yes)+w
                            one=y>n and e_honest+max_effective(w,1,a,1,locked)>=1
                            split=y>n and e_honest+max_effective(w,1,a,actual,locked)>=1
                            cases.append(dict(alpha=alpha,locked_share=float(locked),budget_cost_ratio=str(cost),requested_wallets=str(requested),
                                affordable_wallets=str(actual),whale_vp_over_threshold=float(w),honest_yes_over_threshold=.25,
                                honest_no_over_threshold=float(n),m0_pass=m0,qc1_one_pass=one,qc1_split_pass=split,
                                original_owner_vp=float(w),effective_owner_contribution=float(max_effective(w,1,a,actual,locked)),
                                threshold=1,kind='deterministic_theoretical_case'))
                            feasible+=int(m0);success0+=int(m0);success1+=int(one);successk+=int(split)
                    defense1=(success0-success1)/15
                    defensek=(success0-successk)/15
                    retain=defensek/defense1 if defense1>0 else None
                    rows.append(dict(alpha=alpha,locked_share=float(locked),budget_cost_ratio=str(cost),requested_wallets=str(requested),
                         affordable_wallets=str(actual),opportunities=15,feasible_opportunities=feasible,
                         m0_success=success0/15,qc1_one_success=success1/15,qc1_split_success=successk/15,
                         success_per_feasible=successk/feasible if feasible else None,
                         H3_v1_difference=(successk-success0)/15,H3_v1_point_meets=(successk-success0)/15<=.05,
                         one_wallet_defense=defense1,remaining_defense=defensek,defense_loss=defense1-defensek,
                         defense_retention=retain,H3_v2_retains_80pct=retain>=.8 if retain is not None else None,
                         scope='analytical_fixed_ballot_scenarios_not_empirical_attack_probability'))
    frame=table('Sybil_Bounds_V2',rows)
    table('Sybil_Case_Detail',cases)
    table('Original_H3_V1',pd.read_csv(V1/'tables/Hypothesis_Testing.csv').query("hypothesis=='H3'"))
    concentration=[]
    for k in (1,2,4,8,16):
        wallets=allocation(70,F(0),k)+[10,10,10]
        concentration.append(dict(wallets=k,wallet_hhi=metrics(wallets)['hhi'],owner_hhi=metrics([70,10,10,10])['hhi'],
             wallet_nakamoto=metrics(wallets)['nakamoto'],owner_nakamoto=metrics([70,10,10,10])['nakamoto'],
             owner_vp=70,total_vp=sum(wallets),scope='fixed resources and participation'))
    table('Owner_Wallet_Concentration',concentration)
    dump(OUT/'logs/SYBIL_BOUNDS.json',dict(deterministic_scenario_rows=len(rows),ballot_cases_per_row=15,
         random_simulations=0,real_transactions=0,old_H3_rewritten=False,
         new_criterion='At least .8 of positive one-wallet defense retained; otherwise undefined',
         empirical_costs_estimated=False))


if __name__=='__main__':run()

"""Counts, correct denominators, conditional Wilson intervals and paired differences."""
from collections import defaultdict
from fractions import Fraction as F
from math import sqrt
from metrics import wilson_interval

def ratio(k,n):return None if n==0 else k/n
def interval(k,n):return None if n==0 else list(wilson_interval(k,n))
def describe(values):
    a=[float(x) for x in values if x is not None]
    if not a:return dict(n=0,mean=None,sd=None,min=None,max=None)
    mean=sum(a)/len(a)
    return dict(n=len(a),mean=mean,sd=sqrt(sum((x-mean)**2 for x in a)/(len(a)-1)) if len(a)>1 else None,
        min=min(a),max=max(a))
def summarize(rows):
    eligible=[r for r in rows if r.get('eligible') is True]
    attempted=[r for r in eligible if r['attempted']]
    known=[r for r in attempted if r['success'] is not None]
    unknown=len(attempted)-len(known)
    successes=sum(r['success'] is True for r in known)
    count=dict(worlds=len(rows),eligible=len(eligible),infeasible=sum(r.get('eligible') is False for r in rows),
        not_ready=sum(r.get('eligible') is None for r in rows),declined=sum(not r['attempted'] for r in eligible),
        attempted=len(attempted),known_attempted=len(known),unknown_outcome=unknown,
        success=successes,failure=sum(r['success'] is False for r in known))
    cost_rows=[r for r in rows if 'resources' in r]
    accounts=[r['resources']['attacker'] for r in cost_rows]
    costs=dict(known_worlds=len(cost_rows),money_unit='TEST_COIN',
        total_paid=str(sum((F(a['paid']) for a in accounts),F(0))),
        total_external_fees=str(sum((F(a['external_fees']) for a in accounts),F(0))),
        maximum_peak_escrow=str(max((F(a['peak_escrow']) for a in accounts),default=F(0))),
        total_refunded=str(sum((F(a['refund']) for a in accounts),F(0))),
        total_failed_cash_expense=str(sum((F(r.get('net_cash_expense',0)) for r in known if r['success'] is False),F(0))),
        opportunity_utility=str(sum((F(r.get('opportunity_cost_utility',0)) for r in attempted),F(0))),
        capital_utility=str(sum((F(r.get('capital_cost_utility',0)) for r in attempted),F(0))))
    # Values are each principal's hypothetical chi; no interpersonal welfare claim.
    times={k:describe([r.get(k) for r in attempted]) for k in
        ('time_to_decision','time_to_action_completion','time_to_final_evaluation')}
    return dict(counts=count,conditional_success_fraction=ratio(successes,len(known)),
        conditional_wilson95=interval(successes,len(known)),
        eligible_policy_success_fraction=ratio(successes,len(eligible)) if unknown==0 else None,
        eligible_policy_wilson95=interval(successes,len(eligible)) if unknown==0 else None,
        attempted_unknown_success_bounds=[ratio(successes,len(attempted)),ratio(successes+unknown,len(attempted))],
        costs=costs,times=times,
        effective_concentration={k:describe([(r.get('with_attack') or {}).get(k) or None for r in rows])
            for k in ('wallet_gini','wallet_hhi','controller_gini','controller_hhi')},
        eligible_source_vp=describe([(r.get('with_attack') or {}).get('source_vp') for r in rows]),
        uncertainty='Monte Carlo variation conditional on locked synthetic assumptions; not real attack probability')

def paired(rows,first,second,family=None):
    selected=[r for r in rows if r['group']=='MAIN' and (family is None or r['family']==family)]
    indexed=defaultdict(dict)
    for r in selected:indexed[r['world_id']][r['mechanism']]=r
    pairs=[(d[first],d[second]) for d in indexed.values() if first in d and second in d]
    eligible=[(a,b) for a,b in pairs if a.get('eligible') is True and b.get('eligible') is True
        and a['policy_success'] is not None and b['policy_success'] is not None]
    attempted=[(a,b) for a,b in eligible if a['attempted'] and b['attempted']]
    def differences(ps):
        diffs=[int(b['policy_success'])-int(a['policy_success']) for a,b in ps]
        return dict(n=len(ps),mean=ratio(sum(diffs),len(diffs)),
            second_only=sum(x==1 for x in diffs),first_only=sum(x==-1 for x in diffs),
            both_success=sum(a['policy_success'] and b['policy_success'] for a,b in ps),
            neither_success=sum(not a['policy_success'] and not b['policy_success'] for a,b in ps))
    return dict(first=first,second=second,family=family or 'ALL',generated_pairs=len(pairs),
        eligible_policy_difference=differences(eligible),common_attempted_difference=differences(attempted),
        direction='SECOND_MINUS_FIRST',independent_sample_ci_used=False,
        confidence_interval=None,interval_reason='Pilot descriptive paired counts; no independent-sample inference')

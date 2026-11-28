"""Reconcile saved evidence only. Does not generate experimental worlds."""
import csv,statistics,math
from collections import Counter,defaultdict
from fractions import Fraction as F
from delivery_common import *
def rows(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def main():
    mc=rows(WS/'chapter4/experiments/monte_carlo_main/MC_MAIN_RESULTS.csv');summary=read(WS/'chapter4/experiments/monte_carlo_main/MC_MAIN_SUMMARY.json')
    out=[];families=[];costs=[]
    for group,m in [('MAIN','TW'),('MAIN','QV'),('MAIN','CAP'),('VE','VE')]:
        rs=[r for r in mc if r['group']==group and r['mechanism']==m];j=summary[group+'_'+m]
        e=[r for r in rs if r['eligible']=='True'];a=[r for r in rs if r['attempted']=='True'];s=[r for r in rs if r['policy_success']=='True']
        b=[r for r in a if r['no_attack_outcome']=='REJECTED'];accepted=[r for r in a if r['no_attack_outcome']=='ACCEPTED']
        expected=j['counts']
        for k,v in {'worlds':len(rs),'eligible':len(e),'attempted':len(a),'flip_successes':len(s),'baseline_rejected_attempted':len(b),'baseline_accepted_attempted':len(accepted)}.items():assert expected[k]==v,(m,k,v,expected[k])
        out.append(dict(group=group,mechanism=m,worlds=len(rs),eligible=len(e),attempted=len(a),success=len(s),
            baseline_rejected_attempted=len(b),baseline_accepted_attempted=len(accepted),rate_eligible=len(s)/len(e),rate_attempted=len(s)/len(a),rate_conditional_flip=len(s)/len(b),
            wallet_gini_mean=statistics.mean(float(r['wallet_gini']) for r in rs),wallet_hhi_mean=statistics.mean(float(r['wallet_hhi']) for r in rs)))
        for family in sorted({r['family'] for r in rs}):
            x=[r for r in e if r['family']==family];families.append(dict(group=group,mechanism=m,family=family,eligible=len(x),success=sum(r['policy_success']=='True' for r in x)))
        for state,rr in [('success',s),('failure',[r for r in a if r['success']=='False']),('declined',[r for r in e if r['attempted']=='False'])]:
            c=j['costs']['by_outcome'][state];cash=sum((F(r['cash_expense']) for r in rr),F(0));assert cash==F(c['total_cash_expense']) and len(rr)==c['n']
            costs.append(dict(group=group,mechanism=m,state=state,n=len(rr),cash_total=str(cash),cash_mean=float(cash/len(rr)) if rr else None,unit='TEST_COIN'))
    hist=rows(WS/'chapter4/mechanisms/vote_escrow_capping/CAPPING_RESULTS.csv');eligible=[r for r in hist if r['status']=='ASSESSED']
    assert len(hist)==1023 and len(eligible)==943
    history={m:dict(accepted=sum(r[m+'_outcome']=='ACCEPTED' for r in eligible),rejected=sum(r[m+'_outcome']=='REJECTED' for r in eligible)) for m in ('tw','qv','cap')}
    assert history=={'tw':{'accepted':520,'rejected':423},'qv':{'accepted':535,'rejected':408},'cap':{'accepted':534,'rejected':409}}
    sens=rows(WS/'chapter4/experiments/sensitivity_analysis_audit_v2/TYPE_B_WORLD_LEVEL_RESULTS.csv')
    aggregate=defaultdict(Counter)
    for r in sens:
        k=tuple(r[x] for x in ('experiment_name','factor_name','factor_value','mechanism'));d=aggregate[k];d['worlds']+=1
        for x in ('eligible','attempted'):d[x]+=r[x]=='True'
        d['success']+=r['policy_success']=='True'
    old=rows(WS/'chapter4/experiments/sensitivity_analysis/SENSITIVITY_RESULTS.csv');assert len(old)==len(aggregate)==56
    for r in old:
        d=aggregate[tuple(r[x] for x in ('experiment_name','factor_name','factor_value','mechanism'))]
        for x in ('worlds','eligible','attempted','success'):assert d[x]==int(r['n_'+x])
    def save(name,rs):
        with (ROOT/name).open('w',encoding='utf-8',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(rs[0]));w.writeheader();w.writerows(rs)
    save('MC_NUMERICAL_RECONCILIATION.csv',out);save('MC_FAMILY_COUNTS.csv',families);save('MC_COST_RECONCILIATION.csv',costs)
    dump(ROOT/'NUMERICAL_AUDIT.json',dict(main=out,families=families,costs=costs,historical_common_outcomes=history,
        sensitivity_cells=56,sensitivity_rows=len(sens),all_sensitivity_counts_match=True,source_files_unchanged=protect(),
        source_sha256={str(p.relative_to(WS)):sha(p) for p in [WS/'chapter4/experiments/monte_carlo_main/MC_MAIN_RESULTS.csv',WS/'chapter4/experiments/monte_carlo_main/MC_MAIN_SUMMARY.json',WS/'chapter4/experiments/sensitivity_analysis_audit_v2/TYPE_B_WORLD_LEVEL_RESULTS.csv']}))
    print('Saved-source numerical reconciliation passed: MAIN/VE, history943, sensitivity56 cells/27034 rows')
if __name__=='__main__':main()

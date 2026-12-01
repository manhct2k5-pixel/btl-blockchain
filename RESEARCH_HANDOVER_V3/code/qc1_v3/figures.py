"""Publication exports: every figure has matching tabular data, PNG300dpi and SVG."""
from .common import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from fractions import Fraction

def read(n):return pd.read_csv(OUT/(n+'.csv'))
def main():
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    index=[]
    def save(n,fig,data,scope):
        p=OUT/'figures'/n;fig.tight_layout();fig.savefig(p.with_suffix('.png'),dpi=300,bbox_inches='tight');fig.savefig(p.with_suffix('.svg'),bbox_inches='tight');plt.close(fig)
        data.to_csv(p.with_suffix('.csv'),index=False,encoding='utf-8-sig');index.append(dict(figure=n,scope=scope,png=n+'.png',svg=n+'.svg',data=n+'.csv'))
    s=read('REPLAY_SUMMARY');s['a']=s.alpha.map(lambda a:float(Fraction(a)));s=s.sort_values('a')
    ps=read('VERIFIED_PROPOSALS_V3');coverage=read('DATA_YEAR_COVERAGE')
    fig,ax=plt.subplots(figsize=(8,4));ax.bar(coverage.year,coverage.eligible,label='Eligible binary proposals',color='#264653');ax.bar(coverage.year,coverage.B,label='Grade B',color='#e9c46a');ax.set(xlabel='Year',ylabel='Proposals');ax.legend();save('01_data_coverage',fig,coverage,'Observed recovered data; no2020 observations')
    trend=ps.groupby('year')[['hhi','top1']].mean().reset_index();fig,ax=plt.subplots(figsize=(8,4))
    ax.plot(trend.year,trend.hhi,'o-',label='Mean HHI');ax.plot(trend.year,trend.top1,'o-',label='Mean top 1 VP share');ax.set(xlabel='Year',ylabel='Observed concentration');ax.legend();save('02_concentration_trend',fig,trend,'Observed VP; not causal')
    fig,ax=plt.subplots(figsize=(8,4));ax.hist(ps.nakamoto.dropna(),bins=np.arange(0,ps.nakamoto.max()+2),color='#2a9d8f');ax.set(xlabel='Wallets to exceed50%VP',ylabel='Proposals');save('03_nakamoto_distribution',fig,ps[['id','year','nakamoto']],'Original voting power')
    delegated=read('DELEGATION_BY_PROPOSAL').merge(ps[['id','year']],on='id',validate='one_to_one');annual=delegated.groupby('year')[['delegated_vp','total_vp']].sum().reset_index();annual['share']=annual.delegated_vp/annual.total_vp
    fig,ax=plt.subplots(figsize=(8,4));ax.bar(annual.year,annual.share,color='#264653');ax.set(xlabel='Year',ylabel='Reported delegatedVP / totalVP');save('04_delegation_share',fig,annual,'Mapped Snapshot strategy components; no extraVP')
    v=read('TEMPORAL_VALIDATION_V3');vm=v[v.metric.isin(['MH1','MH2','MH3','MH4','MH5','MH6'])].copy();vm['normalized_error']=vm.mean_error/vm.limit
    fig,ax=plt.subplots(figsize=(9,4));pivot=vm.pivot(index='year',columns='metric',values='normalized_error');pivot.plot.bar(ax=ax);ax.axhline(1,color='#c44e52',ls='--');ax.set(ylabel='Mean error / registered limit',xlabel='Testyear');ax.legend(ncols=6,fontsize=8);save('05_v3_empirical_validation',fig,vm,'Predictive temporal reanalysis; not initialized targets')
    old=read('V2_MH_REFERENCE');new=vm.groupby('metric').mean_error.mean().reset_index();compare=old[old.model.isin(['M0-B','M0-C'])][['model','metric','mean_error']].copy();compare=pd.concat([compare,new.assign(model='V3')],ignore_index=True)
    fig,ax=plt.subplots(figsize=(9,4));compare.pivot(index='metric',columns='model',values='mean_error').plot.bar(ax=ax);ax.set(ylabel='Mean diagnostic error',xlabel='Pattern');save('06_model_comparison',fig,compare,'Task-dependent diagnostic errors; no claim old M0 validated')
    ref=read('PRE_POST_REFORM_DATA');summary=ref.groupby('period')[['wallets','total_vp','top1','nakamoto','passed','withdrawal','delegated_share']].mean().reset_index()
    fig,axes=plt.subplots(1,3,figsize=(11,3.6))
    for ax,col in zip(axes,['wallets','top1','passed']):
        ax.bar(summary.period,summary[col],color=['#e9c46a','#2a9d8f']);ax.set_ylabel(col)
    save('07_poi_pre_post',fig,summary,'Descriptive T reform, not causal QC1 effect')
    for n,col,label in [('08_alpha_pivotality','whale_pivotal_rate','Wallet withdrawal pivotal rate'),('09_alpha_pass','pass_rate','Proposal pass rate'),('10_alpha_blocked','blocked','Blocked historical approvals')]:
        fig,ax=plt.subplots(figsize=(8,4));ax.plot(s.a,s[col],'o-',color='#264653');ax.set(xlabel='Alpha (registered display points)',ylabel=label);save(n,fig,s,'Deterministic133B historical counterfactual; lines are guides')
    fig,ax=plt.subplots(figsize=(8,4));x=np.arange(len(s));ax.bar(x-.2,s.new_pivotal,.4,label='New pivotal cases');ax.bar(x+.2,s.pivotal_lost_blocked,.4,label='Pivotality lost with blocked outcome');ax.set_xticks(x,s.alpha);ax.set(xlabel='Alpha',ylabel='Proposals');ax.legend();save('11_pivotal_transitions',fig,s,'Withdrawal is not intent')
    sub=read('REPLAY_SUBGROUPS')
    for n,group in [('12_alpha_concentration','hhi_tercile'),('13_alpha_participation','wallets_tercile')]:
        d=sub[sub.group==group];p=d.pivot(index='value',columns='alpha',values='whale_pivotal_rate').reindex(columns=list(s.alpha));fig,ax=plt.subplots(figsize=(8,3.5));im=ax.imshow(p.to_numpy(),vmin=0,cmap='YlGnBu',aspect='auto');ax.set_xticks(range(len(p.columns)),p.columns);ax.set_yticks(range(len(p.index)),['Low','Medium','High'][:len(p.index)]);ax.set(xlabel='Alpha',ylabel='Empirical tercile');fig.colorbar(im,ax=ax,label='Pivotalrate');save(n,fig,d,'Observed stratification; no fabricated joint scenarios')
    frontier=read('PARETO_FRONTIER_V3');f=frontier[(frontier.type=='ALL')&frontier.R.notna()];fig,ax=plt.subplots(figsize=(8,4));ax.scatter(f.L,f.R,c=np.where(f.dominated,'#b7b7b7','#2a9d8f'),s=16);ax.axhline(.2,color='#c44e52',ls='--');ax.axvline(.05,color='#c44e52',ls='--');ax.set(xlabel='Historical all-proposal passloss',ylabel='Relative pivotal reduction');save('14_pareto_frontier',fig,f,'Exact interval census; historical proxies')
    regions=read('POI_PROXY_REGION');fig,ax=plt.subplots(figsize=(8,3));types=['ALL','draft','governance','poi']
    for i,typ in enumerate(types):
        g=regions[regions.type==typ]
        if len(g):
            for r in g.itertuples():ax.plot([r.left_decimal,r.right_decimal],[i,i],lw=7,color='#2a9d8f');ax.plot(r.right_decimal,i,'o',mfc='white',mec='#2a9d8f')
        else:ax.text(.03,i,'No feasible proxy interval',va='center',fontsize=9)
    ax.set_yticks(range(len(types)),types);ax.set(xlim=(0,1),xlabel='Alpha',title='Historical proxy regions, gradeB');save('15_type_feasible_regions',fig,regions,'POI interval is exploratory; no normal-label or policy validity')
    sens=read('CRITERIA_SENSITIVITY');d=sens.groupby(['H1_target','loss_margin']).proxy_feasible.sum().reset_index();pivot=d.pivot(index='H1_target',columns='loss_margin',values='proxy_feasible');fig,ax=plt.subplots(figsize=(7,3.5));im=ax.imshow(pivot,cmap='Blues',vmin=0,aspect='auto');ax.set_xticks(range(len(pivot.columns)),[f'{x:.1%}' for x in pivot.columns]);ax.set_yticks(range(len(pivot.index)),[f'{x:.0%}' for x in pivot.index]);ax.set(xlabel='Passloss margin (allproposal proxy)',ylabel='Required pivotal reduction');fig.colorbar(im,ax=ax,label='Feasible registered alphas');save('16_criteria_sensitivity',fig,d,'Design criteria fixed before outcomes')
    fig,axes=plt.subplots(1,2,figsize=(11,4))
    for ax,col,low,high,label in [(axes[0],'relative_reduction','R_low','R_high','Relative pivotal reduction'),(axes[1],'pass_loss','L_low','L_high','Historical passloss')]:
        ax.errorbar(np.arange(len(s)),s[col],yerr=np.vstack([np.maximum(0,s[col]-s[low]),np.maximum(0,s[high]-s[col])]),fmt='o',capsize=3,color='#264653');ax.set_xticks(range(len(s)),s.alpha);ax.set(xlabel='Alpha',ylabel=label)
    save('17_simultaneous_intervals',fig,s,'Monthlycluster bootstrap5000; Bonferroni12; dependence caveats')
    table('FIGURE_INDEX',index)

if __name__=='__main__':main()

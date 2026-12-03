"""Standalone PNG/SVG report figures from all completed conditional study rows."""
from pathlib import Path
import gzip
import json
import sys

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'artifacts/adaptive_delegation'


def main():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import pandas as pd
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    figures=OUT/'figures'; figures.mkdir(exist_ok=True)
    summary=pd.read_csv(OUT/'summary.csv')
    s=summary[(summary.partition=='validation') & (summary.cell=='concentrated_p0.65_c0.05')]
    def save(fig,name):
        fig.tight_layout()
        for extension in ('png','svg'):
            fig.savefig(figures/f'{name}.{extension}',dpi=180,bbox_inches='tight')
        plt.close(fig)
    fig,ax=plt.subplots(figsize=(8,5))
    for _,r in s.iterrows():
        if pd.isna(r.R): continue
        ax.errorbar(r.L*100,r.R*100,xerr=[[max(0,(r.L-r.L_low)*100)],[max(0,(r.L_high-r.L)*100)]],
            yerr=[[max(0,(r.R-r.R_low)*100)],[max(0,(r.R_high-r.R)*100)]],fmt='o',capsize=3,label=r.mechanism)
    ax.axvline(5,color='#c66a18',ls=':');ax.axhline(20,color='#087e8b',ls=':')
    ax.set(xlabel='L (percentage points)',ylabel='R (%)',title='Paired validation seeds: 95% seed-bootstrap intervals')
    ax.legend(fontsize=8);save(fig,'01_pareto_validation')
    fig,axes=plt.subplots(1,2,figsize=(11,4))
    for ax,column,title in zip(axes,['mean_hhi','mean_participation'],['Control HHI','VP cast / total source']):
        ax.bar(s.mechanism,s[column],color=['#14213d','#8294b0','#087e8b','#4cb5ae','#c66a18'])
        ax.tick_params(axis='x',rotation=25);ax.set_title(title)
    save(fig,'02_concentration_participation')
    fig,ax=plt.subplots(figsize=(10,4))
    ax.bar(s.mechanism,s.blocked,label='Blocked',color='#c66a18')
    ax.bar(s.mechanism,s.new_pass,bottom=s.blocked,label='New passes',color='#087e8b')
    ax.bar(s.mechanism,s.genuine_relief,bottom=s.blocked+s.new_pass,label='Relief while still passing',color='#8294b0')
    ax.set(ylabel='Proposal-round events',title='Different effects must be reported separately');ax.legend(fontsize=8)
    save(fig,'03_decision_transitions')
    # Streaming avoids loading the entire 480k-row table just for one reference cell.
    pieces=[]
    for part in pd.read_csv(OUT/'all_rounds.csv.gz',chunksize=20000):
        p=part[(part.partition=='validation') & (part.cell=='concentrated_p0.65_c0.05')]
        if len(p): pieces.append(p)
    rounds=pd.concat(pieces,ignore_index=True)
    mean=rounds.groupby(['mechanism','round']).mean(numeric_only=True).reset_index()
    mean.to_csv(figures/'trajectory_mean.csv',index=False)
    fig,axes=plt.subplots(2,2,figsize=(11,7))
    for ax,col,title in zip(axes.flat,['available_hhi','participation_share','redelegated_vp','active_delegates'],
                           ['Control HHI','VP participation','Redelegated VP','Active delegates']):
        for mechanism,g in mean.groupby('mechanism'):
            ax.plot(g['round'],g[col],label=mechanism)
        ax.axvspan(2,4,color='#c66a18',alpha=.08);ax.set(title=title,xlabel='Round')
    axes[0,0].legend(fontsize=7);save(fig,'04_dynamics')
    maincells=summary[(summary.partition=='validation') & (summary.mechanism=='Adaptive Delegation') & summary.cell.str.contains('_p')]
    fig,ax=plt.subplots(figsize=(12,5))
    colors=['#087e8b' if r.point_gate else '#c66a18' for r in maincells.itertuples()]
    ax.bar(range(len(maincells)),maincells.L*100,color=colors)
    ax.set_xticks(range(len(maincells)),maincells.cell,rotation=70,ha='right',fontsize=7)
    ax.axhline(5,color='#14213d',ls=':');ax.set(ylabel='L (pp)',title='Every main environment and cap; teal meets point R/L targets')
    save(fig,'05_all_environments')
    sybil=summary[(summary.partition=='validation') & summary.cell.isin(['concentrated_p0.65_c0.05','sybil_2','sybil_5'])]
    sybil.to_csv(figures/'sybil_comparison.csv',index=False)
    print(figures)


if __name__=='__main__':main()

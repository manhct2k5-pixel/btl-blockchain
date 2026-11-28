"""Figures from frozen saved results; no simulation or interpolation of unrun cells."""
import csv,shutil
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from delivery_common import *
def rows(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def main():
    dest=ROOT/'figures';dest.mkdir(exist_ok=True)
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    colors=['#215679','#188277','#bc7835'];labels=['TW','QV theo ví','Capping theo ví']
    n=read(ROOT/'NUMERICAL_AUDIT.json');source=[]
    fig,ax=plt.subplots(figsize=(9,4.5));xs=np.arange(3);width=.23
    for i,m in enumerate(('TW','QV','CAP')):
        fam=[r for r in n['families'] if r['group']=='MAIN' and r['mechanism']==m]
        allr=next(r for r in n['main'] if r['mechanism']==m)
        split=next(r for r in fam if r['family']=='SPLIT');other=dict(eligible=sum(r['eligible'] for r in fam if r['family']!='SPLIT'),success=sum(r['success'] for r in fam if r['family']!='SPLIT'))
        records=[allr,split,other];rates=[100*r['success']/r['eligible'] for r in records]
        bars=ax.bar(xs+(i-1)*width,rates,width,label=labels[i],color=colors[i])
        for b,r in zip(bars,records):ax.text(b.get_x()+b.get_width()/2,b.get_height()+.13,f"{r['success']}/{r['eligible']}",ha='center',fontsize=8)
        source.extend(dict(mechanism=m,stratum=k,eligible=r['eligible'],success=r['success'],rate_pct=v) for k,r,v in zip(('ALL','SPLIT','OTHER'),records,rates))
    ax.set_xticks(xs,['Toàn MAIN','SPLIT','Không SPLIT']);ax.set_ylabel('Policy success / cơ hội đủ điều kiện (%)');ax.set_ylim(0,9);ax.legend(loc='upper left',ncol=3);ax.grid(axis='y',alpha=.15);ax.set_axisbelow(True)
    fig.tight_layout();fig.savefig(dest/'FIG_4_1_SPLIT_DEPENDENCE.png',dpi=200);fig.savefig(dest/'FIG_4_1_SPLIT_DEPENDENCE.svg');plt.close(fig)
    with (dest/'FIG_4_1_SOURCE.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(source[0]));w.writeheader();w.writerows(source)
    audit=WS/'chapter4/experiments/sensitivity_analysis_audit_v2'
    for ext in ('png','svg'):shutil.copy2(audit/('DIFFERENCE_POINTWISE_BANDS.'+ext),dest/('FIG_4_2_POINTWISE_BANDS.'+ext))
    shutil.copy2(audit/'DIFFERENCE_POINTWISE_BANDS.csv',dest/'FIG_4_2_SOURCE.csv')
    sens=rows(WS/'chapter4/experiments/sensitivity_analysis/SENSITIVITY_RESULTS.csv')
    cap=sorted([r for r in sens if r['experiment_name']=='CAPPING_THRESHOLD'],key=lambda r:int(r['factor_value']))
    aliases=[r for r in sens if r['experiment_name']=='ALIAS_COUNT'];fig,axs=plt.subplots(1,2,figsize=(10,4));records=[]
    axs[0].bar([str(int(r['factor_value'])//1000) for r in cap],[100*int(r['n_success'])/int(r['n_eligible']) for r in cap],color=colors[2]);axs[0].set_xlabel('Trần theo ví (nghìn VP)');axs[0].set_ylabel('Policy success / eligible (%)');axs[0].set_title('Capping: 709 eligible mỗi ô')
    for i,m in enumerate(('TW','QV','CAP')):
        a=sorted([r for r in aliases if r['mechanism']==m],key=lambda r:int(r['factor_value']))
        axs[1].bar(np.arange(4)+(i-1)*.23,[100*int(r['n_success'])/int(r['n_eligible']) for r in a],.23,color=colors[i],label=labels[i])
    axs[1].set_xticks(np.arange(4),['1','2','4','8']);axs[1].set_xlabel('Số ví chia cùng nguồn VP');axs[1].set_title('SPLIT: 257 eligible mỗi ô');axs[1].legend(fontsize=8)
    for ax in axs:ax.grid(axis='y',alpha=.15);ax.set_axisbelow(True)
    fig.tight_layout();fig.savefig(dest/'FIG_4_3_DISCRETE_SENSITIVITY.png',dpi=200);fig.savefig(dest/'FIG_4_3_DISCRETE_SENSITIVITY.svg');plt.close(fig)
    records=cap+aliases
    with (dest/'FIG_4_3_SOURCE.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(records[0]));w.writeheader();w.writerows(records)
    dump(ROOT/'FIGURE_BUILD.json',dict(matplotlib_version=matplotlib.__version__,new_experiments=False,
        figures=['FIG_4_1_SPLIT_DEPENDENCE','FIG_4_2_POINTWISE_BANDS','FIG_4_3_DISCRETE_SENSITIVITY'],
        pointwise_band_copied_without_modification=True,prior_files_unchanged=protect()))
if __name__=='__main__':main()

from pathlib import Path
from fractions import Fraction
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'artifacts/adaptive_governance'
f=pd.read_csv(OUT/'historical_all.csv.gz');best=pd.read_csv(OUT/'best_by_type.csv');best=best[best.L_budget==.02]
colors={'M0':'#64748b','QC1':'#2563eb','T_only':'#059669','QC-T':'#7c3aed'}
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,axes=plt.subplots(1,3,figsize=(15,4.8))
for ax,typ in zip(axes,['poi','draft','governance']):
    g=f[f.scope==typ].drop_duplicates(['mechanism','R','L'])
    for family,h in g.groupby('mechanism'):
        ax.scatter(h.L*100,h.R*100,s=12,color=colors[family],alpha=.4,label=family)
    pareto=g[g.pareto].sort_values('L')
    ax.plot(pareto.L*100,pareto.R*100,color='#172554',linewidth=1,label='Pareto')
    ax.axhline(20,color='#94a3b8',linestyle='--');ax.axvline(2,color='#059669',linestyle='--');ax.axvline(5,color='#b45309',linestyle=':')
    ax.set_title(typ.upper());ax.set_xlabel('L (điểm phần trăm)');ax.set_ylabel('Giảm pivotality R (%)');ax.grid(alpha=.15);ax.legend(fontsize=8)
fig.suptitle('Tìm kiếm chính sách trên phiếu lịch sử cấp B\nL âm có thể do phát sinh đề xuất qua mới; không phải bảo toàn quyết định',fontsize=13)
fig.tight_layout(rect=(0,0,1,.88));fig.savefig(OUT/'01_pareto.png',dpi=180);plt.close(fig)
fig,axes=plt.subplots(1,3,figsize=(15,4.8))
for ax,typ in zip(axes,['poi','draft','governance']):
    g=best[best.scope==typ];x=range(len(g))
    ax.bar(x,g.genuine_relief,label='Giảm phụ thuộc, vẫn qua',color='#059669')
    ax.bar(x,g.lost_blocked,bottom=g.genuine_relief,label='Mất phụ thuộc do chặn',color='#dc2626')
    ax.set_xticks(list(x),g.mechanism);ax.set_title(typ.upper());ax.set_ylabel('Số đề xuất');ax.legend(fontsize=8);ax.grid(axis='y',alpha=.15)
fig.suptitle('Nguồn gốc mức giảm pivotality\nỨng viên max R dưới L ≤ 2 đpt; phải xem thêm số qua mới',fontsize=13)
fig.tight_layout(rect=(0,0,1,.88));fig.savefig(OUT/'02_genuine_vs_blocked.png',dpi=180);plt.close(fig)
v=pd.read_csv(OUT/'temporal_validation.csv');g=v[v.family=='T_only']
fig,ax=plt.subplots(figsize=(9,4.5));x=range(len(g))
ax.bar(x,g.R*100,color='#059669');ax.axhline(20,linestyle='--',color='#64748b')
ax.set_xticks(list(x),g.scope.str.upper());ax.set_ylabel('Giảm pivotality R (%)')
for i,r in enumerate(g.itertuples()):ax.text(i,max(0,r.R*100)+2,f'{r.m0_pivotal}→{r.pivotal} pivotal\nchặn {r.blocked}; qua mới {r.new_pass}',ha='center')
ax.set_ylim(0,100);ax.set_title('Kiểm tra thời gian trên 1/3 cuối mỗi loại\nDữ liệu đã xem trước trong V3; kết quả khám phá')
fig.tight_layout();fig.savefig(OUT/'03_temporal_check.png',dpi=180);plt.close(fig)
print('Three figures saved')

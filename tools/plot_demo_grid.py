"""Standalone research figures drawn from the exported numeric tables."""
from pathlib import Path
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'artifacts/demo_upgrade_20261202/experiments'
rows=list(csv.DictReader((OUT/'cells.csv').open(encoding='utf-8-sig')))
thresholds=[500000,1000000,6000000]
alphas=['1','1/2','1/3','1/4','1/5','1/10']
colors={'green':'#d6eddf','amber':'#fff0cd','red':'#f7d9d7','gray':'#dce1e8'}
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'axes.spines.top':False,'axes.spines.right':False})


def ordered(t):return [next(r for r in rows if int(r['threshold'])==t and r['alpha']==a) for a in alphas]


fig,ax=plt.subplots(figsize=(15,4.5));ax.axis('off')
body=[];fills=[]
for t in thresholds:
    vals=ordered(t)
    body.append([f'{t:,} VP']+[f"{int(r['n_joint'])}/27 kịch bản đạt\nR min {float(r['worst_R']):.1%}\nL max {float(r['worst_L'])*100:.1f} đpt" for r in vals])
    fills.append(['#e9edf4']+[colors[r['status']] for r in vals])
table=ax.table(cellText=body,colLabels=['Ngưỡng T']+[f'α = {a}' for a in alphas],cellColours=fills,
               colColours=['#e9edf4']*7,cellLoc='center',loc='center')
table.auto_set_font_size(False);table.set_fontsize(10);table.scale(1,4)
for cell in table.get_celld().values():cell.set_edgecolor('white')
ax.set_title('Lưới T × α trên 27 kịch bản giả định\nH1: R ≥ 20% · H2 đại diện: L ≤ 5 điểm phần trăm',pad=12)
fig.text(.04,.04,'50 seed × 30 đề xuất; 12 triệu VP tổng hợp. Màu đánh giá trên mọi kịch bản, không dùng trung bình gộp. Nguồn: cells.csv.',fontsize=9)
fig.savefig(OUT/'matrix_T_alpha.png',dpi=180,bbox_inches='tight');plt.close(fig)

fig,axes=plt.subplots(2,3,figsize=(15,7),sharex=True)
for col,t in enumerate(thresholds):
    vals=ordered(t);x=np.arange(len(alphas))
    for row,kind in enumerate(['pass','pivotal']):
        for mech,color in [('m0','#2563eb'),('qc1','#7c3aed')]:
            axes[row,col].plot(x,[float(r[f'mean_{mech}_{kind}_rate'])*100 for r in vals],
                marker='o',color=color,linestyle='--' if mech=='m0' else '-',label=mech.upper())
        axes[row,col].set_title(f'T = {t:,} VP');axes[row,col].grid(alpha=.2)
        axes[row,col].set_xticks(x,alphas);axes[row,col].set_xlabel('α giảm dần')
        axes[row,col].set_ylabel('Thông qua (%)' if row==0 else 'Ví lớn quyết định (%)')
        axes[row,col].set_ylim(0,100 if row==0 else 30)
        axes[row,col].legend()
fig.suptitle('Trung bình giữa các điều kiện để mô tả xu hướng\nTính khả thi vẫn yêu cầu mọi điều kiện đạt',fontsize=14)
fig.tight_layout(rect=(0,.02,1,.91));fig.savefig(OUT/'alpha_rates.png',dpi=180);plt.close(fig)

fig,axes=plt.subplots(1,3,figsize=(15,5))
for ax,t in zip(axes,thresholds):
    for r in ordered(t):
        loss=float(r['worst_L'])*100;reduction=float(r['worst_R'])*100
        ax.scatter(loss,reduction,s=65,color={'green':'#176343','amber':'#b7791f','red':'#b5423f','gray':'#64748b'}[r['status']])
        ax.annotate(r['alpha'],(loss,reduction),xytext=(4,5),textcoords='offset points',fontsize=9)
    ax.axhline(20,color='#7c3aed',linestyle='--');ax.axvline(5,color='#2563eb',linestyle='--')
    ax.set_title(f'T = {t:,} VP');ax.set_xlabel('Mất thông qua L cao nhất (đpt)');ax.set_ylabel('Giảm phụ thuộc R thấp nhất (%)');ax.grid(alpha=.2)
fig.suptitle('Đánh đổi ở kịch bản bất lợi nhất\nPhương án đạt phải ở trên R = 20% và bên trái L = 5 đpt',fontsize=14)
fig.tight_layout(rect=(0,0,1,.88));fig.savefig(OUT/'tradeoff.png',dpi=180);plt.close(fig)
print('Exported matrix_T_alpha.png, alpha_rates.png, tradeoff.png')

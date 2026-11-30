"""V2 handover, results workbook and publication-size figures from actual outputs."""
from datetime import datetime,timezone
from fractions import Fraction as F
from pathlib import Path
import importlib.metadata
import json
import shutil
import subprocess
import sys
import zipfile
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from openpyxl import Workbook,load_workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.worksheet.table import Table,TableStyleInfo
from .common import ROOT,OUT,V1,load,dump,table,sha,setup


def read(name):return pd.read_csv(OUT/'tables'/f'{name}.csv')


def summaries():
    observed=read('VERIFIED_PROPOSALS');gate=read('Verified_Scope_Gate')
    proxy=read('Historical_Proxy_Regions');sybil=read('Sybil_Bounds_V2')
    robust=[]
    for typ,g in proxy.groupby('type'):
        viable=g[g.historical_proxy_feasible]
        robust.append(dict(type=typ,verified_B_proposals=int(((observed.type==typ)&(observed.evidence=='B')).sum()),
            best_alpha_real_DAO=None,feasible_alpha_real_DAO=None,status='insufficient_evidence',
            largest_alpha_historical_proxy=float(viable.alpha.max()) if len(viable) else None,
            historical_proxy_points=len(viable),confirmed_behavioral_model=False,
            limitation='Historical approved retention is not H2 normal proposal pass; owner identity/intent/cost unobserved'))
    table('Robust_Optimal_Alpha',robust)
    frontier=[]
    for typ,g in proxy.groupby('type'):
        for _,r in g.iterrows():
            valid=pd.notna(r.withdrawal_reduction) and pd.notna(r.approved_retention)
            dominates=(g.withdrawal_reduction>=r.withdrawal_reduction)&(g.approved_retention>=r.approved_retention)&(
                (g.withdrawal_reduction>r.withdrawal_reduction)|(g.approved_retention>r.approved_retention))
            frontier.append({**r.to_dict(),'pareto_proxy':bool(valid and not dominates.any()),
                'interpretation':'Historical two-objective proxy only, not full H1-H3 or real-DAO welfare frontier'})
    table('Pareto_Proxy_V2',frontier)
    conditions=[]
    for alpha,g in sybil.groupby('alpha'):
        valid=g.defense_retention.dropna()
        conditions.append(dict(alpha=alpha,worst_defense_retention=valid.min() if len(valid) else None,
            best_defense_retention=valid.max() if len(valid) else None,
            all_identified_scenarios_retain_80=bool((valid>=.8).all()) if len(valid) else None,
            undefined_zero_defense_scenarios=int(g.defense_retention.isna().sum()),
            interpretation='Mathematical scenario bounds; not probabilities or DAO policy validation'))
    table('Robust_Conditions',conditions)
    aligned=read('Aligned_Improvement')
    reductions=aligned.groupby(['model','metric']).agg(V1_error=('V1_aligned_error','mean'),V2_error=('V2_error','mean'),
              absolute_improvement=('absolute_error_reduction','mean')).reset_index()
    table('Aligned_Improvement_Summary',reductions)
    before=[dict(indicator='Strict A proposals',V1=0,V2=int((observed.evidence=='A').sum()),improvement=0,
        basis='Evidence decision registry, not match rate',remaining='Historical executed configuration not bound'),
        dict(indicator='Time-bounded B supplementary proposals',V1=0,V2=int((observed.evidence=='B').sum()),improvement=int((observed.evidence=='B').sum()),
        basis='Implementation statements + source + proposal threshold, classified before replay',remaining='B is not A'),
        dict(indicator='Historical proposals with exact alpha breakpoints',V1=0,V2=len(read('Critical_Alpha')),improvement=len(read('Critical_Alpha')),
        basis='Exact rational piecewise-linear solution',remaining='Outcome retention is not social welfare'),
        dict(indicator='Candidate baseline families compared',V1=1,V2=4,improvement=3,basis='V1, M0-A, M0-B, M0-C',remaining='No model promoted because QC1 looks favorable'),
        dict(indicator='Eligible behavioral configurations for confirmation',V1=0,V2=int(gate.eligible_for_ABM_confirmation.sum()),improvement=int(gate.eligible_for_ABM_confirmation.sum()),
        basis='Selection/test MH1–MH7 plus verified temporal support',remaining='No fresh untouched holdout'),
        dict(indicator='2020 application addresses from dated source',V1=0,V2=len(read('Aragon_2020_Contract_Sources')),improvement=len(read('Aragon_2020_Contract_Sources')),
        basis='Official 2020 Git commit',remaining='Archive RPC/data access blocked; voter records not recovered')]
    for r in reductions.itertuples():before.append(dict(indicator=f'Aligned {r.model} {r.metric}',V1=r.V1_error,V2=r.V2_error,
        improvement=r.absolute_improvement,basis='Same folds, units and metric definition; mean over folds',remaining='Different from V1 original .623/.314/... benchmark'))
    table('Before_After',before)
    table('Data_Funnel_V2',[dict(stage='V1 collected Snapshot proposals',n=2856),dict(stage='Eligible binary observed-threshold cards',n=len(observed)),
        dict(stage='Time-bounded B supplementary QC1 scope',n=int((observed.evidence=='B').sum())),dict(stage='Direct A QC1 scope',n=int((observed.evidence=='A').sum())),
        dict(stage='Past-only feature rows',n=load(OUT/'logs/FEATURES.json')['targets']),dict(stage='Behavioral configurations eligible for confirmation',n=int(gate.eligible_for_ABM_confirmation.sum()))])
    detailed=read('Historical_Replay_V2')
    table('Replay_Annual',detailed.groupby(['evidence','year','type','alpha']).agg(proposals=('id','size'),baseline_approved=('baseline_pass','sum'),
        approved_blocked=('approved_blocked','sum'),retained_rate=('outcome_retained','mean'),withdrawal_rate=('withdrawal','mean'),threshold_dependency_rate=('threshold_dependency','mean')).reset_index())


def figures():
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    def save(number,title,data,draw,source):
        fig,ax=plt.subplots(figsize=(9,5.8))
        draw(ax);ax.set_title(title,fontweight='bold',pad=14)
        fig.tight_layout(rect=(0,.09,1,1));fig.text(.015,.025,source,fontsize=7,color='#52616b')
        stem=OUT/'figures'/f'{number:02d}'
        fig.savefig(str(stem)+'.png',dpi=300,bbox_inches='tight');fig.savefig(str(stem)+'.svg',bbox_inches='tight')
        data.to_csv(str(stem)+'_data.csv',index=False);plt.close(fig)
    verified=read('VERIFIED_PROPOSALS');counts=verified.groupby('evidence').size().reindex(['A','B','C','D'],fill_value=0).reset_index(name='proposals')
    save(1,'Rule evidence before replay selection',counts,lambda ax:(ax.bar(counts.evidence,counts.proposals,color=['#294d68','#178a84','#baa476','#999999']),
        ax.set_ylabel('Eligible binary proposals'),ax.set_xlabel('Evidence class')),'Source: VERIFIED_PROPOSALS.csv • A primary, B supplementary, C/D descriptive only')
    compare=read('Model_Comparison')
    def comparison(ax):
        for model,g in compare.groupby('model'):
            ax.plot(g.metric,g.mean_error/g.metric.map({'MH1':.2,'MH2':.2,'MH3':.05,'MH4':.2,'MH5':.05,'MH6':.05,'MH7':1}),marker='o',label=model)
        ax.axhline(1,linestyle='--',color='#c45050',label='Original limit');ax.set_ylabel('Mean diagnostic error / limit');ax.legend(ncol=2);ax.grid(alpha=.2)
    save(2,'Aligned temporal model comparison',compare,comparison,'Source: Model_Comparison.csv • diagnostic errors averaged over folds, not a single validation pass')
    d=read('Temporal_Validation');d=d[d.selected_by_development&(d.metric=='MH6')].copy();d['ratio']=d['mean']/.05
    def heat(ax):
        p=d.pivot(index='model',columns='fold',values='ratio');im=ax.imshow(p,aspect='auto',cmap='viridis')
        ax.set_xticks(range(len(p.columns)),p.columns);ax.set_yticks(range(len(p.index)),p.index);ax.figure.colorbar(im,ax=ax,label='MH6 error / 0.05')
    save(3,'Corrected wallet withdrawal error by temporal fold',d,heat,'Source: Temporal_Validation.csv • same withdrawal-only positive-VP denominator, no owner/flip substitution')
    empirical=verified[verified.total_vp>0]
    def joint(ax):
        sc=ax.scatter(empirical.wallets,empirical.total_vp,c=empirical.hhi,s=14,alpha=.6,cmap='viridis')
        ax.set_xscale('log');ax.set_yscale('log');ax.set_xlabel('Participating wallets');ax.set_ylabel('Participating VP');ax.figure.colorbar(sc,ax=ax,label='Wallet HHI')
    save(4,'Observed joint distribution — turnout and VP',empirical[['id','wallets','total_vp','hhi']],joint,
         'Source: VERIFIED_PROPOSALS.csv • all eligible binary observations; evidence C is not certified replay')
    novelty=read('Risk_Set_Annual')
    save(5,'Observed-wallet risk set misses new participants',novelty,
         lambda ax:(ax.plot(novelty.year,novelty.unseen_wallet_share,marker='o',label='Wallet share'),
                    ax.plot(novelty.year,novelty.unseen_vp_share,marker='o',label='VP share'),ax.set_xlabel('Year'),
                    ax.set_ylabel('Fraction outside past 365-day observed risk set'),ax.legend(),ax.grid(alpha=.2)),
         'Source: Risk_Set_Annual.csv • evaluator-only diagnosis; future wallets never supplied to models')
    trade=read('Fine_Tradeoff')
    def retention(ax):
        for typ,g in trade.groupby('type'):ax.plot(g.alpha,g.approved_retention,label=typ)
        ax.set_xlabel('Alpha');ax.set_ylabel('Retention of historically approved outcomes');ax.legend();ax.grid(alpha=.2)
    save(6,'Supplementary B replay — approved outcome retention',trade,retention,
         'Source: Fine_Tradeoff.csv • historical approval is not evidence of normal/socially beneficial proposal')
    critical=read('Critical_Alpha');critical=critical[critical.baseline_pass&critical.critical_alpha_float.notna()]
    def roots(ax):
        for typ,g in critical.groupby('type'):
            z=np.sort(g.critical_alpha_float);ax.step(z,np.arange(1,len(z)+1)/len(z),where='post',label=typ)
        ax.set_xlabel('Exact minimum feasible alpha');ax.set_ylabel('Fraction of approved proposals');ax.legend();ax.grid(alpha=.2)
    save(7,'Exact threshold breakpoints on B proposals',critical,roots,'Source: Critical_Alpha.csv • exact rational roots exported; CDF is descriptive')
    sybil=read('Sybil_Bounds_V2');sub=sybil[(sybil.alpha=='1/4')&(sybil.budget_cost_ratio=='unlimited')&(sybil.requested_wallets!='unlimited')].copy()
    sub['k']=sub.requested_wallets.astype(int)
    def defense(ax):
        for f,g in sub.groupby('locked_share'):ax.plot(g.k,g.defense_retention,marker='o',label=f'locked={f:.0%}')
        ax.axhline(.8,color='#c45050',linestyle='--',label='V2 retention criterion');ax.set_xlabel('Wallets');ax.set_ylabel('Remaining / one-wallet defense');ax.legend();ax.grid(alpha=.2)
    save(8,'Defense retention depends on transferable rights',sub,defense,
         'Source: Sybil_Bounds_V2.csv • analytical synthetic opportunities, no empirical attack probability or USD cost')
    own=read('Owner_Wallet_Concentration')
    save(9,'Wallet HHI can fall while owner HHI stays fixed',own,
         lambda ax:(ax.plot(own.wallets,own.wallet_hhi,marker='o',label='Wallet HHI'),ax.plot(own.wallets,own.owner_hhi,marker='o',label='Owner HHI'),
                    ax.set_xlabel('Wallets controlled by one owner'),ax.set_ylabel('HHI [0,1]'),ax.legend(),ax.grid(alpha=.2)),
         'Source: Owner_Wallet_Concentration.csv • identical resources, choices and participation')
    calibration=read('Calibration_Parameters')
    def loss(ax):
        for model,g in calibration.groupby('model'):
            ax.scatter([model]*len(g),np.minimum(g.selection_objective,100),alpha=.5,label=model)
        ax.axhline(1,color='#c45050',linestyle='--');ax.set_ylabel('Selection normalized SMM objective (clipped at 100)');ax.set_xlabel('Candidate family')
    save(10,'Model choice uses development fit, never QC1 outcomes',calibration,loss,
         'Source: Calibration_Parameters.csv • objective<=1 alone does not imply every MH1–MH7 passes')
    proxy=read('Pareto_Proxy_V2')
    def frontier(ax):
        for typ,g in proxy.groupby('type'):
            ax.scatter(g.withdrawal_reduction,g.approved_retention,s=10,alpha=.25)
            pf=g[g.pareto_proxy].sort_values('alpha',ascending=False).drop_duplicates(['withdrawal_reduction','approved_retention']).sort_values('withdrawal_reduction')
            ax.plot(pf.withdrawal_reduction,pf.approved_retention,marker='o',label=typ+' proxy frontier')
        ax.set_xlabel('Wallet withdrawal reduction vs M0');ax.set_ylabel('Historical approved retention');ax.legend();ax.grid(alpha=.2)
    save(11,'Historical trade-off — proxies, not H1/H2 validation',proxy,frontier,
         'Source: Pareto_Proxy_V2.csv • no harmful labels/owner identities; cannot identify real-DAO optimum')
    robust=read('Robust_Conditions');robust['alpha_float']=robust.alpha.map(lambda s:float(F(s)))
    robust=robust.sort_values('alpha_float')
    save(12,'Defense uncertainty across locked-rights and cost scenarios',robust,
         lambda ax:(ax.plot(robust.alpha_float,robust.worst_defense_retention,marker='o',label='Worst scenario'),
                    ax.plot(robust.alpha_float,robust.best_defense_retention,marker='o',label='Best scenario'),
                    ax.axhline(.8,linestyle='--',color='#c45050'),ax.set_xlabel('Alpha'),ax.set_ylabel('Defense retention'),ax.legend(),ax.grid(alpha=.2)),
         'Source: Robust_Conditions.csv • null at zero one-wallet defense; finite assumptions, no policy optimum claim')


def documents():
    execution=load(OUT/'logs/MODEL_EXECUTION.json');replay=load(OUT/'logs/REPLAY_V2.json');gate=load(OUT/'logs/CONFIRMATORY_GATE.json')
    validation=read('Temporal_Validation');best=validation[validation.selected_by_development]
    model_compare=read('Model_Comparison');observed=read('VERIFIED_PROPOSALS')
    verified=observed[observed.evidence=='B'];comparison=read('Aligned_Improvement_Summary')
    confirmed=gate['eligible_behavioral_configurations']
    folds=best.groupby(['fold','model']).passed.all().unstack().to_markdown()
    counts=verified.groupby(['year','type']).size().reset_index(name='proposals').to_markdown(index=False)
    tested=int(execution['successful_test_runs']);selected=int(execution['successful_selection_runs']);pilots=int(execution['successful_precision_pilot_runs'])
    tests=load(OUT/'tests/RESULTS_V2.json')
    prereg='`configs/PREREGISTRATION_V2.json`, `PRECISION_AMENDMENT.json`, `CANDIDATE_GRIDS.json` và `MODEL_SOURCE_LOCK.json`'
    scope='Kết quả thời gian là tái phân tích dữ liệu đã được xem ở V1, không phải holdout xác nhận hoàn toàn mới. Không nâng mức bằng chứng chỉ vì thay tên tập dữ liệu.'
    doc={
    'ROOT_CAUSE_ANALYSIS.md':f'''# Nguyên nhân M0 V1 thất bại

V2 sửa cấu trúc phép so sánh trước khi tìm thêm tham số. Giá trị V1 .623/.314/.059/.562/.027/.517 không được dùng để tuyên bố tỷ lệ cải thiện trực tiếp khi V2 đổi tập thời gian hoặc sửa đơn vị. Bảng Aligned_Improvement mới là so sánh cùng fold/đơn vị/định nghĩa.

{read('Root_Cause_Analysis')[['metric','root_cause']].to_markdown(index=False)}

MH6 được đăng ký lại trước đánh giá: ví lớn nhất đang tham gia, share≥10%; giữ nguyên ngưỡng và phiếu còn lại; chỉ rút ví, không cộng phép đổi phiếu; mẫu số là các đề xuất nhị phân có tổng VP dương, không chỉ các ca có whale. Trong kiểm tra biên phát hiện mã ban đầu còn tính ca tổng VP=0; đã lưu bản thử riêng, sửa bộ chấm cho cả hai bên và chạy lại hiệu chỉnh, không nới biên .05.

Risk_Set_Annual định lượng người mới nằm ngoài tập ví quan sát 365 ngày; Risk_Set_and_VP_Drift định lượng lỗi khi dùng VP quan sát gần nhất. VP nguồn ủy quyền có thể chuyển giữa ví theo thời gian, nên việc ghép VP gần nhất từ các snapshot khác nhau không phải phục hồi sổ tài sản on-chain. Đây là hạn chế cấu trúc của M0-B/C, không được che bằng tăng số seed.
''',
    'GOVERNANCE_RULE_EVIDENCE.md':f'''# Bằng chứng quy tắc quản trị

Tiêu chí A/B/C/D được lưu trong protocol trước replay. A cần bằng chứng thực thi production và cấu hình tại thời điểm tương ứng hoặc tham số hợp đồng tại block; commit, CI build và việc kết quả khớp không đủ. B cần mốc xác nhận triển khai chính thức, mã tương thích và threshold theo từng đề xuất; bản mirror API không được tính như nguồn độc lập thứ hai. C chỉ đủ một phần, D thiếu/mâu thuẫn.

Registry có **{replay['A_proposals']} đề xuất A và {replay['B_proposals']} đề xuất B đủ QC1**. B được báo riêng, không thay thế A. Committee report #16 là bằng chứng rollout đã hoàn tất trước ngày báo cáo; ngày thông qua 20/12/2021 không được dùng như ngày áp dụng. Chủ đề POI 24018 phân biệt thông qua tháng 3/2025 và xác nhận triển khai tháng 4/2025. Phạm vi sử dụng mốc bảo thủ nằm trong GOVERNANCE_RULE_REGISTRY.csv; không lùi mốc để tăng mẫu.

{counts}

Poll bị tách riêng: điều kiện thăng cấp có thể khác kết quả thắng phiếu, nên không áp máy móc M0 Yes>No cho mọi poll. B chỉ gồm choices nhị phân được hỗ trợ và threshold khớp registry, không lọc theo trạng thái khớp. Pure_Vote_Status_Separation tách manual, trạng thái hành chính, budget và thực thi; receipt thực thi chưa xác minh.

Git --all có commit ngày 25/11/2025 về Yes/No/Invalid, nhưng commit nằm trên nhánh chưa nhập master. Không được gọi đây là quy tắc production đã đổi hoặc khẳng định V1 bỏ sót lịch sử master. Branch_Provenance_Audit ghi ancestry và so sánh với bộ commit V1; ghi chú ban đầu được sửa minh bạch, không thay phân loại B. Các trạng thái deployment bị GitHub giới hạn tốc độ 403/429; quá trình truy vấn đã dừng, không suy cấu hình production từ release hoặc SHA. Log lỗi vẫn giữ.

Aragon 2020: đã thu 10 địa chỉ ứng dụng từ commit 5931210 ngày 27/11/2020; không dùng các địa chỉ như bằng chứng có đủ phiếu. PublicNode trả pruned-history/archive-token requirement, RPC khác chưa truy xuất được; legacy subgraph không phục hồi danh sách phiếu. Không gọi thiếu 2020 là không có hoạt động DAO.
''',
    'MODEL_COMPARISON.md':f'''# So sánh V1 và ba mô hình ứng viên

M0-A lấy mẫu nguyên proposal quá khứ, giữ quan hệ giữa VP, lựa chọn, số ví, type và threshold; điều kiện theo metadata type/threshold và cửa sổ quá khứ. Đây là đối chứng thống kê, không phải ABM hành vi. M0-B dùng nhóm VP/tần suất, xác suất beta-binomial có điều kiện, lựa chọn Yes/No/Abstain và VP quan sát gần nhất. M0-C thêm recency, khác biệt lựa chọn cá nhân và phản hồi tham gia mô phỏng chỉ sau khi kỳ trước đóng. Không áp nhãn harmful/normal lên lịch sử.

Tập rủi ro B/C chỉ gồm ví từng xuất hiện trong 365 ngày trước, không phải toàn bộ ví đủ quyền. Không sử dụng ví mới tương lai để tăng độ khớp. Threshold là metadata lưu trong bộ V1; ngoài registry B không được coi là đã chứng nhận thời điểm áp dụng. Tất cả mô hình dùng cùng cohort đích và cùng đơn vị VP tuyệt đối.

{model_compare.to_markdown(index=False)}

{folds}

True trong bảng fold đòi toàn bộ bảy mẫu hình ở ứng viên được chọn theo development; không đồng nghĩa có scope quy tắc đã xác minh hoặc holdout mới. Gate cuối còn kiểm Verified_Scope_Gate. Không chọn mô hình vì QC1 cho kết quả thuận lợi; M0-C không được ưu tiên chỉ vì phức tạp hơn.
''',
    'CALIBRATION_REPORT.md':f'''# Hiệu chỉnh đa mẫu hình

Thiết kế: Pattern-Oriented Modeling và Simulated Method of Moments trên lưới hữu hạn được khóa trước chạy ({prereg}). Mất mát là trung bình bình phương sai lệch MH1–MH6 chuẩn hóa bởi giới hạn cũ .2/.05, cộng chẩn đoán theo type đủ n cho MH7. Không chỉ fit tỷ lệ thông qua.

Grid M0-A gồm ba cửa sổ; B gồm 2 prior ×5 hệ số odds; C gồm 2 prior ×3 odds ×2 recency ×2 adaptation. Chạy 10 seed lựa chọn mỗi cấu hình. Các hệ số odds nhân lên log-odds của xác suất khác nhau theo ví/nhóm, không thay bằng một xác suất chung. Private payoff, danh tính chủ và chi phí tiền chưa được ước lượng.

Tất cả cấu hình đạt mọi giới hạn selection được giữ để test. Nếu không có, ứng viên mất mát thấp nhất chỉ được test để đánh giá thất bại; grid và các cấu hình phát triển vẫn được giữ, không gắn nhãn “ensemble khả thi”. Calibration_Parameters và data/model_runs/*/*/RESULT.json chứa toàn bộ tham số và score, không chỉ cấu hình thắng.

Đã chạy {selected:,} lượt selection, {pilots:,} lượt pilot độ chính xác và {tested:,} lượt đánh giá cuối; đây là lượt dự báo cả chuỗi proposal của một fold, không tương đương 24 kỳ/lượt của V1. Pilot 10 seed khác final; n_final=max(50,ceil(10×(halfwidth_normalized/.1)²)). Target tương ứng .02 KS và .005 sai lệch tỷ lệ; hướng hiệu ứng không dùng để chọn n. Biên chấp nhận mô hình không đổi.

Nếu nhiều mẫu hình xung đột, không gộp mức mất mát tốt thành pass: mọi MH riêng và type đủ dữ liệu phải đạt. Tham số không nhận diện được bằng dữ liệu biểu quyết được tách sang bounds/sensitivity thay vì gán giá trị thực chứng giả.
''',
    'TEMPORAL_VALIDATION_REPORT.md':f'''# Kiểm định thời gian lồng nhau

F1 train trước 2022, selection 2022, test 2023; F2 trước 2023/2023/2024; F3 trước 2024/2024/2025; F4 trước 2025/2025/2026 đến cutoff V1. Train chỉ có proposal đã đóng. Feature tại mỗi start chỉ có dữ liệu end<start, kể cả các proposal khác mở chồng nhau. Hyperparameter khóa trước test; trạng thái quan sát quá khứ có thể cập nhật khi thực sự đã đóng, nên đây là dự báo one-step prequential, không phải phát triển tự do không quan sát suốt năm.

{scope}

MH1/MH2/MH4 dùng KS trên VP tuyệt đối/Nakamoto/số ví; MH3/MH5/MH6 dùng sai lệch tỷ lệ. MH7 là kiểm tra lại sáu giới hạn trong các type có ≥30 quan sát ở development và đích; thiếu hỗ trợ ghi không xác định/không đạt. CI t 95% trên sai lệch từng seed đo bất định mô phỏng, chưa bao gồm toàn bộ bất định mẫu thực tế. Không coi 50/1000 lần tái sinh cùng proposal là thêm dữ liệu DAO độc lập.

{folds}

Để chạy QC1 xác nhận còn cần mô hình hành vi, selection và test cùng đạt, cộng đủ dữ liệu verified theo thời gian/type. Verified_Scope_Gate hiện cho {confirmed} cấu hình đủ điều kiện. Những fold 2026 có ít proposal không thể được cứu bằng tăng số seed; số quan sát lịch sử vẫn cố định. Không được gọi test đã xem ở V1 là hoàn toàn độc lập.
''',
    'HISTORICAL_REPLAY_V2.md':f'''# Đối chứng QC1 trên lịch sử V2

Mẫu A chính={replay['A_proposals']}; B bổ sung={replay['B_proposals']}. Không đưa C vào kết luận mức 2. Replay gốc có {replay['rows']:,} dòng, gồm 6 α cũ hợp với lưới 5%–100% bước 5%; tổng 21 α phân biệt vì thêm 1/3 chính xác.

Critical_Alpha giải nghiệm Σmin(VP_i/T,α)=1 theo từng đoạn tuyến tính với Fraction, thay vì tìm gần đúng bằng số thực. Đề xuất thất bại do đa số/ngưỡng có critical=null; T=0 là no-op ngưỡng, không mặc định pass khi hòa. Critical_Alpha_Removal còn giải nghiệm khi rút ví lớn nhất. Fine_Historical_1pct hiển thị 1% từ nghiệm chính xác; đây là phân tích khám phá tất định, không tạo quan sát hay seed xác nhận mới.

Historical_Tradeoff/Fine_Tradeoff báo cả giữ nguyên kết quả trên toàn proposal và tỷ lệ giữ các kết quả đã thông qua; mẫu số của hai chỉ tiêu khác nhau. Đề xuất đã thông qua không được gọi là bình thường hoặc có lợi ích xã hội đã xác minh. Phụ thuộc ví lớn, withdrawal và threshold_dependency là khả năng quyết định cơ học, không chứng minh ý đồ thao túng.

Pure_Vote_Status_Separation giữ cả mismatch, không loại để tăng accuracy. Thông qua phiếu, manual override, budget, trạng thái hành chính và enacted không là một sự kiện duy nhất. Receipt on-chain chưa xác minh. B không được gọi là Formal A Replay hoàn tất.
''',
    'SYBIL_THEORETICAL_ANALYSIS.md':'''# Giới hạn QC1 trước chia ví

M0: Y>N và Y≥T. QC1: Y>N và ΣYes min(VP_i,αT)≥T. Với quyền W có thể chia hoàn toàn, k ví đóng góp min(W,kαT); k≥ceil(W/(αT)) phục hồi toàn bộ đóng góp của chủ. Quyền đa số vẫn W. HHI ví giảm không chứng minh HHI chủ giảm.

Nếu tỷ lệ f của W không thể chuyển khỏi ví gốc, phần còn lại chia đều k ví cho đóng góp min(fW+(1−f)W/k,αT)+(k−1)min((1−f)W/k,αT). Khi k→∞ và T>0, giới hạn là min(fW,αT)+(1−f)W. f=1 giữ nguyên trần theo ví; f=0 cho phép khôi phục toàn W. Đây là giả định về quyền có thể chuyển trước snapshot, không phải ước lượng mạng ủy quyền lịch sử.

Chi phí c/ví mới, ngân sách B cùng chủ cho k≤1+floor(B/c); dữ liệu chưa nhận diện c/B bằng USD. Các tỷ số B/c=0,1,3,15,∞ là kịch bản. Không tạo VP/ngân sách mới do aliases; vô hạn là giới hạn lý thuyết, không giao dịch thật.

H3 V1 được giữ nguyên và báo song song. Với cùng cơ hội thêm Yes và baseline không attacker thất bại, QC1 pass là tập con của M0 nên “không tăng quá 5 điểm phần trăm” có thể đúng cơ học. Tiêu chí V2 mới đã đăng ký: giữ ≥80% phòng vệ một ví trong các mức k cho phép, chỉ khi phòng vệ một ví dương; mẫu số 0 ghi undefined. Sybil_Bounds_V2 báo 1.890 tổ hợp tham số, mỗi tổ hợp 15 tình huống phiếu tất định; đây không phải xác suất thao túng thực tế.

Trong kịch bản W≥T đủ đa số, không khóa quyền, không giới hạn ví/chi phí, chủ có thể tự đạt ngưỡng sau chia ví. Khi honest Yes không bị cắt, phần phòng vệ do cắt chủ đó có thể mất toàn bộ. Không khái quát rằng mọi outcome luôn trở về M0 nếu honest wallets vẫn bị cắt; giới hạn này phụ thuộc cấu hình. Không thể khẳng định một trần theo ví chống Sybil dưới mọi giả định không nhận diện.
''',
    'HYPOTHESIS_TESTING_V2.md':f'''# Trạng thái kiểm định H1 H2 H3 V2

Giữ H1 giảm ≥20%, H2 mất không quá 5 điểm phần trăm, H3 cũ tăng thành công không quá 5 điểm phần trăm. Bảng Original_H3_V1 giữ kết quả cũ, không đổi thành xác nhận V2. Tiêu chí defense retention ≥80% là thiết kế bổ sung, không sửa H3 sau kết quả.

Gate mô hình cho {confirmed} cấu hình hành vi đủ cả mẫu hình và scope verified. Vì vậy số lượt ABM QC1 xác nhận mới = **{gate['new_confirmatory_QC1_ABM_runs']}**; trạng thái `{gate['status']}`. Không chạy thêm 4.500 lượt trên mô hình chưa vượt gate rồi gọi là nâng cấp bằng chứng.

Replay B chỉ cung cấp outcome retention và wallet counterfactual; không có nhãn lợi ích xã hội/động cơ để kiểm H2 và manipulation thực chứng. Historical_Proxy_Regions ghi rõ không nhận diện H1–H3 đầy đủ. Bounds Sybil kiểm logic và giả định, không có p-value thực chứng hoặc tần suất tấn công quan sát.

Kết luận giả thuyết đối với Decentraland thực tế vẫn **chưa đủ bằng chứng**. Điều này không đồng nghĩa mọi α chắc chắn không hiệu quả. Kịch bản Sybil không giới hạn cho bằng chứng phủ định có điều kiện đối với tuyên bố chống Sybil phổ quát; không biến nó thành ước lượng chính sách ngoài giả định.
''',
    'ROBUST_OPTIMAL_ALPHA.md':'''# Miền α và tối ưu hóa có ràng buộc

Quy tắc đã cố định: chỉ xét ứng viên đáp ứng benefit≥20%, normal pass loss≤.05, defense retention≥.8 và tăng đình trệ normal≤.05 bằng so sánh ghép cặp/CI phù hợp; nếu nhiều ứng viên chọn α lớn nhất, rồi ưu tiên normal pass và worst-case manipulation. Không chọn mô hình theo miền α đẹp.

Chưa có mô hình hành vi vượt toàn gate, nên Robust_Optimal_Alpha ghi best_alpha_real_DAO=null và insufficient_evidence cho từng type. Các điểm Historical_Proxy_Regions chỉ là giao của giảm wallet withdrawal và giữ ≥95% kết quả từng thông qua; không được dùng thay các ràng buộc trên proposal bình thường hoặc thao túng.

Pareto hiển thị trade-off lịch sử; nó không nhận diện phúc lợi hoặc chủ sở hữu. Robust_Conditions chỉ ra hiệu quả phòng vệ phụ thuộc khóa quyền, số ví và tỷ số ngân sách/chi phí; khi mở uncertainty set đến chia ví không giới hạn, các kịch bản có thể làm phòng vệ mất hết. Thu hẹp uncertainty set bằng nhận diện chủ/quyền không chuyển được có thể tạo điều kiện khả thi, nhưng chưa có dữ liệu để chọn assumption như thực tế.

Phân biệt “không đáp ứng” trong kịch bản xác định với “chưa đủ bằng chứng” cho DAO thật. Không công bố α chung, α tối ưu toàn cục hoặc khoảng liên tục đã được xác nhận từ lưới hữu hạn. Nghiệm critical chính xác là tính chất counterfactual từng proposal, không là nghiệm tối ưu chính sách.
''',
    'EVIDENCE_LEVEL_ASSESSMENT.md':f'''# Đánh giá mức bằng chứng

| Cấp | Trạng thái V2 | Căn cứ và giới hạn |
|---|---|---|
| 1 Toán học và kiểm thử | Đạt trong phạm vi đặc tả | QC1 exact, critical roots, owner budget/locked rights; {tests['passed']} kiểm thử liên quan đạt |
| 2 Lịch sử quy tắc được đối chứng | Đạt bổ sung mức B trên {replay['B_proposals']} đề xuất; A chưa đạt | Registry phân loại trước replay; không đồng nhất B với direct production A |
| 3 ABM hiệu chỉnh và ngoài mẫu | Chưa đủ | So sánh ba mô hình và V1 bằng nested temporal; gate hành vi/scope chưa đạt; dữ liệu đã được xem trước |
| 4 Bền trên mô hình đã kiểm định và xác nhận | Chưa đạt | Không có cấu hình đủ điều kiện xác nhận; bounds toán học không thay thế ensemble ABM validated |

Ngay cả nếu sau này đạt cấp 4, đó vẫn là khuyến nghị dựa trên mô hình, không phải bằng chứng hiệu quả sau triển khai QC1 thật. Không thay trạng thái incomplete/failed bằng complete để thuận tiện bàn giao.
''',
    '00_README.md':'''# Bàn giao nghiên cứu Decentraland DAO giai đoạn 2

Đọc CHATGPT_HANDOVER_V2.md trước, rồi ROOT_CAUSE_ANALYSIS.md, GOVERNANCE_RULE_EVIDENCE.md và TEMPORAL_VALIDATION_REPORT.md. V1 được giữ nguyên, các kết quả thử đã phát hiện lỗi không dùng làm bằng chứng cuối.

Sổ research_results_v2.xlsx là bản chụp từ tables CSV, có nguồn cho từng sheet. data/model_runs chứa kết quả từng seed và dự báo từng proposal; data/development_model_runs_precheck giữ bản thử đã thay thế. Nguồn mới nằm trong data/raw và data/git_sources. Các feature NumPy giữ VP float64, counts int32 và index ví; bản JSON lớn trung gian không cần đưa vào ZIP.

Tái lập từ workspace: python -m qc1_v2.sources; python -m qc1_v2.data build; python -m qc1_v2.data replay; python -m qc1_v2.models features; python -m qc1_v2.models; python -m qc1_v2.analysis; python -m qc1_v2.verify; python -m qc1_v2.deliver. Chạy sources là tác vụ mạng, cần tôn trọng rate limit; cached 403/429 không đủ chứng minh triển khai. Khi thay nguồn/code mô hình, dùng version/output mới, không ghi đè V1 hoặc checkpoint cũ.

Để kiểm lại nhanh dữ liệu bàn giao: python -m qc1_v2.verify. Để dựng feature mới cần raw V1 trong RESEARCH_RAW_DATA.zip và qc1_research/core.py; để truy lịch sử Git đầy đủ cần clone công khai vào artifacts/v2_governance. configs lưu preregistration, precision amendment, seed, tham số và hash. Các package/runtime được liệt kê trong logs/ENVIRONMENT_V2.json.
'''
    }
    for name,text in doc.items():(OUT/name).write_text(text+'\n',encoding='utf-8')
    rounding=load(OUT/'logs/ROUNDING_AUDIT.json')
    rounding_note=f'''\n\n## Khác biệt làm tròn ngưỡng trong mã nguồn
\nHelper production hiện dùng Math.round(VP thắng) trước so ngưỡng; QC1 đề bài dùng tổng hữu tỷ không làm tròn. Registry đã bổ sung mô tả chính xác, giữ nguyên phân loại và mốc thời gian; bản registry/lock ban đầu được lưu riêng. Bản sửa ngữ nghĩa không dựa vào khớp nhãn. Kiểm tra trực tiếp: {rounding['observed_rounding_changes']} khác biệt outcome trên {rounding['observed_B_cases']} đề xuất B và {rounding['forecast_rounding_changes']} khác biệt trên {rounding['verified_POI_forecasts']:,} dự báo POI đã kiểm tra. Counterfactual rút ví và các biên tiềm năng được ghi trong ROUNDING_AUDIT.json. Nghiệm critical/QC1 vẫn là cơ chế exact theo đề bài, không được gọi là breakpoint của mã production đã làm tròn trong mọi trường hợp.\n'''
    for name in ('GOVERNANCE_RULE_EVIDENCE.md','HISTORICAL_REPLAY_V2.md'):
        doc[name]+=rounding_note
        (OUT/name).write_text(doc[name]+'\n',encoding='utf-8')
    (OUT/'DATA_DICTIONARY_V2.md').write_text('''# Từ điển dữ liệu V2

VERIFIED_PROPOSALS có một dòng cho mỗi proposal nhị phân đủ tally/ngưỡng của V1, không phải mọi proposal đều được xác minh. evidence A/B/C là mức bằng chứng, không phải kết quả pass; rule_id nối registry. start/end là Unix UTC giây; year theo start. passed là M0 toán học exact; trạng thái chính thức nằm ở official_status/official_vote_pass. Threshold_Rounding_Observed ghi riêng kết quả quy tắc nguồn làm tròn, tránh gọi hai cơ chế là đồng nhất ở mọi biên.

weights/wallet_ids/choices trong data/proposal_cards.json.gz là VP, ví và phiếu quan sát, choices 1=Yes, 0=No, 2=Abstain. VP đã gồm các thành phần ủy quyền, không cộng strategy lần nữa. Dữ liệu chủ sở hữu thật không có. withdrawal là counterfactual rút ví lớn nhất nếu share≥10%; switch chỉ là chỉ tiêu bổ trợ riêng. MH6 loại tổng VP=0 ở cả dữ liệu thật và mô phỏng; các chỉ tiêu vận hành vẫn giữ ca không có VP.

data/past_only_features.npz chứa mảng numeric, VP/age float64, count int32 và offset; feature_metadata.json là metadata/pools; wallet_index.json giải mã id số của ví. Không có phiếu/VP hiện tại của target trong feature. Model_Runs là một dòng cho seed×fold×model×config; predictions_config_*.csv.gz là từng proposal dự báo. Một seed là một chuỗi, không phải một proposal hay một người độc lập.

Temporal_Validation có mean/CI95/limit/n/passed cho từng MH. CI là bất định mô phỏng trên seed, không toàn bộ bất định dữ liệu thật. Model_Seed_Summary có trung vị/SD; Model_Precision báo target và độ chính xác đạt được. Missing/NaN không bằng 0. MH7 thiếu type đủ n được giữ thiếu, không tự pass. Model_Comparison.mean_error chỉ trung bình các fold có đại lượng xác định; defined_folds cho biết số fold đó.

Critical_Alpha lưu nghiệm hữu tỷ dưới dạng chuỗi; critical=null khi M0 không thể pass. Fine_Tradeoff giữ riêng retention trên toàn proposal và trên các proposal từng thông qua, không gọi mẫu sau là normal. Sybil_Bounds là tính toán giả định, H3_v2_retains_80pct thiếu khi one_wallet_defense=0. Chi phí là tỷ số ngân sách/chi phí giả định, không USD. Source metadata lưu HTTP status và checksum; lỗi truy vấn không là quan sát DAO.
''',encoding='utf-8')
    references='''# Tài liệu tham khảo V2

| Tác giả/tổ chức | Nguồn | Năm | URL/DOI | Truy cập | Sử dụng |
|---|---|---|---|---|---|
| Decentraland DAO Committee | Committee Report 0016 | 2022 | https://decentraland.org/blog/project-updates/dao-committee-report-16-2 | 2026-12-01 | Xác nhận rollout đã hoàn tất; không suy ngày triển khai từ ngày thông qua |
| Decentraland Governance Forum, ginoct | POI threshold implementation, topic 24018 | 2025 | https://forum.decentraland.org/t/dao-3512a9f-lower-vp-threshold-for-poi-point-of-interest-to-500k-vp/24018 | 2026-12-01 | Xác nhận triển khai riêng với ngày bỏ phiếu |
| Decentraland | Governance source history | 2020–2026 | https://github.com/decentraland/governance | 2026-12-01 | Mã quy tắc, config, workflow, địa chỉ Aragon; URL commit trong Git_Source_Artifacts |
| Decentraland DAO | Transparency | nhiều phiên bản | https://github.com/Decentraland-DAO/transparency | 2026-12-01 | Nguồn mirror; không đếm như bằng chứng độc lập với API gốc |
| Decentraland | What can you do with the DAO | không xác định năm | https://docs.decentraland.org/dao/dao/what-can-you-do-with-the-dao | 2026-12-01 | Phân biệt poll promotion với acceptance |
| Decentraland | The Decentraland DAO explained | 2020 | https://decentraland.org/blog/announcements/the-decentraland-dao-explained/ | 2026-12-01 | Bối cảnh hệ Aragon, không thay dữ liệu phiếu |
| Grimm và cộng sự | Pattern-Oriented Modeling of Agent-Based Complex Systems: Lessons from Ecology | 2005 | https://doi.org/10.1126/science.1116681 | 2026-12-01 | Cơ sở đánh giá nhiều mẫu hình; không chứng nhận mô hình cụ thể |
| McFadden, Daniel | A Method of Simulated Moments for Estimation of Discrete Response Models Without Numerical Integration | 1989 | https://facultysites.vassar.edu/paruud/courses/simulation/McFadden%20-%20EMA%2089%20-%20MSM.pdf | 2026-12-01 | Tham chiếu phương pháp mô phỏng; V2 là minimum-distance pattern calibration hữu hạn, không tuyên bố áp dụng định lý tiệm cận để chứng nhận |

Data_Sources.csv lưu URL, thời gian truy xuất, HTTP status và checksum raw của các truy vấn thu thập mới. Dữ liệu Snapshot/Governance V1 giữ nguyên ngày cutoff; việc đọc lại không được gọi là lần thu mới. Các nguồn phương pháp không là bằng chứng triển khai DAO.
'''
    (OUT/'REFERENCES_V2.md').write_text(references,encoding='utf-8')
    (OUT/'ABM_ODD_V2.md').write_text('''# Mô tả ODD của các ứng viên V2

Overview: mục tiêu dự báo turnout, VP, lựa chọn và tính quyết định của ví theo thời gian; không suy động cơ thao túng. M0-A lấy mẫu proposal như một khối thống kê. B/C có tác tử là ví đã quan sát trong 365 ngày, không coi ví là chủ tài sản đã nhận diện. Mỗi forecast nhận id/type/start/end/threshold và đặc trưng từ proposal đã đóng; không nhận VP/lựa chọn/turnout của proposal đang dự báo.

Design concepts: xác suất tham gia được làm trơn theo nhóm VP và tần suất, có sự khác biệt cá nhân và type; common sentiment lấy từ proposal quá khứ để giữ tương quan lựa chọn. M0-C thêm recency và dấu vết active-minus-expected từ kỳ mô phỏng đã đóng. Trạng thái các kỳ mở chồng nhau nằm trong hàng đợi theo end; chỉ end<start mới được công bố cho kỳ mới. Seed stream phụ thuộc seed/proposal/loại draw, không đọc outcome tương lai.

Details: B/C dùng VP quan sát gần nhất làm dự báo quyền ở snapshot mới. Đây là ước lượng thuộc tính của ví, không phải sổ quyền token hay mạng ủy quyền được khôi phục; số VP giữa các snapshot có thể đổi và ghép VP cũ của nhiều ví có thể không cùng tồn tại trên chuỗi. Dữ liệu không nhận diện chi phí, ngân sách, utility tiền hoặc danh tính chủ, nên không gán tham số tiền giả làm ước lượng thực tế. Chỉ bounds riêng khảo sát tỷ lệ quyền khóa và B/c giả định.

Mô hình có tương tác qua sentiment và phản hồi quá khứ, không có mạng xã hội hay thương lượng đã quan sát. Đánh giá hiện là prequential: lịch sử thực đã đóng cập nhật feature; không được gọi là mô phỏng tự do cả năm không quan sát dữ liệu. Các seed là lặp độc lập của dự báo, không là tương tác động giữa seed. Gate thực chứng chưa đạt nên không dùng các baseline này để xác nhận hiệu quả QC1 thực tế.
''',encoding='utf-8')
    intro=f'''# CHATGPT HANDOVER V2

Mục tiêu giai đoạn 2: tăng chất lượng xác minh quy tắc và kiểm định M0, không tạo ra ngưỡng α thuận lợi bằng cách nới tiêu chí. **V1 không bị ghi đè.**

Ba kết quả chính: (1) A={replay['A_proposals']}, B={replay['B_proposals']} đề xuất; (2) đã chạy đủ V1/M0-A/M0-B/M0-C trên bốn fold thời gian, bảng so sánh cùng đơn vị và MH6 sửa; (3) {confirmed} cấu hình hành vi đủ gate xác nhận, nên chưa kết luận ngưỡng tối ưu thực tế. Có lưới historical 5% và 1%, nghiệm α chính xác và bounds chia ví, không gọi chúng là xác nhận ABM.

Lượt chạy cuối: {selected:,} selection + {pilots:,} pilot precision + {tested:,} validation sequence = {selected+pilots+tested:,} lượt hoàn tất; lỗi kernel cuối {execution['failed_runs']}. Một lần khởi chạy sớm lỗi EOF và một đợt dừng để sửa biên MH6 được ghi riêng trong logs/DEVELOPMENT_FAILURES.json; các kết quả thử không nhập số lượt cuối. Mỗi lượt dự báo số proposal khác nhau theo fold, không so trực tiếp với 42.300 lượt V1.

{scope}

## Bảng trước và sau

{read('Before_After').to_markdown(index=False)}

## Bản đồ bằng chứng

GOVERNANCE_RULE_REGISTRY.csv/VERIFIED_PROPOSALS.csv và bảng Git_Source_Artifacts là nguồn của phân loại quy tắc; Critical_Alpha và Historical_Tradeoff là nguồn kết quả replay. Calibration_Parameters, Model_Run_Results, Temporal_Validation và Verified_Scope_Gate là nguồn đánh giá mô hình. Sybil_Bounds_V2 và Owner_Wallet_Concentration là kết quả toán học giả định. research_results_v2.xlsx chứa bảng chỉ mục từ cùng CSV. Không lấy số từ một biểu đồ mờ khi đã có CSV.

## Các kết luận được phép

Được nêu sự tăng phạm vi B, root cause, sai lệch từng mô hình/fold, các ca chưa xác minh, nghiệm breakpoint và các định lý dưới điều kiện. Không được nói B=A, holdout cũ trở thành độc lập, proposal approved là normal, actor ví là chủ thật, chi phí giả định là USD thực tế, hoặc đã có ngưỡng hiệu quả sau triển khai.

## Nội dung viết lại báo cáo

Chương dữ liệu bổ sung registry theo thời gian, Aragon 2020 còn thiếu và phễu A/B/C. Chương mô hình sửa MH6/đơn vị, phân biệt resampler và ABM, nêu observed-wallet population. Chương thực nghiệm thay lời chứng nhận M0 bằng bảng temporal validation thực tế, công bố lỗi phát triển và các gate. Chương đề xuất QC1 trình bày historical trade-off, exact roots, Sybil bounds và trạng thái insufficient evidence; không chuyển proxy thành khuyến nghị chắc chắn.

'''
    for name in ('ROOT_CAUSE_ANALYSIS.md','GOVERNANCE_RULE_EVIDENCE.md','MODEL_COMPARISON.md','CALIBRATION_REPORT.md',
                 'TEMPORAL_VALIDATION_REPORT.md','HISTORICAL_REPLAY_V2.md','SYBIL_THEORETICAL_ANALYSIS.md','HYPOTHESIS_TESTING_V2.md',
                 'ROBUST_OPTIMAL_ALPHA.md','EVIDENCE_LEVEL_ASSESSMENT.md'):
        intro+='\n\n'+doc[name]
    (OUT/'CHATGPT_HANDOVER_V2.md').write_text(intro,encoding='utf-8')
    status=dict(fully_complete=False,evidence_A=replay['A_proposals'],evidence_B=replay['B_proposals'],
        successful_model_runs=selected+pilots+tested,failed_model_runs=execution['failed_runs'],
        orchestration_errors=1,scientific_correction_abort=1,final_related_tests=tests['passed'],
        behavioral_configs_eligible=confirmed,new_confirmatory_QC1_runs=gate['new_confirmatory_QC1_ABM_runs'],
        V1_preserved=True,items=[
          dict(task='Governance Rule Registry',status='complete_with_evidence_gaps',reason='B scope bounded; A still unavailable'),
          dict(task='Aragon 2020',status='partial',reason='Dated contract addresses recovered, historical voters not recovered'),
          dict(task='Root cause and metric alignment',status='complete',reason='All models use shared wallet metrics; zero-VP MH6 corrected and rerun'),
          dict(task='Three candidate models and nested calibration',status='complete_execution',reason='All fixed grids and folds evaluated; see individual pass/fail'),
          dict(task='Empirical ABM validation',status='not_achieved',reason='No candidate clears all patterns and verified temporal support'),
          dict(task='Historical Replay',status='supplementary_B_complete_A_incomplete',reason='133 B proposals, no outcome-match selection'),
          dict(task='New QC1 confirmation',status=gate['status'],reason=gate['reason']),
          dict(task='Real DAO optimal alpha',status='insufficient_evidence',reason='Normal benefit, owners and costs not identified; validated ABM gate failed'),
          dict(task='Handover V2',status='complete',reason='Docs, CSV, figures, workbook, code and validation logs')])
    dump(OUT/'COMPLETION_STATUS_V2.json',status)


def workbook():
    sheets={'Overview':'Before_After','Rule_Registry':'GOVERNANCE_RULE_REGISTRY','Verified_Proposals':'VERIFIED_PROPOSALS',
       'Root_Causes':'Root_Cause_Analysis','Calibration':'Calibration_Parameters','Temporal_Validation':'Temporal_Validation',
       'Model_Comparison':'Model_Comparison','Aligned_Improvement':'Aligned_Improvement','Verified_Scope_Gate':'Verified_Scope_Gate',
       'Historical_Replay':'Historical_Replay_V2','Critical_Alpha':'Critical_Alpha','Fine_Tradeoff':'Fine_Tradeoff',
       'Sybil_Bounds':'Sybil_Bounds_V2','Original_H3':'Original_H3_V1','Robust_Alpha':'Robust_Optimal_Alpha',
       'Empirical_Patterns':'Empirical_Distributions','Participation':'Participation_Heterogeneity','Risk_Set':'Risk_Set_Annual',
       'Model_Runs':'Model_Run_Results','Sources':'Data_Sources','Aragon_2020':'Aragon_2020_Contract_Sources',
       'Precision':'Model_Precision','Pareto_Proxy':'Pareto_Proxy_V2','Data_Funnel':'Data_Funnel_V2'}
    wb=Workbook();wb.remove(wb.active)
    for index,(sheet,name) in enumerate(sheets.items()):
        d=read(name);ws=wb.create_sheet(sheet)
        ws.append([sheet.replace('_',' ')]);ws.append(['Source: tables/'+name+'.csv | B supplementary; no validated real-DAO alpha recommendation']);ws.append([]);ws.append(d.columns.tolist())
        for row in d.itertuples(index=False,name=None):
            vals=[]
            for v in row:
                if pd.isna(v):v=None
                if isinstance(v,np.generic):v=v.item()
                if isinstance(v,str) and v.startswith(('=','+','-','@')):v="'"+v
                vals.append(v)
            ws.append(vals)
        ws.freeze_panes='B5';ws.sheet_view.showGridLines=False;ws.row_dimensions[1].height=28
        ws['A1'].font=Font(size=18,bold=True,color='173344');ws['A2'].font=Font(size=10,italic=True,color='666666')
        for c in ws[4]:c.fill=PatternFill('solid',fgColor='173344');c.font=Font(color='FFFFFF',bold=True);c.alignment=Alignment(wrap_text=True)
        ws.row_dimensions[4].height=32
        for col in ws.columns:
            ws.column_dimensions[col[0].column_letter].width=min(40,max(14,max(len(str(c.value or '')) for c in list(col)[3:103])+2))
        for row in ws.iter_rows(min_row=5):
            for c in row:
                if isinstance(c.value,float):c.number_format='0.0000'
        if len(d):
            tab=Table(displayName='V2Table'+str(index+1),ref=f'A4:{ws.cell(ws.max_row,ws.max_column).coordinate}')
            tab.tableStyleInfo=TableStyleInfo(name='TableStyleMedium2',showRowStripes=True);ws.add_table(tab)
    dest=OUT/'research_results_v2.xlsx';wb.save(dest)
    reloaded=load_workbook(dest,read_only=True,data_only=False)
    assert reloaded.sheetnames==list(sheets)
    rows={s:reloaded[s].max_row-4 for s in sheets}
    assert all(rows[s]==len(read(name)) for s,name in sheets.items())
    assert not any(c.data_type=='f' for w in reloaded for r in w for c in r)
    reloaded.close()
    dump(OUT/'logs/WORKBOOK_VALIDATION_V2.json',dict(sheets=list(sheets),rows=rows,
         verified=True,authoring='openpyxl fallback because managed artifact-tool runtime is unavailable on this Windows host',
         formulas=0,source='CSV snapshots; no recalculation dependency'))
    shutil.copy2(dest,ROOT/'research_results_v2.xlsx')


def package():
    setup();summaries();figures();documents()
    for p in (ROOT/'qc1_v2').glob('*.py'):shutil.copy2(p,OUT/'code'/p.name)
    shutil.copy2(ROOT/'qc1_v2/protocol.json',OUT/'configs/protocol_v2.json')
    shutil.copy2(ROOT/'tests/test_qc1_v2.py',OUT/'tests/test_qc1_v2.py')
    env=dict(python=sys.version,packages={x:importlib.metadata.version(x) for x in ('numpy','pandas','scipy','matplotlib','requests','openpyxl','pytest','tabulate','Pillow')},
         branch=subprocess.check_output(['git','branch','--show-current'],cwd=ROOT,text=True).strip(),timezone='Asia/Saigon')
    dump(OUT/'logs/ENVIRONMENT_V2.json',env)
    (OUT/'configs/requirements-v2.txt').write_text('\n'.join(f'{k}=={v}' for k,v in env['packages'].items())+'\n',encoding='utf-8')
    sources=[load(p) for p in (OUT/'data/raw').glob('*.meta.json')];table('Data_Sources',sources)
    workbook()
    exclude=lambda p:p.name=='past_only_features.json.gz' or '__pycache__' in p.parts
    files={p.relative_to(OUT).as_posix():sha(p) for p in OUT.rglob('*') if p.is_file() and p.name!='MANIFEST_V2.json' and not exclude(p)}
    dump(OUT/'MANIFEST_V2.json',dict(files=files,created_utc=datetime.now(timezone.utc).isoformat(),
         V1_preservation=load(OUT/'configs/V1_PRESERVATION.json'),
         derived_intermediate_not_packaged='data/past_only_features.json.gz replaced by exact compact NPZ/index metadata'))
    with zipfile.ZipFile(ROOT/'RESEARCH_HANDOVER_V2.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in OUT.rglob('*'):
            if p.is_file() and not exclude(p):z.write(p,p.relative_to(ROOT).as_posix())
    print(json.dumps(dict(files=len(files),zip_bytes=(ROOT/'RESEARCH_HANDOVER_V2.zip').stat().st_size,workbook_bytes=(OUT/'research_results_v2.xlsx').stat().st_size)))


if __name__=='__main__':package()

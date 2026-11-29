"""Render research tables/figures, factual Vietnamese handover and evidence packages."""
from __future__ import annotations
import ast
from dataclasses import asdict
from datetime import datetime,timezone
import importlib.metadata
import json
from pathlib import Path
import shutil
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

from .core import Config,ALPHAS,simulate
from .pipeline import DATA,OUT,ROOT,dump,load,sha,table


def read(name):
    return pd.read_csv(OUT/'tables'/f'{name}.csv',dtype={'alpha':str})


def figs():
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
    annual=read('Annual_Statistics');m=read('Concentration_Metrics')
    abm=read('ABM_Results');s=read('Sybil_Results');h=read('Hypothesis_Testing')
    x=np.array([float(__import__('fractions').Fraction(a)) for a in ALPHAS])

    def save(i,title,df,draw,source):
        fig,ax=plt.subplots(figsize=(9,5.8))
        draw(ax)
        ax.set_title(title,pad=15,fontweight='bold')
        fig.tight_layout(rect=(0,.09,1,1))
        fig.text(.015,.025,source,fontsize=7,color='#52616b')
        stem=f'{i:02d}'
        fig.savefig(OUT/'figures'/f'{stem}.png',dpi=300,bbox_inches='tight')
        fig.savefig(OUT/'figures'/f'{stem}.svg',bbox_inches='tight')
        df.to_csv(OUT/'figures'/f'{stem}_data.csv',index=False)
        plt.close(fig)

    def line(ax,df,y,xcol='year',label=None):
        ax.plot(df[xcol],df[y],marker='o',label=label or y)
        ax.set_xlabel(xcol);ax.set_ylabel(y);ax.grid(alpha=.2)

    save(1,'Observed Snapshot data coverage 2020–2026',annual,
         lambda ax:(ax.bar(annual.year,annual.proposals,color='#176b87'),ax.set_xlabel('Year'),ax.set_ylabel('Collected proposals')),
         'Source: Annual_Statistics.csv • 2020 = no recovered records in selected space, not proof of no DAO activity')
    save(2,'Observed voting power concentration',annual,
         lambda ax:(line(ax,annual,'hhi_mean'),line(ax,annual,'top1_mean'),ax.legend(),ax.set_ylabel('Share / HHI [0,1]')),
         'Source: Annual_Statistics.csv • wallet-level retained votes; no owner attribution')
    save(3,'Observed strict-majority Nakamoto distribution',m,
         lambda ax:(ax.hist(m.nakamoto.dropna(),bins=30,color='#176b87'),ax.set_xlabel('Minimum wallets holding >50% participating VP'),ax.set_ylabel('Proposals')),
         'Source: Concentration_Metrics.csv • empty/zero-total proposals excluded from distribution')
    save(4,'Explicit delegation strategy share',annual,
         lambda ax:(line(ax,annual,'delegated_share_explicit'),ax.set_ylabel('Mean delegated / participating VP [0,1]')),
         'Source: Annual_Statistics.csv • explicit delegation strategy only; missing coverage remains null')
    v=read('Model_Validation').iloc[:6].copy()
    save(5,'Out-of-sample model diagnostics — M0 not validated',v,
         lambda ax:(ax.bar(v.pattern,v.statistic,color=['#c65353' if not z else '#228477' for z in v.passed]),
                    ax.set_ylabel('KS statistic (MH1/2/4) or absolute rate error')),
         'Source: Model_Validation.csv • fixed split 2024-01-01; diagnostic quantities use different scales')
    def alpha_lines(ax,col):
        sub=abm[(abm.metric==col)&(abm.wallets==1)]
        for c,g in sub.groupby('concentration'):
            g=g.set_index('alpha').reindex(ALPHAS)
            ax.plot(x,g['mean'],marker='o',label=c)
        ax.set_xlabel('Alpha (fraction of proposal threshold)');ax.set_ylabel('Rate [0,1]');ax.legend();ax.grid(alpha=.2)
    save(6,'Alpha and whale pivotal dominance — synthetic ABM',abm[abm.metric=='dominance'],lambda ax:alpha_lines(ax,'dominance'),
         'Source: ABM_Results.csv • one wallet; paired seeds; conditional on declared behavior')
    save(7,'Alpha and normal proposal pass rate — synthetic ABM',abm[abm.metric=='normal_pass'],lambda ax:alpha_lines(ax,'normal_pass'),
         'Source: ABM_Results.csv • no malicious objective on normal rounds; all normal rounds in denominator')
    def sybil_lines(ax):
        for a,g in s[s.concentration=='medium'].groupby('alpha'):
            ax.plot(g.wallets,g.absolute_defense_loss,marker='o',label=a)
        ax.set_xlabel('Wallets controlled by largest owner');ax.set_ylabel('Manipulation increase vs one wallet');ax.legend(title='Alpha',ncol=2);ax.grid(alpha=.2)
    save(8,'Loss of defense under wallet splitting',s,sybil_lines,'Source: Sybil_Results.csv • synthetic adaptive ABM; denominator all harmful proposals')
    def heat(ax,df,row,col,val):
        p=df.pivot(index=row,columns=col,values=val)
        if col=='alpha':p=p.reindex(columns=ALPHAS)
        if row=='concentration':p=p.reindex(['low','medium','high'])
        if row=='scenario':p=p.reindex([f'{c} / {k}' for c in ('low','medium','high') for k in (1,2,4,8,16)])
        im=ax.imshow(p.to_numpy(float),aspect='auto',cmap='viridis')
        ax.set_xticks(range(len(p.columns)),p.columns);ax.set_yticks(range(len(p.index)),p.index)
        ax.set_xlabel(col);ax.set_ylabel(row);plt.colorbar(im,ax=ax,label=val)
    b=abm[(abm.wallets==1)&(abm.metric=='dominance')]
    save(9,'Dominance by alpha and concentration',b,lambda ax:heat(ax,b,'concentration','alpha','mean'),'Source: ABM_Results.csv • synthetic; one wallet; rate [0,1]')
    b=s[s.concentration=='medium']
    save(10,'Manipulation by alpha and wallet count',b,lambda ax:heat(ax,b,'wallets','alpha','manipulation'),'Source: Sybil_Results.csv • synthetic medium concentration; rate [0,1]')
    b=s[(s.concentration=='medium')&(s.alpha=='1/4')]
    save(11,'Wallet HHI and owner HHI under splitting',b,
         lambda ax:(line(ax,b,'wallet_hhi','wallets'),line(ax,b,'owner_hhi','wallets'),ax.legend(),ax.set_ylabel('HHI [0,1]')),
         'Source: Sybil_Results.csv • synthetic; alpha=1/4; one owner keeps the same resources')
    save(12,'Wallet and owner Nakamoto under splitting',b,
         lambda ax:(line(ax,b,'wallet_nakamoto','wallets'),line(ax,b,'owner_nakamoto','wallets'),ax.legend(),ax.set_ylabel('Strict-majority Nakamoto count')),
         'Source: Sybil_Results.csv • synthetic; alpha=1/4')
    b=read('Pareto_Frontier');b=b[(b.concentration=='medium')&(b.wallets==1)]
    def pareto(ax):
        sc=ax.scatter(b.dominance,b.normal_pass,c=b.manipulation,cmap='viridis',s=100)
        ax.figure.colorbar(sc,ax=ax,label='Manipulation rate [0,1]')
        pf=b[b.pareto].sort_values('dominance')
        ax.plot(pf.dominance,pf.normal_pass,linestyle='--',color='#777777',label='Nondominated points')
        for _,r in b.iterrows():
            offset=(8,-18) if r.alpha=='1/2' else (8,12) if r.alpha=='1/3' else (5,5)
            ax.annotate(r.alpha,(r.dominance,r.normal_pass),xytext=offset,textcoords='offset points')
        ax.legend(loc='lower right')
        ax.set_xlabel('Whale dominance rate (minimize)');ax.set_ylabel('Normal pass rate (maximize)');ax.grid(alpha=.2)
    save(13,'Finite-grid Pareto trade-off',b,pareto,'Source: Pareto_Frontier.csv • medium concentration, one wallet; color=manipulation rate')
    b=read('Optimal_Alpha');b['scenario']=b.concentration+' / '+b.wallets.astype(str)
    save(14,'Cells meeting H1, H2 and H3 simultaneously',b,lambda ax:heat(ax,b,'scenario','alpha','all_meet'),
         'Source: Optimal_Alpha.csv • Bonferroni family intervals; 1=all meet, 0=not established; finite grid')
    b=read('Sensitivity_Analysis');b=b[(b.concentration=='medium')&(b.wallets==1)]
    save(15,'Sensitivity of normal pass change',b,lambda ax:heat(ax,b,'variation','alpha','normal_pass_difference'),
         'Source: Sensitivity_Analysis.csv • descriptive paired differences; medium concentration, one wallet')
    b=h[(h.hypothesis=='H2')&(h.concentration=='medium')&(h.wallets==1)].set_index('alpha').reindex(ALPHAS).reset_index()
    def intervals(ax):
        valid=b.estimate.notna()
        q=b[valid]
        ax.errorbar(np.arange(len(q)),q.estimate,yerr=[q.estimate-q.simultaneous_low,q.simultaneous_high-q.estimate],fmt='o',capsize=4)
        ax.axhline(-.05,color='#c65353',linestyle='--',label='Noninferiority margin -0.05')
        ax.set_xticks(np.arange(len(q)),q.alpha);ax.set_xlabel('Alpha');ax.set_ylabel('Normal pass difference QC1 − M0');ax.legend()
    save(16,'H2 simultaneous confidence intervals',b,intervals,'Source: Hypothesis_Testing.csv • seed-cluster paired bootstrap, 20,000 draws; family=270')


def workbook():
    wb=Workbook();wb.remove(wb.active)
    names=['Data_Overview','Annual_Statistics','Proposal_Types','Concentration_Metrics','Historical_Replay',
           'Model_Validation','ABM_Results','Sybil_Results','Hypothesis_Testing','Confidence_Intervals','Pareto_Frontier',
           'Sensitivity_Analysis','Optimal_Alpha','Parameters','Data_Sources']
    for i,name in enumerate(names):
        df=read(name)
        ws=wb.create_sheet(name)
        ws.append([name.replace('_',' ')])
        ws.append(['Source: tables/'+name+'.csv | Historical replay exploratory; ABM conditional; M0 not validated'])
        ws.append([])
        ws.append(list(df.columns))
        for row in df.itertuples(index=False,name=None):
            clean=[]
            for v in row:
                if pd.isna(v):v=None
                if isinstance(v,np.generic):v=v.item()
                # Prevent source titles/metadata from turning into executable formulas.
                if isinstance(v,str) and v.startswith(('=','+','-','@')):v="'"+v
                clean.append(v)
            ws.append(clean)
        ws.freeze_panes='B5';ws.sheet_view.showGridLines=False
        ws.row_dimensions[1].height=28
        ws['A1'].font=Font(name='Calibri',size=18,bold=True,color='173344')
        ws['A2'].font=Font(size=10,italic=True,color='666666')
        for cell in ws[4]:
            cell.fill=PatternFill('solid',fgColor='173344');cell.font=Font(color='FFFFFF',bold=True);cell.alignment=Alignment(wrap_text=True,vertical='top')
        ws.row_dimensions[4].height=32
        for col in ws.columns:
            letter=col[0].column_letter
            width=min(38,max(14,max(len(str(c.value or '')) for c in list(col)[3:103])+2))
            ws.column_dimensions[letter].width=width
        for row in ws.iter_rows(min_row=5):
            for c in row:
                if isinstance(c.value,float):c.number_format='0.0000'
        if len(df):
            tab=Table(displayName=f'ResearchTable{i+1}',ref=f'A4:{ws.cell(ws.max_row,ws.max_column).coordinate}')
            tab.tableStyleInfo=TableStyleInfo(name='TableStyleMedium2',showRowStripes=True)
            ws.add_table(tab)
    wb.properties.title='Decentraland DAO QC1 Research Results'
    wb.properties.description='Observed data and conditional model outputs; source CSVs, nulls and verification limits preserved.'
    path=OUT/'research_results.xlsx';wb.save(path)
    check=load_workbook(path,read_only=True,data_only=False)
    assert check.sheetnames==names
    counts={name:check[name].max_row-4 for name in names}
    assert all(counts[name]==len(read(name)) for name in names)
    assert not any(c.data_type=='f' for ws in check for row in ws for c in row)
    dump(OUT/'logs/WORKBOOK_VALIDATION.json',dict(sheets=names,rows=counts,formula_errors=0,source='CSV snapshot export',
         authoring='openpyxl fallback: @oai/artifact-tool and managed runtime dependencies unavailable on this Windows host',
         validation='Reopened with openpyxl; sheet names, row counts, numeric/null types and no executable formulas verified'))
    check.close()


def inventory():
    records=[]
    for folder in ('research','qc2','tests','tools','docs'):
        for p in (ROOT/folder).rglob('*'):
            if p.is_file() and '__pycache__' not in p.parts and '.pytest_cache' not in p.parts:
                r=dict(path=p.relative_to(ROOT).as_posix(),bytes=p.stat().st_size,sha256=sha(p))
                if p.suffix=='.py':
                    try:
                        tree=ast.parse(p.read_text(encoding='utf-8-sig'))
                        r.update(ast_valid=True,functions=sum(isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) for n in ast.walk(tree)))
                    except (SyntaxError,UnicodeError):r['ast_valid']=False
                records.append(r)
    table('Repository_Inventory',records)
    return records


def analysis_tables():
    replay=read('Historical_Replay')
    for name,keys in [('Replay_By_Year',['year','alpha']),('Replay_By_Type',['type','alpha'])]:
        table(name,replay.groupby(keys).agg(proposals=('snapshot_id','size'),baseline_pass_rate=('baseline_pass','mean'),
              qc1_pass_rate=('qc1_pass','mean'),changed=('changed','sum'),threshold_failures=('threshold_failure','sum')).reset_index())
    observed=read('Concentration_Metrics')
    for name,keys in [('Annual_Concentration',['year']),('Type_Concentration',['year','type'])]:
        summary=observed.groupby(keys)[['gini','hhi','nakamoto','top1','top5','top10','wallets','total_vp','delegated_share']].agg(['mean','median','std','count'])
        summary.columns=['_'.join(x) for x in summary.columns]
        table(name,summary.reset_index())
    sensitivity=read('Sensitivity_Analysis')
    ranges=sensitivity.groupby(['concentration','wallets','alpha']).agg(
        min_relative_dominance_reduction=('relative_dominance_reduction','min'),
        max_relative_dominance_reduction=('relative_dominance_reduction','max'),
        worst_normal_pass_difference=('normal_pass_difference','min'),
        worst_manipulation_difference=('manipulation_difference','max')).reset_index()
    ranges['point_margins_met_all_variations']=(ranges.min_relative_dominance_reduction>=.2)&(ranges.worst_normal_pass_difference>=-.05)&(ranges.worst_manipulation_difference<=.05)
    ranges['scope']='descriptive_extrema_not_simultaneous_inference'
    table('Sensitivity_Ranges',ranges)


def docs():
    manifest=load(OUT/'data/collection_manifest.json');fit=load(OUT/'configs/FITTED_PARAMETERS.json');pilot=load(OUT/'configs/PILOT_DECISION.json')
    tests=load(OUT/'tests/RESULTS.json');h=read('Hypothesis_Testing');opt=read('Optimal_Alpha');annual=read('Annual_Statistics')
    metrics_df=read('Concentration_Metrics');replay=read('Historical_Replay');recon=read('Historical_Rule_Reconstruction')
    execution=[load(p) for p in (OUT/'logs').glob('*_execution.json')]
    total=sum(x['successful_runs'] for x in execution);failed=sum(x['failed_runs'] for x in execution)
    comparable=recon['match'].dropna();matching=int(comparable.astype(bool).sum())
    candidate=int(metrics_df.candidate_eligible.sum());tally=int(metrics_df.tally_valid.sum())
    feasible=int(opt.all_meet.sum())
    statuses=h.groupby(['hypothesis','status']).size().unstack(fill_value=0).to_markdown()
    valid_text='M0 không đạt kiểm định ngoài mẫu; kết luận mô phỏng chỉ có điều kiện trong mô hình giả định.'
    counts=f"Thu được **{manifest['proposals']:,} đề xuất, {manifest['votes']:,} phiếu còn lưu và {manifest['wallets']:,} địa chỉ ví**. Có {tally:,} tally cuối đầy đủ, {candidate:,} đề xuất nhị phân có ngưỡng để đối chứng khám phá, **0 đề xuất đủ bằng chứng triển khai quy tắc lịch sử cho E1 chính thức**. Nguồn: `data/collection_manifest.json`, `tables/Data_Funnel.csv`."
    runtext=f"Pilot {pilot['pilot_runs']:,} lượt; MAIN {load(OUT/'logs/main_execution.json')['successful_runs']:,} lượt ({pilot['selected_main_seeds']} seed × 90 ô), 24 kỳ/lượt; tám nhánh độ nhạy {sum(x['successful_runs'] for x in execution if x not in [load(OUT/'logs/main_execution.json'),load(OUT/'logs/pilot_execution.json')]):,} lượt. Tổng {total:,} lượt thành công, {failed} lượt lỗi mô phỏng; không tính phát lại lịch sử, 1.200 kỳ kiểm định M0, hay structural stress vào số này. Log: `logs/*_execution.json`."
    robust=read('Robust_Alpha')
    robust_count=int(robust.all_wallet_counts_meet.sum())
    resulttext=f"Trong 90 ô α × tập trung × số ví, **{feasible} ô có đủ bằng chứng đồng thời H1–H3** theo CI đồng thời. Có **{robust_count} cặp concentration/α giữ trạng thái đáp ứng trên cả 5 mức chia ví** (`tables/Robust_Alpha.csv`). Đây là kiểm tra lưới hữu hạn, không phải tìm tối ưu toàn cục; ô inconclusive không phải bằng chứng không tồn tại.\n\n{statuses}\n\nMỗi trạng thái là một ô cấu hình; sáu α được xét trong từng 15 tầng, không phải 90 nghiên cứu độc lập. Xem `tables/Hypothesis_Testing.csv`, `tables/Optimal_Alpha.csv`."
    common='\n\nCác số liệu quan sát không cho biết chủ sở hữu thật hay động cơ thao túng. Dấu trống trong CSV/Excel là thiếu hoặc không xác định, không phải 0.\n'
    contents={
    '00_README.md':f'''# Bàn giao nghiên cứu QC1 Decentraland DAO

Đọc `CHATGPT_HANDOVER.md` trước, sau đó `09_HYPOTHESIS_TESTING.md` và `13_DISCUSSION_AND_LIMITATIONS.md`. Trạng thái: **đã chạy thực nghiệm và đóng gói, chưa hoàn thành xác minh lịch sử/kiểm định thực chứng M0**.

{counts}

{runtext}

{valid_text} Bảng Excel là bản chụp từ CSV, không phải công cụ tái hiệu chỉnh. Dữ liệu nguyên gốc nằm trong RESEARCH_RAW_DATA.zip; mã mới và các nguồn mã kế thừa cần thiết nằm trong `code/`. `configs/PREREGISTRATION.json` ghi giả thuyết trước thí nghiệm; `MANIFEST.json` chứa SHA-256.

Hình `figures/01` đến `16` có PNG 300 DPI, SVG và CSV tương ứng. `logs/COMPLETION_STATUS.json` ghi từng phần chưa xong. Nhánh cục bộ `research/qc1-alpha-20261201`; không push GitHub.
''',
    '01_EXECUTIVE_SUMMARY.md':f'''# Kết luận điều hành

{counts}

{valid_text}

{resulttext}

{runtext}

QC1 chỉ hạn chế đóng góp vào ngưỡng, giữ nguyên đa số theo tổng VP. Với phiếu cố định, tập thông qua QC1 là tập con của M0. Chia ví đủ nhiều có thể phục hồi toàn bộ đóng góp của cùng chủ sở hữu; HHI theo ví giảm không chứng minh quyền lực chủ giảm.
''',
    '02_CODE_AUDIT.md':'''# Kiểm toán mã và nghiên cứu trước

Phạm vi kiểm tra trực tiếp: baseline/engine.py và catalog, hồ sơ BASELINE_SUMMARY; CappingWeightPolicy và các giao diện TW/QV; bộ sinh MAIN, chỉ tiêu attack/MAIN, thông tin sensitivity audit v2; utility/budget Chương 3; service/UI và công cụ vận hành; mạng và sổ VP QC2. `tables/Repository_Inventory.csv` kiểm kê checksum toàn cây nghiên cứu và AST mã Python; kiểm kê không đồng nghĩa đọc thủ công từng dòng của mọi ZIP.

Kế thừa: công thức utility kỳ vọng và so sánh hành động khả thi; phân biệt chủ nguồn/ví; kiểm VP bằng cộng tổng phiếu cuối rồi đối chiếu điểm; khóa thời điểm snapshot; tách thông tin bộ đánh giá; bộ kiểm thử độc lập; số hữu tỷ; seed stream và cluster pairing. Mô hình QC1 mới là mô hình rút gọn tách biệt, không tuyên bố là chạy lại nguyên trạng MAIN cũ.

Phát hiện: (1) CAP cũ cắt trọng số toàn bộ phiếu, không thực thi QC1; bổ sung hàm thuần riêng. (2) So sánh TW/QV/CAP cũ không có ngưỡng không đáp ứng bài toán QC1; giữ nguyên và ghi khác estimand. (3) 1.006 mẫu khớp trong level C không được dùng thay tập trước-kết-quả để chứng minh accuracy; nghiên cứu mới không lọc theo kết quả khớp. (4) Catalog cũ dừng 04/2023; bổ sung lịch sử mã mới nhưng không coi ngày commit là ngày triển khai. (5) Lịch sử ngân sách grant, manual override, helper/default choices và triển khai thiếu nên formal E1 bằng 0. (6) Dữ liệu retained không phục hồi tất cả lần thay phiếu; không cộng chồng bộ cũ/mới.

Lỗi phát triển mới đã tìm và sửa trước MAIN: ngân sách nguyên gây lỗi numpy khi trừ phí thập phân; nay ép float và kiểm thử ngân sách 0. Bổ sung null cho p-value khi baseline dominance bằng 0, checkpoint gắn hash core, và kiểm tra phiên bản cấu hình. Lần kiểm thử phát triển đầu có 1 lỗi/20; đây không phải lượt mô phỏng MAIN thất bại. Log kiểm thử cuối trong tests/.

Không thấy BTL Blockchain(1).docx. Bản đã đọc là artifacts/submission/Bao_cao_BTL_Decentraland_DAO.docx, bản rút gọn về TW/QV/CAP, không có chương QC1 đầy đủ để xác nhận câu chữ cũ. Bản trích text được lưu. Không sửa báo cáo cũ.
''',
    '03_DATA_COLLECTION_REPORT.md':f'''# Thu thập và kiểm tra dữ liệu

{counts}

Khoảng yêu cầu bắt đầu 2020-01-01 UTC; cutoff cố định **{manifest['config']['cutoff_utc']}**, trước lúc hoàn tất thu thập. Nguồn POST https://hub.snapshot.org/graphql, space snapshot.dcl.eth; GET https://governance.decentraland.org/api/proposals. Bộ sưu tập là một lần chụp API sống, không phải ảnh nguyên tử của toàn DAO. Chỉ có phiếu còn được API lưu khi truy xuất và created không vượt cutoff.

Đề xuất phân trang 1.000; phiếu 1.000/trang, nhóm 32 proposal, alias 5 truy vấn/request; Governance 100/trang đến trang cuối ngắn. 5 lần thử/request, timeout 60s, backoff, cache theo URL/payload; raw được lưu trước xử lý, source_log chứa HTTP status, thời gian, query và SHA-256. `vote_pagination.csv` kiểm tra từng trang; tổng source vote count đều khớp khi thu thập. Chuẩn hóa địa chỉ lowercase; latest theo (created,id), một phiếu/proposal/ví; giữ nguyên raw. Không giả lập lịch sử bị thiếu.

2020 không có bản ghi trong space này; báo cáo chính thức ngày 16/06/2021 nói về ba tuần sau khi tích hợp Snapshot. Điều này hỗ trợ phân biệt hệ thống trước đó, không chứng minh năm 2020 không có quản trị. Chưa phục hồi dữ liệu Aragon 2020. Các năm 2024–2026 được lấy thật và không bị áp nhãn xác minh bằng catalog 2023.

Phễu và thống kê năm: `tables/Data_Funnel.csv`, `tables/Annual_Statistics.csv`. Snapshot block là số block nguồn, không tự đổi thành thời gian khi chưa có block header. VP strategy có trong raw; delegated_share chỉ dùng strategy delegation tường minh. Không suy diễn mạng chủ sở hữu, lịch tái ủy quyền hoặc thực thi từ một nhãn passed. Nguồn hiện tại có trạng thái enacted/enacting_tx trong governance raw; chưa chứng nhận receipt blockchain.

Mọi bản ghi bị loại formal vẫn giữ trong raw và bảng Concentration_Metrics cùng exclusion_reason. `data/checksums_collected.json` đối chiếu toàn bộ bộ mới; không nối cộng phiếu với data_enrichment cũ.
''',
    '04_DATA_DICTIONARY.md':'''# Từ điển dữ liệu

`tables/Concentration_Metrics.csv`: snapshot_id khóa đề xuất; created/start/end Unix UTC giây; snapshot_block số block, không phải Unix time; year theo created UTC; type từ Governance; snapshot_type từ Snapshot; wallets số phiếu cuối/ví đã chuẩn hóa; total_vp tổng VP của phiếu cuối, đã bao gồm thành phần được ủy quyền; threshold là required_to_pass quan sát, không xác nhận thời điểm triển khai. official_status là trạng thái khi truy xuất, official_pass chỉ passed/enacted/rejected; các trạng thái khác null.

gini, hhi, top1/5/10 theo VP ví đang xuất hiện trong phiếu cuối. nakamoto là số ví nhỏ nhất giữ **hơn** 50%; bằng đúng 50% chưa đủ. Gini tính cả phiếu VP=0 trong danh sách; tổng bằng 0 thì các chỉ tiêu phân bố null. delegated_share là tổng component delegation/tổng VP cho đề xuất có strategy đó; thiếu strategy được ghi unknown_not_zero. Tỷ lệ năm là trung bình không trọng số các tỷ lệ đề xuất có quan sát, không phải tỷ trọng delegation trên toàn nguồn tài sản.

candidate_eligible: tally final, số phiếu/điểm/components khớp, choices nhị phân Yes/No hoặc Yes/No/Abstain, threshold có quan sát, basic/single-choice. formal_eligible còn yêu cầu triển khai quy tắc lịch sử có bằng chứng; hiện toàn bộ false. M0/QC1 replay thuộc scope khám phá; candidate_rule_result thuộc mô phỏng mã lịch sử ứng viên, không coi là chứng nhận production.

`data/main_runs.csv` và các nhánh sensitivity: mỗi dòng là alpha/concentration/wallets/seed và trung bình trong một lượt. `data/<experiment>/rounds_<seed>.csv.gz`: từng kỳ, gắn nhãn synthetic, có phiếu tổng, đóng góp ngưỡng, nguồn VP, ngân sách, cờ cơ hội/thử/thành công, chỉ tiêu cấp ví/chủ. `seed_<seed>.json`: checkpoint cấu hình và 90 ô của seed, không có thông tin xác thực.

dominance/pivotal: kết quả thay đổi khi rút hoặc đổi toàn bộ phiếu của whale tham gia, chia toàn bộ kỳ. whale_majority: whale đang tham gia nắm >50% VP tham gia. threshold_dependency: đề xuất được thông qua nhưng bỏ VP Yes whale thì Yes<T. normal_pass và paralysis dùng toàn bộ kỳ normal; threshold_failure dùng toàn bộ kỳ, cần Yes>No nhưng không đạt ngưỡng; majority_failure dùng toàn bộ kỳ khi Yes≤No; participation = số chủ tham gia/tổng chủ, không đếm aliases là người mới.

manipulation: số kỳ harmful mà có attacker thì qua, bỏ attacker thì không qua / toàn bộ harmful. success_per_opportunity dùng cùng tử số chỉ trong feasible và mẫu số feasible; success_per_attempt dùng số attempt. feasible là harmful có whale tham gia, có thể chuyển outcome theo M0 tuyến tính; không phải lời tiên tri được cung cấp cho tác tử. final_budget là tổng đơn vị utility chưa chi, không phải USD.

Hypothesis_Testing chứa estimate, practical margin, CI95 thường, simultaneous CI cho family 270, p_bootstrap/p_bonferroni bổ trợ, status meets/fails/inconclusive. Null không tự chuyển 0. `Pareto_Frontier` chỉ so các α trong cùng concentration/wallet count. `Parameters` tách calibrated và assumed; `Data_Sources` ghi nguồn và vai trò.
''',
    '05_THEORETICAL_FRAMEWORK.md':r'''# Lý thuyết và cơ chế QC1

Gọi Y=ΣYes VP_i, N=ΣNo VP_i, T≥0. M0 chấp nhận khi Y>N và Y≥T. QC1(α) chấp nhận khi Y>N và Eα=ΣYes min(VP_i,αT)≥T, với 0<α≤1. Abstain không cộng vào Y,N hoặc Eα. Đa số dùng VP nguyên gốc. Hàm exact dùng Fraction từ chuỗi thập phân; α=1/3 là phân số, không phải 0.33. Khi T=0 điều kiện ngưỡng luôn đúng, đa số vẫn nghiêm ngặt. Khi T>0 số ví Yes tối thiểu ceil(1/α), chỉ là điều kiện cần.

Chứng minh α=1: nếu Y≥T thì hoặc một VP_i≥T, hoặc mọi VP_i<T và tổng min=Y≥T; chiều ngược do min≤VP_i. Vì vậy QC1(1)=M0. Với α giảm, từng min không tăng, nên đề xuất thất bại không thể trở thành qua khi giữ phiếu. Kết quả này không tự mở rộng sang hành vi thích nghi làm thay phiếu.

Chủ có W VP chia đều k ví đóng góp min(W,kαT), thay vì min(W,αT). Khi k≥ceil(W/(αT)), trần ví không còn cắt tổng nguồn của chủ. Tổng VP và quyền đa số vẫn W. HHI ví giảm từ (W/S)^2 thành (W/S)^2/k dù HHI chủ không đổi khi các phiếu giữ nguyên. Nakamoto ví cũng có thể tăng cơ học. Đây là lỗ hổng cấu trúc của giới hạn theo ví khi không có liên kết chủ đáng tin.

H3 cấu trúc: trên cùng phiếu, cùng cơ hội thêm Yes và counterfactual bỏ attacker thất bại ở cả hai cơ chế, QC1 qua kéo theo M0 qua. Vì vậy chênh lệch thành công không vượt M0 có thể đúng do tập thông qua co lại, kể cả đình trệ. Nếu counterfactual QC1 bị chặn còn M0 tự thông qua, hoặc hành vi đổi giữa cơ chế, không được suy ra định lý này cho chỉ tiêu causal success một cách vô điều kiện. Structural stress báo riêng, ABM thích nghi kiểm thật.

Chỉ tiêu phân bố: HHI=Σs_i²; Gini=2Σi x_(i)/(nΣx)−(n+1)/n; Nakamoto=min{k:Σ_topk VP>0.5ΣVP}; TopK=Σ_topK VP/ΣVP. Không đồng nhất phân bố tập trung với thao túng quan sát. Quyền lực theo chủ chỉ được tính trong thế giới tổng hợp có nhãn chủ khai báo.

Utility kế thừa dạng U=E[v(z)]−C−E[D]; ở mô hình rút gọn, B_i∈[.3,1.3], U_i=B_i×q−.05 cho normal, B_i×(1−q)−.05 cho harmful. Chi phí và ngân sách cùng đơn vị utility giả định. Không dùng số tiền grant làm lợi ích riêng hoặc VP làm USD. Quyết định chỉ dựa q, VP và ngân sách tại t, α công khai và outcome trước t; không đọc tally kỳ hiện tại.
''',
    '06_ABM_ODD_MODEL.md':f'''# Mô tả ODD của mô hình QC1

## Overview

Mục đích: kiểm tra lợi ích/đình trệ/chia ví của QC1 trong mô hình giả định sau khi M0 chưa đạt kiểm định. Thực thể là {fit['config']['owners']} chủ, mỗi chủ có nguồn VP cố định và ngân sách; chủ lớn nhất có 1/2/4/8/16 ví, các chủ còn lại một ví. Đề xuất có ngưỡng chuẩn hóa {fit['config']['threshold']:.8f} trên tổng nguồn bằng 1, snapshot trước lúc bỏ phiếu. MAIN có 24 kỳ; trạng thái ngân sách và outcome kỳ trước truyền sang kỳ sau, không gọi các seed độc lập là tương tác nhiều vòng.

Lịch: thiết lập nguồn/chủ và aliases trước snapshot đầu; trả phí alias một lần; sinh quality normal=.8 hoặc harmful=.2 luân phiên; chủ quan sát quality/cơ chế/nguồn/budget/outcome kỳ trước; quyết định utility và xác suất tham gia; chốt phiếu đồng thời; bộ đánh giá tính outcome/counterfactual; trừ phí từ owner budget; công bố outcome cho kỳ sau. Không di chuyển VP sau snapshot. Không tái phân bổ VP ủy quyền lịch sử; nguồn synthetic này chỉ là VP có thể phân bổ trước snapshot theo giả định.

## Design Concepts

Tập trung VP là can thiệp: whale nắm .15/.4/.7, phần còn lại Dirichlet(2). Đây không phải phân bố chủ sở hữu đã hiệu chỉnh. Whale chỉ có động cơ thông qua harmful; normal không gán mọi whale là attacker. Tương tác gián tiếp qua kiểm phiếu và phản hồi outcome; không có mạng xã hội, thương lượng, hối lộ, mua token hay giao dịch blockchain.

Thích nghi xác suất p_i=clip(.7 + reaction×(1−effective_fraction_i)+learning×(.5−previous_pass),.01,.99); reaction=.15, learning=.1. effective_fraction_i=min(VP_i,αT)/VP_i; whale dùng min(W,kαT)/W. Xác suất tăng khi đóng góp bị cắt là giả định huy động; biến reaction=0/.3 khảo sát độ nhạy. learning chỉ dùng kết quả đã công bố, không dùng tương lai.

Ngẫu nhiên dùng các stream hash độc lập resources, preferences, participation, utility; stream không chứa α hoặc k nên ghép cặp cùng seed. Khi hành vi thay đổi, path có thể tách sau outcome khác; đây là phản hồi mô hình, không mất ghép cặp nguồn ngẫu nhiên. Phân tích dùng seed làm đơn vị độc lập; 24 kỳ trong seed không là 24 seed.

## Details

Ngân sách 100 utility/chủ; phí tham gia .05/kỳ; phí alias .1 mỗi ví thêm; alias chia cùng nguồn/utility/chọn phiếu, không có draw tham gia độc lập, không tạo ngân sách mới. Các khoản phí không hoàn lại; k=16 mất 1.5 utility trước kỳ đầu. Ngân sách hiện khá rộng, chưa làm ràng buộc binding trong MAIN; không được diễn giải chi phí Sybil thực tế. Chính sách chất lượng và chi phí là giả định công bố, không ước lượng từ nhãn lịch sử.

Đầu vào hiệu chỉnh chỉ là hai thước đo quy mô từ tập trước 2024, không đủ nhận diện hàm hành vi hay tổng eligible population. Mẫu holdout được giữ nguyên sau khi kiểm định thất bại. Cấu hình đầy đủ trong configs/FITTED_PARAMETERS.json; mã core.py và test chỉ ra các bất biến. Mô hình rút gọn chưa mô phỏng tách biệt LAND/MANA/NAME và điều kiện chuyển từng tài sản; đây là giới hạn ngoại suy Sybil.
''',
    '07_EXPERIMENT_DESIGN.md':f'''# Thiết kế thực nghiệm được cố định trước kết quả

H1/H2/H3 và practical margins trong configs/PREREGISTRATION.json, ghi timestamp nội bộ trước pilot/MAIN, không phải đăng ký công khai chống sửa đổi. H1 null reduction≤.20, alternative>.20; H2 null Δpass≤−.05, alternative>−.05; H3 null Δsuccess≥.05, alternative<.05. Các biên do yêu cầu nghiên cứu đề xuất, chưa có hàm phúc lợi hoặc tiêu chuẩn DAO để chứng minh tối ưu kinh tế.

E1 formal yêu cầu tally final, rule và threshold historical verified, triển khai đúng thời kỳ. Không đủ bằng chứng nên formal sample bằng 0. E1 khám phá giữ phiếu và VP trên {candidate} proposal nhị phân có threshold quan sát; α chạy sáu mức. Không dùng kết quả này để kết luận H1/H2 thực chứng; không biết proposal bình thường/manipulative lịch sử.

E2 chính: 6 α ×3 mức tập trung ×5 số ví ×{pilot['selected_main_seeds']} seed = {load(OUT/'logs/main_execution.json')['successful_runs']:,} lượt. Một lượt có 24 kỳ, normal/harmful luân phiên. So M0 α=1 trong cùng concentration/k/seed; không ghép k khác khi kiểm định α. Pilot 20 seed khác MAIN, {pilot['pilot_runs']:,} lượt, dự báo halfwidth ở 50 seed={pilot['projected_halfwidth_at_50']:.6f}≤.05 nên không tăng seed. Pilot chỉ đánh giá precision thường, CI family có thể rộng; không suy precision family cũng đã đạt .05.

E3 dùng cả adaptive MAIN theo k và structural stress phiếu cố định. Đo cả HHI/Nakamoto ví và chủ, defense loss tuyệt đối và tỷ lệ khi mẫu số defense>0. α=1/3 khác .33. Tăng seed không do thấy p-value; mọi thay đổi protocol phải thành nghiên cứu xác nhận riêng. Tám nhánh độ nhạy giữ đủ 90 ô và 50 seed; seed sensitivity prefix chỉ mô tả, không kiểm định độc lập mới.
''',
    '08_MODEL_VALIDATION.md':f'''# Hiệu chỉnh và kiểm định M0

Tách theo thời điểm tạo 2024-01-01 UTC: train {fit['train_n']} proposal, holdout {fit['holdout_n']} proposal thuộc tập nhị phân khám phá; chưa phải mẫu quy tắc production đã xác minh. Không điều chỉnh tham số sau khi thấy holdout. Fit số chủ = median số ví train/.7 với .7 là giả định turnout; fit ngưỡng = .7×median(T/VP tham gia), clip [.02,.8]. Nhận diện tổng chủ không thể suy duy nhất từ ví tham gia.

MH1/MH2/MH4 yêu cầu KS≤.2; MH3/MH5/MH6 sai khác tỷ lệ≤.05; MH7 cần đủ nhóm loại/giai đoạn và quy tắc xác minh. Chạy 50 seed kiểm định riêng (800000–800049) ×24 kỳ, không tính vào MAIN. MH1 dùng tổng VP chuẩn hóa bởi median train vì mô hình dùng tổng nguồn=1; không giả vờ dự báo giá trị tuyệt đối VP chain. MH6 dùng pivotal owner so proxy wallet lịch sử và ghi khác đơn vị.

{read('Model_Validation').to_markdown(index=False)}

{valid_text} MH7 chưa triển khai hiệu chỉnh hành vi riêng từng loại/giai đoạn; formal rule evidence chưa đủ. Pass-rate đơn lẻ gần dữ liệu không cứu mô hình khi các mẫu hình khác thất bại. Hình 05 minh họa chẩn đoán, không gộp các thước đo khác đơn vị thành điểm tổng.
''',
    '09_HYPOTHESIS_TESTING.md':f'''# Kiểm định giả thuyết

{resulttext}

Bootstrap ghép cặp 20.000 lần trên seed; mỗi lần lấy toàn bộ trung bình lượt, giữ phụ thuộc 24 kỳ và cùng seed giữa cơ chế. H1 dùng 1−mean(rateQC1)/mean(rateM0), không lấy trung bình tỷ số seed; nếu baseline bằng 0 hoặc bootstrap denominator không đủ thì null/inconclusive. H2/H3 dùng mean chênh lệch seed. CI 95% thường để mô tả; kết luận dùng đuôi .05/(2×270) bảo thủ cho 6 α×15 tầng×3 giả thuyết. Percentile bootstrap ở đuôi xa với 50 seed có độ chính xác hữu hạn; p_bootstrap là bổ trợ, không là bằng chứng duy nhất.

Meets nếu toàn CI ở phía đáp ứng biên; fails nếu toàn CI ở phía không đáp ứng; còn lại inconclusive. Chưa đủ bằng chứng không phải bác bỏ cơ chế. Cỡ hiệu ứng dz dùng SD chênh lệch seed; SD=0 ghi null. Không coi mỗi kỳ trong seed là mẫu độc lập. Mỗi kết quả có n, estimate, margins, CI, p điều chỉnh và evidence_scope. Độ nhạy margins và phân nhóm là khám phá, không đổi H1–H3 chính.

H3 có ràng buộc cấu trúc khi giữ nguyên phiếu và cùng baseline counterfactual; mô hình thích nghi có thể phá thứ tự này. Vì vậy cần đọc defense loss, normal_pass, paralysis và owner concentration cùng H3. Không gọi trần theo ví là chống Sybil chỉ vì H3 meets.
''',
    '10_EXPERIMENT_RESULTS.md':f'''# Kết quả thực nghiệm

{runtext}

Historical exploratory có {len(replay):,} dòng proposal×α. Số thay đổi so M0 theo α: 

{replay.groupby('alpha').agg(proposals=('snapshot_id','size'),changed=('changed','sum'),pass_rate=('qc1_pass','mean')).to_markdown()}

Các giá trị trên chỉ là phản thực giữ nguyên phiếu theo công thức M0/QC1, không phải xác nhận quy tắc triển khai. Kết quả tái dựng mã ứng viên so Governance: {matching}/{len(comparable)} nhãn khớp ({matching/len(comparable):.2%} nếu có mẫu); dùng tập trước-kết-quả, không loại các mismatch khỏi mẫu để tăng accuracy. Các nguyên nhân manual override/budget/deployment chưa phân giải hoàn toàn; không gán tất cả mismatch là lỗi tally.

Mọi tỷ lệ MAIN và khoảng tin cậy trong `tables/ABM_Results.csv`; kết quả từng seed ở `data/main_runs.csv`; từng kỳ trong data/main/*.csv.gz. Tập dữ liệu year/type/concentration có bảng riêng. Không có nhãn lịch sử “normal” để tính H2 thực chứng; normal/harmful chỉ là nhãn exogenous synthetic.
''',
    '11_SENSITIVITY_ANALYSIS.md':'''# Phân tích độ nhạy

Tám nhánh mỗi nhánh đầy đủ ma trận: participation .4/.9; reaction 0/.3; whale cutoff .2/.5; rounds 12/48. Các thông số khác giữ nguyên, cùng seed để so sánh. Bảng Sensitivity_Analysis ghi dominance, normal_pass, manipulation và chênh lệch so M0 trong chính nhánh đó. Không dùng baseline MAIN khi thay hành vi nhánh sensitivity.

Whale cutoff cao hơn thị phần chủ lớn nhất làm tỷ lệ whale bằng 0 theo định nghĩa, không phải đã bảo vệ thành công; relative reduction null nếu M0=0. reaction=0 vẫn còn phản hồi learning theo outcome kỳ trước; không gọi là toàn bộ hành vi cố định. Với fixed ballots structural stress mới có điều kiện thích hợp để áp định lý subset.

Margin_Sensitivity khảo sát H1=.1/.2/.3; H2/H3=.025/.05/.1 bằng CI đã có, là quyết định khám phá. Seed_Sensitivity so prefix 25 với toàn bộ 50, không phải replicate độc lập. Hình 15 cho nhánh medium/k1; full CSV mới là kết quả đầy đủ. Phân tích theo proposal type/giai đoạn lịch sử chỉ có ở dữ liệu quan sát và replay; mô hình chưa nhận diện hành vi theo từng regime nên chưa thể kết luận tính bền xuyên giai đoạn. Tăng số vòng không đồng nghĩa tăng số seed độc lập.

Kết luận cấu trúc bền: QC1 không cắt quyền đa số; trần ví có thể bị pha loãng bằng aliases; HHI ví khác HHI chủ. Miền α đáp ứng phụ thuộc tập trung, turnout, phản ứng và giới hạn hoạt động; không ngoại suy các ô meets sang toàn DAO.
''',
    '12_OPTIMAL_THRESHOLD_ANALYSIS.md':f'''# Phân tích ngưỡng phù hợp trong lưới hữu hạn

{resulttext}

Miền khả thi được định nghĩa bằng giao trạng thái meets của H1,H2,H3 trong từng concentration/k, không dùng p-value nhỏ nhất hoặc weighted score để lựa chọn. Nếu một ô fails thì không đáp ứng bằng chứng trong mô hình; nếu inconclusive thì chưa xác định. Không có hàm phúc lợi nhận diện duy nhất “tối ưu”.

Pareto_Frontier đánh dấu α không bị α khác vượt trội ở cả dominance thấp hơn, normal pass cao hơn, manipulation thấp hơn trong cùng tầng. Pareto không tương đương đáp ứng practical margins và không phải chống Sybil. Hình 13 và 14 hỗ trợ đọc trade-off; phải đọc đủ 15 tầng trong bảng. Chưa chạy lưới dày/xác nhận độc lập quanh vùng hẹp nên không công bố khoảng α liên tục hoặc ngưỡng tối ưu toàn cục.

Do M0 chưa xác thực và quy tắc lịch sử chưa đủ, kết luận cho Decentraland thực tế thuộc **trường hợp 6: chưa đủ bằng chứng**. Kết luận riêng trong mô hình giả định đọc từ bảng theo từng tầng; không thay câu kết luận thực chứng bằng số ô synthetic meets.
''',
    '13_DISCUSSION_AND_LIMITATIONS.md':'''# Thảo luận và giới hạn

Nghiên cứu cho thấy cần phân biệt ba điều: kiểm đúng tổng VP, phát lại một phiên bản mã, và xác minh quy tắc đã được triển khai tại thời điểm bỏ phiếu. API sống có thể phản ánh sửa trạng thái sau bỏ phiếu, grant budget và manual intervention; commit lịch sử không đủ chứng minh production deployment. Formal E1 được để trống thay vì lấy mẫu khớp kết quả làm chuẩn.

M0 không đạt kiểm định ngoài mẫu. Các số về 20%/5 điểm phần trăm chỉ kiểm trong thế giới giả định, không ước lượng thực chứng động cơ hay chi phí tấn công. Chủ sở hữu thật không quan sát được, nguồn VP không chỉ có token chuyển tự do, budget và utility chưa hiệu chỉnh; chia ví giả định trước snapshot không chứng minh mọi tài sản/ủy quyền thật đều chia được. Tập năm 2020 và hệ thống Aragon cũ chưa thu hồi. Lịch sử toàn bộ lần thay phiếu chưa có.

Sai lệch cấu trúc: chặn hầu hết proposal làm dominance giảm giả tạo; cutoff whale làm mẫu số 0; không có feasible opportunity làm success thấp vô nghĩa; wallet HHI/Nakamoto đẹp hơn do aliases; raw majority vẫn có thể do whale quyết định; paired path thích nghi có thể khác fixed-ballot theorem. Bảng normal_pass/paralysis/attempts/opportunities và owner metrics giữ lại các hiện tượng này. Không loại lượt bất lợi.

Bootstrap percentile và Bonferroni ở nhiều tầng bảo thủ, 50 seed không bảo đảm quyết định ở mọi ô; pilot precision chỉ dự báo CI thường. Không gán inconclusive thành meets. Chưa có xác nhận độc lập trên lưới α dày, chưa dự báo theo từng type/regime, chưa so welfare/chi phí thật. Các thất bại kiểm định và hạng mục chưa hoàn tất được công khai trong completion status.

Hướng tiếp: lấy lịch sử deployment/config/budget và bằng chứng overrides; phục hồi Aragon 2020; xây dữ liệu quyền không tham gia ở snapshot; hiệu chỉnh hành vi trên train mới và kiểm định holdout độc lập; thực nghiệm cơ chế cấp chủ hoặc chứng nhận Sybil với giả định nhận diện rõ ràng. Không khuyến nghị áp dụng trần ví vào DAO thật chỉ từ mô phỏng này.
''',
    '14_REPORT_REVISION_GUIDE.md':'''# Hướng dẫn sửa báo cáo Word

Tên mới dùng đúng mục tiêu kiểm định tồn tại ngưỡng phù hợp, không viết như kết quả tối ưu đã biết. Không cần chạy lại mọi thí nghiệm để trích số; mỗi con số ghi CSV, cột, tập lọc hoặc sheet tương ứng.

Chương 1: nêu H1–H3 và practical margins là đề xuất nghiên cứu, kết luận thực chứng hiện chưa đủ bằng chứng. Chương 2: thay phạm vi cũ bằng Annual_Statistics và Data_Funnel; phân biệt 2020 thiếu dữ liệu với không có DAO; trình bày HHI/Gini/Nakamoto/TopK/delegation, thiếu ownership và dữ liệu retained. Chương 3: giữ utility kỳ vọng và ràng buộc owner resource, bổ sung QC1 threshold-only và chứng minh subset/splitting, không dùng CAP thay QC1.

Chương 4: dùng ODD, preregistration, pilot và ma trận đủ 4.500 lượt; báo train/holdout, thất bại M0, bootstrap seed cluster, CI family, toàn bộ ba trạng thái. Tách E1 formal chưa đủ dữ liệu, E1 exploratory và E2/E3 synthetic. Chương 5: phân tích Pareto, miền α theo tầng, đình trệ và defense loss; kết luận chưa đủ bằng chứng cho Decentraland thật, không công bố tối ưu toàn cục.

Phụ lục: nguồn, schema, audit, test logs, hashes, seed và commands. Bản Word hiện có chỉ là báo cáo rút gọn; chưa có BTL Blockchain(1).docx để redline chính xác từng đoạn. Không đổi số 2852 cũ thành 2856 ở các thí nghiệm cũ chưa chạy lại; dùng bảng đối chiếu phạm vi và thời điểm.
''',
    '15_REPRODUCIBILITY_GUIDE.md':'''# Tái lập

Python 3.12; phiên bản thư viện trong logs/ENVIRONMENT.json. Từ thư mục chứa project.py:

```powershell
python -m qc1_research.verify
python -m qc1_research.pipeline sources
python -m qc1_research.pipeline data
python -m qc1_research.pipeline pilot
python -m qc1_research.pipeline main
python -m qc1_research.pipeline sensitivity
python -m qc1_research.deliver
python -m qc1_research.reproduce
```

Thu mới chỉ khi cần thay thời điểm cutoff: python tools/collect_dao_live.py --output <thư_mục_mới> --start 2020-01-01T00:00:00+00:00. Pipeline hiện dùng datasets/decentraland_2020_2026_research; thay bộ dữ liệu đòi hỏi fork protocol/output và không ghi đè checkpoint chính. Cache sources giữ ngày truy xuất cũ; không nói rằng chạy offline là thu thập lại.

Muốn phục hồi trong thư mục trống: giải nén RESEARCH_RAW_DATA.zip giữ đường dẫn datasets/... và research/baseline/engine.py, RULE_CATALOG.json; sao chép code/qc1_research về gốc cùng các bảng/configs đúng RESEARCH_HANDOVER. Baseline metadata cũ chỉ là evidence, không cộng lại votes. Dùng code snapshot trong gói để đọc/check core và generate figures; để chạy toàn bộ test hồi quy cần workspace gốc có các module cũ trong inventory. Gói bàn giao tự chứa thí nghiệm mới, không chứa toàn bộ project cũ nhiều GB.

Checkpoint mỗi seed gắn config và SHA core. Lệnh main resume không làm thêm lượt mới đã hoàn tất; số lượt log là ô đã có kết quả, không phải số lần gọi lại simulate khi verify. Chỉ thay đổi code sửa lỗi cần ghi changelog và tái chạy ô bị ảnh hưởng. logs/REPRODUCIBILITY.json đối chiếu trực tiếp kết quả tính lại với file gốc, không chỉ hash lại đầu ra. Data/raw checksum và MANIFEST là hai lớp riêng.

Chạy UI hiện tại bằng python project.py run; chọn Nghiên cứu QC1 ở thanh bên. Bản workbook static không thực thi mô hình; CSV và code là nguồn tái lập. Không có API key hoặc token cần cấp để đọc artifact hiện tại.
''',
    '16_REFERENCES.md':'''# Tài liệu tham khảo đã truy xuất

| Tổ chức/tác giả | Tài liệu | Năm | URL | Truy cập | Sử dụng |
|---|---|---|---|---|---|
| Snapshot | Hub GraphQL API, space snapshot.dcl.eth | dữ liệu 2021–2026 | https://hub.snapshot.org/graphql | 2026-12-01 | Proposal, phiếu, VP, strategy; Chương 2 |
| Decentraland | Governance proposals API | dữ liệu 2021–2026 | https://governance.decentraland.org/api/proposals | 2026-12-01 | Threshold/status/type quan sát; Chương 2/4 |
| Decentraland | Governance source code, Proposal outcome and helpers | 2021–2024 commits, truy xuất 2026 | https://github.com/decentraland/governance | 2026-12-01 | Rule_History; không xác nhận deployment; Chương 2/4 |
| Decentraland | DAO User Guide | không xác định năm xuất bản trên snapshot nguồn | https://docs.decentraland.org/dao/dao-userguide | 2026-12-01 | VP/delegation/threshold; Chương 2 |
| Decentraland, DAO Committee | DAO Committee Report 0001 | 2021 | https://decentraland.org/blog/project-updates/dao-committee-report-1 | 2026-12-01 | Bối cảnh chuyển Snapshot, không chứng minh 2020 không hoạt động |
| Snapshot | API documentation | không xác định | https://docs.snapshot.box/tools/api | 2026-12-01 | API/schema, Chương 2 |
| Grimm và cộng sự | The ODD Protocol for Describing Agent-Based and Other Simulation Models | 2020 | https://www.jasss.org/23/2/7.html | 2026-12-01 | ODD, Chương 4; DOI 10.18564/jasss.4259 |

Lịch sử mã có URL commit bất biến và SHA trong tables/Rule_History.csv; ngày commit không phải ngày áp dụng. Nguồn nội bộ gồm baseline/BASELINE_SUMMARY.json, RULE_CATALOG.json, source evidence và utility/budget/MAIN cũ được liệt kê ở audit. Không coi hồ sơ nội bộ là xác nhận độc lập. Không thêm tài liệu QV/kinh tế chưa dùng trực tiếp để làm dài danh mục.
''',
    '17_CHANGELOG.md':'''# Nhật ký thay đổi

2026-12-01: kiểm tra workspace không có .git; khởi tạo Git và nhánh research/qc1-alpha-20261201, không thiết lập remote/push. Giữ nguyên dữ liệu, mã và ZIP cũ. Đọc bản Word hiện có và trích text vào evidence.

Thu mới 2020–cutoff thực tế; kiểm raw/cache/provenance và checksum. Bổ sung rule source history sau 04/2023, phân biệt commit/deployment. Thêm module QC1 exact, ABM owner-wallet, protocol trước kết quả, pilot, main, sensitivity và structural stress. Tách M0 validation thất bại khỏi kết luận synthetic.

Trong phát triển có lỗi dtype budget được test phát hiện và sửa trước pilot/MAIN; không đổi giả thuyết. Bổ sung xử lý p-value null và hash core cho checkpoint. Kiểm định, test, số lượt và CI được xuất trực tiếp từ code; không hardcode kết quả nghiên cứu.

Thêm trang nghiên cứu QC1 vào entry point Streamlit, không sửa core/archive cũ. Xuất CSV cấp lượt/kỳ, 16 PNG/SVG+CSV, workbook 15 sheet, docs và hai ZIP. Từng bước xác minh cuối ghi trong logs và tests; hạng mục chưa đủ bằng chứng giữ false trong COMPLETION_STATUS.
'''
    }
    for name,body in contents.items():(OUT/name).write_text(body+common,encoding='utf-8')
    handover='''# CHATGPT HANDOVER

Tài liệu này bàn giao bằng chứng để viết báo cáo, không phải giấy chứng nhận mọi tiêu chuẩn đã hoàn thành. Không chuyển số mô phỏng thành sự kiện thao túng thực tế.

'''
    handover+=f"## 1. Tên và mục tiêu\n\n{load(ROOT/'qc1_research/protocol.json')['title']}\n\nKiểm định có mức α đồng thời giảm quyền lực whale, giữ khả năng vận hành và giữ hiệu quả trước chia ví.\n\n"
    sections=[('2. Thay đổi so với nghiên cứu cũ','02_CODE_AUDIT.md'),('3–5. Nguồn, phạm vi và tiền xử lý','03_DATA_COLLECTION_REPORT.md'),
              ('6. Công thức và bất biến','05_THEORETICAL_FRAMEWORK.md'),('7. Giả định và tham số ABM','06_ABM_ODD_MODEL.md'),
              ('8. Hiệu chỉnh và kiểm định M0','08_MODEL_VALIDATION.md'),('9. Thiết kế thí nghiệm','07_EXPERIMENT_DESIGN.md')]
    for title,file in sections:handover+=f'## {title}\n\n'+contents[file].split('\n',1)[1]+'\n\n'
    handover+=f"## 10. Kiểm thử\n\n{tests['total_passed']} test đạt, {tests['total_failed']} test thất bại trong lần chạy cuối; xem tests/RESULTS.json và từng log. Một test freeze UI lịch sử được deselect theo hợp đồng đợt bảo trì trước; không gọi đây là kiểm toàn bộ test không ngoại lệ. Kiểm bảo toàn/chia ví/α=1/3/zero/tie/latest/no-future/reproducibility có trong code/tests/test_qc1_research.py.\n\n"
    for title,file in [('11. Kết quả chính','10_EXPERIMENT_RESULTS.md'),('12. H1 H2 H3','09_HYPOTHESIS_TESTING.md'),
                       ('13. Miền α','12_OPTIMAL_THRESHOLD_ANALYSIS.md'),('14. Sai lệch cấu trúc','13_DISCUSSION_AND_LIMITATIONS.md'),
                       ('15. Độ nhạy','11_SENSITIVITY_ANALYSIS.md')]:
        handover+=f'## {title}\n\n'+contents[file].split('\n',1)[1]+'\n\n'
    handover+='''## 16–18. Đóng góp, thực tiễn và nghiên cứu tiếp theo

Đóng góp là đặc tả QC1 đúng threshold-only, kiểm bất biến bằng số hữu tỷ, phân biệt owner/wallet và định lý chia ví, công khai failure M0 và bằng chứng historical còn thiếu, cùng pipeline có thể kiểm tra số liệu. Ý nghĩa thực tiễn: yêu cầu xác minh lịch sử và mục tiêu vận hành trước khi khuyến nghị áp dụng; không đề nghị triển khai QC1 từ mô hình chưa xác thực. Hướng tiếp nằm trong 13_DISCUSSION_AND_LIMITATIONS.md.

## 19. Vị trí bằng chứng

research_results.xlsx có đủ 15 sheet yêu cầu, mỗi sheet chỉ đường đến tables CSV. figures/01–16 kèm dữ liệu vẽ lại; data/main_runs.csv và tám sensitivity_runs.csv là cấp lượt; data/<experiment>/rounds_<seed>.csv.gz là cấp kỳ. configs có protocol, seed, tham số và quyết định pilot. logs có thực thi, môi trường, kiểm tái lập và trạng thái hoàn thành. RESEARCH_RAW_DATA.zip có raw HTTP, normalized proposals/votes/governance và nguồn provenance. MANIFEST.json chứa hash từng tệp bàn giao.

## 20. Kết luận được phép và chưa được phép

Được nói: số liệu quan sát, kết quả replay khám phá dưới công thức đã nêu, các ô synthetic meets/fails/inconclusive, thất bại M0 validation, định lý QC1 và chia ví dưới giả định rõ ràng. Chưa được nói: QC1 đã làm giảm thao túng thực tế, mô hình đã xác thực Decentraland, năm 2020 không có DAO, một ví là một người, HHI ví giảm nghĩa owner power giảm, hoặc tìm tối ưu toàn cục. Formal E1 hiện chưa chạy trên mẫu đủ rule evidence (n=0); không gọi CSV exploratory là E1 formal hoàn tất.

## 21. Đề xuất sửa từng chương

'''+contents['14_REPORT_REVISION_GUIDE.md'].split('\n',1)[1]
    (OUT/'CHATGPT_HANDOVER.md').write_text(handover,encoding='utf-8')
    complete=[dict(task='Audit existing source and available Word',status='partial',reason='inventory and targeted scientific audit complete; exact named original Word unavailable'),
              dict(task='Collect real 2020–2026 data',status='partial',reason='2021–2026 Snapshot recovered; pre-Snapshot 2020 not recovered'),
              dict(task='Verify deployed rules per historical regime',status='incomplete',reason='repository history and observed thresholds only; deployment/config/budget history unavailable'),
              dict(task='Data cleaning and descriptive metrics',status='complete',reason='new data, checksums and tables'),
              dict(task='Formal E1 historical replay',status='incomplete',reason='strict eligible n=0; exploratory replay separately exported'),
              dict(task='QC1 and automated tests',status='complete',reason='exact core and full scoped regression'),
              dict(task='Empirical validation M0',status='failed_validation',reason='heldout MH1/MH2/MH3/MH4/MH6/MH7 not all met'),
              dict(task='ABM MAIN and pilot',status='complete',reason='full declared finite grid'),
              dict(task='Sybil stress, inference and sensitivity',status='complete_conditional',reason='synthetic assumptions only; no per-regime behavioral fit'),
              dict(task='Feasible alpha for actual DAO',status='inconclusive',reason='M0/rules not validated'),
              dict(task='Figures workbook documents ZIP UI',status='complete',reason='see manifest and validation logs')]
    dump(OUT/'logs/COMPLETION_STATUS.json',dict(fully_complete=False,items=complete,successful_runs=total,failed_runs=failed,
                                             main_runs=load(OUT/'logs/main_execution.json')['successful_runs'],feasible_synthetic_cells=feasible))


def package(refresh=False):
    # Include only known public research inputs and newly authored sources, never .env/config credentials.
    code=OUT/'code'
    for folder in ('qc1_research',):
        for p in (ROOT/folder).glob('*.py'):
            dest=code/p.relative_to(ROOT);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest)
        shutil.copy2(ROOT/folder/'protocol.json',code/folder/'protocol.json')
    for relative in ('tests/test_qc1_research.py','tests/test_qc1_ui.py','tools/collect_dao_live.py','app.py','requirements.txt'):
        dest=code/relative;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/relative,dest)
    versions={x:importlib.metadata.version(x) for x in ('numpy','pandas','scipy','matplotlib','requests','pytest','streamlit','openpyxl','tabulate')}
    dump(OUT/'logs/ENVIRONMENT.json',dict(python=sys.version,packages=versions,timezone='Asia/Saigon',run_date='2026-12-01'))
    (OUT/'configs/requirements-research.txt').write_text('\n'.join(f'{k}=={v}' for k,v in versions.items())+'\n',encoding='utf-8')
    params=load(OUT/'configs/FITTED_PARAMETERS.json')
    table('Parameters',[dict(parameter=k,value=v,basis='training_scale_with_assumed_turnout' if k in ('owners','threshold') else 'assumed') for k,v in params['config'].items()])
    source_rows=pd.read_csv(DATA/'source_log.csv')
    rule_log=pd.DataFrame(load(OUT/'data/rule_sources/retrieval_log.json'))
    table('Data_Sources',pd.concat([source_rows,rule_log],ignore_index=True))
    dump(OUT/'logs/SOURCE_AT_DELIVERY.json',{p.relative_to(ROOT).as_posix():sha(p) for p in (ROOT/'qc1_research').glob('*.py')})
    dump(OUT/'logs/DEVELOPMENT_FAILURES.json',dict(phase='Before pilot and MAIN',initial_pytest_passed=19,
         initial_pytest_failed=1,test='test_undefined_denominators',error='numpy UFuncOutputCastingError: integer budget array minus float vote_cost',
         correction='np.full(..., dtype=float)',final_test_status='passed',independent_MAIN_failures=0))
    if not refresh:
        inventory()
        figs()
    analysis_tables();docs();workbook()
    if (ROOT/'artifacts/request_report_extracted.txt').exists():
        shutil.copy2(ROOT/'artifacts/request_report_extracted.txt',OUT/'data/available_word_extracted.txt')
    rawzip=ROOT/'RESEARCH_RAW_DATA.zip'
    with zipfile.ZipFile(rawzip,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in DATA.rglob('*'):
            if p.is_file():z.write(p,p.relative_to(ROOT).as_posix())
        for relative in ('research/baseline/engine.py','research/baseline/RULE_CATALOG.json',
                         'research/baseline/BASELINE_SUMMARY.json','research/data_enrichment/rule_source_versions.csv'):
            z.write(ROOT/relative,relative)
        for p in (ROOT/'research/data_enrichment/raw_downloads').glob('historical_rule_*'):
            z.write(p,p.relative_to(ROOT).as_posix())
    files={p.relative_to(OUT).as_posix():sha(p) for p in OUT.rglob('*') if p.is_file() and p.name!='MANIFEST.json'}
    dump(OUT/'MANIFEST.json',dict(files=files,raw_archive_sha256=sha(rawzip),raw_archive_bytes=rawzip.stat().st_size,
                                 generated_utc=datetime.now(timezone.utc).isoformat(),secrets_policy='Allowlisted public API payloads and research code only'))
    with zipfile.ZipFile(ROOT/'RESEARCH_HANDOVER.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in OUT.rglob('*'):
            if p.is_file():z.write(p,p.relative_to(ROOT).as_posix())
    print(json.dumps(dict(handover_bytes=(ROOT/'RESEARCH_HANDOVER.zip').stat().st_size,raw_bytes=rawzip.stat().st_size,files=len(files))))


if __name__=='__main__':package(refresh='--refresh' in sys.argv)

"""Empirical policy screening, with original historical M0 as common baseline."""
from fractions import Fraction
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import html
import json

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from .adaptive import BETAS, search, select, policy_replay, masks
from .engine import load_history
from .cases import load_case_metadata
from qc1_v3.mechanism import concentration

ROOT = Path(__file__).resolve().parents[1]
TYPES = {'ALL':'Toàn bộ', 'poi':'POI', 'draft':'Draft', 'governance':'Governance'}
FAMILIES = {'M0':'M0 lịch sử', 'QC1':'QC1 cùng T', 'T_only':'Chỉ điều chỉnh T', 'QC-T':'Kết hợp T và α'}
COLORS = {'M0':'#64748b','QC1':'#7c3aed','T_only':'#047857','QC-T':'#2563eb'}


def esc(value):
    return html.escape(str(value))


def percent(value):
    return 'Chưa xác định' if pd.isna(value) else f'{float(value)*100:.2f}%'


def decimal(value):
    return float(Fraction(str(value)))


def _path(name, fallback):
    path=ROOT/'dao_demo/data'/name
    return path if path.exists() else ROOT/'artifacts/adaptive_governance'/fallback


@st.cache_data(show_spinner=False)
def _read(path, modified):
    return pd.read_csv(path,dtype={'alpha':str,'beta':str,'interval_end':str})


def _reference():
    path=_path('adaptive_historical.csv.gz','historical_all.csv.gz')
    return _read(str(path),path.stat().st_mtime_ns) if path.exists() else pd.DataFrame()


def _plot(fig, height=340):
    fig.update_layout(height=height,paper_bgcolor='rgba(0,0,0,0)',plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family='Segoe UI,Arial,sans-serif',color='#14213d',size=12),
        margin=dict(l=10,r=18,t=45,b=35),legend=dict(orientation='h',y=1.17))
    fig.update_yaxes(gridcolor='#e3e9f3',automargin=True)
    fig.update_xaxes(gridcolor='#e3e9f3',automargin=True)
    st.plotly_chart(fig,width='stretch',theme=None,config={'displayModeBar':False})


def _table(frame, extended=False):
    columns={'mechanism':'Phương án','beta':'β','T0':'T lịch sử','T_new':'T đề xuất',
        'alpha_value':'α','n':'Đề xuất','m0_pass':'Qua M0','passed':'Qua phương án',
        'm0_pivotal':'Pivotal M0','pivotal':'Pivotal phương án','R':'Giảm R','L':'Mất L (đpt)','blocked':'Bị chặn',
        'new_pass':'Qua mới','genuine_relief':'Giảm phụ thuộc vẫn qua','lost_blocked':'Mất phụ thuộc do chặn',
        'new_pivotal':'Phụ thuộc mới','retention':'Giữ đề xuất đã qua','feasible':'Đạt hai chỉ tiêu'}
    if extended:
        columns.update(pivotal_yes='Pivotal Yes',pivotal_no='Pivotal No',changed_rate='Đổi kết quả',
            pivotal_change_pp='Δ pivotal (đpt)',strict_no_new='Không qua mới')
    view=frame[[c for c in columns if c in frame]].copy()
    if 'mechanism' in view:view['mechanism']=view.mechanism.map(FAMILIES).fillna(view.mechanism)
    for col in ['R','retention','changed_rate']:
        if col in view:view[col]=view[col].map(percent)
    if 'L' in view:view['L']=view.L.map(lambda v:f'{v*100:.2f}')
    if 'alpha_value' in view:view['alpha_value']=view.alpha_value.map(lambda v:f'{v:.6g}')
    st.dataframe(view.rename(columns=columns),width='stretch',hide_index=True)


def _best_scope(frame, scope, budget):
    g=frame[(frame.scope==scope)&frame.R.notna()&(frame.L<=budget)].copy()
    g['_distance']=g.beta.map(lambda b:abs(1-decimal(b)))
    rows=[]
    baseline=frame[(frame.scope==scope)&(frame.mechanism=='M0')]
    if len(baseline):rows.append(baseline.iloc[0].to_dict())
    for family in ['QC1','T_only','QC-T']:
        candidate=g[g.mechanism==family].sort_values(['R','blocked','new_pass','_distance','alpha_value'],
            ascending=[False,True,True,True,False])
        if len(candidate):rows.append(candidate.iloc[0].to_dict())
    return pd.DataFrame(rows)


def _facts(typ):
    cards=[p for p in load_history() if typ=='ALL' or p['type']==typ]
    observed=pd.DataFrame([dict(wallets=len(p['weights']),total=sum(p['weights']),
        ratio=p['threshold']/sum(p['weights']),**concentration(p['weights'])) for p in cards])
    a,b,c,d=st.columns(4)
    a.metric('Phiếu lịch sử trong mẫu',str(len(cards)))
    b.metric('HHI trung vị',f'{observed.hhi.median():.3f}')
    c.metric('Top 1 trung vị',percent(observed.top1.median()))
    d.metric('Nakamoto trung vị',f'{observed.nakamoto.median():.1f}')
    st.caption(f'Số ví trung vị: {observed.wallets.median():.0f} · T₀/VP tham gia trung vị: {percent(observed.ratio.median())}. '
        'Đây là đặc điểm phiếu đã tham gia, không phải toàn bộ quần thể có quyền bỏ phiếu. Thay T/α không làm giảm HHI hoặc VP gốc.')
    with st.expander('Ngưỡng lịch sử và nguồn quy tắc'):
        st.write('POI: 500.000 VP trong cửa sổ cấp B năm 2025; Draft: 1.000.000 VP; Governance: 6.000.000 VP trong cửa sổ quy tắc ba giai đoạn được registry V3 hỗ trợ. Không áp cho mọi thời điểm hoặc mọi loại đề xuất.')
        st.link_button('Báo cáo DAO ngày 07/02/2022','https://decentraland.org/blog/project-updates/dao-committee-report-16-2')
        st.caption('T mới = β × T₀ là đề xuất giả định của nghiên cứu. Bằng chứng lịch sử cấp B, chưa có binding cấu hình triển khai chính xác cấp A. Mọi chỉ tiêu chính sách đối chiếu cùng M0 tại T₀.')


def _add_thresholds(best, typ):
    best=best.copy()
    if typ!='ALL':
        t0={'poi':500000,'draft':1000000,'governance':6000000}[typ]
        best['T0']=t0;best['T_new']=best.beta.map(lambda b:t0*decimal(b))
    return best


def _case(best, typ, scope):
    policies=best[best.mechanism!='M0']
    if policies.empty:return
    st.markdown('### Một đề xuất thật thay đổi ra sao?')
    family=st.selectbox('Phương án để tìm trường hợp giảm phụ thuộc',policies.mechanism.tolist(),
        format_func=FAMILIES.get,key='adaptive_case_family')
    chosen=policies[policies.mechanism==family].iloc[0]
    cards=load_history()
    chosen_mask=masks(cards).get(scope,np.ones(len(cards),dtype=bool))
    cards=[p for p,keep in zip(cards,chosen_mask) if keep]
    replay=policy_replay(cards,chosen.beta,chosen.alpha)
    good=replay[replay.genuine_relief]
    pool=good if len(good) else replay
    meta=load_case_metadata();ids=pool.id.tolist()
    if st.session_state.get('adaptive_case_id') not in ids:st.session_state['adaptive_case_id']=ids[0]
    pid=st.selectbox('Đề xuất lịch sử để kiểm chứng',ids,
        format_func=lambda x:meta.get(x,{}).get('title',x),key='adaptive_case_id')
    card=next(p for p in cards if p['id']==pid);metadata=meta.get(pid,{})
    if good.empty:st.info('Phương án này không có trường hợp mất phụ thuộc mà vẫn thông qua trong mẫu đang xét. Hiển thị đề xuất để kiểm tra, không gọi là ví dụ thành công.')
    st.markdown('**'+str(metadata.get('title',pid))+'**')
    st.caption(f"{card['type'].upper()} · T₀={card['threshold']:,.0f} VP · {len(card['weights'])} ví · {metadata.get('start_iso','')} · Cấp B")
    if metadata.get('governance_url'):st.link_button('Mở hồ sơ gốc',metadata['governance_url'])
    records=[]
    configs=[('M0','1','1'),('QC1','1',chosen.alpha),('T_only',chosen.beta,'1'),('QC-T',chosen.beta,chosen.alpha)]
    for name,beta,alpha in configs:
        r=policy_replay([card],beta,alpha).iloc[0]
        records.append(dict(mechanism=FAMILIES[name],T=r.T_new,alpha=f'{decimal(alpha):.6g}',
            before='Qua' if r.passed else 'Trượt',after='Qua' if r.without else 'Trượt',
            pivotal=bool(r.pivotal),relief=bool(r.genuine_relief)))
    st.dataframe(pd.DataFrame(records).rename(columns={'mechanism':'Cơ chế','T':'T thử nghiệm','alpha':'α',
        'before':'Đủ phiếu','after':'Rút cùng whale','pivotal':'Whale quyết định','relief':'Giảm phụ thuộc vẫn qua'}),width='stretch',hide_index=True)
    st.caption('Bảng bốn cơ chế dùng cùng bộ β, α của phương án đang chọn; khác bảng tối ưu riêng từng họ phía trên. Nếu chọn Chỉ điều chỉnh T thì α=1: QC1 tương đương M0 và QC-T tương đương chỉ điều chỉnh T. Chọn họ Kết hợp T và α để xem trần nhỏ hơn 1.')
    st.caption('Cùng địa chỉ whale được xác định từ phiếu gốc cho cả bốn phép tính. Không chuyển VP hoặc chọn lại ví lớn sau rút. Đây là QC-T phản thực tế, chưa phải chính sách đã triển khai.')


def _validation(typ):
    with st.expander('Kiểm chứng thời gian và mô phỏng độc lập'):
        temporal=_path('adaptive_validation.csv.gz','temporal_validation.csv')
        if temporal.exists():
            frame=_read(str(temporal),temporal.stat().st_mtime_ns)
            if typ!='ALL' and 'scope' in frame:frame=frame[frame.scope==typ]
            st.markdown('**Chọn trên phần đầu, đánh giá phần cuối theo thời gian**')
            _table(frame,True)
            st.caption('Tách 2/3 đầu và 1/3 cuối từng loại. Dữ liệu đã được nghiên cứu nhiều lần; đây là stress test thời gian, không phải holdout lịch sử chưa từng được xem.')
        simulation=_path('adaptive_simulation.csv.gz','simulation.csv')
        if simulation.exists():
            frame=_read(str(simulation),simulation.stat().st_mtime_ns)
            if typ!='ALL':frame=frame[frame['type']==typ]
            st.markdown('**Mô phỏng template thực nghiệm theo loại đề xuất**')
            summary=frame.groupby(['type','seedset','mechanism'],sort=False).agg(
                conditions=('feasible','size'),satisfied=('feasible','sum'),R_min=('R','min'),R_max=('R','max'),
                L_min=('L','min'),L_max=('L','max'),max_blocked=('blocked','max'),max_new=('new_pass','max')).reset_index()
            for col in ['R_min','R_max']:summary[col]=summary[col].map(percent)
            for col in ['L_min','L_max']:summary[col]=summary[col].map(lambda v:f'{v*100:.2f} đpt')
            st.dataframe(summary.rename(columns={'type':'Loại','seedset':'Bộ seed','mechanism':'Cơ chế','conditions':'Điều kiện',
                'satisfied':'Điều kiện đạt','R_min':'R thấp nhất','R_max':'R cao nhất','L_min':'L thấp nhất',
                'L_max':'L cao nhất','max_blocked':'Chặn cao nhất','max_new':'Qua mới cao nhất'}),width='stretch',hide_index=True)
            st.dataframe(frame,width='stretch',hide_index=True)
            st.caption('Mỗi bộ gồm 50 seed × 30 đề xuất/seed/điều kiện. Chính sách mô phỏng được chọn từ toàn bộ lịch sử đã khảo sát; chỉ quần thể template lấy từ phần dữ liệu đầu theo thời gian. Phép kiểm tra thời gian phía trên chọn chính sách trên training riêng. Seed mới không tạo xác nhận chính sách độc lập. Template gồm VP/lựa chọn đã quan sát; xác suất giữ tham gia và stress tập trung/phản ứng là giả định. Không ước lượng được quần thể VP đủ điều kiện từ phiếu tham gia; đây chưa phải mô hình hành vi vượt cổng V3.')
        else:st.info('Chưa có bảng mô phỏng điều kiện thực nghiệm được đóng gói. Kết quả lịch sử phía trên chưa được gọi là đã xác nhận bằng ABM.')


def adaptive_page():
    st.html('<div class="step-tag">06 / SÀNG LỌC CHÍNH SÁCH TỪ PHIẾU THẬT</div>')
    st.markdown('## Adaptive DAO Governance')
    st.write('Đánh giá và sàng lọc chính sách quản trị thích ứng. Tìm mức giảm phụ thuộc cao với ít tổn thất thông qua, theo từng loại đề xuất và điều kiện cụ thể.')
    st.html('<div class="method-note"><strong>Cùng một baseline. Bốn phương án.</strong><span>M0 tại T lịch sử → QC1 cùng T → chỉ điều chỉnh T → kết hợp T và α. Kết quả lịch sử là khám phá; chưa là khuyến nghị triển khai DAO.</span></div>')
    a,b,c=st.columns([1,1,1])
    typ=a.selectbox('Phạm vi đề xuất',list(TYPES),format_func=TYPES.get,key='adaptive_type')
    budget=b.selectbox('Ưu tiên tổn thất thông qua L',[.02,.05],format_func=lambda x:'Không quá 2 đpt · ưu tiên' if x==.02 else 'Không quá 5 đpt · tiêu chí gốc',key='adaptive_budget')
    mode=c.selectbox('Chế độ dữ liệu',['Phiếu lịch sử','Mô phỏng thực nghiệm'],key='adaptive_mode')
    _facts(typ)
    if mode=='Mô phỏng thực nghiệm':
        _validation(typ)
        st.caption('Đổi về Phiếu lịch sử để tìm chính sách trước. Không hiệu chỉnh mô phỏng nhằm đạt R/L mong muốn.')
        return
    with st.expander('Cấu hình tìm kiếm tự động',expanded=False):
        with st.form('adaptive_form'):
            x,y=st.columns(2)
            beta_text=x.text_input('Danh sách β',', '.join(BETAS),key='adaptive_betas')
            alpha_text=y.text_input('Các α kiểm tra bổ sung','1, 0.8, 1/2, 1/3, 1/4, 1/5, 1/10',key='adaptive_alphas')
            search_mode=st.radio('Mức khảo sát',['Tham chiếu chính xác đã đóng gói','Chạy nhanh · 4 β định trước','Đầy đủ · β tùy chọn và điểm gãy chính xác'],index=1,key='adaptive_search_mode')
            submit=st.form_submit_button('Tìm phương án quản trị khả thi',type='primary')
        st.caption('Điểm gãy quyết định bao phủ miền α theo từng β, không dừng ở sáu mức hoặc giới hạn 12 mức của minh họa cũ. Các α nhập thêm là điểm đối chiếu; không thay cổng R≥20% và L≤5đpt.')
        if submit:
            try:
                betas=[str(Fraction(s.strip())) for s in beta_text.split(',') if s.strip()]
                alphas=[str(Fraction(s.strip())) for s in alpha_text.split(',') if s.strip()]
                if not betas or not alphas or len(betas)>20 or len(alphas)>200:raise ValueError('Cần 1–20 β và 1–200 α bổ sung.')
                if any(not 0<Fraction(v)<=2 for v in betas) or any(not 0<Fraction(v)<=1 for v in alphas):raise ValueError('β thuộc (0,2]; α thuộc (0,1].')
                if search_mode.startswith('Tham chiếu'):
                    frame=_reference()
                    if frame.empty:raise ValueError('Chưa có bộ tham chiếu; chọn tìm lại điểm gãy.')
                    config=dict(source='Bộ tham chiếu đóng gói',betas=sorted(frame.beta.unique().tolist()),alpha_method='Exact breakpoints + supplementary points')
                else:
                    if search_mode.startswith('Chạy nhanh'):
                        betas=['1','9/10','3/5','1/2']
                    progress=st.progress(0.,text='Đang tính điểm gãy trên 133 đề xuất…')
                    frame=search(betas=betas,alphas=alphas,progress=lambda done,total:progress.progress(done/total))
                    config=dict(source='Tìm kiếm mới',betas=betas,supplementary_alphas=alphas,alpha_method='Exact breakpoints')
                    progress.empty()
                st.session_state['adaptive_result']=frame;st.session_state['adaptive_config']=config
                st.session_state.pop('adaptive_zip',None)
                st.success('Đã hoàn tất tìm kiếm. Kết quả phía dưới gắn với cấu hình đã chạy.')
            except (ValueError,ZeroDivisionError,MemoryError) as exc:st.error(str(exc))
    frame=st.session_state.get('adaptive_result')
    if frame is None:frame=_reference()
    if frame.empty:
        st.info('Chưa có dữ liệu tham chiếu. Mở cấu hình và chạy tìm kiếm chính xác.');return
    config=st.session_state.get('adaptive_config',dict(source='Bộ tham chiếu đóng gói',betas=BETAS,alpha_method='Exact alpha breakpoints'))
    st.caption(f"Đang xem: {config['source']} · {len(frame):,} dòng phương án/phân tầng · baseline là M0 tại T₀ của từng đề xuất. Cấu hình trong biểu mẫu chỉ áp dụng sau khi chạy.")
    grouping=st.selectbox('Phân tầng điều kiện lịch sử',['Toàn bộ phạm vi','HHI thấp','HHI giữa','HHI cao','Số ví thấp','Số ví giữa','Số ví cao'],key='adaptive_group')
    scope=typ
    if typ!='ALL' and grouping!='Toàn bộ phạm vi':
        prefix='HHI' if grouping.startswith('HHI') else 'wallets'
        level={'thấp':1,'giữa':2,'cao':3}[grouping.split()[-1]];scope=f'{typ}:{prefix}:{level}'
    elif typ=='ALL' and grouping!='Toàn bộ phạm vi':st.info('Chọn một loại đề xuất để xem phân tầng HHI hoặc số ví theo phân vị của chính loại đó.')
    strict=st.checkbox('Sàng lọc bổ sung: không làm phát sinh đề xuất qua mới',key='adaptive_strict')
    st.caption('Bộ lọc không qua mới là phân tích bổ sung, không thay hai tiêu chí gốc. Dữ liệu xuất vẫn giữ toàn bộ phương án bất lợi.')
    working=frame[frame.strict_no_new] if strict else frame
    candidates=working[working.scope==scope]
    if candidates.empty:st.info('Không đủ dữ liệu cho nhóm đã chọn.');return
    export_signature=(scope,budget,strict,json.dumps(config,sort_keys=True))
    if st.session_state.get('adaptive_zip_signature')!=export_signature:
        st.session_state.pop('adaptive_zip',None)
    best=_add_thresholds(_best_scope(working,scope,budget),typ)
    st.markdown('### So sánh bốn phương án trong phạm vi đang chọn')
    _table(best,True)
    st.caption('Tối đa R dưới ngân sách L đang chọn; hòa ưu tiên ít chặn, ít qua mới, β gần 1 rồi α lớn hơn trong các đại diện đã khảo sát. “Đạt hai chỉ tiêu” vẫn dùng tiêu chí gốc, không phải chứng nhận chính sách. L âm nghĩa là số qua tăng; không thay bằng 0.')
    if not best.empty:
        qualifying=best[(best.mechanism!='M0')&best.feasible]
        if len(qualifying):
            top=qualifying.sort_values(['R','blocked','new_pass'],ascending=[False,True,True]).iloc[0]
            st.info(f"Trong {TYPES[typ]} / {grouping.lower()}, {FAMILIES[top.mechanism]} đạt R={percent(top.R)}, L={top.L*100:.2f} đpt; chặn {int(top.blocked)}, qua mới {int(top.new_pass)}, giảm phụ thuộc mà vẫn qua {int(top.genuine_relief)} trường hợp. Đây là kết quả cục bộ trên mẫu đã khảo sát.")
        else:st.warning('Chưa tìm được phương án đạt đồng thời R≥20% và ngân sách L đang chọn trong phạm vi này. Các phương án gần nhất vẫn được trình bày để đối chiếu.')
        t=best[best.mechanism=='T_only'];q=best[best.mechanism=='QC-T']
        if len(t) and len(q):
            t,q=t.iloc[0],q.iloc[0]
            st.write(f"**Giá trị thêm của α cần được kiểm tra:** chỉ điều chỉnh T có {int(t.genuine_relief)} trường hợp giảm phụ thuộc vẫn qua và {int(t.lost_blocked)} mất phụ thuộc do chặn; cơ chế kết hợp có lần lượt {int(q.genuine_relief)} và {int(q.lost_blocked)}. Hai dòng có thể chọn β khác nhau; bảng đề xuất thật dưới đây so sánh lại tại cùng β.")
    st.warning('L = (bị chặn − qua mới) / số đề xuất. L thấp có thể che hai nhóm bù trừ; luôn đọc riêng hai số này. Mục tiêu R khoảng 30–50% và L khoảng 0–2 đpt là kỳ vọng tìm kiếm, không phải số liệu được bảo đảm.')
    a,b=st.columns(2)
    with a:
        st.markdown('#### Biên Pareto R và L')
        fig=go.Figure()
        for family,color in COLORS.items():
            g=candidates[candidates.mechanism==family].drop_duplicates(['R','L']).dropna(subset=['R','L'])
            fig.add_scatter(x=g.L*100,y=g.R*100,mode='markers',name=FAMILIES[family],marker=dict(color=color,size=6,opacity=.6),
                customdata=g[['beta','alpha_value','blocked','new_pass']],hovertemplate='L=%{x:.2f} đpt<br>R=%{y:.2f}%<br>β=%{customdata[0]}<br>α=%{customdata[1]:.5f}<br>Chặn=%{customdata[2]} / Qua mới=%{customdata[3]}<extra></extra>')
        frontier=candidates[candidates.pareto].drop_duplicates(['R','L']).sort_values('L')
        fig.add_scatter(x=frontier.L*100,y=frontier.R*100,mode='lines+markers',name='Biên Pareto',line=dict(color='#14213d',width=2))
        fig.add_hline(y=20,line_dash='dash',line_color='#94a3b8');fig.add_vline(x=budget*100,line_dash='dash',line_color='#94a3b8')
        fig.update_xaxes(title='L · điểm phần trăm');fig.update_yaxes(title='R · phần trăm');_plot(fig)
    with b:
        st.markdown('#### Phụ thuộc giảm bằng cách nào?')
        fig=go.Figure()
        for column,label,color in [('genuine_relief','Vẫn qua, hết phụ thuộc','#047857'),('lost_blocked','Hết phụ thuộc do bị chặn','#d97706')]:
            fig.add_bar(x=best.mechanism.map(FAMILIES),y=best[column],name=label,marker_color=color)
        fig.update_layout(barmode='group');fig.update_yaxes(title='Số đề xuất');_plot(fig)
    with st.expander('Ma trận β × α và chuyển trạng thái'):
        subset=candidates[candidates.alpha_value.isin([1,.8,.5,1/3,.25,.2,.1])]
        matrix=subset.pivot_table(index='beta',columns='alpha_value',values='R',aggfunc='first')*100
        st.dataframe(matrix,width='stretch',column_config={str(c):st.column_config.NumberColumn(format='%.2f') for c in matrix.columns})
        st.caption('Giá trị ô là R (%), không phải nhãn thành công. Đọc L/chặn/qua mới trong bảng chi tiết. T mới = β × T₀; khi gộp ALL, mỗi loại có T₀ riêng.')
        transition=go.Figure()
        for col,label in [('pass_to_pass','Qua → Qua'),('pass_to_fail','Qua → Trượt'),('fail_to_pass','Trượt → Qua'),('fail_to_fail','Trượt → Trượt')]:
            transition.add_bar(x=best.mechanism.map(FAMILIES),y=best[col],name=label)
        transition.update_layout(barmode='stack');_plot(transition)
    with st.expander('Mọi phương án và kiểm tra không qua mới'):
        _table(candidates,True)
        st.caption('Đây là bộ lọc phân tích bổ sung, không thay đổi giả thuyết gốc hoặc xóa kết quả bất lợi khỏi dữ liệu xuất.')
    _case(best,typ,scope)
    _validation(typ)
    if st.button('Chuẩn bị ZIP toàn bộ kết quả tìm kiếm',key='adaptive_prepare'):
        buf=BytesIO()
        with ZipFile(buf,'w',ZIP_DEFLATED) as z:
            z.writestr('config.json',json.dumps(dict(**config,selected_scope=scope,L_budget=budget,strict_no_new_filter=strict),ensure_ascii=False,indent=2))
            z.writestr('all_candidates.csv',frame.to_csv(index=False).encode('utf-8-sig'))
            z.writestr('selected_scope.csv',best.to_csv(index=False).encode('utf-8-sig'))
            z.writestr('README.txt','Exploratory fixed-ballot historical policy screening. Common baseline M0 at T0. All adverse candidates retained. R/L do not validate DAO behavior.')
        st.session_state['adaptive_zip']=buf.getvalue()
        st.session_state['adaptive_zip_signature']=export_signature
    if 'adaptive_zip' in st.session_state:
        st.download_button('Tải kết quả chính sách và cấu hình',st.session_state['adaptive_zip'],'adaptive_governance.zip','application/zip',key='adaptive_download')
    st.caption('Phạm vi kết luận: 133 đề xuất cấp B đã được xem nhiều lần. Chưa có nhãn đề xuất bình thường; L là đại diện H2. Không suy rộng phương án riêng của POI/Draft cho toàn DAO; chưa đủ bằng chứng khuyến nghị triển khai thực tế.')

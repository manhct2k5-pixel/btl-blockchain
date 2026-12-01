"""Interactive V3 evidence viewer and exact QC1 counterfactual workbench."""
from __future__ import annotations

from fractions import Fraction
import json
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st

from .common import OUT
from .mechanism import ALPHAS, critical, decide, evaluate, whale_index


@st.cache_data(show_spinner=False)
def _load_csv(path_str: str) -> pd.DataFrame:
    return pd.read_csv(path_str)


def _parse_vp_list(text: str) -> list[int]:
    items = [part.strip().replace(',', '').replace('_', '') for part in text.replace('\n', ',').split(',')]
    values = [int(float(x)) for x in items if x]
    if any(v < 0 for v in values):
        raise ValueError('VP không được âm')
    return values


def _render_kpi_strip(summary_df: pd.DataFrame, alpha: str) -> None:
    row = summary_df[summary_df['alpha'] == alpha]
    if row.empty:
        return
    r = row.iloc[0]
    m0 = summary_df[summary_df['alpha'] == '1'].iloc[0]
    cols = st.columns(5)
    cols[0].metric(
        'Thông qua (mẫu B)',
        f"{int(r['passed'])}/{int(r['proposals'])} ({r['pass_rate']:.1%})",
        f"{(r['pass_rate'] - m0['pass_rate']) * 100:+.2f} đpt vs M0",
    )
    cols[1].metric(
        'Ví lớn quyết định',
        f"{int(r['pivotal'])}/{int(r['proposals'])} ({r['whale_pivotal_rate']:.1%})",
        f"{int(r['pivotal'] - m0['pivotal']):+d} đề xuất (R={r['relative_reduction']:.0%})",
    )
    cols[2].metric('Phát sinh phụ thuộc mới', f"{int(r['new_pivotal'])}")
    cols[3].metric('Mất phụ thuộc (bị chặn)', f"{int(r['pivotal_lost_blocked'])}")
    cols[4].metric('Đề xuất từng đạt bị chặn', f"{int(r['blocked'])}")


def _render_history_tab(summary_df: pd.DataFrame, alpha: str) -> None:
    order = list(ALPHAS)
    ordered = summary_df.copy()
    ordered['alpha'] = pd.Categorical(ordered['alpha'], categories=order, ordered=True)
    ordered = ordered.sort_values('alpha')

    col_l, col_r = st.columns(2)
    with col_l:
        fig = make_subplots(specs=[[{'secondary_y': True}]])
        fig.add_bar(
            x=ordered['alpha'],
            y=ordered['pass_rate'] * 100,
            name='Tỷ lệ thông qua (%)',
            marker_color='#2e8b7d',
            secondary_y=False,
        )
        fig.add_scatter(
            x=ordered['alpha'],
            y=ordered['whale_pivotal_rate'] * 100,
            mode='lines+markers',
            name='Tỷ lệ ví lớn quyết định (%)',
            line=dict(color='#d9822b', width=3),
            secondary_y=True,
        )
        fig.update_layout(
            title='Hiệu ứng QC1 qua 6 mức α (133 đề xuất cấp B)',
            height=340,
            margin=dict(t=45, b=30),
        )
        fig.update_yaxes(title_text='Thông qua (%)', range=[0, 100], secondary_y=False)
        fig.update_yaxes(title_text='Ví lớn quyết định (%)', range=[0, 30], secondary_y=True)
        st.plotly_chart(fig, width='stretch')

    with col_r:
        fig2 = go.Figure()
        fig2.add_bar(x=ordered['alpha'], y=ordered['new_pivotal'], name='Phụ thuộc mới', marker_color='#c95b5b')
        fig2.add_bar(x=ordered['alpha'], y=ordered['pivotal_lost_blocked'], name='Mất phụ thuộc do bị chặn', marker_color='#d99b43')
        fig2.add_bar(x=ordered['alpha'], y=ordered['blocked'], name='Tổng đề xuất bị chặn', marker_color='#567d8c')
        fig2.update_layout(
            barmode='group',
            title='Phân rã tác dụng ngược và chi phí chặn đề xuất',
            yaxis_title='Số đề xuất',
            height=340,
            margin=dict(t=45, b=30),
        )
        st.plotly_chart(fig2, width='stretch')

    st.dataframe(summary_df[summary_df['alpha'] == alpha], width='stretch', hide_index=True)
    st.markdown('Tỷ lệ thông qua lịch sử là chỉ tiêu đại diện; chưa xác minh nhãn đề xuất bình thường cho H2.')

    replay = _load_csv(str(OUT / 'HISTORICAL_REPLAY_V3.csv'))
    types = ['Tất cả'] + sorted(replay['type'].unique())
    typ = st.selectbox('Loại đề xuất', types, key='v3_type')
    subset = replay[replay['alpha'] == alpha]
    if typ != 'Tất cả':
        subset = subset[subset['type'] == typ]
    st.dataframe(subset, width='stretch', hide_index=True)
    st.download_button(
        'Tải kết quả lịch sử CSV',
        subset.to_csv(index=False).encode('utf-8-sig'),
        'historical_v3.csv',
        'text/csv',
    )

    subgroups_path = OUT / 'REPLAY_SUBGROUPS.csv'
    if subgroups_path.exists():
        with st.expander('Phân tích theo phân nhóm (năm & loại đề xuất)'):
            sg = _load_csv(str(subgroups_path))
            st.dataframe(sg[sg['alpha'] == alpha], width='stretch', hide_index=True)

    regions = _load_csv(str(OUT / 'CONTINUOUS_ALPHA_REGIONS.csv'))
    st.write('Các khoảng khả thi trên chỉ tiêu đại diện, khảo sát nghiệm chính xác:')
    st.dataframe(regions[regions['historical_proxy_feasible']], width='stretch', hide_index=True)


def _render_sandbox_tab() -> None:
    st.subheader('Máy tính tác dụng ngược QC1 (Số học phân số chính xác)')
    st.caption('Minh họa Chương 3 (Bảng 5): kiểm tra trực tiếp trường hợp giảm α tạo ra sự phụ thuộc mới vào ví lớn hoặc chặn đề xuất.')

    presets = {
        'Ví dụ Bảng 5 (T=100k · phụ thuộc mới tại 1/3)': ('100000', '90000, 80000, 30000, 10000', '0', '1/3'),
        'Ví lớn sát ngưỡng (T=100k · chặn quá chặt ở 10%)': ('100000', '100000, 20000', '0', '1/10'),
        'Đa số sát nút (T=100k · bảo toàn Yes > No)': ('100000', '100000, 40000', '80000, 40000', '1/2'),
    }
    preset_choice = st.radio('Chọn tình huống mẫu', list(presets), horizontal=True, key='v3_sandbox_preset')
    def_t, def_yes, def_no, def_a = presets[preset_choice]

    c1, c2, c3, c4 = st.columns([1.2, 2, 1.5, 1])
    thresh_text = c1.text_input('Ngưỡng T (VP)', value=def_t, key=f'sb_t_{preset_choice}')
    yes_text = c2.text_input('Danh sách VP phiếu Thuận (cách nhau dấu phẩy)', value=def_yes, key=f'sb_y_{preset_choice}')
    no_text = c3.text_input('Danh sách VP phiếu Chống', value=def_no, key=f'sb_n_{preset_choice}')
    alpha_choice = c4.radio('Mức α kiểm tra', list(ALPHAS), index=list(ALPHAS).index(def_a), horizontal=True, key=f'sb_a_{preset_choice}')

    try:
        t_val = int(float(thresh_text.replace(',', '').strip()))
        yes_list = _parse_vp_list(yes_text)
        no_list = _parse_vp_list(no_text)
        if t_val < 0 or (not yes_list and not no_list):
            st.error('Vui lòng nhập ngưỡng T ≥ 0 và ít nhất 1 phiếu hợp lệ.')
            return
    except ValueError as exc:
        st.error(f'Dữ liệu đầu vào không hợp lệ: {exc}')
        return

    weights = yes_list + no_list
    choices = [1] * len(yes_list) + [0] * len(no_list)
    res_m0 = evaluate(weights, choices, t_val, '1')
    res_qc1 = evaluate(weights, choices, t_val, alpha_choice)
    a_full = critical(weights, choices, t_val)
    j = whale_index(weights, 0.1)
    a_no_whale = None
    if j is not None:
        a_no_whale = critical([v for i, v in enumerate(weights) if i != j], [z for i, z in enumerate(choices) if i != j], t_val)

    m1, m2, m3, m4 = st.columns(4)
    m1.metric('Tổng Thuận / Ngưỡng T', f"{int(res_qc1['yes']):,} / {t_val:,}", f"Chống: {int(res_qc1['no']):,}")
    m2.metric('VP tính ngưỡng C(α)', f"{float(res_qc1['effective_yes']):,.2f}", f"M0: {float(res_m0['effective_yes']):,.0f}")
    m3.metric('Kết quả QC1', 'Thông qua' if res_qc1['passed'] else 'Không đạt', 'M0: Thông qua' if res_m0['passed'] else 'M0: Không đạt')
    m4.metric('Ví lớn quyết định', 'Có' if res_qc1['withdrawal'] else 'Không', 'M0: Có' if res_m0['withdrawal'] else 'M0: Không')

    if not res_m0['withdrawal'] and res_qc1['withdrawal']:
        st.warning('Tác dụng ngược: ở M0 ví lớn KHÔNG quyết định kết quả, nhưng tại α này ví lớn lại trở thành nhân tố quyết định!')
    elif res_m0['passed'] and not res_qc1['passed']:
        st.info('Đề xuất bị chặn bởi giới hạn ngưỡng α dù giữ nguyên điều kiện đa số.')

    st.write(
        f"- **Nghiệm tới hạn đủ phiếu ($a_1$):** `{a_full}` ({float(a_full):.4%})" if a_full is not None else "- **Nghiệm tới hạn đủ phiếu ($a_1$):** Không khả thi"
    )
    if j is not None:
        st.write(
            f"- **Ví lớn nhất:** index `{j}` với `{weights[j]:,}` VP ({'Thuận' if choices[j] == 1 else 'Chống'}) · **Nghiệm khi rút ví lớn ($a_2$):** "
            + (f"`{a_no_whale}` ({float(a_no_whale):.4%})" if a_no_whale is not None else "Không khả thi (luôn trượt khi thiếu ví lớn)")
        )

    grid_rows = []
    for pct in range(5, 101, 5):
        frac = Fraction(pct, 100)
        ev = evaluate(weights, choices, t_val, str(frac))
        grid_rows.append({
            'alpha_pct': pct,
            'effective_yes': float(ev['effective_yes']),
            'passed': ev['passed'],
            'withdrawal': ev['withdrawal'],
        })
    gdf = pd.DataFrame(grid_rows)
    fig = go.Figure()
    fig.add_scatter(x=gdf['alpha_pct'], y=gdf['effective_yes'], mode='lines+markers', name='C(α) đủ phiếu', line=dict(color='#087c70', width=3))
    fig.add_hline(y=t_val, line_dash='dash', line_color='#102e3c', annotation_text=f'Ngưỡng T = {t_val:,}')
    piv_points = gdf[gdf['withdrawal']]
    if not piv_points.empty:
        fig.add_scatter(x=piv_points['alpha_pct'], y=piv_points['effective_yes'], mode='markers', name='Điểm ví lớn quyết định', marker=dict(color='#c95b5b', size=10, symbol='diamond'))
    fig.update_layout(title='Diễn biến VP tính ngưỡng C(α) và vùng ví lớn quyết định theo α (%)', xaxis_title='α (%)', yaxis_title='VP tính ngưỡng', height=340, margin=dict(t=45, b=30))
    st.plotly_chart(fig, width='stretch')


def _render_validation_tab() -> None:
    reform_path = OUT / 'PRE_POST_REFORM_DATA.csv'
    if reform_path.exists():
        st.subheader('Kiểm chứng tự nhiên: Cải cách ngưỡng POI năm 2025 (42 trước vs 58 sau)')
        ref = _load_csv(str(reform_path))
        summary_ref = ref.groupby('period', as_index=False)[['wallets', 'total_vp', 'passed', 'withdrawal', 'top1', 'delegated_share']].mean(numeric_only=True)
        order_map = {'pre': 'Trước cải cách (42)', 'post': 'Sau cải cách (58)'}
        summary_ref['Giai đoạn'] = summary_ref['period'].map(order_map)
        col_l, col_r = st.columns([1.3, 1])
        with col_l:
            fig = go.Figure()
            for _, row in summary_ref.iterrows():
                fig.add_bar(
                    name=row['Giai đoạn'],
                    x=['Thông qua (%)', 'Ví lớn quyết định (%)', 'Tỷ trọng Top1 (%)', 'VP ủy quyền (%)'],
                    y=[row['passed'] * 100, row['withdrawal'] * 100, row['top1'] * 100, row['delegated_share'] * 100],
                )
            fig.update_layout(barmode='group', title='So sánh trước và sau hạ ngưỡng POI xuống 500k VP', yaxis_title='Tỷ lệ (%)', height=330, margin=dict(t=45, b=30))
            st.plotly_chart(fig, width='stretch')
        with col_r:
            st.dataframe(
                summary_ref[['Giai đoạn', 'wallets', 'total_vp', 'passed', 'withdrawal', 'top1', 'delegated_share']],
                width='stretch',
                hide_index=True,
            )

    for name in ['VALIDATION_GATE_V3', 'TEMPORAL_VALIDATION_V3', 'BENCHMARK_COMPARISON']:
        p = OUT / (name + '.csv')
        if p.exists():
            st.subheader(name.replace('_', ' '))
            st.dataframe(_load_csv(str(p)), width='stretch', hide_index=True)
    st.caption('Các biến điều kiện đầu vào không được tính là thành công dự báo. Dữ liệu đã được xem ở V1/V2.')


def _render_simulation_tab(alpha: str) -> None:
    p = OUT / 'ROBUST_SCENARIO_REGIONS.csv'
    if p.exists():
        robust = _load_csv(str(p))
        col_l, col_r = st.columns([1, 1.3])
        with col_l:
            order = list(ALPHAS)
            rplot = robust.copy()
            rplot['alpha'] = pd.Categorical(rplot['alpha'], categories=order, ordered=True)
            rplot = rplot.sort_values('alpha')
            fig = go.Figure(go.Bar(
                x=rplot['alpha'],
                y=rplot['joint_proxy_scenarios'],
                text=rplot['joint_proxy_scenarios'].map(lambda v: f'{int(v)}/63'),
                textposition='outside',
                marker_color='#2e7599',
            ))
            fig.update_layout(title='Số tổ hợp đạt 2 chỉ tiêu đại diện (/63)', yaxis_range=[0, 68], height=320, margin=dict(t=45, b=30))
            st.plotly_chart(fig, width='stretch')
        with col_r:
            st.dataframe(robust, width='stretch', hide_index=True)
    else:
        st.info('Mô phỏng đang được hoàn tất; chưa có bảng tổng hợp cuối.')

    detail = OUT / 'EXPERIMENT_SUMMARY_V3.csv'
    if detail.exists():
        d = _load_csv(str(detail))
        c = st.selectbox('Mức tập trung VP', sorted(d.concentration.unique()), format_func=lambda x: ('Thấp', 'Vừa', 'Cao')[x], key='v3_concentration')
        part = st.selectbox('Mức tham gia', sorted(d.participation.unique()), format_func=lambda x: ('Thấp', 'Vừa', 'Cao')[x], key='v3_participation')
        response = st.selectbox('Giả định phản ứng', sorted(d.response.unique()), key='v3_response')
        chosen = d[(d.concentration == c) & (d.participation == part) & (d.response == response) & (d.alpha == alpha)]
        st.dataframe(chosen, width='stretch', hide_index=True)
        st.info('H2 về đề xuất bình thường và H3 chính sách: chưa đủ bằng chứng. H1_proxy/H2_proxy trong bảng chỉ là kiểm tra điểm ước lượng trên giả định.')
        if len(chosen):
            row = chosen.iloc[0]
            m1, m2, m3 = st.columns(3)
            m1.metric('Suy giảm tỷ lệ thông qua (L)', f'{row.L:.1%}')
            m2.metric('Giảm tính quyết định (R)', f'{row.R:.1%}')
            m3.metric('Tỷ lệ thông qua', f'{row.pass_rate:.1%}')
            if row.L > .05:
                st.warning('Kịch bản vượt biên mất thông qua 5 điểm phần trăm; có nguy cơ đình trệ.')
        config = dict(alpha=alpha, concentration=int(c), participation=int(part), response=response, scope='hypothetical_conditional', normal_labels=False)
        st.download_button(
            'Xuất cấu hình và kết quả V3',
            json.dumps(dict(config=config, result=chosen.to_dict('records')), ensure_ascii=False, indent=2, default=str).encode('utf-8'),
            'v3_configuration_results.json',
            'application/json',
        )
    st.caption('Phản ứng QC1 là giả định độ nhạy. Random seed đo sai số mô phỏng, không tăng số quan sát DAO.')


def _render_figures_and_sources_tab() -> None:
    idx_path = OUT / 'FIGURE_INDEX.csv'
    if idx_path.exists():
        st.subheader('Thư viện 17 biểu đồ nghiên cứu V3 (kèm bảng số liệu gốc)')
        idx = _load_csv(str(idx_path))
        chosen_fig = st.selectbox('Chọn biểu đồ', idx['figure'].tolist(), key='v3_figure_choice')
        row = idx[idx['figure'] == chosen_fig].iloc[0]
        st.caption(f"Phạm vi: {row['scope']}")
        png_path = OUT / 'figures' / str(row['png'])
        data_path = OUT / 'figures' / str(row['data'])
        if png_path.exists():
            st.image(str(png_path), width='stretch')
        if data_path.exists():
            with st.expander(f"Bảng số liệu: {row['data']}"):
                st.dataframe(_load_csv(str(data_path)), width='stretch', hide_index=True)

    st.subheader('Sổ đăng ký quy tắc quản trị & tệp bàn giao')
    st.dataframe(_load_csv(str(OUT / 'GOVERNANCE_RULE_REGISTRY_V3.csv')), width='stretch', hide_index=True)
    dl_cols = st.columns(3)
    for col, name in zip(dl_cols, ('PREREGISTRATION_V3.json', 'COMPLETION_STATUS_V3.json', 'research_results_v3.xlsx')):
        p = OUT / name
        if p.exists():
            col.download_button('Tải ' + name, p.read_bytes(), name, key=f'dl_{name}')


def main() -> None:
    st.title('Decentraland DAO: kết quả nghiên cứu V3')
    st.caption('Đơn vị tác tử: ví biểu quyết. Cơ chế QC1 chỉ giới hạn đóng góp vào ngưỡng; đa số dùng VP gốc.')
    st.warning('Chưa đủ bằng chứng đề xuất α cho DAO thực tế. Phản thực tế lịch sử và mô phỏng giả định được trình bày riêng.')
    if not (OUT / 'REPLAY_SUMMARY.csv').exists():
        st.info('Chạy python -m qc1_v3.replay để tạo kết quả.')
        return

    summary_df = _load_csv(str(OUT / 'REPLAY_SUMMARY.csv'))
    alpha = st.selectbox('Giới hạn α', ALPHAS, key='v3_alpha')
    _render_kpi_strip(summary_df, alpha)

    tabs = st.tabs([
        'Lịch sử (133 đề xuất B)',
        'Máy tính tác dụng ngược QC1',
        'Kiểm định & Cải cách POI',
        'Kịch bản giả định (189k)',
        'Thư viện hình & Nguồn',
    ])
    with tabs[0]:
        _render_history_tab(summary_df, alpha)
    with tabs[1]:
        _render_sandbox_tab()
    with tabs[2]:
        _render_validation_tab()
    with tabs[3]:
        _render_simulation_tab(alpha)
    with tabs[4]:
        _render_figures_and_sources_tab()

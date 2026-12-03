"""Guided Streamlit chapters for an interactive governance presentation."""
from __future__ import annotations

from fractions import Fraction
from pathlib import Path
import html
import json
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from .engine import ALPHAS, SCENARIOS, lesson_snapshot, load_history, replay_history, run_live_abm, export_json
from .style import apply_style

BLUE, PURPLE, INK = '#2563eb', '#7c3aed', '#14213d'
PAGES = ['Khám phá cơ chế', 'Mô phỏng nhiều lượt', 'Kết quả T × α', 'Đối chiếu thực tế', 'Kết luận nghiên cứu', 'Adaptive DAO Governance', 'Adaptive Delegation Governance']
ROOT = Path(__file__).resolve().parents[1]


def esc(value):
    return html.escape(str(value))


def fmt(value):
    value = float(value)
    if abs(value - round(value)) < 1e-9:
        return f'{value:,.0f}'
    return f'{value:,.2f}'


def alpha_label(value):
    return {'1': '100% · Không giới hạn thêm', '1/2': '50% · 1/2', '1/3': '33⅓% · 1/3',
            '1/4': '25% · 1/4', '1/5': '20% · 1/5', '1/10': '10% · 1/10'}[value]


def _goto(page):
    st.session_state['demo_page'] = page


def _reset_lesson():
    st.session_state['lesson_case'] = 'new_dependency'
    st.session_state['btl_alpha'] = '1/3'
    st.session_state['lesson_withdraw'] = False


def _change_case():
    case = SCENARIOS[st.session_state['lesson_case']]
    st.session_state['btl_alpha'] = case['suggested_alpha']
    st.session_state['lesson_withdraw'] = False


def _reset_history_wallet():
    st.session_state['history_withdraw'] = False


@st.cache_data(show_spinner=False)
def _simulate(**config):
    return run_live_abm(**config)


@st.cache_data(show_spinner=False)
def _replay(alpha, typ, year):
    return replay_history(alpha, typ, year)


def _plot(fig, height=300):
    fig.update_layout(height=height, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                      font=dict(family='Segoe UI,Arial,sans-serif', color=INK, size=12),
                      margin=dict(l=10, r=14, t=25, b=35),
                      legend=dict(orientation='h', x=0, y=1.15, yanchor='bottom'),
                      hoverlabel=dict(bgcolor='white', font_color=INK))
    fig.update_yaxes(gridcolor='#e3e9f3', zeroline=False, automargin=True)
    fig.update_xaxes(showgrid=False, zeroline=False, automargin=True)
    st.plotly_chart(fig, width='stretch', theme=None, config={'displayModeBar': False, 'responsive': True})


def _wallet_stage(snapshot, title='Cùng một cuộc biểu quyết', historical=False, limit=None):
    rows = list(enumerate(snapshot['wallets']))
    if limit:
        rows = sorted(rows, key=lambda pair: pair[1]['vp'], reverse=True)[:limit]
    tiles = []
    for index, wallet in rows:
        biggest = index == snapshot['whale_index']
        classes = 'wallet' + (' whale' if biggest else '') + (' removed' if wallet['removed'] else '')
        vote = {1: ('Thuận · YES', ''), 0: ('Chống · NO', 'no'), 2: ('Phiếu trắng', 'abstain')}[wallet['choice']]
        label = wallet['wallet']
        if historical and len(label) > 14:
            label = label[:7] + '…' + label[-4:]
        removed = '<div class="removed-stamp">ĐÃ RÚT PHIẾU</div>' if wallet['removed'] else ''
        tiles.append(f'''<article class="{classes}"><div class="wallet-top"><span class="wallet-icon">{index+1:02d}</span><span>{'VÍ LỚN NHẤT' if biggest else 'TÁC TỬ VÍ'}</span></div>
            <div class="wallet-name" title="{esc(wallet['wallet'])}">{esc(label)}</div><div class="wallet-vp">{fmt(wallet['vp'])} <span>VP</span></div>
            <span class="vote-label {vote[1]}">{vote[0]}</span><div class="wallet-counted">Đóng góp vào QC1<b>{fmt(wallet['effective_qc1'])} VP</b></div>{removed}</article>''')
    sub = f"{len(snapshot['wallets'])} ví · Ngưỡng T = {fmt(snapshot['threshold'])} VP"
    if limit and len(snapshot['wallets']) > limit:
        sub += f' · Đang hiển thị {limit} ví lớn nhất; kết quả tính trên toàn bộ phiếu'
    st.html(f'''<section class="stage"><div class="stage-top"><div><div class="stage-title">{esc(title)}</div><div class="stage-sub">{sub}</div></div><span class="source-tag">{'PHIẾU LỊCH SỬ · CẤP B' if historical else 'VÍ DỤ MINH HỌA'}</span></div><div class="wallet-deck">{''.join(tiles)}</div></section>''')


def _status(passed):
    return 'THÔNG QUA' if passed else 'KHÔNG THÔNG QUA'


def _tally(snapshot):
    # Keep a fixed visual scale while withdrawing a ballot: the bar shrinks
    # and the T marker stays in place across both mechanisms and states.
    common_max = max(snapshot['threshold'], snapshot['before']['M0']['effective_yes'], snapshot['before']['QC1']['effective_yes'], 1) * 1.08
    cards = []
    for name, title, color in [('M0', 'Cơ chế gốc', BLUE), ('QC1', 'Giới hạn đóng góp', PURPLE)]:
        decision = snapshot['current'][name]
        field = 'effective_m0' if name == 'M0' else 'effective_qc1'
        terms = [w[field] for w in snapshot['wallets'] if not w['removed'] and w['choice'] == 1]
        segments = []
        for i, term in enumerate(terms):
            opacity = .95 - (i % 4) * .13
            segments.append(f'<span class="meter-seg" style="width:{term/common_max*100:.5f}%;background:{color};opacity:{opacity}" title="{fmt(term)} VP"></span>')
        formula = ' + '.join(fmt(v) for v in terms[:5]) if terms else '0'
        if len(terms) > 5:
            formula += ' + …'
        formula += f" = {fmt(decision['effective_yes'])} VP"
        original = snapshot['before'][name]
        removed = snapshot['removed_index'] is not None
        comparison = ''
        if removed:
            comparison = f'''<div class="comparison"><div class="compare-item">Đủ phiếu ban đầu<b>{_status(original['passed'])}</b></div><div class="compare-item">Sau khi rút ví<b>{_status(decision['passed'])}</b></div></div>'''
        cards.append(f'''<article class="mechanism {'qc1' if name=='QC1' else ''}"><div class="mech-top"><span class="mech-label">{name}</span><span class="status {'' if decision['passed'] else 'fail'}">{_status(decision['passed'])}</span></div><div class="mech-title">{title}</div>
            <div class="tally-number">{fmt(decision['effective_yes'])}<small> / {fmt(snapshot['threshold'])} VP cần có</small></div>
            <div class="meter-wrap"><div class="meter">{''.join(segments)}</div><div class="meter-marker" style="left:{snapshot['threshold']/common_max*100:.5f}%"><span>T</span></div></div>
            <div class="tally-formula">{formula}</div><div class="majority-line">Đa số theo VP gốc: <b>{fmt(decision['raw_yes'])} Thuận {'>' if decision['majority'] else '≤'} {fmt(decision['raw_no'])} Chống</b><br>{'Đạt' if decision['majority'] else 'Chưa đạt'} điều kiện đa số · {'Đạt' if decision['threshold_met'] else 'Chưa đạt'} ngưỡng T</div>{comparison}</article>''')
    st.html('<div class="mechanism-grid">' + ''.join(cards) + '</div>')


def _lesson_explanation(snapshot):
    before = snapshot['before']
    removed = snapshot['removed_index'] is not None
    if snapshot['transition'] == 'new_dependency':
        text = '<strong>Giới hạn có thể tạo thêm phụ thuộc.</strong> Khi còn đủ phiếu, cả hai cơ chế đều thông qua. Rút ví lớn nhất: M0 vẫn thông qua, còn QC1 không đủ ngưỡng. Ví đó trở nên quyết định dưới QC1.'
    elif snapshot['transition'] == 'blocked':
        text = '<strong>Đề xuất bị chặn ngay cả khi còn đủ phiếu.</strong> M0 thông qua nhưng QC1 không đủ điều kiện. Việc ví lớn không còn quyết định trong trường hợp này chưa chứng minh cơ chế tốt hơn.'
    elif snapshot['transition'] == 'reduced_dependency':
        text = '<strong>Tính quyết định của ví lớn đã thay đổi.</strong> Cần xem đồng thời kết quả thông qua và thử rút phiếu; giảm phụ thuộc riêng lẻ chưa đủ để kết luận cơ chế hiệu quả.'
    elif snapshot['alpha'] == '1':
        text = '<strong>Ở α = 100%, kết quả hai cơ chế trùng nhau.</strong> Đây là mốc đối chiếu. Hạ α rồi thử rút ví lớn nhất để quan sát sự khác biệt.'
    else:
        text = '<strong>Đọc cả hai điều kiện.</strong> Một đề xuất phải đồng thời có Thuận > Chống theo VP gốc và đủ ngưỡng T. Việc giới hạn đóng góp không tự động làm giảm sự phụ thuộc vào ví lớn.'
    if not removed:
        text += ' <b>Bật “Rút ví lớn nhất” để kiểm chứng bằng chính các phiếu này.</b>'
    st.html(f'<div class="insight {"caution" if snapshot["transition"]=="blocked" else ""}">{text}</div>')


def lesson_page():
    st.html('<div class="step-tag">THỬ NGAY / MỘT CUỘC BIỂU QUYẾT</div>')
    left, right = st.columns([.9, 2.1], gap='large')
    with left:
        st.markdown('### 1. Chọn tình huống')
        case = st.selectbox('Tình huống minh họa', list(SCENARIOS), format_func=lambda k: SCENARIOS[k]['title'], key='lesson_case', on_change=_change_case)
        card = SCENARIOS[case]
        st.caption(card['prompt'])
        st.markdown('### 2. Đặt giới hạn mỗi ví')
        alpha = st.selectbox('Giới hạn α', list(ALPHAS), index=2, format_func=alpha_label, key='btl_alpha')
        st.html(f'<div class="cap-box"><span>Mỗi ví Yes đóng góp tối đa</span><strong>{fmt(float(Fraction(alpha))*card["threshold"])} VP</strong><span>α × T = {esc(alpha)} × {fmt(card["threshold"])}</span></div>')
        st.markdown('### 3. Thử rút một ví')
        withdraw = st.toggle('Rút ví lớn nhất', value=False, key='lesson_withdraw')
        st.caption('Bỏ đúng lá phiếu ban đầu của ví lớn nhất. VP không được chuyển cho ví khác.')
        st.button('Đặt lại ví dụ', key='lesson_reset', on_click=_reset_lesson, width='stretch')
    original = lesson_snapshot(card, alpha)
    snapshot = lesson_snapshot(card, alpha, original['whale_index'] if withdraw else None)
    st.session_state['lesson_snapshot'] = snapshot
    st.session_state['lesson_result'] = snapshot
    with right:
        _wallet_stage(snapshot)
        _tally(snapshot)
        _lesson_explanation(snapshot)
        st.caption('Số thập phân chỉ để hiển thị; kết quả dùng phân số chính xác. Ví dụ: 3 × 33⅓ = 100 VP.')
    with st.expander('Hiểu cơ chế trong 30 giây'):
        a, b = st.columns(2)
        a.markdown('**M0 · Cơ chế gốc**\n\nThông qua khi VP Thuận > VP Chống và tổng VP Thuận ≥ T.')
        b.markdown('**QC1 · Giới hạn đóng góp**\n\nĐa số giữ VP gốc. Riêng ngưỡng T chỉ tính tối đa αT từ mỗi ví Yes.')
        st.latex(r'VP_{Yes}>VP_{No}\quad\land\quad\sum_{i\in Yes}\min(VP_i,\alpha T)\geq T')
        st.caption('VP là quyền biểu quyết, không nhất thiết là số dư ví. “Ví quyết định” nghĩa là rút phiếu của ví làm đổi kết quả. Một địa chỉ không đảm bảo tương ứng một chủ sở hữu độc lập.')
    st.button('Tiếp theo: mô phỏng nhiều cuộc biểu quyết →', on_click=_goto, args=(PAGES[1],), key='lesson_next', type='primary')


def _round_strip(m0, qc, selected):
    tiles = []
    for i in range(len(m0)):
        cls = 'blocked' if bool(m0.iloc[i]['Thông qua']) and not bool(qc.iloc[i]['Thông qua']) else ('failed' if not bool(qc.iloc[i]['Thông qua']) else '')
        cls += ' selected' if i+1 == selected else ''
        tip = f"M0: {_status(m0.iloc[i]['Thông qua'])} / QC1: {_status(qc.iloc[i]['Thông qua'])}"
        tiles.append(f'<span class="round {cls}" title="{esc(tip)}">{i+1:02d}</span>')
    st.html('<div class="round-strip">' + ''.join(tiles) + '</div>')


def simulation_page():
    st.html('<div class="step-tag">MỞ RỘNG / TỪ VÀI VÍ ĐẾN MỘT QUẦN THỂ</div>')
    st.markdown('## Nếu lặp lại nhiều lần thì sao?')
    st.write('Sinh một quần thể ví giả lập, giữ cùng nguồn ngẫu nhiên và so sánh hai cơ chế trên từng đề xuất. Các tham số là minh họa, chưa hiệu chỉnh từ DAO thực tế.')
    with st.form('abm_live_form'):
        a, b, c = st.columns(3)
        alpha = a.selectbox('Giới hạn α cho mô phỏng', list(ALPHAS), index=2, format_func=alpha_label, key='abm_alpha')
        concentration = b.selectbox('Tập trung quyền biểu quyết', ['Thấp', 'Trung bình', 'Cao'], index=1, key='abm_conc')
        participation = c.selectbox('Mức tham gia', ['Thấp', 'Trung bình', 'Cao'], index=1, key='abm_part')
        with st.expander('Thiết lập nâng cao'):
            x, y, z = st.columns(3)
            wallets = x.slider('Số ví', 15, 80, 35, 5, key='abm_n_wallets')
            proposals = y.slider('Số đề xuất', 10, 50, 20, 5, key='abm_n_props')
            threshold = z.number_input('Ngưỡng T (VP)', 50000, 2000000, 400000, 50000, key='abm_thresh')
            x, y, z = st.columns(3)
            yes = x.slider('Xu hướng chọn Thuận', .30, .90, .68, .02, key='abm_yes')
            response = y.slider('Phản ứng tham gia giả định', -.50, .50, 0., .10, key='abm_resp')
            seed = z.number_input('Seed ngẫu nhiên', 1, 999999, 2026, 1, key='abm_seed')
            st.caption('Tổng VP cố định 3.000.000. Phản ứng mặc định 0: cùng phiếu ở cả hai cơ chế. Các xác suất và phân bố là giả định minh họa, chưa hiệu chỉnh từ DAO.')
        submit = st.form_submit_button('Chạy mô phỏng', type='primary', width='stretch')
    config = dict(n_wallets=int(wallets), n_proposals=int(proposals), conc_level=concentration, part_level=participation,
                  yes_prob=float(yes), threshold=int(threshold), alpha=alpha, response=float(response), seed=int(seed))
    if submit or 'live_abm_result' not in st.session_state:
        with st.spinner('Tính các cuộc biểu quyết ghép cặp…'):
            st.session_state['live_abm_result'] = _simulate(**config)
    res = st.session_state['live_abm_result']
    cfg = res['config']
    st.caption(f"ĐANG HIỂN THỊ · {cfg['n_wallets']} ví / {cfg['n_proposals']} đề xuất · α={cfg['alpha']} · tập trung {cfg['conc_level'].lower()} · tham gia {cfg['part_level'].lower()} · T={fmt(cfg['threshold'])} · seed {cfg['seed']}")
    if any(cfg.get(k) != v for k,v in config.items()):
        st.info('Thiết lập mới chưa được áp dụng. Nhấn Chạy mô phỏng để cập nhật kết quả.')
    rdf = res['rounds']
    m0 = rdf[rdf['Cơ chế'] == 'M0'].reset_index(drop=True)
    qc = rdf[rdf['Cơ chế'] == 'QC1'].reset_index(drop=True)
    count = len(m0)
    blocked = int((m0['Thông qua'] & ~qc['Thông qua']).sum())
    new = int((~m0['Ví lớn quyết định'] & qc['Ví lớn quyết định']).sum())
    a, b, c = st.columns(3)
    a.metric('Đề xuất thông qua · M0 → QC1', f"{int(m0['Thông qua'].sum())}/{count} → {int(qc['Thông qua'].sum())}/{count}")
    b.metric('Ví lớn quyết định · M0 → QC1', f"{int(m0['Ví lớn quyết định'].sum())} → {int(qc['Ví lớn quyết định'].sum())}")
    c.metric('Đề xuất bị chặn', str(blocked))
    st.html(f'<div class="insight">Trong lần chạy này, QC1 chặn <strong>{blocked}/{count} đề xuất</strong> từng thông qua ở M0 và tạo <strong>{new} trường hợp phụ thuộc mới</strong>. Đọc cả hai chỉ tiêu trước khi kết luận.</div>')
    st.markdown('### Mỗi ô là một cuộc biểu quyết')
    if st.session_state.get('abm_round', 1) not in range(1, count+1):
        st.session_state['abm_round'] = 1
    selected = st.selectbox('Xem đề xuất số', list(range(1, count+1)), key='abm_round')
    _round_strip(m0, qc, selected)
    st.caption('Xanh: QC1 thông qua · Cam: M0 thông qua nhưng QC1 chặn · Xám: cả hai không thông qua. Chọn số ở trên để xem chi tiết.')
    ch1, ch2 = st.columns(2)
    with ch1:
        st.markdown('### Đổi α trên cùng môi trường')
        curve = res['curve']
        fig = go.Figure()
        fig.add_scatter(x=curve['alpha'], y=curve.pass_rate*100, name='Thông qua', mode='lines+markers', line=dict(color=BLUE, width=2.5))
        fig.add_scatter(x=curve['alpha'], y=curve.pivotal_rate*100, name='Ví lớn quyết định', mode='lines+markers', line=dict(color=PURPLE, width=2.5))
        fig.update_yaxes(title='Tỷ lệ đề xuất (%)', range=[0,105])
        fig.update_xaxes(title='Giới hạn α')
        _plot(fig)
    with ch2:
        st.markdown(f'### Đề xuất #{selected} · VP được tính')
        d = res['details'][(selected, 'QC1')].sort_values('VP gốc', ascending=False).head(10)
        fig = go.Figure()
        fig.add_bar(x=d['Ví'], y=d['VP gốc'], name='VP gốc', marker_color='#cbd8ed')
        fig.add_bar(x=d['Ví'], y=d['VP tính ngưỡng'], name='Đóng góp QC1', marker_color=PURPLE)
        fig.update_layout(barmode='group')
        fig.update_yaxes(title='VP')
        _plot(fig)
    br, qr = m0.iloc[selected-1], qc.iloc[selected-1]
    st.write(f"**Đề xuất #{selected}:** M0 {_status(br['Thông qua']).lower()} → QC1 {_status(qr['Thông qua']).lower()}. QC1 có {fmt(qr['Tổng Thuận'])} VP Thuận, {fmt(qr['Tổng Chống'])} VP Chống và {fmt(qr['VP tính ngưỡng'])}/{fmt(res['threshold'])} VP tính ngưỡng.")
    with st.expander('Phiếu chi tiết và kết quả từng lượt'):
        st.dataframe(res['details'][(selected,'QC1')], width='stretch', hide_index=True,
                     column_config={'VP tính ngưỡng': st.column_config.NumberColumn(format='%.2f')})
        st.dataframe(rdf, width='stretch', hide_index=True)
    a, b = st.columns(2)
    a.download_button('Tải kết quả CSV', rdf.to_csv(index=False).encode('utf-8-sig'), 'abm_rounds.csv', 'text/csv', width='stretch')
    b.download_button('Tải cấu hình và kết quả JSON', export_json(res), 'abm_results.json', 'application/json', width='stretch')
    st.caption('Đây là thí nghiệm tổng hợp cấp ví. Không suy ra α tối ưu cho DAO thực tế từ lần chạy minh họa này.')
    st.button('Tiếp theo: đối chiếu với phiếu thật →', on_click=_goto, args=('Đối chiếu thực tế',), key='abm_next', type='primary')


def historical_page():
    st.html('<div class="step-tag">ĐỐI CHIẾU / PHIẾU THẬT, CÙNG MỘT CƠ CHẾ</div>')
    st.markdown('## Điều gì xảy ra với phiếu thật?')
    st.write('Giữ nguyên VP và lựa chọn trong các cuộc biểu quyết đã diễn ra, rồi chỉ thay giới hạn α.')
    try:
        cards = load_history()
    except (OSError, ValueError, KeyError) as exc:
        st.warning('Chưa đọc được dữ liệu lịch sử. Hai phần minh họa và mô phỏng vẫn hoạt động.')
        with st.expander('Chi tiết dữ liệu'):
            st.code(str(exc))
        return
    if not cards:
        st.info('Bản cài đặt này chưa có phiếu lịch sử cấp B. Hãy dùng gói demo có kèm dữ liệu.')
        return
    a, b, c = st.columns(3)
    alpha = a.selectbox('Giới hạn α để đối chiếu', list(ALPHAS), index=2, format_func=alpha_label, key='history_alpha')
    types = ['Tất cả'] + sorted({p['type'] for p in cards})
    typ = b.selectbox('Loại đề xuất', types, key='btl_type')
    years = [None] + sorted({int(p['year']) for p in cards if typ == 'Tất cả' or p['type'] == typ})
    if st.session_state.get('history_year') not in years:
        st.session_state['history_year'] = None
    year = c.selectbox('Năm', years, format_func=lambda x: 'Tất cả năm' if x is None else str(x), key='history_year')
    result = _replay(alpha, typ, year)
    st.session_state['history_result'] = result
    summary = result['summary']
    a, b, c = st.columns(3)
    a.metric('Đề xuất trong mẫu đang chọn', str(summary['n']))
    b.metric('Ví lớn quyết định · M0 → QC1', f"{summary['m0_pivotal']} → {summary['qc1_pivotal']}")
    c.metric('Đề xuất bị chặn', str(summary['blocked']))
    st.caption(f"Thông qua: M0 {summary['m0_pass']}/{summary['n']} → QC1 {summary['qc1_pass']}/{summary['n']}. Nguồn: proposal cards V2, quy tắc theo thời kỳ trong V3. Mẫu cấp B; chưa có bằng chứng cấp A.")
    if not summary['n']:
        st.info('Không có đề xuất cho bộ lọc này. Chọn loại hoặc năm khác.')
        return
    frame = result['rounds']
    mode = st.radio('Chọn nhóm để xem phiếu', ['Phụ thuộc mới', 'Bị chặn', 'Tất cả'], horizontal=True, key='history_group')
    filtered = frame[frame.new_pivotal] if mode == 'Phụ thuộc mới' else frame[frame.blocked] if mode == 'Bị chặn' else frame
    if filtered.empty:
        st.info('Không có đề xuất thuộc nhóm đang chọn. Chọn Tất cả để xem các phiếu khác.')
    else:
        book = {p['id']:p for p in result['cards']}
        ids = filtered.id.tolist()
        if st.session_state.get('history_proposal') not in ids:
            st.session_state['history_proposal'] = ids[0]
            st.session_state['history_withdraw'] = False
        try:
            from .cases import load_case_metadata
            metadata = load_case_metadata()
        except (ImportError, OSError, ValueError):
            metadata = {}
        def proposal_name(identifier):
            title = metadata.get(identifier, {}).get('title', identifier[:18]+'…')
            return f"{book[identifier]['year']} · {book[identifier]['type'].upper()} · {title}"
        pid = st.selectbox('Đề xuất để kiểm tra', ids, format_func=proposal_name, key='history_proposal', on_change=_reset_history_wallet)
        card = book[pid]
        base = lesson_snapshot(card, alpha)
        j = base['whale_index']
        withdraw = st.toggle('Rút ví lớn nhất trong đề xuất này', key='history_withdraw', disabled=j is None)
        snapshot = lesson_snapshot(card, alpha, j if withdraw and j is not None else None)
        st.session_state['history_snapshot'] = snapshot
        if pid in metadata:
            st.html('<p><strong>'+esc(metadata[pid].get('title', pid))+'</strong></p>')
            url = metadata[pid].get('governance_url') or metadata[pid].get('snapshot_url')
            if url and str(url).startswith('https://'):
                st.link_button('Mở nguồn đề xuất đang chọn', str(url))
        st.caption(f"Đề xuất: {pid} · Căn cứ: {card.get('rule_id','quy tắc theo thời kỳ')} · Ví lớn nhất: {card['wallet_ids'][j] if j is not None else 'không có ví đạt 10% VP tham gia'}")
        _wallet_stage(snapshot, 'Những lá phiếu đã được ghi nhận', historical=True, limit=5)
        _tally(snapshot)
        _lesson_explanation(snapshot)
        with st.expander('Toàn bộ ví và phép tính đóng góp'):
            detail = pd.DataFrame(snapshot['wallets']).rename(columns={'wallet':'Địa chỉ ví','vp':'VP gốc','choice':'Phiếu','effective_m0':'VP tính M0','effective_qc1':'VP tính QC1','removed':'Đã rút'})
            detail['Phiếu'] = detail['Phiếu'].map({1:'Thuận',0:'Chống',2:'Trắng'})
            st.dataframe(detail, width='stretch', hide_index=True, column_config={'VP tính QC1':st.column_config.NumberColumn(format='%.2f')})
            st.download_button('Tải phiếu đang hiển thị CSV', detail.to_csv(index=False).encode('utf-8-sig'), 'proposal_ballots.csv', 'text/csv')
    st.download_button('Tải kết quả toàn bộ mẫu đang lọc CSV', frame.to_csv(index=False).encode('utf-8-sig'), 'historical_replay.csv', 'text/csv')
    with st.expander('Kết luận nghiên cứu và các bảng trong báo cáo'):
        st.markdown('**H1:** mức giảm phụ thuộc cần được xem cùng số đề xuất bị chặn. **H2:** chưa kiểm định được tác động lên đề xuất bình thường vì thiếu nhãn độc lập. **H3:** mô hình chưa vượt kiểm định để xác nhận ổn định cho DAO thực tế.')
        st.warning('Chưa đủ bằng chứng xác định α tối ưu cho Decentraland DAO. Phản thực tế này không mô tả phản ứng hành vi sau triển khai.')
        for filename, label in [('REPLAY_SUMMARY.csv','So sánh sáu mức α'), ('ROBUST_SCENARIO_REGIONS.csv','Các kịch bản giả định')]:
            path = ROOT/'RESEARCH_HANDOVER_V3'/filename
            if path.exists():
                st.markdown('**'+label+'**')
                st.dataframe(pd.read_csv(path), width='stretch', hide_index=True)
        workbook = ROOT/'RESEARCH_HANDOVER_V3/research_results_v3.xlsx'
        if workbook.exists():
            st.download_button('Tải bảng kết quả V3 (Excel)', workbook.read_bytes(), workbook.name)
    st.caption('Một ví lớn: ví có VP lớn nhất và ít nhất 10% tổng VP tham gia. Chỉ tiêu rút phiếu đo tính quyết định, không xác định ý định thao túng hay chủ sở hữu.')


def main():
    apply_style()
    page = st.session_state.get('demo_page', PAGES[0])
    mast = '<div class="mast"><div class="mast-brand"><span class="brand-symbol">D</span> DECENTRALAND / GOVERNANCE LAB</div><span class="mast-meta">Demo nghiên cứu · Nhóm 06 PTIT</span></div>'
    if page == PAGES[0]:
        st.html(mast + '<header class="hero"><h1>Một ví lớn có thể quyết định cả DAO?</h1><p class="intro">Thử giới hạn đóng góp của mỗi ví, rồi rút một lá phiếu.<br>Quan sát vì sao kết quả biểu quyết có thể thay đổi.</p></header>')
    else:
        st.html(mast)
    page = st.radio('Hành trình demo', PAGES, horizontal=True, key='demo_page', label_visibility='collapsed')
    if page == PAGES[0]:
        lesson_page()
    elif page == PAGES[1]:
        from .batch_views import batch_page
        batch_page(simulation_page)
    elif page == PAGES[2]:
        from .batch_views import results_page
        results_page()
    elif page == PAGES[3]:
        from .case_views import case_page
        case_page(historical_page, _wallet_stage, _tally, _lesson_explanation, alpha_label)
    elif page == PAGES[4]:
        from .batch_views import conclusion_page
        conclusion_page()
    elif page == PAGES[5]:
        from .adaptive_views import adaptive_page
        adaptive_page()
    else:
        from .delegation_views import delegation_page
        delegation_page()
    st.html('<div class="footer"><span>DECENTRALAND GOVERNANCE LAB · NGHIÊN CỨU V3 + KHẢO SÁT MỞ RỘNG</span><span>Cơ chế → Khảo sát → Kết quả → Phiếu thật → Kết luận</span></div>')
    with st.expander('Về đề tài và nhóm thực hiện'):
        st.markdown('**Kiểm định sự tồn tại của ngưỡng giới hạn quyền biểu quyết tối ưu nhằm hạn chế tập trung quyền lực tại Decentraland DAO bằng mô hình đa tác tử.**')
        st.caption('PTIT · Nhóm 06, Lớp 02 · Nguyễn Thị Thúy Toàn (B23DCTC103), Bùi Hà My (B23DCTC071), Phan Văn Mạnh (B23DCTC062). GVHD: TS. Lâm Đức Dương · TS. Trần Tuấn Anh.')
        st.caption('Ví dụ tính tay và ABM là minh họa; phiếu lịch sử là nguồn cấp B. Không thực hiện giao dịch hoặc bỏ phiếu thật.')

"""Presentation of reproducible T × alpha sensitivity experiments."""
from __future__ import annotations

from fractions import Fraction
from pathlib import Path
import html

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

BLUE, PURPLE, INK = '#2563eb', '#7c3aed', '#14213d'
LEVELS = ['Thấp', 'Trung bình', 'Cao']
STATUS = {'green': ('#e4f4ec', '#176343', 'Đạt cả hai'),
          'amber': ('#fff2d8', '#80551a', 'Đạt một'),
          'red': ('#fce9e8', '#9a3737', 'Chưa đạt'),
          'gray': ('#e9edf3', '#526078', 'Chưa xác định')}


def _esc(value):
    return html.escape(str(value))


def _fmt(value):
    return f'{float(value):,.0f}'


def _percent(value, digits=1):
    return 'Không xác định' if pd.isna(value) else f'{float(value)*100:.{digits}f}%'


def _navigate(page):
    st.session_state['demo_page'] = page


def _number_list(text):
    return [part.strip() for part in text.replace(';', ',').split(',') if part.strip()]


@st.cache_data(show_spinner=False, max_entries=2)
def _reference(file_version):
    from .batch import load_reference
    return load_reference()


def current_result():
    """Never replace a committed run with the bundled reference implicitly."""
    if 'batch_result' in st.session_state:
        return st.session_state['batch_result']
    try:
        path = Path(__file__).parent/'data/reference_summary.json'
        result = _reference(path.stat().st_mtime_ns if path.exists() else None)
        if result is None:
            st.info('Chưa có bộ tham chiếu đóng gói. Chạy cấu hình khảo sát để tạo kết quả.')
        return result
    except (OSError, ValueError, KeyError, ImportError) as exc:
        st.info('Chưa có kết quả khảo sát để hiển thị. Chuyển sang Mô phỏng nhiều lượt và chạy bộ kịch bản.')
        with st.expander('Chi tiết dữ liệu tham chiếu'):
            st.code(str(exc))
        return None


def _config_label(result):
    cfg = result['config']
    source = 'LẦN CHẠY CỦA BẠN' if 'batch_result' in st.session_state else 'BỘ CHẠY THAM CHIẾU ĐÓNG GÓI'
    seeds = cfg['seeds']
    st.html(f'<div class="run-stamp"><b>{source}</b><span>{len(cfg["thresholds"])} ngưỡng × {len(cfg["alphas"])} α · '
            f'{len(cfg["concentrations"])} mức tập trung × {len(cfg["participations"])} mức tham gia × {len(cfg["responses"])} phản ứng · '
            f'{len(seeds)} seed · {_fmt(cfg["n_proposals"])} đề xuất/seed · {_fmt(cfg["total_vp"])} VP giả lập</span></div>')
    st.caption('Kết quả chỉ áp dụng cho cấu hình ghi trên. Bộ tham chiếu giúp trình diễn ngay cả khi chưa chạy mô phỏng mới.')
    with st.expander('Cấu hình chính xác và cách đọc chỉ tiêu'):
        st.json(cfg, expanded=False)
        st.markdown('**R = 1 − pivotality QC1 / pivotality M0**: mức giảm tương đối; H1 cần R ≥ 20%. '
                    '**L = tỷ lệ thông qua M0 − QC1**: chênh lệch tuyệt đối; chỉ tiêu đại diện H2 cần L ≤ 5 điểm phần trăm. '
                    'Nếu M0 không có lượt ví lớn quyết định, R không xác định.')
        st.caption('Mẫu số của tỷ lệ là toàn bộ đề xuất giả lập, kể cả đề xuất không thông qua và lượt không có ví đạt định nghĩa whale. '
                   'Khoảng 95% theo seed chỉ mô tả bất định Monte Carlo của mô hình giả định, không phải khoảng tin cậy cho DAO thực tế.')


def _download(result, key='batch'):
    left, right = st.columns([1, 2])
    if left.button('Chuẩn bị gói kết quả ZIP', key=key+'_prepare', width='stretch'):
        from .batch import export_batch_zip
        with st.spinner('Đóng gói cấu hình, bảng chi tiết và dấu kiểm tra…'):
            st.session_state[key+'_zip'] = export_batch_zip(result)
    if key+'_zip' in st.session_state:
        right.download_button('Tải gói kết quả và cấu hình', st.session_state[key+'_zip'],
                              'T_Alpha_results.zip', 'application/zip', key=key+'_download', width='stretch')
    else:
        right.caption('Gói tải về gồm cấu hình, các bảng tổng hợp, kết quả chi tiết và thông tin tái lập. Chuẩn bị khi cần để giữ giao diện phản hồi nhanh.')


def batch_page(legacy_page):
    st.html('<div class="step-tag">02 / KHẢO SÁT TẤT CẢ TỔ HỢP</div>')
    st.markdown('## Một lần chạy. Cả lưới T × α.')
    st.write('So sánh cùng nguồn ngẫu nhiên qua nhiều seed, rồi kiểm tra từng mức giới hạn có giữ được cả hai mục tiêu trong mọi điều kiện đã chọn hay không.')
    survey, single = st.tabs(['Khảo sát hàng loạt', 'Xem từng lượt minh họa'])
    with single:
        legacy_page()
    with survey:
        try:
            from .batch import DEFAULT_CONFIG, normalize_config, run_batch, workload
        except ImportError as exc:
            st.warning('Chưa tải được bộ máy khảo sát. Phần xem từng lượt minh họa vẫn dùng được.')
            st.code(str(exc))
            return
        st.html('<div class="method-note"><strong>Phần mở rộng minh họa của V3</strong><span>Quần thể và xác suất là giả định. '
                'Chưa phải mô hình hành vi đã được kiểm định từ Decentraland DAO.</span></div>')
        with st.form('batch_form'):
            a, b = st.columns(2)
            thresholds = a.text_input('Danh sách ngưỡng T (VP)', value='500000, 1000000, 6000000', key='batch_thresholds',
                                       help='Tách bằng dấu phẩy. Các giá trị khác là phân tích độ nhạy giả định, kể cả T=0.')
            alphas = b.text_input('Danh sách α (phân số hoặc số thập phân)', value='1, 1/2, 1/3, 1/4, 1/5, 1/10', key='batch_alphas',
                                  help='Dùng 1/3 để giữ phân số chính xác. Có thể thêm các mức trung gian trong (0,1].')
            a, b = st.columns(2)
            concentrations = a.multiselect('Các mức tập trung VP', LEVELS, default=LEVELS, key='batch_concentrations')
            participations = b.multiselect('Các mức tham gia', LEVELS, default=LEVELS, key='batch_participations')
            a, b, c = st.columns(3)
            seed_count = a.number_input('Số seed độc lập', min_value=2, max_value=500, value=10, step=1, key='batch_seed_count')
            seed_start = b.number_input('Seed bắt đầu', min_value=0, max_value=2**31-501, value=2026, step=1, key='batch_seed_start')
            proposals = c.number_input('Đề xuất / seed / kịch bản', min_value=1, max_value=1000, value=20, step=5, key='batch_proposals')
            with st.expander('Giả định quần thể và độ nhạy hành vi'):
                a, b, c = st.columns(3)
                wallets = a.number_input('Số ví trong quần thể', min_value=1, max_value=500, value=35, step=1, key='batch_wallets')
                total_vp = b.number_input('Tổng VP giả lập', min_value=1, max_value=1_000_000_000, value=12_000_000, step=1_000_000, key='batch_total_vp')
                yes_prob = c.number_input('Xác suất chọn Thuận giả định', min_value=0., max_value=1., value=.68, step=.01, key='batch_yes')
                a, b = st.columns(2)
                abstain_prob = a.number_input('Xác suất phiếu trắng giả định', min_value=0., max_value=1., value=.05, step=.01, key='batch_abstain')
                responses = b.multiselect('Phản ứng tham gia giả định', [-.5, 0., .5], default=[0.], key='batch_responses',
                    format_func=lambda r: '0 · Giữ nguyên phiếu' if r == 0 else f'{r:+.1f} · Nhạy cảm với trần VP')
                st.caption('Phản ứng 0 là so sánh cơ học trên cùng phiếu và rút cùng một ví. Khi phản ứng khác 0, mỗi cơ chế xác định ví lớn '
                           'từ tập tham gia riêng rồi cố định ví đó trước khi rút; danh tính giữa hai cơ chế có thể khác. Tệp kết quả ghi thêm '
                           'chẩn đoán QC1 khi rút đúng địa chỉ ví tham chiếu M0. Không coi đây là dự báo hành vi.')
            st.caption('Ngưỡng lịch sử cấp B: 500.000 VP cho POI trong giai đoạn có căn cứ; 1.000.000 cho Draft; 6.000.000 cho Governance. '
                       'Việc đưa các T này vào cùng quần thể giả lập là phân tích độ nhạy, không tái hiện một loại đề xuất chung.')
            submit = st.form_submit_button('Chạy toàn bộ kịch bản', type='primary', width='stretch')
        draft = dict(DEFAULT_CONFIG, thresholds=_number_list(thresholds), alphas=_number_list(alphas),
                     concentrations=concentrations, participations=participations, responses=responses,
                     seeds=list(range(int(seed_start), int(seed_start)+int(seed_count))), n_proposals=int(proposals),
                     n_wallets=int(wallets), total_vp=int(total_vp), yes_prob=float(yes_prob), abstain_prob=float(abstain_prob))
        config = None
        try:
            config = normalize_config(draft)
            work = workload(config)
            st.caption(f'Dự kiến: {_fmt(work["proposal_rows"])} cặp kết quả · {_fmt(work["scenario_count"])} kịch bản điều kiện · '
                       f'{work["cells"]} ô T × α. Giới hạn tính toán được kiểm tra trước khi chạy.')
        except (ValueError, TypeError, OverflowError) as exc:
            st.error(str(exc))
        if submit and config is not None:
            progress = st.progress(0., text='Chuẩn bị các luồng ngẫu nhiên ghép cặp…')
            def update(done, total, label):
                progress.progress(min(float(done)/max(float(total), 1.), 1.), text=str(label))
            try:
                result = run_batch(config, progress=update)
            except (ValueError, OSError, MemoryError) as exc:
                progress.empty()
                st.error(f'Chưa hoàn tất khảo sát: {exc}. Kết quả đã chạy trước đó vẫn được giữ.')
            else:
                st.session_state['batch_result'] = result
                for key in ['batch_zip', 'result_zip', 'batch_detail_T', 'batch_detail_alpha']:
                    st.session_state.pop(key, None)
                progress.progress(1., text='Đã hoàn tất. Kết quả và cấu hình được lưu cho phiên trình diễn này.')
                st.success('Đã chạy toàn bộ tổ hợp đã chọn. Mở Kết quả T × α để xem ma trận và từng phương án.')
        if 'batch_result' in st.session_state:
            result = st.session_state['batch_result']
            _config_label(result)
            if config is not None and result['config'] != config:
                st.info('Thiết lập vừa nhập chưa được áp dụng cho kết quả dưới đây. Nhấn Chạy toàn bộ kịch bản để cập nhật.')
            _conclusions(result)
        else:
            st.info('Chưa chạy cấu hình này. Bạn có thể chạy ngay hoặc xem bộ kết quả tham chiếu được đóng gói ở phần tiếp theo.')
        st.button('Tiếp theo: đọc ma trận T × α →', on_click=_navigate, args=('Kết quả T × α',), key='batch_next', type='primary')


def _conclusions(result):
    lines = result.get('conclusion', [])
    if isinstance(lines, str):
        lines = [lines]
    if lines:
        st.html('<div class="insight"><strong>Kết luận từ bộ chạy này</strong><ul>' +
                ''.join(f'<li>{_esc(line)}</li>' for line in lines) + '</ul></div>')


def _matrix(cells, thresholds, alphas):
    rows = []
    for threshold in thresholds:
        items = [f'<th scope="row">{_fmt(threshold)}<small>VP</small></th>']
        for alpha in alphas:
            match = cells[(cells.threshold == threshold) & (cells.alpha.astype(str) == str(alpha))]
            if match.empty:
                items.append('<td class="matrix-empty">Chưa có</td>')
                continue
            cell = match.iloc[0]
            bg, fg, label = STATUS.get(cell['status'], STATUS['gray'])
            r = 'R chưa xác định' if pd.isna(cell.worst_R) else f'R thấp nhất {_percent(cell.worst_R)}'
            l = f'L cao nhất {float(cell.worst_L)*100:.1f} đpt' if pd.notna(cell.worst_L) else 'L chưa xác định'
            items.append(f'<td style="background:{bg};color:{fg}"><b>{label}</b><span>{_esc(r)}</span><span>{_esc(l)}</span>'
                         f'<small>{int(cell.n_joint)}/{int(cell.n_scenarios)} kịch bản đạt cả hai</small></td>')
        rows.append('<tr>' + ''.join(items) + '</tr>')
    header = '<th scope="col">NGƯỠNG T</th>' + ''.join(f'<th scope="col">α = {_esc(a)}</th>' for a in alphas)
    st.html(f'<p class="matrix-mobile-hint">Vuốt ngang bảng để xem đủ các mức α →</p><div class="matrix-scroll"><table class="alpha-matrix"><caption>Điều kiện trên toàn bộ kịch bản đã chọn · Ước lượng điểm</caption>'
            f'<thead><tr>{header}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>')
    st.html('<div class="matrix-legend">' + ''.join(f'<span><i style="background:{bg};border-color:{fg}"></i>{label}</span>'
            for bg, fg, label in STATUS.values()) + '</div>')
    st.caption('Mỗi ô tổng hợp mọi mức tập trung, tham gia và phản ứng đã chọn. Màu xanh yêu cầu cả hai điều kiện ở tất cả kịch bản; '
               'màu xám nếu ít nhất một R không xác định. Dùng bộ chọn ngay dưới để mở chi tiết ô. Chưa có nhãn đề xuất bình thường nên H2 và H3 ở đây chỉ là chỉ tiêu đại diện.')


def _present_table(frame, labels, percents=(), pp=()):
    table = frame[[column for column in labels if column in frame]].copy()
    if 'feasible_alphas' in table:
        table['feasible_alphas'] = table['feasible_alphas'].map(lambda x: 'Chưa tìm thấy' if pd.isna(x) or not str(x).strip() else x)
    for column in percents:
        if column in table:
            table[column] = table[column].map(_percent)
    for column in pp:
        if column in table:
            table[column] = table[column].map(lambda x: 'Không xác định' if pd.isna(x) else f'{float(x)*100:.2f} đpt')
    st.dataframe(table.rename(columns=labels), width='stretch', hide_index=True)


def _plot(fig, height=330):
    fig.update_layout(height=height, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                      font=dict(family='Segoe UI,Arial,sans-serif', color=INK, size=12),
                      margin=dict(l=10, r=15, t=35, b=35),
                      legend=dict(orientation='h', y=1.15, yanchor='bottom'), hoverlabel=dict(bgcolor='white', font_color=INK))
    fig.update_yaxes(gridcolor='#dfe6ef', zeroline=False, automargin=True)
    fig.update_xaxes(showgrid=False, automargin=True)
    st.plotly_chart(fig, width='stretch', theme=None, config={'displayModeBar': False, 'responsive': True})


def results_page():
    st.html('<div class="step-tag">03 / ĐỌC KẾT QUẢ, CHỌN ĐỦ ĐIỀU KIỆN</div>')
    st.markdown('## Với mỗi T, α nào đáp ứng cả hai mục tiêu?')
    st.write('Tìm toàn bộ mức α khả thi trong lưới đã chạy. Một mức tốt ở điều kiện trung bình chưa đủ để đáp ứng ở mọi điều kiện.')
    result = current_result()
    if result is None:
        st.button('Chuyển đến phần chạy khảo sát →', on_click=_navigate, args=('Mô phỏng nhiều lượt',), key='empty_batch_next')
        return
    _config_label(result)
    cells = result['cells']
    if cells.empty:
        st.info('Bộ chạy này chưa có ô kết quả. Hãy chạy lại bộ kịch bản hợp lệ.')
        return
    cfg = result['config']
    _matrix(cells, cfg['thresholds'], cfg['alphas'])
    st.markdown('### Mở chi tiết một ô')
    a, b = st.columns(2)
    if st.session_state.get('batch_detail_T') not in cfg['thresholds']:
        st.session_state['batch_detail_T'] = cfg['thresholds'][0]
    if st.session_state.get('batch_detail_alpha') not in cfg['alphas']:
        st.session_state['batch_detail_alpha'] = cfg['alphas'][min(2, len(cfg['alphas'])-1)]
    threshold = a.selectbox('Ngưỡng T cần phân tích', cfg['thresholds'], format_func=lambda x: f'{_fmt(x)} VP', key='batch_detail_T')
    alpha = b.selectbox('Giới hạn α cần phân tích', cfg['alphas'], key='batch_detail_alpha')
    cell = cells[(cells.threshold == threshold) & (cells.alpha.astype(str) == str(alpha))].iloc[0]
    a, b, c = st.columns(3)
    a.metric('R thấp nhất qua các điều kiện', _percent(cell.worst_R))
    b.metric('L cao nhất · điểm phần trăm', 'Không xác định' if pd.isna(cell.worst_L) else f'{cell.worst_L*100:.2f}')
    c.metric('Kịch bản đạt đồng thời', f'{int(cell.n_joint)}/{int(cell.n_scenarios)}')
    if cell['status'] == 'gray':
        st.warning(f'{int(cell.n_scenarios)-int(cell.n_defined)} kịch bản có R không xác định vì M0 không có lượt ví lớn quyết định. '
                   'Chưa đủ điều kiện kết luận mức α này có đáp ứng toàn bộ lưới hay không.')
    scenarios = result['scenario_results']
    selected = scenarios[(scenarios.threshold == threshold) & (scenarios.alpha.astype(str) == str(alpha))]
    _present_table(selected, {'concentration':'Tập trung','participation':'Tham gia','response':'Phản ứng',
        'n':'Đề xuất','m0_pass_rate':'Thông qua M0','qc1_pass_rate':'Thông qua QC1',
        'm0_pivotal_rate':'Quyết định M0','qc1_pivotal_rate':'Quyết định QC1','R':'Giảm R', 'L':'Mất L',
        'blocked':'Bị chặn','new_pivotal':'Phụ thuộc mới','lost_pivotal_blocked':'Mất phụ thuộc do chặn',
        't_available_ratio':'T / VP khả dụng','t_participating_ratio':'T / VP tham gia TB','joint':'Đạt cả hai'},
        percents=['m0_pass_rate','qc1_pass_rate','m0_pivotal_rate','qc1_pivotal_rate','R','t_available_ratio','t_participating_ratio'], pp=['L'])
    with st.expander('Độ ổn định qua seed và khoảng bất định 95%'):
        _present_table(selected, {'concentration':'Tập trung','participation':'Tham gia','response':'Phản ứng','n_seeds':'Seed',
            'R_low':'R · cận dưới','R_high':'R · cận trên','L_low':'L · cận dưới','L_high':'L · cận trên',
            'seed_joint_fraction':'Tỷ lệ seed đạt cả hai','mc_supported':'Cận Monte Carlo đạt','identity_changed':'Lượt đổi ví lớn'},
            percents=['R_low','R_high','seed_joint_fraction'], pp=['L_low','L_high'])
        st.caption('Ước lượng bootstrap ghép cặp theo seed. Tỷ lệ seed đạt được tính trên toàn bộ seed, kể cả seed có R không xác định. '
                   'Màu ma trận dùng ước lượng điểm; không thay thế bởi trung bình CI hay khẳng định kiểm định chính sách H3. '
                   '“Đổi ví lớn” chỉ có thể xuất hiện khi giả định phản ứng làm thay đổi quần thể tham gia.')
    st.markdown('### Tất cả phương án theo từng ngưỡng')
    _present_table(result['recommendations'], {'threshold':'Ngưỡng T (VP)','feasible_alphas':'Các α khả thi trong lưới',
        'n_feasible':'Số mức khả thi','n_undefined_cells':'Ô chưa đủ điều kiện','n_scenarios':'Điều kiện / ô',
        'stability':'Ổn định Monte Carlo','conclusion':'Kết luận'})
    st.caption('Các α được liệt kê là những điểm rời rạc đã chạy; không suy ra toàn bộ khoảng giữa chúng cũng khả thi. Không dùng điểm tổng hợp để ép chọn một mức tối ưu.')
    _conclusions(result)
    st.markdown(f'### Đọc sự đánh đổi tại T = {_fmt(threshold)} VP')
    selected_cells = cells[cells.threshold == threshold].copy()
    selected_cells['_alpha_value'] = selected_cells.alpha.map(lambda x: float(Fraction(str(x))))
    selected_cells = selected_cells.sort_values('_alpha_value', ascending=False)
    a, b = st.columns(2)
    with a:
        fig = go.Figure()
        for field, name, color, dash in [('mean_m0_pass_rate','Thông qua M0',BLUE,'dash'),
                 ('mean_qc1_pass_rate','Thông qua QC1',BLUE,'solid'),('mean_m0_pivotal_rate','Quyết định M0',PURPLE,'dash'),
                 ('mean_qc1_pivotal_rate','Quyết định QC1',PURPLE,'solid')]:
            fig.add_scatter(x=selected_cells.alpha, y=selected_cells[field]*100, mode='lines+markers', name=name,
                            line=dict(color=color,dash=dash,width=2))
        fig.update_yaxes(title='Tỷ lệ đề xuất (%)', range=[0, 105])
        fig.update_xaxes(title='Giới hạn α · giảm dần')
        _plot(fig)
        st.caption('Các đường là trung bình bằng trọng số giữa các điều kiện. Chỉ dùng để mô tả xu hướng; tính khả thi vẫn yêu cầu mọi điều kiện đạt.')
    with b:
        defined = selected_cells.dropna(subset=['worst_R','worst_L'])
        fig = go.Figure()
        fig.add_scatter(x=defined.worst_L*100, y=defined.worst_R*100, text=defined.alpha, mode='markers+text',
                        textposition='top center', name='Từng mức α', marker=dict(size=12,color=[STATUS.get(s,STATUS['gray'])[1] for s in defined.status]))
        fig.add_hline(y=20, line_dash='dash', line_color=PURPLE, annotation_text='H1: R ≥ 20%', annotation_position='top right')
        fig.add_vline(x=5, line_dash='dash', line_color=BLUE, annotation_text='H2 đại diện: L ≤ 5 đpt', annotation_position='bottom right')
        fig.update_xaxes(title='Mất thông qua cao nhất L (điểm phần trăm)')
        fig.update_yaxes(title='Giảm phụ thuộc thấp nhất R (%)')
        fig.update_layout(showlegend=False)
        _plot(fig)
        st.caption('Vùng đáp ứng nằm trên đường ngang và bên trái đường dọc. Không vẽ những mức có R chưa xác định.')
    _download(result, key='result')
    st.button('Tiếp theo: một đề xuất thật của DAO →', on_click=_navigate, args=('Đối chiếu thực tế',), key='result_next', type='primary')


def conclusion_page():
    from .engine import ALPHAS, replay_history
    st.html('<div class="step-tag">05 / ĐÓNG GÓP VÀ GIỚI HẠN</div>')
    st.markdown('## Giới hạn mỗi ví có giải quyết được bài toán?')
    st.write('QC1 có thể làm giảm tính quyết định của ví lớn, nhưng cũng có thể chặn đề xuất hoặc tạo phụ thuộc mới. Kết luận phải giữ cả hai mặt của sự đánh đổi.')
    result = current_result()
    if result is not None:
        _config_label(result)
        _conclusions(result)
        st.markdown('### Khảo sát mở rộng trả lời được điều gì?')
        _present_table(result['recommendations'], {'threshold':'Ngưỡng T (VP)','feasible_alphas':'α khả thi đã khảo sát',
            'conclusion':'Kết luận trong mô hình giả định','stability':'Độ ổn định qua seed'})
    st.markdown('### Đối chiếu với 133 đề xuất lịch sử')
    historical = []
    for alpha in ALPHAS:
        summary = replay_history(alpha)['summary']
        n, b = summary['n'], summary['m0_pivotal']
        historical.append(dict(alpha=alpha, n=n, pass_m0=summary['m0_pass'], pass_qc1=summary['qc1_pass'],
            pivotal_m0=b,pivotal_qc1=summary['qc1_pivotal'],R=1-summary['qc1_pivotal']/b if b else float('nan'),
            L=(summary['m0_pass']-summary['qc1_pass'])/n if n else float('nan'),blocked=summary['blocked'],new=summary['new_pivotal']))
    hist = pd.DataFrame(historical)
    _present_table(hist, {'alpha':'α','pass_m0':'Thông qua M0','pass_qc1':'Thông qua QC1','pivotal_m0':'Ví quyết định M0',
        'pivotal_qc1':'Ví quyết định QC1','R':'Giảm R','L':'Mất L','blocked':'Bị chặn','new':'Phụ thuộc mới'}, percents=['R'],pp=['L'])
    feasible = hist[(hist.R >= .2-1e-12) & (hist.L <= .05+1e-12)]
    if feasible.empty:
        st.warning('Trong sáu mức α và mẫu lịch sử gộp này, không có mức đồng thời đạt H1 và chỉ tiêu đại diện H2. '
                   'Đây là kết quả trên phạm vi đã kiểm tra, không chứng minh rằng mọi chính sách giới hạn đều bất khả thi.')
    else:
        st.info('Các mức đạt đồng thời trên mẫu lịch sử gộp: ' + ', '.join(feasible.alpha) + '. Kết quả gộp chưa chứng minh ổn định ở từng nhóm.')
    st.html('<div class="evidence-boundary"><div class="eyebrow">KẾT LUẬN CHÍNH SÁCH</div>'
            '<h3>Chưa đủ bằng chứng xác định α tối ưu cho Decentraland DAO.</h3>'
            '<p>Thiếu nhãn độc lập cho đề xuất bình thường; bằng chứng lịch sử mới ở cấp B; mô hình hành vi V3 chưa vượt đầy đủ các cổng kiểm định. '
            'Khảo sát T × α mới là phần mở rộng mô phỏng giả định, không nâng mức bằng chứng này.</p></div>')
    with st.expander('Giải thích đóng góp và hướng cập nhật báo cáo'):
        st.markdown('1. **Đóng góp:** tách đa số theo VP gốc khỏi ngưỡng đóng góp; kiểm tra rút đúng ví; cho thấy cả phụ thuộc mới và việc mất phụ thuộc do bị chặn.\n'
                    '2. **Ứng dụng:** công cụ sàng lọc phương án theo ngưỡng và điều kiện, có cấu hình và đầu ra tái lập; chưa phải khuyến nghị triển khai.\n'
                    '3. **Phần mở rộng mới:** ghi riêng thiết kế T × α, quần thể tổng hợp, hạt giống, nguồn ngẫu nhiên chung và bất định Monte Carlo; không ghi đè kết quả V3 đóng băng.\n'
                    '4. **Cần bổ sung:** nhãn đề xuất bình thường độc lập, căn cứ quy tắc gắn chính xác với từng triển khai, mô hình hành vi vượt kiểm định ngoài mẫu và khảo sát liên tục khi có đủ căn cứ.')
    st.markdown('### Trình bày trong 5–7 phút')
    st.markdown('**1 phút** mở ví dụ và rút ví → **1 phút** giải thích cấu hình khảo sát → **2 phút** đọc ma trận, một ô và sự đánh đổi '
                '→ **1–2 phút** kiểm tra đề xuất thật → **1 phút** kết luận đúng phạm vi bằng chứng.')
    st.button('Quay lại khám phá cơ chế', on_click=_navigate, args=('Khám phá cơ chế',), key='conclusion_home')

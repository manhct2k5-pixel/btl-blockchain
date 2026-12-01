"""A traceable real proposal, with clearly hypothetical QC1 counterfactuals."""
from __future__ import annotations

import html
from datetime import datetime, timezone
import pandas as pd
import streamlit as st

from .engine import ALPHAS, export_json, lesson_snapshot


def _esc(value):
    return html.escape(str(value))


def _fmt(value):
    number = float(value)
    return f'{number:,.0f}' if abs(number-round(number)) < 1e-9 else f'{number:,.2f}'


def _flag(value):
    return 'Có' if bool(value) else 'Không'


def _time(value):
    try:
        stamp = datetime.fromisoformat(str(value).replace('Z', '+00:00'))
        stamp = stamp.replace(tzinfo=timezone.utc) if stamp.tzinfo is None else stamp.astimezone(timezone.utc)
        return stamp.strftime('%d/%m/%Y %H:%M UTC')
    except ValueError:
        return str(value)


def _navigate(page):
    st.session_state['demo_page'] = page


@st.cache_data(show_spinner=False)
def _featured():
    from .cases import get_featured_case
    return get_featured_case()


def _reset_withdraw():
    st.session_state['case_withdraw'] = False


def case_page(advanced_page, wallet_stage, tally, explanation, alpha_label):
    st.html('<div class="step-tag">04 / KIỂM TRA TRÊN MỘT ĐỀ XUẤT THẬT</div>')
    st.markdown('## Từ phiếu lịch sử đến phản thực tế QC1')
    st.write('Đề xuất và lá phiếu là dữ liệu thật. Việc áp dụng QC1 dưới đây là giả định: giữ nguyên VP và lựa chọn, chỉ thay cách tính ngưỡng.')
    try:
        example = _featured()
    except (ImportError, OSError, ValueError, KeyError) as exc:
        st.warning('Chưa đọc được hồ sơ đề xuất minh họa. Bạn vẫn có thể kiểm tra phần đối chiếu lịch sử nâng cao dưới đây.')
        with st.expander('Chi tiết hồ sơ'):
            st.code(str(exc))
        with st.expander('Nâng cao · Đối chiếu toàn bộ 133 đề xuất', expanded=True):
            advanced_page()
        return
    card, meta = example['card'], example['metadata']
    base = lesson_snapshot(card, '1/3')
    j = base['whale_index']
    whale_vp = card['weights'][j] if j is not None else 0
    decision = base['before']['M0']
    st.html(f'<article class="case-heading"><div class="eyebrow">{_esc(str(card["type"]).upper())} · PHIẾU LỊCH SỬ CẤP B</div>'
            f'<h3>{_esc(meta.get("title", card["id"]))}</h3>'
            f'<p>{_esc(_time(meta.get("start_iso", str(card.get("start", "")))))} → {_esc(_time(meta.get("end_iso", str(card.get("end", "")))))}</p></article>')
    a, b, c = st.columns(3)
    a.metric('Ngưỡng T theo quy tắc lịch sử', _fmt(card['threshold'])+' VP')
    b.metric('Ví tham gia trong phiếu gốc', str(len(card['weights'])))
    c.metric('VP của ví lớn nhất', _fmt(whale_vp))
    a, b, c = st.columns(3)
    a.metric('VP Thuận · giữ nguyên khi xét đa số', _fmt(decision['raw_yes']))
    b.metric('VP Chống · giữ nguyên khi xét đa số', _fmt(decision['raw_no']))
    c.metric('M0 tính lại từ phiếu', 'Thông qua' if decision['passed'] else 'Không thông qua')
    st.caption('Trạng thái hồ sơ gốc: ' + str(meta.get('official_status', card.get('official_status','Chưa xác định'))) +
               '. Trạng thái hành chính / thực thi và kết quả kiểm tra phiếu M0 là các trường khác nhau.')
    with st.expander('Nội dung đề xuất, ID và nguồn kiểm chứng'):
        st.markdown('**Nội dung gốc của đề xuất**')
        st.markdown(str(meta.get('body','Chưa có nội dung lưu ngoại tuyến.')), unsafe_allow_html=False)
        st.markdown('**Snapshot ID**')
        st.code(card['id'], language=None)
        if j is not None:
            st.markdown('**Đúng ví được dùng trong phép thử rút phiếu**')
            st.code(card['wallet_ids'][j], language=None)
        urls = [(meta.get('snapshot_url'), 'Mở đề xuất trên Snapshot'),
                (meta.get('governance_url'), 'Mở hồ sơ trên Decentraland Governance')]
        for url, title in urls:
            if url and str(url).startswith('https://'):
                st.link_button(title, str(url))
        st.markdown('**Căn cứ ngưỡng và giới hạn bằng chứng**')
        st.write(meta.get('rule_note', card.get('rule_id','Quy tắc theo thời kỳ trong dữ liệu V3.')))
        for index, source in enumerate(meta.get('rule_sources', []), 1):
            if isinstance(source, dict):
                url = source.get('url')
                title = source.get('title',f'Nguồn quy tắc {index}')
            else:
                url, title = source, f'Nguồn quy tắc {index}'
            if url and str(url).startswith('https://'):
                st.link_button(title, str(url))
        st.caption('Cấp B: quy tắc theo thời kỳ có căn cứ, chưa gắn chắc chắn cấu hình triển khai với từng đề xuất như cấp A. '
                   'VP là điểm quyền biểu quyết đã ghi nhận; không cộng thêm số dư hoặc quyền ủy quyền lần nữa.')
    st.markdown('### Giữ đúng ví gốc. Đổi α. Rút cùng lá phiếu.')
    a, b = st.columns([1, 2])
    alpha = a.selectbox('Giới hạn α trên đề xuất thật', list(ALPHAS), index=2, format_func=alpha_label, key='case_alpha', on_change=_reset_withdraw)
    withdrawal = b.toggle('Rút đúng ví lớn nhất trong cả M0 và QC1', key='case_withdraw', disabled=j is None)
    b.caption('Danh tính ví được xác định từ phiếu gốc và giữ cố định qua mọi mức α. Không chọn ví lớn thứ hai sau khi rút.')
    snapshot = lesson_snapshot(card, alpha, j if withdrawal else None)
    st.session_state['case_snapshot'] = snapshot
    wallet_stage(snapshot, 'Những lá phiếu của đề xuất thật', historical=True, limit=5)
    tally(snapshot)
    explanation(snapshot)
    st.markdown('### Cả sáu mức α trên cùng đề xuất')
    analysis = example['analysis'].copy()
    columns = {'alpha':'α','m0_pass':'M0 đủ phiếu','qc1_pass':'QC1 đủ phiếu','m0_without':'M0 sau rút ví',
               'qc1_without':'QC1 sau rút ví','effective_yes':'VP tính QC1','without_effective_yes':'VP QC1 sau rút',
               'm0_pivotal':'Ví quyết định M0','qc1_pivotal':'Ví quyết định QC1','blocked':'Bị chặn','new_pivotal':'Phụ thuộc mới'}
    view = analysis[[c for c in columns if c in analysis]].copy()
    for column in ['m0_pass','qc1_pass','m0_without','qc1_without']:
        if column in view:
            view[column] = view[column].map(lambda flag: 'Thông qua' if flag else 'Không qua')
    for column in ['m0_pivotal','qc1_pivotal','blocked','new_pivotal']:
        if column in view:
            view[column] = view[column].map(_flag)
    st.dataframe(view.rename(columns=columns), width='stretch', hide_index=True,
        column_config={'VP tính QC1':st.column_config.NumberColumn(format='%.2f'), 'VP QC1 sau rút':st.column_config.NumberColumn(format='%.2f')})
    st.caption('Một đề xuất có thể vẫn thông qua nhưng bắt đầu phụ thuộc vào ví lớn; ở α thấp hơn, phụ thuộc có thể biến mất chỉ vì đề xuất đã bị chặn. '
               'Không suy ra α tối ưu toàn DAO từ ví dụ này.')
    with st.expander('Đối chiếu mô phỏng khi giữ VP và T của đề xuất thật'):
        st.write(example.get('comparison_note','Mô phỏng thay đổi hành vi theo giả định; không phải dự báo kết quả biểu quyết lịch sử.'))
        matched = example['matched'].copy()
        labels = {'alpha':'α','m0_pass_rate':'Thông qua M0','qc1_pass_rate':'Thông qua QC1',
                  'm0_pivotal_rate':'Ví quyết định M0','qc1_pivotal_rate':'Ví quyết định QC1','n':'Lượt mô phỏng',
                  'seed_count':'Seed','assumption':'Giả định'}
        matched_view = matched[[c for c in labels if c in matched]].copy()
        for column in ['m0_pass_rate','qc1_pass_rate','m0_pivotal_rate','qc1_pivotal_rate']:
            if column in matched_view:
                matched_view[column] = matched_view[column].map(lambda x: f'{float(x)*100:.1f}%')
        st.dataframe(matched_view.rename(columns=labels), width='stretch', hide_index=True)
        st.caption('Khác biệt là có thể dự kiến: lịch sử là một bộ phiếu đã quan sát, mô phỏng là nhiều lượt có lựa chọn và sự tham gia giả định. '
                   'Dùng VP đã quan sát để khởi tạo không đồng nghĩa mô hình đã được kiểm định ngoài mẫu.')
    a, b = st.columns(2)
    a.download_button('Tải phép tính tất cả α · CSV', analysis.to_csv(index=False).encode('utf-8-sig'),
                       'real_case_alpha_replay.csv','text/csv',key='case_csv',width='stretch')
    b.download_button('Tải hồ sơ và giả định · JSON', export_json(example), 'real_case_evidence.json',
                       'application/json',key='case_json',width='stretch')
    with st.expander('Nâng cao · Đối chiếu toàn bộ 133 đề xuất'):
        advanced_page()
    st.button('Tiếp theo: kết luận và giới hạn nghiên cứu →', on_click=_navigate,
              args=('Kết luận nghiên cứu',), key='case_next', type='primary')

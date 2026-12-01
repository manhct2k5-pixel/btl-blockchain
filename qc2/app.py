"""Streamlit entry point for explicit QC2 networks; supports standalone or embedded mode."""
from __future__ import annotations

import json
from pathlib import Path
import sys

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from qc2.simulator import generate_world, simulate, split_attacker


def _render_saved_results() -> None:
    qc2_art = ROOT / 'artifacts/qc2'
    if not qc2_art.exists():
        st.info('Chưa có kết quả đã lưu trong `artifacts/qc2/`. Chạy `python project.py qc2` để tạo.')
        return

    main_summary = qc2_art / 'main/summary.csv'
    sybil_summary = qc2_art / 'sybil/summary.csv'
    if main_summary.exists():
        st.subheader('Bảng tổng hợp thí nghiệm chính (`artifacts/qc2/main/summary.csv`)')
        st.dataframe(pd.read_csv(main_summary), width='stretch', hide_index=True)

    if sybil_summary.exists():
        with st.expander('Bảng kịch bản Sybil (`artifacts/qc2/sybil/summary.csv`)'):
            st.dataframe(pd.read_csv(sybil_summary), width='stretch', hide_index=True)

    figures = [
        ('Các chỉ số theo trần ủy quyền', qc2_art / 'main/a_metrics_by_cap.png'),
        ('Tập trung quyền lực và tham gia', qc2_art / 'main/b_concentration_participation.png'),
        ('Độ nhạy theo phản ứng người bị trả VP', qc2_art / 'main/c_reaction_sensitivity.png'),
        ('So sánh QC1 và QC2', qc2_art / 'comparison/d_qc1_qc2.png'),
        ('Kịch bản tấn công chia ví Sybil', qc2_art / 'comparison/e_sybil.png'),
    ]
    available = [(label, path) for label, path in figures if path.exists()]
    if available:
        st.subheader('Biểu đồ kết quả QC2 đã xuất')
        cols = st.columns(2)
        for idx, (label, path) in enumerate(available):
            with cols[idx % 2]:
                st.image(str(path), caption=label, width='stretch')


def main(embedded: bool = False) -> None:
    if not embedded:
        st.set_page_config(page_title='QC2 · Giới hạn VP ủy quyền', page_icon='◈', layout='wide')

    st.title('QC2 · Giới hạn VP ủy quyền mỗi ví nhận')
    st.caption('Mạng tổng hợp có nguồn giả định rõ ràng. Áp trần trước snapshot; không suy cạnh ủy quyền từ tổng VP lịch sử.')
    config = json.loads((ROOT / 'qc2/config.example.json').read_text(encoding='utf-8'))

    with st.sidebar:
        st.header('Cấu hình thí nghiệm QC2')
        enabled = st.checkbox('Bật QC2', value=True, key='qc2_enabled')
        cap = st.selectbox(
            'Trần / ngưỡng thông qua',
            [1, .5, .33, .25, .2],
            index=2,
            format_func=lambda x: f'{x:.0%}' + (' · tắt QC2' if x == 1 else ''),
            key='qc2_cap',
        )
        policy = st.selectbox('Chính sách trả VP', ['pro_rata', 'latest_first', 'largest_first'], key='qc2_policy')
        name = st.selectbox('Phản ứng người bị trả', list(config['experiment']['reactions']), key='qc2_reaction')
        reaction = config['experiment']['reactions'][name]
        st.caption(f'Tự bỏ phiếu / ủy quyền lại / không tham gia: {reaction}')
        qc1_enabled = st.checkbox('Kết hợp QC1', value=False, key='qc2_with_qc1')
        qc1_cap = st.selectbox('QC1: trần đóng góp vào ngưỡng', [.5, .25, .2], index=1, key='qc2_qc1_cap') if qc1_enabled else None
        sybil = st.checkbox('Kịch bản Sybil', value=False, key='qc2_sybil')
        k = st.selectbox('Số ví cùng chủ', [1, 2, 5], key='qc2_sybil_k') if sybil else 1
        delegated_share = st.selectbox('Tỷ trọng nguồn ủy quyền', [.574, .901], format_func=lambda x: f'{x:.1%}', key='qc2_delegated_share')
        seed = st.number_input('Seed cố định', min_value=0, value=4302027, step=1, key='qc2_seed')
        threshold = st.number_input('Ngưỡng thông qua (VP)', min_value=1, value=1000000, step=100000, key='qc2_threshold')
        seeds = st.number_input('Số seed độc lập', min_value=1, max_value=100, value=30, step=1, key='qc2_seeds')
        run = st.button('Chạy cấu hình QC2', type='primary', key='qc2_run_btn')

    st.write('QC2 cắt phần VP **nhận ủy quyền** vượt trần; VP tự có giữ nguyên. QC1 giới hạn đóng góp Yes vào ngưỡng, còn đa số Yes > No dùng VP đầy đủ.')
    st.info('100% là ký hiệu baseline tắt QC2. Xác suất tự tham gia mặc định 0,75; người nhận tham gia 0,9; đây là giả định, có thể sửa trong config JSON.')

    tabs = st.tabs(['Thí nghiệm tương tác', 'Kết quả thực nghiệm đã lưu'])
    with tabs[0]:
        if run:
            config['world'].update(proposal_threshold=int(threshold), delegated_share=delegated_share)
            rows = []
            progress = st.progress(0)
            for i in range(int(seeds)):
                world = split_attacker(generate_world(int(seed) + i, config), k)
                for p in range(world.proposal_count):
                    row = simulate(
                        world,
                        p,
                        enabled=enabled,
                        delegation_cap=cap,
                        return_policy=policy,
                        reaction=reaction,
                        qc1_cap=qc1_cap,
                    )
                    rows.append(dict(seed=int(seed) + i, proposal=p, **row))
                progress.progress((i + 1) / int(seeds))
            config.update(
                enabled=enabled,
                delegation_cap=cap,
                return_policy=policy,
                reaction=reaction,
                qc1_cap=qc1_cap,
                sybil_enabled=sybil,
                sybil_k=k,
            )
            config['experiment'].update(first_seed=int(seed), seeds=int(seeds))
            st.session_state['qc2_result'] = dict(rows=rows, settings=config)

        result = st.session_state.get('qc2_result')
        if result:
            st.subheader('Kết quả lần chạy đã lưu')
            st.json(result['settings'], expanded=False)
            frame = pd.DataFrame(result['rows'])
            estimates = frame.groupby('seed').mean(numeric_only=True)
            a, b, c, d = st.columns(4)
            a.metric('Top1 / VP tham gia', f'{estimates.top1_share.mean():.2%}')
            b.metric('Nakamoto (>50%)', f'{estimates.nakamoto.mean():.2f}')
            c.metric('VP tham gia / nguồn', f'{estimates.participation_share.mean():.2%}')
            d.metric('VP mất do phần bị trả / nguồn', f'{estimates.lost_vp_share.mean():.2%}')
            st.bar_chart(
                estimates[['threshold_reached', 'proposal_passed']].mean().rename(
                    index={'threshold_reached': 'Đạt ngưỡng', 'proposal_passed': 'Thông qua'}
                )
            )
            st.caption('Đạt ngưỡng: đóng góp Yes ≥ ngưỡng. Thông qua: thêm điều kiện Yes > No. Đơn vị biểu đồ là tỷ lệ 0–1.')
            st.dataframe(frame, width='stretch', hide_index=True)
            st.download_button(
                'Tải CSV từng đề xuất',
                frame.to_csv(index=False).encode('utf-8-sig'),
                file_name='qc2_proposal_results.csv',
                mime='text/csv',
            )
            st.download_button(
                'Tải cấu hình đã chạy',
                json.dumps(result['settings'], indent=2),
                file_name='qc2_settings.json',
                mime='application/json',
            )
        else:
            st.caption('Chọn tham số ở thanh bên trái và nhấn "Chạy cấu hình QC2" để mô phỏng trực tiếp.')

    with tabs[1]:
        _render_saved_results()

    st.divider()
    st.write('Báo cáo nhiều cấu hình: `python project.py qc2`. CSV và hình trong `artifacts/qc2/main/`. Chi phí tấn công tiền tối thiểu để trống do chưa có mô hình tối ưu và giá.')


if __name__ == '__main__':
    main(embedded=False)

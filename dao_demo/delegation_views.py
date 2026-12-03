"""Persistent QC2 network workbench; every visual comes from a model snapshot."""
from __future__ import annotations

from fractions import Fraction
from pathlib import Path
import html
import json
import math

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from qc2.dynamic import DynamicDAO, Policy, make_world, compare_mechanisms, policy_assessment

ROOT = Path(__file__).resolve().parents[1]
INK, TEAL, ORANGE = '#14213d', '#087e8b', '#c66a18'
PHASES = {'allocation': 'Phân bổ trước snapshot', 'vote': 'Chốt quyền & bỏ phiếu', 'feedback': 'Quan sát & thích ứng'}
EVENTS = {'redelegate': 'Chuyển đại diện', 'policy_change': 'Đổi chính sách', 'withdraw': 'Rút ủy quyền',
          'over_capacity': 'Vượt sức chứa', 'return': 'Trả về chủ VP', 'self_vote_option': 'Chọn tự bỏ phiếu',
          'no_capacity': 'Hết sức chứa', 'abstain': 'Chọn không tham gia', 'snapshot': 'Chốt mạng',
          'absent': 'Đại diện vắng mặt', 'tally': 'Kiểm phiếu', 'trust': 'Cập nhật tin cậy'}
REASONS = {'Chosen alternative with remaining capacity': 'Chọn đại diện thay thế còn sức chứa',
           'Policy committed before next voting snapshot': 'Chốt chính sách trước snapshot của vòng kế',
           'Review of observed delegate reliability': 'Đánh giá lại hoạt động đã quan sát của đại diện',
           'Incoming delegation exceeds C_D': 'Tổng VP nhận ủy quyền vượt C_D',
           'Excess returned to original owner before snapshot': 'Trả phần vượt về đúng chủ VP trước snapshot',
           'May self-vote, subject to participation draw': 'Chủ chọn tự bỏ; còn phụ thuộc quyết định tham gia',
           'All eligible alternatives full; VP retained uncast': 'Các đại diện thay thế đều đầy; chủ giữ VP nhưng không bỏ',
           'Owner chooses not to cast returned VP this round': 'Chủ chọn không bỏ phần VP được trả trong vòng này',
           'Allocation frozen; no changes until next proposal': 'Chốt phân bổ; giữ nguyên đến hết đề xuất',
           'Delegate did not participate in this proposal': 'Đại diện không tham gia đề xuất này',
           'Passed': 'Thông qua', 'Rejected': 'Không thông qua'}
REACTIONS = {'Cơ sở · 40% tự bỏ / 30% chuyển / 30% nghỉ': (.4, .3, .3),
             'Thận trọng · 10% tự bỏ / 30% chuyển / 60% nghỉ': (.1, .3, .6),
             'Tích cực · 60% tự bỏ / 30% chuyển / 10% nghỉ': (.6, .3, .1)}
LABELS = {'M0': 'M0 · T₀, không trần', 'T_only': 'Chỉ đổi T',
          'Adaptive Delegation': 'Ủy quyền thích ứng', 'Combined': 'Kết hợp T + trần', 'QC1 reference': 'QC1 tham chiếu'}


def _percent(value):
    return 'Không xác định' if value is None or pd.isna(value) else f'{float(value)*100:.1f}%'


def _fmt(value):
    return f'{float(value):,.0f}'


def _reason(reason):
    if reason.startswith('Observed attendance; trust '):
        return 'Quan sát tham gia; tin cậy '+reason.removeprefix('Observed attendance; trust ')
    return REASONS.get(reason, reason)


def _capacity(value):
    return 'Không trần' if value is None or pd.isna(value) else _fmt(value)


def network_figure(snapshot):
    """Stable layout, one trace per actual edge and one trace of actual wallets.

    Metadata is intentionally retained for export and synchronization checks.
    Delegation is single-hop: arrow heads point to the receiving wallet.
    """
    nodes = sorted(snapshot['nodes'], key=lambda n: n['wallet'])
    positions = {}
    for role, radius in ((True, .48), (False, 1.0)):
        group = [n for n in nodes if bool(n['is_delegate']) == role]
        for i, node in enumerate(group):
            angle = 2*math.pi*i/max(len(group), 1) + math.pi/2
            positions[node['wallet']] = (radius*math.cos(angle), radius*math.sin(angle))
    fig = go.Figure()
    total = max(float(snapshot['total_vp']), 1)
    for edge in snapshot['edges']:
        x0, y0 = positions[edge['delegator']]
        x1, y1 = positions[edge['receiver']]
        width = .7 + 5*math.sqrt(float(edge['vp'])/total)
        label = f"{edge['delegator']} → {edge['receiver']}<br>{_fmt(edge['vp'])} VP"
        fig.add_trace(go.Scatter(x=[x0, x1], y=[y0, y1], mode='lines',
            line=dict(width=width, color='rgba(8,126,139,.35)'), name=edge['edge_id'],
            hovertemplate=html.escape(label).replace('&lt;br&gt;', '<br>')+'<extra></extra>',
            showlegend=False, meta=dict(kind='delegation', **edge)))
        fig.add_annotation(x=x0+(x1-x0)*.84, y=y0+(y1-y0)*.84,
            ax=x0+(x1-x0)*.63, ay=y0+(y1-y0)*.63, xref='x', yref='y', axref='x', ayref='y',
            text='', showarrow=True, arrowhead=2, arrowsize=.85, arrowwidth=max(width, 1),
            arrowcolor='rgba(8,126,139,.65)')
    colors, hover = [], []
    for n in nodes:
        colors.append('#16845a' if n.get('active') and n.get('choice') == 'YES'
                      else '#c44850' if n.get('active') and n.get('choice') == 'NO' else '#8695aa')
        capacity = 'Không trần' if n.get('capacity_remaining') is None else _fmt(n['capacity_remaining'])+' VP'
        hover.append(f"<b>{html.escape(n['wallet'])}</b><br>VP sở hữu: {_fmt(n['own_vp'])}"
            f"<br>Đã ủy quyền: {_fmt(n['delegated_vp'])}<br>Nhận ủy quyền: {_fmt(n['received_vp'])}"
            f"<br>Đang kiểm soát: {_fmt(n['available_vp'])}<br>Thực bỏ phiếu: {_fmt(n['cast_vp'])}"
            f"<br>Sức chứa còn: {capacity}")
    fig.add_trace(go.Scatter(x=[positions[n['wallet']][0] for n in nodes],
        y=[positions[n['wallet']][1] for n in nodes], mode='markers+text',
        text=[n['wallet'].replace('receiver_', 'ĐD ').replace('donor_', 'V ') if n['is_delegate'] else '' for n in nodes],
        textposition='top center', textfont=dict(size=10, color=INK),
        marker=dict(size=[10+48*math.sqrt(float(n['available_vp'])/total) for n in nodes],
            color=colors, symbol=['diamond' if n['is_delegate'] else 'circle' for n in nodes],
            line=dict(color='#fff', width=1.8)), hovertext=hover, hovertemplate='%{hovertext}<extra></extra>',
        name='Ví', showlegend=False, customdata=[n['wallet'] for n in nodes],
        meta=dict(kind='wallets', wallets=[n['wallet'] for n in nodes],
                  available_vp=[n['available_vp'] for n in nodes])))
    fig.update_layout(height=510, margin=dict(l=10, r=10, t=18, b=10),
        paper_bgcolor='#ffffff', plot_bgcolor='#ffffff', font=dict(family='Segoe UI', color=INK),
        xaxis=dict(visible=False, range=[-1.2, 1.2]),
        yaxis=dict(visible=False, range=[-1.2, 1.2], scaleanchor='x'), uirevision='dao-stable-network',
        meta=dict(round=snapshot['round'], phase=snapshot['phase'], total_vp=snapshot['total_vp']))
    return fig


def _policy(cfg):
    return Policy(name='Interactive', threshold=cfg['live_threshold'],
        cap_vp=cfg['cap_vp'] if cfg['cap_enabled'] else None, alpha=cfg['alpha'],
        response=cfg['response'], learning_rate=cfg['learning_rate'], feedback=cfg['feedback'],
        interactions=True, reaction=tuple(cfg['reaction']), participation_response=cfg['participation_response'])


def _configuration():
    sim = st.session_state.get('dlg_sim')
    with st.expander('Thiết lập mạng và chính sách', expanded=sim is None):
        st.caption('Các trường chỉ có hiệu lực khi bấm Khởi tạo hoặc Áp dụng. Đổi chính sách giữ nguyên mạng; áp dụng trước snapshot của vòng kế.')
        with st.form('dlg_config'):
            a, b, c = st.columns(3)
            seed = a.number_input('Seed', min_value=0, max_value=2**31-1, value=2026, step=1, key='dlg_seed')
            donors = b.number_input('Ví sở hữu nguồn', min_value=8, max_value=120, value=24, step=1, key='dlg_donors')
            receivers = c.number_input('Đại diện', min_value=6, max_value=24, value=8, step=1, key='dlg_receivers')
            a, b, c = st.columns(3)
            total = a.number_input('Tổng nguồn VP', min_value=1, value=4000000, step=100000, key='dlg_total')
            t0 = b.number_input('T₀ · ngưỡng đối chứng', min_value=1, value=1000000, step=50000, key='dlg_t0')
            tnew = c.number_input("T′ · ngưỡng thử nghiệm", min_value=1, value=600000, step=50000, key='dlg_tnew')
            a, b, c = st.columns(3)
            topology = a.selectbox('Mạng khởi đầu', ['concentrated', 'dispersed'],
                format_func=lambda x: 'Tập trung' if x == 'concentrated' else 'Phân tán', key='dlg_topology')
            participation = b.slider('Xác suất tham gia nền', 0., 1., .65, .05, key='dlg_participation')
            outage = c.checkbox('Đại diện lớn vắng ở đầu chuỗi', value=True, key='dlg_outage')
            a, b, c = st.columns(3)
            cap_enabled = a.checkbox('Bật trần VP nhận ủy quyền', value=False, key='dlg_cap_enabled')
            cap_mode = b.selectbox('Đơn vị hạn mức C_D', ['Tỷ lệ tổng nguồn', 'VP tuyệt đối'], key='dlg_cap_mode')
            cap_text = c.text_input('Giá trị C_D', value='0.05', help='Ví dụ 0.05 = 5% tổng nguồn; hoặc nhập số VP khi chọn VP tuyệt đối.', key='dlg_cap_text')
            a, b, c = st.columns(3)
            live_t = a.selectbox('Ngưỡng dùng cho mạng trực tiếp', ['T₀', 'T′'], key='dlg_live_t')
            alpha = b.text_input('Alpha_QC1 · đóng góp Yes', value='1', help='Độc lập với trần nhận ủy quyền C_D. Có thể nhập 1/3.', key='dlg_alpha')
            feedback = c.checkbox('Phản hồi hành vi qua vòng', value=True, key='dlg_feedback')
            a, b = st.columns(2)
            response = a.slider('Mức phản ứng đổi đại diện', 0., 1., .4, .05, key='dlg_response')
            learning = b.slider('Tốc độ cập nhật tin cậy', 0., 1., .3, .05, key='dlg_learning')
            reaction = st.selectbox('Phản ứng khi được trả VP', list(REACTIONS), key='dlg_reaction')
            participation_response = st.slider('Phản ứng tham gia với chính sách', -1., 1., 0., .1,
                help='Hệ số giả định: khảo sát cả giảm, không đổi và tăng tham gia.', key='dlg_participation_response')
            a, b = st.columns(2)
            initialize = a.form_submit_button('Khởi tạo mạng', type='primary', key='dlg_initialize')
            apply = b.form_submit_button('Áp dụng chính sách cho vòng kế', key='dlg_apply',
                disabled=sim is None or sim.phase != 'allocation' or st.session_state.get('dlg_running', False))
        if not (initialize or apply):
            return
        try:
            cap = Fraction(cap_text)
            if cap <= 0 or (cap_mode == 'Tỷ lệ tổng nguồn' and cap > 1):
                raise ValueError('C_D phải dương; tỷ lệ tổng nguồn không vượt 1.')
            cap_vp = cap*total if cap_mode == 'Tỷ lệ tổng nguồn' else cap
            if cap_vp.denominator != 1:
                raise ValueError('C_D phải quy đổi thành số VP nguyên.')
            alpha_value = Fraction(alpha)
            if not 0 < alpha_value <= 1:
                raise ValueError('Alpha_QC1 phải thuộc (0, 1].')
            cfg = dict(seed=int(seed), donors=int(donors), receivers=int(receivers), total_vp=int(total),
                threshold=int(t0), threshold_new=int(tnew), participation=float(participation),
                topology=topology, outage=bool(outage), cap_vp=int(cap_vp),
                cap_enabled=cap_enabled, alpha=str(alpha_value), response=response, learning_rate=learning,
                feedback=feedback, reaction=REACTIONS[reaction], participation_response=participation_response,
                live_threshold=int(t0 if live_t == 'T₀' else tnew))
            if initialize:
                world = make_world(**{k: cfg[k] for k in ('seed', 'donors', 'receivers', 'total_vp', 'threshold',
                    'participation', 'topology', 'outage')})
                new_sim = DynamicDAO(world, _policy(cfg), record=True)
                st.session_state['dlg_sim'] = new_sim
                st.session_state['dlg_world'] = world
                st.session_state['dlg_snapshots'] = [new_sim.snapshot()]
                st.session_state['dlg_history_index'] = 0
                st.session_state['dlg_running'] = False
                st.session_state.pop('dlg_comparison', None)
            else:
                old = st.session_state['dlg_committed']
                world_keys = ('seed', 'donors', 'receivers', 'total_vp', 'threshold', 'participation', 'topology', 'outage')
                if any(cfg[k] != old[k] for k in world_keys):
                    raise ValueError('Thông số quần thể đã đổi. Bấm Khởi tạo mạng để tạo môi trường mới; mạng đang chạy được giữ nguyên.')
                sim.set_policy(_policy(cfg))
                st.session_state.pop('dlg_comparison', None)
            st.session_state['dlg_committed'] = cfg
            st.session_state['dlg_error'] = None
            st.rerun()
        except (ValueError, TypeError, ZeroDivisionError) as exc:
            st.session_state['dlg_error'] = str(exc)


def _compact_snapshot(snapshot):
    """Bound replay memory only; full engine state and exports remain untouched."""
    return {**snapshot, 'events': snapshot['events'][-80:],
        'nodes': [{**node, 'history': node.get('history', [])[-10:]} for node in snapshot['nodes']],
        'replay_window': {'events_total': len(snapshot['events']), 'events_limit': 80, 'node_history_limit': 10}}


def _advance(sim, whole_round=False):
    start_round = sim.round
    while True:
        detached = sim.step()
        st.session_state['dlg_snapshots'].append(_compact_snapshot(detached if detached is not None else sim.snapshot()))
        st.session_state['dlg_snapshots'] = st.session_state['dlg_snapshots'][-61:]
        if not whole_round or sim.round > start_round:
            break


def _trajectory(rows):
    if not rows:
        st.info('Chạy pha bỏ phiếu để có số liệu đầu tiên. Mạng ban đầu là nguồn giả lập, chưa phải phiếu lịch sử.')
        return
    frame = pd.DataFrame(rows)
    charts = [(['available_hhi', 'cast_hhi'], 'HHI · kiểm soát và thực bỏ'),
              (['available_top1', 'participation_share'], 'Top 1 và tỷ lệ VP tham gia'),
              (['passed', 'pivotal'], 'Thông qua và ví tham chiếu quyết định'),
              (['redelegated_vp', 'returned_vp'], 'VP chuyển đại diện và được trả'),
              (['active_delegates', 'switches'], 'Đại diện hoạt động và lượt chuyển')]
    a, b = st.columns(2)
    for i, (columns, title) in enumerate(charts):
        with (a if i % 2 == 0 else b):
            fig = go.Figure()
            for column in columns:
                if column in frame:
                    fig.add_trace(go.Scatter(x=frame['round'], y=frame[column].astype(float), name=column,
                        mode='lines+markers', marker=dict(size=4)))
            if 'passed' in columns:
                fig.add_trace(go.Scatter(x=frame['round'], y=frame['passed'].expanding().mean(),
                    name='Tỷ lệ qua tích lũy', line=dict(dash='dot', color=TEAL)))
            fig.update_layout(title=title, height=260, margin=dict(l=10, r=10, t=40, b=20),
                font=dict(family='Segoe UI', color=INK), legend=dict(orientation='h', y=-.2),
                paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='#fff', xaxis_title='Vòng')
            st.plotly_chart(fig, width='stretch', theme=None, config={'displayModeBar': False})


def _actor(snapshot):
    nodes = snapshot['nodes']
    wallets = [n['wallet'] for n in nodes]
    if st.session_state.get('dlg_actor') not in wallets:
        st.session_state['dlg_actor'] = wallets[0]
    wallet = st.selectbox('Chọn ví để xem tác nhân', wallets, key='dlg_actor')
    node = next(n for n in nodes if n['wallet'] == wallet)
    st.markdown(f"**{html.escape(wallet)}** · {'Đại diện và chủ VP' if node['is_delegate'] else 'Chủ VP'}")
    st.dataframe(pd.DataFrame([{'Sở hữu VP': node['own_vp'], 'Đã ủy quyền': node['delegated_vp'],
        'Nhận ủy quyền': node['received_vp'], 'Đang kiểm soát': node['available_vp'],
        'Thực bỏ phiếu': node['cast_vp'], 'Sức chứa còn': _capacity(node['capacity_remaining'])}]),
        width='stretch', hide_index=True)
    st.caption('Cuộn ngang hoặc mở toàn màn hình bảng để xem đủ các cột VP.')
    st.caption(f"Xác suất tham gia hiện tại: {_percent(node['probability'])} · Chủ thể giả định: {node.get('controller', wallet)}")
    with st.expander('Tin cậy, đại diện có thể chọn và lịch sử tác nhân'):
        st.json({'trust': node.get('trust', {}), 'candidates': node.get('candidates', []),
                 'history': node.get('history', [])})


def _network_panel():
    sim = st.session_state.get('dlg_sim')
    if sim is None:
        st.info('Khởi tạo mạng để bắt đầu. Preset 32 ví cho thấy tập trung, vắng mặt và thay đổi quan hệ qua vòng.')
        return
    a, b, c, d, e = st.columns(5)
    if a.button('Một bước', key='dlg_step', disabled=st.session_state.get('dlg_running', False), width='stretch'):
        _advance(sim)
        st.rerun()
    if b.button('Một vòng', key='dlg_round', disabled=st.session_state.get('dlg_running', False), width='stretch'):
        _advance(sim, whole_round=True)
        st.rerun()
    if c.button('Chạy liên tục', key='dlg_start', disabled=st.session_state.get('dlg_running', False), width='stretch'):
        st.session_state['dlg_running'] = True
        st.rerun()
    if d.button('Tạm dừng', key='dlg_pause', disabled=not st.session_state.get('dlg_running', False), width='stretch'):
        st.session_state['dlg_running'] = False
        st.rerun()
    if e.button('Đặt lại', key='dlg_reset', width='stretch'):
        cfg = st.session_state['dlg_committed']
        sim = DynamicDAO(st.session_state['dlg_world'], _policy(cfg), record=True)
        st.session_state['dlg_sim'] = sim
        st.session_state['dlg_snapshots'] = [sim.snapshot()]
        st.session_state['dlg_history_index'] = 0
        st.session_state['dlg_running'] = False
        st.rerun()
    if st.session_state.get('dlg_running'):
        if sim.round >= 100:
            st.session_state['dlg_running'] = False
            st.rerun()
        _advance(sim)
    snapshot = sim.snapshot()
    st.session_state['dlg_snapshot'] = snapshot
    cfg = st.session_state['dlg_committed']
    cap = snapshot['policy'].get('cap_vp')
    st.html('<div class="method-note"><strong>MẠNG ĐANG CHẠY</strong><span>'
        f"Seed {cfg['seed']} · {_fmt(snapshot['total_vp'])} VP nguồn · {_fmt(snapshot['policy']['threshold'])} VP ngưỡng · "
        f"C_D: {'Không trần' if cap is None else _fmt(Fraction(str(cap)))+' VP'} · Alpha_QC1: {html.escape(str(snapshot['policy']['alpha']))}"
        '</span></div>')
    a, b, c, d = st.columns(4)
    a.metric('Vòng đã hoàn tất', str(sim.round))
    b.markdown('**Pha kế tiếp**')
    b.markdown(PHASES.get(sim.phase, sim.phase))
    last = snapshot.get('rounds', [])[-1:]
    c.metric('VP thực tham gia · gần nhất', _percent(last[0]['participation_share']) if last else 'Chưa bỏ phiếu')
    d.metric('Trạng thái', 'Đang chạy · tối đa 100 vòng' if st.session_state.get('dlg_running') else 'Tạm dừng')
    st.caption('1. Phân bổ → 2. Chốt quyền & bỏ phiếu → 3. Quan sát & thích ứng. Chính sách chỉ thay ở pha phân bổ trước snapshot. Cấu hình đầu: chưa bật trần; hãy chạy 2 vòng rồi bật trần và áp dụng.')
    history = st.session_state['dlg_snapshots']
    replay = st.checkbox('Xem lại trạng thái đã ghi', key='dlg_replay', disabled=st.session_state.get('dlg_running', False))
    if replay and len(history) > 1:
        selected = st.slider('Trạng thái theo thời gian', 0, len(history)-1, len(history)-1, key='dlg_history_index')
        snapshot = history[selected]
        st.caption(f"Đang xem bản ghi {selected}: hoàn tất {snapshot['round']} vòng; pha kế tiếp {PHASES.get(snapshot['phase'], snapshot['phase'])}.")
        st.caption('Cửa sổ xem lại giữ 61 pha gần nhất; mỗi bản ghi giữ tối đa 80 sự kiện và 10 mục lịch sử mỗi ví. '
            'Mô hình đang chạy và JSON tải xuống vẫn giữ toàn bộ nhật ký và lịch sử tác nhân.')
    left, right = st.columns([1.6, 1], gap='large')
    with left:
        st.plotly_chart(network_figure(snapshot), width='stretch', theme=None,
            config={'displayModeBar': False}, key='dlg_network_chart')
        st.caption('◆ Đại diện · ● Chủ VP · Kích thước = VP đang kiểm soát · Mũi tên = ủy quyền thực · Xanh: Thuận / Đỏ: Chống / Xám: chưa bỏ hoặc vắng mặt.')
    with right:
        _actor(snapshot)
        delegates = [n for n in snapshot['nodes'] if n['is_delegate']]
        st.markdown('**Sức chứa đại diện**')
        st.dataframe(pd.DataFrame([{'Đại diện': n['wallet'], 'Nhận VP': n['received_vp'],
            'Còn chỗ VP': _capacity(n['capacity_remaining'])} for n in delegates]), width='stretch', hide_index=True, height=245)
    st.markdown('### Nhật ký tương tác thực')
    events = pd.DataFrame(snapshot.get('events', []))
    if events.empty:
        st.caption('Chưa có sự kiện. Chạy bước phân bổ đầu tiên để quan sát xử lý VP.')
    else:
        columns = {'round': 'Vòng', 'phase': 'Pha', 'kind': 'Sự kiện', 'actor': 'Tác nhân',
                   'target': 'Đích', 'vp': 'VP', 'reason': 'Nguyên nhân'}
        display = events.tail(80).copy()
        display['phase'] = display['phase'].map(lambda x: PHASES.get(x, x))
        display['kind'] = display['kind'].map(lambda x: EVENTS.get(x, x))
        display['reason'] = display['reason'].map(_reason)
        st.dataframe(display.rename(columns=columns), width='stretch', hide_index=True, height=260)
        st.caption('Cuộn ngang hoặc mở toàn màn hình để xem VP và nguyên nhân. Bảng hiển thị 80 sự kiện gần nhất; JSON giữ toàn bộ mã và nhật ký gốc.')
        with st.expander('Đọc đầy đủ một sự kiện'):
            event_rows = events.tail(80).to_dict('records')
            event_indices = list(range(len(event_rows)))
            if st.session_state.get('dlg_event') not in event_indices:
                st.session_state['dlg_event'] = event_indices[-1]
            selected = st.selectbox('Sự kiện để xem chi tiết', event_indices, key='dlg_event',
                format_func=lambda i: f"Vòng {event_rows[i]['round']} · {EVENTS.get(event_rows[i]['kind'], event_rows[i]['kind'])} · {event_rows[i]['actor']}")
            event = event_rows[selected]
            st.write(f"Vòng {event['round']} · {PHASES.get(event['phase'], event['phase'])}")
            st.write(f"Tác nhân: {event['actor']} → {event['target'] or '—'} · {_fmt(event['vp'])} VP")
            st.write('Nguyên nhân: '+_reason(event['reason']))
    payload = {'configuration': cfg, 'snapshot': sim.snapshot()}
    st.session_state['dlg_export'] = json.dumps(payload, default=str, ensure_ascii=False, indent=2).encode('utf-8')
    st.download_button('Tải trạng thái, cấu hình và nhật ký JSON', st.session_state['dlg_export'],
        'dao_network_snapshot.json', 'application/json', key='dlg_download')
    with st.expander('Diễn biến các chỉ số theo vòng', expanded=bool(snapshot.get('rounds'))):
        _trajectory(snapshot.get('rounds', []))


def _comparison_table(rows):
    frame = pd.DataFrame(rows)
    frame['pareto'] = [bool(pd.notna(r['R']) and not any(
        pd.notna(s['R']) and s['R'] >= r['R'] and s['L'] <= r['L'] and (s['R'] > r['R'] or s['L'] < r['L'])
        for s in rows)) for r in rows]
    labels = {'mechanism': 'Cơ chế', 'n': 'Số vòng', 'm0_pass': 'Qua M0', 'passed': 'Qua phương án',
        'm0_pivotal': 'Pivotal M0', 'pivotal': 'Pivotal mới', 'R': 'R', 'L': 'L (đpt)',
        'blocked': 'Bị chặn', 'new_pass': 'Qua mới', 'genuine_relief': 'Giảm phụ thuộc vẫn qua',
        'new_pivotal': 'Phụ thuộc mới', 'pivotal_change': 'Δ pivotal', 'mean_participation': 'VP tham gia TB', 'pareto': 'Pareto trong mẫu'}
    view = frame[[c for c in labels if c in frame]].copy()
    if 'mechanism' in view:
        view['mechanism'] = view['mechanism'].map(lambda x: LABELS.get(x, x))
    for c in ('R', 'mean_participation'):
        if c in view:
            view[c] = view[c].map(_percent)
    if 'L' in view:
        view['L'] = view['L'].map(lambda x: f'{float(x)*100:.2f}')
    st.dataframe(view.rename(columns=labels), width='stretch', hide_index=True)
    return frame


def _comparisons():
    st.markdown('### Cùng quần thể, cùng môi trường, cùng nguồn ngẫu nhiên')
    st.write('M0, chỉ đổi T, ủy quyền thích ứng, cơ chế kết hợp và QC1 tham chiếu dùng cùng trạng thái khởi đầu. Rút đúng ví tham chiếu cố định; không phân phối lại VP sau rút phiếu.')
    if 'dlg_world' not in st.session_state:
        st.info('Khởi tạo mạng trước để khóa quần thể và cấu hình đối chứng.')
        return
    count = st.number_input('Số vòng liên tiếp cho đối chứng', 1, 100, 30, 1, key='dlg_compare_rounds')
    cfg = st.session_state['dlg_committed']
    st.caption(f"Cấu hình đã chốt: seed {cfg['seed']}, T₀={_fmt(cfg['threshold'])}, T′={_fmt(cfg['threshold_new'])}, C_D={_fmt(cfg['cap_vp'])} VP. Đối chứng luôn bắt đầu từ cùng mạng gốc, không từ mạng đã chạy tay.")
    if st.button('Chạy so sánh 5 cơ chế', key='dlg_compare', type='primary'):
        try:
            with st.spinner('Đang chạy các chuỗi được ghép cặp…'):
                result = compare_mechanisms(st.session_state['dlg_world'], rounds=int(count),
                    cap_vp=cfg['cap_vp'], threshold_new=cfg['threshold_new'], response=cfg['response'],
                    learning_rate=cfg['learning_rate'], participation_response=cfg['participation_response'],
                    alpha=cfg['alpha'], reaction=cfg['reaction'], feedback=cfg['feedback'])
            st.session_state['dlg_comparison'] = result
        except (ValueError, TypeError) as exc:
            st.error(str(exc))
    result = st.session_state.get('dlg_comparison')
    if result is None:
        st.caption('Chưa có kết quả đối chứng cho mạng này.')
        return
    frame = _comparison_table(result['comparison'])
    st.caption('R = 1 − P_mới/P_M0; L = PassRate_M0 − PassRate_mới. R không xác định khi P_M0=0; khi đó đọc Δ pivotal. L âm có thể đi kèm đề xuất qua mới. Số bị chặn và qua mới luôn được báo riêng.')
    valid = frame[frame['R'].notna()].copy()
    if len(valid):
        fig = go.Figure()
        frontier = valid[valid['pareto']].drop_duplicates(['L', 'R']).sort_values('L')
        if len(frontier) > 1:
            fig.add_trace(go.Scatter(x=frontier['L']*100, y=frontier['R']*100, mode='lines',
                name='Biên Pareto trong mẫu', line=dict(color=INK, width=1.5, dash='dot')))
        for _, row in valid.iterrows():
            fig.add_trace(go.Scatter(x=[row['L']*100], y=[row['R']*100],
                name=LABELS.get(row['mechanism'], row['mechanism']), mode='markers+text',
                text=[row['mechanism']], textposition='top center', marker=dict(size=12)))
        fig.add_vline(x=5, line_dash='dot', line_color=ORANGE)
        fig.add_hline(y=20, line_dash='dot', line_color=TEAL)
        fig.update_layout(title='Pareto R – L · các cơ chế đã chạy', xaxis_title='L · điểm phần trăm (thấp hơn tốt hơn)',
            yaxis_title='R · % (cao hơn tốt hơn)', height=370, font=dict(family='Segoe UI', color=INK),
            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='#fff', legend=dict(orientation='h', y=-.25))
        st.plotly_chart(fig, width='stretch', theme=None)
    else:
        st.info('P_M0=0: R không xác định ở các phương án. Không đặt điểm giả bằng 0 trên đồ thị.')
    with st.expander('Diễn biến và dữ liệu đầy đủ của đối chứng'):
        rounds = pd.DataFrame(result['rounds'])
        if len(rounds):
            names = rounds['mechanism'].unique().tolist()
            name = st.selectbox('Chuỗi để xem theo vòng', names, key='dlg_compare_series')
            _trajectory(rounds[rounds['mechanism'] == name].to_dict('records'))
        st.download_button('Tải toàn bộ kết quả đối chứng JSON', json.dumps(result, default=str,
            ensure_ascii=False, indent=2).encode('utf-8'), 'paired_mechanisms.json', 'application/json', key='dlg_compare_download')


def research_evidence(summary, selection, protocol):
    """Summarize every held-out condition; never select a favorable subgroup.

    Raw event totals span repeated configurations, not unique DAO proposals.
    The common cap is read from the development-only preregistered selection.
    """
    validation = summary[summary['partition'] == 'validation'].copy()
    gate = lambda series: int(series.map(lambda value: value is True or str(value).lower() == 'true').sum())
    rows = []
    for mechanism, group in validation.groupby('mechanism', sort=True):
        rows.append(dict(mechanism=mechanism, conditions=len(group),
            point_gates=gate(group['point_gate']), ci_gates=gate(group['ci_gate']),
            undefined_R=int(group['R'].isna().sum()),
            blocked=int(group['blocked'].sum()), new_pass=int(group['new_pass'].sum()),
            genuine_relief=int(group['genuine_relief'].sum()),
            R_min=None if group['R'].dropna().empty else float(group['R'].min()),
            R_max=None if group['R'].dropna().empty else float(group['R'].max()),
            L_min=float(group['L'].min()), L_max=float(group['L'].max())))
    selected = selection.get('selected')
    selected_validation = None
    if selected:
        selected_share = float(selected['cap_share'])
        cells = {cell['id'] for cell in protocol.get('cells', []) if cell.get('family') == 'main'
                 and cell.get('cap_share') is not None and float(cell['cap_share']) == selected_share}
        chosen = validation[(validation['mechanism'] == 'Adaptive Delegation') & validation['cell'].isin(cells)]
        selected_validation = dict(conditions=len(chosen), point_gates=gate(chosen['point_gate']),
            ci_gates=gate(chosen['ci_gate']), blocked=int(chosen['blocked'].sum()),
            new_pass=int(chosen['new_pass'].sum()), genuine_relief=int(chosen['genuine_relief'].sum()))
    return dict(rows=rows, selected=selected, selected_validation=selected_validation,
        development_status=selection.get('status', 'insufficient_evidence'),
        real_DAO_recommendation=selection.get('real_DAO_recommendation', 'insufficient_evidence'))


def _research_summary():
    base = ROOT/'artifacts/adaptive_delegation'
    summary_path = base/'summary.csv'
    if not summary_path.exists():
        st.caption('Chưa có bảng thực nghiệm nhiều seed trong bản cài này. Kết quả tương tác trực tiếp chỉ phục vụ minh họa.')
        return
    st.markdown('### Kết quả nhiều seed đã lưu · đánh giá chính sách')
    try:
        summary = pd.read_csv(summary_path)
        selection = json.loads((base/'selection.json').read_text(encoding='utf-8')) if (base/'selection.json').exists() else {}
        protocol = json.loads((base/'protocol.json').read_text(encoding='utf-8')) if (base/'protocol.json').exists() else {}
        evidence = research_evidence(summary, selection, protocol)
        st.session_state['dlg_research_evidence'] = evidence
        if evidence['selected']:
            chosen = evidence['selected']
            st.info(f"Hạn mức chung chọn chỉ từ development: C_D = {_percent(chosen['cap_share'])} tổng nguồn. "
                'Đây là ứng viên nghiên cứu có điều kiện, chưa phải khuyến nghị triển khai cho DAO.')
            validation = evidence['selected_validation']
            if validation and validation['conditions']:
                st.write(f"Trên toàn bộ {validation['conditions']} môi trường validation chính tương ứng hạn mức đã khóa: "
                    f"{validation['point_gates']}/{validation['conditions']} đạt cổng điểm, "
                    f"{validation['ci_gates']}/{validation['conditions']} đạt cổng khoảng tin cậy; "
                    f"bị chặn {validation['blocked']}, qua mới {validation['new_pass']}, "
                    f"giảm phụ thuộc vẫn qua {validation['genuine_relief']} lượt.")
            else:
                st.warning('Chưa đọc được đầy đủ các môi trường validation tương ứng hạn mức đã chọn; chưa đủ bằng chứng đánh giá ứng viên.')
        else:
            st.warning('Chưa đủ bằng chứng chọn một hạn mức C_D chung theo quy tắc đã chốt trên cả sáu môi trường development. '
                'Không thay bằng một ô validation hoặc một nhóm stress có kết quả thuận lợi.')
        st.caption('Bảng dưới tổng hợp tất cả ô validation đã chạy, gồm cả stress và ablation; không lọc bỏ điều kiện bất lợi. '
            'Cổng điểm: R ≥ 20%, L ≤ 5 đpt. Cổng CI: cận dưới R ≥ 20% và cận trên L ≤ 5 đpt. '
            'R không xác định được tính là không đạt cổng.')
        display = []
        for row in evidence['rows']:
            n = row['conditions']
            display.append({'Cơ chế': LABELS.get(row['mechanism'], row['mechanism']),
                'Điều kiện validation': n, 'Đạt cổng điểm': f"{row['point_gates']}/{n}",
                'Đạt cổng CI': f"{row['ci_gates']}/{n}", 'R không xác định': row['undefined_R'],
                'Bị chặn (lượt)': row['blocked'], 'Qua mới (lượt)': row['new_pass'],
                'Giảm phụ thuộc vẫn qua (lượt)': row['genuine_relief'],
                'R trong các ô xác định': f"{_percent(row['R_min'])} → {_percent(row['R_max'])}",
                'L (đpt)': f"{row['L_min']*100:.2f} → {row['L_max']*100:.2f}"})
        if display:
            st.dataframe(pd.DataFrame(display), width='stretch', hide_index=True)
        else:
            st.info('Chưa có kết quả thuộc partition validation.')
        st.caption('Các tổng bị chặn, qua mới và giảm phụ thuộc là lượt trên các cấu hình lặp, không phải số đề xuất DAO duy nhất. '
            'Cùng một chuỗi seed có thể xuất hiện ở nhiều mức trần; đọc thêm bảng đầy đủ để kiểm tra từng ô và khoảng tin cậy.')
        with st.expander('Toàn bộ bảng nhiều seed và quy tắc chọn hạn mức'):
            st.dataframe(summary, width='stretch', hide_index=True)
            st.json(selection)
        st.caption('Trạng thái áp dụng thực tế: chưa đủ bằng chứng. Cần kiểm chứng mạng, hành vi và strategy triển khai; '
            'seed độc lập chỉ đánh giá độ ổn định của mô hình giả định.')
    except (OSError, ValueError, KeyError, pd.errors.EmptyDataError, pd.errors.ParserError):
        st.info('Bộ thực nghiệm đang được tạo hoặc chưa đọc đủ summary/selection/protocol. Hãy tải lại khi pipeline hoàn tất; chưa đủ bằng chứng để tổng hợp chính sách.')


def _policy_page():
    st.markdown('### Chính sách đề xuất: giới hạn VP nhận, giữ quyền lựa chọn của chủ VP')
    result = st.session_state.get('dlg_comparison')
    assessment = policy_assessment(result['comparison'] if result else [], evidence='illustration')
    st.warning(assessment.get('message', 'Chưa đủ bằng chứng khuyến nghị áp dụng thực tế.'))
    st.write('Rủi ro cần đánh giá là sự phụ thuộc vào một số đại diện và VP không tham gia khi họ vắng mặt. '
        'Trần chỉ áp lên tổng VP nhận ủy quyền, không cắt VP tự sở hữu. VP vượt trần trả về đúng chủ; '
        'chủ chọn tự bỏ, chuyển sang đại diện còn chỗ hoặc không tham gia. Các thay đổi hoàn tất trước snapshot.')
    st.markdown('**Quy trình thử nghiệm đề xuất**')
    st.markdown('1. Công bố tổng nguồn VP dùng làm mẫu số và danh sách đại diện; khảo sát nhiều mức C_D theo tỷ lệ nguồn.\n'
        '2. Chạy đối chứng và stress vắng mặt, hết sức chứa, giảm tham gia; công bố cả cấu hình bất lợi.\n'
        '3. Nếu có ứng viên ổn định trên seed độc lập, thử ở môi trường không ràng buộc trong 30 vòng.\n'
        '4. Công bố HHI, VP tham gia, R/L, số bị chặn và qua mới; đánh giá lại sau kỳ thử nghiệm trước quyết định tiếp theo.')
    a, b = st.columns(2)
    with a:
        st.markdown('**Chỉ nên cân nhắc khi**')
        st.write('Có sổ nguồn và thời điểm snapshot kiểm toán được; đủ đại diện thay thế; quyền rút hoặc tự bỏ được bảo đảm. '
            'Ứng viên cần đạt R ≥ 20%, L ≤ 5 đpt trên phạm vi kiểm tra và công bố số lượng baseline pivotal.')
    with b:
        st.markdown('**Chưa nên áp dụng khi**')
        st.write('Lợi ích chỉ xuất hiện ở một seed; R không xác định hoặc mẫu pivotal quá ít; mất VP tham gia đáng kể; '
            'nhiều đề xuất bị chặn; chưa kiểm soát được thao túng bằng nhiều địa chỉ cùng chủ.')
    st.info('Khả năng triển khai: Decentraland mô tả ủy quyền không truyền tiếp và chủ vẫn có thể tự bỏ phiếu. '
        'Chia một phần VP, trả theo trần và phân phối lại trong mô hình là thiết kế chính sách giả định; '
        'cần thay đổi hoặc kiểm chứng strategy và snapshot trước triển khai. Trần theo ví có thể bị lách bằng nhiều ví cùng chủ.')
    st.link_button('Nguồn Decentraland về ủy quyền và giới hạn',
        'https://forum.decentraland.org/t/dao-qmz8m1t-should-voter-power-delegation-be-activated-in-decentraland-s-snapshot-space/1310')
    st.markdown('**Bằng chứng lịch sử được giữ riêng**')
    st.write('37 Draft: T₀ = 1.000.000 → T′ = 600.000 VP, Alpha_QC1 = 1; 33/37 vẫn qua, pivotal 6 → 1 '
        '(R = 83,33%, L = 0 đpt). Đây là phản thực tế điều chỉnh T trên mẫu lịch sử, chưa phải kết quả của mạng ủy quyền thích ứng.')
    _research_summary()


def delegation_page():
    st.html('<div class="eyebrow">DAO GOVERNANCE SIMULATOR / QC2 ĐỘNG</div>'
        '<h1>Quyền biểu quyết thay đổi khi các ví tương tác.</h1>'
        '<p class="intro">Quan sát ủy quyền, cạnh tranh sức chứa và phản ứng với đại diện vắng mặt qua nhiều vòng. '
        'Trạng thái được giữ lại; mỗi cạnh và mỗi sự kiện đều xuất phát từ mô hình.</p>')
    st.caption('Ba lớp bằng chứng: lịch sử để phát hiện vấn đề · mạng giả lập để thử cơ chế · chính sách đề xuất cần kiểm chứng trước triển khai.')
    _configuration()
    if st.session_state.get('dlg_error'):
        st.error(st.session_state['dlg_error'])
    tabs = st.tabs(['Mạng DAO', 'Đối chứng & kết quả', 'Đề xuất cho DAO'])
    with tabs[0]:
        # Recreate the fragment after start/pause so its timer matches session state.
        live = st.fragment(run_every=1.0 if st.session_state.get('dlg_running') else None)(_network_panel)
        live()
    with tabs[1]:
        _comparisons()
    with tabs[2]:
        _policy_page()

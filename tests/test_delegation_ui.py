"""Dynamic QC2 UI state ownership and graph/model synchronization regressions."""
import json
from types import SimpleNamespace
import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest

from qc2.dynamic import DynamicDAO, Policy, make_world
from dao_demo.delegation_views import network_figure


def workbench():
    return AppTest.from_string('from dao_demo.delegation_views import delegation_page\ndelegation_page()',
        default_timeout=60).run()


def initialize():
    app = workbench()
    app.button(key='dlg_initialize').click().run()
    assert not app.exception
    return app


def test_network_traces_and_arrows_match_exact_snapshot_edges_and_wallets():
    sim = DynamicDAO(make_world(), Policy(cap_vp=200000), record=True)
    sim.step()
    sim.step()
    snap = sim.snapshot()
    fig = network_figure(snap)
    edges = [dict(t.meta) for t in fig.data if t.meta['kind'] == 'delegation']
    assert [{k: v for k, v in e.items() if k != 'kind'} for e in edges] == snap['edges']
    assert len(fig.layout.annotations) == len(snap['edges'])
    trace = next(t for t in fig.data if t.meta['kind'] == 'wallets')
    nodes = sorted(snap['nodes'], key=lambda n: n['wallet'])
    assert list(trace.customdata) == [n['wallet'] for n in nodes]
    assert trace.meta['available_vp'] == [n['available_vp'] for n in nodes]
    assert sum(trace.meta['available_vp']) == snap['total_vp']


def test_phase_round_actor_detail_export_and_reset_preserve_real_state():
    app = initialize()
    original = {n['wallet']: n['own_vp'] for n in app.session_state['dlg_snapshot']['nodes']}
    app.button(key='dlg_step').click().run()
    assert not app.exception and app.session_state['dlg_sim'].phase == 'vote'
    assert app.button(key='dlg_apply').disabled
    app.button(key='dlg_round').click().run()
    assert not app.exception and app.session_state['dlg_sim'].round == 1
    assert app.session_state['dlg_sim'].phase == 'allocation'
    app.selectbox(key='dlg_actor').set_value('donor_0000').run()
    assert not app.exception
    exported = json.loads(app.session_state['dlg_export'])
    assert exported['configuration']['seed'] == 2026
    assert exported['snapshot']['round'] == 1
    assert len(exported['snapshot']['rounds']) == 1
    assert {n['wallet']: n['own_vp'] for n in exported['snapshot']['nodes']} == original
    app.button(key='dlg_reset').click().run()
    assert not app.exception
    assert app.session_state['dlg_sim'].round == 0
    assert not app.session_state['dlg_running']


def test_live_cap_commit_keeps_network_until_next_allocation_and_returns_to_owners():
    app = initialize()
    app.button(key='dlg_round').click().run()
    sim = app.session_state['dlg_sim']
    world = app.session_state['dlg_world']
    before = sim.snapshot()
    app.checkbox(key='dlg_cap_enabled').check()
    app.button(key='dlg_apply').click().run()
    assert not app.exception
    assert app.session_state['dlg_world'] == world
    assert app.session_state['dlg_sim'].round == 1
    assert app.session_state['dlg_sim'].snapshot()['edges'] == before['edges']
    app.button(key='dlg_step').click().run()
    snap = app.session_state['dlg_snapshot']
    assert not app.exception and snap['policy']['cap_vp'] == 200000
    assert all(n['received_vp'] <= 200000 for n in snap['nodes'])
    assert any(e['kind'] == 'return' for e in snap['events'])
    assert sum(n['available_vp'] for n in snap['nodes']) == snap['total_vp']


def test_invalid_form_never_overwrites_committed_run():
    app = initialize()
    app.button(key='dlg_round').click().run()
    before = app.session_state['dlg_sim'].snapshot()
    app.text_input(key='dlg_cap_text').input('NaN')
    app.button(key='dlg_initialize').click().run()
    assert not app.exception and app.error
    assert app.session_state['dlg_sim'].snapshot() == before
    assert app.session_state['dlg_committed']['cap_vp'] == 200000


def test_continuous_pause_stops_advancement_and_unrelated_filters_do_not_reset():
    app = initialize()
    app.button(key='dlg_start').click().run()
    assert not app.exception and app.session_state['dlg_running']
    before = app.session_state['dlg_sim'].snapshot()
    app.button(key='dlg_pause').click().run()
    assert not app.exception and not app.session_state['dlg_running']
    assert app.session_state['dlg_sim'].snapshot() == before
    app.run()
    assert app.session_state['dlg_sim'].snapshot() == before


def test_paired_comparison_has_five_arms_and_keeps_insufficient_evidence():
    app = initialize()
    app.number_input(key='dlg_compare_rounds').set_value(3)
    app.button(key='dlg_compare').click().run()
    assert not app.exception
    result = app.session_state['dlg_comparison']
    assert len(result['comparison']) == 5
    assert len(result['rounds']) == 15
    assert all(r['n'] == 3 for r in result['comparison'])
    assert any('Chưa đủ bằng chứng' in w.value for w in app.warning)
    app.checkbox(key='dlg_cap_enabled').check()
    app.button(key='dlg_apply').click().run()
    assert not app.exception
    assert 'dlg_comparison' not in app.session_state


def test_phase_capacity_and_events_have_readable_labels_with_complete_event_details():
    app = initialize()
    assert any('Phân bổ trước snapshot' == m.value for m in app.markdown)
    capacity = next(df.value for df in app.dataframe if 'Còn chỗ VP' in df.value)
    assert capacity['Còn chỗ VP'].eq('Không trần').all()
    app.button(key='dlg_round').click().run()
    assert not app.exception
    events = next(df.value for df in app.dataframe if 'Nguyên nhân' in df.value)
    assert 'Chốt mạng' in events['Sự kiện'].tolist()
    assert not events['Pha'].isin(['allocation', 'vote', 'feedback']).any()
    assert 'dlg_event' in app.session_state
    raw = json.loads(app.session_state['dlg_export'])['snapshot']['events']
    assert any(e['kind'] == 'snapshot' and e['reason'] == 'Allocation frozen; no changes until next proposal' for e in raw)


@pytest.mark.parametrize('selected', [None, {'cap_share': .05, 'environments': 6}])
def test_policy_summary_counts_all_validation_conditions_and_keeps_preselected_cap(tmp_path, monkeypatch, selected):
    import dao_demo.delegation_views as views
    base = tmp_path/'artifacts/adaptive_delegation'
    base.mkdir(parents=True)
    rows = [dict(partition='validation', cell='main_5', mechanism='Adaptive Delegation', R=.5, L=.01,
        point_gate=True, ci_gate=False, blocked=2, new_pass=1, genuine_relief=4),
        dict(partition='validation', cell='stress_adverse', mechanism='Adaptive Delegation', R=-.2, L=.2,
        point_gate=False, ci_gate=False, blocked=30, new_pass=0, genuine_relief=0),
        dict(partition='validation', cell='undefined', mechanism='Adaptive Delegation', R=None, L=.0,
        point_gate=False, ci_gate=False, blocked=1, new_pass=0, genuine_relief=0),
        dict(partition='development', cell='main_5', mechanism='Adaptive Delegation', R=.9, L=.0,
        point_gate=True, ci_gate=True, blocked=0, new_pass=0, genuine_relief=999)]
    pd.DataFrame(rows).to_csv(base/'summary.csv', index=False)
    (base/'selection.json').write_text(json.dumps({'selected': selected,
        'status': 'conditional_research_candidate' if selected else 'insufficient_evidence'}), encoding='utf-8')
    (base/'protocol.json').write_text(json.dumps({'cells': [{'id': 'main_5', 'family': 'main', 'cap_share': .05},
        {'id': 'stress_adverse', 'family': 'stress', 'cap_share': .05}]}), encoding='utf-8')
    monkeypatch.setattr(views, 'ROOT', tmp_path)
    app = AppTest.from_string('from dao_demo.delegation_views import _research_summary\n_research_summary()',
        default_timeout=60).run()
    assert not app.exception
    evidence = app.session_state['dlg_research_evidence']
    row = evidence['rows'][0]
    assert row['conditions'] == 3 and row['point_gates'] == 1 and row['ci_gates'] == 0
    assert row['undefined_R'] == 1
    assert (row['blocked'], row['new_pass'], row['genuine_relief']) == (33, 1, 4)
    assert evidence['selected'] == selected
    if selected:
        assert evidence['selected_validation']['conditions'] == 1
    else:
        assert any('Chưa đủ bằng chứng chọn' in w.value for w in app.warning)


def test_replay_is_bounded_but_engine_and_download_keep_full_history(monkeypatch):
    import dao_demo.delegation_views as views
    sim = DynamicDAO(make_world(donors=8, receivers=6), Policy(), record=True)
    state = {'dlg_snapshots': []}
    with monkeypatch.context() as patch:
        patch.setattr(views, 'st', SimpleNamespace(session_state=state))
        for _ in range(25):
            views._advance(sim, whole_round=True)
    assert len(state['dlg_snapshots']) == 61
    assert all(len(snap['events']) <= 80 for snap in state['dlg_snapshots'])
    assert all(len(n['history']) <= 10 for snap in state['dlg_snapshots'] for n in snap['nodes'])
    complete = sim.snapshot()
    assert len(complete['events']) > 80
    assert all(len(n['history']) == 25 for n in complete['nodes'])
    app = initialize()
    app.session_state['dlg_sim'] = sim
    app.session_state['dlg_world'] = sim.world
    app.session_state['dlg_snapshots'] = state['dlg_snapshots']
    app.run()
    assert not app.exception
    exported = json.loads(app.session_state['dlg_export'])['snapshot']
    assert len(exported['events']) == len(complete['events'])
    assert all(len(n['history']) == 25 for n in exported['nodes'])

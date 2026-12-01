"""Decision and identity invariants for the interactive classroom lesson."""
from fractions import Fraction
import json
import pytest
from dao_demo.engine import SCENARIOS, lesson_snapshot, replay_history, export_json, ALPHAS
from qc1_v3.mechanism import decide


def test_withdrawal_reveals_new_dependency_without_selecting_a_new_whale():
    result = lesson_snapshot(SCENARIOS['new_dependency'], '1/3', 0)
    assert result['before']['M0']['passed'] and result['before']['QC1']['passed']
    assert result['before']['QC1']['effective_yes'] == 100
    assert result['current']['M0']['passed'] and not result['current']['QC1']['passed']
    assert result['current']['M0']['effective_yes'] == 120
    assert result['current']['QC1']['effective_yes'] == pytest.approx(200/3)
    assert result['whale_index'] == result['removed_index'] == 0
    assert result['wallets'][0]['removed']
    assert result['wallets'][0]['effective_m0'] == result['wallets'][0]['effective_qc1'] == 0
    assert not result['current']['QC1']['pivotal']
    assert result['transition'] == 'new_dependency'


def test_blocking_is_distinguished_from_reducing_dependency():
    result = lesson_snapshot(SCENARIOS['stall'], '1/10')
    assert result['transition'] == 'blocked'
    assert result['before']['M0']['passed'] and not result['before']['QC1']['passed']
    assert not result['before']['QC1']['pivotal']


@pytest.mark.parametrize('case', SCENARIOS)
@pytest.mark.parametrize('alpha', ['1', '1/3', '1/10'])
def test_visual_contributions_and_decisions_match_exact_engine(case, alpha):
    card = SCENARIOS[case]
    result = lesson_snapshot(card, alpha)
    for name,a in [('M0','1'),('QC1',alpha)]:
        exact = decide(card['weights'],card['choices'],card['threshold'],a)
        assert result['current'][name]['passed'] == exact['passed']
        assert result['current'][name]['majority'] == exact['majority']
        assert sum(v['effective_' + name.lower()] for v in result['wallets']) == pytest.approx(result['current'][name]['effective_yes'])
    assert result['current']['M0']['raw_yes'] == result['current']['QC1']['raw_yes']
    assert result['current']['M0']['raw_no'] == result['current']['QC1']['raw_no']


def test_majority_is_not_computed_from_capped_yes():
    result = lesson_snapshot(SCENARIOS['majority'], '1')
    qc = result['before']['QC1']
    assert qc['raw_yes'] == 100 and qc['raw_no'] == 80
    assert qc['effective_yes'] == 50 and qc['passed']


def test_no_whale_and_no_ballots_are_defined():
    card = dict(weights=[1]*20,choices=[1]*20,threshold=10)
    assert lesson_snapshot(card, '1/3')['whale_index'] is None
    blank = lesson_snapshot(dict(weights=[], choices=[], threshold=100), '1/3')
    assert blank['wallets'] == [] and not blank['current']['QC1']['passed']


@pytest.mark.parametrize('alpha', ['0','-1','2'])
def test_invalid_alpha_cannot_reach_visualization(alpha):
    with pytest.raises(ValueError): lesson_snapshot(SCENARIOS['new_dependency'], alpha)


def test_history_reference_and_empty_filter():
    result = replay_history('1/3')
    assert result['summary'] == dict(n=133,m0_pass=110,qc1_pass=97,m0_pivotal=25,qc1_pivotal=28,blocked=13,new_pivotal=16)
    filtered = replay_history('1/3','poi',2025)
    assert filtered['summary']['n'] == len(filtered['cards'])
    assert all(p['type'] == 'poi' and p['year'] == 2025 for p in filtered['cards'])
    assert not replay_history('1/3','missing')['summary']['n']


def test_lesson_json_is_portable_and_explicit_about_scope():
    result = lesson_snapshot(SCENARIOS['new_dependency'], Fraction(1,3),0)
    decoded = json.loads(export_json(result))
    assert decoded['alpha'] == '1/3' and decoded['scope'] == 'illustrative_example'
    assert decoded['wallets'][0]['removed'] is True


def test_lesson_ui_withdraws_original_wallet_and_resets():
    from pathlib import Path
    from streamlit.testing.v1 import AppTest
    app = AppTest.from_file(str(Path(__file__).resolve().parents[1]/'app.py'),default_timeout=60).run()
    assert not app.exception
    app.toggle(key='lesson_withdraw').set_value(True).run()
    result = app.session_state['lesson_result']
    assert result['whale_index'] == result['removed_index'] == 0
    assert result['current']['M0']['passed'] and not result['current']['QC1']['passed']
    app.button(key='lesson_reset').click().run()
    assert not app.exception
    assert app.session_state['lesson_result']['removed_index'] is None
    app.selectbox(key='lesson_case').select('stall').run()
    assert app.session_state['lesson_result']['transition'] == 'blocked'
    app.selectbox(key='btl_alpha').select('1').run()
    assert not app.exception
    result = app.session_state['lesson_result']['current']
    assert result['M0']['passed'] == result['QC1']['passed']


def test_abm_rerun_commits_form_and_handles_shorter_experiment():
    from pathlib import Path
    from streamlit.testing.v1 import AppTest
    app = AppTest.from_file(str(Path(__file__).resolve().parents[1]/'app.py'),default_timeout=60).run()
    app.radio(key='demo_page').set_value('Mô phỏng nhiều lượt').run()
    app.selectbox(key='abm_round').select(20).run()
    app.session_state['abm_n_props'] = 10
    app.run()
    assert app.session_state['live_abm_result']['config']['n_proposals'] == 20
    next(button for button in app.button if 'Chạy mô phỏng' in button.label).click().run()
    assert not app.exception
    assert app.session_state['live_abm_result']['config']['n_proposals'] == 10
    assert 1 <= app.selectbox(key='abm_round').value <= 10


def test_history_ui_empty_subgroup_and_changed_proposal_are_safe():
    from pathlib import Path
    from streamlit.testing.v1 import AppTest
    app = AppTest.from_file(str(Path(__file__).resolve().parents[1]/'app.py'),default_timeout=60).run()
    app.radio(key='demo_page').set_value('Đối chiếu thực tế').run()
    assert app.session_state['history_result']['summary']['n'] == 133
    app.selectbox(key='history_alpha').select('1').run()
    assert not app.exception
    assert any('Không có đề xuất thuộc nhóm' in item.value for item in app.info)
    app.selectbox(key='history_alpha').select('1/3').run()
    app.toggle(key='history_withdraw').set_value(True).run()
    old = app.selectbox(key='history_proposal').value
    different = next(p['id'] for p in app.session_state['history_result']['cards'] if p['id'] != old and
                     p['id'] in app.session_state['history_result']['rounds'].query('new_pivotal').id.tolist())
    app.selectbox(key='history_proposal').select(different).run()
    assert not app.exception
    assert not app.toggle(key='history_withdraw').value

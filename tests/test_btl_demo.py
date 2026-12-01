"""Paired classroom experiments and the current unified Streamlit entry point."""
from pathlib import Path
import pandas as pd
import pytest
from dao_demo.engine import run_live_abm


def simulate(**updates):
    config = dict(n_wallets=35, n_proposals=10, conc_level='Cao', part_level='Trung bình',
                  yes_prob=.68, threshold=400000, alpha='1/3', response=0., seed=2026)
    config.update(updates)
    return run_live_abm(**config)


@pytest.mark.parametrize('response', [-.5, 0., .5])
def test_alpha_one_identical_decisions_with_response(response):
    result = simulate(alpha='1', response=response)
    frames = [result['rounds'].query('`Cơ chế` == @name').drop(columns=['Cơ chế', 'VP tính ngưỡng']).reset_index(drop=True)
              for name in ('M0', 'QC1')]
    pd.testing.assert_frame_equal(*frames)


@pytest.mark.parametrize('alpha,response', [('1/3', .5), ('1/10', -.5), ('1', .5)])
def test_alpha_curve_matches_displayed_experiment(alpha, response):
    result = simulate(alpha=alpha, response=response)
    qc1 = result['rounds'].query("`Cơ chế` == 'QC1'")
    row = result['curve'].query('alpha == @alpha').iloc[0]
    assert row.pass_rate == qc1['Thông qua'].mean()
    assert row.pivotal_rate == qc1['Ví lớn quyết định'].mean()


def test_population_fixed_budget_and_baseline_tally():
    result = simulate()
    other = simulate(threshold=1500000)
    pd.testing.assert_frame_equal(result['wallets'], other['wallets'])
    assert result['wallets']['VP gốc'].sum() == 3000000
    pd.testing.assert_frame_equal(result['rounds'], simulate()['rounds'])
    for name in ('M0', 'QC1'):
        row = result['rounds'].query('`Cơ chế` == @name and `Đề xuất` == 1').iloc[0]
        assert row['VP tính ngưỡng'] == pytest.approx(result['details'][(1, name)]['VP tính ngưỡng'].sum())
    m0 = result['rounds'].query("`Cơ chế` == 'M0'")
    assert m0['Tổng Thuận'].equals(m0['VP tính ngưỡng'])


def test_unified_app_can_run_change_filters_and_submit():
    from streamlit.testing.v1 import AppTest
    app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / 'app.py'), default_timeout=60).run()
    assert not app.exception
    app.selectbox(key='btl_alpha').select('1').run()
    app.radio(key='demo_page').set_value('Mô phỏng nhiều lượt').run()
    assert not app.exception
    app.session_state['abm_resp'] = .5
    next(button for button in app.button if 'Chạy mô phỏng' in button.label).click().run()
    assert not app.exception
    assert app.session_state['live_abm_result']['config']['response'] == .5
    app.radio(key='demo_page').set_value('Đối chiếu thực tế').run()
    app.selectbox(key='btl_type').select('poi').run()
    assert not app.exception

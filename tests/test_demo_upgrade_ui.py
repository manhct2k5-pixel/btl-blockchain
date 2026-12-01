"""Integration coverage for the new five-stage presentation and committed runs."""
from pathlib import Path
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]


def test_custom_batch_results_export_real_withdrawal_and_conclusion():
    app = AppTest.from_file(str(ROOT/'app.py'), default_timeout=120).run()
    app.radio(key='demo_page').set_value('Mô phỏng nhiều lượt').run()
    for key, value in dict(batch_thresholds='500000,1000000', batch_alphas='1,1/3',
            batch_concentrations=['Cao'], batch_participations=['Trung bình'],
            batch_seed_count=2, batch_proposals=5).items():
        app.session_state[key] = value
    next(b for b in app.button if b.label == 'Chạy toàn bộ kịch bản').click().run()
    assert not app.exception
    result = app.session_state['batch_result']
    assert len(result['cells']) == 4 and len(result['rounds']) == 40
    app.radio(key='demo_page').set_value('Kết quả T × α').run()
    assert not app.exception
    app.button(key='result_prepare').click().run()
    assert not app.exception and app.session_state['result_zip'][:2] == b'PK'
    app.radio(key='demo_page').set_value('Đối chiếu thực tế').run()
    assert not app.exception
    assert app.session_state['history_result']['summary']['n'] == 133
    before = app.session_state['case_snapshot']
    app.toggle(key='case_withdraw').set_value(True).run()
    after = app.session_state['case_snapshot']
    assert not app.exception
    assert after['removed_index'] == before['whale_index']
    assert after['current']['M0']['passed'] and not after['current']['QC1']['passed']
    app.radio(key='demo_page').set_value('Kết luận nghiên cứu').run()
    assert not app.exception
    assert app.session_state['batch_result']['config'] == result['config']


def test_invalid_batch_keeps_previous_committed_result_and_rerun_clears_zip():
    app = AppTest.from_file(str(ROOT/'app.py'), default_timeout=120).run()
    app.radio(key='demo_page').set_value('Mô phỏng nhiều lượt').run()
    for key, value in dict(batch_thresholds='0', batch_alphas='1',
            batch_concentrations=['Thấp'], batch_participations=['Thấp'],
            batch_seed_count=2, batch_proposals=1).items():
        app.session_state[key] = value
    run = lambda: next(b for b in app.button if b.label == 'Chạy toàn bộ kịch bản').click().run()
    run()
    assert not app.exception
    committed = app.session_state['batch_result']['config'].copy()
    app.session_state['result_zip'] = b'old'
    app.session_state['batch_alphas'] = '0'
    run()
    assert not app.exception
    assert app.error
    assert app.session_state['batch_result']['config'] == committed
    assert app.session_state['result_zip'] == b'old'
    app.session_state['batch_alphas'] = '1/3'
    run()
    assert not app.exception
    assert app.session_state['batch_result']['config']['alphas'] == ['1/3']
    assert 'result_zip' not in app.session_state

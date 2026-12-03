"""Adaptive policy screen integration and committed-result safety."""
from pathlib import Path
from streamlit.testing.v1 import AppTest

ROOT=Path(__file__).resolve().parents[1]


def test_adaptive_reference_filters_real_case_and_export():
    app=AppTest.from_file(str(ROOT/'app.py'),default_timeout=120).run()
    app.radio(key='demo_page').set_value('Adaptive DAO Governance').run()
    assert not app.exception
    for typ in ['poi','draft','governance']:
        app.selectbox(key='adaptive_type').set_value(typ).run()
        assert not app.exception
    app.button(key='adaptive_prepare').click().run()
    assert app.session_state['adaptive_zip'].startswith(b'PK')
    app.selectbox(key='adaptive_mode').set_value('Mô phỏng thực nghiệm').run()
    assert not app.exception


def test_adaptive_invalid_config_preserves_committed_result():
    app=AppTest.from_file(str(ROOT/'app.py'),default_timeout=120).run()
    app.radio(key='demo_page').set_value('Adaptive DAO Governance').run()
    app.radio(key='adaptive_search_mode').set_value('Tham chiếu chính xác đã đóng gói').run()
    next(b for b in app.button if b.label=='Tìm phương án quản trị khả thi').click().run()
    assert not app.exception
    count=len(app.session_state['adaptive_result'])
    app.session_state['adaptive_betas']='0'
    next(b for b in app.button if b.label=='Tìm phương án quản trị khả thi').click().run()
    assert not app.exception and app.error
    assert len(app.session_state['adaptive_result'])==count

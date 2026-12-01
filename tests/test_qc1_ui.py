import json
from streamlit.testing.v1 import AppTest


def _run_qc1_ui():
    from qc1_research.ui import main
    main()


def test_workbench_runs_and_exports_current_config():
    app = AppTest.from_function(_run_qc1_ui, default_timeout=60).run()
    assert not app.exception
    assert any('M0 chưa đạt' in x.value for x in app.info)
    app.button[0].click().run()
    assert not app.exception
    bundle = app.session_state['qc1_result']
    assert bundle['config']['alpha'] == '1/4'
    assert len(bundle['summary']) == 2 and len(bundle['rounds']) == 48
    assert all(r['resource_total'] > 0 for r in bundle['rounds'])
    assert json.loads(json.dumps(bundle))['config']['wallets'] == 1
    assert len(app.dataframe) >= 3

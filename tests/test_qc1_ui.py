from pathlib import Path
import json
from streamlit.testing.v1 import AppTest


def test_workbench_runs_and_exports_current_config():
    root=Path(__file__).resolve().parents[1]
    app=AppTest.from_file(str(root/'app.py'),default_timeout=60).run()
    assert not app.exception
    app.selectbox(key='application_mode').select('Nghiên cứu QC1').run()
    assert not app.exception
    assert any('M0 chưa đạt' in x.value for x in app.info)
    app.button[0].click().run()
    assert not app.exception
    bundle=app.session_state['qc1_result']
    assert bundle['config']['alpha']=='1/4'
    assert len(bundle['summary'])==2 and len(bundle['rounds'])==48
    assert all(r['resource_total']>0 for r in bundle['rounds'])
    assert json.loads(json.dumps(bundle))['config']['wallets']==1
    assert len(app.dataframe)>=3

"""Current-only entrypoint and explicit portable runtime dependencies."""
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]


def test_default_app_opens_only_current_workbench_and_exports_real_round():
    app = AppTest.from_file(str(ROOT/'app.py'), default_timeout=60).run()
    assert not app.exception
    assert not any(item.key == 'demo_page' for item in app.radio)
    assert [tab.label for tab in app.tabs] == ['Mạng DAO', 'Đối chứng & kết quả', 'Đề xuất cho DAO']
    app.button(key='dlg_initialize').click().run()
    app.button(key='dlg_round').click().run()
    assert not app.exception and app.session_state['dlg_sim'].round == 1
    assert json.loads(app.session_state['dlg_export'])['snapshot']['round'] == 1
    evidence = app.session_state['dlg_research_evidence']
    assert len(evidence['rows']) == 5 and evidence['selected_validation']['conditions'] == 6


def test_current_package_has_only_explicit_runtime_and_complete_policy_summary(tmp_path):
    from tools.package_btl_demo import build, RUNTIME_FILES
    path = build(tmp_path/'demo.zip')
    with ZipFile(path) as archive:
        names = set(archive.namelist())
        assert set(RUNTIME_FILES) <= names
        assert not any(n.startswith(('dao_demo/data/', 'qc1_', 'RESEARCH_HANDOVER',
            'artifacts/streamlit_demo/', 'artifacts/adaptive_governance/',
            'artifacts/adaptive_delegation/runs/')) for n in names)
        assert not names.intersection({'dao_demo/views.py', 'dao_demo/adaptive_views.py', 'qc2/app.py'})
        assert len(archive.read('artifacts/adaptive_delegation/summary.csv').splitlines()) == 321
        for name, digest in json.loads(archive.read('MANIFEST_SHA256.json')).items():
            assert hashlib.sha256(archive.read(name)).hexdigest() == digest
        assert path.stat().st_size < 5_000_000


def test_old_cli_alias_starts_same_current_entrypoint(monkeypatch):
    import project
    calls = []
    monkeypatch.setattr(project.subprocess, 'call', lambda command, **kwargs: calls.append(command) or 0)
    assert project.main(['qc2-ui', '--port', '8517']) == 0
    assert str(ROOT/'app.py') in calls[0]
    assert '8517' in calls[0]
    assert not any('qc2/app.py' in part for part in calls[0])

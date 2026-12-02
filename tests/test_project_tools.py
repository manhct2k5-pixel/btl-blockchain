"""Check cleanup boundaries and the stable project entry point."""
import importlib.util
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('clean_caches', ROOT / 'tools/clean_caches.py')
cleaner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cleaner)


def test_cleanup_dry_run_preserves_files(tmp_path):
    cache = tmp_path / 'src/__pycache__'
    cache.mkdir(parents=True)
    (cache / 'generated.pyc').write_bytes(b'cache')
    assert cleaner.clean(tmp_path)['count'] == 1
    assert cache.is_dir()


def test_cleanup_removes_only_caches(tmp_path):
    for name in ('src/__pycache__', '.pytest_cache', 'research/raw_data', '.venv/__pycache__'):
        path = tmp_path / name
        path.mkdir(parents=True)
        (path / 'keep.txt').write_text(name)
    result = cleaner.clean(tmp_path, apply=True)
    assert result['count'] == 2
    assert (tmp_path / 'research/raw_data/keep.txt').is_file()
    assert (tmp_path / '.venv/__pycache__/keep.txt').is_file()
    assert not (tmp_path / 'src/__pycache__').exists()


def test_cleanup_preserves_versioned_and_custom_python_environments(tmp_path):
    for name in ('.venv-v3', '.venv-demo', 'venv-analysis', 'custom_python'):
        cache = tmp_path / name / 'Lib/__pycache__'
        cache.mkdir(parents=True)
        (cache / 'keep.pyc').write_bytes(b'environment cache')
        if name == 'custom_python':
            (tmp_path / name / 'pyvenv.cfg').write_text('home = python')
    generated = tmp_path / 'src/__pycache__'
    generated.mkdir(parents=True)
    (generated / 'remove.pyc').write_bytes(b'project cache')
    result = cleaner.clean(tmp_path, apply=True)
    assert result['count'] == 1 and not generated.exists()
    assert all((tmp_path / name / 'Lib/__pycache__/keep.pyc').exists()
               for name in ('.venv-v3', '.venv-demo', 'venv-analysis', 'custom_python'))


def test_cli_help_works_outside_project(tmp_path):
    result = subprocess.run([sys.executable, str(ROOT / 'project.py'), '--help'],
                            cwd=tmp_path, capture_output=True, text=True)
    assert result.returncode == 0
    assert 'run' in result.stdout and 'clean' in result.stdout


def test_invalid_port_is_rejected_without_starting_server():
    result = subprocess.run([sys.executable, str(ROOT / 'project.py'), 'run', '--port', '0'],
                            capture_output=True, text=True)
    assert result.returncode == 2


def test_root_app_entrypoint_runs():
    from streamlit.testing.v1 import AppTest
    at = AppTest.from_file(str(ROOT / 'app.py'), default_timeout=45).run()
    assert not at.exception
    assert at.selectbox(key='btl_alpha').value == '1/3'
    at.selectbox(key='btl_alpha').select('1/4').run()
    assert not at.exception
    at.radio(key='demo_page').set_value('Đối chiếu thực tế').run()
    at.selectbox(key='btl_type').select('poi').run()
    assert not at.exception

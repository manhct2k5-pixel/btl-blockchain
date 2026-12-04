"""Package only the current demo and its explicit runtime dependency set."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
RUNTIME_FILES = (
    'app.py', 'project.py', 'requirements-streamlit.txt', '.streamlit/config.toml',
    'dao_demo/__init__.py', 'dao_demo/style.py', 'dao_demo/delegation_views.py',
    'qc2/__init__.py', 'qc2/mechanism.py', 'qc2/simulator.py', 'qc2/dynamic.py',
)
DOCUMENTS = (
    'docs/DELEGATION_DEMO.md', 'docs/DELEGATION_MODEL.md', 'docs/DELEGATION_REPORT.md',
    'docs/CURRENT_DEMO.md',
)
EVIDENCE = ('summary.csv', 'selection.json', 'protocol.json', 'presets.json',
            'historical_verification.json', 'historical_draft_raw_replay.csv')


def build(output=None):
    out = Path(output) if output else ROOT/'artifacts/current_demo/DAO_Governance_Simulator.zip'
    out.parent.mkdir(parents=True, exist_ok=True)
    names = list(RUNTIME_FILES) + list(DOCUMENTS)
    names += ['artifacts/adaptive_delegation/'+name for name in EVIDENCE]
    names += [p.relative_to(ROOT).as_posix() for p in sorted(
        (ROOT/'artifacts/adaptive_delegation/figures').glob('*')) if p.suffix in ('.png','.svg','.csv')]
    manifest = {}
    with ZipFile(out, 'w', ZIP_DEFLATED) as archive:
        for name in dict.fromkeys(names):
            data = (ROOT/name).read_bytes()
            manifest[name] = hashlib.sha256(data).hexdigest()
            archive.writestr(name, data)
        archive.writestr('README.txt',
            'DAO Governance Simulator - current Adaptive Delegation demo only.\n'
            'Python 3.12+; install requirements-streamlit.txt first.\n'
            'python -m venv .venv\n'
            'python -m pip install -r requirements-streamlit.txt\n'
            'python project.py run\n'
            'Open http://127.0.0.1:8501. The app opens directly to the current demo.\n'
            'Three tabs: DAO network, paired comparison, policy evidence.\n'
            'Activate your virtual environment before running the commands above.\n'
            'Full historical datasets and research pipelines remain in the repository.\n'
            'All 320 policy summary rows are included; redundant raw runs are omitted.\n')
        archive.writestr('MANIFEST_SHA256.json', json.dumps(manifest, indent=2))
    with ZipFile(out) as archive:
        assert archive.testzip() is None
        assert len(archive.namelist()) == len(set(archive.namelist()))
        for name, digest in manifest.items():
            assert hashlib.sha256(archive.read(name)).hexdigest() == digest, name
    print(out)
    return out


if __name__ == '__main__':
    build()

"""Package only the dependencies and frozen inputs used by app.py."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]


def build():
    out = ROOT / 'artifacts/streamlit_demo/Decentraland_BTL_Streamlit.zip'
    out.parent.mkdir(parents=True, exist_ok=True)
    names = ['app.py', 'project.py', 'qc1_v3/__init__.py', 'qc1_v3/common.py',
             'qc1_v3/mechanism.py', 'docs/DEMO_BTL.md', 'docs/UPGRADE_REVIEW_20261202.md',
             'docs/EXPERIMENT_T_ALPHA_PROTOCOL.md', 'requirements-streamlit.txt',
             'tools/run_demo_grid.py',
             '.streamlit/config.toml',
             'RESEARCH_HANDOVER_V2/data/proposal_cards.json.gz']
    names += [p.relative_to(ROOT).as_posix() for p in sorted((ROOT/'dao_demo').glob('*.py'))]
    names += [p.relative_to(ROOT).as_posix() for p in sorted((ROOT/'dao_demo/data').glob('*')) if p.is_file()]
    upgrade = ROOT/'artifacts/demo_upgrade_20261202'
    guide = upgrade/'Huong_dan_demo_T_Alpha.docx'
    if guide.exists():
        names.append(guide.relative_to(ROOT).as_posix())
    for pattern in ['*.csv', '*.png', '*.json']:
        names += [p.relative_to(ROOT).as_posix() for p in sorted((upgrade/'experiments').glob(pattern))]
    for name in ['test_results.json', 'data_audit.json', 'document_verification.json',
                 'grid_verification.json', 'changed_files.json']:
        report = upgrade/'review'/name
        if report.exists():
            names.append(report.relative_to(ROOT).as_posix())
    names += ['RESEARCH_HANDOVER_V3/' + p for p in [
        'REPLAY_SUMMARY.csv', 'HISTORICAL_REPLAY_V3.csv', 'PRE_POST_REFORM_DATA.csv',
        'ROBUST_SCENARIO_REGIONS.csv', 'research_results_v3.xlsx',
        'figures/01_data_coverage.csv', 'figures/14_pareto_frontier.csv']]
    manifest = {}
    with ZipFile(out, 'w', compression=ZIP_DEFLATED) as archive:
        for name in names:
            data = (ROOT / name).read_bytes()
            manifest[name] = hashlib.sha256(data).hexdigest()
            archive.writestr(name, data)
        archive.writestr('README.txt', 'Python 3.12+ (tested Windows Python 3.14).\n'
            'python -m venv .venv\n.venv\\Scripts\\python.exe -m pip install -r requirements-streamlit.txt\n'
            '.venv\\Scripts\\python.exe project.py run --port 8503\n'
            'Open http://127.0.0.1:8503\n'
            'See docs/DEMO_BTL.md and the illustrated Word guide in artifacts/demo_upgrade_20261202/.\n'
            'Includes full reference rounds and config. Data/computation work offline after dependencies are installed.\n'
            'Compact package supports project.py run; full research/maintenance tools remain in the repository.\n')
        archive.writestr('MANIFEST_SHA256.json', json.dumps(manifest, indent=2))
    with ZipFile(out) as archive:
        assert archive.testzip() is None
        for name, digest in manifest.items():
            assert hashlib.sha256(archive.read(name)).hexdigest() == digest
    print(out)
    return out


if __name__ == '__main__':
    build()

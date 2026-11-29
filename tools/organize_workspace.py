"""One-time, reversible relocation of the existing research workspace."""
from pathlib import Path
import hashlib
import json
import shutil

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'research'
AUDIT = ROOT / 'artifacts/maintenance'
DIRECTORIES = ('audit_dao', 'baseline', 'ch3_3_2_2_evidence', 'ch3_3_3_1',
               'ch3_3_3_2', 'chapter3_final', 'chapter4', 'data_enrichment',
               'Decentraland', 'security-audit-20261120')

def sha(path):
    return hashlib.file_digest(path.open('rb'), 'sha256').hexdigest()

def main():
    if DEST.exists():
        raise SystemExit('Already organized; relocation will not be repeated.')
    sources = [ROOT / name for name in DIRECTORIES]
    sources += sorted(p for p in ROOT.iterdir() if p.is_file()
                      and (p.name.startswith('CH3_') or p.suffix == '.zip'
                           or p.name in ('audit_dao.py', 'audit_dao_extra.py',
                                         'finalize_audit_report.py', 'BAO_CAO_KIEM_TRA_DU_LIEU_DAO.md')))
    assert all(p.exists() and p.resolve().parent == ROOT for p in sources)
    files = {}
    for source in sources:
        for path in ([source] if source.is_file() else source.rglob('*')):
            if path.is_file() and not any(n in path.parts for n in ('.git', '__pycache__', '.pytest_cache', '.venv')):
                files[path.relative_to(ROOT).as_posix()] = sha(path)
    AUDIT.mkdir(parents=True, exist_ok=True)
    manifest = dict(operation='relocate_without_content_changes', prefix='research', files=files)
    (AUDIT / 'RELOCATION_MANIFEST.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding='utf-8')
    DEST.mkdir()
    for source in sources:
        shutil.move(str(source), str(DEST / source.name))
    assert all(sha(DEST / name) == value for name, value in files.items())
    snapshots = AUDIT / 'snapshots'
    snapshots.mkdir(exist_ok=True)
    for name in ('service.py', 'VERIFICATION.json', 'MODEL_MANIFEST.json'):
        shutil.copy2(DEST / 'chapter4/dao_risk_simulator' / name, snapshots / (name + '.before'))
    print(f'Relocated {len(sources)} entries; verified {len(files)} file hashes.')

if __name__ == '__main__':
    main()

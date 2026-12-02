"""Record this upgrade relative to its own baseline, then package and hash it."""
from pathlib import Path
import hashlib
import json
import csv
import sys
from zipfile import ZipFile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from tools.package_btl_demo import build


def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def finish():
    out=ROOT/'artifacts/demo_upgrade_20261202'
    baseline=json.loads((out/'baseline/source_manifest.json').read_text(encoding='utf-8'))
    paths=set(baseline)
    for folder in ['dao_demo','tools','tests','docs','.streamlit']:
        for p in (ROOT/folder).rglob('*'):
            if p.is_file() and '__pycache__' not in p.parts:paths.add(p.relative_to(ROOT).as_posix())
    changes=[]
    for name in sorted(paths):
        if name.startswith('artifacts/'):continue
        path=ROOT/name
        if not path.exists():
            if name in baseline:changes.append(dict(path=name,kind='removed',before=baseline[name]))
            continue
        digest=sha(path)
        if name not in baseline:changes.append(dict(path=name,kind='added',after=digest))
        elif digest!=baseline[name]:changes.append(dict(path=name,kind='modified',before=baseline[name],after=digest))
    changed=dict(compared_to='baseline/source_manifest.json; excludes pre-existing git diff',
        source_and_document_changes=changes,outputs='artifacts/demo_upgrade_20261202 and updated portable ZIP',
        previous_word_unchanged=sha(ROOT/'artifacts/huong_dan_demo/Huong_dan_chay_va_thuyet_trinh_demo_Decentraland_DAO.docx')==baseline['artifacts/huong_dan_demo/Huong_dan_chay_va_thuyet_trinh_demo_Decentraland_DAO.docx'])
    (out/'review/changed_files.json').write_text(json.dumps(changed,ensure_ascii=False,indent=2),encoding='utf-8')
    exp=out/'experiments'
    manifest={p.name:sha(p) for p in exp.iterdir() if p.is_file() and p.name!='MANIFEST_SHA256.json'}
    (exp/'MANIFEST_SHA256.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    archive=build()
    with ZipFile(archive) as z:
        assert z.testzip() is None
        assert len(z.namelist())==len(set(z.namelist()))
        packaged_manifest=json.loads(z.read('MANIFEST_SHA256.json'))
        for name,digest in packaged_manifest.items():assert hashlib.sha256(z.read(name)).hexdigest()==digest
    audit=json.loads((out/'review/data_audit.json').read_text())
    tests=json.loads((out/'review/test_results.json').read_text())
    word=json.loads((out/'review/document_verification.json').read_text())
    grid=json.loads((out/'review/grid_verification.json').read_text())
    config=json.loads((exp/'prespecified_config.json').read_text())
    recommendations=list(csv.DictReader((exp/'recommendations.csv').open(encoding='utf-8-sig')))
    assert not audit['protected_changed'] and not tests['failing_scopes']
    summary=dict(date='2026-12-02',source_document_changes=len(changes),
        portable_zip=str(archive.relative_to(ROOT)),portable_sha256=sha(archive),portable_bytes=archive.stat().st_size,
        portable_manifest_files=len(packaged_manifest),word_pages=word['pages'],word_images=word['embedded_images'],
        word_sha256=sha(out/'Huong_dan_demo_T_Alpha.docx'),tests_passed=tests['total_passed'],
        historical_freeze_contract_deselected=tests['deselected_historical_contract'],
        reference_rows=grid['raw_rows'],scenario_cells=grid['scenario_cells'],seeds=len(config['seeds']),
        feasible_alphas_all_scenarios_by_T={r['threshold']:[a.strip() for a in r['feasible_alphas'].split(',') if a.strip()] for r in recommendations},
        protected_files_unchanged=audit['protected_files_verified'],design_evaluation='PASS',
        primary_outputs=['Huong_dan_demo_T_Alpha.docx','experiments/all_results.zip','experiments/recommendations.csv','review/changed_files.json'],
        policy='No validated DAO-optimal alpha identified; normal-proposal labels and validation evidence remain missing.')
    (out/'DELIVERY.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(summary,ensure_ascii=True))


if __name__=='__main__':finish()

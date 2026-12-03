"""Package current adaptive outputs and record source/output fingerprints."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import hashlib,json,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from tools.package_btl_demo import build
from dao_demo.engine import export_json
import pandas as pd

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def run():
    out=ROOT/'artifacts/adaptive_governance';review=out/'review'
    word=out/'Huong_dan_Adaptive_DAO_Governance.docx'
    verification=json.loads((review/'document_verification.json').read_text())
    verification['sha256']=sha(word)
    (review/'document_verification.json').write_text(export_json(verification),encoding='utf-8')
    with ZipFile(out/'baseline/source_before.zip') as z:
        before={n.replace('\\','/'):hashlib.sha256(z.read(n)).hexdigest() for n in z.namelist() if not n.endswith('/') and '__pycache__' not in n}
    changes=[]
    for folder in ['dao_demo','tools','docs','tests']:
        for p in (ROOT/folder).rglob('*'):
            if p.is_file() and '__pycache__' not in p.parts:
                name=p.relative_to(ROOT).as_posix();digest=sha(p)
                if before.get(name)!=digest:changes.append(dict(path=name,kind='modified' if name in before else 'added',sha256=digest))
    changes += [dict(path='.gitignore',kind='modified',reason='Ignore native Word QA previews'),dict(path='README.md',kind='modified',reason='Describe sixth page and new results')]
    (review/'changed_files.json').write_text(export_json(changes),encoding='utf-8')
    files=[p for p in out.glob('*') if p.is_file() and p.suffix in ['.csv','.gz','.png','.json']]
    files += [ROOT/'docs/ADAPTIVE_RESULTS.md',ROOT/'docs/ADAPTIVE_PROTOCOL.md']
    manifest={p.relative_to(ROOT).as_posix():sha(p) for p in files}
    resultzip=out/'Adaptive_research_results.zip'
    with ZipFile(resultzip,'w',ZIP_DEFLATED) as z:
        for p in files:z.write(p,p.relative_to(ROOT).as_posix())
        z.writestr('MANIFEST_SHA256.json',export_json(manifest))
    archive=build()
    with ZipFile(archive) as z:
        assert z.testzip() is None and len(z.namelist())==len(set(z.namelist()))
        packaged=json.loads(z.read('MANIFEST_SHA256.json'))
        for name,digest in packaged.items():assert hashlib.sha256(z.read(name)).hexdigest()==digest
    test=json.loads((review/'test_results.json').read_text())
    audit=json.loads((review/'data_audit.json').read_text())
    assert not test['failing_scopes'] and not audit['protected_changed']
    best=pd.read_csv(out/'best_by_type.csv');chosen=best[(best.scope=='draft')&(best.mechanism=='T_only')&(best.L_budget==.02)]
    summary=dict(date='2026-12-02',portable_sha256=sha(archive),portable_bytes=archive.stat().st_size,
        result_zip_sha256=sha(resultzip),word_sha256=sha(word),word_pages=verification['pages'],
        full_suite_passed=test['total_passed'],historical_contract_deselected=test['deselected_historical_contract'],
        protected_unchanged=audit['protected_files_verified'],source_changes=len(changes),
        candidate=chosen.to_dict('records'),limitations='Exploratory gradeB; small samples and reused history. No normal-proposal labels; empirical-template ABM is not validated social behavior.',
        design_evaluation='PASS; independent agent, same provider fallback',
        numerical_verification=json.loads((review/'numerical_verification.json').read_text()))
    (review/'delivery.json').write_text(export_json(summary),encoding='utf-8')
    print(export_json({k:v for k,v in summary.items() if k not in ['candidate','numerical_verification']}))

if __name__=='__main__':run()

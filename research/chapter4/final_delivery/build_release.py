"""Build a small runtime distribution, preserving code and explicit data-slice provenance."""
import csv,shutil,tempfile,sys,zipfile
from pathlib import Path
from delivery_common import ROOT,WS,read,dump,sha,protect

def build_stage():
    stage=Path(tempfile.mkdtemp(prefix='dao-ch4-stage-'))/'dao_risk_release';stage.mkdir()
    source=read(WS/'chapter4/dao_risk_simulator/MODEL_MANIFEST.json')['files'];copied={};slices=[]
    def copy(rel):
        dest=stage/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(WS/rel,dest);copied[rel]=sha(WS/rel)
    for rel in source:copy(rel)
    data=['chapter4/initialization/outputs/SUMMARY.json','chapter4/mechanisms/quadratic_voting/SUMMARY.json',
        'chapter4/mechanisms/quadratic_voting/QV_RESULTS.csv','chapter4/mechanisms/vote_escrow_capping/CAPPING_RESULTS.csv',
        'chapter4/experiments/sensitivity_analysis_audit_v2/CROSSOVER_BOOTSTRAP_RESULTS.json',
        'chapter4/experiments/sensitivity_analysis_audit_v2/BOOTSTRAP_PAIRED_INPUT.json',
        'chapter4/experiments/sensitivity_analysis_audit_v2/CROSSOVER_BOOTSTRAP_DRAWS.csv',
        'data_enrichment/rule_source_versions.csv','chapter4/dao_risk_simulator/VERIFICATION.json',
        'chapter4/dao_risk_simulator/MODEL_MANIFEST.json','chapter4/dao_risk_simulator/requirements.txt',
        'chapter4/dao_risk_simulator/tests/test_ui.py']
    for rel in data:copy(rel)
    for p in (WS/'data_enrichment/raw_downloads').iterdir():
        if p.is_file() and (p.name.startswith('historical_rule_') or p.name.startswith('outcome_utils_')):copy(p.relative_to(WS).as_posix())
    for p in (WS/'chapter4/dao_risk_simulator/demos').rglob('*'):
        if p.is_file():copy(p.relative_to(WS).as_posix())
    with (WS/'chapter4/mechanisms/quadratic_voting/QV_RESULTS.csv').open(encoding='utf-8-sig',newline='') as f:
        ids={r['snapshot_id'] for r in csv.DictReader(f) if r['mode']=='HISTORICAL_B_BINDING'}
    assert len(ids)==1023
    for rel in ['baseline/BASELINE_VALIDATION.csv','data_enrichment/proposal_metadata.csv','data_enrichment/recent/proposal_metadata.csv',
                'data_enrichment/votes_recovered.csv','data_enrichment/recent/votes_recovered.csv']:
        with (WS/rel).open(encoding='utf-8-sig',newline='') as f:
            reader=csv.DictReader(f);fields=reader.fieldnames;selected=[r for r in reader if r['snapshot_id'] in ids]
        dest=stage/rel;dest.parent.mkdir(parents=True,exist_ok=True)
        with dest.open('w',encoding='utf-8',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=fields);writer.writeheader();writer.writerows(selected)
        with dest.open(encoding='utf-8',newline='') as f:assert list(csv.DictReader(f))==selected
        slices.append(dict(path=rel,source_sha256=sha(WS/rel),runtime_sha256=sha(dest),rows=len(selected),
            selection='snapshot_id in frozen HISTORICAL_B_BINDING; all original columns/values retained',not_full_original_file=True))
    assert sum(s['rows'] for s in slices if s['path'].endswith('votes_recovered.csv'))==63662
    shutil.copy2(ROOT/'requirements-lock.txt',stage/'requirements-lock.txt')
    (stage/'release_tests').mkdir();shutil.copy2(ROOT/'test_runtime_release.py',stage/'release_tests/test_runtime_release.py')
    shutil.copy2(ROOT/'RUNTIME_README.md',stage/'README.md')
    dump(stage/'RELEASE_SOURCE_MANIFEST.json',dict(unchanged_files=copied,derived_runtime_slices=slices,
        scope='RUNTIME_APP_AND_BINDING_HISTORY_NOT_FULL_RESEARCH_REPOSITORY',
        original_research_results_untouched=True,source_model_manifest_sha256=sha(WS/'chapter4/dao_risk_simulator/MODEL_MANIFEST.json')))
    for p in (ROOT/'release_assets').glob('*') if (ROOT/'release_assets').exists() else []:
        if p.is_file():shutil.copy2(p,stage/p.name)
    manifest={p.relative_to(stage).as_posix():sha(p) for p in sorted(stage.rglob('*')) if p.is_file()}
    dump(stage/'RELEASE_FILE_MANIFEST.json',manifest)
    dump(ROOT/'PACKAGE_STAGE.json',dict(path=str(stage),files=len(manifest)+1,bytes=sum(p.stat().st_size for p in stage.rglob('*') if p.is_file()),
        unchanged_code_and_data_files=len(copied),derived_slices=slices,prior_files_unchanged=protect()))
    print(stage);return stage

def zip_stage(stage):
    output=ROOT/'DAO_Risk_Simulator_Runtime.zip'
    with zipfile.ZipFile(output,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in sorted(stage.rglob('*')):
            if p.is_file() and not any(n in p.parts for n in ('__pycache__','.pytest_cache')):z.write(p,'dao_risk_release/'+p.relative_to(stage).as_posix())
    with zipfile.ZipFile(output) as z:
        assert z.testzip() is None
        for n in z.namelist():
            p=__import__('pathlib').PurePosixPath(n)
            assert not p.is_absolute() and '..' not in p.parts and ':' not in n
        dest=Path(tempfile.mkdtemp(prefix='dao-ch4-unpacked-'));z.extractall(dest)
    extracted=dest/'dao_risk_release';m=read(extracted/'RELEASE_FILE_MANIFEST.json')
    for n,h in m.items():assert sha(extracted/n)==h,n
    dump(ROOT/'PACKAGE_ZIP_VERIFICATION.json',dict(zip_path=str(output),zip_sha256=sha(output),zip_bytes=output.stat().st_size,
        extracted_path=str(extracted),crc_passed=True,path_traversal_check_passed=True,extracted_file_hashes_match=len(m),
        runtime_tests_pending=True))
    print(extracted);return extracted
if __name__=='__main__':zip_stage(build_stage())

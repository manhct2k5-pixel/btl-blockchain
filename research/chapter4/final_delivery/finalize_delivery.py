"""Final integrity/editorial checks and reproducibility manifest. No model mutation."""
import sys,re,json,zipfile
from pathlib import Path
from delivery_common import ROOT,WS,read,dump,sha,protect

def main():
    required=['CH4_INTEGRATED_DRAFT.md','CH4_CROSS_SECTION_AUDIT.md','CH4_NUMERICAL_REFERENCE.md',
        'CH4_FIGURE_REGISTER.md','CH4_CITATION_REVIEW.md','CH4_LIMITATIONS.md','APP_RELEASE_CHECK.md',
        'DEMO_PRESENTATION_SCRIPT.md','FINAL_RESEARCH_REVIEW.md','README.md']
    for name in required:assert (ROOT/name).is_file() and (ROOT/name).stat().st_size>0,name
    full=read(ROOT/'FULL_REPOSITORY_VERIFICATION.json')
    assert full['total_passed']==505 and full['scopes']==15 and full['isolated_venv'] and not full['include_system_site_packages']
    assert full['failures']==full['errors']==full['skips']==0
    log=(ROOT/'EXTRACTED_RUNTIME_TEST_LOG.txt').read_text(encoding='utf-16')
    assert re.search(r'24 passed',log) and not re.search(r'\d+ (failed|skipped|errors?)',log)
    browser=read(ROOT/'PLAYWRIGHT_DOWNLOAD_CHECK.json');assert browser['native_download_passed'] and browser['fixture_json_equal'] and browser['rerun_same_input_hash']
    assert sha(ROOT/'BROWSER_EXPORTED_SCENARIO.json')==browser['sha256']
    demos=read(ROOT/'DEMO_REEXECUTION.json');assert demos['cases_passed']==5 and demos['exact_saved_results_match']
    numeric=read(ROOT/'NUMERICAL_AUDIT.json');assert numeric['all_sensitivity_counts_match'] and numeric['sensitivity_cells']==56 and numeric['sensitivity_rows']==27034
    text=(ROOT/'CH4_INTEGRATED_DRAFT.md').read_text(encoding='utf-8')
    expected=[f'4.{section}.{i}' for section,n in ((1,2),(2,3),(3,8),(4,5),(5,6)) for i in range(1,n+1)]
    actual=re.findall(r'^### (4\.\d+\.\d+)\.',text,re.M);assert actual==expected,(actual,expected)
    assert re.findall(r'\\tag\{(4\.\d+)\}',text)==[f'4.{i}' for i in range(1,6)]
    assert re.findall(r'^\*\*Bảng (4\.\d+)\.',text,re.M)==[f'4.{i}' for i in range(1,8)]
    assert re.findall(r'^\*\*Hình (4\.\d+)\.',text,re.M)==[f'4.{i}' for i in range(1,5)]
    images=re.findall(r'!\[[^\]]*\]\(([^)]+)\)',text);assert len(images)==4
    for rel in images:assert (ROOT/rel).is_file(),rel
    for p in ROOT.glob('*.md'):
        content=p.read_text(encoding='utf-8');assert '\ufffd' not in content and 'v? c?c' not in content,p.name
    package=read(ROOT/'PACKAGE_ZIP_VERIFICATION.json');zpath=Path(package['zip_path'])
    assert sha(zpath)==package['zip_sha256']
    with zipfile.ZipFile(zpath) as z:
        assert z.testzip() is None
        m=json.loads(z.read('dao_risk_release/RELEASE_FILE_MANIFEST.json'))
        import hashlib
        for name,h in m.items():assert hashlib.sha256(z.read('dao_risk_release/'+name)).hexdigest()==h,name
    package.update(runtime_tests_pending=False,runtime_tests_passed=24,native_download_and_import_verified=True)
    dump(ROOT/'PACKAGE_ZIP_VERIFICATION.json',package)
    prior=protect();assert prior==1967
    model=read(WS/'chapter4/dao_risk_simulator/MODEL_MANIFEST.json')
    for name,h in model['files'].items():assert sha(WS/name)==h,name
    source_paths=[WS/'chapter3_final/CH3_MASTER_DRAFT.md',WS/'chapter3_final/CH3_TO_CH4_INTERFACE.md',
        WS/'chapter4/experiments/monte_carlo_main/MC_MAIN_RESULTS.csv',WS/'chapter4/experiments/monte_carlo_main/MC_MAIN_SUMMARY.json',
        WS/'chapter4/experiments/monte_carlo_main/PAIRED_COMPARISONS.json',
        WS/'chapter4/experiments/monte_carlo_main_audit_v2/CH4_4_3_REPORT_REVISED.md',
        WS/'chapter4/experiments/sensitivity_analysis_audit_v2/CH4_4_4_REPORT_REVISED.md',
        WS/'chapter4/experiments/sensitivity_analysis_audit_v2/TYPE_B_WORLD_LEVEL_RESULTS.csv',
        WS/'chapter4/dao_risk_simulator/CH4_4_5_REPORT_DRAFT.md']
    figures={p.relative_to(ROOT).as_posix():sha(p) for p in (ROOT/'figures').glob('*') if p.is_file()}
    manifest=dict(schema='CH4_FINAL_REPRODUCIBILITY_V1',audit_date_client='2026-11-20',timezone='Asia/Saigon',
        scope='AUDIT_EDIT_PACKAGE_ONLY_NO_NEW_MODELS_OR_EXPERIMENTS',
        seeds=dict(world_master=4302027,sensitivity_registered_unused=4302028,sensitivity_bootstrap=4302029,
            main_primary_paired_bootstrap=4302127,main_common_attempted_bootstrap=4302227,bootstrap_iterations=10000),
        model=model,environment=full,full_repository_tests=505,extracted_runtime_ui_executions=24,
        test_counts_must_not_be_added_as_distinct_tests=True,demo_reexecution=demos,
        protected_source_manifest=dict(path='PROTECTED_INPUTS.json',sha256=sha(ROOT/'PROTECTED_INPUTS.json'),files=prior),
        key_research_sources={p.relative_to(WS).as_posix():sha(p) for p in source_paths},
        numerical_audit_sha256=sha(ROOT/'NUMERICAL_AUDIT.json'),requirements_lock_sha256=sha(ROOT/'requirements-lock.txt'),
        reporting_requirements='requirements-reporting.txt',figures=figures,package=package,
        package_selection=read(ROOT/'PACKAGE_STAGE.json'),browser=browser,
        limitations=['SAME_WINDOWS_OS_NOT_FRESH_VM','LEVEL_A_SYNTHETIC_NOT_REAL_ATTACK_PROBABILITY',
            'RUNTIME_ZIP_NOT_FULL_RESEARCH_ARCHIVE','OFFICIAL_GLOBAL_TOC_AND_WORD_TEMPLATE_NOT_PROVIDED'],
        editorial_register=dict(subsections=actual,tables=7,figures=4,equations=5))
    dump(ROOT/'REPRODUCIBILITY_MANIFEST.json',manifest)
    dump(ROOT/'FINAL_DELIVERY_CHECK.json',dict(status='COMPLETE',required_documents=required+['REPRODUCIBILITY_MANIFEST.json'],
        repository_tests=505,runtime_ui_executions=24,demos_passed=5,prior_files_sha256_unchanged=prior,
        original_model_code_unchanged=True,numbering_and_image_links_checked=True,zip_crc_and_file_hashes_checked=True,
        no_new_experimental_worlds=True,word_content_ready_not_typeset=True))
    checksums={p.relative_to(ROOT).as_posix():sha(p) for p in sorted(ROOT.rglob('*')) if p.is_file() and p.name!='CHECKSUMS.json' and not any(n in p.parts for n in ('__pycache__','.pytest_cache'))}
    dump(ROOT/'CHECKSUMS.json',checksums)
    print(dict(status='COMPLETE',delivery_files=len(checksums),repository_tests=505,runtime_ui_executions=24,prior_files_unchanged=prior))
if __name__=='__main__':main()

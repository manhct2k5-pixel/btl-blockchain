"""Fresh-process verification. Never invokes old writers or changes finalized outputs."""
import os,re,subprocess,sys,json,platform,importlib.metadata
from provenance import ROOT,WS,read,dump,protect,sha
import service

SCOPES=[('initialization','chapter4/initialization/tests'),('behavior','chapter4/behavior/tests'),
 ('token_weighted','chapter4/mechanisms/token_weighted/tests'),('qv','chapter4/mechanisms/quadratic_voting/tests'),
 ('ve_cap','chapter4/mechanisms/vote_escrow_capping/tests'),('attack_model','chapter4/experiments/attack_model/tests'),
 ('pilot','chapter4/experiments/monte_carlo_pilot/tests'),('main_mc','chapter4/experiments/monte_carlo_main/tests'),
 ('main_audit_v2','chapter4/experiments/monte_carlo_main_audit_v2/tests'),
 ('sensitivity','chapter4/experiments/sensitivity_analysis/tests'),
 ('sensitivity_audit_v2','chapter4/experiments/sensitivity_analysis_audit_v2/tests'),
 ('baseline','baseline/tests'),('ch3_margins','ch3_3_3_1/tests'),('ch3_critical','ch3_3_3_2/tests'),
 ('app','chapter4/dao_risk_simulator/tests')]

def run():
    protected=protect();logs=[];counts={}
    env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONIOENCODING':'utf-8'}
    for name,path in SCOPES:
        p=WS/path
        if not p.is_dir():raise AssertionError('Missing scope: '+path)
        r=subprocess.run([sys.executable,'-m','pytest',str(p),'-q','-p','no:cacheprovider'],
            capture_output=True,text=True,encoding='utf-8',env=env)
        (ROOT/(name.upper()+'_TEST_LOG.txt')).write_text(r.stdout+r.stderr,encoding='utf-8')
        m=re.search(r'(\d+) passed',r.stdout)
        if r.returncode or not m or int(m.group(1))<=0 or re.search(r'\d+ (failed|skipped|xfailed|errors?)',r.stdout):
            raise AssertionError(name+': '+r.stdout[-5000:]+r.stderr[-1000:])
        counts[name]=int(m.group(1));assert protect()==protected
        line=f'{name}: {counts[name]} passed; sources SHA256 unchanged';logs.append(line);print(line,flush=True)
    demos=read(ROOT/'demos/DEMO_RESULTS.json');assert demos['all_passed'] and demos['count']==5
    manifest=service.module_manifest()
    result=dict(scope_counts=counts,total_tests=sum(counts.values()),app_tests=counts['app'],
        regression_tests=sum(v for k,v in counts.items() if k!='app'),failures=0,errors=0,skips=0,
        zero_collection=False,prior_files_unchanged=protect(),demo_cases_passed=5,
        model_fingerprint=manifest['model_fingerprint'],test_sources={p.relative_to(ROOT).as_posix():sha(p) for p in (ROOT/'tests').glob('*.py')},
        app_version=service.VERSION,python=sys.version,platform=platform.platform(),
        packages={k:importlib.metadata.version(k) for k in ('streamlit','pandas','numpy','plotly','pytest')})
    dump(ROOT/'VERIFICATION.json',result);dump(ROOT/'MODEL_MANIFEST.json',manifest)
    (ROOT/'TEST_EXECUTION_LOG.txt').write_text('\n'.join(logs)+'\n'+json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2));return result
if __name__=='__main__':run()

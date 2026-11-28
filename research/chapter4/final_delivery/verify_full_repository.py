"""Re-run existing tests in this interpreter; no legacy result writers are called."""
import ast,sys,subprocess,os,re,platform,importlib.metadata
from delivery_common import ROOT,WS,sha,read,dump,protect

def main():
    cfg=__import__('pathlib').Path(sys.prefix)/'pyvenv.cfg'
    if sys.prefix==sys.base_prefix or not cfg.is_file():raise RuntimeError('Use the isolated venv interpreter')
    if 'include-system-site-packages = false' not in cfg.read_text().lower():raise RuntimeError('Shared site packages not allowed')
    env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONIOENCODING':'utf-8','PYTHONNOUSERSITE':'1'}
    check=subprocess.run([sys.executable,'-m','pip','check'],capture_output=True,text=True,env=env)
    (ROOT/'PIP_CHECK_LOG.txt').write_text(check.stdout+check.stderr,encoding='utf-8')
    if check.returncode:raise RuntimeError(check.stdout+check.stderr)
    freeze=subprocess.run([sys.executable,'-m','pip','freeze'],capture_output=True,text=True,env=env,check=True)
    (ROOT/'requirements-lock.txt').write_text(freeze.stdout,encoding='utf-8')
    tree=ast.parse((WS/'chapter4/dao_risk_simulator/verify.py').read_text(encoding='utf-8'))
    scopes=ast.literal_eval(next(n.value for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='SCOPES' for t in n.targets)))
    counts={};start=protect();log=[]
    for name,rel in scopes:
        path=WS/rel
        if not path.is_dir():raise RuntimeError('Missing scope '+rel)
        r=subprocess.run([sys.executable,'-m','pytest',str(path),'-q','-p','no:cacheprovider'],cwd=WS,env=env,capture_output=True,text=True,encoding='utf-8')
        (ROOT/(name.upper()+'_TEST_LOG.txt')).write_text(r.stdout+r.stderr,encoding='utf-8')
        m=re.search(r'(\d+) passed',r.stdout)
        if r.returncode or not m or int(m.group(1))==0 or re.search(r'\d+ (failed|skipped|xfailed|errors?)',r.stdout):
            raise AssertionError(name+': '+r.stdout[-6000:]+r.stderr[-1000:])
        counts[name]=int(m.group(1));assert protect()==start
        line=f'{name}: {counts[name]} passed; original files SHA256 unchanged';print(line,flush=True);log.append(line)
    result=dict(python=sys.version,executable=sys.executable,prefix=sys.prefix,base_prefix=sys.base_prefix,
        isolated_venv=True,include_system_site_packages=False,pip_check_passed=True,scope_counts=counts,
        scopes=len(counts),total_passed=sum(counts.values()),failures=0,skips=0,errors=0,zero_collection=False,
        prior_files_unchanged=protect(),requirements_lock_sha256=sha(ROOT/'requirements-lock.txt'),
        packages={k:importlib.metadata.version(k) for k in ('streamlit','pandas','numpy','plotly','pytest')},
        working_directory=str(WS),platform=platform.platform())
    dump(ROOT/'FULL_REPOSITORY_VERIFICATION.json',result)
    (ROOT/'FINAL_TEST_EXECUTION_LOG.txt').write_text('\n'.join(log)+'\n',encoding='utf-8')
    print(result)
if __name__=='__main__':main()

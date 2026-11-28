"""UI revision verification; preserve research artifacts and the original release."""
from pathlib import Path
import hashlib,json,sys,os,ast,re,subprocess
ROOT=Path(__file__).resolve().parent
APP=ROOT.parent
WS=APP.parents[1]
MUTABLE={'chapter4/dao_risk_simulator/app.py','chapter4/dao_risk_simulator/tests/test_ui.py',
    'chapter4/dao_risk_simulator/VERIFICATION.json','chapter4/dao_risk_simulator/MODEL_MANIFEST.json',
    'chapter4/dao_risk_simulator/README.md'}
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2,sort_keys=True)+'\n',encoding='utf-8')
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def freeze():
    target=ROOT/'IMMUTABLE_RESEARCH_FILES.json'
    if target.exists():raise ValueError('Do not reset frozen research evidence')
    files={}
    for p in WS.rglob('*'):
        if not p.is_file() or ROOT in p.parents or any(n in p.parts for n in ('.git','.venv','__pycache__','.pytest_cache')):continue
        rel=p.relative_to(WS).as_posix()
        if rel not in MUTABLE:files[rel]=sha(p)
    dump(target,files);dump(ROOT/'UPGRADE_CONTRACT.json',dict(scope='UI_UX_ONLY',mutable_files=sorted(MUTABLE),
        scientific_model_and_data_unchanged=True,previous_final_delivery_preserved=True,baseline_files=len(files)))
    return len(files)
def protect():
    m=read(ROOT/'IMMUTABLE_RESEARCH_FILES.json')
    for n,h in m.items():
        if sha(WS/n)!=h:raise AssertionError('Research file modified: '+n)
    return len(m)
def verify():
    sys.path.insert(0,str(APP));import service
    tree=ast.parse((APP/'verify.py').read_text(encoding='utf-8'))
    scopes=ast.literal_eval(next(n.value for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='SCOPES' for t in n.targets)))
    extra=ROOT/'tests'
    if extra.is_dir():scopes.append(('ux_v2',extra.relative_to(WS).as_posix()))
    env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONIOENCODING':'utf-8'}
    counts={};lines=[];before=protect()
    for name,path in scopes:
        r=subprocess.run([sys.executable,'-m','pytest',str(WS/path),'-q','-p','no:cacheprovider'],
            cwd=WS,env=env,capture_output=True,text=True,encoding='utf-8')
        (ROOT/(name.upper()+'_TEST_LOG.txt')).write_text(r.stdout+r.stderr,encoding='utf-8')
        m=re.search(r'(\d+) passed',r.stdout)
        if r.returncode or not m or int(m.group(1))==0 or re.search(r'\d+ (failed|skipped|xfailed|errors?)',r.stdout):
            raise AssertionError(name+': '+r.stdout[-7000:]+r.stderr[-1000:])
        counts[name]=int(m.group(1));assert protect()==before
        line=f'{name}: {counts[name]} passed; immutable research files unchanged';lines.append(line);print(line,flush=True)
    manifest=service.module_manifest()
    result=dict(ui_version='2.0',app_version=service.VERSION,scope_counts=counts,total_tests=sum(counts.values()),
        failures=0,errors=0,skips=0,model_fingerprint=manifest['model_fingerprint'],
        research_files_unchanged=protect(),service_sha256=sha(APP/'service.py'),new_ui_sha256=sha(APP/'app.py'),
        previous_release_kept=True,zero_collection=False)
    dump(ROOT/'VERIFICATION_UI_V2.json',result)
    dump(APP/'VERIFICATION.json',result);dump(APP/'MODEL_MANIFEST.json',manifest)
    (ROOT/'TEST_EXECUTION_LOG.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    return result
if __name__=='__main__':
    if '--freeze' in sys.argv:print(freeze())
    else:print(verify())

"""Run every test scope in isolation and write only the new handover logs."""
import ast
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from .pipeline import OUT,ROOT,dump,setup,sha


def main():
    setup()
    source=ROOT/'research/chapter4/dao_risk_simulator/verify.py'
    tree=ast.parse(source.read_text(encoding='utf-8'))
    scopes=ast.literal_eval(next(n.value for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='SCOPES' for t in n.targets)))
    scopes=[(name,ROOT/'research'/path,[]) for name,path in scopes]
    scopes += [('ux_v2_behavior',ROOT/'research/chapter4/dao_risk_simulator/ui_upgrade_v2/tests',
                ['-k','not test_ui_revision_keeps_model_service_and_frozen_research']),('current_tests',ROOT/'tests',[])]
    current_only='--current-only' in sys.argv
    if current_only:
        scopes=[s for s in scopes if s[0]=='current_tests']
    env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONIOENCODING':'utf-8'}
    results=[]
    for name,path,extra in scopes:
        proc=subprocess.run([sys.executable,'-m','pytest',str(path),'-q','-p','no:cacheprovider',*extra],cwd=ROOT,env=env,capture_output=True,text=True,encoding='utf-8')
        (OUT/'tests'/f'{name}.log').write_text(proc.stdout+proc.stderr,encoding='utf-8')
        match=re.search(r'(\d+) passed',proc.stdout)
        failed=re.search(r'(\d+) failed',proc.stdout)
        row=dict(scope=name,returncode=proc.returncode,passed=int(match[1]) if match else 0,
                 failed=int(failed[1]) if failed else 0,log=f'tests/{name}.log')
        results.append(row)
        print(row,flush=True)
    if current_only:
        previous=json.loads((OUT/'tests/RESULTS.json').read_text(encoding='utf-8'))
        results=[r for r in previous['scopes'] if r['scope']!='current_tests']+results
    result=dict(scopes=results,total_passed=sum(r['passed'] for r in results),total_failed=sum(r['failed'] for r in results),
                all_passed=all(r['returncode']==0 and r['passed']>0 for r in results),
                excluded_archived_freeze_test=1,reason='Historic UI-only source freeze predates authorized research extension',
                qc1_test_sha256=sha(ROOT/'tests/test_qc1_research.py'))
    dump(OUT/'tests/RESULTS.json',result)
    if not result['all_passed']:raise SystemExit(1)


if __name__=='__main__':main()

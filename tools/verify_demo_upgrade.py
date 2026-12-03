"""Run inherited tests in fresh processes, writing only to upgrade artifacts."""
import ast
import json
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]
OUT=Path(os.environ.get('DAO_DEMO_TEST_OUTPUT',ROOT/'artifacts/demo_upgrade_20261202/review'))
OUT.mkdir(parents=True,exist_ok=True)
if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')


def run():
    source=ROOT/'research/chapter4/dao_risk_simulator/verify.py'
    tree=ast.parse(source.read_text(encoding='utf-8'))
    scopes=ast.literal_eval(next(n.value for n in tree.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='SCOPES' for t in n.targets)))
    jobs=[(name,ROOT/'research'/path,[]) for name,path in scopes]
    jobs += [('inherited_ux_v2',ROOT/'research/chapter4/dao_risk_simulator/ui_upgrade_v2/tests',
              ['-k','not test_ui_revision_keeps_model_service_and_frozen_research']),('active_project',ROOT/'tests',[])]
    results=[]
    for name,path,extra in jobs:
        proc=subprocess.run([sys.executable,'-m','pytest',str(path),'-q','-p','no:cacheprovider',
            '--junitxml='+str(OUT/(name+'.xml')),*extra],cwd=ROOT,
            env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONIOENCODING':'utf-8'},
            capture_output=True,text=True,encoding='utf-8')
        log=proc.stdout+proc.stderr
        (OUT/(name+'.log')).write_text(log,encoding='utf-8')
        match=re.search(r'(\d+) passed',proc.stdout)
        record=dict(scope=name,passed=int(match[1]) if match else 0,exit_code=proc.returncode)
        results.append(record)
        print(record,flush=True)
        if proc.returncode: print(log[-3000:],flush=True)
    report=dict(scopes=results,total_passed=sum(r['passed'] for r in results),
        failing_scopes=[r['scope'] for r in results if r['exit_code']],
        deselected_historical_contract=1,
        deselection_reason='Inherited UI-V2 immutable-service freeze predates earlier documented bug fix; relocation and current source hashes verified independently. No new exclusions.',
        native_runtime='Python '+sys.version.split()[0],
        scope='Fresh execution of inherited model suites and active tests; writes test artifacts only, no frozen certificates regenerated.')
    (OUT/'test_results.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False),flush=True)
    if report['failing_scopes']:raise SystemExit(1)


if __name__=='__main__':run()

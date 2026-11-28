"""Gates first, then exactly 100+20 generated pilot worlds, deterministic replay and audit."""
import json,subprocess,sys,socket
from unittest.mock import patch
from run_pilot import ROOT,WS,main,dump,protect,code_hashes,digest_file
from world_generator import digest

def suite(path,log):
    code="""import io,sys,unittest
s=io.StringIO();t=unittest.defaultTestLoader.discover(sys.argv[1],top_level_dir=sys.argv[1])
r=unittest.TextTestRunner(stream=s,verbosity=2).run(t)
print(s.getvalue());print('COUNT='+str(r.testsRun));sys.exit(0 if r.wasSuccessful() else 1)
"""
    r=subprocess.run([sys.executable,'-c',code,str(path)],capture_output=True,text=True,encoding='utf-8')
    (ROOT/log).write_text(r.stdout+r.stderr,encoding='utf-8')
    if r.returncode:raise AssertionError(r.stdout+r.stderr)
    return int(next(x.split('=',1)[1] for x in r.stdout.splitlines() if x.startswith('COUNT=')))
def verify():
    counts={}
    scopes=[('pilot',ROOT/'tests'),('attack_model',WS/'chapter4/experiments/attack_model/tests'),
        ('initialization',WS/'chapter4/initialization/tests'),('behavior',WS/'chapter4/behavior/tests'),
        ('token_weighted',WS/'chapter4/mechanisms/token_weighted/tests'),('qv',WS/'chapter4/mechanisms/quadratic_voting/tests'),
        ('ve_cap',WS/'chapter4/mechanisms/vote_escrow_capping/tests'),('baseline',WS/'baseline/tests'),
        ('ch3_margins',WS/'ch3_3_3_1/tests'),('ch3_critical',WS/'ch3_3_3_2/tests')]
    for name,path in scopes:counts[name]=suite(path,name.upper()+'_TEST_LOG.txt')
    gate=dict(status='PASSED',tests=counts,code_hash=digest(code_hashes()),contract_hash=digest_file(ROOT/'MC_EXPERIMENT_CONTRACT.json'))
    dump(ROOT/'PILOT_GATE.json',gate)
    with patch.object(socket,'socket',side_effect=RuntimeError('Pilot runs must be offline')):
        summary=main()
        main(['--output',str(ROOT/'replay'),'--reverse-mechanisms'])
    manifest=json.loads((ROOT/'RESULT_MANIFEST.json').read_text(encoding='utf-8'))
    for n,h in manifest.items():assert digest_file(ROOT/n)==h==digest_file(ROOT/'replay'/n),n
    results=json.loads((ROOT/'MC_RESULT_DETAILS.json').read_text(encoding='utf-8'))
    worlds=json.loads((ROOT/'WORLDS.json').read_text(encoding='utf-8'))
    assert len(worlds)==120 and len({w['world_id'] for w in worlds})==120
    assert len(results)==320 and len({(r['world_id'],r['mechanism']) for r in results})==320
    for r in results:
        if not r['attempted']:assert r['success'] is None
        if r.get('eligible') is not True:assert r['policy_success'] is None
        if r['attempted']:
            event=next(e for e in r['events'] if e['kind']==r['completion_event'])
            assert r['action_completed_at']==event['time']
    for w in worlds:
        rows=[r for r in results if r['world_id']==w['world_id']]
        if w['group']=='MAIN':
            assert len(rows)==3
            assert len({r['eligible'] for r in rows})==1
            assert len({r['attempted'] for r in rows})==1
    output=dict(test_counts=counts,total_tests=sum(counts.values()),failures=0,errors=0,
        unique_worlds=120,mechanism_world_rows=320,main_matched_triplets=100,pairwise_comparisons=300,
        independent_world_sampling_unit=True,level='A_SYNTHETIC_ASSUMPTION',empirically_calibrated=False,
        offline_pilot_executions=2,replay_not_additional_independent_worlds=True,
        byte_identical_outputs=len(manifest),prior_files_unchanged=protect(),large_scale_executed=False)
    dump(ROOT/'VERIFICATION.json',output);print(json.dumps(output,indent=2),flush=True)
    return output
if __name__=='__main__':verify()

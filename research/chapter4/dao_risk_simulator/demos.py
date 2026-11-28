"""Registered illustrative cases; selection does not estimate attack frequency."""
import json
from pathlib import Path
import service as s
from provenance import ROOT,dump,protect

CONTRACT={
 'demo1_tw':dict(template='SWITCH',replicate=95,expected='Unequal source VP; TW options equal exact source tally; direct module parity'),
 'demo2_qv_split':dict(template='SPLIT',replicate=9,expected='Fixed source and cash; k=1->4 increases sqrt score; TW unchanged'),
 'demo3_capping':dict(template='SPLIT',replicate=9,expected='Changing cap changes effective weights, source VP fixed; no universal safety ranking'),
 'demo4_ve':dict(template='VE_MOBILIZE',replicate=22,expected='Amount doubling doubles points at fixed remaining time; duration changes frozen end'),
 'demo5_information':dict(template='SPLIT',replicate=9,expected='Missing grant NOT_READY; uninformed targeted INFEASIBLE; valid grant eligible; general allocation NOT_READY')}

def save(name,bundle):
    folder=ROOT/'demos'/name;folder.mkdir(parents=True,exist_ok=True)
    for filename,data in s.export_bundle(bundle).items():(folder/filename).write_bytes(data)
    dump(folder/'actual.json',dict(summary=bundle['summary'],results=bundle['results'],paired=bundle.get('paired_comparisons',[])))

def run():
    folder=ROOT/'demos';folder.mkdir(exist_ok=True)
    dump(folder/'DEMO_CONTRACT.json',dict(master_seed=4302027,selection='ILLUSTRATIVE_PRIOR_SELECTED_CASES_NOT_A_RANDOM_RISK_SAMPLE',cases=CONTRACT))
    results={}
    q=s.build_scenario('SWITCH',replicate=95);b=s.run_scenario(q,['TW']);r=b['results'][0]
    assert len({v['vp'] for v in q['config']['voters'].values()})>1
    assert s.F(r['no_attack']['source_vp'])==sum(s.F(x) for x in r['no_attack']['options'])
    save('demo1_tw',b);results['demo1_tw']='PASS'
    q=s.build_scenario('SPLIT',replicate=9,overrides={'grant_enabled':True})
    b=s.run_sensitivity(q,'alias_count',[1,4]);qv=[r for r in b['results'] if r['mechanism']=='QV']
    tw=[r for r in b['results'] if r['mechanism']=='TW']
    assert s.F(qv[1]['with_attack']['options'][0])>s.F(qv[0]['with_attack']['options'][0])
    assert tw[0]['with_attack']['options']==tw[1]['with_attack']['options']
    assert qv[0]['policy_success'] is False and qv[1]['policy_success'] is True
    save('demo2_qv_split',b);results['demo2_qv_split']='PASS'
    b=s.run_sensitivity(q,'cap_vp',['25000','100000','200000']);cap=[r for r in b['results'] if r['mechanism']=='CAP']
    assert cap[0]['with_attack']['options']!=cap[-1]['with_attack']['options']
    assert len({r['with_attack']['source_vp'] for r in cap})==1
    save('demo3_capping',b);results['demo3_capping']='PASS'
    q=s.build_scenario('VE_MOBILIZE',replicate=22,overrides={'lock_remaining_fraction':'.25','lock_amount_fraction':'.5'})
    b=s.run_sensitivity(q,'lock_amount_fraction',['.5','1'])
    a,z=b['results']
    assert all(abs(s.F(y)-2*s.F(x))<s.F(1,10**100) for x,y in zip(a['with_attack']['options'],z['with_attack']['options']))
    save('demo4_ve',b)
    t=s.run_sensitivity(q,'lock_remaining_fraction',['.25','1']);save('demo4_ve_time',t)
    assert t['results'][0]['with_attack']['options']!=t['results'][1]['with_attack']['options']
    results['demo4_ve']='PASS'
    q=s.build_scenario('SPLIT',replicate=9)
    missing=s.run_scenario(q)['results'][0];assert missing['state']=='NOT_READY'
    q['grant']=s.declared_grant(q['config']);granted=s.run_scenario(q);assert granted['results'][0]['eligible'] is True
    save('demo5_information',granted)
    uninformed=s.build_scenario('SPLIT',replicate=9,overrides={'information_condition':'UNINFORMED_VOTER'})
    denied=s.run_scenario(uninformed);assert denied['results'][0]['state']=='INFEASIBLE';save('demo5_uninformed',denied)
    general=s.build_scenario('SPLIT',replicate=9,overrides={'allocation_strategy':'GENERAL_PREALLOCATION'})
    notready=s.run_scenario(general);assert notready['results'][0]['state']=='NOT_READY';save('demo5_general_not_ready',notready)
    results['demo5_information']='PASS'
    dump(folder/'DEMO_RESULTS.json',dict(cases=results,count=5,all_passed=True,prior_files_unchanged=protect(),
        model_fingerprint=s.module_manifest()['model_fingerprint']))
    print(results)
    return results
if __name__=='__main__':run()

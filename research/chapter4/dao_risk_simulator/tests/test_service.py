import json,sys,socket
from pathlib import Path
from copy import deepcopy
from fractions import Fraction as F
from unittest.mock import patch
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import service as s
from provenance import protect,read,WS,ROOT

@pytest.fixture
def split():return s.build_scenario('SPLIT',replicate=9,overrides={'grant_enabled':True})

def test_real_modules_loaded():
    import attack_core,behavior,engine,information_v2,qv_numeric_v2
    assert Path(engine.__file__).resolve()==WS/'baseline/engine.py'
    assert 'sensitivity_analysis_audit_v2' in information_v2.__file__
    assert s.module_manifest()['entrypoint'].endswith('attack_core.simulate')

def test_valid_scenario_calls_actual_engine_and_matches(split):
    b=s.run_scenario(split,['TW','QV','CAP'])
    for r in b['results']:
        c=deepcopy(split['config']);c['mechanism']=r['mechanism']
        direct=s.jsonable(s.audited_simulate(c,grant=split['grant']))
        assert r['with_attack']['options']==direct['with_attack']['options']
        assert r['policy_success']==direct['policy_success']
    assert b['results'][1]['policy_success'] is True

def test_flash_infeasible_for_snapshot_reason():
    r=s.run_scenario(s.build_scenario('FLASH'))['results'][0]
    assert r['state']=='INFEASIBLE' and 'FLASH' in r['reason']
    assert r['success'] is None

@pytest.mark.parametrize('bad',['-1','NaN','Infinity','-Infinity',float('nan')])
def test_bad_vp_rejected(bad):
    with pytest.raises(ValueError):s.build_scenario(overrides={'total_vp':bad})

@pytest.mark.parametrize('bad',['0','-1','NaN','Infinity'])
def test_bad_cap_rejected(bad):
    with pytest.raises(ValueError):s.build_scenario(overrides={'cap_vp':bad})

def test_string_label_without_grant_not_ready():
    r=s.run_scenario(s.build_scenario())['results'][0]
    assert r['state']=='NOT_READY' and r['success'] is None

@pytest.mark.parametrize('mutation',['role','timing','principal','content'])
def test_bad_grant_denied(split,mutation):
    if mutation=='role':split['grant']['role']='STRANGER'
    if mutation=='timing':split['grant']['known_at']=split['config']['proposal']['start']
    if mutation=='principal':split['grant']['principal']='other'
    if mutation=='content':split['grant']['content']['target_choice']=2
    r=s.run_scenario(split)['results'][0]
    assert r['state'] in ('INFEASIBLE','NOT_READY') and not r['attempted']

def test_uninformed_targeted_and_general_are_distinct():
    a=s.build_scenario(overrides={'information_condition':'UNINFORMED_VOTER'})
    assert s.run_scenario(a)['results'][0]['state']=='INFEASIBLE'
    a['allocation_strategy']='GENERAL_PREALLOCATION'
    assert s.run_scenario(a)['results'][0]['state']=='NOT_READY'

def test_block_rule_required_and_checked():
    a=s.build_scenario(overrides={'information_condition':'BLOCKED'})
    assert s.run_scenario(a)['results'][0]['state']=='NOT_READY'
    a['block_rule']=s.declared_block(a['config'])
    assert s.run_scenario(a)['results'][0]['state']=='INFEASIBLE'

def test_ve_future_extension_not_read_at_snapshot():
    q=s.build_scenario('VE_MOBILIZE',replicate=22,overrides={'lock_remaining_fraction':'.25','lock_amount_fraction':'.5'})
    c=q['config'];p=s.make_policy(c)
    for e in c['ve']['events']:
        if e['kind']=='CREATE':
            st=p.snapshot.states[e['wallet']]
            assert st.end==e['end'] and st.locked==F(e['amount'])
    future=[e for e in c['ve']['events'] if e['time']>c['proposal']['snapshot_time']]
    q2=deepcopy(q);q2['config']['ve']['events']=[e for e in c['ve']['events'] if e not in future]
    assert s.run_scenario(q)['results'][0]['with_attack']==s.run_scenario(q2)['results'][0]['with_attack']

@pytest.mark.parametrize('k',[1,2,4,8])
def test_split_conserves_source_and_cash(k):
    q=s.build_scenario(replicate=9,overrides={'alias_count':k,'grant_enabled':True,'budget':'123','total_vp':'1000000'})
    c=q['config'];before=sum(F(v['vp']) for v in c['voters'].values())
    assert before==1000000
    assert sum(F(v['vp']) for v in c['attack']['split'])==F(c['voters'][c['attack']['targets'][0]]['vp'])
    for r in s.run_scenario(q,['TW','QV','CAP'])['results']:
        assert F(r['with_attack']['source_vp'])==F(r['no_attack']['source_vp'])
        assert F(r['resources']['attacker']['initial'])==123
        for a in r['resources'].values():
            assert F(a['liquid'])+F(a['escrow'])==F(a['initial'])-F(a['external_fees'])-F(a['paid'])+F(a['received'])

def test_declined_not_attempted_failure(split):
    c=split['config'];p=c['principals'][c['attacker']]
    p['epsilon']='999999999999'
    r=s.run_scenario(split)['results'][0]
    assert r['state']=='DECLINED' and r['eligible'] is True and r['success'] is None
    assert r['policy_success'] is False

def test_zero_denominators_null_and_display():
    b=s.run_scenario(s.build_scenario())
    assert b['summary'][0]['rate_eligible'] is None
    assert b['summary'][0]['rate_attempted'] is None
    assert s.fmt_rate(None)=='Không xác định'
    assert s.fmt_rate(0).startswith('0.')

def test_actual_qv_not_floor_and_source_unchanged():
    q=s.build_scenario('SPLIT',replicate=9,overrides={'total_vp':'101','distribution':'equal','grant_enabled':True,'alias_count':4})
    r=s.run_scenario(q,['QV'])['results'][0]
    assert r['no_attack']['unit']=='SQRT_CREDIT_POINT'
    assert any('.' in x and F(x).denominator!=1 for x in r['no_attack']['options'])

def test_same_request_reproducible(split):
    a=s.run_scenario(split,['TW','QV','CAP']);b=s.run_scenario(split,['TW','QV','CAP'])
    assert a['results']==b['results'] and a['input_hash']==b['input_hash']

def test_export_import_roundtrip_and_unknown_kept(split):
    a=s.run_scenario(split,['TW','QV']);files=s.export_bundle(a)
    q=s.import_scenario(files['scenario.json'].decode())
    assert q==split and s.run_scenario(q,['TW','QV'])['results']==a['results']
    assert set(files)=={'scenario.json','world_results.csv','summary.csv','manifest.json','report.md','chart.svg'}
    assert files['chart.svg'].startswith(b'<svg')

def test_paired_metrics_known_answers():
    rs=[]
    for w,a,b in [('w1',True,False),('w2',False,True),('w3',False,True)]:
        for m,v in [('TW',a),('QV',b)]:rs.append(dict(world_id=w,mechanism=m,eligible=True,policy_success=v))
    r=s._pairwise(rs)[0]
    assert r['paired_worlds']==3 and r['difference_rate']==pytest.approx(1/3)
    assert r['comparison_only']==2 and r['reference_only']==1

def test_ve_not_pooled_with_vp():
    with pytest.raises(ValueError):s.run_scenario(s.build_scenario('VE_MOBILIZE'),['TW','VE'])
    with pytest.raises(ValueError):s.run_scenario(s.build_scenario(),['VE'])

def test_history_scope_and_flags_unchanged():
    assert s.history_summary()==dict(proposals=1023,votes=63662,wallets=6004,comparable=943)
    df=s.historical_data();assert len(df)==1023
    assert sum(df['qv_status']=='ASSESSED')==943
    assert 'baseline_production_deployment_verified' in df
    d=s.historical_detail(df.iloc[0]['snapshot_id'])
    assert len(d['votes'])==int(df.iloc[0]['baseline_computed_votes'])

def test_changed_parameter_and_version_change_identity(split,monkeypatch):
    q=deepcopy(split);q['config']['cap_vp']='1234'
    assert s.request_hash(split)!=s.request_hash(q)
    a=s.module_manifest()['model_fingerprint'];monkeypatch.setattr(s,'sha',lambda p:'changed')
    assert s.module_manifest()['model_fingerprint']!=a

def test_no_undefined_risk_score(split):
    b=s.run_scenario(split)
    assert 'risk_score' not in s.canonical(b).lower()
    with pytest.raises(ValueError):s.build_scenario(overrides={'risk_score':95})

def test_offline_model_no_network(split):
    with patch.object(socket,'socket',side_effect=AssertionError('No network')):s.run_scenario(split)

def test_small_batch_paired_and_repeatable():
    events=[]
    a=s.run_batch('SPLIT',4302027,2,{'grant_enabled':True},['TW','QV','CAP'],lambda d,n:events.append((d,n)))
    assert len(a['results'])==6 and len({r['world_id'] for r in a['results']})==2
    assert events==[(1,2),(2,2)] and all(r['worlds']==2 for r in a['summary'])
    assert a['results']==s.run_batch('SPLIT',4302027,2,{'grant_enabled':True},['TW','QV','CAP'])['results']

def test_batch_limit():
    for n in (0,31):
        with pytest.raises(ValueError):s.run_batch('SPLIT',4302027,n)

def test_type_a_exact_source_no_new_world():
    a=s.type_a(0);b=s.type_a(1)
    assert a[0]['rate']==pytest.approx(17/452) and b[1]['rate']==pytest.approx(19/257)
    assert s.crossover_info()['valid_root_fraction']==.7565

def test_type_b_runs_and_changes_scores(split):
    b=s.run_sensitivity(split,'alias_count',[1,4])
    qv=[r for r in b['results'] if r['mechanism']=='QV']
    assert qv[0]['with_attack']['options']!=qv[1]['with_attack']['options']
    assert all(r['worlds']==1 for r in b['summary'])

def test_malformed_json_duplicate_and_nonfinite_rejected():
    for text in ('{"schema":1,"schema":2}','{"x":NaN}','{}'):
        with pytest.raises(ValueError):s.import_scenario(text)

def test_prior_results_immutable():assert protect()>=1854

def test_ve_mana_scale_regression_no_budget_creation():
    a=s.build_scenario('VE_MOBILIZE',replicate=22,overrides={'mana_scale':'1'})
    b=s.build_scenario('VE_MOBILIZE',replicate=22,overrides={'mana_scale':'2'})
    assert a['config']['principals']==b['config']['principals']
    for w,v in a['config']['ve']['balances_mana'].items():
        assert F(b['config']['ve']['balances_mana'][w])==2*F(v)
    x=s.run_scenario(a)['results'][0];y=s.run_scenario(b)['results'][0]
    assert all(abs(F(j)-2*F(i))<F(1,10**100) for i,j in zip(x['with_attack']['options'],y['with_attack']['options']))

def test_wrong_config_type_rejected_before_engine(split):
    split['config']=[]
    with pytest.raises(ValueError):s.validate_request(split)

def test_duplicate_sensitivity_cells_rejected(split):
    with pytest.raises(ValueError):s.run_sensitivity(split,'alias_count',[1,1])

def test_no_simulation_result_cache(split,monkeypatch):
    calls=[];original=s.audited_simulate
    def spy(*a,**kw):calls.append(1);return original(*a,**kw)
    monkeypatch.setattr(s,'audited_simulate',spy)
    s.run_scenario(split);s.run_scenario(split)
    assert len(calls)==2

def test_unknown_attempted_outcome_not_rate_zero(split,monkeypatch):
    def unresolved(*a,**kw):return dict(eligible=True,attempted=True,success=None,policy_success=None,status='UNRESOLVED',no_attack=None,with_attack=None)
    monkeypatch.setattr(s,'audited_simulate',unresolved)
    b=s.run_scenario(split)
    assert b['results'][0]['state']=='OUTCOME_UNKNOWN'
    assert b['summary'][0]['rate_eligible'] is None and b['summary'][0]['unknown_attempted']==1

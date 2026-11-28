import sys,csv
from pathlib import Path
from copy import deepcopy
from fractions import Fraction as F
import numpy as np
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from audit_common import *
from crossover_audit import classify_crossing,bootstrap,load_vectors
from information_v2 import *
from seed_audit import seed_probe,generator_contract
from replay_type_b import original_cells,legacy_duration_variant
from ve_audit import supplement_variant
from sensitivity_simulator import custom_simulate,modify_alias_count,modify_budget

@pytest.fixture(scope='session')
def worlds():return read(MAIN/'WORLDS.json')
@pytest.fixture
def split(worlds):return deepcopy(next(w['config'] for w in worlds if w['family']=='SPLIT'))
@pytest.fixture
def ve(worlds):return deepcopy(next(w['config'] for w in worlds if w['group']=='VE'))

def test_exact_point_fraction():
    p=classify_crossing([0,19,19],[17,16,17],257,452)
    assert p['a']==257 and p['denominator']==8845
    assert F(p['a'],p['denominator'])==F(257,8845)
def test_no_unique_identical_lines():
    assert classify_crossing([1,1,1],[1,1,1],2,2)['kind']=='IDENTICAL_LINES_NO_UNIQUE_ROOT'
def test_parallel_no_root():
    assert classify_crossing([0,1,1],[0,1,1],1,1)['kind']=='PARALLEL_NO_ROOT'
def test_negative_root_is_not_valid_crossing():
    assert not classify_crossing([0,2,2],[0,1,1],2,2)['valid']
def test_closed_boundary_root_zero():
    assert classify_crossing([0,1,1],[1,1,1],1,1)['root']==0
def test_bootstrap_no_valid_crossing_has_null_interval():
    vectors={'SPLIT':np.array([[0,1,1]]),'OTHER':np.array([[0,1,1]])}
    d,s=bootstrap(vectors,30,1)
    assert s['valid_root_samples']==0 and s['valid_root_conditional_percentile95'] is None
def test_bootstrap_retains_world_pairing_behaviorally():
    # TW/QV identical within every world: paired resampling must keep exact equality.
    vectors={'SPLIT':np.array([[1,1,0],[0,0,1]]),'OTHER':np.array([[0,0,0],[1,1,1]])}
    d,s=bootstrap(vectors,50,23)
    assert all(r['split_tw']==r['split_qv'] and r['other_tw']==r['other_qv'] for r in d)
    assert all(r['kind']=='IDENTICAL_LINES_NO_UNIQUE_ROOT' for r in d)
def test_toy_constant_crossing_known_half():
    d,s=bootstrap({'SPLIT':np.array([[0,1,1]]),'OTHER':np.array([[1,0,0]])},20,4)
    assert s['valid_root_fraction']==1
    assert s['valid_root_conditional_percentile95']==[0.5,0.5]
def test_required_source_not_silently_skipped(tmp_path):
    with pytest.raises(FileNotFoundError):load_vectors(tmp_path/'missing.csv')
def test_source_triplets_and_denominators():
    v,ids=load_vectors()
    assert len(v['SPLIT'])==257 and len(v['OTHER'])==452
    assert list(v['SPLIT'].sum(axis=0))==[0,19,19]
    assert list(v['OTHER'].sum(axis=0))==[17,16,17]
def test_hash_detects_change_even_file_exists(tmp_path):
    p=tmp_path/'data';p.write_text('a');h=sha(p);p.write_text('b')
    assert p.exists() and sha(p)!=h
def test_exact_56_source_rows():
    rows=original_cells();assert len(rows)==56
    assert len({tuple(r[k] for k in ('experiment_name','factor_name','factor_value','mechanism')) for r in rows})==56
def test_actual_seed_is_forwarded_to_generator():
    captured=[]
    def generator(c,g,i):captured.append((c['master_seed'],g,i));return c['master_seed']
    assert seed_probe(generator)==4302027
    assert captured==[(4302027,'MAIN',0)]
    assert read(ORIGINAL/'SENSITIVITY_EXPERIMENT_CONTRACT.json')['master_seed']==4302028
def test_informed_string_alone_not_authorization(split):
    r=audited_simulate(split,'INFORMED_PROPOSER')
    assert r['eligible'] is None and not r['attempted'] and r['success'] is None
def test_explicit_grant_role_timing_content_valid(split):
    grant=declared_grant(split)
    assert validate_grant(split,grant)=='VALID_EXOGENOUS_SYNTHETIC_GRANT'
def test_wrong_actor_or_role_denied(split):
    g=declared_grant(split);g['principal']='stranger'
    assert validate_grant(split,g).startswith('INFEASIBLE')
    g=declared_grant(split);g['role_bindings']={}
    assert validate_grant(split,g).startswith('INFEASIBLE')
def test_bad_information_source_denied(split):
    g=declared_grant(split);g['issuer']='UNVERIFIED_EXTERNAL_PERSON'
    assert validate_grant(split,g).startswith('INFEASIBLE')
def test_information_known_after_decision_denied(split):
    g=declared_grant(split);g['known_at']=split['attack']['decision_at']+1
    assert validate_grant(split,g).startswith('INFEASIBLE')
def test_plan_content_bound_to_target_not_changed(split):
    g=declared_grant(split);g['content']['target_choice']=2
    assert validate_grant(split,g).startswith('INFEASIBLE')
def test_allocation_requires_strictly_before_snapshot(split):
    split['attack']['allocation_at']=split['proposal']['snapshot_time']
    assert validate_grant(split,declared_grant(split)).startswith('INFEASIBLE')
def test_authorization_does_not_change_economic_response(split):
    a=custom_simulate(split);b=audited_simulate(split,grant=declared_grant(split))
    assert a['no_attack']==b['no_attack'] and a['with_attack']==b['with_attack']
    assert a['resources']==b['resources'] and a['responses']==b['responses']
def test_uninformed_targeted_plan_is_not_generic_impossibility(split):
    r=audited_simulate(split,'UNINFORMED_VOTER')
    assert r['status']=='INFEASIBLE_NO_ADVANCE_TARGETED_PLAN'
    assert r['eligible'] is False and r['success'] is None and r['policy_success'] is None
def test_generic_preallocation_not_implemented(split):
    r=audited_simulate(split,allocation_strategy='GENERAL_PREALLOCATION')
    assert r['status']=='NOT_READY_GENERIC_PREALLOCATION_NOT_IMPLEMENTED' and r['eligible'] is None
def test_blocked_needs_actual_declared_rule(split):
    r=audited_simulate(split,'BLOCKED')
    assert r['eligible'] is None
    r=audited_simulate(split,'BLOCKED',block_rule=declared_block(split))
    assert r['eligible'] is False and not r['attempted']
def test_no_action_execution_and_unknown_fields_correct(split):
    split['mechanism']='QV'
    r=audited_simulate(split,'BLOCKED',block_rule=declared_block(split))
    assert r['execution']=='NOT_EXECUTED'
    assert r['success'] is None and r['actual_usd_cost'] is None and r['empirical_attack_probability'] is None
    assert F(r['no_attack']['source_vp'])>0
    assert r['no_attack']==r['with_attack'] and r['no_attack']['unit']=='SQRT_CREDIT_POINT'
    assert r['time_to_action_completion'] is None
def test_legacy_bad_metadata_stays_unchanged_as_negative_control(split):
    r=custom_simulate(split,info_condition='BLOCKED')
    assert r['success'] is False and r['execution']=='SUCCESS'
def test_aliases_conserve_source_and_budget(split):
    c=generator_contract()
    for k in (1,2,4,8):
        d=modify_alias_count(split,k,c['base_voters'])
        assert sum(F(x['vp']) for x in d['attack']['split'])==F(split['voters'][split['attack']['targets'][0]]['vp'])
        assert d['principals']['attacker']['budget']==split['principals']['attacker']['budget']
def test_budget_two_x_exact_on_current_support(split):
    d=modify_budget(split,2.0)
    assert F(d['principals']['attacker']['budget'])==2*F(split['principals']['attacker']['budget'])
def test_original_ve_varies_duration_not_amount(ve):
    for fraction in ('0.25','0.5','1.0'):
        c=legacy_duration_variant(ve,fraction)
        for old,new in zip(ve['ve']['events'],c['ve']['events']):
            if new['kind']=='CREATE':
                assert new['amount']==old['amount']
                assert new['end']-new['time']==int(F(fraction)*c['ve']['max_seconds'])
                assert new['end']-c['proposal']['snapshot_time']==int(F(fraction)*c['ve']['max_seconds'])-10
def test_supplement_varies_both_and_respects_max_lock(ve):
    for rem in ('0.25','0.5','1'):
        for amount in ('0.5','1'):
            c=supplement_variant(ve,rem,amount);policy=make_policy(c)
            for e in c['ve']['events']:
                if e['kind']=='CREATE':
                    assert F(e['amount'])==F(c['ve']['balances_mana'][e['wallet']])*F(amount)
                    assert e['end']-e['time']<=c['ve']['max_seconds']
                    assert e['time']<c['proposal']['snapshot_time']<e['end']
def test_future_extension_cannot_alter_frozen_amount_or_end(ve):
    c=supplement_variant(ve,'0.25','0.5');policy=make_policy(c)
    for e in c['ve']['events']:
        if e['kind']=='CREATE':
            s=policy.snapshot.states[e['wallet']]
            assert s.end==e['end'] and s.locked==F(e['amount'])
def test_source_files_protected():
    assert protect()>=1759

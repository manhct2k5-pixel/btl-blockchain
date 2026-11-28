from pathlib import Path
from copy import deepcopy
from fractions import Fraction as F
import sys,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from pilot_patch_v2 import simulate,simulate_v1,MODEL_VERSION,COMPLETION_EVENTS
from world_generator import *
from pilot_metrics import summarize,paired
from fixtures import scenarios,base
from attack_core import parse_config

def fixture(name):return next(c for c in scenarios() if c['scenario_id']==name)
class PatchTests(unittest.TestCase):
    def test_decline_success_null_policy_false(self):
        r=simulate(fixture('ATTACKER_DECLINES'))
        self.assertIsNone(r['success']);self.assertFalse(r['policy_success'])
        self.assertEqual(r['status'],'ELIGIBLE_DECLINED')
    def test_no_attempt_has_no_completion(self):
        for name in ('ATTACKER_DECLINES','INSUFFICIENT_BUDGET','MISSING_ECONOMIC_INPUT'):
            r=simulate(fixture(name))
            self.assertIsNone(r['success'])
            self.assertIsNone(r['time_to_action_completion']);self.assertIsNone(r['time_to_decision'])
    def test_attempted_outcomes_unchanged(self):
        for c in scenarios():
            a=simulate_v1(c);b=simulate(c)
            if a['attempted']:self.assertEqual(a['success'],b['success'])
            for key in ('no_attack','with_attack','resources','responses','events'):
                self.assertEqual(a.get(key),b.get(key))
    def test_split_real_completion_two_seconds(self):
        for mech in ('TW','QV','CAP'):
            r=simulate(fixture('FIXED_SOURCE_SPLIT_'+mech))
            self.assertEqual(r['time_to_decision'],1)
            self.assertEqual(r['time_to_action_completion'],2)
            self.assertEqual(r['completion_event'],'PRE_SNAPSHOT_FIXED_SOURCE_PARTITION')
    def test_bribe_completion_is_discharge_not_vote_or_final_substitution(self):
        c=base();r=simulate(c)
        self.assertEqual(r['time_to_decision'],1)
        self.assertEqual(r['time_to_action_completion'],79)
        self.assertEqual(r['action_completed_at'],c['proposal']['end']+1)
        self.assertEqual(r['completion_event'],'VERIFY_FINAL_ACTION_PAY_AND_REFUND')
    def test_switch_completion_event(self):
        r=simulate(fixture('OWN_SWITCH'))
        self.assertEqual(r['time_to_action_completion'],1)
        self.assertEqual(r['completion_event'],'OWN_CONTROLLED_BALLOT_ACTION')
    def test_mobilize_completion_event(self):
        r=simulate(fixture('MOBILIZE_DECLARED_NONVOTER'))
        self.assertEqual(r['time_to_action_completion'],1)
        self.assertEqual(r['completion_event'],'SIMULTANEOUS_RESPONSE_ATOMIC_BATCH')
    def test_not_ready_not_failure_denominator(self):
        rows=[simulate(fixture(n)) for n in ('BRIBE_FLIP','RECIPIENT_REFUSES','ATTACKER_DECLINES','MISSING_ECONOMIC_INPUT','INSUFFICIENT_BUDGET')]
        s=summarize(rows)['counts']
        self.assertEqual((s['eligible'],s['attempted'],s['success'],s['failure'],s['not_ready'],s['infeasible']),(3,2,1,1,1,1))
    def test_target_never_reselected(self):
        c=fixture('PAID_BUT_OUTCOME_FAILS');before=deepcopy(c)
        r=simulate(c);self.assertEqual(c,before);self.assertEqual(r['target_outcome'],c['attack']['target_outcome'])
        self.assertFalse(r['success'])
    def test_partial_refund_not_double_cost(self):
        r=simulate(fixture('PARTIAL_ESCROW_REFUND'))
        self.assertEqual(r['net_cash_expense'],F(3))
        self.assertEqual(r['resources']['attacker']['refund'],F(1))
    def test_no_future_money_can_fund_current_fee(self):
        c=base();c['voters'][next(iter(c['voters']))]['cash_fee']='1'
        r=simulate(c)
        self.assertFalse(r['responses'][0]['accepted'])
    def test_deadline_and_rights_still_enforced(self):
        for n in ('AFTER_CLOSE','RIGHT_NOT_AT_SNAPSHOT'):
            self.assertEqual(simulate(fixture(n))['status'],'INFEASIBLE')
    def test_flash_and_held_loan_still_not_attack_sources(self):
        self.assertEqual(simulate(fixture('FLASH_SNAPSHOT_UNCHANGED'))['status'],'INFEASIBLE')
        self.assertEqual(simulate(fixture('HELD_LOAN_UNSPECIFIED'))['status'],'NOT_READY')
    def test_no_final_outcome_in_actor_views(self):
        for view in simulate(base())['views']:
            self.assertTrue({'no_attack','with_attack','final_outcome','peer_actions'}.isdisjoint(view['view']))

class GeneratorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.c=load_contract()
    def test_seed_stable_not_python_hash(self):
        self.assertEqual(seed_for(1,'MAIN',2,'BRIBE_E','vp'),seed_for(1,'MAIN',2,'BRIBE_E','vp'))
        self.assertNotEqual(seed_for(1,'MAIN',2,'BRIBE_E','vp'),seed_for(1,'MAIN',2,'BRIBE_E','budgets'))
    def test_world_reproducible(self):
        self.assertEqual(generate_world(self.c,'MAIN',2),generate_world(self.c,'MAIN',2))
    def test_finite_generator_support_and_schema(self):
        for group,n in [('MAIN',100),('VE',20)]:
            for i in range(n):
                w=generate_world(self.c,group,i);c=w['config'];parse_config(c)
                self.assertTrue(w['schema_validated']);self.assertEqual(w['evidence_label'],'SYNTHETIC_ASSUMPTION')
                for v in c['voters'].values():
                    self.assertGreaterEqual(F(v['vp']),0)
                    if group=='MAIN' and F(v['vp'])>0:self.assertTrue(10000<=F(v['vp'])<=300000)
                    if group=='VE':self.assertTrue(10<=F(v['vp'])<=100)
                self.assertEqual(len(c['principals']),len({v['principal'] for v in c['voters'].values()}))
    def test_mechanism_order_unchanged_inputs_and_results(self):
        w=generate_world(self.c,'MAIN',5);h=digest(w);a={};b={}
        for mech in ('TW','QV','CAP'):
            config=deepcopy(w['config']);config['mechanism']=mech;a[mech]=simulate(config)
        for mech in ('CAP','QV','TW'):
            config=deepcopy(w['config']);config['mechanism']=mech;b[mech]=simulate(config)
        self.assertEqual(a,b);self.assertEqual(h,digest(w))
    def test_stream_separation_preferences_not_vp(self):
        a=generate_world(self.c,'MAIN',5);c=deepcopy(self.c)
        c['distributions']['source_vp']['parameters'].update(low=1,high=2)
        b=generate_world(c,'MAIN',5)
        self.assertEqual(a['config']['principals'],b['config']['principals'])
        self.assertNotEqual(a['config']['voters'],b['config']['voters'])
    def test_target_config_before_outcomes(self):
        for i in range(12):
            w=generate_world(self.c,'MAIN',i)
            self.assertEqual(w['config']['attack']['target_outcome'],self.c['target_outcome'])
    def test_seed_metadata_complete_and_family_stream_known(self):
        w=generate_world(self.c,'MAIN',0)
        self.assertEqual(set(w['stream_seeds']),set(STREAMS)|{'scenario_selection'})
        self.assertEqual(w['input_hash'],digest(w['config']))
        self.assertEqual(w['distribution_hash'],digest(self.c['distributions']))
    def test_ve_asset_first_and_future_extensions_not_effective(self):
        w=generate_world(self.c,'VE',0);c=w['config'];snap=c['proposal']['snapshot_time']
        self.assertEqual(set(c['ve']['balances_mana']),set(c['voters']))
        for key,v in c['voters'].items():self.assertEqual(v['vp'],c['ve']['balances_mana'][key])
        from attack_core import make_policy
        policy=make_policy(c)
        for key,state in policy.snapshot.states.items():
            created=next(e for e in c['ve']['events'] if e['wallet']==key and e['kind']=='CREATE')
            self.assertEqual(state.end,created['end'])
    def test_split_fixed_source_and_shared_budget(self):
        for i in range(100):
            c=generate_world(self.c,'MAIN',i)['config']
            if c['attack']['family']!='SPLIT':continue
            source=c['attack']['targets'][0]
            self.assertEqual(sum(F(x['vp']) for x in c['attack']['split']),F(c['voters'][source]['vp']))
            self.assertTrue(all(c['voters'][x['wallet']]['principal']=='attacker' for x in c['attack']['split']))
            self.assertEqual(sum(p=='attacker' for p in c['principals']),1)
    def test_pilot_limit_no_large_scale(self):
        with self.assertRaises(ValueError):generate_world(self.c,'MAIN',100)
        with self.assertRaises(ValueError):generate_world(self.c,'VE',20)
    def test_parent_files_not_modified(self):
        from run_pilot import protect
        self.assertGreaterEqual(protect(),1609)

class MetricTests(unittest.TestCase):
    def test_paired_matched_differences_not_independent(self):
        rows=[]
        for world,a,b in [('a',True,False),('b',False,True),('c',True,True)]:
            for m,s in [('TW',a),('QV',b)]:
                rows.append(dict(world_id=world,group='MAIN',family='SWITCH',mechanism=m,eligible=True,
                    attempted=True,success=s,policy_success=s))
        p=paired(rows,'TW','QV')
        self.assertEqual(p['eligible_policy_difference']['mean'],0)
        self.assertEqual(p['eligible_policy_difference']['first_only'],1)
        self.assertEqual(p['eligible_policy_difference']['second_only'],1)
        self.assertFalse(p['independent_sample_ci_used'])
    def test_unknown_outcome_stays_unknown(self):
        r=dict(eligible=True,attempted=True,success=None,policy_success=None)
        s=summarize([r])
        self.assertEqual(s['counts']['failure'],0)
        self.assertIsNone(s['conditional_success_fraction'])
        self.assertIsNone(s['eligible_policy_wilson95'])
    def test_decline_not_failed_attempt(self):
        r=simulate(fixture('ATTACKER_DECLINES'))
        s=summarize([r])
        self.assertEqual(s['counts']['failure'],0);self.assertEqual(s['counts']['declined'],1)
        self.assertIsNone(s['conditional_wilson95'])
        self.assertEqual(s['eligible_policy_success_fraction'],0)
    def test_money_system_conservation(self):
        r=simulate(base());accounts=r['resources']
        self.assertEqual(sum(x['liquid']+x['escrow']+x['external_fees'] for x in accounts.values()),sum(x['initial'] for x in accounts.values()))
    def test_cap_no_redistribution(self):
        c=base();c['mechanism']='CAP';c['cap_vp']='2'
        r=simulate(c)
        self.assertEqual(r['no_attack']['options'],['2','4'])
        self.assertEqual(r['with_attack']['options'],['4','2'])

if __name__=='__main__':unittest.main()

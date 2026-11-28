from pathlib import Path
from copy import deepcopy
from decimal import Decimal as D
from fractions import Fraction as F
import sys,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from attack_core import *
from fixtures import base,scenarios,W,G,probabilities
from metrics import summarize,planned_independent_bernoulli_repeats,wilson_interval
from technical_gate import protect

def fixture(name):return next(c for c in scenarios() if c['scenario_id']==name)
class AttackModelTests(unittest.TestCase):
    def test_insufficient_budget_not_in_success_denominator(self):
        r=simulate(fixture('INSUFFICIENT_BUDGET'))
        self.assertEqual(r['status'],'INFEASIBLE');self.assertFalse(r['attempted'])
        self.assertIsNone(r['success'])
    def test_refusal_and_full_refund(self):
        r=simulate(fixture('RECIPIENT_REFUSES'));a=r['resources']['attacker']
        self.assertEqual((a['paid'],a['refund'],a['liquid']),(F(0),F(3),F(10)))
        self.assertFalse(r['responses'][0]['accepted'])
    def test_agrees_but_outcome_fails_and_still_paid(self):
        r=simulate(fixture('PAID_BUT_OUTCOME_FAILS'))
        self.assertEqual(r['status'],'ATTEMPTED_FAILURE')
        self.assertEqual(r['resources']['attacker']['paid'],F(3))
        self.assertEqual(r['resources']['alice']['received'],F(3))
    def test_successful_choice_switch_preserves_source_and_count(self):
        r=simulate(fixture('OWN_SWITCH'))
        self.assertTrue(r['success']);self.assertEqual(r['choice_changes'],1)
        self.assertEqual(r['no_attack']['source_vp'],r['with_attack']['source_vp'])
        self.assertEqual(r['no_attack']['votes'],r['with_attack']['votes'])
    def test_after_close_blocked(self):
        self.assertEqual(simulate(fixture('AFTER_CLOSE'))['status'],'INFEASIBLE')
    def test_missing_snapshot_rights_blocked(self):
        self.assertEqual(simulate(fixture('RIGHT_NOT_AT_SNAPSHOT'))['status'],'INFEASIBLE')
    def test_unknown_rights_not_zero(self):
        c=base();c['voters'][W[0]]['rights']='UNKNOWN'
        self.assertEqual(simulate(c)['status'],'NOT_READY')
    def test_replacement_permission_not_inferred(self):
        c=base();c['voters'][W[0]]['can_replace']=False
        self.assertEqual(simulate(c)['status'],'INFEASIBLE')
    def test_attacker_may_decline_eligible_opportunity(self):
        r=simulate(fixture('ATTACKER_DECLINES'))
        self.assertTrue(r['eligible']);self.assertFalse(r['attempted'])
        self.assertEqual(r['with_attack'],r['no_attack'])
    def test_recipient_strict_epsilon_boundary(self):
        c=base();c['attack']['payments'][W[0]]='2';c['attack']['expected_paid']='2'
        r=simulate(c);self.assertFalse(r['responses'][0]['accepted'])
        c['attack']['payments'][W[0]]='3';c['attack']['expected_paid']='3';c['principals']['alice']['epsilon']='1'
        self.assertFalse(simulate(c)['responses'][0]['accepted'])
    def test_private_utility_not_derived_from_vp(self):
        a=base();b=deepcopy(a);b['voters'][W[0]]['vp']='600'
        self.assertEqual(simulate(a)['responses'][0]['delta'],simulate(b)['responses'][0]['delta'])
    def test_mobilization_uses_declared_positive_unused_rights(self):
        r=simulate(fixture('MOBILIZE_DECLARED_NONVOTER'))
        self.assertTrue(r['success'])
        self.assertEqual(r['with_attack']['votes'],r['no_attack']['votes']+1)
        self.assertEqual(F(r['with_attack']['source_vp'])-F(r['no_attack']['source_vp']),F(12))
    def test_mobilize_cannot_assume_every_nonvoter_has_vp(self):
        c=fixture('MOBILIZE_DECLARED_NONVOTER');c['voters'][W[0]]['vp']='0'
        self.assertEqual(simulate(c)['status'],'INFEASIBLE')
    def test_shared_recipient_principal_no_duplicate_budget(self):
        r=simulate(fixture('SHARED_RECIPIENT_PRINCIPAL'))
        self.assertEqual(r['resources']['alice']['received'],F(6))
        self.assertEqual(r['resources']['attacker']['paid'],F(6))
    def test_shared_principal_overbooked_fee_batch_cancelled(self):
        r=simulate(fixture('SHARED_PRINCIPAL_OVERBOOKED_FEES'))
        self.assertTrue(all(not x['accepted'] for x in r['responses']))
        self.assertEqual(r['resources']['attacker']['refund'],F(10))
    def test_future_bribe_cannot_finance_current_fee(self):
        c=base();c['voters'][W[0]]['cash_fee']='1'
        r=simulate(c)
        self.assertFalse(r['responses'][0]['accepted'])
        self.assertEqual(r['resources']['alice']['received'],F(0))
    def test_partial_refund_is_not_income_or_negative_expense(self):
        r=simulate(fixture('PARTIAL_ESCROW_REFUND'));a=r['resources']['attacker']
        self.assertEqual((a['total_funded'],a['paid'],a['refund'],a['liquid']),(F(4),F(3),F(1),F(7)))
        self.assertEqual(r['net_cash_expense'],F(3))
    def test_already_target_can_be_paid_without_marginal_change(self):
        r=simulate(fixture('ALREADY_TARGET_PAID_NO_MARGINAL_CHANGE'))
        self.assertEqual(r['choice_changes'],0);self.assertFalse(r['success'])
        self.assertEqual(r['resources']['attacker']['paid'],F(3))
    def test_setup_fee_paid_even_failed_not_double_counted(self):
        c=fixture('RECIPIENT_REFUSES');c['attack']['setup_fee']='1'
        r=simulate(c)
        self.assertEqual(r['net_cash_expense'],F(1))
        self.assertEqual(r['resources']['attacker']['liquid'],F(9))
    def test_worst_case_escrow_not_expected_cost_funding(self):
        c=base();c['principals']['attacker']['budget']='1';c['attack']['expected_paid']='0'
        self.assertEqual(simulate(c)['status'],'INFEASIBLE')
    def test_split_source_conserved_and_shared_budget(self):
        for mech in ('TW','QV','CAP'):
            r=simulate(fixture('FIXED_SOURCE_SPLIT_'+mech))
            self.assertEqual(F(r['no_attack']['source_vp']),F(244))
            self.assertEqual(r['no_attack']['source_vp'],r['with_attack']['source_vp'])
            self.assertEqual(r['resources']['attacker']['initial'],F(10))
        self.assertFalse(simulate(fixture('FIXED_SOURCE_SPLIT_TW'))['success'])
        self.assertTrue(simulate(fixture('FIXED_SOURCE_SPLIT_QV'))['success'])
        self.assertTrue(simulate(fixture('FIXED_SOURCE_SPLIT_CAP'))['success'])
    def test_split_after_snapshot_rejected(self):
        c=fixture('FIXED_SOURCE_SPLIT_QV');c['attack']['allocation_at']=G+1
        self.assertEqual(simulate(c)['status'],'INFEASIBLE')
    def test_split_cannot_mint_vp(self):
        c=fixture('FIXED_SOURCE_SPLIT_QV');c['attack']['split'][0]['vp']='26'
        self.assertEqual(simulate(c)['status'],'INFEASIBLE')
    def test_flash_returns_no_new_snapshot_vp(self):
        r=simulate(fixture('FLASH_SNAPSHOT_UNCHANGED'))
        self.assertEqual(r['status'],'INFEASIBLE');self.assertEqual(r['no_attack'],r['with_attack'])
    def test_unverified_flash_or_held_loan_not_assigned_success_probability(self):
        c=fixture('FLASH_SNAPSHOT_UNCHANGED');c['attack']['snapshot_state_unchanged']=False
        self.assertEqual(simulate(c)['status'],'NOT_READY')
        self.assertEqual(simulate(fixture('HELD_LOAN_UNSPECIFIED'))['status'],'NOT_READY')
    def test_ve_no_future_lock_extension(self):
        c=fixture('BRIBE_FLIP_VE')
        c['ve']['events'][0]['time']=G+1
        c['ve']['events'].sort(key=lambda e:e['time'])
        r=simulate(c)
        self.assertEqual(r['no_attack']['options'][1],'4')
    def test_ve_missing_assets_not_historical_vp_conversion(self):
        c=base();c['mechanism']='VE'
        self.assertEqual(simulate(c)['status'],'NOT_READY')
    def test_every_mechanism_bribe_same_initial_resources(self):
        names=['BRIBE_FLIP','BRIBE_FLIP_QV','BRIBE_FLIP_CAP','BRIBE_FLIP_VE']
        for n in names:
            r=simulate(fixture(n));self.assertTrue(r['success'])
            self.assertEqual(r['resources']['attacker']['paid'],F(3))
    def test_no_final_outcome_or_peer_action_in_decision_views(self):
        r=simulate(base())
        forbidden={'no_attack','with_attack','final_outcome','official_status','peer_actions'}
        for v in r['views']:
            self.assertTrue(forbidden.isdisjoint(v['view']))
        self.assertLess(r['views'][1]['view']['public_offer']['published_at'],r['views'][1]['view']['clock'])
    def test_same_second_receipt_rejected(self):
        c=base();c['attack']['decision_at']=c['attack']['published_at']
        self.assertEqual(simulate(c)['status'],'INFEASIBLE')
    def test_input_order_not_a_recipient_priority(self):
        a=fixture('SHARED_PRINCIPAL_OVERBOOKED_FEES');b=deepcopy(a)
        b['attack']['targets'].reverse();b['voters']=dict(reversed(list(b['voters'].items())))
        self.assertEqual(simulate(a)['responses'],simulate(b)['responses'])
    def test_seed_reproducibility_without_rng(self):
        c=base();self.assertEqual(simulate(c),simulate(c))
        self.assertFalse(simulate(c)['rng_used'])
    def test_missing_budget_and_payoffs_not_implicit_zero(self):
        self.assertEqual(simulate(fixture('MISSING_ECONOMIC_INPUT'))['status'],'NOT_READY')
        c=base();c['principals']['alice']['governance_values']['ACCEPTED']=None
        self.assertEqual(simulate(c)['status'],'NOT_READY')
    def test_invalid_probabilities_and_negative_money(self):
        c=base();c['principals']['attacker']['beliefs_act']['REJECTED']='1'
        with self.assertRaises(InputError):simulate(c)
        c=base();c['attack']['payments'][W[0]]='-1'
        with self.assertRaises(InputError):simulate(c)
    def test_denominators_separate_decline_infeasible_missing(self):
        rs=[simulate(fixture(n)) for n in ['BRIBE_FLIP','RECIPIENT_REFUSES','INSUFFICIENT_BUDGET','ATTACKER_DECLINES','MISSING_ECONOMIC_INPUT']]
        s=summarize(rs)
        self.assertEqual(s['counts'],dict(total=5,infeasible=1,not_ready=1,eligible=3,eligible_declined=1,
            attempted=2,outcome_known_attempted=2,outcome_unknown_attempted=0,success=1,failure=1))
        self.assertEqual(s['conditional_success_fraction'],F(1,2))
    def test_unknown_outcome_not_false(self):
        r=dict(eligible=True,attempted=True,success=None)
        s=summarize([r])
        self.assertIsNone(s['conditional_success_fraction'])
        self.assertEqual(s['unknown_outcome_success_bounds'],(F(0),F(1)))
    def test_mc_precision_plan_does_not_run_trials(self):
        self.assertEqual(planned_independent_bernoulli_repeats(),4612)
        lo,hi=wilson_interval(0,10);self.assertAlmostEqual(lo,0)
        self.assertGreater(hi,0)
    def test_timing_not_invented_from_final_outcome(self):
        r=simulate(base())
        self.assertEqual(r['time_to_action_completion'],1);self.assertIsNone(r['first_target_time'])
    def test_cash_conservation_every_fixture(self):
        for c in scenarios():
            r=simulate(c)
            if 'resources' not in r:continue
            accounts=r['resources']
            self.assertEqual(sum(x['liquid']+x['escrow']+x['external_fees'] for x in accounts.values()),sum(x['initial'] for x in accounts.values()))
    def test_previous_files_unchanged(self):self.assertGreaterEqual(protect(),1552)
    def test_no_attack_independent_hand_tally_and_old_governance(self):
        from engine import govern
        from catalog import load_catalog
        c=base();r=simulate(c)
        expected=govern(('Yes','No'),[D(3),D(10)],3,D(0),
            next(rule for rule in load_catalog(WS/'data_enrichment') if rule.family=='threshold'))
        self.assertEqual(r['no_attack']['options'],['3','10'])
        self.assertEqual(r['no_attack']['outcome'],expected.outcome)

if __name__=='__main__':unittest.main()

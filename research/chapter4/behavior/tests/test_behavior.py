from copy import deepcopy
from decimal import Decimal as D
from fractions import Fraction as F
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from behavior import BehaviorSession,NotReady,InputError,decide,expected_utility,strategic_extension,rational
from scenarios import fixture_bundle,build_fixture_world,T,WALLETS,action_profile
from run_behavior import jsonable


def setup(bundle=None):
    b=fixture_bundle() if bundle is None else bundle
    return BehaviorSession(build_fixture_world(b),b['behavior'])


def isolated():
    b=fixture_bundle()
    b['behavior']['contexts']=b['behavior']['contexts'][:1]
    b['behavior']['contexts'][0]['decision_times']=[T+1]
    b['behavior']['contexts'][0]['review_on_signal']=False
    b['behavior']['signals']=[]
    return b


def charge(ctx,amount='1',currency='USD'):
    ctx['cash_to_utility']={currency:'1'}
    for profile in ctx['profiles'].values():
        for key,spec in profile.items():
            if key.startswith(('VOTE:','REPLACE:')):
                spec['cash_outflow']={currency:amount}


class BehaviorTests(unittest.TestCase):
    def test_decision_uses_increment_not_positive_utility_level(self):
        b=isolated()
        profile=b['behavior']['contexts'][0]['profiles']['initial']
        profile['WAIT']['beliefs']=dict(profile['VOTE:1']['beliefs'])
        s=setup(b); s.run()
        self.assertEqual(s.log[0]['committed_action'],'WAIT')
        vote=next(x for x in s.log[0]['evaluations'] if x['action']=='VOTE:1')
        self.assertEqual(vote['utility'],3)
        self.assertEqual(vote['delta'],0)
    def test_unsupported_governance_metadata_not_ready_before_any_action(self):
        for choices in ((),('constructor','No')):
            b=isolated(); world=build_fixture_world(b)
            world.environments['SYNTHETIC_BINARY'].proposal.choices=choices
            with self.assertRaises(NotReady): BehaviorSession(world,b['behavior'])
            self.assertEqual(world.environments['SYNTHETIC_BINARY'].votes_count,0)
    def test_empty_scope_is_not_ready(self):
        b=isolated(); b['behavior']['contexts']=[]
        with self.assertRaises(NotReady): setup(b)

    def test_history_replay_mode_cannot_be_behavior_world(self):
        b=isolated(); world=build_fixture_world(b); world.mode='A'
        with self.assertRaises(NotReady): BehaviorSession(world,b['behavior'])

    def test_conflicting_initial_vp_not_silently_overridden(self):
        from model import AgentProposalState
        b=isolated(); world=build_fixture_world(b)
        key=WALLETS[0],'SYNTHETIC_BINARY'
        world.states[key]=AgentProposalState(key[0],key[1],D(7),(D(7),),vp_basis='SCENARIO_ASSUMPTION')
        with self.assertRaises(NotReady): BehaviorSession(world,b['behavior'])
    def test_positive_increment_votes(self):
        s=setup(isolated())
        out=s.run()
        self.assertEqual(s.log[0]['committed_action'],'VOTE:1')
        self.assertEqual(s.log[0]['committed_delta'],3)
        self.assertEqual(out['results'][0]['option_vp'],[D(10),D(0)])

    def test_negative_increment_waits(self):
        b=isolated()
        b['behavior']['contexts'][0]['profiles']['initial']=action_profile(2,{'VOTE:1':-1,'VOTE:2':-1})
        s=setup(b); s.run()
        self.assertEqual(s.log[0]['committed_action'],'WAIT')

    def test_equal_to_baseline_keeps_baseline(self):
        b=isolated()
        b['behavior']['contexts'][0]['profiles']['initial']=action_profile(2,{})
        s=setup(b); s.run()
        self.assertEqual(s.log[0]['committed_action'],'WAIT')

    def test_positive_choice_tie_uses_metadata_index(self):
        b=isolated()
        b['behavior']['contexts'][0]['profiles']['initial']=action_profile(2,{'VOTE:1':1,'VOTE:2':1})
        s=setup(b); s.run()
        self.assertEqual(s.log[0]['committed_action'],'VOTE:1')

    def test_epsilon_strict_and_not_double_charged(self):
        for eps,action in (('3','WAIT'),('2','VOTE:1')):
            b=isolated(); b['behavior']['contexts'][0]['epsilon']=eps
            s=setup(b); s.run()
            self.assertEqual(s.log[0]['committed_action'],action)
            vote=next(x for x in s.log[0]['evaluations'] if x['action']=='VOTE:1')
            self.assertEqual(vote['delta'],3)

    def test_missing_epsilon_refused(self):
        b=isolated(); del b['behavior']['contexts'][0]['epsilon']
        with self.assertRaises(NotReady): setup(b)

    def test_zero_vp_does_not_vote(self):
        b=isolated(); c=b['behavior']['contexts'][0]; c['vp']='0'; c['components']=['0']
        s=setup(b); s.run()
        self.assertEqual(s.log[0]['committed_action'],'WAIT')

    def test_denied_right_does_not_vote(self):
        b=isolated(); b['behavior']['contexts'][0]['scenario_rights']='DENIED'
        s=setup(b); s.run()
        self.assertEqual(s.log[0]['committed_action'],'WAIT')

    def test_unknown_right_refuses_run_not_default_zero(self):
        b=isolated(); b['behavior']['contexts'][0]['scenario_rights']='UNKNOWN'
        with self.assertRaises(NotReady): setup(b)

    def test_assumed_vp_requires_policy_opt_in(self):
        b=isolated(); b['behavior']['allow_assumed_rights']=False
        with self.assertRaises(NotReady): setup(b)

    def test_evidence_layer_never_upgraded(self):
        s=setup(isolated())
        key=WALLETS[0],'SYNTHETIC_BINARY'
        self.assertEqual(s.evidence[key]['physical_rights'],'UNVERIFIED')
        self.assertIsNone(s.evidence[key]['original_initial_state'])
        s.run()
        self.assertEqual(s.evidence[key]['physical_rights'],'UNVERIFIED')
        self.assertEqual(s.world.states[key].vp_basis,'SCENARIO_ASSUMPTION')

    def test_unknown_budget_for_positive_cash_refuses(self):
        b=isolated(); charge(b['behavior']['contexts'][0])
        with self.assertRaises(NotReady): setup(b)

    def test_explicit_no_cash_allows_unknown_budget(self):
        s=setup(isolated()); s.run()
        self.assertTrue(all(a.balances is None for a in s.world.accounts.values()))

    def test_insufficient_known_budget_invalidates_action(self):
        b=isolated(); charge(b['behavior']['contexts'][0],amount='2')
        b['resources']['owner_map']={WALLETS[0]:'one'}
        b['resources']['budgets_by_principal']={'one':{'USD':'1'}}
        s=setup(b); s.run()
        self.assertEqual(s.log[0]['committed_action'],'WAIT')
        self.assertIn('INSUFFICIENT_KNOWN_BUDGET',{e['reason'] for e in s.log[0]['evaluations']})
        self.assertEqual(s.world.accounts['one'].balances['USD'],1)

    def test_money_conversion_cost_and_debit_once(self):
        b=isolated(); charge(b['behavior']['contexts'][0])
        b['resources']['owner_map']={WALLETS[0]:'one'}
        b['resources']['budgets_by_principal']={'one':{'USD':'2'}}
        s=setup(b); s.run()
        self.assertEqual(s.log[0]['committed_delta'],2)
        self.assertEqual(s.world.accounts['one'].balances['USD'],1)
        self.assertEqual(s.cash_spent['one']['USD'],1)

    def test_missing_currency_not_zero(self):
        b=isolated(); charge(b['behavior']['contexts'][0],currency='ETH')
        b['resources']['owner_map']={WALLETS[0]:'one'}
        b['resources']['budgets_by_principal']={'one':{'USD':'3'}}
        with self.assertRaises(NotReady): setup(b)

    def test_vp_is_not_money_or_utility(self):
        b=isolated(); b['behavior']['contexts'][0]['utility_unit']='VP'
        with self.assertRaises(NotReady): setup(b)
        b=isolated(); charge(b['behavior']['contexts'][0],currency='VP')
        with self.assertRaises(NotReady): setup(b)

    def test_exact_threshold_accepts(self):
        out=setup(isolated()).run()
        r=out['results'][0]
        self.assertEqual(r['threshold'],10)
        self.assertEqual(r['computed_outcome'],'ACCEPTED')

    def test_same_second_no_view_after_others_commit(self):
        s=setup(); s.run()
        first=[v for v in s.views if v['clock']==T+1]
        self.assertEqual(len(first),5)
        self.assertTrue(all(v['current_choice'] is None for v in first))
        self.assertTrue(all('public_tally' not in v for v in first))

    def test_replacement_subtracts_old_and_preserves_count(self):
        s=setup(); out=s.run()
        p=next(r for r in out['results'] if r['snapshot_id']=='SYNTHETIC_BINARY')
        self.assertEqual(p['option_vp'],[D(10),D(3)])
        self.assertEqual(p['votes'],2)
        self.assertEqual(s.world.states[WALLETS[2],'SYNTHETIC_BINARY'].choice,2)

    def test_replacement_denied(self):
        b=fixture_bundle(); b['behavior']['contexts'][2]['can_replace']=False
        s=setup(b); s.run()
        self.assertEqual(s.world.states[WALLETS[2],'SYNTHETIC_BINARY'].choice,1)

    def test_received_new_information_triggers_review(self):
        s=setup(); s.run()
        row=next(x for x in s.log if x['wallet_id']==WALLETS[2] and x['time']==T+11)
        self.assertEqual(row['profile_tag'],'news')
        self.assertEqual(row['committed_action'],'REPLACE:2')

    def test_exact_receipt_second_not_yet_visible(self):
        b=fixture_bundle()
        b['behavior']['contexts'][2]['decision_times'].append(T+10)
        s=setup(b); s.run()
        row=next(x for x in s.log if x['wallet_id']==WALLETS[2] and x['time']==T+10)
        self.assertEqual(row['profile_tag'],'initial')
        self.assertEqual(row['received_signal_ids'],())

    def test_no_automatic_learning_when_review_disabled(self):
        b=fixture_bundle()
        b['behavior']['contexts'][2]['review_on_signal']=False
        s=setup(b); s.run()
        self.assertEqual(s.world.states[WALLETS[2],'SYNTHETIC_BINARY'].choice,1)

    def test_schedule_before_or_after_window_refused(self):
        for t in (T-1,T+101):
            b=isolated(); b['behavior']['contexts'][0]['decision_times']=[t]
            with self.assertRaises(NotReady): setup(b)

    def test_end_is_inclusive(self):
        b=isolated(); b['behavior']['contexts'][0]['decision_times']=[T+100]
        s=setup(b); s.run()
        self.assertEqual(s.log[0]['committed_action'],'VOTE:1')

    def test_wrong_block_network_refused(self):
        for field,value in (('snapshot_block',43),('network','137')):
            b=isolated(); b['behavior']['contexts'][0][field]=value
            with self.assertRaises(NotReady): setup(b)

    def test_missing_value_or_probability_refused(self):
        for field,value in (('values',None),('profiles',{}),('vp',None),('epsilon',None)):
            b=isolated(); b['behavior']['contexts'][0][field]=value
            with self.assertRaises(NotReady): setup(b)

    def test_probabilities_do_not_default_to_uniform(self):
        b=isolated()
        b['behavior']['contexts'][0]['profiles']['initial']['VOTE:1']['beliefs']['favorable']='1/2'
        with self.assertRaises(NotReady): setup(b)

    def test_choice_outside_metadata_refused(self):
        b=isolated()
        p=b['behavior']['contexts'][0]['profiles']['initial']
        p['VOTE:99']=deepcopy(p['VOTE:1'])
        with self.assertRaises(NotReady): setup(b)

    def test_duplicate_context_or_schedule_refused(self):
        b=isolated(); b['behavior']['contexts'].append(deepcopy(b['behavior']['contexts'][0]))
        with self.assertRaises(NotReady): setup(b)
        b=isolated(); b['behavior']['contexts'][0]['decision_times']=[T+1,T+1]
        with self.assertRaises(NotReady): setup(b)

    def test_three_choices_keep_invalid_as_choice(self):
        out=setup().run()
        p=next(r for r in out['results'] if r['snapshot_id']=='SYNTHETIC_MULTI')
        self.assertEqual(len(p['option_vp']),3)
        self.assertEqual(p['choices'][2],'invalid question/options')

    def test_no_future_outcome_or_participant_list_in_views(self):
        s=setup(); s.run()
        for view in s.views:
            for forbidden in ('official_status','final_outcome','winner','future_participants','vote_history','gini','hhi'):
                self.assertNotIn(forbidden,view)

    def test_configuration_order_not_information_priority(self):
        b=fixture_bundle(); b['behavior']['contexts'].reverse()
        s1=setup(); s2=setup(b)
        self.assertEqual(jsonable(s1.run()),jsonable(s2.run()))
        self.assertEqual(jsonable(s1.log),jsonable(s2.log))

    def test_shared_account_oversubscription_cancels_spenders(self):
        b=isolated()
        c2=deepcopy(b['behavior']['contexts'][0]); c2['wallet_id']=WALLETS[1]
        b['behavior']['contexts'].append(c2)
        for c in b['behavior']['contexts']: charge(c)
        b['resources']['owner_map']={WALLETS[0]:'team',WALLETS[1]:'team'}
        b['resources']['budgets_by_principal']={'team':{'USD':'1'}}
        s=setup(b); s.run()
        self.assertTrue(all(r['reason']=='SHARED_BUDGET_BATCH_CONFLICT' for r in s.log))
        self.assertTrue(all(r['committed_action']=='WAIT' for r in s.log))
        self.assertEqual(s.world.accounts['team'].balances['USD'],1)

    def test_shared_account_enough_cash_spends_without_minting(self):
        b=isolated()
        c2=deepcopy(b['behavior']['contexts'][0]); c2['wallet_id']=WALLETS[1]
        b['behavior']['contexts'].append(c2)
        for c in b['behavior']['contexts']: charge(c)
        b['resources']['owner_map']={WALLETS[0]:'team',WALLETS[1]:'team'}
        b['resources']['budgets_by_principal']={'team':{'USD':'2'}}
        s=setup(b); out=s.run()
        self.assertIs(s.world.agents[WALLETS[0]].account,s.world.agents[WALLETS[1]].account)
        self.assertEqual(s.world.accounts['team'].balances['USD'],0)
        self.assertEqual(out['results'][0]['votes'],2)

    def test_unknown_budget_stays_null(self):
        out=setup().run()
        self.assertTrue(all(x is None for x in out['final_accounts'].values()))

    def test_retained_oracle_does_not_drive_choice(self):
        s=setup(isolated())
        # Administrative flags are not in the decision view.
        e=s.world.environments['SYNTHETIC_BINARY']
        e.flags['official_status_observed']='rejected'
        e.proposal.raw['scores_json']='[0,9999999]'
        s.run()
        self.assertEqual(s.log[0]['committed_action'],'VOTE:1')

    def test_no_tin_tout_or_strategic_defaults(self):
        b=isolated(); b['behavior']['transfers_policy']='BRIBE'
        with self.assertRaises(NotReady): setup(b)
        with self.assertRaises(NotImplementedError): strategic_extension()

    def test_seed_and_unit_required(self):
        b=isolated(); b['behavior']['seed']=True
        with self.assertRaises((NotReady,InputError)): setup(b)
        b=isolated(); b['behavior']['contexts'][0]['utility_unit']=''
        with self.assertRaises(NotReady): setup(b)

    def test_same_config_seed_identical_results(self):
        s1=setup(); s2=setup()
        self.assertEqual(jsonable(s1.run()),jsonable(s2.run()))
        self.assertEqual(jsonable(s1.views),jsonable(s2.views))

    def test_repeated_run_not_allowed(self):
        s=setup(); s.run()
        with self.assertRaises(InputError): s.run()

    def test_rational_inputs_and_expected_utility_hand_example(self):
        self.assertEqual(rational('1/3'),F(1,3))
        spec=dict(beliefs={'good':F(1,4),'bad':F(3,4)},resource=F(1),loss=F(2),cash={'USD':D(1)})
        # 1/4*8 + 3/4*(-4) -1 -2 -2 = -6.
        self.assertEqual(expected_utility({'good':F(8),'bad':F(-4)},spec,{'USD':F(2)}),-6)

    def test_invalid_finite_parameters(self):
        for value in (None,True,'NaN','inf','1/0'):
            with self.assertRaises(InputError): rational(value)


if __name__=='__main__':
    unittest.main()

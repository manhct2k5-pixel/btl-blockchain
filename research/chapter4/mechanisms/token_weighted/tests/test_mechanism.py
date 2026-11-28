from copy import deepcopy
from dataclasses import replace
from decimal import Decimal as D
from fractions import Fraction as F
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from mechanism import ROOT,WS,Ballot,BallotBox,HistoricalGovernance,TokenWeighted,distribution,InputError
from behavior_adapter import TokenWeightedBehaviorSession
from behavior import BehaviorSession
from scenarios import fixture_bundle,build_fixture_world,WALLETS,T
from run_behavior import jsonable
from catalog import load_catalog


def box(origin='SCENARIO_ASSUMED',sid='SYNTHETIC_BINARY'):
    env=build_fixture_world(fixture_bundle()).environments[sid]
    return BallotBox(env.proposal,env.rule,env.threshold,origin,env.flags,allow_assumed_rights=origin=='SCENARIO_ASSUMED')


def ballot(b,wallet=WALLETS[0],choice=1,vp='10',created=T+1,vote_id='v1'):
    return Ballot(b.proposal.id,wallet,choice,D(vp),(D(vp),),created,vote_id,
        b.proposal.raw['snapshot_network'],b.proposal.snapshot_block,b.origin,
        'SCENARIO_GRANTED' if b.origin=='SCENARIO_ASSUMED' else 'OBSERVED_RETAINED_RECORD','TEST_FIXTURE')


class MechanismTests(unittest.TestCase):
    def test_weight_interface_receives_time_and_snapshot_context(self):
        captured=[]
        class RecordingIdentity(TokenWeighted):
            def weight(self,b,context=None):
                captured.append(context)
                return super().weight(b,context)
        original=box()
        b=BallotBox(original.proposal,original.rule,original.threshold,original.origin,
                    allow_assumed_rights=True,weight_policy=RecordingIdentity())
        b.commit([ballot(b)],T+1)
        b.evaluate(T+101)
        self.assertEqual(captured[0].as_of,T+101)
        self.assertEqual(captured[0].snapshot_block,42)
        self.assertEqual(captured[0].snapshot_network,'1')
    def test_sum_final_ballots_not_components_again(self):
        b=box()
        p=replace(b.proposal,strategies=({'name':'one'},{'name':'delegation'}))
        b=BallotBox(p,b.rule,b.threshold,b.origin,allow_assumed_rights=True)
        v=replace(ballot(b),components=(D(6),D(4)))
        b.commit([v],T+1)
        r=b.evaluate(T+101)
        self.assertEqual(r.option_weights,(D(10),D(0)))
        self.assertEqual(r.total_source_vp,r.total_effective_weight)

    def test_decimal_weights(self):
        b=box()
        b.commit([ballot(b,vp='0.1'),ballot(b,WALLETS[1],vp='0.2',vote_id='v2')],T+1)
        self.assertEqual(b.evaluate(T+101).option_weights,(D('0.3'),D(0)))

    def test_replacement_keeps_count_and_moves_weight(self):
        b=box(); v=ballot(b)
        b.commit([v],T+1)
        b.commit([replace(v,choice=2,created=T+2,vote_id='v2')],T+2,replace=True)
        r=b.evaluate(T+101)
        self.assertEqual((r.vote_count,r.option_weights),(1,(D(0),D(10))))
        self.assertEqual(b.replacement_count,1)

    def test_replacement_requires_explicit_permission(self):
        b=box(); v=ballot(b); b.commit([v],T+1)
        with self.assertRaises(InputError):
            b.commit([replace(v,choice=2,created=T+2,vote_id='v2')],T+2)
        self.assertEqual(b.evaluate(T+101).option_weights,(D(10),D(0)))

    def test_historical_duplicate_not_silently_replaced(self):
        b=box('HISTORICAL_RETAINED'); v=ballot(b)
        b.commit([v],T+1)
        with self.assertRaises(InputError):
            b.commit([replace(v,choice=2,created=T+2,vote_id='v2')],T+2,replace=True)

    def test_atomic_invalid_batch(self):
        b=box()
        with self.assertRaises(InputError):
            b.commit([ballot(b),ballot(b,WALLETS[1],choice=99,vote_id='bad')],T+1)
        self.assertEqual(b.evaluate(T+101).vote_count,0)

    def test_duplicate_wallet_or_version(self):
        for same_id in (False,True):
            b=box(); first=ballot(b)
            second=replace(first,wallet_id=WALLETS[1] if same_id else WALLETS[0],vote_id='v1' if same_id else 'v2')
            with self.assertRaises(InputError): b.commit([first,second],T+1)

    def test_no_future_ballot_or_evaluation(self):
        b=box(); v=ballot(b,created=T+10)
        with self.assertRaises(InputError): b.commit([v],T+9)
        b.commit([v],T+10)
        with self.assertRaises(InputError): b.evaluate(T+9)

    def test_before_start_after_end_rejected(self):
        for t in (T-1,T+101):
            b=box()
            with self.assertRaises(InputError): b.commit([ballot(b,created=t)],T+200)

    def test_timestamp_end_inclusive(self):
        b=box(); b.commit([ballot(b,created=T+100)],T+100)
        self.assertEqual(b.evaluate(T+101).vote_count,1)

    def test_snapshot_network_block_proposal(self):
        for change in ({'network':'137'},{'snapshot_block':43},{'snapshot_id':'other'}):
            b=box()
            with self.assertRaises(InputError): b.commit([replace(ballot(b),**change)],T+1)

    def test_no_vp_across_proposals(self):
        a=box(); b=box(sid='SYNTHETIC_MULTI')
        a.commit([ballot(a,vp='2')],T+1)
        b.commit([ballot(b,vp='7')],T+1)
        self.assertEqual(a.evaluate(T+101).total_source_vp,2)
        self.assertEqual(b.evaluate(T+101).total_source_vp,7)

    def test_negative_nonfinite_weight_component(self):
        for vp,components in ((D(-1),(D(-1),)),(D('NaN'),(D(1),)),(D('Infinity'),(D(1),)),
                              (D(1),(D(-1),)),(D(1),(D('NaN'),)),(D(1),(D('Infinity'),))):
            b=box()
            with self.assertRaises(InputError): b.commit([replace(ballot(b),vp=vp,components=components)],T+1)

    def test_component_dimensions_and_sum(self):
        for parts in ((),(D(3),),(D(5),D(5)),None):
            b=box()
            with self.assertRaises(InputError): b.commit([replace(ballot(b),components=parts)],T+1)

    def test_mixed_origin_or_unproven_verified_right(self):
        for changes in ({'origin':'HISTORICAL_RETAINED'},{'physical_rights_verified':True},{'permission_basis':'VERIFIED'}):
            b=box()
            with self.assertRaises(InputError): b.commit([replace(ballot(b),**changes)],T+1)

    def test_assumed_rights_opt_in(self):
        b=box()
        b.allow_assumed_rights=False
        with self.assertRaises(InputError): b.commit([ballot(b)],T+1)

    def test_pending_or_missing_source_rejected(self):
        for changes in ({'vp_state':'pending'},{'source_ref':''},{'vote_id':''}):
            b=box()
            with self.assertRaises(InputError): b.commit([replace(ballot(b),**changes)],T+1)

    def test_exact_threshold_and_tie(self):
        b=box()
        b.commit([ballot(b)],T+1)
        self.assertEqual(b.evaluate(T+101).outcome,'ACCEPTED')
        b.commit([ballot(b,WALLETS[1],choice=2,vote_id='v2')],T+1)
        self.assertEqual(b.evaluate(T+101).outcome,'REJECTED')

    def test_multi_choice_invalid_option(self):
        b=box(sid='SYNTHETIC_MULTI')
        b.commit([ballot(b,choice=3,vp='9')],T+1)
        self.assertEqual(b.evaluate(T+101).outcome,'REJECTED')
        self.assertEqual(len(b.evaluate(T+101).option_weights),3)

    def test_abstain_is_metadata_option_and_rule_specific(self):
        b=box()
        rule=next(r for r in load_catalog(WS/'data_enrichment') if r.family=='abstain_legacy')
        p=replace(b.proposal,choices=('yes','no','abstain'))
        b=BallotBox(p,rule,D(5),'SCENARIO_ASSUMED',allow_assumed_rights=True)
        b.commit([ballot(b,vp='8'),ballot(b,WALLETS[1],choice=3,vp='100',vote_id='v2')],T+1)
        r=b.evaluate(T+101)
        self.assertEqual(r.option_weights,(D(8),D(0),D(100)))
        self.assertEqual(r.outcome,'ACCEPTED')

    def test_accepted_is_not_execution(self):
        b=box(); b.commit([ballot(b)],T+1)
        self.assertEqual(b.evaluate(T+101).execution_status,'UNKNOWN_NOT_INFERRED_FROM_OUTCOME')

    def test_official_label_cannot_adjust_outcome(self):
        b=box(); b.flags['official_status_observed']='enacted'
        b.commit([ballot(b,choice=2)],T+1)
        self.assertEqual(b.evaluate(T+101).outcome,'REJECTED')

    def test_open_outcome_is_administrative_only(self):
        b=box(); b.commit([ballot(b)],T+1)
        self.assertEqual(b.evaluate(T+1).data_status,'OPEN_ADMINISTRATIVE_COUNTERFACTUAL_NOT_AGENT_SIGNAL')

    def test_replacement_does_not_change_snapshot_vp(self):
        b=box(); first=ballot(b); b.commit([first],T+1)
        with self.assertRaises(InputError):
            b.commit([replace(first,vp=D(20),components=(D(20),),created=T+2,vote_id='v2')],T+2,replace=True)

    def test_mechanism_guard_does_not_reuse_old_threshold_for_new_unit(self):
        class UnverifiedPolicy:
            policy_id='UNVERIFIED_POLICY'
            weight_unit='OTHER_UNIT'
            def weight(self,b): return b.vp
        b=box()
        with self.assertRaises(InputError):
            BallotBox(b.proposal,b.rule,b.threshold,b.origin,allow_assumed_rights=True,weight_policy=UnverifiedPolicy())

    def test_distribution_known_values_and_zero(self):
        d=distribution([D(0),D(1),D(3)])
        self.assertEqual(d['gini'],F(1,2))
        self.assertEqual(d['hhi'],F(5,8))
        self.assertIsNone(distribution([D(0)])['gini'])
        self.assertIsNone(distribution([])['hhi'])

    def test_gini_pairwise_independent_oracle(self):
        for weights in ((1,1),(0,1,3),(1,4,7,10),(0,0,2),(3,)):
            a=list(map(D,weights)); total=sum(map(F,a)); n=len(a)
            expected=sum(abs(F(x)-F(y)) for x in a for y in a)/(2*n*total)
            self.assertEqual(distribution(a)['gini'],expected)

    def test_adapter_preserves_decisions_views_accounts(self):
        bundle=fixture_bundle()
        control=BehaviorSession(build_fixture_world(bundle),bundle['behavior'])
        adapter=TokenWeightedBehaviorSession(build_fixture_world(bundle),bundle['behavior'])
        self.assertEqual(jsonable(control.run()),jsonable(adapter.run()))
        self.assertEqual(jsonable(control.log),jsonable(adapter.log))
        self.assertEqual(jsonable(control.views),jsonable(adapter.views))

    def test_replacement_batch_outcome_change(self):
        bundle=fixture_bundle()
        bundle['behavior']['contexts']=[bundle['behavior']['contexts'][2]]
        bundle['proposals'][0]['threshold']='1'
        adapter=TokenWeightedBehaviorSession(build_fixture_world(bundle),bundle['behavior'])
        adapter.run()
        changed=[r for r in adapter.mechanism_audit if r['replacement_batch'] and r['batch_outcome_changed']]
        self.assertEqual(len(changed),1)
        self.assertEqual((changed[0]['outcome_before'],changed[0]['outcome_after']),('ACCEPTED','REJECTED'))

    def test_atomically_rejected_batch_does_not_consume_id(self):
        b=box(); v=ballot(b)
        with self.assertRaises(InputError): b.commit([v,replace(v,choice=99,vote_id='bad',wallet_id=WALLETS[1])],T+1)
        b.commit([v],T+1)
        self.assertEqual(b.evaluate(T+101).vote_count,1)


if __name__=='__main__':
    unittest.main()

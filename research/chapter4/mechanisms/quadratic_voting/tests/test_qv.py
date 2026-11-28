from dataclasses import replace
from decimal import Decimal as D,localcontext
from fractions import Fraction as F
from pathlib import Path
import sys,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from qv_mechanism import *
from qv_behavior_adapter import QVMechanicalBehaviorSession
from scenarios import fixture_bundle,build_fixture_world,WALLETS,T
from behavior import BehaviorSession
from run_behavior import jsonable

def make_box(origin='SCENARIO_ASSUMED',choices=None,family=None):
    world=build_fixture_world(fixture_bundle())
    env=world.environments['SYNTHETIC_BINARY']
    p=replace(env.proposal,choices=tuple(choices)) if choices else env.proposal
    rule=replace(env.rule,family=family) if family else env.rule
    return QVBox(p,rule,origin,{},origin=='SCENARIO_ASSUMED')

def ballot(box,i=1,vp='1',choice=1,created=T+1):
    return Ballot(box.proposal.id,'0x'+format(i,'040x'),choice,D(vp),(D(vp),),created,f'v{i}:{created}',
        '1',42,box.origin,'SCENARIO_GRANTED' if box.origin=='SCENARIO_ASSUMED' else 'OBSERVED_RETAINED_RECORD','SYNTHETIC_DECLARED')

def run_weights(weights):
    box=make_box()
    box.commit([ballot(box,i+1,str(w),c) for i,(w,c) in enumerate(weights)],T+1)
    return box,box.evaluate(T+101)

class QVTests(unittest.TestCase):
    def test_zero_vp_and_empty(self):
        b,r=run_weights([('0',1)])
        self.assertEqual((r.option_weights,r.vote_count,r.outcome),((D(0),D(0)),1,'REJECTED'))
        self.assertEqual(make_box().evaluate(T+1).outcome,'REJECTED')
        self.assertIsNone(score_distribution(b.ballots)['gini'])

    def test_one_wallet_hand_oracle(self):
        b,r=run_weights([('81',1)])
        self.assertEqual((r.option_weights,r.total_source_vp,r.outcome),((D(9),D(0)),D(81),'ACCEPTED'))

    def test_equal_two_wallets(self):
        _,r=run_weights([('25',1),('25',2)])
        self.assertEqual((r.option_weights,r.outcome),((D(5),D(5)),'REJECTED'))

    def test_disparate_vp_hand_oracle(self):
        _,r=run_weights([('1000000',1),('1',2)])
        self.assertEqual(r.option_weights,(D(1000),D(1)))
        self.assertEqual(r.outcome,'ACCEPTED')

    def test_multichoice_scores_but_no_semantic_imputation(self):
        b=make_box(choices=('Yes','No','Abstain'))
        b.commit([ballot(b,1,'4',3),ballot(b,2,'9',1)],T+1)
        r=b.evaluate(T+101)
        self.assertEqual(r.option_weights,(D(3),D(0),D(2)))
        self.assertEqual(r.outcome,'UNASSESSED_SEMANTICS')

    def test_no_normalization_or_component_double_counting(self):
        _,r=run_weights([('9',1),('4',2),('1',2),('1',2)])
        self.assertEqual((r.total_source_vp,r.total_effective_weight,r.option_weights),(D(15),D(7),(D(3),D(4))))

    def test_decimal_perfect_roots(self):
        _,r=run_weights([('0.04',1),('0.09',2)])
        self.assertEqual(r.option_weights,(D('.2'),D('.3')))
        self.assertEqual(r.outcome,'REJECTED')

    def test_transformed_tie_with_distinct_raw_totals(self):
        _,r=run_weights([('4',1),('1',2),('1',2)])
        self.assertEqual((r.option_weights,r.outcome),((D(2),D(2)),'REJECTED'))
        self.assertEqual(r.numeric_certificate if hasattr(r,'numeric_certificate') else r.flags['numeric_certificate']['method'],'EXACT_RATIONAL_ROOTS')

    def test_strict_zero_gap_boundary_two_sides(self):
        self.assertEqual(run_weights([('4',1),('3.99999999',2)])[1].outcome,'ACCEPTED')
        self.assertEqual(run_weights([('4',1),('4.00000001',2)])[1].outcome,'REJECTED')

    def test_near_boundary_beyond_display_precision(self):
        near='1.'+'0'*119+'1'
        b,r=run_weights([('1',1),(near,2)])
        self.assertEqual(r.outcome,'REJECTED')
        self.assertGreaterEqual(b.numeric_certificate['digits'],80)
        # Rounded displays can tie; certified exact-source sign still rejects.
        self.assertEqual(r.option_weights[0],r.option_weights[1])

    def test_precision_limit_returns_unassessed_not_tie(self):
        near='1.'+'0'*699+'1'
        _,r=run_weights([(near,1),('1',2)])
        self.assertEqual(r.outcome,'UNASSESSED_NUMERIC')

    def test_irrational_exact_proportional_tie(self):
        _,r=run_weights([('8',1),('2',2),('2',2)])
        self.assertEqual(r.outcome,'REJECTED')
        self.assertEqual(r.flags['numeric_certificate']['method'],'EXACT_PROPORTIONAL_RADICAL_CANCELLATION')

    def test_sqrt_interval_rational_oracle(self):
        lo,hi=root_interval(F(2),40)
        self.assertLess(lo*lo,F(2));self.assertGreater(hi*hi,F(2))
        self.assertEqual(root_interval(F(9,100),40),(F(3,10),F(3,10)))

    def test_replacement_moves_score_not_count_or_vp(self):
        b=make_box();v=ballot(b,vp='49');b.commit([v],T+1)
        b.commit([replace(v,choice=2,created=T+2,vote_id='replacement')],T+2,replace=True)
        r=b.evaluate(T+101)
        self.assertEqual((r.option_weights,r.vote_count,r.total_source_vp,b.replacement_count),((D(0),D(7)),1,D(49),1))

    def test_replacement_cannot_mint_snapshot_vp(self):
        b=make_box();v=ballot(b,vp='49');b.commit([v],T+1)
        with self.assertRaises(InputError):
            b.commit([replace(v,vp=D(64),components=(D(64),),created=T+2,vote_id='bad')],T+2,replace=True)
        self.assertEqual(b.evaluate(T+101).total_source_vp,D(49))

    def test_replacement_explicit_and_historical_not_inferred(self):
        for origin in ('HISTORICAL_RETAINED','SCENARIO_ASSUMED'):
            b=make_box(origin);v=ballot(b);b.commit([v],T+1)
            with self.assertRaises(InputError):
                b.commit([replace(v,created=T+2,vote_id='next')],T+2,replace=origin=='HISTORICAL_RETAINED')

    def test_duplicate_wallet_and_version_atomic(self):
        for same_wallet in (True,False):
            b=make_box();v=ballot(b)
            with self.assertRaises(InputError):
                b.commit([v,replace(v,wallet_id=v.wallet_id if same_wallet else WALLETS[1],
                    vote_id='different' if same_wallet else v.vote_id)],T+1)
            self.assertEqual(b.evaluate(T+101).vote_count,0)

    def test_bad_numeric_inputs(self):
        for x in ('-1','Infinity','NaN'):
            b=make_box()
            with self.assertRaises(InputError):b.commit([ballot(b,vp=x)],T+1)
        for x in (-1,1.0,'1'):
            with self.assertRaises(InputError):root_display(x)

    def test_units_and_old_threshold_rejected(self):
        for kw in ({'reference_vp':D(100)},{'source_unit':'USD'},{'reference_vp':1}):
            with self.assertRaises(InputError):WalletSqrt(**kw)
        b=make_box()
        with self.assertRaises(InputError):
            StrictBinaryScoreMajority().evaluate(b.proposal,[D(1),D(0)],1,D(10),b.rule,WalletSqrt())

    def test_split_fixed_vp_changes_outcome_hand_oracle(self):
        _,single=run_weights([('100',1),('144',2)])
        _,split=run_weights([('25',1)]*4+[('144',2)])
        self.assertEqual(single.total_source_vp,split.total_source_vp)
        self.assertEqual((single.total_effective_weight,split.total_effective_weight),(D(22),D(32)))
        self.assertEqual((single.outcome,split.outcome),('REJECTED','ACCEPTED'))

    def test_raw_vp_components_not_added_again(self):
        b=make_box();v=ballot(b,vp='16')
        b.commit([v],T+1)
        r=b.evaluate(T+101)
        self.assertEqual((r.total_source_vp,r.total_effective_weight),(D(16),D(4)))

    def test_component_provenance_mismatch_rejected(self):
        b=make_box()
        with self.assertRaises(InputError):b.commit([replace(ballot(b),components=(D(5),))],T+1)

    def test_future_ballot_or_evaluation_forbidden(self):
        b=make_box();v=ballot(b,created=T+10)
        with self.assertRaises(InputError):b.commit([v],T+9)
        b.commit([v],T+10)
        with self.assertRaises(InputError):b.evaluate(T+9)

    def test_snapshot_network_and_rights_not_fabricated(self):
        for kw in ({'network':'137'},{'snapshot_block':43},{'physical_rights_verified':True}):
            b=make_box()
            with self.assertRaises(InputError):b.commit([replace(ballot(b),**kw)],T+1)

    def test_old_governance_rejects_qv(self):
        b=make_box()
        with self.assertRaises(InputError):
            BallotBox(b.proposal,b.rule,D(10),'SCENARIO_ASSUMED',weight_policy=WalletSqrt())

    def test_rounded_totals_alone_not_decisive(self):
        b=make_box()
        d=b.outcome_policy.evaluate(b.proposal,[D(2),D(1)],2,D(0),b.rule,b.weight_policy)
        self.assertEqual(d.outcome,'UNASSESSED_REQUIRES_RADICAL_CERTIFICATE')

    def test_special_family_exclusion_independent_of_favorable_score(self):
        for fam in ('early_three','abstain_legacy','abstain_default','unknown'):
            b=make_box(family=fam)
            b.commit([ballot(b,vp='1000000')],T+1)
            self.assertEqual(b.evaluate(T+101).outcome,'UNASSESSED_SEMANTICS')

    def test_determinism_and_order(self):
        b=make_box();v=[ballot(b,i,str(i*i),1 if i%2 else 2) for i in range(1,8)]
        c=make_box();b.commit(v,T+1);c.commit(list(reversed(v)),T+1)
        self.assertEqual(b.evaluate(T+101),c.evaluate(T+101))
        self.assertEqual(b.evaluate(T+101),b.evaluate(T+101))

    def test_common_policy_control_isolates_weight_change(self):
        b,r=run_weights([('9',1),('4',2),('1',2),('1',2)])
        self.assertEqual(common_policy_raw(b.proposal,b.rule,b.ballots),'ACCEPTED')
        self.assertEqual(r.outcome,'REJECTED')

    def test_distribution_hand_oracle(self):
        b,_=run_weights([('1',1),('9',2)])
        d=score_distribution(b.ballots)
        self.assertEqual((d['gini'],d['hhi']),(F(1,4),F(5,8)))

    def test_behavior_fixed_views_choices_resources_and_replacement(self):
        bundle=fixture_bundle()
        a=BehaviorSession(build_fixture_world(bundle),bundle['behavior'])
        b=QVMechanicalBehaviorSession(build_fixture_world(bundle),bundle['behavior'])
        self.assertEqual(jsonable(a.run()),jsonable(b.run()))
        self.assertEqual(jsonable(a.views),jsonable(b.views))
        self.assertEqual(jsonable(a.log),jsonable(b.log))
        self.assertEqual(sum(x.replacement_count for x in b.qv_boxes.values()),1)
        self.assertTrue(all(x['exposure']=='EVALUATOR_ONLY_NEVER_IN_AGENT_VIEW' for x in b.qv_audit))

    def test_actual_engine_and_protected_inputs(self):
        import engine
        from run_qv import protect
        self.assertEqual(Path(engine.__file__).resolve(),(WS/'baseline/engine.py').resolve())
        self.assertGreater(protect(),1400)

if __name__=='__main__':unittest.main()

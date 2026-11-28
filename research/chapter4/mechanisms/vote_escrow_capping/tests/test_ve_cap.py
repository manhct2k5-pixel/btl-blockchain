from dataclasses import replace
from decimal import Decimal as D
from fractions import Fraction as F
from pathlib import Path
import sys,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from policies import *
from escrow import EscrowLedger,LockEvent,LockState,opportunity_cost_utility
from scenario_fixtures import A,B,G,YEAR,DAY,synthetic_proposal,ve_specs,build_ve_case
from behavior_sidecar import CappingMechanicalBehaviorSession
from behavior import BehaviorSession
from scenarios import fixture_bundle,build_fixture_world
from run_behavior import jsonable

def ledger():
    return EscrowLedger({A:D(100),B:D(80)},{A:'alice',B:'bob'},G,100,1)
def ev(kind='CREATE',w=A,t=G,amount='100',end=G+100,tag=''):
    return LockEvent(f'{kind}:{w}:{t}:{tag}',kind,t,w,'alice' if w==A else 'bob',D(amount),end)
def box(policy=None,origin='SCENARIO_ASSUMED',choices=None,snapshot=G):
    p,r=synthetic_proposal('TEST',snapshot)
    if choices:p=replace(p,choices=choices)
    return CommonBox(p,r,origin,policy or CappingWeightPolicy(D(30)),allow_assumed_rights=True)
def vote(b,i=1,vp='100',choice=1,t=None):
    return Ballot(b.proposal.id,'0x'+format(i,'040x'),choice,D(vp),(D(vp),),
        b.proposal.start+1 if t is None else t,f'vote:{i}:{t}','1',42,b.origin,
        'SCENARIO_GRANTED' if b.origin=='SCENARIO_ASSUMED' else 'OBSERVED_RETAINED_RECORD','DECLARED_FIXTURE')
def evaluate(l,t):
    f=l.freeze('TEST',t,42,t+10)
    b=box(VoteEscrowWeightPolicy(f),snapshot=t)
    b.commit([vote(b,1,'100',1),vote(b,2,'80',2)],b.proposal.end)
    return b,b.evaluate(b.proposal.end+1)
def cap_run(entries,cap='30'):
    b=box(CappingWeightPolicy(D(cap)))
    b.commit([vote(b,i+1,str(v),c) for i,(v,c) in enumerate(entries)],b.proposal.end)
    return b,b.evaluate(b.proposal.end+1)

class VoteEscrowTests(unittest.TestCase):
    def test_no_lock_explicit_zero(self):
        b,r=evaluate(ledger(),G)
        self.assertEqual((r.total_source_vp,r.total_effective_weight,r.outcome),(D(180),D(0),'REJECTED'))
    def test_zero_duration_rejected(self):
        l=ledger()
        with self.assertRaises(InputError):l.apply(ev(end=G))
        self.assertEqual(l.state_at(A,G).liquid,F(100))
    def test_maximum_duration_hand_oracle(self):
        l=ledger();l.apply(ev())
        self.assertEqual(evaluate(l,G)[1].option_weights,(D(100),D(0)))
    def test_over_maximum_and_below_minimum_rejected(self):
        for end in (G-1,G,G+101):
            with self.assertRaises(InputError):ledger().apply(ev(end=end))
    def test_expired_at_boundary(self):
        l=ledger();l.apply(ev())
        self.assertEqual(evaluate(l,G+100)[1].total_effective_weight,D(0))
    def test_linear_decay_exact_oracle(self):
        l=ledger();l.apply(ev())
        self.assertEqual([evaluate(l,G+t)[1].total_effective_weight for t in (0,25,50,100)],[D(100),D(75),D(50),D(0)])
    def test_extension_before_snapshot_increases_rights(self):
        l=ledger();l.apply(ev(end=G+50));l.apply(ev('EXTEND',t=G+10,amount='0',end=G+100))
        self.assertEqual(evaluate(l,G+25)[1].total_effective_weight,D(75))
    def test_extension_after_snapshot_not_backdated(self):
        l=ledger();l.apply(ev(end=G+50));l.apply(ev('EXTEND',t=G+26,amount='0',end=G+100))
        self.assertEqual(evaluate(l,G+25)[1].total_effective_weight,D(25))
        self.assertEqual(evaluate(l,G+27)[1].total_effective_weight,D(73))
    def test_frozen_rights_do_not_decay_during_proposal(self):
        l=ledger();l.apply(ev())
        b,r=evaluate(l,G+25)
        self.assertEqual(b.evaluate(b.proposal.end+500).option_weights,r.option_weights)
    def test_create_after_snapshot_has_no_prior_rights(self):
        l=ledger();l.apply(ev(t=G+10,end=G+100))
        self.assertEqual(evaluate(l,G)[1].total_effective_weight,D(0))
    def test_increase_funded_amount(self):
        l=ledger();l.apply(ev(amount='50'));l.apply(ev('INCREASE',t=G+10,amount='25',end=0))
        self.assertEqual(evaluate(l,G+20)[1].total_effective_weight,D(60))
        self.assertEqual(l.state_at(A,G+20).liquid,F(25))
    def test_increase_after_snapshot_ignored(self):
        l=ledger();l.apply(ev(amount='50'));l.apply(ev('INCREASE',t=G+26,amount='50',end=0))
        self.assertEqual(evaluate(l,G+25)[1].total_effective_weight,D('37.5'))
    def test_cannot_withdraw_early(self):
        l=ledger();l.apply(ev())
        with self.assertRaises(InputError):l.apply(ev('WITHDRAW',t=G+99,amount='0',end=0))
        self.assertEqual(l.state_at(A,G+99).locked,F(100))
    def test_withdraw_expired_conserves_principal(self):
        l=ledger();l.apply(ev());l.apply(ev('WITHDRAW',t=G+100,amount='0',end=0))
        s=l.state_at(A,G+100)
        self.assertEqual((s.liquid,s.locked),(F(100),F(0)))
    def test_invalid_amount_and_asset_units(self):
        for x in ('-1','NaN','Infinity','101'):
            with self.assertRaises(InputError):ledger().apply(ev(amount=x))
        for asset in ('USD','LAND','ESTATE','NAME','VP'):
            with self.assertRaises(InputError):ledger().apply(replace(ev(),asset=asset))
    def test_no_second_lock_before_withdrawal(self):
        l=ledger();l.apply(ev(amount='50'))
        with self.assertRaises(InputError):l.apply(ev(t=G+1,amount='25',end=G+100))
    def test_duplicate_event_and_time_backwards(self):
        l=ledger();e=ev(amount='50');l.apply(e)
        with self.assertRaises(InputError):l.apply(e)
        with self.assertRaises(InputError):l.apply(ev(t=G-1,amount='1'))
    def test_explicit_asset_controller_required(self):
        with self.assertRaises(InputError):ledger().apply(replace(ev(),actor='bob'))
        with self.assertRaises(InputError):EscrowLedger({A:D(100)},{})
    def test_extension_invalid_or_expired(self):
        for t,end in ((G+1,G+100),(G+1,G+102),(G+100,G+150)):
            l=ledger();l.apply(ev())
            with self.assertRaises(InputError):l.apply(ev('EXTEND',t=t,amount='0',end=end))
    def test_delegation_and_transfer_disabled(self):
        for action in ('DELEGATE','TRANSFER'):
            l=ledger();l.apply(ev())
            with self.assertRaises(InputError):l.apply(ev(action,t=G+1,amount='0',end=0))
    def test_snapshot_map_immutable(self):
        f=ledger().freeze('TEST',G,42,G+1)
        with self.assertRaises(TypeError):f.states[A]=LockState(F(0))
    def test_snapshot_future_and_wrong_network(self):
        l=ledger()
        with self.assertRaises(InputError):l.freeze('TEST',G+1,42,G)
        f=l.freeze('TEST',G,42,G+1);p=VoteEscrowWeightPolicy(f);b=box(p)
        with self.assertRaises(InputError):p.weight(vote(b),WeightContext('TEST',G+1,'137',42,{}))
        with self.assertRaises(InputError):p.weight(vote(b),WeightContext('TEST',G-1,'1',42,{}))
    def test_unknown_wallet_not_zero_lock(self):
        p=VoteEscrowWeightPolicy(ledger().freeze('TEST',G,42,G+1));b=box(p)
        with self.assertRaises(InputError):p.weight(vote(b,3),b.context(G+1))
    def test_source_vp_not_treated_as_locked_token(self):
        b,_=evaluate(ledger(),G)
        with self.assertRaises(InputError):b.weight_policy.weight(vote(b,vp='101'),b.context(G+1))
    def test_duplicate_position_id_rejected(self):
        l=ledger();l.apply(ev());f=l.freeze('TEST',G,42,G+1)
        with self.assertRaises(InputError):
            VoteEscrowWeightPolicy(replace(f,states={A:f.states[A],B:f.states[A]}))
    def test_split_same_duration_preserves_total_ve(self):
        l=EscrowLedger({A:D(25),B:D(75)},{A:'alice',B:'alice'},G,100,1)
        l.apply(ev(amount='25'));l.apply(replace(ev(w=B,amount='75'),actor='alice'))
        f=l.freeze('TEST',G+25,42,G+30)
        p=VoteEscrowWeightPolicy(f);b=box(p,snapshot=G+25)
        self.assertEqual(sum((p.exact_weight(vote(b,i,vp=v),b.context(G+30)) for i,v in [(1,'25'),(2,'75')]),F(0)),F(75))
    def test_opportunity_cost_explicit_units_no_principal_loss(self):
        self.assertEqual(opportunity_cost_utility(D(100),20,F(1,1000)),F(2))
        with self.assertRaises(InputError):opportunity_cost_utility(D(100),20,None)
    def test_invalid_frozen_negative_and_mapping(self):
        f=ledger().freeze('TEST',G,42,G+1)
        with self.assertRaises(InputError):VoteEscrowWeightPolicy(replace(f,states={A:LockState(F(-1)),B:f.states[B]}))
        with self.assertRaises(InputError):VoteEscrowWeightPolicy(f,points_per_mana=F(2))
    def test_minimum_lock_is_not_minimum_remaining(self):
        l=ledger();l.apply(ev())
        self.assertEqual(evaluate(l,G+99)[1].total_effective_weight,D(1))

class CappingTests(unittest.TestCase):
    def test_below_cap(self):self.assertEqual(cap_run([('10',1)])[1].total_effective_weight,D(10))
    def test_at_cap(self):self.assertEqual(cap_run([('30',1)])[1].total_effective_weight,D(30))
    def test_above_cap(self):self.assertEqual(cap_run([('100',1)])[1].total_effective_weight,D(30))
    def test_zero_cap(self):self.assertEqual(cap_run([('100',1)],'0')[1].outcome,'REJECTED')
    def test_negative_nonfinite_cap_and_unit(self):
        for x in ('-1','NaN','Infinity'):
            with self.assertRaises(InputError):CappingWeightPolicy(D(x))
        with self.assertRaises(InputError):CappingWeightPolicy(D(1),'USD')
    def test_post_delegation_aggregation(self):
        combined=aggregate_delegated_sources({'s1':D(60),'s2':D(40)},{'s1':A,'s2':A})
        split=aggregate_delegated_sources({'s1':D(60),'s2':D(40)},{'s1':A,'s2':B})
        self.assertEqual(sum(combined.values()),sum(split.values()))
        self.assertEqual(sum(min(x,F(60)) for x in combined.values()),F(60))
        self.assertEqual(sum(min(x,F(60)) for x in split.values()),F(100))
    def test_delegation_cannot_copy_source(self):
        with self.assertRaises(InputError):aggregate_delegated_sources({'s':D(100)},{'s':A,'copy':B})
    def test_split_wallet_same_controller_changes_outcome(self):
        _,one=cap_run([('100',1),('20',2),('20',2)])
        _,split=cap_run([('25',1)]*4+[('20',2),('20',2)])
        self.assertEqual(one.total_source_vp,split.total_source_vp)
        self.assertEqual((one.outcome,split.outcome),('REJECTED','ACCEPTED'))
    def test_duplicate_ballot_atomic(self):
        b=box();v=vote(b)
        with self.assertRaises(InputError):b.commit([v,v],b.proposal.end)
        self.assertEqual(b.evaluate(b.proposal.end+1).vote_count,0)
    def test_replacement_moves_capped_weight(self):
        b=box();v=vote(b);b.commit([v],v.created)
        b.commit([replace(v,created=v.created+1,choice=2,vote_id='replacement')],v.created+1,replace=True)
        r=b.evaluate(b.proposal.end+1)
        self.assertEqual((r.option_weights,r.vote_count,r.total_source_vp),((D(0),D(30)),1,D(100)))
    def test_conservation_and_no_redistribution(self):
        _,r=cap_run([('1000',1),('1',2)],'10')
        self.assertEqual((r.total_source_vp,r.total_effective_weight,r.option_weights),(D(1001),D(11),(D(10),D(1))))
    def test_multiple_components_not_added_again(self):
        b=box();v=vote(b)
        b.commit([v],b.proposal.end)
        self.assertEqual(b.evaluate(b.proposal.end+1).total_source_vp,D(100))
    def test_decimal_exact_near_tie(self):
        _,r=cap_run([('0.1',1),('0.10000000000000000000000001',2)],'1')
        self.assertEqual(r.outcome,'REJECTED')

class IntegrationTests(unittest.TestCase):
    def test_binary_yes_no_same_policy_across_three_weights(self):
        results=[]
        for p in (TokenWeighted(),WalletSqrt(),CappingWeightPolicy(D(5))):
            b=box(p);b.commit([vote(b,i+1,str(v),c) for i,(v,c) in enumerate([(9,1),(4,2),(1,2),(1,2)])],b.proposal.end)
            results.append(b.evaluate(b.proposal.end+1).outcome)
        self.assertEqual(results,['ACCEPTED','REJECTED','REJECTED'])
    def test_multiple_choice_unassessed(self):
        b=box(choices=('Yes','No','Abstain'));b.commit([vote(b)],b.proposal.end)
        self.assertEqual(b.evaluate(b.proposal.end+1).outcome,'UNASSESSED_SEMANTICS')
    def test_no_votes_and_tie(self):
        b=box();self.assertEqual(b.evaluate(b.proposal.end+1).outcome,'REJECTED')
        self.assertEqual(cap_run([('100',1),('100',2)])[1].outcome,'REJECTED')
    def test_historical_threshold_and_bad_unit_rejected(self):
        b=box()
        with self.assertRaises(InputError):CommonBinaryOutcomePolicy().evaluate(b.proposal,[D(0),D(0)],0,D(10),b.rule,b.weight_policy)
        class Bad(CappingWeightPolicy):weight_unit='SQRT_CREDIT_POINT'
        with self.assertRaises(InputError):box(Bad(D(1)))
        with self.assertRaises(InputError):BallotBox(b.proposal,b.rule,D(0),'SCENARIO_ASSUMED',weight_policy=b.weight_policy)
    def test_no_future_ballot(self):
        b=box();v=vote(b)
        with self.assertRaises(InputError):b.commit([v],v.created-1)
        b.commit([v],v.created)
        with self.assertRaises(InputError):b.evaluate(v.created-1)
    def test_input_order_deterministic(self):
        a=box();b=box();votes=[vote(a,1,'41',1),vote(a,2,'9',2)]
        a.commit(votes,a.proposal.end);b.commit(list(reversed(votes)),b.proposal.end)
        self.assertEqual(a.evaluate(a.proposal.end+1),b.evaluate(b.proposal.end+1))
    def test_behavior_log_views_resources_unchanged(self):
        bundle=fixture_bundle()
        a=BehaviorSession(build_fixture_world(bundle),bundle['behavior'])
        b=CappingMechanicalBehaviorSession(build_fixture_world(bundle),bundle['behavior'],D(100000))
        self.assertEqual(jsonable(a.run()),jsonable(b.run()))
        self.assertEqual(jsonable(a.log),jsonable(b.log));self.assertEqual(jsonable(a.views),jsonable(b.views))
        self.assertEqual(sum(x.replacement_count for x in b.cap_boxes.values()),1)
    def test_all_twelve_declared_cases_resource_conservation(self):
        for spec in ve_specs():
            ledger,frozen,p,r,bs=build_ve_case(spec)
            self.assertEqual(sum(s.liquid+s.locked for s in frozen.states.values()),F(180))
            self.assertEqual(len(bs),2)
    def test_prior_files_and_actual_imports(self):
        from run_ve_cap import protect
        import engine,mechanism,qv_mechanism
        for m,path in [(engine,WS/'baseline/engine.py'),(mechanism,WS/'chapter4/mechanisms/token_weighted/mechanism.py'),
            (qv_mechanism,WS/'chapter4/mechanisms/quadratic_voting/qv_mechanism.py')]:
            self.assertEqual(Path(m.__file__).resolve(),path.resolve())
        self.assertGreaterEqual(protect(),1491)
    def test_public_ballot_validation_even_with_warm_qv_cache(self):
        b=box(WalletSqrt());b.commit([vote(b,vp='1')],b.proposal.end)
        b.evaluate(b.proposal.end+1)
        for policy in (WalletSqrt(),CappingWeightPolicy(D(1))):
            target=box(policy)
            with self.assertRaises(InputError):
                target.commit([replace(vote(target,vp='1'),vp=1.0)],target.proposal.end)

if __name__=='__main__':unittest.main()

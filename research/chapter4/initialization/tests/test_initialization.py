import copy
from dataclasses import replace
from decimal import Decimal as D
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from model import Proposal,Rule,Vote,InputError,build_world,normalize_wallet,snapshot_references,ProposalEnvironment
from initialize import export_initial,ROOT

W1='0x'+'a1'*20
W2='0x'+'b2'*20
W3='0x'+'c3'*20


def fixture():
    strategy=({'name':'erc20-balance-of','network':'1'},{'name':'delegation','params':{'strategies':[{'network':'137'}]}})
    def p(sid,start,end):
        return Proposal(sid,('Yes','No'),strategy,80,start,end,42,75,
                        {'snapshot_network':'1','snapshot_block_hash':'0x'+'0'*64})
    rule=Rule('fixture',90,'threshold','fixture.ts','fixture-sha','https://example.invalid/fixture')
    inputs=[(p('p1',100,200),rule,D(1),{'production_deployment_verified':False}),
            (p('p2',150,250),rule,D(1),{'production_deployment_verified':False})]
    events=[Vote('v1','p1',W1,110,1,D(10),(D(6),D(4)),'final','fixture-source'),
            Vote('v2','p1',W2,110,2,D(5),(D(3),D(2)),'final','fixture-source'),
            Vote('v3','p2',W1,160,1,D(7),(D(5),D(2)),'final','fixture-source')]
    return inputs,events,[W1,W2,W3]


def world(mode='A',scenario=None,seed=0):
    p,v,w=fixture()
    return build_world(mode,p,v if mode=='A' else [],w,scenario,seed)


class InitializationTests(unittest.TestCase):
    def test_initial_zero_votes_unknown_budget(self):
        a=world()
        self.assertEqual(a.clock,100)
        self.assertEqual(a.states,{})
        self.assertTrue(all(e.totals==[D(0),D(0)] for e in a.environments.values()))
        self.assertTrue(all(x.account.balances is None for x in a.agents.values()))

    def test_same_second_predecision(self):
        a=world()
        a.advance_before(110)
        self.assertEqual(len(a.states),0)
        self.assertIsNone(a.agent_view(W1,'p1')['own_state']['choice'])
        a.advance_before(111)
        self.assertEqual(a.environments['p1'].totals,[D(10),D(5)])
        self.assertEqual(a._batch_count,1)

    def test_no_component_double_count(self):
        a=world()
        a.advance_before(111)
        self.assertEqual(sum(a.environments['p1'].totals),15)
        self.assertEqual(a.states[W1,'p1'].vp,10)
        self.assertEqual(a.states[W1,'p1'].components,(D(6),D(4)))

    def test_proposal_specific_weight(self):
        a=world()
        a.advance_before(161)
        self.assertEqual(a.states[W1,'p1'].vp,10)
        self.assertEqual(a.states[W1,'p2'].vp,7)

    def test_no_future_proposal(self):
        self.assertIsNone(world().agent_view(W1,'p2'))

    def test_no_archive_outcome_in_actor_view(self):
        view=world().agent_view(W1,'p1')
        text=json.dumps(view)
        for forbidden in ('official_status','computed_outcome','governance_match','candidate_rule','future_events','other_wallets','gini','hhi'):
            self.assertNotIn(forbidden,text)
        self.assertIsNone(view['public_tally'])

    def test_changing_future_votes_does_not_change_current_view(self):
        p,v,w=fixture()
        first=build_world('A',p,v,w)
        v[0]=replace(v[0],choice=2,vp=D(20),components=(D(12),D(8)))
        second=build_world('A',p,v,w)
        self.assertEqual(first.agent_view(W1,'p1'),second.agent_view(W1,'p1'))

    def test_other_wallet_votes_remain_hidden(self):
        a=world()
        a.advance_before(111)
        view=a.agent_view(W3,'p1')
        self.assertIsNone(view['own_state']['vp'])
        self.assertIsNone(view['public_tally'])
        self.assertNotIn(W1,json.dumps(view))

    def test_b_no_future_incidence_or_votes(self):
        b=world('B')
        self.assertEqual(b._events,())
        self.assertEqual(b.states,{})
        self.assertEqual(b.agent_view(W3,'p1')['own_state']['permission_status'],'UNVERIFIED')
        with self.assertRaises(InputError):
            b.advance_before(110)

    def test_b_rejects_historical_event_queue(self):
        p,v,w=fixture()
        with self.assertRaises(InputError):
            build_world('B',p,v,w)

    def test_duplicate_normalized_wallet(self):
        p,v,_=fixture()
        with self.assertRaises(InputError):
            build_world('A',p,v,[W1,W1.upper().replace('0X','0x'),W2])

    def test_duplicate_proposal(self):
        p,v,w=fixture()
        with self.assertRaises(InputError):
            build_world('A',p+[p[0]],v,w)

    def test_duplicate_vote(self):
        p,v,w=fixture()
        with self.assertRaises(InputError):
            build_world('A',p,v+[v[0]],w)

    def test_duplicate_wallet_proposal(self):
        p,v,w=fixture()
        with self.assertRaises(InputError):
            build_world('A',p,v+[replace(v[0],id='other')],w)

    def test_choice_out_of_range(self):
        p,v,w=fixture()
        v[0]=replace(v[0],choice=3)
        with self.assertRaises(InputError):
            build_world('A',p,v,w)

    def test_invalid_time_or_fk(self):
        for kwargs in ({'created':99},{'created':201},{'proposal':'missing'},{'voter':'0x'+'d4'*20}):
            p,v,w=fixture()
            v[0]=replace(v[0],**kwargs)
            with self.assertRaises(InputError):
                build_world('A',p,v,w)

    def test_bad_components(self):
        for components in ((D(6),),(D(-1),D(11)),(D(1),D(2))):
            p,v,w=fixture()
            v[0]=replace(v[0],components=components)
            with self.assertRaises(InputError):
                build_world('A',p,v,w)

    def test_no_primary_block_on_auxiliary_chain(self):
        p=fixture()[0][0][0]
        refs=snapshot_references(p)
        self.assertEqual(refs['1']['block'],42)
        self.assertIsNone(refs['137']['block'])

    def test_mismatched_block_or_network(self):
        p,r,t,f=fixture()[0][0]
        for refs in ({'1':{'block':43}},{'137':{'block':42}}):
            with self.assertRaises(InputError):
                ProposalEnvironment(p,r,t,f,refs)

    def test_future_rule_or_snapshot(self):
        p,r,t,f=fixture()[0][0]
        for pp,rr in ((replace(p,block_timestamp=81),r),(p,replace(r,commit_timestamp=201))):
            with self.assertRaises(InputError):
                build_world('B',[(pp,rr,t,f)],[],[W1])

    def test_monotone_clock_no_replacement(self):
        a=world()
        a.advance_before(111)
        a.advance_before(111)
        self.assertEqual(a.environments['p1'].votes_count,2)
        with self.assertRaises(InputError):
            a.advance_before(110)

    def test_end_boundary(self):
        p,v,w=fixture()
        v[0]=replace(v[0],created=200)
        a=build_world('A',p,v,w)
        a.advance_before(200)
        self.assertIsNone(a.states.get((W1,'p1')))
        a.advance_before(201)
        self.assertEqual(a.environments['p1'].votes_count,2)
        self.assertEqual(a.environments['p1'].lifecycle,'CLOSED')
        self.assertIsNone(a.environments['p1'].execution_state)

    def test_budget_shared_by_principal(self):
        b=world('B',{'owner_map':{W1:'team',W2:'team'},'budgets_by_principal':{'team':{'USD':'10'}}})
        self.assertIs(b.agents[W1].account,b.agents[W2].account)
        self.assertEqual(len(b.accounts),2)
        self.assertEqual(sum(x.balances.get('USD',D(0)) for x in b.accounts.values() if x.balances is not None),10)

    def test_missing_versus_declared_zero_budget(self):
        b=world('B',{'owner_map':{W1:'solo'},'budgets_by_principal':{'solo':{'USD':'0'}}})
        self.assertEqual(b.agents[W1].account.balances,{'USD':D(0)})
        self.assertIsNone(b.agents[W2].account.balances)

    def test_bad_budget_keys_or_values(self):
        for scenario in ({'budgets_by_principal':{'ghost':{'USD':'1'}}},
                         {'owner_map':{W1:'solo'},'budgets_by_principal':{'solo':{'USD':'-1'}}},
                         {'owner_map':{W1:'solo'},'budgets_by_principal':{'solo':{}}}):
            with self.assertRaises(InputError):
                world('B',scenario)

    def test_no_unsupported_social_or_behavior_fields(self):
        for key in ('influence_edges','historical_delegations','bribe_strategy','utility_rule'):
            with self.assertRaises(InputError):
                world('B',{key:[]})

    def test_scenario_type_validation(self):
        for config in ([],{'scenario_label':0},{'vp_assignments':{}},{'vp_assignments':['not a record']}):
            with self.assertRaises(InputError):
                world('B',config)

    def test_missing_evidence_is_unverified(self):
        view=world('B').agent_view(W1,'p1')
        self.assertEqual(view['new_action_feasibility'],'UNVERIFIED')
        self.assertIsNone(view['own_state']['vp'])
        self.assertIsNone(view['utility_parameters'])

    def test_declared_vp_never_becomes_vote_or_verified_right(self):
        scenario={'vp_assignments':[dict(wallet_id=W1,snapshot_id='p1',vp='10',components=['6','4'],
                                        network='1',snapshot_block=42,basis='SCENARIO_ASSUMPTION')]}
        b=world('B',scenario)
        self.assertEqual(b.states[W1,'p1'].vp,10)
        self.assertIsNone(b.states[W1,'p1'].choice)
        self.assertEqual(b.environments['p1'].votes_count,0)
        self.assertEqual(b.agent_view(W1,'p1')['new_action_feasibility'],'UNVERIFIED')
        self.assertEqual(b.states[W1,'p1'].vp_basis,'SCENARIO_ASSUMPTION')

    def test_assignment_wrong_block_network_and_claim(self):
        assignment=dict(wallet_id=W1,snapshot_id='p1',vp='10',components=['6','4'],
                        network='1',snapshot_block=42,basis='SCENARIO_ASSUMPTION')
        for key,value in (('snapshot_block',43),('network','137'),('basis','VERIFIED')):
            item=dict(assignment,**{key:value})
            with self.assertRaises(InputError):
                world('B',{'vp_assignments':[item]})

    def test_a_no_overrides(self):
        with self.assertRaises(InputError):
            world('A',{'scenario_label':'override'})

    def test_same_data_seed_export_identical(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as temp:
            root=Path(temp)
            export_initial(world('B',seed=17),root/'one',{})
            export_initial(world('B',seed=17),root/'two',{})
            for p in (root/'one').iterdir():
                self.assertEqual(p.read_bytes(),(root/'two'/p.name).read_bytes())

    def test_actor_roles_not_from_vp(self):
        b=world('B')
        self.assertEqual(len({a.role for a in b.agents.values()}),1)
        self.assertNotIn('ATTACK',next(iter(b.agents.values())).role)


if __name__=='__main__':
    unittest.main()

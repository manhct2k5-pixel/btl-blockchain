"""Interaction oracles, accounting, fairness, and persistent-state regressions."""
from dataclasses import replace
from fractions import Fraction as F
import json
import pytest

from qc2.dynamic import (DynamicDAO, DynamicWorld, Policy, compare_mechanisms,
    comparison_metrics, concentration_metrics, integer_cap, make_world, policy_assessment, validate_network, split_controller)
from qc2.mechanism import Delegation, threshold_tally
from qc2.simulator import Agent, World, split_attacker


def edge(a, b, vp, timestamp=0):
    return Delegation(a, b, F(vp), timestamp, f'{a}:{b}:{timestamp}')


def tiny(seed=1, donor_p=1, receiver_p=1, alternatives=2, threshold=50):
    agents = (Agent('A', 0, donor_p), Agent('B', 5, receiver_p), Agent('C', 5, receiver_p))
    return DynamicWorld(seed, agents, (edge('A', 'B', 100),), ('B', 'C')[:alternatives], threshold, 50, 1., 'B')


@pytest.mark.parametrize('method', ['pro_rata', 'latest_first', 'largest_first'])
def test_integer_cap_returns_exact_sources_and_rounds_remainders(method):
    source = [edge('a', 'r', 51, 1), edge('b', 'r', 49, 2)]
    kept, returned = integer_cap(source, 33, method)
    assert sum(e.vp for e in kept) == 33
    for w in ('a', 'b'):
        assert sum(e.vp for e in source if e.delegator == w) == sum(e.vp for e in kept+returned if e.delegator == w)
    assert all(e.vp.denominator == 1 for e in kept+returned)


@pytest.mark.parametrize('seed', range(5))
@pytest.mark.parametrize('cap', [None, 1, 40000, 400000])
def test_conservation_caps_no_double_count_every_phase(seed, cap):
    sim = DynamicDAO(make_world(seed=seed), Policy(cap_vp=cap))
    owned = sim.owned.copy()
    for _ in range(18):
        snap = sim.step()
        assert sim.owned == owned
        assert sum(n['own_vp'] for n in snap['nodes']) == snap['total_vp']
        assert sum(n['available_vp'] for n in snap['nodes']) == snap['total_vp']
        assert sum(n['cast_vp'] for n in snap['nodes']) <= snap['total_vp']
        assert all(n['delegated_vp'] <= n['own_vp'] for n in snap['nodes'])
        if cap is not None:
            assert all(n['received_vp'] <= cap for n in snap['nodes'])


def test_excess_returns_to_owner_and_not_compulsory_participation():
    sim = DynamicDAO(tiny(), Policy(threshold=50, cap_vp=20, reaction=(0, 0, 1), feedback=False))
    sim.run_round()
    assert sim.rounds[0]['returned_vp'] == 80
    assert sim.rounds[0]['abstained_returned_vp'] == 80
    assert sim.rounds[0]['participating_vp'] == 30
    assert [(e['actor'], e['vp']) for e in sim.events if e['kind'] == 'return'] == [('A', 80)]
    assert sim.owned['A'] == 100


def test_self_vote_can_decline_and_no_alternative_capacity():
    sim = DynamicDAO(tiny(donor_p=0), Policy(threshold=50, cap_vp=20, reaction=(1, 0, 0)))
    sim.run_round()
    assert sim.rounds[0]['participating_vp'] == 30
    sim = DynamicDAO(tiny(alternatives=1), Policy(threshold=50, cap_vp=20, reaction=(0, 1, 0)))
    sim.run_round()
    assert sim.rounds[0]['no_capacity_vp'] == 80
    assert sim.rounds[0]['participating_vp'] == 30
    assert any(e['kind'] == 'no_capacity' for e in sim.events)


def test_shared_capacity_competition_and_overflow():
    w = tiny()
    w = replace(w, agents=(*w.agents, Agent('D', 0, 1)),
                delegations=(*w.delegations, edge('D', 'B', 100)))
    sim = DynamicDAO(w, Policy(threshold=50, cap_vp=30, reaction=(0, 1, 0)))
    sim.run_round()
    assert sum(e.vp for e in sim.edges if e.receiver == 'B') == 30
    assert sum(e.vp for e in sim.edges if e.receiver == 'C') == 30
    assert sim.rounds[0]['no_capacity_vp'] == 140


def test_absent_delegate_causes_trust_withdrawal_and_next_round_effect():
    w = replace(tiny(), forced_absences=((0, 'B'),))
    sim = DynamicDAO(w, Policy(threshold=50, response=1, learning_rate=1))
    sim.run_round()
    assert sim.trust['A']['B'] == 0
    assert sim.history['B'][0]['active'] is False
    sim.run_round()
    assert any(e.receiver == 'C' and e.delegator == 'A' for e in sim.edges)
    assert any(e['kind'] == 'withdraw' and e['actor'] == 'A' for e in sim.events)


def test_no_feedback_is_persistent_not_reinitialized():
    sim = DynamicDAO(tiny(), Policy(threshold=50, cap_vp=30, feedback=False, reaction=(0, 1, 0)))
    sim.run_round(); edges = tuple(sim.edges)
    sim.run(5)
    assert tuple(sim.edges) == edges
    assert [r['returned_vp'] for r in sim.rounds] == [70, 0, 0, 0, 0, 0]
    assert sim.trust['A']['B'] == .5


def test_single_step_round_policy_boundary_and_snapshot_is_detached():
    sim = DynamicDAO(tiny(), Policy(threshold=50))
    snap = sim.step()
    assert sim.phase == 'vote' and sim.round == 0
    snap['nodes'][0]['trust'].clear()
    assert sim.trust['A']
    with pytest.raises(ValueError, match='boundary'):
        sim.set_policy(Policy(threshold=60))
    sim.run_round()
    assert sim.phase == 'allocation' and sim.round == 1
    sim.set_policy(Policy(threshold=60, cap_vp=20))
    assert sim.owned['A'] == 100
    sim.run_round()
    assert sim.rounds[-1]['returned_vp'] == 80
    json.dumps(sim.snapshot(), allow_nan=False)


@pytest.mark.parametrize('edges', [
    [edge('A', 'B', 101)], [edge('A', 'X', 1)], [edge('A', 'A', 1)],
    [edge('A', 'B', 2), edge('B', 'A', 1)], [edge('A', 'B', 1)] * 2,
    [edge('A', 'B', F(1, 2))]])
def test_invalid_network_rejected(edges):
    with pytest.raises(ValueError):
        validate_network({'A':100, 'B':100}, edges)


def test_imported_vp_not_redelegated_transitively():
    w = replace(tiny(), agents=(Agent('A', 0, 1), Agent('B', 0, 1), Agent('C', 0, 1)),
        receivers=('B', 'C'), delegations=(edge('A', 'B', 100), edge('B', 'C', 10)))
    sim = DynamicDAO(w, Policy(threshold=50, feedback=False))
    snap = sim.step()
    nodes = {n['wallet']:n for n in snap['nodes']}
    assert nodes['B']['received_vp'] == nodes['B']['available_vp'] == 100
    assert nodes['C']['received_vp'] == 10


def test_metrics_manual_oracles_and_empty():
    d = concentration_metrics([50, 25, 25])
    assert d == dict(hhi=.375, top1=.5, top3=1., top5=1., nakamoto=2)
    assert concentration_metrics([0, 0])['nakamoto'] is None
    assert concentration_metrics([1, 1])['nakamoto'] == 2
    with pytest.raises(ValueError):
        concentration_metrics([-1])


def test_fixed_ballot_withdrawal_never_reallocates_vp():
    sim = DynamicDAO(tiny(), Policy(threshold=50, feedback=False))
    sim.step(); edges = tuple(sim.edges); sim.step()
    assert sim.rounds[0]['passed'] and sim.rounds[0]['pivotal']
    assert tuple(sim.edges) == edges
    assert sim.ballots['B'][0] == 105


def test_threshold_near_and_far_and_alpha_is_not_cap():
    sim = DynamicDAO(tiny(), Policy(threshold=111, feedback=False))
    sim.run_round(); assert not sim.rounds[0]['passed']
    sim = DynamicDAO(tiny(), Policy(threshold=100, feedback=False))
    sim.run_round(); assert sim.rounds[0]['passed']
    qc1 = DynamicDAO(tiny(), Policy(threshold=50, alpha='1/3', feedback=False))
    qc1.run_round()
    assert not qc1.rounds[0]['passed']
    assert sum(e.vp for e in qc1.edges) == 100


def test_paired_baselines_identical_with_no_op_and_seed_reproducibility():
    w = make_world(seed=812)
    r = compare_mechanisms(w, rounds=8, cap_vp=None, threshold_new=w.threshold, alpha='1')
    assert r == compare_mechanisms(w, rounds=8, cap_vp=None, threshold_new=w.threshold, alpha='1')
    seq = [[{k:v for k,v in row.items() if k != 'mechanism'} for row in r['rounds'] if row['mechanism'] == name]
           for name in ('M0','T_only','Adaptive Delegation','Combined','QC1 reference')]
    assert all(s == seq[0] for s in seq)
    assert {row['reference_whale'] for row in r['rounds']} == {r['config']['reference_whale']}


def test_interaction_ablation_only_removes_edges():
    w = make_world()
    r = compare_mechanisms(w, rounds=8, interactions=False)
    seq = [r for r in r['rounds'] if r['mechanism'] == 'M0']
    assert all(r['ownership_hhi'] == r['available_hhi'] for r in seq)
    assert all(r['network_change_vp'] == 0 for r in seq)


def test_R_undefined_L_and_genuine_relief_are_independent_counts():
    baseline = [dict(round=1, reference_whale='B', passed=True, pivotal=False)]
    candidate = [dict(round=1, reference_whale='B', passed=False, pivotal=True, participation_share=.5, available_hhi=.2)]
    m = comparison_metrics(baseline, candidate, 'test')
    assert m['R'] is None and m['L'] == 1
    assert m['pivotal_change'] == m['new_pivotal'] == m['blocked'] == 1
    assert m['genuine_relief'] == 0
    assert policy_assessment([dict(m,R=.8,L=0)])['status'] == 'insufficient_evidence'


def test_sybil_same_controller_does_not_create_vp_or_independent_ballots():
    w = make_world(outage=False)
    w = split_controller(w, 5)
    sim = DynamicDAO(w, Policy(cap_vp=200000, feedback=False))
    sim.run_round()
    snap = sim.snapshot()
    controlled = [n for n in snap['nodes'] if n['controller'] == w.attacker_receiver]
    assert sum(n['own_vp'] for n in snap['nodes']) == 4000000
    assert len({(n['active'], n['choice']) for n in controlled}) == 1
    assert sim.rounds[0]['controller_cast_hhi'] >= sim.rounds[0]['cast_hhi']


@pytest.mark.parametrize('seed', [3, 12, 36, 59, 91])
def test_aliases_share_preferences_and_attendance_every_round(seed):
    world = split_controller(make_world(seed=seed, outage=True), 5)
    sim = DynamicDAO(world, Policy(cap_vp=200000), record=False)
    sim.run(15)
    aliases = [a.wallet for a in world.agents if a.controller == world.attacker_receiver]
    for r in range(15):
        assert len({(sim.history[w][r]['active'],sim.history[w][r]['choice']) for w in aliases}) == 1


@pytest.mark.parametrize('sign', [-1, 1])
def test_policy_turnout_response_has_both_directions(sign):
    sim = DynamicDAO(tiny(donor_p=.5), Policy(threshold=50, cap_vp=20, participation_response=sign))
    sim.run_round()
    assert (sim.probability['A'] - .5) * sign > 0


@pytest.mark.parametrize('updates', [dict(cap_vp=0),dict(cap_vp=True),dict(alpha=0),dict(response=2),
    dict(learning_rate=float('nan')),dict(reaction=(1,1,1)),dict(threshold=0),dict(participation_response=2)])
def test_invalid_policy_rejected(updates):
    with pytest.raises(ValueError):
        Policy(**updates)


def test_reconcentration_is_possible_and_time_series_is_not_only_final():
    sim = DynamicDAO(make_world(seed=4, topology='dispersed', outage=True), Policy(response=1, learning_rate=1))
    sim.run(30)
    assert any(r['reconcentration_delta'] > 0 for r in sim.rounds)
    assert any(r['network_change_vp'] > 0 for r in sim.rounds)
    assert len(sim.history[next(iter(sim.agents))]) == 30

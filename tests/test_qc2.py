"""Conservation, policy semantics, behaviour and disabled-path regressions."""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as F
import json
from pathlib import Path
import random
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from qc2.mechanism import Delegation, apply_cap, concentration, threshold_tally, validate_reaction
from qc2.simulator import Agent, World, generate_world, legacy_bridge, legacy_simulate, simulate, split_attacker


def config():
    return json.loads((ROOT / 'qc2/config.example.json').read_text(encoding='utf-8'))


def edge(d, r, vp, timestamp=0):
    return Delegation(d, r, F(vp), timestamp, f'{d}:{r}:{timestamp}')


@pytest.mark.parametrize('policy', ['pro_rata', 'latest_first', 'largest_first'])
def test_small_policies(policy):
    source = (edge('A', 'R', 60, 1), edge('B', 'R', 40, 2))
    before = deepcopy(source)
    kept, returned = apply_cap(source, 100, .5, policy)
    assert source == before
    assert sum(e.vp for e in kept) == sum(e.vp for e in returned) == 50
    amounts = defaultdict(F)
    for e in returned:
        amounts[e.delegator] += e.vp
    assert dict(amounts) == {'pro_rata': {'A': 30, 'B': 20},
                             'latest_first': {'A': 10, 'B': 40},
                             'largest_first': {'A': 50}}[policy]


@pytest.mark.parametrize('policy', ['pro_rata', 'latest_first', 'largest_first'])
def test_random_exact_conservation_and_limits(policy):
    rng = random.Random(94)
    for _ in range(25):
        sources = tuple(edge(f'd{i}', f'r{i%5}', rng.randrange(0, 10000), i) for i in range(35))
        kept, returned = apply_cap(sources, 1000, .33, policy)
        totals = defaultdict(F)
        owners_before, owners_after = defaultdict(F), defaultdict(F)
        for e in sources:
            owners_before[e.delegator] += e.vp
        for e in kept:
            totals[e.receiver] += e.vp
        for e in kept + returned:
            owners_after[e.delegator] += e.vp
        assert owners_before == owners_after
        assert all(v <= 330 for v in totals.values())
        assert sum(e.vp for e in kept + returned) == sum(e.vp for e in sources)


def test_deterministic_ties_and_input_order():
    source = (edge('B', 'R', 50, 1), edge('A', 'R', 50, 1))
    for policy in ('latest_first', 'largest_first', 'pro_rata'):
        a = apply_cap(source, 100, .5, policy)
        b = apply_cap(tuple(reversed(source)), 100, .5, policy)
        assert a == b


def test_largest_first_groups_multiple_edges_from_one_donor():
    source = (edge('A','R',40,1), edge('A','R',40,2), edge('B','R',60,3))
    kept, returned = apply_cap(source,100,.5,'largest_first')
    by_owner = defaultdict(F)
    for e in returned:
        by_owner[e.delegator] += e.vp
    assert dict(by_owner) == {'A':80,'B':10}
    assert sum(e.vp for e in kept) == 50


def test_sybil_switch_in_config_expands_the_grid():
    from tools.run_qc2_experiments import configuration_grid
    cfg = config()
    cfg['sybil_enabled'] = True
    grid = configuration_grid(cfg)
    assert {cell[-1] for cell in grid} == {1,2,5}


@pytest.mark.parametrize('fraction', [0, -1, 1.1, 'NaN'])
def test_invalid_fraction(fraction):
    with pytest.raises(ValueError):
        apply_cap([], 100, fraction)


def test_duplicate_ids_rejected():
    e = edge('A', 'R', 10)
    with pytest.raises(ValueError):
        apply_cap([e, e], 100, .5)


def test_probability_validation():
    for values in ([.5,.5,.5], [-.1,.4,.7], [True,0,0], ['NaN',0,1]):
        with pytest.raises(ValueError):
            validate_reaction(values)
    assert sum(validate_reaction([.4,.3,.3])) == 1


def tiny_world(*, both_full=False, donor_active=1):
    agents = (Agent('d', 0, donor_active), Agent('r1', 0, 1), Agent('r2', 0, 1))
    edges = (edge('d','r1',100),) + ((edge('d','r2',100),) if both_full else ())
    return World(1, agents, edges, ('r1','r2'), 100, 1, .6, 'r1')


def test_redelegate_fills_free_capacity_without_losing_vp():
    r = simulate(tiny_world(), 0, delegation_cap=.5, reaction=(0,1,0))
    assert r['redelegated_vp'] == 50
    assert r['participating_vp'] == 100
    assert r['lost_returned_vp'] == 0
    assert r['maximum_received_vp'] == 50


def test_all_receivers_full_becomes_abstention():
    r = simulate(tiny_world(both_full=True), 0, delegation_cap=.2, reaction=(0,1,0))
    assert r['returned_vp'] == r['no_capacity_vp'] == r['lost_returned_vp'] == 160
    assert r['participating_vp'] == 40
    assert r['lost_vp_share'] == .8


def test_self_vote_obeys_agent_probability():
    active = simulate(tiny_world(), 0, delegation_cap=.5, reaction=(1,0,0))
    inactive = simulate(tiny_world(donor_active=0), 0, delegation_cap=.5, reaction=(1,0,0))
    assert active['self_cast_returned_vp'] == 50 and active['lost_returned_vp'] == 0
    assert inactive['self_declined_vp'] == inactive['lost_returned_vp'] == 50


def test_explicit_abstain_accounted_separately():
    r = simulate(tiny_world(), 0, delegation_cap=.5, reaction=(0,0,1))
    assert r['explicit_abstain_vp'] == r['lost_returned_vp'] == 50
    assert r['source_vp'] == 100


def test_qc1_caps_floor_contribution_only():
    ballots = {'yes': (200,'YES'), 'no': (1,'NO')}
    a = threshold_tally(ballots, 100)
    b = threshold_tally(ballots, 100, .25)
    assert a['proposal_passed']
    assert not b['threshold_reached']
    assert b['yes_vp'] == a['yes_vp'] == 200
    assert b['threshold_contribution'] == 25
    equality = threshold_tally({'a':(100,'YES'),'b':(99,'NO')},100)
    tie = threshold_tally({'a':(100,'YES'),'b':(100,'NO')},100)
    assert equality['proposal_passed'] and not tie['proposal_passed']


def test_nakamoto_is_strict_majority_and_empty_is_unknown():
    assert concentration([50,50]) == (.5,2)
    assert concentration([51,49]) == (.51,1)
    assert concentration([]) == (None,None)


@pytest.mark.parametrize('seed', range(30))
def test_30_seed_disabled_matches_reference_exactly(seed):
    cfg = config()
    cfg['world'].update(delegators=120, receivers=104, proposals_per_seed=1)
    world = generate_world(seed, cfg)
    before = deepcopy(world)
    for qc1 in (None,.25):
        reference = legacy_simulate(world,0,qc1)
        assert simulate(world,0,delegation_cap=1,qc1_cap=qc1) == reference
        assert simulate(world,0,delegation_cap=.2,enabled=False,qc1_cap=qc1) == reference
    assert world == before


def test_sybil_conserves_sources_and_controller_vp():
    w = tiny_world()
    for k in (1,2,5):
        split = split_attacker(w,k)
        assert sum(e.vp for e in split.delegations) == 100
        assert sum(a.own_vp for a in split.agents) == 0
        r = simulate(split,0,delegation_cap=.5,reaction=(0,0,1))
        assert r['participating_vp'] == (50 if k==1 else 100)
        assert r['controller_top1_share'] == 1


def test_reproducible_and_no_reaction_leaks_to_baseline():
    w = tiny_world()
    a = simulate(w,0,delegation_cap=.5)
    assert a == simulate(w,0,delegation_cap=.5)
    assert simulate(w,0,delegation_cap=1,reaction=(1,0,0)) == simulate(w,0,delegation_cap=1,reaction=(0,0,1))


def test_legacy_bridge_30_real_core_seeds():
    sys.path.insert(0,str(ROOT/'research/chapter4/dao_risk_simulator'))
    import service
    for seed in range(30):
        request = service.build_scenario('SWITCH',seed)
        cfg = request['config']
        before = deepcopy(cfg)
        direct = service.audited_simulate(cfg)
        assert legacy_bridge(cfg,service.audited_simulate,enabled=False,delegation_cap=.2) == direct
        assert legacy_bridge(cfg,service.audited_simulate,enabled=True,delegation_cap=1) == direct
        assert before == cfg
    with pytest.raises(ValueError,match='explicit delegation'):
        legacy_bridge(cfg,service.audited_simulate,enabled=True,delegation_cap=.5)

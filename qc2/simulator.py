"""Explicit synthetic delegation-network ABM, using paired deterministic streams.

Historical retained total VP cannot identify donor edges. This extension therefore
declares those edges and behaviour probabilities instead of fabricating a replay.
"""
from collections import defaultdict
from dataclasses import dataclass, replace
from fractions import Fraction as F
from functools import lru_cache
import hashlib
import json
import random

from .mechanism import Delegation, apply_cap, cap_amount, concentration, number, threshold_tally, validate_reaction


@dataclass(frozen=True)
class Agent:
    wallet: str
    own_vp: int
    participation_probability: float
    reputation: float = 1.0
    controller: str = ''


@dataclass(frozen=True)
class World:
    seed: int
    agents: tuple
    delegations: tuple
    receivers: tuple
    threshold: int
    proposal_count: int
    yes_probability: float
    attacker_receiver: str


def stream(seed, *keys):
    value = json.dumps([seed, *keys], separators=(',', ':'))
    return random.Random(int(hashlib.sha256(value.encode()).hexdigest(), 16))


def uniform(seed, *keys):
    return stream(seed, *keys).random()


def allocate(total, weights):
    """Integer largest-remainder allocation: no new VP from float rounding."""
    denominator = sum(F(str(x)) for x in weights)
    if denominator <= 0:
        raise ValueError('Allocation weights must have positive sum')
    exact = [F(str(w)) * total / denominator for w in weights]
    values = [v.numerator // v.denominator for v in exact]
    remaining = total - sum(values)
    order = sorted(range(len(values)), key=lambda i: (-(exact[i] - values[i]), i))
    for i in order[:remaining]:
        values[i] += 1
    return values


def generate_world(seed, config):
    cfg = config['world']
    n, d = cfg['delegators'], cfg['receivers']
    if type(n) is not int or type(d) is not int or not n >= d >= 6:
        raise ValueError('Require delegators >= receivers >= 6')
    for field in ('delegated_share', 'yes_probability', 'self_vote_probability', 'receiver_vote_probability'):
        if not 0 <= number(cfg[field]) <= 1:
            raise ValueError(field + ' outside [0,1]')
    total, threshold = cfg['total_vp'], cfg['proposal_threshold']
    if type(total) is not int or type(threshold) is not int or total <= 0 or threshold <= 0:
        raise ValueError('World VP and proposal threshold must be positive integers')
    if type(cfg['proposals_per_seed']) is not int or cfg['proposals_per_seed'] <= 0:
        raise ValueError('proposals_per_seed must be positive')
    rng = stream(seed, 'initialization')
    delegated = round(total * number(cfg['delegated_share']))
    own = total - delegated
    # Top five sum to 57%; largest is 18.2%. These are user-supplied aggregate
    # targets, not verified identities, edges, historical snapshots or fit results.
    receiver_weights = [F('0.182')] + [F('0.097')] * 4
    tail = [rng.uniform(0.5, 1.5) for _ in range(d - 5)]
    receiver_weights += [F('0.43') * F(str(x)) / sum(F(str(v)) for v in tail) for x in tail]
    receiver_totals = allocate(delegated, receiver_weights)
    recipient_own_total = own // 10
    recipient_own = allocate(recipient_own_total, [rng.lognormvariate(0, 0.7) for _ in range(d)])
    donor_own = allocate(own - recipient_own_total, [rng.lognormvariate(0, 1) for _ in range(n)])
    receivers = tuple(f'receiver_{i:03d}' for i in range(d))
    donors = tuple(f'donor_{i:04d}' for i in range(n))
    agents = tuple(Agent(w, vp, float(cfg['receiver_vote_probability']), 1, w)
                   for w, vp in zip(receivers, recipient_own)) + tuple(
                       Agent(w, vp, float(cfg['self_vote_probability']), 1, w) for w, vp in zip(donors, donor_own))
    assignments = list(range(d)) + rng.choices(range(d), weights=[float(v) for v in receiver_weights], k=n-d)
    grouped = defaultdict(list)
    for i, receiver in enumerate(assignments):
        grouped[receiver].append(i)
    edges = []
    for r, indices in sorted(grouped.items()):
        pieces = allocate(receiver_totals[r], [rng.lognormvariate(0, 0.8) for _ in indices])
        for i, vp in zip(indices, pieces):
            edges.append(Delegation(donors[i], receivers[r], F(vp), rng.randrange(1, 1000000), f'edge_{i:04d}'))
    assert sum(a.own_vp for a in agents) + sum(e.vp for e in edges) == total
    return World(seed, agents, tuple(edges), receivers, threshold, cfg['proposals_per_seed'],
                 float(cfg['yes_probability']), receivers[0])


def split_attacker(world, k=1):
    if type(k) is not int or k not in (1, 2, 5):
        raise ValueError('Sybil k must be 1, 2 or 5')
    if k == 1:
        return world
    attacker = next(a for a in world.agents if a.wallet == world.attacker_receiver)
    aliases = tuple(attacker.wallet + f'_alias_{i}' for i in range(k))
    owned = allocate(attacker.own_vp, [1] * k)
    agents = tuple(a for a in world.agents if a.wallet != attacker.wallet) + tuple(
        replace(attacker, wallet=alias, own_vp=vp, controller=attacker.controller or attacker.wallet)
        for alias, vp in zip(aliases, owned))
    edges = []
    for edge in world.delegations:
        if edge.receiver != attacker.wallet:
            edges.append(edge)
        else:
            edges.extend(replace(edge, receiver=alias, vp=edge.vp / k, edge_id=edge.edge_id + f':{i}')
                         for i, alias in enumerate(aliases))
    return replace(world, agents=agents, delegations=tuple(edges),
                   receivers=tuple(r for r in world.receivers if r != attacker.wallet) + aliases)


@lru_cache(maxsize=256)
def behaviour(world, proposal):
    # This module's declared Bernoulli profiles are needed because the original
    # utility-based behaviour core has no universal participation probability.
    active, choice = {}, {}
    for agent in world.agents:
        controller = agent.controller or agent.wallet
        active[agent.wallet] = uniform(world.seed, proposal, controller, 'participate') < agent.participation_probability
        choice[agent.wallet] = 'YES' if uniform(world.seed, proposal, controller, 'choice') < world.yes_probability else 'NO'
    return active, choice


@lru_cache(maxsize=256)
def base_ballots(world, proposal):
    active, choices = behaviour(world, proposal)
    weights = defaultdict(F)
    for agent in world.agents:
        weights[agent.wallet] += agent.own_vp
    for edge in world.delegations:
        weights[edge.receiver] += edge.vp
    return {w: (vp, choices[w]) for w, vp in weights.items() if active[w] and vp > 0}


@lru_cache(maxsize=256)
def legacy_simulate(world, proposal, qc1_cap=None):
    """The unchanged delegation-extension reference, before applying QC2."""
    ballots = base_ballots(world, proposal)
    return metrics(world, ballots, qc1_cap, F(), F(), F(), F(), F(), F(), F())


def legacy_bridge(config, original_runner, *, enabled=False, delegation_cap=1):
    """Exact no-op route to the original simulator; never consumes random draws.

    The attack-core schema has no donor graph. Enabled QC2 must use explicit
    World input rather than guessing donors from total historical VP.
    """
    if not enabled or number(delegation_cap) == 1:
        return original_runner(config)
    raise ValueError('QC2 requires explicit delegation World; use project.py qc2')


@lru_cache(maxsize=128)
def prepared(world, fraction, policy, enabled):
    return apply_cap(world.delegations, world.threshold, fraction, policy, enabled)


def simulate(world, proposal, *, delegation_cap=1, return_policy='pro_rata',
             reaction=(0.4, 0.3, 0.3), qc1_cap=None, enabled=True):
    reaction = validate_reaction(reaction)
    limit = cap_amount(world.threshold, delegation_cap, enabled)
    if limit is None:
        return legacy_simulate(world, proposal, qc1_cap).copy()
    kept, returns = prepared(world, number(delegation_cap), return_policy, enabled)
    active, choices = behaviour(world, proposal)
    agents = {a.wallet: a for a in world.agents}
    received, donor_returned = defaultdict(F), defaultdict(F)
    for edge in kept:
        received[edge.receiver] += edge.vp
    for edge in returns:
        donor_returned[edge.delegator] += edge.vp
    weights = defaultdict(F, {a.wallet: F(a.own_vp) for a in world.agents})
    returned = sum(donor_returned.values(), F())
    self_cast = redelegated = redelegated_cast = explicit_abstain = no_capacity = self_declined = F()
    # Seeded shuffle avoids giving lexical wallet order permanent access priority.
    ordered = sorted(donor_returned)
    stream(world.seed, proposal, 'return-order').shuffle(ordered)
    for donor in ordered:
        amount = donor_returned[donor]
        u = uniform(world.seed, proposal, donor, 'reaction')
        if u < float(reaction[0]):
            if active[donor]:
                weights[donor] += amount
                self_cast += amount
            else:
                self_declined += amount
        elif u < float(reaction[0] + reaction[1]):
            # Sampling is over receivers, not sources. Fill a selected receiver
            # partially if necessary, then route the remainder without recursion.
            step = 0
            while amount > 0:
                candidates = [w for w in sorted(world.receivers) if received[w] < limit and w != donor]
                if not candidates:
                    no_capacity += amount
                    break
                reputation = [agents[w].reputation for w in candidates]
                if any(not 0 <= r < float('inf') for r in reputation):
                    raise ValueError('Reputation must be finite nonnegative')
                if not sum(reputation):
                    reputation = [1] * len(candidates)
                receiver = stream(world.seed, proposal, donor, 'redelegate', step).choices(candidates, weights=reputation)[0]
                moved = min(amount, limit - received[receiver])
                received[receiver] += moved
                amount -= moved
                redelegated += moved
                if active[receiver]:
                    redelegated_cast += moved
                step += 1
        else:
            explicit_abstain += amount
    for receiver, amount in received.items():
        weights[receiver] += amount
    assert all(amount <= limit for amount in received.values())
    assert returned == self_cast + self_declined + redelegated + explicit_abstain + no_capacity
    ballots = {w: (vp, choices[w]) for w, vp in weights.items() if active[w] and vp > 0}
    lost = returned - self_cast - redelegated_cast
    return metrics(world, ballots, qc1_cap, returned, lost, self_cast, redelegated,
                   explicit_abstain, no_capacity, self_declined,
                   redelegated_uncast=redelegated - redelegated_cast,
                   maximum_received=max(received.values(), default=F()))


def metrics(world, ballots, qc1_cap, returned, lost, self_cast, redelegated, explicit_abstain,
            no_capacity, self_declined, redelegated_uncast=F(), maximum_received=None):
    total_delegated = sum((e.vp for e in world.delegations), F())
    top1, nakamoto = concentration(vp for vp, _ in ballots.values())
    participating = sum((vp for vp, _ in ballots.values()), F())
    total_source = sum(a.own_vp for a in world.agents) + total_delegated
    tally = threshold_tally(ballots, world.threshold, qc1_cap)
    controllers = defaultdict(F)
    by_agent = {a.wallet: a for a in world.agents}
    for w, (vp, _) in ballots.items():
        controllers[by_agent[w].controller or w] += vp
    owner_top1, owner_nakamoto = ((top1, nakamoto) if len(controllers) == len(ballots)
                                 else concentration(controllers.values()))
    row = dict(top1_share=top1, nakamoto=nakamoto, controller_top1_share=owner_top1,
               controller_nakamoto=owner_nakamoto, participating_vp=float(participating),
               participation_share=float(participating / total_source),
               threshold_reached=int(tally['threshold_reached']), proposal_passed=int(tally['proposal_passed']),
               yes_vp=float(tally['yes_vp']), no_vp=float(tally['no_vp']),
               threshold_contribution=float(tally['threshold_contribution']),
               returned_vp=float(returned), self_cast_returned_vp=float(self_cast),
               redelegated_vp=float(redelegated), explicit_abstain_vp=float(explicit_abstain),
               no_capacity_vp=float(no_capacity), self_declined_vp=float(self_declined),
               redelegated_uncast_vp=float(redelegated_uncast), lost_returned_vp=float(lost),
               lost_vp_share=float(lost / total_source),
               returned_loss_rate=float(lost / returned) if returned else None,
               min_attack_cost=None, min_attack_cost_status='NOT_IDENTIFIED_NO_OPTIMIZATION_OR_PRICE_MODEL',
               maximum_received_vp=float(maximum_received) if maximum_received is not None else None,
               source_vp=float(total_source), delegated_vp=float(total_delegated))
    return row

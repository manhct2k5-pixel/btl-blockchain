"""Persistent, single-hop QC2 extension. VP is integer, owned, and never forwarded.

Synthetic behavioural assumptions are deliberately shared by all policy arms.
Random numbers are addressed by (seed, round, controller, purpose), not draw order.
"""
from collections import defaultdict
from dataclasses import asdict, dataclass, replace
from fractions import Fraction as F
import math
import hashlib
import json

from .mechanism import Delegation, apply_cap, concentration, number, threshold_tally, validate_reaction
from .simulator import World, allocate, generate_world, stream, uniform


@dataclass(frozen=True)
class Policy:
    name: str = 'Adaptive Delegation'
    threshold: int = 1000000
    cap_vp: int | None = None
    alpha: str = '1'
    response: float = .4
    learning_rate: float = .3
    feedback: bool = True
    interactions: bool = True
    reaction: tuple = (.4, .3, .3)
    participation_response: float = 0.
    return_policy: str = 'pro_rata'

    def __post_init__(self):
        if type(self.threshold) is not int or self.threshold <= 0:
            raise ValueError('threshold must be a positive integer')
        if self.cap_vp is not None and (type(self.cap_vp) is not int or self.cap_vp <= 0):
            raise ValueError('cap_vp must be a positive integer or None')
        if not 0 < number(self.alpha) <= 1:
            raise ValueError('Alpha_QC1 must be in (0,1]')
        for field in ('response', 'learning_rate'):
            if not 0 <= number(getattr(self, field)) <= 1:
                raise ValueError(field + ' must be in [0,1]')
        if not -1 <= number(self.participation_response) <= 1:
            raise ValueError('participation_response must be in [-1,1]')
        if self.return_policy not in ('pro_rata', 'latest_first', 'largest_first'):
            raise ValueError('Invalid return policy')
        if type(self.feedback) is not bool or type(self.interactions) is not bool:
            raise ValueError('Ablation switches must be boolean')
        validate_reaction(self.reaction)


@dataclass(frozen=True)
class DynamicWorld(World):
    forced_absences: tuple = ()  # (zero-based round, wallet), exogenous and paired
    topology: str = 'custom'


def make_world(seed=2026, donors=24, receivers=8, total_vp=4000000,
               threshold=1000000, participation=.65, topology='concentrated', outage=True):
    if type(seed) is not int or type(outage) is not bool:
        raise ValueError('Require integer seed and boolean outage')
    if topology not in ('concentrated', 'dispersed'):
        raise ValueError('Unknown topology')
    if not 0 <= number(participation) <= 1:
        raise ValueError('participation must be in [0,1]')
    cfg = dict(world=dict(total_vp=total_vp, proposal_threshold=threshold,
        delegated_share=.70, receivers=receivers, delegators=donors,
        self_vote_probability=participation, receiver_vote_probability=participation,
        yes_probability=.72, proposals_per_seed=50))
    base = generate_world(seed, cfg)
    # Reuse QC2's population and original source ownership, change only topology.
    if topology == 'concentrated':
        edges = tuple(replace(e, receiver=base.receivers[0]) if i % 4 != 0 else e
                      for i, e in enumerate(base.delegations))
    else:
        edges = tuple(replace(e, receiver=base.receivers[i % receivers])
                      for i, e in enumerate(sorted(base.delegations, key=lambda e: e.delegator)))
    return DynamicWorld(**{**base.__dict__, 'delegations': edges},
        forced_absences=tuple((r, base.receivers[0]) for r in (1, 2, 3)) if outage else (),
        topology=topology)


def split_controller(world, k=1):
    """Integer-VP Sybil stress; same controller draws, same source for every part."""
    if type(k) is not int or k not in (1, 2, 5):
        raise ValueError('Sybil k must be 1, 2 or 5')
    if k == 1:
        return world
    target = world.attacker_receiver
    agent = next(a for a in world.agents if a.wallet == target)
    aliases = tuple(f'{target}_alias_{i}' for i in range(k))
    agents = tuple(a for a in world.agents if a.wallet != target) + tuple(
        replace(agent, wallet=w, own_vp=vp, controller=agent.controller or target)
        for w, vp in zip(aliases, allocate(agent.own_vp, [1]*k)))
    edges = []
    for e in world.delegations:
        if e.delegator == target:
            raise ValueError('Sybil fixture requires target not to delegate its own VP')
        if e.receiver != target:
            edges.append(e)
        else:
            edges.extend(replace(e, receiver=w, vp=F(vp), edge_id=e.edge_id+f':sybil:{i}')
                for i, (w, vp) in enumerate(zip(aliases, allocate(int(e.vp), [1]*k))) if vp)
    absences = tuple((r, alias) for r, w in getattr(world, 'forced_absences', ())
                     for alias in (aliases if w == target else (w,)))
    return replace(world, agents=agents, delegations=tuple(edges),
        receivers=tuple(w for w in world.receivers if w != target)+aliases, forced_absences=absences)


def concentration_metrics(weights):
    values = sorted((v if type(v) is int else number(v) for v in weights), reverse=True)
    if any(v < 0 for v in values):
        raise ValueError('Negative VP')
    total = sum(values)
    if not total:
        return dict(hhi=None, top1=None, top3=None, top5=None, nakamoto=None)
    running = 0
    for nakamoto, value in enumerate(values, 1):
        running += value
        if running * 2 > total:
            break
    return dict(hhi=float(sum(v*v for v in values) / (total*total)), top1=float(values[0]/total),
                top3=float(sum(values[:3]) / total), top5=float(sum(values[:5]) / total),
                nakamoto=nakamoto)


def validate_network(owned, edges, receivers=None, cap_vp=None):
    """Reject invalid imports before mutation; single-hop source ownership only."""
    if not owned or any(type(v) is not int or v < 0 for v in owned.values()) or sum(owned.values()) <= 0:
        raise ValueError('Ownership must be nonnegative integer VP with positive total')
    sent, received, graph = defaultdict(int), defaultdict(int), defaultdict(set)
    ids = set()
    for e in edges:
        if (e.edge_id in ids or e.delegator not in owned or e.receiver not in owned
                or e.delegator == e.receiver or e.vp <= 0 or e.vp.denominator != 1):
            raise ValueError('Invalid, duplicate, self, or fractional edge')
        if receivers is not None and e.receiver not in receivers:
            raise ValueError('Unknown delegate')
        ids.add(e.edge_id)
        sent[e.delegator] += int(e.vp)
        received[e.receiver] += int(e.vp)
        graph[e.delegator].add(e.receiver)
    if any(v > owned[w] for w, v in sent.items()):
        raise ValueError('Delegation exceeds original ownership')
    if cap_vp is not None and any(v > cap_vp for v in received.values()):
        raise ValueError('Incoming delegation exceeds cap')
    # Kahn's algorithm avoids recursion limits on imported large graphs.
    indegree = dict.fromkeys(owned, 0)
    for dests in graph.values():
        for dest in dests:
            indegree[dest] += 1
    todo = [w for w, n in indegree.items() if n == 0]
    visited = 0
    while todo:
        w = todo.pop(); visited += 1
        for dest in graph[w]:
            indegree[dest] -= 1
            if indegree[dest] == 0:
                todo.append(dest)
    if visited != len(owned):
        raise ValueError('Delegation cycle')
    available = {w: v - sent[w] + received[w] for w, v in owned.items()}
    if sum(available.values()) != sum(owned.values()):
        raise ValueError('VP conservation violation')
    return available


def integer_cap(edges, limit, policy):
    """Reuse QC2 exact cap, apportion sub-VP remainders without changing owners.

    QC2's fraction=1 sentinel means disabled. Passing 1/2 of a 2*C_D
    reference here expresses an absolute cap without tying it to proposal T.
    """
    kept, _ = apply_cap(edges, 2 * limit, F(1, 2), policy)
    groups = defaultdict(list)
    for e in kept:
        groups[e.receiver].append(e)
    amounts = {}
    for receiver, group in groups.items():
        floors = {e.edge_id: int(e.vp) for e in group}
        extra = int(sum((e.vp for e in group), F())) - sum(floors.values())
        order = sorted(group, key=lambda e: (-(e.vp - int(e.vp)), e.edge_id))
        for e in order[:extra]:
            floors[e.edge_id] += 1
        amounts.update(floors)
    retained, returned = [], []
    for e in edges:
        amount = amounts.get(e.edge_id, 0)
        if amount:
            retained.append(replace(e, vp=F(amount)))
        if e.vp > amount:
            returned.append(replace(e, vp=e.vp - amount))
    return retained, returned


class DynamicDAO:
    def __init__(self, world, policy, record=True):
        self.world, self.policy, self.record = world, policy, record
        self.agents = {a.wallet: a for a in world.agents}
        if len(self.agents) != len(world.agents) or len(set(world.receivers)) != len(world.receivers):
            raise ValueError('Duplicate agent/delegate IDs')
        if any(w not in self.agents for w in world.receivers):
            raise ValueError('Unknown receiver')
        if any(type(a.own_vp) is not int or a.own_vp < 0 for a in world.agents):
            raise ValueError('Invalid original VP')
        if not 0 <= number(world.yes_probability) <= 1:
            raise ValueError('Invalid vote probability')
        for a in world.agents:
            if not 0 <= number(a.participation_probability) <= 1:
                raise ValueError('Invalid participation probability')
        # QC2 World stores nondelegated own VP separately from edge-owned VP.
        self.owned = {a.wallet: a.own_vp for a in world.agents}
        for e in world.delegations:
            if e.delegator not in self.owned:
                raise ValueError('Unknown source owner')
            self.owned[e.delegator] += int(e.vp)
        available = validate_network(self.owned, world.delegations, world.receivers)
        self.total_vp = sum(self.owned.values())
        whale = max(available, key=lambda w: (available[w], w))
        self.reference_whale = whale if available[whale] * 10 >= self.total_vp else None
        self.edges = list(world.delegations) if policy.interactions else []
        self.round, self.phase = 0, 'allocation'
        self.trust = {w: {r: .5 for r in world.receivers if r != w} for w in self.agents}
        self.probability = {w: float(a.participation_probability) for w, a in self.agents.items()}
        self.history = {w: [] for w in self.agents}
        self.reputation = dict.fromkeys(world.receivers, .5)
        self.events, self.rounds = [], []
        self.active, self.choices, self.ballots = {}, {}, {}
        self._previous_edges = self._edge_map()
        self._previous_top1 = concentration_metrics(available.values())['top1']
        self._suppressed = defaultdict(int)
        self._returned_owner = defaultdict(int)
        self._stats = {}

    def _u(self, wallet, purpose, *keys):
        controller = self.agents[wallet].controller or wallet
        payload = json.dumps([self.world.seed, self.round, controller, purpose, *keys], separators=(',', ':'))
        return int.from_bytes(hashlib.sha256(payload.encode()).digest()[:8], 'big') / 2**64

    def _event(self, kind, actor, target='', vp=0, reason=''):
        if self.record:
            self.events.append(dict(round=self.round + 1, phase=self.phase, kind=kind,
                actor=actor, target=target, vp=int(vp), reason=reason))

    def _edge_map(self):
        result = defaultdict(int)
        for e in self.edges:
            result[(e.delegator, e.receiver)] += int(e.vp)
        return dict(result)

    def _received(self):
        result = defaultdict(int)
        for e in self.edges:
            result[e.receiver] += int(e.vp)
        return result

    def _can_link(self, donor, receiver):
        if donor not in self.world.receivers:
            return True  # only registered receivers can have incoming edges
        graph = defaultdict(list)
        for e in self.edges:
            graph[e.delegator].append(e.receiver)
        todo, seen = [receiver], set()
        while todo:
            w = todo.pop()
            if w == donor:
                return False
            if w not in seen:
                seen.add(w); todo.extend(graph[w])
        return True

    def _redelegate(self, donor, amount, excluded=()):
        """Seeded queue + weighted candidate order, finite capacity is shared."""
        received = self._received()
        candidates = [r for r in self.world.receivers if r != donor and r not in excluded
            and (self.policy.cap_vp is None or received[r] < self.policy.cap_vp)
            and self._can_link(donor, r)]
        # Exponential races: reputation/trust affect popularity, never wallet size.
        candidates.sort(key=lambda r: -math.log(max(self._u(donor, 'candidate', r), 1e-15)) /
                        max(.05, self.trust[donor].get(r, .5) + self.reputation[r]))
        for receiver in candidates:
            space = amount if self.policy.cap_vp is None else self.policy.cap_vp - received[receiver]
            moved = min(amount, space)
            if moved <= 0:
                continue
            key = f'{donor}->{receiver}'
            old = next((e for e in self.edges if e.delegator == donor and e.receiver == receiver), None)
            if old:
                self.edges.remove(old)
                self.edges.append(replace(old, vp=old.vp + moved))
            else:
                # Imported edge IDs are arbitrary, so reserve a separate namespace.
                self.edges.append(Delegation(donor, receiver, F(moved), self.round, 'dynamic:' + key))
            amount -= moved; received[receiver] += moved
            self._stats['redelegated_vp'] += moved
            self._event('redelegate', donor, receiver, moved, 'Chosen alternative with remaining capacity')
            if not amount:
                break
        return amount

    def set_policy(self, policy):
        if self.phase != 'allocation':
            raise ValueError('Policy changes require next pre-snapshot allocation boundary')
        if policy.interactions != self.policy.interactions:
            raise ValueError('Interaction ablation must be selected at initialization')
        self.policy = policy
        self._event('policy_change', 'DAO', vp=policy.cap_vp or 0,
                    reason='Policy committed before next voting snapshot')

    def _allocation(self):
        self._stats = dict(returned_vp=0, redelegated_vp=0, abstained_returned_vp=0,
                           no_capacity_vp=0, switches=0)
        self._suppressed = defaultdict(int); self._returned_owner = defaultdict(int)
        self.active, self.choices, self.ballots = {}, {}, {}
        before = self._edge_map()
        # Review only previously observed behaviour. Never inspect future attendance.
        if self.round and self.policy.feedback and self.policy.interactions:
            withdraw = []
            for e in self.edges:
                trust = self.trust[e.delegator].get(e.receiver, .5)
                chance = self.policy.response * (1 - trust)
                if self._u(e.delegator, 'review', e.receiver) < chance:
                    withdraw.append(e)
            for e in withdraw:
                self.edges.remove(e)
                self._event('withdraw', e.delegator, e.receiver, e.vp, 'Review of observed delegate reliability')
                self._stats['switches'] += 1
            for e in sorted(withdraw, key=lambda e: self._u(e.delegator, 'review_order', e.edge_id)):
                self._redelegate(e.delegator, int(e.vp), excluded=(e.receiver,))
            # Some currently self-held VP can enter the network again: concentration
            # may rise as well as fall. Same rule in capped and uncapped arms.
            available_own = self.owned.copy()
            for e in self.edges:
                available_own[e.delegator] -= int(e.vp)
            for w in sorted(self.agents, key=lambda w: self._u(w, 'entry_order')):
                if w in self.world.receivers or available_own[w] <= 0:
                    continue
                if self._u(w, 'entry') < .1 * self.policy.response:
                    self._redelegate(w, available_own[w])
        if self.policy.cap_vp is not None and self.policy.interactions:
            received_before = self._received()
            for w, vp in received_before.items():
                if vp > self.policy.cap_vp:
                    self._event('over_capacity', w, vp=vp-self.policy.cap_vp, reason='Incoming delegation exceeds C_D')
            self.edges, returned = integer_cap(self.edges, self.policy.cap_vp, self.policy.return_policy)
            grouped = defaultdict(int)
            for e in returned:
                grouped[e.delegator] += int(e.vp)
                self._event('return', e.delegator, e.receiver, e.vp, 'Excess returned to original owner before snapshot')
            p_self, p_redelegate, _ = validate_reaction(self.policy.reaction)
            for w in sorted(grouped, key=lambda w: self._u(w, 'return_order')):
                amount = grouped[w]
                self._returned_owner[w] = amount
                self._stats['returned_vp'] += amount
                u = self._u(w, 'reaction')
                if u < p_self:
                    self._event('self_vote_option', w, vp=amount, reason='May self-vote, subject to participation draw')
                elif u < p_self + p_redelegate:
                    remaining = self._redelegate(w, amount)
                    if remaining:
                        self._stats['no_capacity_vp'] += remaining
                        self._suppressed[w] += remaining
                        self._event('no_capacity', w, vp=remaining, reason='All eligible alternatives full; VP retained uncast')
                else:
                    self._suppressed[w] += amount
                    self._stats['abstained_returned_vp'] += amount
                    self._event('abstain', w, vp=amount, reason='Owner chooses not to cast returned VP this round')
        available = validate_network(self.owned, self.edges, self.world.receivers, self.policy.cap_vp)
        after = self._edge_map()
        self._stats['network_change_vp'] = sum(abs(after.get(k, 0)-before.get(k, 0)) for k in before.keys() | after.keys()) / 2
        self._event('snapshot', 'DAO', vp=self.total_vp, reason='Allocation frozen; no changes until next proposal')
        self._available = available

    def _vote(self):
        interest = .8 + .4 * uniform(self.world.seed, self.round, 'proposal', 'interest')
        proposal_type = ('draft', 'governance', 'poi')[self.round % 3]
        forced = set(getattr(self.world, 'forced_absences', ()))
        for w in self.agents:
            p = min(1., max(0., self.probability[w] * interest))
            self.active[w] = self._u(w, 'participate') < p and (self.round, w) not in forced
            # Stable preferences + a shared proposal climate, independent of VP size.
            inclination = .8 * self.world.yes_probability + .2 * uniform(self.world.seed, self.agents[w].controller or w, 'inclination')
            self.choices[w] = 'YES' if self._u(w, 'choice') < inclination else 'NO'
            weight = int(self._available[w]) - self._suppressed[w]
            if weight < 0:
                raise ValueError('Suppressed amount exceeds self-held VP')
            if self.active[w] and weight > 0:
                self.ballots[w] = (weight, self.choices[w])
            if w in self.world.receivers and not self.active[w]:
                self._event('absent', w, vp=self._available[w], reason='Delegate did not participate in this proposal')
        tally = threshold_tally(self.ballots, self.policy.threshold, self.policy.alpha)
        without = {w: b for w, b in self.ballots.items() if w != self.reference_whale}
        withdrawn = threshold_tally(without, self.policy.threshold, self.policy.alpha)
        participating = sum(v for v, _ in self.ballots.values())
        received = self._received()
        measures = {}
        for prefix, values in [('ownership', self.owned.values()), ('available', self._available.values()),
                               ('cast', [v for v, _ in self.ballots.values()]), ('received', received.values())]:
            measures.update({prefix + '_' + k: v for k, v in concentration_metrics(values).items()})
        controllers = defaultdict(int)
        for w, (vp, _) in self.ballots.items():
            controllers[self.agents[w].controller or w] += vp
        measures.update({'controller_cast_' + k: v for k, v in concentration_metrics(controllers.values()).items()})
        row = dict(round=self.round + 1, proposal_type=proposal_type, interest=interest,
            threshold=self.policy.threshold, passed=bool(tally['proposal_passed']),
            pivotal=bool(tally['proposal_passed'] != withdrawn['proposal_passed']) if self.reference_whale else False,
            without_whale_passed=bool(withdrawn['proposal_passed']), reference_whale=self.reference_whale,
            yes_vp=float(tally['yes_vp']), no_vp=float(tally['no_vp']), threshold_contribution=float(tally['threshold_contribution']),
            participating_vp=participating, participation_share=participating/self.total_vp,
            wallet_participation=len(self.ballots)/len(self.agents),
            active_delegates=sum(self.active[w] and received[w] > 0 for w in self.world.receivers),
            uncast_vp=self.total_vp-participating, **self._stats, **measures)
        row['reconcentration_delta'] = measures['available_top1'] - self._previous_top1
        self._previous_top1 = measures['available_top1']
        self.rounds.append(row)
        self._event('tally', 'DAO', vp=participating, reason='Passed' if row['passed'] else 'Rejected')

    def _feedback(self):
        for w in self.agents:
            self.history[w].append(dict(round=self.round+1, active=self.active[w], choice=self.choices[w],
                                        cast_vp=self.ballots.get(w, (0, ''))[0]))
        if not self.policy.feedback:
            return
        lr = self.policy.learning_rate
        for receiver in self.world.receivers:
            observed = float(self.active[receiver])
            self.reputation[receiver] += lr * (observed-self.reputation[receiver])
        edge_map = self._edge_map()
        for donor, receiver in sorted(edge_map):
            old = self.trust[donor][receiver]
            new = old + lr * (float(self.active[receiver])-old)
            self.trust[donor][receiver] = new
            self._event('trust', donor, receiver, edge_map[(donor,receiver)],
                        f'Observed attendance; trust {old:.3f} -> {new:.3f}')
        # Policy-sensitive turnout can improve or deteriorate. It is an assumption,
        # not fitted evidence; exposure uses only this owner's actually returned VP.
        for w, returned in self._returned_owner.items():
            exposure = returned / max(1, self.owned[w])
            self.probability[w] = min(1., max(0., self.probability[w] +
                self.policy.participation_response * exposure * (1-self.probability[w]) * .1))

    def step(self):
        if self.phase == 'allocation':
            self._allocation(); self.phase = 'vote'
        elif self.phase == 'vote':
            self._vote(); self.phase = 'feedback'
        else:
            self._feedback(); self.round += 1; self.phase = 'allocation'
        if self.record:
            return self.snapshot()

    def run_round(self):
        target = self.round + 1
        while self.round < target:
            self.step()
        return self.rounds[-1]

    def run(self, rounds=30):
        if type(rounds) is not int or rounds < 0:
            raise ValueError('rounds must be a nonnegative integer')
        for _ in range(rounds):
            self.run_round()
        return self.rounds

    def snapshot(self):
        available = validate_network(self.owned, self.edges, self.world.receivers)
        sent, received = defaultdict(int), self._received()
        for e in self.edges:
            sent[e.delegator] += int(e.vp)
        nodes = []
        for w, a in self.agents.items():
            nodes.append(dict(wallet=w, controller=a.controller or w, own_vp=self.owned[w],
                delegated_vp=sent[w], received_vp=received[w], available_vp=int(available[w]),
                cast_vp=self.ballots.get(w, (0, ''))[0],
                capacity_remaining=None if self.policy.cap_vp is None else max(0, self.policy.cap_vp-received[w]),
                probability=self.probability[w], trust=self.trust[w].copy(), history=[h.copy() for h in self.history[w]],
                candidates=list(self.trust[w]), active=self.active.get(w, False), choice=self.choices.get(w, ''),
                is_delegate=w in self.world.receivers))
        return dict(round=self.round, phase=self.phase, policy=asdict(self.policy), total_vp=self.total_vp,
            reference_whale=self.reference_whale, seed=self.world.seed, nodes=nodes,
            edges=[dict(delegator=e.delegator, receiver=e.receiver, vp=int(e.vp), edge_id=e.edge_id) for e in self.edges],
            events=[e.copy() for e in self.events], rounds=[r.copy() for r in self.rounds],
            evidence='SYNTHETIC_PERSISTENT_SINGLE_HOP_NETWORK_NOT_HISTORICAL_REPLAY')


def comparison_metrics(baseline, candidate, mechanism):
    if not baseline or len(baseline) != len(candidate):
        raise ValueError('Paired nonempty sequences required')
    if any(b['round'] != c['round'] or b['reference_whale'] != c['reference_whale'] for b, c in zip(baseline, candidate)):
        raise ValueError('Mismatched paired rounds/reference whale')
    b = sum(r['pivotal'] for r in baseline); c = sum(r['pivotal'] for r in candidate)
    bp = sum(r['passed'] for r in baseline); cp = sum(r['passed'] for r in candidate)
    n = len(baseline)
    return dict(mechanism=mechanism, n=n, m0_pass=bp, passed=cp, m0_pivotal=b, pivotal=c,
        R=1-c/b if b else None, L=(bp-cp)/n, pivotal_change=c-b,
        blocked=sum(x['passed'] and not y['passed'] for x, y in zip(baseline, candidate)),
        new_pass=sum(not x['passed'] and y['passed'] for x, y in zip(baseline, candidate)),
        genuine_relief=sum(x['passed'] and y['passed'] and x['pivotal'] and not y['pivotal'] for x, y in zip(baseline, candidate)),
        new_pivotal=sum(not x['pivotal'] and y['pivotal'] for x, y in zip(baseline, candidate)),
        mean_participation=sum(r['participation_share'] for r in candidate)/n,
        mean_hhi=sum(r['available_hhi'] for r in candidate)/n)


def compare_mechanisms(world, rounds=30, cap_vp=200000, threshold_new=600000, response=.4,
        learning_rate=.3, participation_response=0., alpha='1/3', reaction=(.4,.3,.3),
        feedback=True, interactions=True):
    common = dict(response=response, learning_rate=learning_rate, participation_response=participation_response,
                  reaction=reaction, feedback=feedback, interactions=interactions)
    policies = [Policy('M0', world.threshold, **common), Policy('T_only', threshold_new, **common),
        Policy('Adaptive Delegation', world.threshold, cap_vp, **common),
        Policy('Combined', threshold_new, cap_vp, **common),
        Policy('QC1 reference', world.threshold, alpha=alpha, **common)]
    sims = [DynamicDAO(world, p, record=False) for p in policies]
    for sim in sims:
        sim.run(rounds)
    return dict(rounds=[dict(mechanism=s.policy.name, **r) for s in sims for r in s.rounds],
        comparison=[comparison_metrics(sims[0].rounds, s.rounds, s.policy.name) for s in sims],
        config=dict(seed=world.seed, rounds=rounds, policies=[asdict(p) for p in policies],
                    reference_whale=sims[0].reference_whale, total_vp=sims[0].total_vp,
                    evidence='synthetic_conditional', paired_streams='seed,round,controller,purpose'))


def policy_assessment(comparison, evidence='illustration'):
    candidates = [r['mechanism'] for r in comparison if r.get('R') is not None and
                  r['R'] >= .2 and r['L'] <= .05 and r['mechanism'] != 'M0']
    status = 'research_candidate' if candidates and evidence == 'heldout_synthetic' else 'insufficient_evidence'
    return dict(status=status, candidates=candidates,
        message='Chỉ là ứng viên nghiên cứu có điều kiện; chưa xác nhận cho DAO thực tế.' if status == 'research_candidate'
        else 'Chưa đủ bằng chứng khuyến nghị triển khai; xem cả chặn đề xuất, qua mới và rủi ro Sybil.')

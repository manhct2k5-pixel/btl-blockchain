"""Exact VP accounting for QC2. A 100% cap is the explicit disabled sentinel."""
from collections import defaultdict
from dataclasses import dataclass, replace
from fractions import Fraction
import math


def number(x):
    if isinstance(x, Fraction):
        return x
    if type(x) is int:
        return Fraction(x)
    if isinstance(x, bool):
        raise ValueError('Boolean is not VP/probability')
    try:
        return Fraction(str(x))
    except (ValueError, ZeroDivisionError, TypeError) as exc:
        raise ValueError('Expected a finite number') from exc


@dataclass(frozen=True)
class Delegation:
    delegator: str
    receiver: str
    vp: Fraction
    timestamp: int
    edge_id: str

    def __post_init__(self):
        object.__setattr__(self, 'vp', number(self.vp))
        if self.vp < 0 or not self.delegator or not self.receiver or not self.edge_id:
            raise ValueError('Invalid delegation')
        if type(self.timestamp) is not int:
            raise ValueError('Delegation timestamp must be integer')


def validate_reaction(values):
    if len(values) != 3:
        raise ValueError('reaction requires self_vote, redelegate, abstain')
    values = tuple(number(v) for v in values)
    if min(values) < 0 or sum(values) != 1:
        raise ValueError('Reaction probabilities must be nonnegative and sum to 1')
    return values


def cap_amount(threshold, delegation_cap=1, enabled=True):
    threshold, fraction = number(threshold), number(delegation_cap)
    if threshold <= 0 or not 0 < fraction <= 1:
        raise ValueError('Require threshold > 0 and delegation_cap in (0,1]')
    return threshold * fraction if enabled and fraction < 1 else None


def apply_cap(edges, threshold, delegation_cap=1, return_policy='pro_rata', enabled=True):
    """Return retained edges and returned portions, without mutating the input.

    latest_first/largest_first may partially return the boundary edge. Ties use
    timestamp then edge_id for deterministic order. Returned ownership is preserved.
    """
    if return_policy not in ('pro_rata', 'latest_first', 'largest_first'):
        raise ValueError('Unknown return_policy')
    limit = cap_amount(threshold, delegation_cap, enabled)
    edges = tuple(edges)
    if len({e.edge_id for e in edges}) != len(edges):
        raise ValueError('Duplicate edge IDs')
    if limit is None:
        return edges, ()
    groups = defaultdict(list)
    for edge in edges:
        groups[edge.receiver].append(edge)
    kept, returned = [], []
    for receiver, group in sorted(groups.items()):
        total = sum((e.vp for e in group), Fraction())
        if total <= limit:
            kept.extend(group)
            continue
        if return_policy == 'pro_rata':
            for edge in sorted(group, key=lambda e: e.edge_id):
                retained = edge.vp * limit / total
                if retained:
                    kept.append(replace(edge, vp=retained))
                if edge.vp - retained:
                    returned.append(replace(edge, vp=edge.vp - retained))
        else:
            donor_totals = defaultdict(Fraction)
            for edge in group:
                donor_totals[edge.delegator] += edge.vp
            order = (lambda e: (-e.timestamp, e.edge_id)) if return_policy == 'latest_first' else (
                lambda e: (-donor_totals[e.delegator], -e.timestamp, e.edge_id))
            excess = total - limit
            for edge in sorted(group, key=order):
                amount = min(edge.vp, excess)
                excess -= amount
                if amount:
                    returned.append(replace(edge, vp=amount))
                if edge.vp - amount:
                    kept.append(replace(edge, vp=edge.vp - amount))
    assert sum((e.vp for e in kept), Fraction()) + sum((e.vp for e in returned), Fraction()) == sum((e.vp for e in edges), Fraction())
    totals = defaultdict(Fraction)
    for edge in kept:
        totals[edge.receiver] += edge.vp
    assert all(v <= limit for v in totals.values())
    return tuple(kept), tuple(returned)


def threshold_tally(ballots, threshold, qc1_cap=None):
    """QC1 caps each wallet's Yes contribution to the floor, not majority weight.

    Passing requires Yes >= floor AND uncapped Yes > No. This is a declared
    extension policy, not a claim about every historical Governance rule family.
    """
    threshold = number(threshold)
    if threshold <= 0:
        raise ValueError('Threshold must be positive')
    limit = None
    if qc1_cap is not None:
        fraction = number(qc1_cap)
        if not 0 < fraction <= 1:
            raise ValueError('qc1_cap must be in (0,1] or null')
        limit = threshold * fraction
    yes = sum((number(vp) for vp, choice in ballots.values() if choice == 'YES'), Fraction())
    no = sum((number(vp) for vp, choice in ballots.values() if choice == 'NO'), Fraction())
    contribution = sum((min(number(vp), limit) if limit is not None else number(vp)
                        for vp, choice in ballots.values() if choice == 'YES'), Fraction())
    return dict(yes_vp=yes, no_vp=no, threshold_contribution=contribution,
                threshold_reached=contribution >= threshold,
                proposal_passed=contribution >= threshold and yes > no)


def concentration(weights):
    values = [number(x) for x in weights if x > 0]
    weights = sorted((float(x) for x in values), reverse=True)
    total = math.fsum(weights)
    if not total:
        return None, None
    running = 0.0
    for i, value in enumerate(weights, 1):
        running += value
        # Descriptive top1 uses floating-point display precision. At a possible
        # 50% boundary, fall back to exact arithmetic rather than decide a tie
        # using accumulated floating-point roundoff.
        if abs(running * 2 - total) <= total * 1e-10:
            exact = sorted(values, reverse=True)
            exact_total = sum(exact, Fraction())
            partial = Fraction()
            for j, amount in enumerate(exact, 1):
                partial += amount
                if partial * 2 > exact_total:
                    return float(exact[0] / exact_total), j
        elif running * 2 > total:
            return weights[0] / total, i
    raise AssertionError('Unreachable Nakamoto coefficient')

"""Exact piecewise-affine VP margins. No official outcomes enter this module."""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction as F
from itertools import combinations
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "baseline"))
from engine import Rule, govern, UnknownRule, InputError


def frac(value) -> F:
    return value if isinstance(value, F) else F(str(value))


def dec(value: F) -> Decimal:
    """All empirical roots have denominators composed of 2 and 5."""
    value = frac(value)
    denominator = value.denominator
    for p in (2, 5):
        while denominator % p == 0:
            denominator //= p
    if denominator != 1:
        raise InputError("Nonterminating decimal cannot be passed exactly to Baseline")
    with localcontext() as ctx:
        ctx.prec = max(120, len(str(abs(value.numerator))) + len(str(value.denominator)) + 30)
        return Decimal(value.numerator) / Decimal(value.denominator)


def show(value: F | None) -> str:
    return "" if value is None else format(dec(value), "f")


@dataclass(frozen=True)
class Problem:
    choices: tuple[str, ...]
    totals: tuple[F, ...]
    count: int
    threshold: F | None
    rule: Rule

    def evaluate(self, totals=None, count=None):
        totals = self.totals if totals is None else totals
        count = self.count if count is None else count
        precision = max([120] + [
            len(str(abs(x.numerator))) + len(str(x.denominator)) + 30
            for x in (*totals, *((self.threshold,) if self.threshold is not None else ()))
        ])
        with localcontext() as ctx:
            ctx.prec = precision
            return govern(self.choices, [dec(x) for x in totals], count,
                          dec(self.threshold) if self.threshold is not None else None, self.rule)


@dataclass(frozen=True)
class Interval:
    lo: F
    hi: F | None
    lo_closed: bool
    hi_closed: bool

    def contains(self, x: F) -> bool:
        return ((x > self.lo or (self.lo_closed and x == self.lo)) and
                (self.hi is None or x < self.hi or (self.hi_closed and x == self.hi)))


@dataclass
class Ray:
    source: int | None
    destination: int
    target: str
    intervals: list[Interval]
    witness: F | None = None
    witness_outcome: str = ""
    witness_winner: str = ""
    boundary_outcome: str = ""
    threshold_zero_reason: str = ""

    @property
    def infimum(self):
        return self.intervals[0].lo if self.intervals else None

    @property
    def attained(self):
        return bool(self.intervals and self.intervals[0].lo_closed)


def projected_affines(problem: Problem, slopes: list[F]):
    """Project only labels; decisions always go through the unmodified govern."""
    family = problem.rule.family
    index_bug = family.startswith("early_index_bug")
    labels = (list(problem.choices) if family in {"early_empty", "early_two"} or index_bug
              else [x.lower() for x in problem.choices])
    if index_bug:
        labels = [str(i) for i in range(len(labels))]
    first = family in {"invalid_scores", "abstain_default", "abstain_legacy"}
    values = {}
    for label, intercept, slope in zip(labels, problem.totals, slopes):
        if first:
            values.setdefault(label, (intercept, slope))
        else:
            a, b = values.get(label, (F(0), F(0)))
            values[label] = a + intercept, b + slope
    return list(values.values())


def changed_totals(problem: Problem, source: int | None, destination: int, x: F):
    if x < 0 or destination not in range(len(problem.choices)):
        raise InputError("Invalid VP ray")
    values = list(problem.totals)
    if source is not None:
        if source == destination or source not in range(len(values)) or x > values[source]:
            raise InputError("Transfer exceeds source or uses invalid choices")
        values[source] -= x
    values[destination] += x
    return tuple(values)


def evaluate_ray(problem, source, destination, x):
    return problem.evaluate(changed_totals(problem, source, destination, x),
                            problem.count + int(source is None and x > 0))


def sample_inside(interval: Interval, scale: F) -> F:
    if interval.lo_closed:
        return interval.lo
    if interval.hi is not None:
        return (interval.lo + interval.hi) / 2
    # An interior probe is never reported as a minimum or rounded threshold.
    return interval.lo + (scale if scale > 0 else F(1))


def solve_ray(problem: Problem, source: int | None, destination: int, target: str) -> Ray:
    if problem.rule is None:
        raise UnknownRule("No candidate rule; do not report an infeasible optimization")
    if target not in {"ACCEPTED", "REJECTED", "FINISHED"}:
        raise InputError("Target must be a computed Governance outcome")
    if source == destination or destination not in range(len(problem.choices)):
        raise InputError("Invalid ray choices")
    if source is not None and source not in range(len(problem.choices)):
        raise InputError("Invalid source choice")
    slopes = [F(0)] * len(problem.choices)
    slopes[destination] = F(1)
    cap = None
    if source is not None:
        slopes[source] = F(-1)
        cap = problem.totals[source]
    affines = projected_affines(problem, slopes)
    points = {F(0)}
    if cap is not None:
        points.add(cap)
    def add(x):
        if x >= 0 and (cap is None or x <= cap):
            points.add(x)
    for a, b in affines:
        if b:
            add(-a / b)
            if problem.threshold is not None:
                add((problem.threshold - a) / b)
    for (a, b), (c, d) in combinations(affines, 2):
        if b != d:
            add((c - a) / (b - d))
    points = sorted(points)
    atoms = []
    for index, x in enumerate(points):
        if evaluate_ray(problem, source, destination, x).outcome == target:
            atoms.append(Interval(x, x, True, True))
        right = points[index + 1] if index + 1 < len(points) else None
        if right is None and cap is not None:
            continue
        if right == x:
            continue
        cell = Interval(x, right, False, False)
        scale = max([F(0), *problem.totals, problem.threshold or F(0)])
        probe = sample_inside(cell, scale)
        if evaluate_ray(problem, source, destination, probe).outcome == target:
            atoms.append(cell)
    merged = []
    for atom in atoms:
        if (merged and merged[-1].hi == atom.lo and
                (merged[-1].hi_closed or atom.lo_closed)):
            prev = merged.pop()
            merged.append(Interval(prev.lo, atom.hi, prev.lo_closed, atom.hi_closed))
        else:
            merged.append(atom)
    result = Ray(source, destination, target, merged)
    if merged:
        scale = max([F(0), *problem.totals, problem.threshold or F(0)])
        result.witness = sample_inside(merged[0], scale)
        check = evaluate_ray(problem, source, destination, result.witness)
        if check.outcome != target:
            raise AssertionError("Interior witness did not reach target")
        result.witness_outcome, result.witness_winner = check.outcome, check.winner
        result.boundary_outcome = evaluate_ray(problem, source, destination, result.infimum).outcome
    return result


def all_rays(problem: Problem, scenario: str, target: str):
    if scenario not in {"TRANSFER_CONTINUOUS", "ADD_ELIGIBLE_UNUSED"}:
        raise InputError("Unrecognized scenario")
    return [solve_ray(problem, source, destination, target)
            for source in ([None] if scenario == "ADD_ELIGIBLE_UNUSED" else range(len(problem.choices)))
            for destination in range(len(problem.choices)) if source != destination]


def best_ray(rays):
    feasible = [r for r in rays if r.intervals]
    return min(feasible, key=lambda r: (r.infimum, not r.attained,
               -1 if r.source is None else r.source, r.destination)) if feasible else None


def interval_json(intervals):
    return [{"lower": show(x.lo), "lower_included": x.lo_closed,
             "upper": show(x.hi), "upper_included": x.hi_closed}
            for x in intervals]

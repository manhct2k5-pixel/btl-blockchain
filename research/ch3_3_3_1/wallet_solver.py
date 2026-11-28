"""Whole-vote subset minimization with explicit exact/unfinished certificates."""
from __future__ import annotations

from bisect import bisect_left
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from functools import reduce
from math import gcd
from margins import Interval, InputError, frac


@dataclass
class SubsetResult:
    value: F | None
    selected: tuple[int, ...]
    proven: bool
    lower_bound: F | None
    method: str
    nodes: int = 0


def ceil_fraction(x):
    return -((-x.numerator) // x.denominator)


def lattice_problem(weights, intervals):
    if any(x < 0 for x in weights):
        raise InputError("Negative wallet VP")
    denominator = 1
    for x in weights:
        denominator = denominator * x.denominator // gcd(denominator, x.denominator)
    integers = [int(x * denominator) for x in weights]
    step = reduce(gcd, integers, 0)
    if not step:
        return [], F(1), []
    unit = F(step, denominator)
    integers = [x // step for x in integers]
    ranges = []
    total = sum(integers)
    for interval in intervals:
        low = (ceil_fraction(interval.lo / unit) if interval.lo_closed
               else (interval.lo / unit).numerator // (interval.lo / unit).denominator + 1)
        if interval.hi is None:
            high = total
        else:
            high = ((interval.hi / unit).numerator // (interval.hi / unit).denominator
                    if interval.hi_closed else ceil_fraction(interval.hi / unit) - 1)
        low, high = max(0, low), min(total, high)
        if low <= high:
            ranges.append((low, high))
    return integers, unit, ranges


def half_sums(items):
    values = {0: ()}
    for index, weight in items:
        for value, selected in list(values.items()):
            values.setdefault(value + weight, selected + (index,))
    return values


def meet_in_middle(integers, ranges):
    middle = len(integers) // 2
    left = half_sums(list(enumerate(integers[:middle])))
    right = half_sums(list(enumerate(integers[middle:], middle)))
    keys = sorted(right)
    best, chosen = None, ()
    for low, high in ranges:
        if best is not None and low >= best:
            continue
        for value, selected in left.items():
            pos = bisect_left(keys, low - value)
            if pos == len(keys):
                continue
            combined = value + keys[pos]
            if combined <= high and (best is None or combined < best):
                best, chosen = combined, selected + right[keys[pos]]
    return best, chosen


def bounded_search(integers, ranges, max_nodes):
    items = sorted(enumerate(integers), key=lambda p: (-p[1], p[0]))
    n = len(items)
    suffix = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        suffix[i] = suffix[i + 1] + items[i][1]
    best, chosen, nodes, complete = None, (), 0, True
    def candidate(value, selected, low, high):
        nonlocal best, chosen
        if low <= value <= high and (best is None or value < best):
            best, chosen = value, tuple(selected)
    # Deterministic feasible upper bounds; never called optimal without a certificate.
    for low, high in ranges:
        for index, weight in items:
            candidate(weight, (index,), low, high)
        for ordered in (items, list(reversed(items))):
            value, selected = 0, []
            for index, weight in ordered:
                if value + weight <= high:
                    value += weight
                    selected.append(index)
                    if value >= low:
                        candidate(value, selected, low, high)
                        break
    for low, high in ranges:
        if best is not None and low >= best:
            continue
        if nodes >= max_nodes:
            complete = False
            break
        stack = [(0, 0, ())]
        while stack:
            if nodes >= max_nodes:
                complete = False
                break
            index, value, selected = stack.pop()
            nodes += 1
            if value > high or (best is not None and value >= best):
                continue
            if value >= low:
                candidate(value, selected, low, high)
                continue  # Adding positive weights cannot improve this feasible value.
            if index == n or value + suffix[index] < low:
                continue
            original, weight = items[index]
            # Exclude all remaining equal copies, or include the next copy.
            skip = index + 1
            while skip < n and items[skip][1] == weight:
                skip += 1
            stack.append((skip, value, selected))
            if value + weight <= high and (best is None or value + weight < best):
                stack.append((index + 1, value + weight, selected + (original,)))
        if not complete:
            break
    return best, chosen, complete, nodes


def solve_subset(weights, intervals, exact_limit=28, max_nodes=10000):
    weights = [frac(x) for x in weights]
    if any(x < 0 for x in weights):
        raise InputError("Negative wallet VP")
    positive = [(i, x) for i, x in enumerate(weights) if x > 0]
    if not intervals:
        return SubsetResult(None, (), True, None, "NO_TARGET_INTERVAL")
    if not positive:
        if any(x.contains(F(0)) for x in intervals):
            return SubsetResult(F(0), (), True, F(0), "EMPTY_SUBSET")
        return SubsetResult(None, (), True, None, "NO_POSITIVE_WALLET_VP")
    ints, unit, ranges = lattice_problem([x for _, x in positive], intervals)
    if not ranges:
        return SubsetResult(None, (), True, None, "NO_SUBSET_LATTICE_POINT")
    lower = min(low for low, _ in ranges)
    if len(ints) <= exact_limit:
        value, selected = meet_in_middle(ints, ranges)
        proven, method, nodes = True, "EXACT_MEET_IN_MIDDLE", 0
    else:
        value, selected, proven, nodes = bounded_search(ints, ranges, max_nodes)
        method = "BRANCH_AND_BOUND_COMPLETE" if proven else "BOUNDED_BRANCH_AND_BOUND"
        if value == lower:
            proven, method = True, "LATTICE_LOWER_BOUND_ATTAINED"
    original_selected = tuple(positive[i][0] for i in selected)
    result = None if value is None else value * unit
    if result is not None:
        if sum((weights[i] for i in original_selected), F(0)) != result:
            raise AssertionError("Wallet subset does not sum to certificate")
        if not any(interval.contains(result) for interval in intervals):
            raise AssertionError("Wallet subset outside target intervals")
    return SubsetResult(result, original_selected, proven, lower * unit, method, nodes)

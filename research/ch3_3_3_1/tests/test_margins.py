import sys
import unittest
from pathlib import Path
from fractions import Fraction as F
from itertools import product, combinations

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from margins import Problem, Interval, all_rays, best_ray, frac, solve_ray, evaluate_ray, InputError, UnknownRule
from wallet_solver import solve_subset
from engine import Rule, govern


def rule(family="invalid_scores"):
    return Rule("test", 1, family, "", "", "")


def problem(values, threshold=0, choices=("yes", "no"), family="invalid_scores", count=None):
    return Problem(tuple(choices), tuple(frac(x) for x in values),
                   len(values) if count is None else count, frac(threshold), rule(family))


def brute_subset(weights, intervals):
    candidates = []
    for mask in range(1 << len(weights)):
        total = sum((frac(w) for i, w in enumerate(weights) if mask >> i & 1), F(0))
        if any(interval.contains(total) for interval in intervals):
            candidates.append(total)
    return min(candidates) if candidates else None


class MarginTests(unittest.TestCase):
    def test_transfer_halves_majority_but_addition_does_not(self):
        p = problem([150, 50], 100)
        transfer = best_ray(all_rays(p, "TRANSFER_CONTINUOUS", "REJECTED"))
        addition = best_ray(all_rays(p, "ADD_ELIGIBLE_UNUSED", "REJECTED"))
        self.assertEqual((transfer.infimum, transfer.attained), (F(50), True))
        self.assertEqual((addition.infimum, addition.attained), (F(100), True))

    def test_exact_threshold_rejection_can_have_infimum_zero(self):
        r = solve_ray(problem([100, 60], 100), 0, 1, "REJECTED")
        self.assertEqual(r.infimum, 0)
        self.assertFalse(r.attained)
        self.assertNotEqual(r.boundary_outcome, "REJECTED")
        self.assertGreater(r.witness, 0)

    def test_reject_to_accept_strict_tie_boundary(self):
        r = solve_ray(problem([50, 100], 75), 1, 0, "ACCEPTED")
        self.assertEqual(r.infimum, 25)
        self.assertFalse(r.attained)
        self.assertEqual(r.boundary_outcome, "REJECTED")
        self.assertEqual(r.witness_outcome, "ACCEPTED")

    def test_threshold_can_bind_more_than_majority(self):
        r = solve_ray(problem([50, 100], 80), 1, 0, "ACCEPTED")
        self.assertEqual((r.infimum, r.attained), (F(30), True))

    def test_decimal_margin_is_not_rounded_to_one_vp(self):
        p = problem(["0.10000000000000001", "0.1"])
        r = solve_ray(p, 0, 1, "REJECTED")
        self.assertEqual(r.infimum, F("0.000000000000000005"))
        self.assertTrue(r.attained)

    def test_large_gap(self):
        r = solve_ray(problem(["1000000000000000000.1", "0.1"]), 0, 1, "REJECTED")
        self.assertEqual(r.infimum, F(500000000000000000))

    def test_addition_does_not_claim_nonvoter_supply(self):
        r = solve_ray(problem([50, 100], 75), None, 0, "ACCEPTED")
        self.assertEqual((r.infimum, r.attained), (F(50), False))

    def test_abstain_does_not_become_affirmative(self):
        p = problem([10, 9, 1000], 11, ("yes", "no", "abstain"), "abstain_legacy")
        r = solve_ray(p, 2, 0, "ACCEPTED")
        self.assertEqual((r.infimum, r.attained), (F(1), True))

    def test_invalid_tie_version_changes_closed_endpoint(self):
        choices = ("A", "B", "Invalid question/options")
        old = solve_ray(problem([100, 20, 0], 10, choices, "invalid_scores"), 0, 2, "REJECTED")
        new = solve_ray(problem([100, 20, 0], 10, choices, "abstain_legacy"), 0, 2, "REJECTED")
        self.assertEqual(old.infimum, 50)
        self.assertFalse(old.attained)
        self.assertTrue(new.attained)

    def test_nonbinary_finished_has_bounded_rejection_interval(self):
        p = problem([100, 10], 60, family="abstain_default")
        r = solve_ray(p, 0, 1, "REJECTED")
        self.assertEqual(r.intervals, [Interval(F(40), F(50), False, False)])
        self.assertFalse(solve_ray(p, None, 0, "REJECTED").intervals)

    def test_not_enough_transfer_capacity(self):
        p = problem([1, 10, 2], 10, ("yes", "no", "abstain"), "abstain_legacy")
        self.assertFalse(solve_ray(p, 2, 0, "ACCEPTED").intervals)

    def test_duplicate_label_first_index_projection(self):
        p = problem([6, 6, 10], 0, ("A", "A", "Invalid question/options"))
        r = solve_ray(p, 2, 1, "FINISHED")
        self.assertEqual((r.infimum, r.attained), (F(4), True))

    def test_no_rule_and_missing_threshold_are_unknown_not_zero(self):
        p = problem([2, 1])
        with self.assertRaises(UnknownRule):
            solve_ray(Problem(p.choices, p.totals, 2, None, None), 0, 1, "REJECTED")
        with self.assertRaises(UnknownRule):
            solve_ray(Problem(p.choices, p.totals, 2, None, rule()), 0, 1, "REJECTED")

    def test_bad_choices_and_targets_raise(self):
        p = problem([2, 1])
        for source, destination in [(0, 0), (3, 1), (0, 3)]:
            with self.assertRaises(InputError):
                solve_ray(p, source, destination, "REJECTED")
        with self.assertRaises(InputError):
            solve_ray(p, 0, 1, "enacted")

    def test_zero_tally_has_zero_unattained_infimum(self):
        r = solve_ray(problem([0, 0], count=0), None, 0, "ACCEPTED")
        self.assertEqual(r.infimum, 0)
        self.assertFalse(r.attained)
        self.assertEqual(r.witness_outcome, "ACCEPTED")

    def test_minimum_prefers_closed_direction_at_same_infimum(self):
        p = problem([150, 50, 0], 100, ("yes", "no", "abstain"), "abstain_legacy")
        r = best_ray(all_rays(p, "TRANSFER_CONTINUOUS", "REJECTED"))
        self.assertEqual((r.infimum, r.attained, r.destination), (F(50), True, 1))

    def test_official_status_and_delegated_components_are_not_solver_inputs(self):
        self.assertNotIn("official", Problem.__dataclass_fields__)
        self.assertNotIn("delegated_vp", Problem.__dataclass_fields__)
        p = problem([150, 50])
        self.assertEqual(solve_ray(p, 0, 1, "REJECTED").infimum, 50)

    def test_exhaustive_cell_membership_matches_direct_govern(self):
        profiles = [
            (("yes", "no"), "invalid_scores"),
            (("yes", "no"), "threshold"),
            (("yes", "no", "abstain"), "abstain_legacy"),
            (("A", "B", "Invalid question/options"), "invalid_scores"),
            (("2", "1", "Invalid question/options"), "abstain_legacy"),
            (("A", "A", "Invalid question/options"), "invalid_votes"),
            (("yes", "no"), "abstain_default"),
            (("Yes", "No"), "early_index_bug"),
        ]
        checked = 0
        for choices, family in profiles:
            for values in product(range(3), repeat=len(choices)):
                p = problem(values, 2, choices, family)
                initial = p.evaluate().outcome
                for target in {"ACCEPTED", "REJECTED", "FINISHED"} - {initial}:
                    for source in [None, *range(len(choices))]:
                        for destination in range(len(choices)):
                            if source == destination:
                                continue
                            r = solve_ray(p, source, destination, target)
                            cap = values[source] if source is not None else 5
                            for tick in range(cap * 4 + 1):
                                x = F(tick, 4)
                                vals = [frac(v) for v in values]
                                if source is not None:
                                    vals[source] -= x
                                vals[destination] += x
                                actual = p.evaluate(tuple(vals), p.count + int(source is None and x > 0)).outcome
                                self.assertEqual(any(i.contains(x) for i in r.intervals), actual == target)
                                checked += 1
        self.assertGreater(checked, 10000)


class WalletTests(unittest.TestCase):
    def test_indivisible_wallet_overshoots_continuous_bound(self):
        intervals = [Interval(F(50), F(100), False, True)]
        r = solve_subset([F(40), F(60)], intervals)
        self.assertEqual(r.value, 60)
        self.assertTrue(r.proven)

    def test_bounded_interval_can_have_no_wallet_subset(self):
        intervals = [Interval(F(40), F(50), False, False)]
        r = solve_subset([F(40), F(60)], intervals)
        self.assertIsNone(r.value)
        self.assertTrue(r.proven)

    def test_decimal_wallet_lattice_is_derived_not_one_vp(self):
        r = solve_subset([F("0.01"), F("0.03")], [Interval(F("0.02"), None, False, False)])
        self.assertEqual(r.value, F("0.03"))
        self.assertTrue(r.proven)

    def test_zero_wallets_and_unavailable_ranges(self):
        self.assertIsNone(solve_subset([F(0)], [Interval(F(0), None, False, False)]).value)
        self.assertTrue(solve_subset([], []).proven)

    def test_bounded_search_does_not_mislabel_greedy_as_optimal(self):
        ws = [F(8), F(7), F(6), F(5), F(4)]
        r = solve_subset(ws, [Interval(F(13), F(30), False, True)], exact_limit=0, max_nodes=0)
        self.assertIsNotNone(r.value)
        self.assertFalse(r.proven)
        self.assertGreaterEqual(r.value, r.lower_bound)

    def test_search_exhaustion_can_prove_infeasible(self):
        r = solve_subset([F(4), F(6)], [Interval(F(4), F(6), False, False)],
                         exact_limit=0, max_nodes=100)
        self.assertIsNone(r.value)
        self.assertTrue(r.proven)

    def test_exhaustive_wallet_subsets_match_both_algorithms(self):
        for values in [(2, 3, 7), (1, 1, 2, 4), (4, 6, 8), (0, 2, 2, 5), (3, 5, 8, 11)]:
            weights = [F(x, 10) for x in values]
            for low in range(0, sum(values) + 1, 2):
                for closed in (False, True):
                    intervals = [Interval(F(low, 10), F(min(sum(values), low + 4), 10), closed, True)]
                    expected = brute_subset(weights, intervals)
                    for exact_limit in (28, 0):
                        actual = solve_subset(weights, intervals, exact_limit=exact_limit, max_nodes=100000)
                        self.assertEqual(actual.value, expected)
                        self.assertTrue(actual.proven)

    def test_multiple_target_intervals(self):
        intervals = [Interval(F(3), F(4), False, False), Interval(F(7), F(8), True, True)]
        r = solve_subset([F(3), F(5), F(7)], intervals)
        self.assertEqual(r.value, 7)

    def test_negative_weight_refused(self):
        with self.assertRaises(InputError):
            solve_subset([F(-1)], [Interval(F(0), None, False, False)])


if __name__ == "__main__":
    unittest.main()

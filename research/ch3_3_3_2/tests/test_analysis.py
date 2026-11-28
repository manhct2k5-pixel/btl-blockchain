import itertools
import sys
import unittest
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from analysis import concentration, ratio, quantile, ranks, spearman, in_intervals, capacity_reachable, unique, InputError
from analysis import critical_conditions


class MetricTests(unittest.TestCase):
    def test_critical_conditions_no_arbitrary_percent(self):
        c=critical_conditions(True,True,False,F(9),F(10),True)
        self.assertTrue(c['s1_total_floor_obstruction'])
        self.assertFalse(c['s1_other_obstruction'])
        self.assertTrue(c['s2_finite_supply_unknown'])
        for applies,threshold in ((False,F(10)),(True,None),(True,F(9))):
            c=critical_conditions(True,False,False,F(9),threshold,applies)
            self.assertFalse(c['s1_total_floor_obstruction'])
            self.assertTrue(c['s1_other_obstruction'])

    def test_strict_flag_does_not_mean_infeasible(self):
        c=critical_conditions(False,True,True,F(10),F(5),True)
        self.assertTrue(c['s1_strict_boundary'])
        self.assertFalse(c['s1_other_obstruction'])
        self.assertFalse(c['s1_total_floor_obstruction'])

    def test_equal_weights(self):
        c=concentration([F(2),F(2)])
        self.assertEqual(c['gini'],0)
        self.assertEqual(c['hhi'],F(1,2))
        self.assertEqual(c['top1_share'],F(1,2))

    def test_single_and_zero_weights(self):
        self.assertEqual(concentration([F(4)])['gini'],0)
        self.assertEqual(concentration([F(0),F(4)])['gini'],F(1,2))
        self.assertEqual(concentration([F(0),F(4)])['hhi'],1)

    def test_empty_and_zero_are_undefined(self):
        for values in ([],[F(0)],[F(0),F(0)]):
            self.assertTrue(all(x is None for x in concentration(values).values()))

    def test_negative_rejected(self):
        with self.assertRaises(ValueError):
            concentration([F(-1),F(3)])

    def test_manual_fractional(self):
        c=concentration([F(0),F(1,10),F(3,10)])
        self.assertEqual(c['gini'],F(1,2))
        self.assertEqual(c['hhi'],F(5,8))
        self.assertEqual(c['top1_share'],F(3,4))

    def test_gini_exhaustive_pairwise_oracle(self):
        for n in range(1,5):
            for a in itertools.product(map(F,range(4)),repeat=n):
                if sum(a)==0:
                    continue
                oracle=sum(abs(x-y) for x in a for y in a)/(2*n*sum(a))
                self.assertEqual(concentration(a)['gini'],oracle)

    def test_permutation_and_scale(self):
        a=[F(1,10),F(5),F(7)]
        self.assertEqual(concentration(a),concentration(a[::-1]))
        self.assertEqual(concentration(a),concentration([x*100 for x in a]))

    def test_ratios_and_denominators(self):
        self.assertEqual(ratio(F(1),F(4)),F(1,4))
        self.assertEqual(ratio(F(0),F(4)),0)
        self.assertIsNone(ratio(F(1),F(0)))
        self.assertIsNone(ratio(None,F(4)))
        with self.assertRaises(ValueError):
            ratio(F(1),F(-1))

    def test_signed_gap(self):
        self.assertEqual(ratio(F(5)-F(7),F(5)),F(-2,5))

    def test_quantile_interpolation(self):
        self.assertEqual(quantile([F(0),F(4)],F(1,4)),1)
        self.assertEqual(quantile([F(0),F(4)],F(1,2)),2)
        self.assertIsNone(quantile([],F(1,2)))

    def test_ranks_with_ties(self):
        self.assertEqual(ranks([3,1,1,4]),[F(3),F(3,2),F(3,2),F(4)])

    def test_spearman(self):
        self.assertEqual(spearman([1,2,3],[3,2,1]),-1)
        self.assertEqual(spearman([1,2,3],[1,2,3]),1)
        self.assertIsNone(spearman([1,1,1],[1,2,3]))
        self.assertIsNone(spearman([1,2],[2,3]))

    def test_capacity_open_closed_infinite(self):
        self.assertTrue(capacity_reachable(F(1,2),True,F(1,2)))
        self.assertFalse(capacity_reachable(F(1,2),False,F(1,2)))
        self.assertTrue(capacity_reachable(F(1,2),False,F(51,100)))
        self.assertFalse(capacity_reachable(None,False,F(999999)))

    def test_interval_not_just_lower_bound(self):
        q=[dict(lower='2',upper='4',lower_included=False,upper_included=True)]
        self.assertFalse(in_intervals(F(2),q))
        self.assertTrue(in_intervals(F(3),q))
        self.assertTrue(in_intervals(F(4),q))
        self.assertFalse(in_intervals(F(5),q))

    def test_multiple_intervals(self):
        q=[dict(lower='0.2',upper='0.4',lower_included=False,upper_included=False),
           dict(lower='1',upper='',lower_included=True,upper_included=False)]
        self.assertTrue(in_intervals(F(3,10),q))
        self.assertFalse(in_intervals(F(1,2),q))
        self.assertTrue(in_intervals(F(1),q))

    def test_duplicate_missing_keys(self):
        for records in ([{'id':'a'},{'id':'a'}],[{'id':''}]):
            with self.assertRaises(InputError):
                unique(records,'id')


if __name__=='__main__':
    unittest.main()

import unittest
from itertools import combinations

from subperiod.core import (
    analyze, census, grundy_sequence, losing_gaps, outcome_window,
    tail_counts, verify_period_claim,
)


class TestSequences(unittest.TestCase):
    def test_known_sequences(self):
        self.assertEqual(grundy_sequence((1, 2, 3), 8),
                         [0, 1, 2, 3, 0, 1, 2, 3, 0])
        self.assertEqual(grundy_sequence((2,), 8),
                         [0, 0, 1, 1, 0, 0, 1, 1, 0])
        self.assertEqual(grundy_sequence((1, 3, 4), 13),
                         [0, 1, 0, 1, 2, 3, 2, 0, 1, 0, 1, 2, 3, 2])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            analyze(())
        with self.assertRaises(ValueError):
            analyze((0, 1))


class TestPeriods(unittest.TestCase):
    def test_purely_periodic_examples(self):
        for S, per in [((1,), 2), ((2,), 4), ((1, 2), 3), ((2, 3), 5),
                       ((1, 2, 3), 4), ((1, 3, 4), 7)]:
            a = analyze(S)
            self.assertEqual(a["grundy_preperiod"], 0, S)
            self.assertEqual(a["grundy_period"], per, S)
            self.assertEqual(a["outcome_period"], per, S)

    def test_positive_preperiod_family(self):
        # (1,4,5m), m>=2: Grundy preperiod 5m+6, period 5m+1;
        # outcome preperiod 5m+1, same period.
        for m in range(2, 9):
            a = analyze((1, 4, 5 * m))
            self.assertEqual(a["grundy_preperiod"], 5 * m + 6)
            self.assertEqual(a["grundy_period"], 5 * m + 1)
            self.assertEqual(a["outcome_preperiod"], 5 * m + 1)
            self.assertEqual(a["outcome_period"], 5 * m + 1)

    def test_oracle_agrees(self):
        for S in [(1, 4, 10), (11, 29, 40), (16, 23, 40), (4, 6, 11, 14),
                  (3, 7, 10), (2, 8, 9)]:
            a = analyze(S)
            self.assertTrue(verify_period_claim(
                S, a["grundy_preperiod"], a["grundy_period"], "grundy"), S)
            self.assertTrue(verify_period_claim(
                S, a["outcome_preperiod"], a["outcome_period"], "outcome"), S)

    def test_oracle_rejects_wrong_claims(self):
        # Period too big / preperiod too long / period too small.
        self.assertFalse(verify_period_claim((1, 2, 3), 0, 8, "grundy"))
        self.assertFalse(verify_period_claim((1, 2, 3), 4, 4, "grundy"))
        self.assertFalse(verify_period_claim((1, 2, 3), 0, 2, "grundy"))
        self.assertFalse(verify_period_claim((1, 4, 10), 11, 11, "grundy"))

    def test_three_move_equality_census(self):
        rows = census(3, 25)
        self.assertEqual(len(rows), 2300)
        for a in rows:
            self.assertEqual(a["grundy_period"], a["outcome_period"], a["S"])
            self.assertGreaterEqual(a["grundy_preperiod"],
                                    a["outcome_preperiod"], a["S"])

    def test_one_two_move_no_preperiod(self):
        for k in (1, 2):
            for a in census(k, 30):
                self.assertEqual(a["grundy_preperiod"], 0, a["S"])
                self.assertEqual(a["grundy_period"], a["outcome_period"],
                                 a["S"])

    def test_four_move_counterexamples(self):
        # Smallest (by max move, then sum) four-move counterexample found.
        a = analyze((4, 6, 11, 14))
        self.assertEqual((a["grundy_preperiod"], a["grundy_period"]), (18, 34))
        self.assertEqual((a["outcome_preperiod"], a["outcome_period"]),
                         (12, 17))
        bad = [r for r in census(4, 20)
               if r["grundy_period"] != r["outcome_period"]]
        self.assertEqual(len(bad), 6)
        for r in bad:
            self.assertEqual(r["grundy_period"] % r["outcome_period"], 0)

    def test_scaling(self):
        for S in [(1, 4, 10), (4, 5, 10, 18), (2, 3, 7)]:
            base = analyze(S)
            for k in (2, 3, 5):
                a = analyze(tuple(k * s for s in S))
                self.assertEqual(a["grundy_period"],
                                 k * base["grundy_period"])
                self.assertEqual(a["grundy_preperiod"],
                                 k * base["grundy_preperiod"])
                self.assertEqual(a["outcome_period"],
                                 k * base["outcome_period"])
                self.assertEqual(a["outcome_preperiod"],
                                 k * base["outcome_preperiod"])


class TestStructure(unittest.TestCase):
    def test_tail_counts_zero_equals_one(self):
        for S in combinations(range(1, 21), 3):
            counts = tail_counts(S)
            self.assertEqual(counts.get(0, 0), counts.get(1, 0), S)

    def test_grundy_values_bounded_by_moves(self):
        for S in combinations(range(1, 16), 3):
            self.assertLessEqual(max(tail_counts(S)), 3)

    def test_outcome_window_within_max_move(self):
        for S in combinations(range(1, 16), 3):
            w = outcome_window(S)
            self.assertIsNotNone(w, S)
            self.assertLessEqual(w, max(S), S)

    def test_outcome_window_fails_for_counterexample(self):
        # (4,6,11,14): outcome period 17 < Grundy period 34, so no
        # outcome window of any size can determine g(n) on the tail;
        # the bounded search must not claim one <= max(S).
        w = outcome_window((4, 6, 11, 14))
        self.assertTrue(w is None or w > 14)

    def test_losing_gaps_sum_to_period(self):
        for S in [(1, 2, 3), (1, 4, 10), (11, 29, 40)]:
            a = analyze(S)
            self.assertEqual(sum(losing_gaps(S)), a["grundy_period"])


if __name__ == "__main__":
    unittest.main()

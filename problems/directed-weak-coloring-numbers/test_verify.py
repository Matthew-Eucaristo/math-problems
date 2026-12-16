#!/usr/bin/env python3
"""Unit tests and independent solver cross-checks for verify.py."""
import random
import unittest
from verify import exact_col_dp, exact_params_bruteforce, exact_wcol_inf_path_dp


class TestDirectedColoringNumbers(unittest.TestCase):
    def test_dp_matches_bruteforce_on_random_digraphs(self):
        rng = random.Random(2026)
        for n in (4, 5, 6):
            for _ in range(15):
                arcs = []
                for u in range(n):
                    for v in range(u + 1, n):
                        if rng.random() < 0.55:
                            if rng.random() < 0.5:
                                arcs.append((u, v))
                            else:
                                arcs.append((v, u))
                for k in (1, 2, 3):
                    cp, c, wp, w = exact_params_bruteforce(n, arcs, k)
                    self.assertEqual(exact_col_dp(n, arcs, k, both=False), cp)
                    self.assertEqual(exact_col_dp(n, arcs, k, both=True), c)
                    self.assertLessEqual(cp, wp)
                    self.assertLessEqual(c, w)

    def test_p4_k2_counterexample(self):
        arcs = [(0, 1), (1, 2), (2, 3)]
        cp, c, wp, w = exact_params_bruteforce(4, arcs, 2)
        self.assertEqual((cp, c, wp, w), (1, 2, 1, 3))

    def test_path_treedepth_formula(self):
        for n in range(1, 33):
            self.assertEqual(exact_wcol_inf_path_dp(n), n.bit_length())


if __name__ == "__main__":
    unittest.main()

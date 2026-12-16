#!/usr/bin/env python3
"""Tests for verify.py.  Run:  python3 -m unittest -v test_verify   (or pytest)."""
import math
import unittest

import verify as v


class TestPrimitives(unittest.TestCase):
    def test_primality_agrees_with_sieve(self):
        primes = set(v.sieve(20000))
        for m in range(20000):
            self.assertEqual(v.is_prime_trial(m), m in primes)
            self.assertEqual(v.is_prime_mr(m), m in primes)

    def test_strong_pseudoprimes_rejected(self):
        for m in (2047, 1373653, 25326001, 3215031751, 3825123056546413051):
            self.assertFalse(v.is_prime_mr(m))

    def test_valuations_agree_with_exact_binomials(self):
        for n in range(1, 130):
            for k in range(n + 1):
                c = math.comb(n, k)
                self.assertEqual(v.comb_exact(n, k), c)
                for q in (2, 3, 5, 7, 11):
                    e = v.nu(q, c)
                    self.assertEqual(v.nu_binom_legendre(q, n, k), e)
                    self.assertEqual(v.nu_binom_kummer(q, n, k), e)

    def test_lucas_domination(self):
        # q ∤ C(n,k)  iff  k ≼_q n
        for q in (2, 3, 5):
            for n in range(200):
                for k in range(n + 1):
                    self.assertEqual(math.comb(n, k) % q != 0, v.dominated(k, n, q))

    def test_dominated_candidates(self):
        for q in (2, 3, 5):
            for n in range(2, 400):
                want = [k for k in range(1, n + 1) if v.dominated(k - 1, n - 1, q)]
                self.assertEqual(v.dominated_candidates(n, q), want)


class TestPaperStatements(unittest.TestCase):
    """Our reading of the definitions reproduces statements made in the paper."""

    def test_granville_formula_for_b(self):
        for n in range(2, 220):
            p, e = v.largest_prime_power_le(n)
            self.assertEqual(v.soule_b(n), n - p**e)

    def test_conjecture_holds_for_small_odd_n(self):
        # the paper reports the conjecture verified for odd n <= 20000
        for n in range(3, 700, 2):
            if v.is_prime_power(n):
                continue
            p, _ = v.largest_prime_power_le(n)
            self.assertEqual(v.gcd_B1_exact(n), n * p, n)

    def test_paper_examples(self):
        # p | n examples named in the paper
        self.assertEqual(v.largest_prime_power_le(249), (3, 5))
        self.assertEqual(v.gcd_B1_exact(249), 249 * 3)
        # even exceptions named in the paper: gcd B_1(n) != n p
        for n in (12, 30, 42, 306):
            p, _ = v.largest_prime_power_le(n)
            self.assertNotEqual(v.gcd_B1_exact(n), n * p)
        # Theorem 4.6 remark: gcd B_1(2^r + 2) = 2 n p = 2^(r+2) + 8 for odd r >= 5
        for r in (5, 7, 9):
            self.assertEqual(v.gcd_B1_exact(2**r + 2), 2 ** (r + 2) + 8)
        # 519: k = 28 is admissible with k-1 ≼_3 n-1
        self.assertEqual(v.largest_prime_power_le(519), (2, 9))
        self.assertTrue(7 < 28 < 519 - 7 and math.gcd(519, 28) == 1 and v.dominated(27, 518, 3))

    def test_min_valuation_routines_on_small_n(self):
        for n in (45, 249, 519, 1353):
            p, e = v.largest_prime_power_le(n)
            b = n - p**e
            g = v.gcd_B1_exact(n)
            for q in v.factorize(n * p):
                a = v.min_nu_prefix(q, n, b)
                self.assertEqual(a, v.min_nu_kummer(q, n, b))
                self.assertEqual(a[0], v.nu(q, g))


class TestCounterexample(unittest.TestCase):
    n, p, b = v.N, v.P, v.B

    def test_data(self):
        self.assertEqual(self.n, 3**14 + 6)
        self.assertEqual(v.factorize(self.n), {3: 1, 5: 2, 63773: 1})
        self.assertEqual(v.largest_prime_power_le(self.n), (self.p, 1))
        self.assertEqual(self.n - self.p, self.b)

    def test_twelve_candidates_none_admissible(self):
        n, b = self.n, self.b
        cands = v.dominated_candidates(n, 3)
        self.assertEqual(cands, list(range(1, 7)) + list(range(3**14 + 1, 3**14 + 7)))
        self.assertEqual([k for k in cands if b < k < n - b and math.gcd(n, k) == 1], [])
        table = {k: math.gcd(n, k) for k in cands if b < k < n - b}
        self.assertEqual(table, {5: 5, 6: 3, 3**14 + 1: 5})

    def test_exact_binomials_small_k(self):
        # exact big-integer check of 9 | C(n,k) on the first admissible indices
        n, b = self.n, self.b
        ks = [k for k in range(b + 1, 400) if math.gcd(n, k) == 1]
        self.assertTrue(ks)
        for k in ks:
            self.assertEqual(math.comb(n, k) % 9, 0, k)

    def test_exact_binomial_at_minimiser(self):
        # C(n, 1594324) has about 4.4 million bits; its exact 3-adic valuation is 2
        c = math.comb(self.n, 1594324)
        self.assertEqual(math.gcd(self.n, 1594324), 1)
        self.assertEqual(c % 9, 0)
        self.assertNotEqual(c % 27, 0)

    def test_main_runs(self):
        v.main(quick=True)


if __name__ == "__main__":
    unittest.main()

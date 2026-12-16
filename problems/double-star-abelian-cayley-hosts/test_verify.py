import math
import unittest

import verify


class TestDoubleStarHosts(unittest.TestCase):
    def test_known_paper_examples(self):
        # arXiv:2611.38607 highlights eta(D_{9,5}) = 40 < 41 = f(9,5)
        self.assertEqual(verify.f_bound(9, 5), 41)
        self.assertEqual(verify.L_star_bruteforce(9, 5)[0], 40)
        self.assertEqual(verify.U_envelope(9, 5), 40)
        self.assertEqual(verify.L_star_fast(9, 5), 40)

    def test_equality_and_rigidity_small(self):
        for a in range(1, 35):
            for b in range(1, a + 1):
                l_val, mins = verify.L_star_bruteforce(a, b)
                self.assertEqual(l_val, verify.L_star_fast(a, b))
                self.assertEqual(l_val, verify.U_envelope(a, b))
                for h in mins:
                    self.assertEqual(
                        verify.ceil_div(a + b, h),
                        verify.ceil_div(a, h) + verify.ceil_div(b, h),
                    )

    def test_unbounded_gap_family(self):
        for h in [8, 20, 100, 1000]:
            a, b = 3 * h - 1, 2 * h - 1
            self.assertEqual(math.gcd(a, b), 1)
            self.assertEqual(verify.f_bound(a, b), 15 * h - 7)
            eta = verify.L_star_fast(a, b)
            self.assertLessEqual(eta, 14 * h)
            self.assertGreaterEqual(verify.f_bound(a, b) - eta, h - 7)


if __name__ == "__main__":
    unittest.main()

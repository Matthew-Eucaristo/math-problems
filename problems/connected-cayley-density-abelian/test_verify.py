from fractions import Fraction
import unittest

import verify


class TestConnectedCayleyDensityAbelian(unittest.TestCase):
    def test_table1_c6_times_c2(self):
        # C_6 x C_2 = (C_2 x C_2) x C_3 -> 3/4 in Table 1 of arXiv:2611.26732
        self.assertEqual(verify.rho_gen_formula(2, 1, 1, 3, 1), Fraction(3, 4))
        self.assertEqual(verify.rho_gen_bruteforce_dp(2, 1, 1, 3, 1), Fraction(3, 4))

    def test_c_P_and_counts(self):
        for p, u, v in [(2, 1, 2), (2, 1, 3), (2, 2, 2), (3, 1, 2)]:
            verify.verify_c_P_direct(p, u, v)

    def test_exact_match_dp(self):
        for params in [(2, 1, 2, 3, 1), (3, 1, 1, 2, 1), (2, 1, 1, 5, 1)]:
            self.assertEqual(verify.rho_gen_formula(*params), verify.rho_gen_bruteforce_dp(*params))


if __name__ == "__main__":
    unittest.main()

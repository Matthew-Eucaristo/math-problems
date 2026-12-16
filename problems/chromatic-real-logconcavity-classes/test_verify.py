from fractions import Fraction
import unittest
import sympy as sp

import verify


class TestChromaticRealLogConcavity(unittest.TestCase):
    def test_c4_symbolic_positivity(self):
        x, t = sp.symbols("x t")
        Q4 = (x - 1) * (x**2 - 3 * x + 3)
        diff = sp.expand((Q4**2 - Q4.subs(x, x - 1) * Q4.subs(x, x + 1)).subs(x, t + 2))
        self.assertEqual(diff, 3 * t**4 + 8 * t**3 + 5 * t**2 - 2 * t + 1)
        self.assertEqual(sp.expand(diff - (3 * t**4 + 8 * t**3 + 4 * t**2 + (t - 1) ** 2)), 0)

    def test_even_cycles_fail(self):
        x0 = Fraction(7, 3)
        for n in [6, 8, 10, 12]:
            self.assertLess(
                verify.P_cycle_exact(n, x0) ** 2,
                verify.P_cycle_exact(n, x0 - 1) * verify.P_cycle_exact(n, x0 + 1),
            )

    def test_two_odd_cycles_fail(self):
        x1 = Fraction(21, 10)
        p_mid = x1 * verify.Q_cycle_exact(5, x1) ** 2
        p_lo = (x1 - 1) * verify.Q_cycle_exact(5, x1 - 1) ** 2
        p_hi = (x1 + 1) * verify.Q_cycle_exact(5, x1 + 1) ** 2
        self.assertLess(p_mid**2, p_lo * p_hi)


if __name__ == "__main__":
    unittest.main()

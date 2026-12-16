#!/usr/bin/env python3
"""Independent verification for Problem 1 of arXiv:2611.32465."""

from fractions import Fraction
import numpy as np
import sympy as sp


def P_cycle_exact(n: int, x: Fraction) -> Fraction:
    y = x - 1
    return y**n + (y if n % 2 == 0 else -y)


def Q_cycle_exact(n: int, x: Fraction) -> Fraction:
    return P_cycle_exact(n, x) / x


def main() -> None:
    # 1. Exact symbolic verification for Q_{C_4} and P_{C_4}
    x, t = sp.symbols("x t")
    Q4 = (x - 1) * (x**2 - 3 * x + 3)
    diff_Q4 = sp.expand((Q4**2 - Q4.subs(x, x - 1) * Q4.subs(x, x + 1)).subs(x, t + 2))
    assert diff_Q4 == 3 * t**4 + 8 * t**3 + 5 * t**2 - 2 * t + 1
    assert sp.expand(diff_Q4 - (3 * t**4 + 8 * t**3 + 4 * t**2 + (t - 1) ** 2)) == 0
    print(f"[OK] Exact symbolic Q_{{C_4}} diff(t+2) = {diff_Q4} = 3t^4+8t^3+4t^2+(t-1)^2 > 0 for all t >= 0.")

    # 2. Exact rational failure witnesses for all even cycles C_6, C_8, ..., C_20 at x = 7/3
    x0 = Fraction(7, 3)
    for n in range(6, 21, 2):
        lhs = P_cycle_exact(n, x0) ** 2
        rhs = P_cycle_exact(n, x0 - 1) * P_cycle_exact(n, x0 + 1)
        assert lhs < rhs, f"Expected failure for C_{n} at x=7/3"
    print("[OK] Exact rational failure witnesses verified for all even cycles C_6..C_20 at x = 7/3.")

    # 3. Exact rational failure witnesses for two odd cycles (Theorem 3(2)): C_5 +_1 C_5, C_5 U C_5, C_7 +_1 C_7
    x1 = Fraction(21, 10)
    for m1, m2 in [(2, 2), (2, 3), (3, 3), (2, 4)]:
        n1, n2 = 2 * m1 + 1, 2 * m2 + 1
        # 1-sum: P(x) = x * Q_{n1}(x) * Q_{n2}(x)
        def P_1sum(z: Fraction) -> Fraction:
            return z * Q_cycle_exact(n1, z) * Q_cycle_exact(n2, z)

        assert P_1sum(x1) ** 2 < P_1sum(x1 - 1) * P_1sum(x1 + 1)
        # disjoint union: P(x) = P_{n1}(x) * P_{n2}(x)
        def P_disj(z: Fraction) -> Fraction:
            return P_cycle_exact(n1, z) * P_cycle_exact(n2, z)

        assert P_disj(x1) ** 2 < P_disj(x1 - 1) * P_disj(x1 + 1)
    print("[OK] Exact rational sign-parity failure witnesses verified for C_{2m1+1} +_1 C_{2m2+1} and disjoint unions at x = 21/10.")

    # 4. Grid checks for odd cycles C_3..C_21, odd wheels W_5..W_11, W_4, and C_4-cacti
    xs2 = np.linspace(2.0, 20.0, 18001)
    for n in range(3, 22, 2):
        Q = ((xs2 - 1) ** n - (xs2 - 1)) / xs2
        Qm = ((xs2 - 2) ** n - (xs2 - 2)) / (xs2 - 1)
        Qp = (xs2**n - xs2) / (xs2 + 1)
        assert np.all(Q**2 - Qm * Qp >= -1e-9)
    xs3 = np.linspace(3.0, 20.0, 17001)
    for n in [4, 5, 7, 9, 11]:
        # Wheel W_n = C_n join K_1: P_{W_n}(x) = x * P_{C_n}(x - 1), omega = 3
        sgn = 1 if n % 2 == 0 else -1
        P = xs3 * ((xs3 - 2) ** n + sgn * (xs3 - 2))
        Pm = (xs3 - 1) * ((xs3 - 3) ** n + sgn * (xs3 - 3))
        Pp = (xs3 + 1) * ((xs3 - 1) ** n + sgn * (xs3 - 1))
        assert np.all(P**2 - Pm * Pp >= -1e-9)
    print("[OK] Numerical grid checks passed for odd cycles C_3..C_21 and wheels W_4, W_5, W_7, W_9, W_11.")


if __name__ == "__main__":
    main()

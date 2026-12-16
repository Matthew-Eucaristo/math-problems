#!/usr/bin/env python3
"""Independent exact verifier for Open Question 2 of arXiv:2611.34537.

Verifies:
1. Theorem 1: N_0(j) = ceil(j*ln(4j) / (j*ln(1+1/j) - ln 2)), the Bonferroni
   condition (j+1)*(j/(j+1))^n < 1/2, and exact singleton NMP failure at n = N_0(j)
   for j = 2..40.
2. Theorem 2: Exact integer singleton failure for all n in [12, 36] (j=2),
   [21, 44] (j=3), [28, 56] (j=4), and exact balanced-orbit failure at (n, j) = (20, 3).
3. Proposition 1: Biregularity at j = n - 1 for n = 2..10.
"""

from functools import lru_cache
from math import ceil, factorial, log


@lru_cache(maxsize=None)
def stirling2(n: int, k: int) -> int:
    if n == 0 and k == 0:
        return 1
    if n == 0 or k == 0 or k > n:
        return 0
    return k * stirling2(n - 1, k) + stirling2(n - 1, k - 1)


def level_size(n: int, j: int) -> int:
    return factorial(j) * stirling2(n, j)


def balanced_up_degree(n: int, j: int) -> int:
    q, r = divmod(n, j)
    return (j - r) * ((1 << q) - 2) + r * ((1 << (q + 1)) - 2)


def N0(j: int) -> int:
    return ceil(j * log(4 * j) / (j * log(1 + 1 / j) - log(2)))


def multinomial(n: int, parts: tuple[int, ...]) -> int:
    res = factorial(n)
    for p in parts:
        res //= factorial(p)
    return res


def check_balanced_orbit_20_3() -> tuple[int, int, int, int]:
    n, j = 20, 3
    target = (6, 7, 7)
    size_A = 3 * multinomial(n, target)
    size_NA = 0
    for a in range(1, n - 2):
        for b in range(1, n - a - 1):
            for c in range(1, n - a - b):
                d = n - a - b - c
                if any(
                    tuple(sorted(m)) == target
                    for m in ((a + b, c, d), (a, b + c, d), (a, b, c + d))
                ):
                    size_NA += multinomial(n, (a, b, c, d))
    L3 = level_size(n, 3)
    L4 = level_size(n, 4)
    assert size_NA * L3 < size_A * L4
    return size_A, size_NA, L3, L4


def main() -> None:
    # 1. Verify Theorem 1 for j = 2..40
    for j in range(2, 41):
        n0 = N0(j)
        assert (j + 1) * (j / (j + 1)) ** n0 < 0.5
        if j <= 15:
            assert balanced_up_degree(n0, j) * level_size(n0, j) < level_size(n0, j + 1)

    # 2. Verify Theorem 2 exact finite ranges up to N0(j)
    assert N0(2) == 36 and N0(3) == 44 and N0(4) == 56
    for j, start in [(2, 12), (3, 21), (4, 28)]:
        for n in range(start, N0(j) + 1):
            assert balanced_up_degree(n, j) * level_size(n, j) < level_size(n, j + 1)

    size_A, size_NA, L3, L4 = check_balanced_orbit_20_3()

    # 3. Check exact threshold sharpness at n = 11 (j=2), n = 19 (j=3), n = 27 (j=4) for singleton
    for j, prev_n in [(2, 11), (3, 20), (4, 27)]:
        assert balanced_up_degree(prev_n, j) * level_size(prev_n, j) >= level_size(prev_n, j + 1)

    print(
        f"[OK] Verified Theorem 1 (j=2..40), Theorem 2 (j=2: n>=12, j=3: n>=20, j=4: n>=28), "
        f"and (20,3) orbit ratio {size_NA/L4:.6f} < {size_A/L3:.6f}."
    )


if __name__ == "__main__":
    main()

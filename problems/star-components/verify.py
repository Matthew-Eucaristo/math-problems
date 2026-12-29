"""Exact arithmetic for balanced hosts and the first change of winner for a=4."""
from math import comb, factorial, lcm


def copies(n, a, ell, m):
    """Coefficient of z**ell for the m balanced components, zeros included."""
    if m < ell or n < m:
        return 0
    q, h = divmod(n, m)
    x = comb(q - 1, a - 1)
    y = comb(q, a - 1)
    return sum(comb(h, j) * comb(m - h, ell - j) * x**(ell-j) * y**j
               for j in range(max(0, ell - m + h), min(h, ell) + 1))


def best(n, a, ell):
    """Return value and all maximizing component counts for n >= a*ell."""
    assert a >= 4 and ell >= 1 and n >= a * ell
    r = a - 1
    p = r * ell
    top, winners = 0, []
    scale = factorial(r)**ell
    for m in range(ell, n // a + 1):
        # The decreasing leading constants bound all remaining m as well.
        if ((m + 1) * m**p < (m + 1 - ell) * (m + 1)**p
                and comb(m, ell) * n**p < top * scale * m**p):
            break
        v = copies(n, a, ell, m)
        if v > top:
            winners = []
            top = v
        if v == top:
            winners.append(m)
    return top, winners


def threshold(a):
    def fails(i):
        e = (a - 1) * i
        return i**e > (i + 1)**(e - 1)
    lo, hi = 1, 2
    while not fails(hi):
        lo, hi = hi, 2 * hi
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if fails(mid):
            hi = mid
        else:
            lo = mid
    return lo


def cutoff():
    # For n >= N, the lower bound for 19 beats the upper bound for 20.
    # The latter bounds every m >= 20 by the ratio lemma.
    N = 10_000
    assert 19 * (N - 76)**54 * 20**54 > comb(20, 18) * N**54 * 19**54
    assert 21 * 20**54 < (21 - 18) * 21**54
    for n in range(72, N):
        winner = 18 if n < 4388 or 4390 <= n < 4398 else 19
        assert best(n, 4, 18)[1] == [winner], n

    # On each residue class the difference is a polynomial of degree at most
    # 54. Its forward differences are the binomial basis coefficients.
    step = lcm(18, 19)
    for first in range(4398, 4398 + step):
        row = [copies(n, 4, 18, 19) - copies(n, 4, 18, 18)
               for n in (first + step*i for i in range(55))]
        for j in range(55):
            assert row[0] > 0, (first, j)
            row = [b - a for a, b in zip(row, row[1:])]
    print(N - 72, "integer comparisons and", step, "positive difference tables")


if __name__ == "__main__":
    limits = [threshold(a) for a in range(4, 9)]
    assert limits == [17, 51, 144, 399, 1092]
    print("Largest eventual ell for a=4 to 8", limits)
    cutoff()

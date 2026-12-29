"""Exact size tests and two ways of computing the claimed extremal value."""
from math import comb, factorial, prod


def sufficient(k, ell, r):
    t = (k - 2) // 2
    assert k >= 7 and 2 <= ell <= t
    if r < 4 * (t + 1):
        return False
    j = r - ell - 1
    return ((2*t + 1)**j * t * (t+2) * (4*k)**ell
            < (2*t + 2)**j * factorial(ell))


def first_sufficient(k, ell):
    low, high = 0, 1
    while not sufficient(k, ell, high):
        low, high = high, 2 * high
    while high - low > 1:
        r = (low + high) // 2
        if sufficient(k, ell, r):
            high = r
        else:
            low = r
    return high + 1  # order a includes the center


def count(k, n, a, ell):
    assert sufficient(k, ell, a - 1)
    if n < ell*a:
        return 0
    t = (k - 2) // 2
    return comb(t, ell) * prod(comb(n-ell-i*(a-1), a-1) for i in range(ell))


def check(k, ell):
    a = first_sufficient(k, ell)
    assert not sufficient(k, ell, a - 2)
    t = (k - 2) // 2
    n = ell*a
    assert n >= 2*(t+1)*(ell+1)
    # The gap in the rearranged degree inequality increases with n.
    assert 2*(t+1)*n - 2*(n-t-1) <= (2*t+1)*(n-ell)
    assert count(k, n-1, a, ell) == 0
    for i in [0, 1, k, 2*k]:
        # Pick all leaves together, then partition them into equal blocks.
        s = ell * (a - 1)
        y = comb(t, ell) * comb(s+i, s) * (factorial(s)//factorial(a-1)**ell)
        assert count(k, n+i, a, ell) == y
        x = count(k, n+i, a, ell)
        assert count(k, n+i+1, a, ell) * (i+1) == x * (s+i+1)
    return a


if __name__ == "__main__":
    tab = [check(k, 2) for k in range(7, 13)]
    print("Sufficient star sizes at k=7 through 12", tab)
    assert tab == [49, 71, 73, 98, 100, 126]
    tests = [(k, ell) for k in range(7, 39)
             for ell in range(2, min(6, (k-2)//2) + 1)]
    for k, ell in tests:
        check(k, ell)
    print(len(tests), "pairs of path lengths and numbers of stars")
    print("k=7, n=98, a=49", count(7, 98, 49, 2))

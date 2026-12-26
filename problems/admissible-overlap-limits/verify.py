"""Exact finite law and rigorous enclosures, with an independent brute check."""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import permutations
from math import comb, factorial


def weight(n, j, profile):
    numerator = sum(comb(j, s)*comb(n-j, j-s)*factorial(s) for s in profile)
    return Fraction(numerator, comb(n, j)*factorial(j))


@cache
def law(n, prefix):
    """Probability of AO = prefix union {n}, for max(prefix) < n."""
    if n == 1:
        assert prefix == (0,)
        return Fraction(1)
    m = prefix[-1]
    assert 0 < m < n
    return (weight(n, m, prefix)*law(m, prefix[:-1])
            - sum(weight(n, j, prefix+(j,))*law(j, prefix) for j in range(m+1, n)))


def bracket(prefix, r):
    m = prefix[-1]
    base = law(m, prefix[:-1])
    hi = base/factorial(m) - sum(law(j, prefix)/factorial(j) for j in range(m+1, r+1))
    return hi - base/(r*factorial(r)), hi


def actual(p):
    # Symbols are 0..n−1, so the j bottommost symbols are already standardized.
    def overlap(j):
        ranks = {x: i for i, x in enumerate(sorted(p[:j]))}
        return [ranks[x] for x in p[:j]] == [x for x in p if x < j]
    return tuple(j for j in range(len(p)) if overlap(j))


if __name__ == "__main__":
    for n in range(2, 9):
        actual_counts = Counter(actual(p) for p in permutations(range(n)))
        for bits in range(1 << (n - 2)):
            prefix = (0, 1) + tuple(j for j in range(2, n) if bits & (1 << (j-2)))
            assert law(n, prefix)*factorial(n) == actual_counts[prefix]
        print(n, actual_counts[0, 1])
    for profile in ((0,1), (0,1,2), (0,1,3), (0,1,4,6)):
        lo, hi = bracket(profile, 18)
        print(profile, lo, hi, float(hi))
        assert hi - lo < Fraction(1, 10**17)
        assert lo >= 0

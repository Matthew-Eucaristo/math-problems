"""Build the padding and compare exact, unordered partition counts (Python 3.10+)."""

from functools import cache
from itertools import combinations, permutations
from math import factorial, isqrt


def avoid312(w):
    return not any(a > c > b for a, b, c in combinations(w, 3))


def inverse(w):
    return tuple(w.index(x) + 1 for x in range(1, len(w) + 1))


def blocks(size, copies):
    return tuple(i * size + j for i in range(copies) for j in range(size, 0, -1))


def pad(w, k, P, M):
    """Return the permutation, with no assumptions about avoidance."""
    if (
        sorted(w) != list(range(1, len(w) + 1))
        or not w
        or not 1 <= k <= P
        or len(w) % k
        or M < len(w) // k
    ):
        raise ValueError(
            "Need a nonempty permutation, k dividing n, P >= k and M >= n/k"
        )
    m = len(w) // k
    gap = P - k
    core = tuple(w) + tuple(len(w) + x for x in blocks(k, M - m))
    return (
        tuple(x + gap for x in core)
        + blocks(gap, 1)
        + tuple(k * M + gap + x for x in blocks(gap, M - 1))
    )


def prime_at_least(x):
    p = max(2, x)
    while any(p % d == 0 for d in range(2, isqrt(p) + 1)):
        p += 1
    return p


def targets(k, m):
    p = prime_at_least(k)
    M = p
    while M < m:
        M *= p
    q = prime_at_least(max(k, m))
    return (p, M), (q, q)


def partitions(w, k):
    """Exact cover. Choose the unique class containing the first free entry."""
    n = len(w)
    if k < 1 or n % k:
        raise ValueError("k must divide n")
    m = n // k
    groups = [[] for _ in w]

    def grow(start, last, need, mask, first):
        if not need:
            groups[first].append(mask)
            return
        for j in range(start, n - need + 1):
            if w[j] > last:
                grow(j + 1, w[j], need - 1, mask | (1 << j), first)

    for first, x in enumerate(w):
        grow(first + 1, x, m - 1, 1 << first, first)

    @cache
    def count(mask):
        if not mask:
            return 1
        i = (mask & -mask).bit_length() - 1
        return sum(count(mask ^ g) for g in groups[i] if mask & g == g)

    return count((1 << n) - 1)


def check():
    cases = quantified = 0
    for n in range(1, 7):
        for w in permutations(range(1, n + 1)):
            if not avoid312(w):
                continue
            for k in range(1, n + 1):
                if n % k:
                    continue
                m = n // k
                old = partitions(w, k)
                for P in range(k, k + 3):
                    for M in range(m, m + 3):
                        if P * M > 16:
                            continue
                        out = pad(w, k, P, M)
                        assert sorted(out) == list(range(1, P * M + 1)) and avoid312(
                            out
                        )
                        expected = (
                            old * factorial(k) ** (M - m) * factorial(P - k) ** (M - 1)
                        )
                        assert (
                            partitions(out, P)
                            == expected
                            == partitions(inverse(out), P)
                        )
                        cases += 1
                if max(k, m) > 3:
                    continue
                for i, (P, M) in enumerate(targets(k, m)):
                    out = pad(w, k, P, M)
                    profile = [
                        partitions(out, d) > 0
                        for d in range(2, P * M)
                        if P * M % d == 0
                    ]
                    assert profile and all(profile) == bool(old)
                    if i == 1:
                        assert len(profile) == 1 and any(profile) == bool(old)
                    quantified += 1
    assert pad((2, 1, 4, 3), 2, 3, 3) == (3, 2, 5, 4, 7, 6, 1, 8, 9)
    for k in range(1, 201):
        for m in (1, 2, 5, 11, 71, 256, 4096):
            (p, M), (q, Q) = targets(k, m)
            assert max(2, k) <= p < 2 * max(2, k) and m <= M <= p * m
            assert max(2, k, m) <= q == Q < 2 * max(2, k, m)
    print(
        cases, "count identities in both orientations,", quantified, "quantified tests"
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check()

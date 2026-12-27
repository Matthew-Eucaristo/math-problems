"""Certify the residual cases for Q178. Python 3.10+, no dependencies.

With --emit, write one row per length to stdout for replay by replay.cpp.
A row has n p q r alpha followed by one cut per (d,k), in ascending order.
"""

import sys
from bisect import bisect_right
from collections import Counter
from itertools import product
from math import gcd, isqrt

LIMIT = 750_168_042_778


def gap(d, a, b):
    """True if d is outside the semigroup of coprime a,b."""
    return d * pow(a, -1, b) % b * a > d


def odd_primes(limit):
    sieve = bytearray([1]) * (limit + 1)
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytes((limit - i * i) // i + 1)
    return [i for i in range(3, limit + 1, 2) if sieve[i]]


def candidates(limit):
    # r < pq implies r^2 < n. The other primes are even smaller.
    primes = odd_primes(isqrt(limit))
    for p in primes:
        if p**6 >= limit:
            break
        for q in primes:
            if q <= p:
                continue
            if q >= p * p or (p * q) ** 3 >= limit:
                break
            lo = q * q // p
            hi = min(p * q - 1, limit // (p**3 * q * q))
            for r in primes[bisect_right(primes, lo) : bisect_right(primes, hi)]:
                if not gap(r, p, q) or not gap(q * q, p, r):
                    continue
                for alpha in (3, 4):
                    power = p**alpha
                    n = power * q**2 * r
                    if n > limit or not gap(power, q, r):
                        continue
                    target = power // p * q
                    if all(gap(target - z * r, power, q * q)
                           for z in range(target // r + 1)):
                        yield n, p, q, r, alpha


def divisors(p, q, r, alpha):
    return sorted(p**x * q**y * r**z for x, y, z in
                  product(range(alpha + 1), range(3), range(2)))[1:-1]


def method(L, H, sizes, i):
    """Check the one- or two-sided certificate for a cut at i blocks."""
    X = i * L
    s = X % H
    if not s:
        return None
    left = max(X % h for h in sizes)
    if left + max((L - X) % h for h in sizes) > L:
        return None
    if left < s:
        return "one"
    if any(X % h >= s and -X % h >= H - s for h in sizes):
        return None
    if max(-X % h for h in sizes) + max((L + X) % h for h in sizes) <= L:
        return "both"
    return None


def probes(k, d, powers):
    # Fast proposals only. Failure to find a cut aborts the entire survey.
    for a in powers:
        if k % a == 0:
            yield k // a
            for b in powers:
                if gcd(a, b) == 1:
                    yield k // a * pow(b, -1, a)
    yield from range(1, min(k, 5000))
    g = gcd(k, d)
    inverse = pow(d // g, -1, k // g)
    for t in range(1, min(k // g, 5000)):
        yield t * inverse % (k // g)


def certificates(n, p, q, r, alpha, stats):
    ds = divisors(p, q, r, alpha)
    powers = (p, q, r, p**2, p**3, p**4, q**2)
    for d in ds:
        for k in ds:
            if k >= d:
                break
            if not d % k:
                continue
            # A superset of the possible active minima. k itself is included.
            keys = [k] + [j for j in ds if k < j < d and d % j and j % k]
            sizes = [n // j for j in keys]
            for i in probes(k, d, powers):
                assert 0 < i < k
                label = method(n // k, n // d, sizes, i)
                if label:
                    stats[label] += 1
                    yield i
                    break
            else:
                raise ArithmeticError("unresolved", n, d, k, keys)


def obstruction_to_method():
    p, q, r = 37, 131, 863
    assert p**3 * q**2 * r == LIMIT + 1
    d = p**2 * q
    assert all(gap(t, a, b) for t, a, b in
               [(p**3, q, r), (q**2, p, r), (r, p, q)])
    assert all(gap(d - z * r, p**3, q**2) for z in range(d // r + 1))
    # Every d-cell with an interior r-grid point misses another required grid.
    for i in range(1, r):
        cell = i * d // r
        assert i * d % r
        assert any((cell * j // d + 1) * d >= (cell + 1) * j
                   for j in (p**3, q**2))
    print("No common open cell for 863, 17161 and 50653 at d =", d,
          file=sys.stderr)


def run():
    if not __debug__:
        raise SystemExit("Enable assertions")
    rows = sorted(candidates(LIMIT))
    assert len(rows) == 4900
    assert Counter(row[-1] for row in rows) == {3: 4875, 4: 25}
    stats = Counter()
    for row in rows:
        cuts = list(certificates(*row, stats))
        if "--emit" in sys.argv:
            print(*row, *cuts)
    assert sum(stats.values()) == 589875
    print(len(rows), "lengths,", dict(stats), file=sys.stderr)
    obstruction_to_method()


if __name__ == "__main__":
    run()

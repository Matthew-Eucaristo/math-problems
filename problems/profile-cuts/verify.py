"""Construct increasing-root witnesses and check universality up to 10**6.

Standard Python 3.10+. Run with --emit to also print the classification
as a string of bits in order from n=1 to n=1,000,000 on stdout.
"""

import sys
from array import array
from collections import Counter
from itertools import combinations
from math import gcd, isqrt

LIMIT = 10**6


def bounds(n, keys, i):
    """Number of exposed entries on the two sides of boundary i."""
    x = i * (n // keys[0])
    return (max(x % (n // k) for k in keys), max((-x) % (n // k) for k in keys))


def construct(n, keys):
    """One-based values, zero-based positions. keys are the minimal counts."""
    keys = sorted(keys)
    if not keys:
        return tuple(range(n, 0, -1))
    if any(k <= 1 or k >= n or n % k for k in keys):
        raise ValueError("Use proper nontrivial divisors")
    L = n // keys[0]
    # Linked list of positions in increasing value order. n is the end tag.
    nxt = list(range(1, n + 1))
    head = 0
    nxt[L - 1] = n
    for i in range(1, keys[0]):
        a, b = bounds(n, keys, i)
        start = i * L
        if b:
            pivot = start - L + a - 1
            nxt[start + L - 1] = nxt[pivot]
            nxt[pivot] = start + L - b
        nxt[start + L - b - 1] = head
        head = start
    word = [0] * n
    for value in range(1, n + 1):
        assert head < n and not word[head]
        word[head] = value
        head = nxt[head]
    assert head == n
    return tuple(word)


def cut(n, keys, d):
    """A sufficient negative certificate. None means no certificate found."""
    k = keys[0]
    L = n // k
    H = n // d
    for i in range(1, k):
        need = (i * L) % H
        if not need:
            continue
        a = max(i * L % (n // j) for j in keys)
        if a < need and a + max((1 - i) * L % (n // j) for j in keys) <= L:
            return i
    return None


def factors(n, spf):
    out = []
    while n > 1:
        p = spf[n]
        power = 1
        while n % p == 0:
            power *= p
            n //= p
        out.append((p, power))
    return out


def divisors(fs):
    ds = [1]
    for p, power in fs:
        old = ds.copy()
        h = p
        while h <= power:
            ds.extend(d * h for d in old)
            h *= p
    return sorted(ds)[1:-1]


def generated(x, a, b):
    """Existence of a nonnegative representation, for coprime a,b."""
    return a * (x * pow(a, -1, b) % b) <= x


def classify(fs, stats):
    if len(fs) <= 2:
        stats["at most two"] += 1
        return True
    if len(fs) >= 4:
        stats["at least four"] += 1
        return False
    for i, (_, power) in enumerate(fs):
        if generated(power, fs[(i + 1) % 3][0], fs[(i + 2) % 3][0]):
            stats["three, obstruction"] += 1
            return False
    # Check every d and every possible smallest generator k below d.
    # The union of all possible minima gives the hardest inequalities.
    n = fs[0][1] * fs[1][1] * fs[2][1]
    ds = divisors(fs)
    for d in ds:
        possible = [j for j in ds if d % j]
        for k in possible:
            if k > d:
                break
            keys = [k] + [j for j in possible if j > k and j % k]
            if cut(n, keys, d) is None:
                raise ArithmeticError("undecided", n, d, k, keys)
            stats["cuts"] += 1
    stats["three, certified"] += 1
    return True


def survey(limit):
    spf = array("I", range(limit + 1))
    for i in range(2, isqrt(limit) + 1):
        if spf[i] == i:
            for j in range(i * i, limit + 1, i):
                if spf[j] == j:
                    spf[j] = i
    stats = Counter()
    bits = bytearray()
    for n in range(1, limit + 1):
        bits.append(48 + classify(factors(n, spf), stats))
    print(dict(stats), file=sys.stderr)
    print("universal", bits.count(49), "obstructed", bits.count(48), file=sys.stderr)
    return bits


def check_positive(w, keys):
    """Reconstruct the exact partition for each requested generator."""
    n = len(w)
    k = keys[0]
    L = n // k
    for j in keys:
        h = n // j
        groups = []
        for i in range(k):
            lo = i * L
            hi = lo + L
            take = (-lo) % h
            give = hi % h
            assert take + give <= L
            if give:
                groups.append(w[lo : lo + give] + w[hi + L - (h - give) : hi + L])
            for pos in range(lo + give, hi - take, h):
                groups.append(w[pos : pos + h])
        assert len(groups) == j and all(
            len(g) == h and sorted(g) == list(g) for g in groups
        )
        assert sorted(x for g in groups for x in g) == list(range(1, n + 1))


def check_constructions():
    tests = overlaps = 0
    for n in (36, 72, 100, 105, 144, 216, 225, 315, 432, 864):
        ds = [d for d in range(2, n) if not n % d]
        for t in range(1, len(ds) + 1):
            found = False
            for keys in combinations(ds, t):
                if any(b % a == 0 for a, b in combinations(keys, 2)):
                    continue
                found = True
                w = construct(n, keys)
                check_positive(w, keys)
                k = keys[0]
                L = n // k
                assert all(w[i * L] < w[(i - 1) * L] for i in range(1, k))
                overlaps += any(
                    bounds(n, keys, i)[0] + bounds(n, keys, i - 1)[1] > L
                    for i in range(1, k)
                )
                for d in ds:
                    if d < k or any(d % j == 0 for j in keys):
                        continue
                    i = cut(n, keys, d)
                    assert i is not None, (n, keys, d)
                    stop = i * L
                    right_max = max(w[stop:])
                    assert sum(x < right_max for x in w[:stop]) < stop % (n // d)
                tests += 1
            if not found:
                break
    print(tests, "constructions including", overlaps, "with overlap", file=sys.stderr)


def check_pairs():
    pairs = 0
    for n in range(2, 301):
        ds = [d for d in range(2, n) if n % d == 0]
        for a, b in combinations(ds, 2):
            if b % a == 0:
                continue
            keys = (a, b)
            g = gcd(a, b)
            for d in ds:
                if d >= a and (d % g or not generated(d // g, a // g, b // g)):
                    assert cut(n, keys, d) is not None, (n, a, b, d)
            pairs += 1
    print(pairs, "two-generator cases through length 300", file=sys.stderr)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    check_constructions()
    check_pairs()
    result = survey(LIMIT)
    if "--emit" in sys.argv:
        sys.stdout.buffer.write(result + b"\n")

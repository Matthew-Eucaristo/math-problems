"""Check the first additive obstruction requiring three distinct counts.

Search A uses the reductions in the note and modular inverses. Search B
allows all larger primes up to the product bound, without assuming r < pq.
It uses a sieve and searches nonnegative coefficients directly.
"""

from itertools import combinations
from math import isqrt, prod

FIRST = 138_707_503


def prime(n):
    return n > 1 and all(n % i for i in range(2, isqrt(n) + 1))


def by_residues():
    def pair(d, a, b):
        return d * pow(a, -1, b) % b * a <= d

    tested = 0
    candidates = {}
    # p^6 < n, p^3 q^3 < n, r < pq, P = p^alpha with alpha >= 3.
    p = 2
    while p**6 < FIRST:
        if prime(p):
            q = p + 1
            while (p * q) ** 3 < FIRST:
                if prime(q):
                    upper = min(p * q - 1, FIRST // (p**3 * q**2))
                    for r in range(q + 1, upper + 1):
                        if not prime(r):
                            continue
                        P = p**3
                        while P * q**2 * r <= FIRST:
                            tested += 1
                            if not (pair(r, p, q) or pair(q**2, p, r) or pair(P, q, r)):
                                d = P // p * q
                                candidates[P * q**2 * r] = any(
                                    pair(d - z * r, P, q**2)
                                    for z in range(d // r + 1)
                                )
                            P *= p
                q += 1
        p += 1
    print(tested, "prime-power triples in the reduced search")
    return candidates


def by_enumeration():
    # Even lengths with three distinct primes already have a pair obstruction.
    top = FIRST // (3**3 * 5**2)
    sieve = bytearray([1]) * (top + 1)
    for p in range(2, isqrt(top) + 1):
        if sieve[p]:
            for i in range(p * p, top + 1, p):
                sieve[i] = 0
    primes = [i for i in range(3, top + 1) if sieve[i]]

    def pair(d, a, b):
        return any((d - x * a) % b == 0 for x in range(d // a + 1))

    candidates = {}
    tested = 0
    for i, p in enumerate(primes):
        if p**6 > FIRST:
            break
        for j in range(i + 1, len(primes)):
            q = primes[j]
            if (p * q) ** 3 > FIRST:
                break
            P = p**3
            while P * q**3 < FIRST:
                for k in range(j + 1, len(primes)):
                    r = primes[k]
                    n = P * q**2 * r
                    if n > FIRST:
                        break
                    tested += 1
                    if pair(r, q, p) or pair(q**2, r, p) or pair(P, r, q):
                        continue
                    d = n // (p * q * r)
                    candidates[n] = any(
                        pair(d - x * P, r, q**2) for x in range(d // P + 1)
                    )
                P *= p
    print(tested, "odd prime-power triples in the product-only search")
    return candidates


def reachable(d, counts):
    # Unbounded subset sum. No requirement on the intermediate totals.
    ok = bytearray(d + 1)
    ok[0] = 1
    for k in counts:
        for i in range(k, d + 1):
            if ok[i - k]:
                ok[i] = 1
    return bool(ok[d])


def small_range():
    for n in range(1, 2501):
        # Direct definition: for each missing d take all eligible nondivisors of d.
        ds = [x for x in range(2, n) if n % x == 0]
        direct = any(reachable(d, [x for x in ds if d % x]) for d in ds)
        # Lift to a subset of full prime powers and test just the canonical d.
        powers = {}
        for p in ds:
            if prime(p):
                power = p
                while n % (power * p) == 0:
                    power *= p
                powers[p] = power
        lifted = any(
            reachable(n // prod(s), [powers[p] for p in s])
            for size in range(2, len(powers) + 1)
            for s in combinations(powers, size)
        )
        assert direct == lifted, n
    print("Direct and lifted obstructions agree at lengths 1 through 2500")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    small_range()
    a = by_residues()
    b = by_enumeration()
    assert a == b and len(a) == 13
    assert [n for n in a if a[n]] == [FIRST]
    p, q, r = 11, 23, 197
    assert all(map(prime, (p, q, r))) and p**3 * q**2 * r == FIRST
    d = FIRST // (p * q * r)
    assert d == 2783 == p**3 + 2 * q**2 + 2 * r
    assert all(FIRST % k == 0 and d % k for k in (p**3, q**2, r))
    print(len(a), "pass the pair tests. Only", FIRST, "has a triple obstruction.")

"""Check disjoint infinite orbits and a certified prefix of OEIS A381464."""
from collections import defaultdict
from functools import cache
from itertools import combinations
from math import gcd


@cache
def valuations(n):
    powers = {}
    p = 2
    while p*p <= n:
        if n % p == 0:
            powers[p] = 0
            while n % p == 0:
                powers[p] += 1
                n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        powers[n] = 1
    return powers


def support(seed):
    a, b = seed
    return frozenset(valuations(a)) | frozenset(valuations(b))


def terms(seed, limit):
    a, b = seed
    while a <= limit:
        yield a
        a, b = b, a*b


def vectors(seed, primes, bound):
    a, b = seed
    va, vb = valuations(a), valuations(b)
    x = tuple(va.get(p, 0) for p in primes)
    y = tuple(vb.get(p, 0) for p in primes)
    f, g = 0, 1
    while f <= bound:
        yield x
        x, y = y, tuple(i+j for i, j in zip(x, y))
        f, g = g, f+g


def disjoint(first, second):
    """Decide disjointness for any two increasing seed pairs with first entry >= 2."""
    assert all(2 <= a < b for a, b in (first, second))
    limit = max(first[1], second[1])
    if not set(terms(first, limit)).isdisjoint(terms(second, limit)):
        return False
    primes = sorted(support(first))
    if support(first) != support(second):
        return True
    bound = 2*limit.bit_length()**3
    return set(vectors(first, primes, bound)).isdisjoint(vectors(second, primes, bound))


def exact_prefix(n):
    # Reference implementation. Uses the decision procedure even on skipped candidates.
    seeds = []
    values = [0, 1]
    for k in range(2, n+1):
        for seed in seeds:
            chain = list(terms(seed, k))
            if chain[-1] == k:
                values.append(seed[1] if len(chain) == 1 else chain[-2]*k)
                break
        else:
            for b in range(k+1, k*(k+1)):
                if all(disjoint(seed, (k, b)) for seed in seeds):
                    seeds.append((k, b))
                    values.append(b)
                    break
            else:
                raise AssertionError('Fresh prime bound failed')
    return values


def greedy(n):
    state = {1: 1}
    seeds = []
    for k in range(2, n+1):
        if k not in state:
            b = k+1
            while b in state:
                b += 1
            state[k] = b
            seeds.append((k, b))
        b = state[k]
        assert b not in state
        state[b] = k*b
    return [0]+[state[k] for k in range(1, n+1)], seeds


def certify(n):
    values, seeds = greedy(n)
    # Compare every term of every orbit up to the largest seed endpoint.
    # Higher terms can meet only in a common support bucket.
    limit = max(b for _, b in seeds)
    groups = defaultdict(list)
    occupied = set()
    tests = 0
    for seed in seeds:
        for v in terms(seed, limit):
            assert v not in occupied
            occupied.add(v)
        bucket = groups[support(seed)]
        for prior in bucket:
            assert disjoint(prior, seed), (prior, seed)
            tests += 1
        bucket.append(seed)
    assert len(occupied) >= n-1 and all(k in occupied for k in range(2, n+1))
    assert max(b-a for a, b in seeds) <= 2
    assert all(b < a*(a+1) for a, b in seeds)
    assert values[:301] == exact_prefix(300)
    print(n, 'indices,', len(seeds), 'seeds,', tests,
          'equal-support comparisons,', sum(b-a == 2 for a, b in seeds), 'two-step choices.')
    return values


def test_pairs():
    # The same product 72 is reached at indices 3 and 2.
    assert not disjoint((2, 6), (8, 9))
    assert not disjoint((2, 3), (6, 7))
    assert disjoint((2, 3), (4, 9))
    seeds = list(combinations(range(2, 18), 2))
    raw = {s: set(terms(s, 10**120)) for s in seeds}
    for a, b in combinations(seeds, 2):
        result = disjoint(a, b)
        assert result == raw[a].isdisjoint(raw[b])
        if a[1] < b[0] and not {b[0], b[1]} & raw[a] and gcd(*b) == 1:
            if any(max(valuations(u).values()) == 1 for u in b):
                assert result


if __name__ == '__main__':
    test_pairs()
    vals = certify(100000)
    # OEIS A381464, T. Scheuerle, CC BY-SA 4.0, revision 42.
    listed = [1,3,6,5,20,18,8,56,10,90,12,132,14,182,16,240,19,108,323,100,
              22,462,24,552,26,650,28,756,30,870,32,992,34,1122,36,1260,38,
              1406,40,1560,42,1722,44,1892,46,2070,48,2256,50,2450,52,2652,
              54,2862,57,448,3135,59,3422,61,3660,63,3906,65,4160]
    assert vals[1:len(listed)+1] == listed
    print('All', len(listed), 'OEIS terms and all pair tests passed.')

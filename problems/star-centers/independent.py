"""Direct tests of paths, equality cases and disjoint leaf assignments."""
from itertools import combinations
from functools import lru_cache
from math import comb


def add(g, u, v):
    g[u].add(v)
    g[v].add(u)


def join(n, t, complete):
    g = [set() for _ in range(n)]
    for u in range(t):
        for v in range(u + 1 if complete else t, n):
            add(g, u, v)
    return g


def path_exists(g, k):
    # For each next step, skip neighbors with identical open neighborhoods.
    # They can be interchanged while fixing the entire path so far.
    types = list(map(frozenset, g))

    def grow(seen, v):
        if len(seen) == k:
            return True
        tried = set()
        for w in g[v] - seen:
            if types[w] not in tried and grow(seen | {w}, w):
                return True
            tried.add(types[w])
        return False

    representatives = {typ: i for i, typ in enumerate(types)}
    return any(grow({i}, i) for i in representatives.values())


def direct(g, r):
    total = 0
    for u, v in combinations(range(len(g)), 2):
        for left in combinations(g[u] - {v}, r):
            for _ in combinations(g[v] - {u} - set(left), r):
                total += 1
    return total


def dynamic(g, r):
    # Process noncenters one by one. Leave each unused or assign it to
    # exactly one adjacent center. Never use a degree-product bound.
    total = 0
    for u, v in combinations([i for i, row in enumerate(g) if len(row) >= r], 2):
        leaves = sorted((g[u] | g[v]) - {u, v})
        @lru_cache(None)
        def count(i, left, right):
            if left + right == 0:
                return 1
            if left + right > len(leaves) - i:
                return 0
            w = leaves[i]
            val = count(i+1, left, right)
            if left and w in g[u]:
                val += count(i+1, left-1, right)
            if right and w in g[v]:
                val += count(i+1, left, right-1)
            return val
        total += count(0, r, r)
        count.cache_clear()
    return total


def check(k, a, extra):
    r, n, t = a - 1, 2*a + extra, (k-2)//2
    ideal = comb(t, 2) * comb(n-2, r) * comb(n-2-r, r)
    for complete in [True, False]:
        g = join(n, t, complete)
        assert not path_exists(g, k)
        assert (dynamic(g, r) == ideal) == (complete or t == 2)
        if n <= 14:
            assert direct(g, r) == dynamic(g, r)
        add(g, t, t+1)
        assert path_exists(g, k) == (k % 2 == 0)
        if k % 2:
            assert (dynamic(g, r) == ideal) == (complete or t == 2)
            add(g, t+2, t+3)
            assert path_exists(g, k)
            g[t+2].remove(t+3)
            g[t+3].remove(t+2)
            add(g, t+1, t+2)
            assert path_exists(g, k)

    g = join(n, t, True)
    g[0].remove(t)
    g[t].remove(0)
    assert dynamic(g, r) < ideal
    # Break off a disjoint star large enough to provide another center.
    g = join(n-a, t, True) + [set() for _ in range(a)]
    for w in range(n-a+1, n):
        add(g, n-a, w)
    assert not path_exists(g, k)
    assert 0 < dynamic(g, r) < ideal
    if n <= 14:
        assert direct(g, r) == dynamic(g, r)


if __name__ == "__main__":
    for k, a in [(7, 5), (8, 6), (9, 6), (7, 49), (8, 71), (9, 73)]:
        for extra in [0, 2]:
            check(k, a, extra)
        print("Path and count tests passed for k =", k, "and a =", a)

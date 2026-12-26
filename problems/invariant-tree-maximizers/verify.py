"""Independent enumeration for n=5,6 and exact integer comparisons through n=99."""
from itertools import combinations, permutations


def connected(n, edges):
    seen = {0}
    while True:
        size = len(seen)
        for a, b in edges:
            if a in seen or b in seen:
                seen.update((a, b))
        if len(seen) == size:
            return size == n


def trees(n, edges):
    for sub in combinations(edges, n - 1):
        if connected(n, sub):
            yield sub


def action(p, edges):
    return frozenset((min(p[a], p[b]), max(p[a], p[b])) for a, b in edges)


def small(n):
    """Every graph can be labelled in nondecreasing degree order."""
    pairs = list(combinations(range(n), 2))
    max_good = max_bad = 0
    for size in range(n - 1, len(pairs) + 1):
        for edges in combinations(pairs, size):
            deg = [0] * n
            for a, b in edges:
                deg[a] += 1
                deg[b] += 1
            if deg != sorted(deg) or not connected(n, edges):
                continue
            graph = frozenset(edges)
            group = [p for p in permutations(range(n))
                     if all(deg[j] == deg[p[j]] for j in range(n)) and action(p, edges) == graph]
            if len(group) < 2:
                continue
            count = sum(all(action(p, tree) == frozenset(tree) for p in group)
                        for tree in trees(n, edges))
            fixed = sum(all(p[i] == i for p in group) for i in range(n))
            if len(group) == 2 and fixed == n - 2:
                max_good = max(max_good, count)
            else:
                max_bad = max(max_bad, count)
    assert (max_good > max_bad) == (n >= 6)
    print(f"n={n}, maxima with and without the stated property are {max_good}, {max_bad}")
    return max_good, max_bad


def check():
    assert small(5) == (2, 3)
    assert small(6) == (16, 10)
    for n, expected in [(7, 84), (8, 1045)]:
        f = n - 2
        remaining = [(a, b) for a, b in combinations(range(f), 2)
                     if b != a + 1 or b == f - 1]
        lower = (f - 1) * sum(1 for _ in trees(f, remaining))
        assert lower == expected
        for r in range(n - 2):
            if not r and n % 2:
                continue
            h = (n - r) // 2
            bound = max(1, r) ** max(0, r - 2) * (n - 2) ** h
            if not r or r == 1:
                bound = h * (n - 2) ** (h - 1)
            assert bound < lower
        print(f"n={n}, witness count {lower} beats all competing orbit bounds")
    for n in range(9, 100):
        for r in range(n - 2):
            bound = r ** max(0, r - 2) * n ** ((n - r) // 2)
            assert bound**2 < (n - 3)**2 * ((n - 2) * (n - 6))**(n - 4)
    print("All exact comparisons passed for n=9..99")


if __name__ == "__main__":
    check()

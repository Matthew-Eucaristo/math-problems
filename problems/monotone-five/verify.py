"""Exhaust the small high-vertex cases and check the constructions. Python 3.10+."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from pathlib import Path


def has_path(n, edges, k=5):
    adj = [set() for _ in range(n)]
    for x, y in edges:
        assert 0 <= x < n and 0 <= y < n and x != y and x not in adj[y]
        adj[x].add(y)
        adj[y].add(x)

    def extend(x, vertices):
        if len(vertices) == k:
            return True
        for y in adj[x] - vertices:
            if len(adj[y]) >= len(adj[x]) and extend(y, vertices | {y}):
                return True
        return False

    return any(extend(v, {v}) for v in range(n))


def saturated(n, edges):
    edges = [tuple(sorted(uv)) for uv in edges]
    if has_path(n, edges):
        return False
    return all(has_path(n, edges + [uv]) for uv in combinations(range(n), 2) if uv not in edges)


def graphs(n):
    possible = list(combinations(range(n), 2))
    for size in range(len(possible)+1):
        yield from combinations(possible, size)


def blocks():
    result = {}
    for line in Path(__file__).with_name('blocks.txt').read_text().splitlines():
        name, n, *words = line.split()
        result[name] = int(n), [(int(a, 16), int(b, 16)) for a, b in words]
    return result


def union(first, second):
    n, left = first
    m, right = second
    return n+m, left + [(a+n, b+n) for a, b in right]


def h(n):
    if n < 5:
        return n*(n-1)//2
    if n == 5:
        return 9
    if n == 9:
        return 11
    return n+(n+5)//6+int(n % 6 >= 2)


def build(n):
    pieces = blocks()
    if n <= 5:
        edges = list(combinations(range(n), 2))
        return n, edges[:-1] if n == 5 else edges
    if n == 9:
        return pieces['X']
    start = ['', 'A', 'B', 'C', 'K', 'D'][n % 6]
    g = pieces[start] if start else (0, [])
    while g[0] < n:
        g = union(g, pieces['R'])
    return g


def complete(stubs, singles, n, edges):
    """Match remaining incidences. The next incidence always has the first owner."""
    if singles < 0 or 2*singles > sum(stubs):
        return
    if not any(stubs):
        yield n, edges
        return
    i = next(j for j, x in enumerate(stubs) if x)
    for j in range(i, len(stubs)):
        if stubs[j] < 1 + (i == j):
            continue
        rest = stubs.copy()
        rest[i] -= 1
        rest[j] -= 1
        if i != j and singles:
            yield from complete(rest, singles-1, n+1, edges+[(i, n), (j, n)])
        if 2*singles < sum(stubs):
            yield from complete(rest, singles, n+2, edges+[(i, n), (n, n+1), (j, n+1)])


def candidates():
    for leaf in (0, 1):
        for b in range(1, 5+leaf):
            for small_first in combinations_with_replacement(range(5), b):
                t = small_first[::-1]
                total = sum(t)
                if not 1 <= total <= 2+2*leaf or (b+total-leaf) % 2:
                    continue
                if leaf and t.count(t[0]) > 1:
                    continue
                for core in graphs(b):
                    degree = Counter(v for edge in core for v in edge)
                    slots = [3+t[i]-degree[i]-int(leaf and i == 0) for i in range(b)]
                    if min(slots) < 0:
                        continue
                    upwards = {y for x, y in core if t[x] > t[y]}
                    if any(i not in upwards for i in range(b) if (leaf and i) or t[i] == 0):
                        continue
                    edges = list(core) + ([(0, b)] if leaf else [])
                    for defect in (1, 2, 3, 4):
                        singles = defect - 2*total - 2*len(core) + b + 3*leaf
                        for n, full in complete(slots, singles, b+leaf, edges):
                            assert 6*len(full) - 7*n == defect
                            if n >= 5:
                                yield n, full


def verify():
    pieces = blocks()
    for name, g in pieces.items():
        assert saturated(*g), name
        assert saturated(*union(g, pieces['R'])) == (name != 'X')
    for n in range(1, 28):
        v, edges = build(n)
        assert v == n and len(edges) == h(n) and saturated(n, edges)
    small = [len(edges) for edges in graphs(5) if saturated(5, edges)]
    assert min(small) == 9
    orders = Counter()
    hits = []
    for n, edges in candidates():
        orders[n] += 1
        if saturated(n, edges):
            hits.append((n, edges))
    assert orders == {5: 2, 8: 65, 9: 51, 10: 23, 11: 6, 14: 414}
    assert hits == [pieces['X']]
    print('Counts with repeated constructions:', dict(sorted(orders.items())))
    print('Only X survives. All blocks and compatibility checks passed.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    verify()

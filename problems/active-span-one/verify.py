"""Complement and coloring tests vs direct moves, plus explicit oscillating guards."""
from collections import Counter
from itertools import combinations


def all_dist(g):
    n = len(g)
    d = [[0 if x == y else 1 if y in g[x] else n for y in range(n)] for x in range(n)]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                d[i][j] = min(d[i][j], d[i][k]+d[k][j])
    return d


def disconnected(h):
    seen = {0}
    for _ in range(len(h)):
        seen.update(*(h[u] for u in tuple(seen)))
    return len(seen) < len(h)


def coloring(g, h):
    # A tag is a vertex absent from both endpoints of every edge with this tag.
    n = len(g)
    edges = [(u, v) for u, v in combinations(range(n), 2) if u in h[v]]
    parent = {e: e for e in edges}

    def root(e):
        while parent[e] != e:
            parent[e] = parent[parent[e]]
            e = parent[e]
        return e

    for x, z in combinations(range(n), 2):
        a, b = h[x] & g[z], h[z] & g[x]
        if not a or not b:
            continue
        group = [(min(x, y), max(x, y)) for y in a]+[(min(z, y), max(z, y)) for y in b]
        r = root(group[0])
        for e in group[1:]:
            parent[root(e)] = r
    missing = {}
    for e in edges:
        missing.setdefault(root(e), set(range(n))).difference_update(e)
    if not all(missing.values()):
        return None
    tags = {e: min(missing[root(e)]) for e in edges}
    for (a, b), (c, d) in combinations(edges, 2):
        if (c in g[a] and d in g[b]) or (d in g[a] and c in g[b]):
            assert tags[a, b] == tags[c, d]
    assert all(v not in e for e, v in tags.items())
    return tags


def reach(g, d, threshold, active, start):
    todo = [start]
    seen = {start}
    for x, y in todo:
        if active:
            moves = ((u, v) for u in g[x] for v in g[y])
        else:
            moves = [(x, v) for v in g[y]]+[(u, y) for u in g[x]]
        for u, v in moves:
            if d[u][v] >= threshold and (u, v) not in seen:
                todo.append((u, v))
                seen.add((u, v))
    return seen


def feasible(g, d, threshold, active):
    pool = {(i, j) for i, row in enumerate(d) for j, t in enumerate(row) if t >= threshold}
    while pool:
        seen = reach(g, d, threshold, active, next(iter(pool)))
        pool.difference_update(seen)
        if len({v for pair in seen for v in pair}) == len(g):
            return True
    return False


def guards(g, d):
    diameter, a, b = max((v, x, y) for x, row in enumerate(d) for y, v in enumerate(row))
    k = diameter//2
    if k == 0:
        return
    u, v = min(g[a]), min(g[b])
    start = (a, v if k%2 else b)
    assert d[start[0]][start[1]] >= k
    region = reach(g, d, k, True, start)
    assert (u if k%2 else a, b) in region
    assert len({x for state in region for x in state}) == len(g)
    for x in range(len(g)):
        if d[x][a] <= k:
            assert (x, v if (k-d[x][a])%2 else b) in region
        if d[x][b] <= k:
            assert (u if (k-d[x][b])%2 else a, x) in region


def family(r, length):
    n = r*(length+1)
    g = [set() for _ in range(n)]
    for i in range(n):
        if i < r:
            g[i] = set(range(r))-{i}
        else:
            g[i].add(i-r)
            g[i-r].add(i)
    return g


if __name__ == "__main__":
    counts = Counter()
    for n in range(2, 7):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            g = [set() for _ in range(n)]
            for j, (x, y) in enumerate(pairs):
                if mask >> j & 1:
                    g[x].add(y)
                    g[y].add(x)
            if disconnected(g):
                continue
            d = all_dist(g)
            guards(g, d)
            h = [set(range(n))-row-{i} for i, row in enumerate(g)]
            lazy_one, active_one = disconnected(h), coloring(g, h) is not None
            assert lazy_one != feasible(g, d, 2, False)
            assert active_one != feasible(g, d, 2, True)
            if active_one:
                assert max(map(max, d)) <= 3
            if lazy_one:
                assert active_one == any(not row for row in h)
            counts[lazy_one, active_one] += 1
    assert sum(counts.values()) == 27475
    print("Labeled connected graphs by (lazy one, active one):", sorted(counts.items()))
    for r in range(3, 8):
        for length in range(1, 8):
            g = family(r, length)
            d = all_dist(g)
            guards(g, d)
            assert max(map(max, d)) == 2*length+1
            assert not feasible(g, d, length+1, True)
            assert feasible(g, d, length+1, False)
    print("35 clique-and-path examples attain the odd-diameter bound.")

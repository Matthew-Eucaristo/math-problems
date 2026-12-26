"""Vertex splitting vs an independent search of the ordered walk states."""
from collections import Counter
from itertools import combinations
from random import Random

RULES = ("strong", "active", "lazy")


def graph(n, edges):
    g = [set() for _ in range(n)]
    for x, y in edges:
        g[x].add(y)
        g[y].add(x)
    return g


def distances(g):
    n = len(g)
    d = []
    for x in range(n):
        q = [x]
        r = [-1]*n
        r[x] = 0
        for y in q:
            for z in g[y]:
                if r[z] < 0:
                    r[z] = r[y]+1
                    q.append(z)
        if len(q) < n:
            return None
        d.append(r)
    return d


def split(g, d, D, rule):
    """Form one local graph at a time, then connect its components by odd links."""
    n = len(g)
    F = [{y for y in range(n) if row[y] >= D} for row in d]
    slots = [{} for _ in g]
    labels, bridges = [], []
    for x in range(n):
        local = {y: set() for y in F[x]}
        if rule != "active":
            for y in local:
                local[y].update(g[y] & F[x])
        if rule != "lazy":
            for z in range(n):
                if rule == "strong" and d[x][z] != D-1:
                    continue
                here = g[z] & F[x]
                if not here:
                    continue
                there = g[x] & F[z]
                if not there:
                    continue
                a = min(here)
                for y in here:
                    local[a].add(y)
                    local[y].add(a)
                if x <= z:
                    bridges.append((x, a, z, min(there)))
        for y in local:
            if y in slots[x]:
                continue
            root = len(labels)
            labels.append(x)
            slots[x][y] = root
            q = [y]
            for a in q:
                for b in local[a]:
                    if b not in slots[x]:
                        slots[x][b] = root
                        q.append(b)
    adj = [set() for _ in labels]

    def link(i, j):
        adj[i].add(j)
        adj[j].add(i)

    for x in range(n):
        for y in F[x]:
            link(slots[x][y], slots[y][x])
    for x, y, z, w in bridges:
        link(slots[x][y], slots[z][w])
    return labels, adj


def criteria(labels, adj, n):
    color = {}
    joint = individual = False
    for v in range(len(labels)):
        if v in color:
            continue
        q, sides, odd = [v], [set(), set()], False
        color[v] = 0
        for x in q:
            sides[color[x]].add(labels[x])
            for y in adj[x]:
                if y not in color:
                    q.append(y)
                    color[y] = 1-color[x]
                elif color[y] == color[x]:
                    odd = True
        if len(sides[0] | sides[1]) == n:
            joint = True
            if odd or len(sides[0]) == len(sides[1]) == n:
                individual = True
    return joint, individual


def profile(g):
    d = distances(g)
    if d is None:
        raise ValueError("Connected input required")
    rad = min(map(max, d))
    out = []
    for rule in RULES:
        for target in (0, 1):
            low, high = 0, rad+1
            while high-low > 1:
                D = (low+high)//2
                if criteria(*split(g, d, D, rule), len(g))[target]:
                    low = D
                else:
                    high = D
            out.append(low)
    return tuple(out)


def ordered(g, d, D, rule):
    # Reference search on pairs. It constructs no vertex classes or parity links.
    n = len(g)
    left = {(i, j) for i in range(n) for j in range(n) if d[i][j] >= D}
    joint = individual = False
    while left:
        queue = [left.pop()]
        for a, b in queue:
            for c in g[a] | {a}:
                for e in g[b] | {b}:
                    if rule == "active" and (a == c or b == e):
                        continue
                    if rule == "lazy" and (a == c) == (b == e):
                        continue
                    if (c, e) in left:
                        left.remove((c, e))
                        queue.append((c, e))
        X, Y = map(set, zip(*queue))
        joint |= len(X | Y) == n
        individual |= len(X) == len(Y) == n
    return joint, individual


def check(g, d):
    n = len(g)
    dist = [row.copy() for row in d]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                assert dist[i][j] <= dist[i][k]+dist[k][j]
    # Verify the geodesic hypothesis by counting the possible first steps.
    unique = all(sum(d[k][j] == d[i][j]-1 for k in g[i]) == 1
                 for i, j in combinations(range(n), 2))
    bip = all(d[0][i]%2 != d[0][k]%2 for i in range(n) for k in g[i])
    checked = 0
    for D in range(1, min(map(max, d))+1):
        for rule in RULES:
            got = criteria(*split(g, d, D, rule), n)
            assert got == ordered(g, d, D, rule), (g, D, rule, got)
            checked += 1
            if rule == "strong":
                unrestricted = got
            if rule == "lazy" and unique and D >= 2:
                assert got == unrestricted
            if rule == "active" and bip:
                assert got == unrestricted
    return checked


if __name__ == "__main__":
    tested = 0
    counts = Counter()
    for n in range(1, 7):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            g = graph(n, (e for i, e in enumerate(pairs) if mask >> i & 1))
            d = distances(g)
            if d is not None:
                counts[n] += 1
                tested += check(g, d)
    assert list(counts.values()) == [1, 1, 4, 38, 728, 26704]
    print(sum(counts.values()), "connected labeled graphs through six vertices,", tested, "rule/threshold checks")
    rng = Random(33132)
    for n in range(7, 17):
        for trial in range(10):
            edges = [(i, rng.randrange(i)) for i in range(1, n)]
            edges.extend(e for e in combinations(range(n), 2) if rng.randrange(40) < trial)
            g = graph(n, edges)
            check(g, distances(g))
    print("100 additional connected samples of orders 7 through 16")
    cycle = lambda n: [(i, (i+1)%n) for i in range(n)]
    cases = [
        ("P5", graph(5, [(i, i+1) for i in range(4)]), (2, 1, 2, 1, 2, 0)),
        ("C4", graph(4, cycle(4)), (2, 2, 2, 2, 1, 1)),
        ("net", graph(6, cycle(3)+[(i, i+3) for i in range(3)]), (2, 2, 1, 1, 2, 2)),
        ("G9", graph(9, cycle(6)+[(6, 7), (7, 8), (8, 6), (0, 6), (2, 7), (4, 8)]),
         (3, 3, 2, 2, 2, 2))]
    for name, g, wanted in cases:
        check(g, distances(g))
        assert profile(g) == wanted, (name, profile(g))
        print(name, wanted)

"""Explicit construction, local game checks and an independent small game solver."""
from collections import Counter, deque
from itertools import combinations, combinations_with_replacement, product
from math import isqrt


def construct(k, ell):
    if not 1 <= k <= ell <= 2*k:
        raise ValueError("expected k <= ell <= 2k")
    q = max(2, ell)
    while any(q % i == 0 for i in range(2, isqrt(q)+1)):
        q += 1
    d = ell-k
    # One core. Pairs in each color class are a perfect matching.
    r = d or k
    width = 1 if r == 1 else q
    side = r*width
    matchings = [[] for _ in range(r)]
    for x, b, a in product(range(r), range(width), range(r)):
        u = width*x+b
        v = side+width*a+(b-a*x) % width
        matchings[(x+a) % r].append((u, v))

    adj = [set() for _ in range(k)]

    def add():
        adj.append(set())
        return len(adj)-1

    def join(u, v):
        assert u != v and v not in adj[u]
        adj[u].add(v)
        adj[v].add(u)

    cells = {}
    for alpha, beta in (product(range(q), repeat=2) if d else [(0, 0)]):
        copy = [add() for _ in range(2*side)]
        cells[alpha, beta] = copy
        for matching in matchings:
            for u, v in matching:
                join(copy[u], copy[v])
    core = set().union(*cells.values())
    if not d:
        for j, v in enumerate(cells[0, 0]):
            join((j//width) % k, v)
    else:
        parts = matchings + [[(j,) for j in range(2*side)]]*(k-d)
        for i, partition in enumerate(parts):
            for t in range(q):
                for part in partition:
                    mid = add()
                    join(i, mid)
                    for a in range(q):
                        row = cells[a, (t-a*i) % q]
                        for j in part:
                            join(mid, row[j])
    return adj, core


def validate(k, ell, adj, core):
    """Use the actual graph to check the local escape and capture certificates."""
    n = len(adj)
    seen = {0}
    todo = deque(seen)
    while todo:
        v = todo.popleft()
        for w in adj[v] - seen:
            todo.append(w)
            seen.add(w)
    assert len(seen) == n
    closed = [row | {v} for v, row in enumerate(adj)]
    assert max(len(s & core) for s in closed)*(ell-1) < len(core)
    if ell == k:
        assert set().union(*closed[:k]) == seen
        for v in core:
            moves = adj[v] & core
            assert len(moves) == k
            for w in set().union(*(closed[u] for u in moves)) - {v}:
                assert len(closed[w] & moves) <= 1
        return

    assert min(map(len, adj)) >= ell
    # Every pair of vertices has at most one common neighbor.
    for v, row in enumerate(adj):
        reached = set()
        for u in row:
            assert not (reached & adj[u])
            reached.update(adj[u] - {v})
        # The graph on the neighbors is a matching plus isolates.
        independent = {u for u in row if all(u < w for w in adj[u] & row)}
        assert len(independent) >= k and all(not (adj[u] & independent)
                                            for u in independent)
    assert seen - set().union(*closed[:k]) == core
    d = ell-k
    for v in core:
        positions = []
        for hub in range(k):
            u, = adj[v] & adj[hub]
            positions.extend([u, u] if hub < d else [hub])
        assert len(positions) == ell
        ordinary = set(positions)
        for dest in closed[v]:
            assert closed[dest] & ordinary
            # Delete at most one cop occupying the destination.
            assert sum(u in closed[dest] for u in positions) > int(dest in ordinary)


def evades(adj, k, attack):
    """Greatest fixed point of safe robber positions. No construction data."""
    vertices = range(len(adj))
    steps = [row | {i} for i, row in enumerate(adj)]
    safe = {p: set(vertices) - set().union(*(steps[u] for u in p))
            for j in range(k+1) for p in combinations_with_replacement(vertices, j)}
    legal = {p: {tuple(sorted(nxt)) for nxt in product(*(steps[u] for u in p))}
             for p in safe}
    while True:
        # For each new cop tuple, compute all origins allowing some safe reply.
        replies = {}
        for p, positions in safe.items():
            dest = set(positions)
            if attack:
                for i, u in enumerate(p):
                    if u in safe[p[:i]+p[i+1:]]:
                        dest.add(u)
            replies[p] = set().union(*(steps[u] for u in dest)) - set(p)
        changed = False
        for p, positions in safe.items():
            size = len(positions)
            for nxt in legal[p]:
                positions.intersection_update(replies[nxt])
                if not positions:
                    break
            changed |= size != len(positions)
        if not changed:
            return all(v for p, v in safe.items() if len(p) == k)


if __name__ == "__main__":
    total = Counter()
    for k in range(1, 7):
        for ell in range(k, 2*k+1):
            adj, core = construct(k, ell)
            validate(k, ell, adj, core)
            total['graphs'] += 1
            total['vertices'] += len(adj)
            total['edges'] += sum(map(len, adj))//2
            if k <= 2 and ell <= 3:
                for attack, threshold in [(False, k), (True, ell)]:
                    for budget in (threshold-1, threshold):
                        if budget <= 2:
                            assert evades(adj, budget, attack) == (budget < threshold)
                            total['games'] += 1
    print(dict(total))

"""Independent exact check via all Roman labelings and the edge-addition DAG."""
from itertools import combinations, product


def check(n):
    edges = list(combinations(range(n), 2))
    labels = sorted((sum(f), [i for i, x in enumerate(f) if x == 0],
                     sum(1 << i for i, x in enumerate(f) if x == 2))
                    for f in product(range(3), repeat=n))
    size = 1 << len(edges)
    table = [None] * size
    checked = convex = 0
    for g in reversed(range(size)):
        adj = [0] * n
        next_graphs = []
        for idx, (a, b) in enumerate(edges):
            if g >> idx & 1:
                adj[a] |= 1 << b
                adj[b] |= 1 << a
            else:
                next_graphs.append(table[g | (1 << idx)])
        gamma = next(w for w, zeros, twos in labels if all(adj[i] & twos for i in zeros))
        table[g] = [0 if t >= gamma else 1 + min(row[t-2] for row in next_graphs)
                    for t in range(2, n+1)]
        if gamma <= 2:
            continue
        costs = table[g][:gamma-1][::-1]
        delta = [b-a for a, b in zip(costs, costs[1:])]
        max_deg = max(row.bit_count() for row in adj)
        if g == 0:
            assert costs == [0] + list(range(2, n))
            assert (delta == sorted(delta)) == (n == 3)
            continue
        assert min(delta) >= 1 and delta[-1] == 1
        assert (delta == sorted(delta)) == (gamma == n + 1 - max_deg)
        checked += 1
        convex += int(delta == sorted(delta))
    return checked, convex


if __name__ == '__main__':
    for order in range(3, 7):
        tested, good = check(order)
        print(f'n={order}: {good}/{tested} eligible labeled graphs have convex costs')

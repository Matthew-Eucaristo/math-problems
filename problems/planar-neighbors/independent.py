"""Realize the sharp example and check the cyclic charge inequality a second way."""
from collections import Counter
from itertools import combinations, product


def icosahedron():
    # Coordinates are pairs a,b denoting a+b*phi, with phi^2=phi+1.
    points = []
    for s, t in product((-1, 1), repeat=2):
        p = ((0, 0), (s, 0), (0, t))
        for i in range(3):
            points.append(p[i:]+p[:i])

    def square(u, v):
        a, b = u[0]-v[0], u[1]-v[1]
        return a*a+b*b, 2*a*b+b*b

    def adjacent(i, j):
        coords = [square(u, v) for u, v in zip(points[i], points[j])]
        return tuple(map(sum, zip(*coords))) == (4, 0)

    return [f for f in combinations(range(12), 3) if all(adjacent(i, j) for i, j in combinations(f, 2))]


def sphere(faces):
    assert len(set(faces)) == len(faces)
    edge_count = Counter(e for f in faces for e in combinations(sorted(f), 2))
    assert set(edge_count.values()) == {2}
    vertices = set().union(*map(set, faces))
    assert len(vertices)-len(edge_count)+len(faces) == 2

    def connected(edges, nodes):
        reached = {min(nodes)}
        for _ in range(len(nodes)):
            for u, v in edges:
                if u in reached or v in reached:
                    reached.update([u, v])
        assert reached == nodes

    adj = {v: set() for v in vertices}
    for i, j in edge_count:
        adj[i].add(j)
        adj[j].add(i)
    connected(edge_count, vertices)
    for u in vertices:
        link = [tuple(v for v in f if v != u) for f in faces if u in f]
        assert set(Counter(v for e in link for v in e).values()) == {2}
        connected(link, adj[u])
    return adj


def witness():
    old = icosahedron()
    assert len(old) == 20
    assert all(len(s) == 5 for s in sphere(old).values())
    faces = [(x, y, k) for k, f in enumerate(old, 12) for x, y in combinations(f, 2)]
    graph = sphere(faces)
    assert Counter(map(len, graph.values())) == {10: 12, 3: 20}

    def centers(c):
        return [v for v, neighbors in graph.items() if len(neighbors) <= 5
                and sum(len(graph[w]) <= c for w in neighbors) >= {3: 1, 4: 2, 5: 4}[len(neighbors)]]

    assert not centers(9) and len(centers(10)) == 20
    print(len(graph), 'vertices,', sum(map(len, graph.values()))//2, 'edges,', len(faces), 'faces')


def minimum_cost(d):
    # Shortest closed words on the symbols full, single, high.
    # The budget balance adds two per position minus the requested amount.
    # Each full end of a pair whose opposite end is not high earns one face unit.
    def edge(x, y):
        return 2-x+int(x == 2 and y != 0)+int(y == 2 and x != 0)

    symbols = range(3)
    costs = {(x, x, x != 1): 0 for x in symbols}
    for _ in range(d-1):
        more = {}
        for (a, b, nonconstant), c in costs.items():
            for y in symbols:
                key = a, y, nonconstant or y != 1
                more[key] = min(more.get(key, 10*d), c+edge(b, y))
        costs = more
    return min(c+edge(b, a) for (a, b, other), c in costs.items() if other)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    witness()
    assert all(minimum_cost(d) >= 12 for d in range(11, 101))
    # An involution pairing all eleven positions with an adjacent position
    # on the ring would have to use alternating edges around the whole ring.
    assert all(any(((mask >> i) & 1)+((mask >> ((i+1) % 11)) & 1) != 1
                   for i in range(11)) for mask in range(1 << 11))
    print('Closed-word minima through degree 100 and all 2,048 ring masks passed.')

"""Direct search on the 13-vertex dissection without using the state tables."""
from itertools import combinations, permutations


def witness():
    edges = {(0, 4), (4, 8), (8, 12), (0, 12)}

    def triangle(a, b, c):
        edges.update(combinations(sorted((a, b, c)), 2))

    for end, direction in ((0, 1), (12, -1)):
        for i in range(1, 4):
            triangle(end, end+direction*i, end+direction*(i+1))
    for triple in ((4, 6, 8), (4, 5, 6), (6, 7, 8)):
        triangle(*triple)
    return edges


def conflicting(edges):
    neighbors = {e: set() for e in edges}
    for a, b in combinations(sorted(edges), 2):
        if set(a) & set(b):
            neighbors[a].add(b)
            neighbors[b].add(a)
    for a, b, c, d in permutations(range(13), 4):
        if a > min(b, c, d) or b > d:
            continue
        ring = {tuple(sorted(e)) for e in ((a, b), (b, c), (c, d), (d, a))}
        if ring <= edges:
            for edge in ring:
                neighbors[edge].update(ring-{edge})
    return neighbors


def coloring(edges, k):
    graph = conflicting(edges)
    order = sorted(edges)
    colors = {}
    nodes = 0

    def search(limit):
        nonlocal nodes
        nodes += 1
        if len(colors) == len(edges):
            return True
        taken = {u: {colors[v] for v in graph[u] if v in colors} for u in order if u not in colors}
        u = max(taken, key=lambda e: (len(taken[e]), len(graph[e])))
        # Already used labels, then at most one new label by color symmetry.
        for c in range(min(limit+1, k)):
            if c not in taken[u]:
                colors[u] = c
                if search(max(c+1, limit)):
                    return True
                del colors[u]
        return False

    ok = search(0)
    if ok:
        assert all(colors[u] != colors[v] for u in graph for v in graph[u])
    return nodes, ok


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    edges = witness()
    assert len(edges) == 22
    nodes, ok = coloring(edges, 5)
    assert not ok
    print('No five-color solution after', nodes, 'search nodes.')
    assert coloring(edges, 6)[1]
    for edge in sorted(edges):
        assert coloring(edges-{edge}, 5)[1]
    print('Six colors work, and deleting any one edge permits five.')

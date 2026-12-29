"""Necessary conditions on connected components of degree-three vertices.

No packages or graph database required. A map is checked edge by edge
before two graphs are identified. Vertex labels start at zero.
"""
from collections import Counter
from itertools import combinations, product


def isomorphic(g, h):
    n = len(g)
    order = sorted(range(n), key=lambda v: -len(g[v]))
    chosen = {}

    def match(i):
        if i == n:
            return True
        a = order[i]
        for b in range(n):
            if len(g[a]) != len(h[b]) or b in chosen.values():
                continue
            if all((x in g[a]) == (y in h[b]) for x, y in chosen.items()):
                chosen[a] = b
                if match(i+1):
                    return True
                del chosen[a]
        return False
    return match(0)


def lengths(g, exclude=None):
    """Maximum path order for each ordered pair, zero for no path."""
    n = len(g)
    out = [[0]*n for _ in g]

    def visit(start, i, used):
        out[start][i] = max(out[start][i], len(used))
        for j in g[i]-used:
            if j != exclude:
                visit(start, j, used | {j})
    for i in range(n):
        if i != exclude:
            visit(i, i, {i})
    return out


def connected(q):
    # Every connected graph of order > 1 has a vertex deletable
    # while preserving connectivity, e.g. a spanning tree leaf.
    layer = [[set()]]
    while layer:
        next_layer = {}
        for g in layer:
            yield g
            k = len(g)
            free = [i for i in range(k) if len(g[i]) < 3]
            for r in range(1, 4):
                for nbr in combinations(free, r):
                    h = [s.copy() for s in g]+[set(nbr)]
                    for i in nbr:
                        h[i].add(k)
                    if max(map(max, lengths(h))) > q:
                        continue
                    # This signature only groups candidates for comparison.
                    key = tuple(sorted((len(s), tuple(sorted(len(h[i]) for i in s))) for s in h))
                    bucket = next_layer.setdefault(key, [])
                    if not any(isomorphic(h, old) for old in bucket):
                        bucket.append(h)
        layer = [g for bucket in next_layer.values() for g in bucket]


def annotations(g, q, upper):
    """L=best low prefix, U=has a neighbor of degree >=4."""
    n = len(g)
    dist = lengths(g)
    choices = []
    for i, neighbors in enumerate(g):
        room = 3-len(neighbors)
        # A necessary condition. A free slot must be used, and the
        # prefix and the upward neighbor need separate slots.
        choices.append([(l, u) for l in (0, 1, 2) for u in range(1+upper)
                        if bool(room) == bool(l or u) and (l > 0)+u <= room
                        and l+max(dist[i]) <= q])
    avoid = [lengths(g, i) for i in range(n)]
    for draw in product(*choices):
        low, up = zip(*draw)
        local = [i for i in range(n) if up[i] == 0]
        paired = [i for i in range(n) if low[i] == 2]

        def end(i, paths=dist):
            return max(low[j]+row[i] for j, row in enumerate(paths) if row[i])

        if any(end(i) > q-up[i] for i in range(n)):
            continue
        if upper and any(end(i) < q for i in local):
            continue
        if upper and any(end(i) < q-1 for i in paired):
            continue
        if any(end(i, avoid[j]) < q-1 for i in paired for j in local if j != i):
            continue
        if any(max(end(i, avoid[j]), end(j, avoid[i])) < q
               for i, j in combinations(local, 2) if i not in g[j]):
            continue
        yield low, up


def verify_components(q):
    census = Counter()
    cases = Counter()
    pure = set()
    for graph in connected(q):
        n = len(graph)
        census[n] += 1
        degrees = tuple(sorted(map(len, graph)))
        for upper in (False, True):
            for low, up in annotations(graph, q, upper):
                cases[upper] += 1
                if not upper:
                    assert len(set(low)) == 1
                    pure.add((degrees, low[0]))
                elif not all(up):
                    assert q == 5 and degrees == (2, 2, 2)
                    assert not any(up) and low == (2, 2, 2)
                elif 2 in low:
                    if q == 5:
                        assert degrees == (1, 1) and low == (2, 2)
                    else:
                        assert degrees == (1, 1, 2)
                        assert all(l == (2 if len(s) == 1 else 0)
                                   for l, s in zip(low, graph))
                else:
                    assert n <= q-1 and max(degrees) <= 2
    expected = {((0,), 1), ((0,), 2), ((1, 1), 1), ((2, 2, 2), 1), ((3, 3, 3, 3), 0)}
    if q == 5:
        expected.add(((2, 2, 2), 2))
    assert pure == expected
    assert sum(census.values()) == {5: 33, 6: 99}[q]
    assert (cases[False], cases[True]) == {5: (6, 15), 6: (5, 19)}[q]
    print('q =', q, 'connected components by order', list(census.values()))
    print('annotations for maximum degree 3 and larger:', cases[False], cases[True])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    for threshold in (5, 6):
        verify_components(threshold)

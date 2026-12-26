"""Compare actual Ferrers moves with the labelled predictions of Conjecture 6.1."""
from collections import defaultdict
from functools import cache
from itertools import combinations
from math import isqrt


@cache
def parts(n, cap):
    if not n:
        return ((),)
    return tuple((x,) + tail for x in range(1, min(n, cap) + 1)
                 for tail in parts(n - x, x))


@cache
def tuples(n, count):
    if count == 1:
        return tuple((p,) for p in parts(n, n))
    return tuple((p,) + rest for s in range(n + 1) for p in parts(s, s)
                 for rest in tuples(n-s, count-1))


def diagram(side, p, q):
    """Apply the source's inverse staircase coordinates, equation (5)."""
    rows = sorted((*range(1, side+1), *q), reverse=True)
    for length in p:
        for j in range(length):
            rows[j] += 1
    assert len(set(rows)) == side
    return tuple(rows)


def vertices(e, h, k):
    out = {}
    for i in range(-k, k+1-e):
        j = -e-i
        r = h + i*j
        if r < 0:
            continue
        for p, q, u, v in tuples(r, 4):
            x = diagram(k+i, p, q), diagram(k+j, u, v)
            assert x not in out and sum(map(sum, x)) == k*(k+1-e)+h
            out[x] = (i, p, q, u, v)
    return out


def delete(p):
    for i, x in enumerate(p):
        if i+1 == len(p) or p[i+1] < x:
            yield p[:i] + ((x-1,) if x > 1 else ()) + p[i+1:]


def edges(graph):
    # Two different vertices are joined exactly when they share a predecessor.
    by_parent = defaultdict(list)
    for vertex, label in graph.items():
        for index, part in enumerate(vertex):
            for smaller in delete(part):
                parent = vertex[:index] + (smaller,) + vertex[index+1:]
                by_parent[parent].append(label)
    return {pair for group in by_parent.values() for pair in combinations(sorted(group), 2)}


def direct(n):
    best = isqrt(4*n+1)-1
    return {x for x in tuples(n, 2) if sum(len(set(p)) for p in x) == best}


def check(e, h):
    k = h+e
    graphs = [vertices(e, h, t) for t in (k, k+1, k+2)]
    for t, graph in enumerate(graphs, k):
        n = t*(t+1-e)+h
        if n <= 23:
            assert set(graph) == direct(n)
    first, stable, larger = map(edges, graphs)
    labels = set(graphs[0].values())
    assert all(set(g.values()) == labels for g in graphs)
    permanent = set()
    for i in {x[0] for x in labels}:
        permanent |= edges({x[1:]: x for x in labels if x[0] == i})
    assert stable == larger == permanent
    assert stable <= first
    extra = first - stable
    cross = sum(x[0] != y[0] for x, y in extra)
    assert cross == ((h+1)**2 if e else 2*h*(h+1))
    assert len(extra) == (2*h*h+h+1 if e else 4*h*h-2*h+2)
    return len(labels), len(first), len(stable)


if __name__ == '__main__':
    for e in (1, 0):
        print("square" if e else "product", "  vertices  boundary  stable")
        for h in range(1-e, 10):
            print(f"h = {h:2}", *(f"{x:9}" for x in check(e, h)))

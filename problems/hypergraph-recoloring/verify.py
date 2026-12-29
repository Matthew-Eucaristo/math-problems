"""Stable distances and both parameters for a small loopless hypergraph.

Vertices and colors have zero-based indices. No external dependencies.
"""
from functools import lru_cache
from itertools import combinations
from math import inf


def normalized(n, edges):
    assert n >= 0
    h = tuple(tuple(sorted(set(e))) for e in edges)
    assert all(len(e) >= 2 and min(e) >= 0 and max(e) < n for e in h)
    return h


def proper(a, h):
    return all(any(a[i] != a[e[0]] for i in e[1:]) for e in h)


def direct_order(a, b, h, omit):
    """Find a legal order using one move per remaining changed vertex."""
    edges = [e for e in h if omit.isdisjoint(e)]
    moving = tuple(i for i in range(len(a)) if i not in omit and a[i] != b[i])

    @lru_cache(None)
    def visit(left):
        if not left:
            return ()
        for v in left:
            rest = left-{v}
            if all(any((a[i] if i in rest else b[i]) != b[v] for i in e)
                   for e in edges if v in e):
                suffix = visit(rest)
                if suffix is not None:
                    return (v,)+suffix
        return None

    return visit(frozenset(moving))


def minimum(a, b, h):
    """Return surcharge, vertices set aside, and direct order."""
    changed = {i for i in range(len(a)) if a[i] != b[i]}
    candidates = [frozenset(t) for r in range(len(changed)//2+1)
                  for t in combinations(range(len(a)), r)]
    for t in sorted(candidates, key=lambda x: len(x)+len(x-changed)):
        cost = len(t)+len(t-changed)
        if cost > len(changed)//2:
            break
        order = direct_order(a, b, h, t)
        if order is not None:
            return cost, t, order
    raise AssertionError('the two opposite orders of colors give a feasible candidate')


def large_distance(a, b, edges):
    assert len(a) == len(b)
    h = normalized(len(a), edges)
    assert proper(a, h) and proper(b, h)
    return sum(i != j for i, j in zip(a, b))+minimum(a, b, h)[0]


def components(a, b):
    """Components of the color digraph, sinks first."""
    palette = set(a) | set(b)
    reach = {c: {c} | {y for x, y in zip(a, b) if x == c} for c in palette}
    for mid in sorted(palette):
        for c in palette:
            if mid in reach[c]:
                reach[c].update(reach[mid])
    while palette:
        c = min(palette, key=lambda x: (len(reach[x] & palette), x))
        block = reach[c] & palette
        assert all(reach[x] & palette == block for x in block)
        yield block
        palette -= block


def walk(a, b, edges, k):
    """Construct an actual shortest walk for k > n by the component proof."""
    n = len(a)
    assert k > n and len(b) == n and all(0 <= i < k for i in (*a, *b))
    h = normalized(n, edges)
    assert proper(a, h) and proper(b, h)
    path = [tuple(a)]

    def step(i, c):
        cur = list(path[-1])
        assert cur[i] != c
        cur[i] = c
        assert proper(cur, h)
        path.append(tuple(cur))

    done = set()
    for block in components(a, b):
        for v, (x, y) in enumerate(zip(a, b)):
            if x in block and y not in block:
                assert y in done
                step(v, y)
        ids = [i for i, (x, y) in enumerate(zip(a, b)) if x in block and y in block]
        where = {v: i for i, v in enumerate(ids)}
        sub = [tuple(where[v] for v in e) for e in h if all(v in where for v in e)]
        _, t, order = minimum([a[i] for i in ids], [b[i] for i in ids], sub)
        spare = sorted(set(range(k))-block-set(path[-1]))
        assert len(spare) >= len(t)
        for i, c in zip(sorted(t), spare):
            step(ids[i], c)
        for i in order:
            step(ids[i], b[ids[i]])
        for i in sorted(t):
            step(ids[i], b[ids[i]])
        done.update(block)
    assert path[-1] == tuple(b) and len(path)-1 == large_distance(a, b, h)
    return path


def canonical(s):
    names = {}
    return tuple(names.setdefault(c, len(names)) for c in s)


def patterns(length, bound, prefix=(), used=0):
    if len(prefix) == length:
        yield prefix
    else:
        for c in range(min(used+1, bound)):
            yield from patterns(length, bound, prefix+(c,), max(used, c+1))


def stable(n, edges):
    """Maximize the expression, enumerating simultaneous color names only once."""
    h = normalized(n, edges)
    best, witness = -1, None
    for p in patterns(2*n, n+1):
        a, b = p[:n], p[n:]
        if not proper(a, h) or not proper(b, h):
            continue
        d = sum(x != y for x, y in zip(a, b))
        if d+d//2 <= best:
            continue
        value = d+minimum(a, b, h)[0]
        if value > best:
            best, witness = value, (a, b)
            if value == n+n//2:
                break
    return best, witness


def parameters(n, edges):
    """Stable diameter and first palette with stable diameter forever after."""
    h = normalized(n, edges)
    if not n:
        return 0, 0
    d, _ = stable(n, h)
    states = {p: max(p)+1 for p in patterns(2*n, n)
              if proper(p[:n], h) and proper(p[n:], h)}
    transitions = {}
    for p, size in states.items():
        neighbors = []
        for i in range(n):
            for c in range(min(n, size+1)):
                if c == p[i]:
                    continue
                q = canonical(p[:i]+(c,)+p[i+1:])
                if q in states:
                    neighbors.append((q, max(size, c+1)))
        transitions[p] = neighbors
    costs = {p: r if p[:n] == p[n:] else inf for p, r in states.items()}
    for _ in range(d):
        prev = costs
        costs = {p: min([prev[p]]+[max(step, prev[q]) for q, step in neighbors])
                 for p, neighbors in transitions.items()}
    for k in range(n, 0, -1):
        eligible = [p for p, r in states.items() if r <= k]
        if (not eligible or any(costs[p] > k for p in eligible)
                or all(prev[p] <= k for p in eligible)):
            return d, k+1
    return d, 1


def uniform(n, r):
    """Formula for all r-subsets as edges, r >= 2."""
    assert r >= 2 and n >= 1
    t, s = divmod(n, 2*(r-1))
    return n+t, 2*t+1+int(s > 0)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    assert parameters(0, []) == (0, 0)
    for n in range(1, 5):
        for r in range(2, n+2):
            h = list(combinations(range(n), r))
            assert parameters(n, h) == uniform(n, r)
    print('Complete uniform hypergraphs through four vertices passed.')
    for n, h in [(3, [(0, 1, 2)]), (4, [(0, 1, 2), (1, 2, 3)]),
                 (4, [(0, 1), (0, 2, 3)]), (4, [(0, 1), (0, 2), (0, 3)])]:
        d, k = parameters(n, h)
        a, b = stable(n, h)[1]
        assert len(walk(a, b, h, n+1)) == d+1
        print(h, 'diameter', d, 'threshold', k, 'witness', a, b)
    for r in (2, 3, 4):
        m = 2*r-3
        h = [e for e in combinations(range(2*m), r) if min(e) < m <= max(e)]
        a = (0,)*m+(1,)*m
        b = (1,)*m+(0,)*m
        assert len(walk(a, b, h, 2*m+1)) == 3*m+1
        assert len(walk(b, a, h, 2*m+1)) == 3*m+1
    print('Both directions of the balanced swap passed for ranks 2, 3, 4.')
    a, b = (0, 0, 0, 1, 1, 1, 0, 1), (1, 1, 1, 0, 0, 0, 0, 1)
    h = [(i, j, c) for i in range(3) for j in range(3, 6) for c in (6, 7)]
    assert minimum(a, b, h)[0] == 2
    assert all(direct_order(a, b, h, frozenset(t)) is None
               for t in combinations(range(6), 2))
    demo = [a]
    for v, c in [(6, 2), (3, 0), (4, 0), (5, 0), (0, 1), (1, 1), (2, 1), (6, 0)]:
        step = demo[-1][:v]+(c,)+demo[-1][v+1:]
        assert proper(step, h) and step != demo[-1]
        demo.append(step)
    assert demo[-1] == b and len(demo) == len(walk(a, b, h, 9))
    print('Two anchors:', ' '.join(''.join(map(str, x)) for x in demo))

"""Check distance edits and signed union updates against fresh distances and stopping recursions."""
from collections import Counter, defaultdict, deque
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import inf


def distances(n, edges):
    adj = [set() for _ in range(n)]
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    mat = []
    for s in range(n):
        row = [inf]*n
        row[s] = 0
        queue = deque([s])
        while queue:
            x = queue.popleft()
            for y in adj[x]:
                if row[y] == inf:
                    queue.append(y)
                    row[y] = row[x]+1
        mat.append(row)
    return mat


def update(mat, op, arg):
    n = len(mat)
    if op == 'vertex':
        r = [1 + min(row[x] for x in arg) for row in mat]
        return [[min(d, r[i]+r[j]) for j, d in enumerate(row)] + [r[i]]
                for i, row in enumerate(mat)] + [r+[0]]
    a, b = arg
    if op == 'edge':
        return [[min(d, row[a]+1+mat[b][j], row[b]+1+mat[a][j]) for j, d in enumerate(row)]
                for row in mat]
    assert op == 'bridge'
    side = [row[a] < row[b] for row in mat]
    return [[d if side[i] == side[j] else inf for j, d in enumerate(row)]
            for i, row in enumerate(mat)]


def constraints(mat, edges):
    rim = [[min(x, y) for x, y in zip(mat[i], mat[j])] for i, j in edges]
    for objects in (mat, rim, mat+rim):
        masks = {sum(1 << i for i, (x, y) in enumerate(zip(u, v)) if x != y)
                 for u, v in combinations(objects, 2)}
        yield {s for s in masks if not any(t != s and t & s == t for t in masks)}


def extend(coeff, family):
    coeff = coeff.copy()
    for m in sorted(family):
        for u, value in list(coeff.items()):
            coeff[u | m] -= value
        coeff = Counter({k: v for k, v in coeff.items() if v})
    return coeff


def normalized(coeff):
    return sum((Fraction(-x, m.bit_count()) for m, x in coeff.items() if m), Fraction())


def direct(mat, edges):
    # Integer signatures of objects indexed by landmarks, independent of the masks.
    objects = [(i,) for i in range(len(mat))] + sorted(edges)
    reports = [[min(row[i] for i in obj) for obj in objects] for row in mat]
    n = len(mat)
    for idx in (range(n), range(n, len(objects)), range(len(objects))):
        @cache
        def wait(S):
            if len({tuple(reports[i][j] for i in S) for j in idx}) == len(idx):
                return Fraction()
            return (n+sum(wait(S | {i}) for i in range(n) if i not in S))/(n-len(S))
        yield wait(frozenset())


def check(mat, edges, op, arg):
    if op == 'vertex':
        new_edges = edges | {(i, len(mat)) for i in arg}
    elif op == 'edge':
        new_edges = edges | {arg}
    else:
        new_edges = edges-{arg}
    new = update(mat, op, arg)
    assert new == distances(len(new), new_edges)
    for typ, (before, after, m, t) in enumerate(zip(
            constraints(mat, edges), constraints(new, new_edges),
            direct(mat, edges), direct(new, new_edges))):
        shared = extend(Counter({0: 1}), before & after)
        old = normalized(extend(shared, before-after))
        add = normalized(extend(shared, after-before))
        assert m == len(mat)*old
        predicted = Fraction(len(new), len(mat))*m+len(new)*(add-old)
        assert predicted == t
        sign = '+' if t > m else '-' if t < m else '='
        signs[op, typ][sign] += 1
        examples.setdefault((op, typ, sign), (sorted(edges), arg, str(m), str(t)))


def subsets(items):
    return (set(p) for i in range(len(items)+1) for p in combinations(items, i))


def cones():
    for n in range(5, 13):
        for cycle in [False, True]:
            base = {(i, i+1) for i in range(n-1)}
            if cycle:
                base.add((0, n-1))
            edges = base | {(i, n) for i in range(n)}
            mat = distances(n+1, edges)
            v, e, m = constraints(mat, edges)
            assert e == {(1 << i)+(1 << j) for i, j in combinations(range(n), 2)}
            assert m == {1 << i for i in range(n)}
            h = sum(Fraction(1, j) for j in range(1, n+1))
            if n >= 10:
                # The direct recursion is exponential. Check these via mask coefficients.
                edge, mixed = ((n+1)*normalized(extend(Counter({0: 1}), c))
                               for c in (e, m))
            else:
                vertex, edge, mixed = direct(mat, edges)
            assert edge == (n+1)*(h-1) and mixed == (n+1)*h
            if n < 10:
                assert vertex == (n+1)*normalized(extend(Counter({0: 1}), v))
    print('Both cone families pass, base orders 5 through 12.')


if __name__ == '__main__':
    signs = defaultdict(Counter)
    examples = {}
    total = 0
    for n in range(2, 5):
        pairs = set(combinations(range(n), 2))
        for edges in subsets(pairs):
            mat = distances(n, edges)
            if inf in mat[0]:
                continue
            for pair in pairs-edges:
                check(mat, edges, 'edge', pair)
                total += 1
            for pair in edges:
                if inf in distances(n, edges-{pair})[0]:
                    check(mat, edges, 'bridge', pair)
                    total += 1
            for nbrs in subsets(range(n)):
                if nbrs:
                    check(mat, edges, 'vertex', tuple(sorted(nbrs)))
                    total += 1
    print(total, 'edits in three models')
    for key, counter in sorted(signs.items()):
        print(key, counter, examples.get((*key, '-')))
    # Two ways to reach the same triangle and square with a pendant edge.
    base = {(0, 1), (1, 2), (1, 3), (1, 4), (2, 3)}
    bigger = base | {(2, 5)}
    final = bigger | {(4, 5)}
    for graph, n, expected in [(base, 5, ('15/4', '65/12', '125/12')),
                               (bigger, 6, ('19/5', '59/10', '25/2')),
                               (final, 6, ('7/2', '27/5', '101/10'))]:
        assert tuple(map(str, direct(distances(n, graph), graph))) == expected
    check(distances(5, base), base, 'vertex', (2, 4))
    check(distances(6, bigger), bigger, 'edge', (4, 5))
    print('Both edits decrease all three means.')
    cones()

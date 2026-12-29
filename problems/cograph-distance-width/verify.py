"""Exact checks of distance multiplicity and its equality criterion."""
from functools import cache
from itertools import combinations
from math import gcd


@cache
def shapes(n):
    # Unordered rooted trees with n leaves and no unary nodes.
    if n == 1:
        return ((),)
    pool = [(i, shape) for i in range(1, n) for shape in shapes(i)]

    def build(left, start):
        if not left:
            yield ()
            return
        for j in range(start, len(pool)):
            size, subtree = pool[j]
            if size > left:
                break
            for tail in build(left-size, j):
                yield (subtree,) + tail

    return tuple(build(n, 0))


def combine(join, *graphs):
    mask, rows = 0, []
    for graph in graphs:
        right = ((1 << len(graph))-1) << len(rows)
        left = mask if join else 0
        if join:
            rows = [a | right for a in rows]
        rows += [left | (a << len(rows)) for a in graph]
        mask |= right
    return tuple(rows)


def graph(tree, join=True):
    if not tree:
        return (0,)
    return combine(join, *(graph(s, not join) for s in tree))


def width(g):
    # Direct antichain search for small inputs. For large witnesses use
    # Dilworth and a bipartite matching, ordering equivalent vertices by index.
    n = len(g)
    le = [[a & ~(b | 1 << j) == 0 for j, b in enumerate(g)] for a in g]
    if n <= 9:
        for k in range(n, 0, -1):
            for subset in combinations(range(n), k):
                if all(not (le[i][j] or le[j][i]) for i, j in combinations(subset, 2)):
                    return k
    up = [[j for j in range(n) if le[i][j] and (i < j or not le[j][i])]
          for i in range(n)]
    match = {}

    def extend(i, seen):
        for j in up[i]:
            if j not in seen:
                seen.add(j)
                if j not in match or extend(match[j], seen):
                    match[j] = i
                    return True
        return False

    return n - sum(extend(i, set()) for i in range(n))


def nullity(rows):
    # Fraction-free elimination, with row content removed.
    a = [row[:] for row in rows]
    r, m = 0, len(a[0])
    for j in range(m):
        pivot = next((i for i in range(r, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[pivot], a[r] = a[r], a[pivot]
        for i in range(r+1, len(a)):
            c = a[i][j]
            if c:
                v = [a[r][j]*u-c*z for u, z in zip(a[i], a[r])]
                d = gcd(*v)
                a[i] = [u//d for u in v] if d > 1 else v
        r += 1
    return m-r


def char(m):
    # Faddeev-LeVerrier. Return coefficients in descending powers.
    n = len(m)
    rows = [[int(i == j) for j in range(n)] for i in range(n)]
    coefficients = [1]
    for k in range(1, n+1):
        cols = list(zip(*rows))
        rows = [[sum(a*b for a, b in zip(row, col)) for col in cols] for row in m]
        q, r = divmod(-sum(row[i] for i, row in enumerate(rows)), k)
        assert r == 0
        for i in range(n):
            rows[i][i] += q
        coefficients.append(q)
    return coefficients


def primitive(p):
    # Clear the common factor. The first coefficient need not become one.
    while p and not p[0]:
        p = p[1:]
    if not p:
        return []
    scale = gcd(*p) * (1 if p[0] > 0 else -1)
    return [z//scale for z in p]


def repeated(p):
    q = [z*(len(p)-1-i) for i, z in enumerate(p[:-1])]
    while q:
        while len(p) >= len(q):
            scaled = [q[0]*z for z in p]
            for j, z in enumerate(q):
                scaled[j] -= p[0]*z
            p = primitive(scaled)
        p, q = q, p
    return primitive(p)


def without(p, z):
    while len(p) > 1:
        out = [p[0]]
        for b in p[1:]:
            out.append(out[-1]*z+b)
        if out.pop():
            break
        p = out
    return p


def maximum_order(p):
    order = 0
    while len(p) > 1:
        order += 1
        p = repeated(p)
    return order


def rule(tree, t, join=True):
    # As a (numerator, denominator) pair, so infinities need no rounding.
    if not tree:
        return (t+1, t), True, 0
    children = [rule(c, t, not join) for c in tree]
    nonleaves = sum(bool(c) for c in tree)
    p, h, yes = 0, 0, True
    a, b = 1, 1
    for (u, v), marked, dim in children:
        h += dim
        yes &= marked
        if join:
            u, v = v, u
        if not v:
            p += 1
        else:
            a, b = a*v + b*(u-v), b*v
    if p:
        a, b = 1, 0
        h += p-1
    return ((b, a) if join else (a, b)), yes and (nonleaves < 2 or nonleaves == p), h


def distances(g):
    # BFS from each vertex.
    rows = []
    for i in range(len(g)):
        d = [-1]*len(g)
        d[i], queue = 0, [i]
        for v in queue:
            for j in range(len(g)):
                if d[j] < 0 and g[v] >> j & 1:
                    d[j] = d[v]+1
                    queue.append(j)
        assert min(d) == 0
        rows.append(d)
    return rows


def mult(m, z):
    return nullity([[a - z*(i == j) for j, a in enumerate(row)]
                    for i, row in enumerate(m)])


def scan():
    count = checks = hits = 0
    for n in range(1, 9):
        for tree in shapes(n):
            g = graph(tree)
            w, d = width(g), distances(g)
            count += 1
            p = without(without(char(d), -1), -2)
            assert maximum_order(p) <= w
            # All possible integer eigenvalues by the maximum row sum.
            for z in range(-2*(n-1), 2*(n-1)+1):
                if z in (-1, -2):
                    continue
                (a, b), marked, h = rule(tree, -2-z)
                m = mult(d, z)
                assert m == h+(2*a == b)
                assert (h == w-1) == marked
                assert (m == w) == (marked and 2*a == b)
                checks += 1
                hits += m == w
    print(count, 'connected cotrees of orders 1..8,', checks,
          'integer tests with', hits, 'equality hits')


def family(k):
    edge = (2, 1)
    inner = combine(True, combine(False, *([edge]*k)), (6, 5, 3))
    g = combine(True, combine(False, inner, (0,)), edge)
    d = distances(g)
    assert width(g) == mult(d, -3) == k
    for j in range(k):
        v = [2*int(j == i//2) for i in range(2*k)] + [2, 2, 2, -6, -1, -1]
        assert [sum(a*b for a, b in zip(row, v)) for row in d] == [-3*x for x in v]


if __name__ == '__main__':
    scan()
    for k in range(1, 26):
        family(k)
    print('Basis and exact multiplicity checked for widths 1..25.')

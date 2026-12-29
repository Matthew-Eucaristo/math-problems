"""Exact finite checks for the signless Laplacian multiplicity theorem."""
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

def forbidden(g):
    return {a.bit_count() - ((a >> j) & 1)
            for i, a in enumerate(g) for j, b in enumerate(g[:i])
            if (a ^ b) & ~((1 << i) | (1 << j)) == 0}


def matrix(g, distance):
    # Construct Q or D^Q directly.
    mat = []
    for i, a in enumerate(g):
        row = [1 if a >> j & 1 else 2*distance for j in range(len(g))]
        row[i] = 0
        row[i] = sum(row)
        mat.append(row)
    return mat


def multiplicity(mat, z):
    return nullity([[a - z*(i == j) for j, a in enumerate(row)]
                    for i, row in enumerate(mat)])


def bound(w, distance):
    if w == 1:
        return 1 + distance
    return 3*w//2 - int(not distance and w % 2 == 0 and w >= 4)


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


def scan():
    count = tests = 0
    for n in range(2, 9):
        for tree in shapes(n):
            count += 1
            g = graph(tree)
            w = width(g)
            skip = forbidden(g)
            for distance in (False, True):
                mat = matrix(g, distance)
                poly = char(mat)
                for x in skip:
                    poly = without(poly, 2*(n-2)-x if distance else x)
                assert maximum_order(poly) <= bound(w, distance)
                for x in range(-2, 2*n-1):
                    if x in skip:
                        continue
                    z = 2*(n-2)-x if distance else x
                    m = multiplicity(mat, z)
                    assert m <= bound(w, distance), (g, w, distance, x, m)
                    tests += 1
    print(count, 'connected cotrees of orders 2..8,', tests, 'nonlocal tests')


def join(*graphs):
    return combine(True, *graphs)


def union(*graphs):
    return combine(False, *graphs)


def empty(n):
    return (0,)*n


def clique(n):
    return join(*([empty(1)]*n))


def v(b):
    star = join(empty(1), empty(2))
    return join(clique(b), union(empty(1), star))


def branch(b, t):
    return union(v(b), empty(t-2))


def witness(w, distance):
    # Return the graph and x (the spectral parameter before reflection).
    if w == 1:
        return v(4), 4
    if w == 2 and not distance:
        return join(branch(2, 4), branch(2, 4)), 10
    r = w//2
    base = join(*([union(v(4), v(4))]*r))
    x = 16*r-12
    if distance:
        t = 10+x
        other = branch(2*t, t) if w % 2 else clique(t)
        g = join(union(base, empty(x)), other)
    elif w % 2:
        t = 10+2*x
        g = join(union(base, empty(2*x)), branch(t//2, t))
    else:
        return base, x
    return g, len(g)-2-t


if __name__ == '__main__':
    for w in range(1, 9):
        for distance in (False, True):
            g, x = witness(w, distance)
            assert width(g) == w and x not in forbidden(g)
            z = 2*(len(g)-2)-x if distance else x
            m = multiplicity(matrix(g, distance), z)
            assert m == bound(w, distance), (w, z, m)
            print('D^Q' if distance else 'Q', 'width', w, 'order', len(g),
                  'eigenvalue', z, 'multiplicity', m)
    scan()

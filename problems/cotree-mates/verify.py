"""Check the joint switch and the class generating functions."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import factorial, prod
from functools import cache
from itertools import combinations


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



def make(swapped):
    # X = 3K4, Y = 2K3,3, U is independent and V is an edge.
    g = [set() for _ in range(28)]

    def link(i, j):
        g[i].add(j)
        g[j].add(i)

    for i, j in combinations(range(12), 2):
        if i//4 == j//4:
            link(i, j)
        if i//6 == j//6 and i//3 != j//3:
            link(i+12, j+12)
    link(26, 27)
    for i in range(24):
        k = 24+2*((i >= 12) ^ swapped)
        link(i, k)
        link(i, k+1)
    return g


def complement(g):
    return [set(range(len(g)))-row-{i} for i, row in enumerate(g)]


def embed(g):
    # First make a connected graph, then add an isolate and a final apex.
    h = [row | {28, 30} for row in g]
    return h+[set(range(28)) | {30}, {30}, set(range(30))]


def shape(g):
    if len(g) == 1:
        return '.'
    for op, h in (('+', g), ('*', complement(g))):
        seen = set()
        parts = []
        for u in range(len(h)):
            if u in seen:
                continue
            queue = [u]
            seen.add(u)
            for v in queue:
                queue.extend(h[v]-seen)
                seen.update(h[v])
            parts.append(queue)
        if len(parts) > 1:
            sub = [shape([{j for j, v in enumerate(p) if v in g[u]} for u in p])
                   for p in parts]
            return op+'('+','.join(sorted(sub))+')'
    raise ValueError('induced subgraph is not a cograph')


def matrices(g, connected):
    n = len(g)
    a = [[int(j in row) for j in range(n)] for row in g]
    yield a
    yield [[len(g[i])*(i == j) for j in range(n)] for i in range(n)]
    yield [[(i != j)-2*z for j, z in enumerate(row)] for i, row in enumerate(a)]
    for sign in (-1, 1):
        yield [[(i == j)*sum(row)+sign*z for j, z in enumerate(row)]
               for i, row in enumerate(a)]
    if not connected:
        return
    d = []
    for i in range(n):
        row, queue = {i: 0}, [i]
        for v in queue:
            for w in g[v]:
                if w not in row:
                    row[w] = row[v]+1
                    queue.append(w)
        d.append([row[j] for j in range(n)])
    yield d
    for sign in (-1, 1):
        yield [[(i == j)*sum(row)+sign*z for j, z in enumerate(row)]
               for i, row in enumerate(d)]
    e = [max(row) for row in d]
    for f in (min, max):
        yield [[z if z == f(e[i], e[j]) else 0 for j, z in enumerate(row)]
               for i, row in enumerate(d)]


def switches():
    a, b = make(False), make(True)
    count = 0
    for g, h in ((a, b), (complement(a), complement(b))):
        for connected in (False, True):
            u, v = (embed(g), embed(h)) if connected else (g, h)
            assert shape(u) != shape(v)
            s = [1]*12+[-1]*12+[0]*(len(u)-24)
            # R = I-ss^T/12. Verify R*M=N*R with the denominator cleared.
            for m, n in zip(matrices(u, connected), matrices(v, connected)):
                l = [sum(x*y for x, y in zip(s, col)) for col in zip(*m)]
                r = [sum(x*y for x, y in zip(s, row)) for row in n]
                for i, j in product(range(len(u)), repeat=2):
                    assert 12*(m[i][j]-n[i][j]) == s[i]*l[j]-r[i]*s[j]
                count += 1
    print(count, 'exact matrix identities, all four pairs nonisomorphic.')


@cache
def aut(tree):
    return prod(aut(k)**m*factorial(m) for k, m in Counter(tree).items())


@cache
def size(tree):
    return sum(map(size, tree)) if tree else 1


@cache
def collapse(tree):
    if not tree:
        return '.'
    if size(tree) == 3:
        return 'X'
    return '('+''.join(sorted(map(collapse, tree)))+')'


def weight_test(limit=10):
    # As a manageable substitute, identify the two shapes on three leaves.
    for labelled in (False, True):
        weights = defaultdict(list)
        expected = [F(0)]*(limit+1)
        for n in range(1, limit+1):
            for tree in shapes(n):
                weights[n, collapse(tree)].append(F(1, aut(tree)) if labelled else F(1))
        p = [F(1)]+[F(0)]*limit
        for (k, key), w in weights.items():
            expected[k] += max(w)
            b = [F(0)]*(limit//k+1)
            for r in range(len(b)):
                for parts in combinations_with_replacement(range(len(w)), r):
                    f = prod(w[j]**m/factorial(m) for j, m in Counter(parts).items())
                    b[r] = max(b[r], f if labelled else F(1))
            p = [sum(p[i-k*r]*b[r] for r in range(i//k+1)) for i in range(limit+1)]
        p[0] -= 1
        p[1] += 1
        p[3] -= min(weights[3, 'X'])
        assert p == [2*x for x in expected]
    print('Both weight identities checked through', limit, 'leaves.')


if __name__ == '__main__':
    switches()
    weight_test()

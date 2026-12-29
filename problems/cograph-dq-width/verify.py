"""Exact comparisons for Q344 and Q345, with no third-party dependencies."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def build(a):
    # At each further step, complement the union of the old graph and a clique.
    g = [set() for _ in range(a[0])]
    for size in a[1:]:
        old = len(g)
        vertices = set(range(old+size))
        g = [vertices-row-{i} for i, row in enumerate(g)]
        g.extend(set(range(old)) for _ in range(size))
    return g


def distances(g):
    answer = []
    for u in range(len(g)):
        row, queue = {u: 0}, [u]
        for v in queue:
            for w in g[v]:
                if w not in row:
                    row[w] = row[v]+1
                    queue.append(w)
        assert len(row) == len(g)
        row[u] = sum(row.values())
        answer.append([row[i] for i in range(len(g))])
    return answer


def width(g):
    vertices = range(len(g))
    comparable = {(i, j) for i, j in combinations(vertices, 2)
                  if g[i] <= g[j] | {j} or g[j] <= g[i] | {i}}
    for k in range(2, len(g)+1):
        if not any(comparable.isdisjoint(combinations(group, 2))
                   for group in combinations(vertices, k)):
            return k-1
    return len(g)


def eliminate(matrix, x):
    """Return rank and determinant of xI minus an integer matrix."""
    n = len(matrix)
    t = [[x*(i == j)-value for j, value in enumerate(row)]
         for i, row in enumerate(matrix)]
    sign, last, r = 1, 1, 0
    for j in range(n):
        u = next((i for i in range(r, n) if t[i][j]), None)
        if u is None:
            continue
        if u != r:
            t[u], t[r] = t[r], t[u]
            sign *= -1
        pivot = t[r][j]
        for i in range(r+1, n):
            for k in range(j+1, n):
                z = t[i][k]*pivot-t[i][j]*t[r][k]
                t[i][k], tail = divmod(z, last)
                assert not tail
        r += 1
        last = pivot
    return r, sign*last if r == n else 0


def parameters(a):
    m = len(a)
    b = [1+(m-1-i)%2 for i in range(m)]
    c = [3-r for r in b]
    t = [(a[i]-1)*c[i]+b[i]*sum(a[:i])+sum(a[j]*b[j] for j in range(i+1, m))
         for i in range(m)]
    local = [t[i]-c[i] for i in range(m) for _ in range(a[i]-1)]
    h = [t[i]-c[i]+(c[i]-b[i])*a[i] for i in range(m)]
    return b+[0], local, h


def path(a, b, local, h, x):
    e = [F(v-x, size) for v, size in zip(h, a)] + [F(0)]
    f = [e[i]+e[i+1]+b[i]-b[i+1] for i in range(len(a))]
    # Sum matchings according to whether the last edge is used.
    prev, result = F(1), f[0]
    for i in range(1, len(a)):
        prev, result = result, result*f[i]-prev*e[i]**2
    return (-1)**len(a)*prod(a)*result*prod(x-y for y in local)


def check(a):
    n = sum(a)
    g = build(a)
    matrix = distances(g)
    w = width(g)
    assert w == 1+sum(s > 1 for s in a[2:])
    b, loc, h = parameters(a)
    for x in range(n-1, 2*n):
        assert path(a, b, loc, h, x) == eliminate(matrix, x)[1]
    violations = []
    for x in set(h[1:])-set(loc):
        mult = n-eliminate(matrix, x)[0]
        assert mult <= w+1
        if mult > w:
            violations.append((a, x, mult))
    return violations


def main():
    g = build((1,)*8)
    m = distances(g)
    assert width(g) == 1 and eliminate(m, 8)[0] == 6
    assert [m[i][i] for i in range(8)] == [10, 10, 11, 9, 12, 8, 13, 7]
    for v in [(-1, -1, 1, 1, 0, 0, 0, 0), (2, 2, -2, 0, -1, 1, -1, 1)]:
        assert [sum(t*u for t, u in zip(row, v)) for row in m] == [8*u for u in v]
    count, examples = 0, []
    for n in range(2, 11):
        for mask in product((0, 1), repeat=n-1):
            blocks = [0]+[i for i, v in enumerate(mask, 1) if v]+[n]
            a = tuple(y-x for x, y in zip(blocks, blocks[1:]))
            if len(a) >= 2:
                examples.extend(check(a))
                count += 1
    assert ((1,)*8, 8, 2) in examples and count == 1013
    print(f"Verified {count} compositions. Original bound fails at {len(examples)} "
          "nonlocal eigenvalues. The corrected inequality holds on the whole sample.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()

"""Exact gap checks, trial vectors and polynomial identities."""
from fractions import Fraction as F
from itertools import product
from math import comb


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
        answer.append([row[i] for i in range(len(g))])
    return answer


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


def matrices(g):
    d = distances(g)
    e = [max(row) for row in d]

    def ecc(f):
        return [[z if z == f(e[i], e[j]) else 0 for j, z in enumerate(row)]
                for i, row in enumerate(d)]

    s = [[int(i != j)-2*int(j in row) for j in range(len(g))]
         for i, row in enumerate(g)]
    return s, d, ecc(min), ecc(max)


def side(p, x, sign):
    # Descartes is exact for a real-rooted polynomial. Clear denominators
    # in the coefficients of p(x+sign*t), omitting any zero coefficients.
    a, b = x.numerator, x.denominator
    n = len(p)-1
    coeff = [sign**k * sum(p[n-j]*comb(j, k)*a**(j-k)*b**(n-j)
                            for j in range(k, n+1)) for k in range(n+1)]
    nz = [z > 0 for z in coeff if z]
    return sum(u != v for u, v in zip(nz, nz[1:]))



def gaps():
    count = 0
    r = F(99, 70)
    assert r*r > 2
    for n in range(2, 11):
        for cuts in product((0, 1), repeat=n-1):
            starts = [0] + [i+1 for i, bit in enumerate(cuts) if bit] + [n]
            a = [y-x for x, y in zip(starts, starts[1:])]
            if len(a) == 1:
                continue
            count += 1
            s, d, emin, emax = matrices(build(a))
            # Intervals are checked up to the slightly stronger rational
            # endpoints on these small instances only.
            p = char(s)
            assert side(p, -r, -1) == side(p, -1, -1)
            assert side(p, r, 1) == side(p, 1, 1)
            assert side(p, -1, 1) + side(p, 1, -1) == n
            for m, x in [(emin, -1-r), (emax, -1-r), (d, -(3+r)/2)]:
                p = char(m)
                assert side(p, x, -1) == side(p, -2, -1)
    print(count, 'connected block compositions checked, orders 2..10.')


def twin_branches(m):
    size = 2*m+2
    top = 2*size
    g = [set() for _ in range(top+1)]

    def edge(i, j):
        g[i].add(j)
        g[j].add(i)

    for i in range(top):
        edge(i, top)
        if i % size:
            edge(i, i-i % size)
        if i % size >= 2 and i % 2 == 0:
            edge(i, i+1)
    _, d, emin, emax = matrices(g)
    u = F(1, 2*m+1)
    assert u**3-u**2-(2*m+1)*u+1 < 0
    # A degree-three vector identity follows from four distinct inputs.
    for t in (-1, 0, 1, 2):
        a = [t*(t-1), t-1]+[t]*(2*m)
        v = a+[-z for z in a]+[0]
        p = t**3-t**2-(2*m+1)*t+1
        for mat, c in [(d, 1), (emin, 2), (emax, 2)]:
            res = [sum(y*z for y, z in zip(row, v)) + (2+c*t)*v[i]
                   for i, row in enumerate(mat)]
            assert res == [c*p*((i == 0)-(i == size)) for i in range(top+1)]


def residual(k):
    # v = a + sqrt(2) b, using P=1, Q=-1 -/+ sqrt(2) and doubled weights.
    s, d, emin, emax = matrices(build([1]*(2*k+1)+[2]))
    assert emin == emax
    for sign in (1, -1):
        a, b = [], []
        for j in range(k):
            h = (-1)**(j+1)*(1 if j in (0, k-1) else 2)
            a.extend([h, -h])
            b.extend([0, -sign*h])
        a += [0]*3
        b += [0]*3
        for mat, scale, shift in ((s, 1, 0), (d, 2, 3), (emin, 1, 1)):
            # (scale*M+shift*I-sign*sqrt(2)*I)v
            for i, row in enumerate(mat):
                y = scale*sum(u*z for u, z in zip(row, a))+shift*a[i]-2*sign*b[i]
                z = scale*sum(u*w for u, w in zip(row, b))+shift*b[i]-sign*a[i]
                assert abs(y)+abs(z) <= 4
                if i not in (0, 1, 2*k-2, 2*k-1):
                    assert (y, z) == (0, 0)


if __name__ == '__main__':
    for m in range(1, 33):
        twin_branches(m)
    for k in list(range(3, 33))+[64, 128]:
        residual(k)
    print('32 doubled branches and 32 alternating-vector examples passed.')
    gaps()

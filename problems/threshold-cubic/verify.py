"""Exact tests of threshold eccentricity integrality."""
from itertools import product
from math import isqrt


def threshold(word):
    g = [set() for _ in word]
    for j, bit in enumerate(word):
        if bit == '1':
            for i in range(j):
                g[i].add(j)
                g[j].add(i)
    return g


def eccentricity(g):
    d = []
    for u in range(len(g)):
        q, dist = [u], {u: 0}
        for v in q:
            for w in g[v]:
                if w not in dist:
                    q.append(w)
                    dist[w] = dist[v]+1
        d.append([dist[j] for j in range(len(g))])
    e = list(map(max, d))
    return [[z if z == max(e[i], e[j]) else 0 for j, z in enumerate(row)]
            for i, row in enumerate(d)]


def at(poly, t):
    x = 0
    for y in poly:
        x = x*t+y
    return x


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


def p(a, b, c, t):
    return t*(t+1)*(t+1-a-c)-b*c*(t+1-a)


def square(n):
    return isqrt(n)**2 == n


def test(a, b, c):
    if a == 1:
        return square((c+1)**2+4*b*c)
    prod = b*c*(a-1)
    return any(prod % u == 0 and not p(a, b, c, u)
               and square((a+c-2-u)**2+4*(prod//u)) for u in range(1, a-1))


def compare(a, b, c, d):
    word = '0'*a+'1'*b+'0'*c+'1'*d
    m = eccentricity(threshold(word))
    cp = char(m)
    for x in range(len(word)+1):
        value = (2*x-d+1)*(2*x+1)**(d-1)*(2*x+2)**(a+c-2)*(2*x)**(b-1)
        assert at(cp, 2*x) == value*8*p(a, b, c, x)


def roots(a, b, c):
    # Half-spectrum is adjacency on a+b+c vertices. Try all integers
    # in the row-sum bound. The signs in the proof give three simple roots.
    n = a+b+c
    return [x for x in range(1-n, n) if p(a, b, c, x) == 0]


if __name__ == '__main__':
    assert all(p(7, 5, 6, i) % 11 for i in range(11))
    assert not test(7, 5, 6)
    assert roots(7, 5, 12) == [-6, 3, 20]
    for c in (6, 12):
        compare(7, 5, c, 1)
    for a, b, c, d in product(range(1, 6), range(1, 6), range(1, 6), (1, 3)):
        compare(a, b, c, d)
    count = 0
    for a, b, c in product(range(1, 21), repeat=3):
        values = roots(a, b, c)
        assert test(a, b, c) == (len(values) == 3)
        if len(values) == 3:
            count += 1
            if a > 1:
                neg, u, v = values
                r = -neg
                k = u+v-r+1
                w = r*(u+v)-u*v-k
                assert (a-1)*w == r*u*v and c == k+1-a and b*c == w
    x, y = 3, 1
    for step in range(20):
        x, y = 161*x+360*y, 72*x+161*y
        s, rem = divmod(x-3, 10)
        assert rem == 0 and y*y == 20*s*s+12*s+1
        assert all(p(2*s+1, 2*s+2, s, z) == 0
                   for z in (s, (2*s-1+y)//2, (2*s-1-y)//2))
    print('252 matrices,', count, 'integral triples out of 8000, 20 recurrence steps.')

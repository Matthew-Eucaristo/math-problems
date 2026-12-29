"""Exact checks of threshold recovery and adjacency mates."""
from itertools import combinations, product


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


def adjacency(g):
    return [[int(j in row) for j in range(len(g))] for row in g]


def family(size, left_clique):
    a, b, c = size
    g = [set() for _ in range(a+b+c)]
    for i, j in combinations(range(len(g)), 2):
        if (j < a and left_clique) or i < a <= j or a <= i < j < a+b:
            g[i].add(j)
            g[j].add(i)
    return g


def transform(g, t):
    n = len(g)
    return ([set(range(n+t))-row-{i} for i, row in enumerate(g)] +
            [set(range(n+t))-{i} for i in range(n, n+t)])


def degrees(g):
    return sorted(map(len, g))


def pair(a):
    d = a-1
    b = d*(a-2)
    c = (a-2)*b
    e = d*d
    f = (a-2)*(b-1)
    assert d+e+f == a+b+c
    p = char([[a-1, b, c], [a, b-1, 0], [a, 0, 0]])
    q = char([[0, e, f], [d, e-1, 0], [d, 0, 0]])
    assert (p, a+b-2, c-1) == (q, e-1, d+f-2)
    if a > 5:
        return
    g = family((a, b, c), True)
    h = family((d, e, f), False)
    assert degrees(g) != degrees(h)
    # In the word the universal block is last.
    ordered = [{(j-a) % len(g) for j in row} for row in g[a:]+g[:a]]
    assert ordered == threshold('0'+'1'*(b-1)+'0'*c+'1'*a)
    if a > 4:
        return
    cp = char(adjacency(g))
    assert cp == char(adjacency(h))
    for x in range(len(g)+1):
        assert at(cp, x) == at(p, x)*(x+1)**(a+b-2)*x**(c-1)
    for t in range(1, 6):
        u, v = transform(g, t), transform(h, t)
        assert degrees(u) != degrees(v)
        assert char(eccentricity(u)) == char(eccentricity(v))
    if a == 3:
        assert p == [1, -3, -10, 6]
        assert degrees(g) == [3, 3, 4, 4, 6, 6, 6]
        assert degrees(h) == [2, 5, 5, 5, 5, 5, 5]


def divide(p, root):
    q = [p[0]]
    for a in p[1:]:
        q.append(root*q[-1]+a)
    assert q.pop() == 0
    return q


def word_check():
    seen = set()
    for n in range(1, 11):
        for bits in product('01', repeat=max(0, n-2)):
            word = '0'+''.join(bits)+'1'*(n > 1)
            g = threshold(word)
            p = char(eccentricity(g))
            assert tuple(p) not in seen
            seen.add(tuple(p))
            t = 1
            while not at(p, -1):
                p = divide(p, -1)
                t += 1
            assert t == degrees(g).count(n-1)
            rest = [i for i, row in enumerate(g) if len(row) < n-1]
            h = [[int(i != j and j not in g[i]) for i in rest] for j in rest]
            assert divide(p, t-1) == [x*2**i for i, x in enumerate(char(h))]
    print(len(seen), 'connected threshold words with distinct spectra and exact recovery.')


if __name__ == '__main__':
    for a in range(3, 103):
        pair(a)
    print('100 quotient pairs and 10 full eccentricity pairs passed.')
    word_check()

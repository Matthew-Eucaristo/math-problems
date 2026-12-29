"""Direct finite-field and star witnesses. Only the Python standard library."""
from itertools import combinations, product


def slope(p, u, v):
    x, y = (b-a for a, b in zip(u, v))
    assert x or y
    return p if not x else y * pow(x, -1, p) % p


def coloring(t, p, n):
    assert p*p <= n and 2*t <= p+1
    pts = list(product(range(p), repeat=2))
    pts.extend([pts[0]] * (n-p*p))
    return [[0 if a == b else min(slope(p, a, b)//2, t-1)
             for b in pts] for a in pts]


def check(t, p, n, a, b):
    matrix = coloring(t, p, n)
    goal = n-a-b-1
    assert goal > 0
    for i in range(t):
        masks = [sum(1 << y for y in range(n) if y != x and matrix[x][y] == i)
                 for x in range(n)]
        for x, y in combinations(range(n), 2):
            if matrix[x][y] != i:
                assert (masks[x] & masks[y]).bit_count() >= goal


def star(t, q):
    n = t*q+1
    assert q % 2 == 0
    for v in range(n):
        counts = [0]*t
        for w in range(n):
            if v != w:
                r = min(abs(w-v), n-abs(w-v))
                counts[(r-1)//(q//2)] += 1
        assert counts == [q]*t
        assert max(n-1-m for m in counts) == (t-1)*q


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    for t, p in ((3, 5), (4, 7), (5, 11), (6, 11), (7, 13)):
        q = 2
        while t*q+2 < p*p:
            q += 2
        star(t, q)
        check(t, p, t*q+2, q-1, (t-1)*q)
        print('colors', t, 'field', p, 'leaves', q-1, (t-1)*q, 'star threshold', t*q+2)

"""Check tangent ranks and multiply in a moving basis, using exact arithmetic."""
from fractions import Fraction
from itertools import product


def tangent(n, kind):
    # Compute all projected tangent rows without splitting by cyclic shifts.
    def entry(i, j):
        if kind != 'skew':
            return i, int(i == j)
        if i == 0:
            weight = j
        elif j == 0:
            weight = -i
        else:
            weight = int((i,j) == (1,n-1))-int((j,i) == (1,n-1))
        return (i+j) % n, weight

    pivots, prime = {}, 1009
    r = range(n)
    columns = [(u,v) for u in r for v in r if u != v]
    for i,j in product(r, repeat=2):
        if (kind == 'skew' and i >= j) or (kind == 'comm' and i > j):
            continue
        out, c = entry(i,j)
        block = {k: [0]*len(columns) for k in r}
        for pos,(u,v) in enumerate(columns):
            if out == v:
                block[u][pos] += c
            if i == v:
                h, b = entry(u,j)
                block[h][pos] -= b
            if j == v:
                h, b = entry(i,u)
                block[h][pos] -= b
        del block[out]
        for row in block.values():
            for k in range(len(row)):
                if not row[k] % prime:
                    continue
                if k not in pivots:
                    inv = pow(row[k], -1, prime)
                    pivots[k] = [inv*v % prime for v in row]
                    break
                row = [(a-row[k]*b) % prime for a,b in zip(row,pivots[k])]
    assert len(pivots) == n*(n-1), (n, kind, len(pivots))


def change(n, t):
    unit = [[int(i == j) for j in range(n)] for i in range(n)]
    basis = [[1,1]+[0]*(n-2)]+[[t*x for x in row] for row in unit[1:]]
    for i,j in product(range(n), repeat=2):
        x, y = basis[i], basis[j]
        shift = [0,0,y[1]-y[0]] + y[2:-1]
        z = [x[0]*a+x[1]*b for a,b in zip(y, shift)]
        z[1] -= z[0]
        moved = [z[0]]+[a/t for a in z[1:]]
        expected = [0]*n
        if i == 0:
            expected[j] = 1
        if i <= 1 and 1 <= j < n-1:
            expected[j+1] = 1 if i == 0 else t
        assert moved == expected


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    for n in range(2, 11):
        for kind in ('general', 'comm', 'skew'):
            if n >= 3 or kind != 'skew':
                tangent(n, kind)
        if n >= 3:
            for t in [Fraction(1,3),Fraction(-2),Fraction(4,5)]:
                change(n,t)
    print('26 full tangent ranks and 24 rational basis changes verified.')

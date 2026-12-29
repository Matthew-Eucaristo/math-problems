"""Rational row reduction via integer cross-products. No external packages."""
from itertools import combinations
from math import comb


def reduce_by(row, pivots):
    for j, p in pivots:
        if row[j]:
            row = tuple(a*p[j]-b*row[j] for a,b in zip(row,p))
    return row


def sets(n):
    vectors = [(1,)+tuple(int(b) for b in format(v, f'0{n}b')) for v in range(2**n)]
    def valid(group):
        # At the time we see i, every selected vertex greater than i is in span.
        # If i is in that span, deleting i from a circuit gives a broken circuit.
        pivots = []
        for i in reversed(range(len(vectors))):
            row = reduce_by(vectors[i], pivots)
            if not any(row):
                return False
            if i in group:
                pivots.append((next(j for j,x in enumerate(row) if x), row))
        return True
    return {g for k in range(n+1) for g in combinations(range(1, 2**n), k) if valid(g)}


def main():
    assert __debug__
    counts = [2,4,14,104,1882,94572,15028134,8378070864,17561539552946,
              144130531453121108,4728660917276019846718]
    a = [v//2 for v in counts]
    c = [0]
    for n in range(1,len(a)):
        c.append(a[n]-sum(c[j]*a[n-j] for j in range(1,n)))
    family = [sets(n) for n in range(5)]
    for n, combos in enumerate(family):
        assert len(combos) == a[n]
        if not n:
            continue
        rest = combos.copy()
        for r in range(1,n):
            left = n-r
            cut = {g for g in combos if all(x < 2**r or x % 2**r == 0 for x in g)}
            assert cut == {y+tuple(xi << r for xi in x)
                           for x in family[left] for y in family[r]}
            rest -= cut
        assert len(rest) == c[n]
        print(n, 'bits', len(combos), 'sets', len(rest), 'indecomposable')
    assert all(v % 4 == 0 for v in c[3:])
    d = [0,0,1]+[v//4 for v in c[3:]]
    b = [0]*len(a)
    lists = [1]+[0]*(len(a)-1)
    for m in range(6):
        for n in range(len(a)):
            b[n] += comb(2*m,m)*sum(lists[j]*comb(n-j+2*m,2*m) for j in range(n+1))
        lists = [sum(lists[n-j]*d[j] for j in range(n+1)) for n in range(len(a))]
    assert all(sum(b[i]*b[n-i] for i in range(n+1)) == v for n,v in enumerate(a))
    assert b[-2:] == [36028238212717315,1182129187865938009881]
    print('A116986 through n=10', b)


if __name__ == '__main__':
    main()

"""Exact checks for three-weight samples. Python 3.10+. No external modules."""
from collections import Counter
from functools import cache
from itertools import combinations
from math import comb


def choose(n, k):
    return 0 if k < 0 or k > n else comb(n, k)


def samples(a, b, c):
    # Coefficient array for all sample sizes. Each step uses a new labeled item.
    rows = [Counter({0: 1})]
    for value in [0]*a+[-1]*b+[1]*c:
        rows.append(Counter())
        for n in range(len(rows)-1, 0, -1):
            for j, x in rows[n-1].items():
                rows[n][j+value] += x
    return rows


def check(row):
    assert row and min(row.values()) > 0
    assert len(row) == max(row)-min(row)+1
    assert all(x*x >= row[j-1]*row[j+1] for j, x in row.items())


def base_cases():
    count = 0
    for a in range(7):
        for b in range(a+1):
            for c in range(a+1):
                rows = samples(a, b, c)
                # Second calculation by explicit subsets of labeled objects.
                weights = (0,)*a+(-1,)*b+(1,)*c
                for n, row in enumerate(rows):
                    assert row == Counter(map(sum, combinations(weights, n)))
                    assert sum(row.values()) == comb(len(weights), n)
                    check(row)
                    count += 1
    assert count == 1428
    print('All 1,428 small rows checked twice.')


@cache
def kernel(p, q, r):
    # First minus second group counts x - (p-x), y - (q-y), z - (2r-z).
    assert (p+q) % 2 == 0
    tally = Counter()
    for x in range(p+1):
        for y in range(q+1):
            z = (p+q)//2+r-x-y
            tally[(2*x-p)-(2*y-q)] += comb(p,x)*comb(q,y)*choose(2*r,z)
    assert tally[2] == tally[-2]
    return tally[0]-tally[2]


def kernels():
    count = 0
    for p in range(25):
        for q in range(p % 2, 25, 2):
            center = comb(p,p//2)*comb(q,q//2)
            for r in range(13):
                d = kernel(p,q,r)
                if p % 2:
                    if r == 0:
                        assert d == -center
                    else:
                        assert d >= 0
                    if r == 1:
                        assert d == 0
                    if r == 2:
                        assert d*(p+3)*(q+3) == 4*(p+q+6)*center
                else:
                    assert d >= 0
                    if r == 0:
                        assert d == center
                    if r == 1:
                        assert d*(p+2)*(q+2) == 2*(p+q+4)*center
                count += 1
    print('Signed split counts:', count)


@cache
def choices(n, total):
    # Number of ways to fix the double, single and absent sets in one color.
    return [(total-2*i, comb(n,i)*comb(n-i,total-2*i))
            for i in range(max(0,total-n), total//2+1)]


@cache
def group(a,b,c,z,s,t):
    # Totals for zeros, negatives, positives across the two samples.
    return sum(w*x*y*kernel(p,q,l//2)
               for l,w in choices(a,z)
               for q,x in choices(b,s)
               for p,y in choices(c,t))


def charge(a,b,c):
    rows = samples(a,b,c)
    reconstructed = Counter()
    remaining = {}
    charged = set()
    for z in range(0,2*a+1,2):
        for s in range(2*b+1):
            for t in range(s % 2,2*c+1,2):
                d = group(a,b,c,z,s,t)
                reconstructed[((z+s+t)//2, (t-s)//2)] += d
                if s % 2 == 0:
                    remaining[z,s,t] = d
                elif z in (0,2,2*a-2,2*a):
                    lo = z < a
                    step = 1 if lo else -1
                    key = z+2*step, s-step, t-step
                    assert key not in charged
                    charged.add(key)
                    # Check the pairing against the entire r=0 loss.
                    i,k = s//2,t//2
                    loss = (comb(a,z//2)*comb(b,i)*comb(b,i+1)*
                            comb(c,k)*comb(c,k+1))
                    assert d >= -loss and group(a,b,c,*key) >= loss
                else:
                    assert d >= 0
    assert charged <= remaining.keys() and min(remaining.values()) >= 0
    for n, row in enumerate(rows):
        check(row)
        for j in range(-b,c+1):
            assert reconstructed[n,j] == row[j]**2-row[j-1]*row[j+1]


def hooks():
    # Independently construct degree rows from addable/removable corners on
    # a hook. When removing the leg end its contribution is zero.
    count = 0
    for e in range(3, 17):
        degree = {(0,0): Counter({0: 1})}
        for length in range(49):
            b, c = (length+1)//e, length//e
            a = length-b-c
            rows = samples(a,b,c)
            for n in range(length+1):
                m = length-n
                if length:
                    row = Counter(degree.get((m,n-1), {}))
                    if m:
                        below = [(n+1, 0)]
                        if n:
                            below.append((1,1))
                        shift = sum((col-r-m) % e == 0 for r,col in below)
                        shift -= int(n > 0 and (n+m) % e == 0)
                        for j,x in degree[m-1,n].items():
                            row[j+shift] += x
                    degree[m,n] = row
                # H for the transposed hook is a shifted negative degree sum.
                ref = Counter({m//e-j: x for j,x in degree[m,n].items()})
                assert ref == rows[m], (m,n,e,ref,rows[m])
                check(degree[m,n])
                count += 1
    print('Hook shapes with modulus, including the single box:', count)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    base_cases()
    kernels()
    for a,b,c in [(7,7,7), (7,3,6), (8,8,7), (9,9,2), (10,10,10), (12,9,11)]:
        charge(a,b,c)
    print('Six full group decompositions agree with the direct minors.')
    hooks()

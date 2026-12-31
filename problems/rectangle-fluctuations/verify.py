"""Two exact second moments for all concepts, including empty-side concepts."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb


def enumerate_tables(n, m, p):
    a, d = p.numerator, p.denominator
    weights = [a**i*(d-a)**(n*m-i) for i in range(n*m+1)]
    first = second = product = 0
    mask = 2**n-1
    for table in range(2**(n*m)):
        # Every intersection of rows, including the empty intersection,
        # is a closed attribute set. Count each intersection just once.
        family = {mask}
        for j in range(m):
            row = table >> (j*n) & mask
            family |= {x & row for x in family}
        c, t = len(family), table.bit_count()
        first += weights[t]*c
        second += weights[t]*c*c
        product += weights[t]*c*t
    return tuple(Q(v, d**(n*m)) for v in (first, second, product))


def joint(n, m, p):
    # For every rectangle expand the product of its failed line tests.
    def cells(x, y):
        return sum(1 << (i+n*j) for i in x for j in y)

    def subsets(s):
        for k in range(len(s)+1):
            yield from combinations(s, k)

    def terms():
        for x in subsets(range(n)):
            for y in subsets(range(m)):
                block = cells(x, y)
                for i in subsets(set(range(n))-set(x)):
                    for j in subsets(set(range(m))-set(y)):
                        yield block | cells(i, y) | cells(x, j), (-1)**(len(i)+len(j))

    parts = list(terms())
    counts = [0]*(n*m+1)
    for r, s in parts:
        for u, v in parts:
            counts[(r | u).bit_count()] += s*v
    return sum(c*p**i for i, c in enumerate(counts))


def exact(n, m, p):
    mean = score = 0
    for x in range(n+1):
        for y in range(m+1):
            w = comb(n,x)*comb(m,y)*p**(x*y)*(1-p**x)**(m-y)*(1-p**y)**(n-x)
            if not w:
                continue
            loss = (m-y)*x*p**x/(1-p**x) if x else 0
            loss += (n-x)*y*p**y/(1-p**y) if y else 0
            mean += w
            score += w*(x*y-loss)
    return mean, (1-p)*score


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    for n, m in [(1, 2), (2, 2), (2, 3), (3, 3), (3, 4)]:
        for p in [Q(1, 2), Q(2, 3)]:
            mu, second, cross = enumerate_tables(n, m, p)
            cov = cross-mu*n*m*p
            assert (mu, cov) == exact(n, m, p)
            assert second == joint(n, m, p)
            assert (second-mu*mu)*n*m*p*(1-p) >= cov*cov
            print(n, m, p, 'mean', mu, 'variance', second-mu*mu, 'covariance', cov)

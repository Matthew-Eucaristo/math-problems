"""Compare direct enumeration with a two-set inclusion-exclusion calculation."""
from itertools import combinations
from math import comb
from fractions import Fraction as Q


def subsets(mask):
    i = mask
    while True:
        yield i
        if not i:
            return
        i = (i-1) & mask


def check(n, r, p):
    edges = [sum(1 << i for i in e) for e in combinations(range(n), r)]
    b = len(edges)
    vertices = (1 << n)-1
    sets = range(vertices+1)
    core = [sum(1 << j for j, e in enumerate(edges) if e & s == e) for s in sets]
    checks = [[core[s | (1 << v)] for v in range(n) if not s >> v & 1] for s in sets]
    a, d = p.numerator, p.denominator
    weights = [a**i*(d-a)**(b-i) for i in range(b+1)]
    first = second = mixed = 0
    for g in range(1 << b):
        m = sum(g & core[s] == core[s] and all(g & e != e for e in checks[s]) for s in sets)
        t = g.bit_count()
        weight = weights[t]
        first += weight*m
        second += weight*m*m
        mixed += weight*m*t
    mu, moment, mt = [Q(total, d**b) for total in (first, second, mixed)]
    # Union all forced edges including the successful extensions being excluded.
    def terms(s):
        for extra in subsets(vertices ^ s):
            required = core[s]
            for v in range(n):
                if extra >> v & 1:
                    required |= core[s | (1 << v)]
            yield required, (-1)**extra.bit_count()

    parts = [list(terms(s)) for s in sets]
    coeff = [0]*(b+1)
    for x in parts:
        for y in parts:
            for u, i in x:
                for v, j in y:
                    coeff[(u | v).bit_count()] += i*j
    assert moment == sum(c*p**i for i, c in enumerate(coeff))
    exact = derivative = 0
    for k in range(r-1, n+1):
        e, f = comb(k, r), comb(k, r-1)
        u = comb(n, k)*p**e*(1-p**f)**(n-k)
        exact += u
        derivative += u*(e-(n-k)*f*p**f/(1-p**f))/p
    assert mu == exact
    assert mt-b*p*mu == p*(1-p)*derivative
    var = moment-mu**2
    assert var >= p*(1-p)*derivative**2/b
    if n == r == 2:
        assert derivative < 0
    print(n, r, p, 'mean', mu, 'variance', var, 'edge covariance', mt-b*p*mu)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    for n, r in [(2, 2), (4, 2), (5, 2), (5, 3), (6, 4)]:
        for p in [Q(1, 2), Q(2, 3)]:
            check(n, r, p)

"""Exact certificate for the cubic inequality and checks of the lower bound."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb

CAPS = ((1, 2, 4, 8, 15), (3, 5, 7, 10, 11), (6, 9, 12, 13, 14))


def check_caps():
    nonzero = set(range(1, 16))
    assert sorted(v for part in CAPS for v in part) == sorted(nonzero)
    for part in CAPS:
        assert {p ^ q for p, q in combinations(part, 2)} == nonzero - set(part)
        for x, y in combinations(range(16), 2):
            if x ^ y not in part:
                assert sum((x ^ z) in part and (y ^ z) in part for z in range(16)) == 2
    for a in range(7, 10001):
        t = a // 7
        n = 2*a + 1 + 2*t
        assert n >= 16*t and n - 2*a - 1 == 2*t


def gap(x, y, z):
    H = x+y+z
    C = x*y+y*z+z*x
    W = Q(15, 8)*max(H, 2*z)
    A, B, D = (t+Q(5, 9)-Q(16, 81)*(H-t) for t in (x, y, z))
    return (3*H - 4*C + (4-B/2)*W + A*x*(y+z) + B*y*z
            + (D-B)*z*max(x+y-5, 0))


# Range of s=x+y, z above s?, splits in the s and x directions,
# expected zero count and smallest positive Bernstein coefficient.
BOXES = [
    (0, 5, False, 1, 2, 32, Q(16435, 2592)),
    (0, 5, True,  1, 3, 12, Q(28117, 34992)),
    (5, 6, False, 1, 2,  0, Q(34679, 5832)),
    (5, 6, True,  1, 3,  0, Q(28117, 34992)),
    (6, 8, False, 2, 2,  0, Q(2153, 324)),
]


def coordinates(s, q, r, high):
    left = max(0, 2*s-12)
    x = left + (s/2 - left)*q
    y = s-x
    z = s + (12-2*s)*r if high else y + (min(s, 12-s)-y)*r
    return x, y, z


def coefficients(fn):
    # Recover the coefficients for B_{i,3}(p) B_{j,3}(q) B_{k,3}(r)
    # from samples on {0,1/3,2/3,1}^3. Each univariate step is exact.
    data = {p: fn(*(Q(t, 3) for t in p)) for p in product(range(4), repeat=3)}
    for axis in range(3):
        for fixed in product(range(4), repeat=2):
            line = [fixed[:axis]+(t,)+fixed[axis:] for t in range(4)]
            a, b, c, d = (data[key] for key in line)
            data[line[1]] = (-5*a+18*b-9*c+2*d)/6
            data[line[2]] = (2*a-9*b+18*c-5*d)/6
    return data


def check_gap():
    total = 0
    for lo, hi, high, ns, nx, zeros, positive in BOXES:
        values = []
        for h, j in product(range(ns), range(nx)):
            def evaluate(p, q, r):
                s = lo+(hi-lo)*(h+p)/ns
                return gap(*coordinates(s, (j+q)/nx, r, high))
            data = coefficients(evaluate)
            for (i, _, k), value in data.items():
                origin = lo == h == i == 0 and (not high or k == 0)
                assert value == 0 if origin else value > 0
                values.append(value)
        assert values.count(0) == zeros
        assert min(v for v in values if v > 0) == positive
        total += len(values)
    assert total == 896
    print('14 boxes, 896 coefficients, 44 zeros confined to H = 0.')


def check_inequalities():
    # Regression checks only. The parameter inequalities are proved in the note.
    for a in range(1, 4000):
        L = (2*a+5)//5
        n = 2*a+1+L
        assert 5*n >= 12*a+6 and 5*(n-1) < 12*a+6
        assert 6*L >= n and 12*(n-a-2) <= 7*n and 12*a <= 5*n
        assert 5*L >= 2*a and L <= a
        assert L*(3*a-1-L) > a*(a-1)
        assert (n-2)*comb(n, 2) == 3*comb(n, 3)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    check_caps()
    check_gap()
    check_inequalities()
    print('All three difference classes, orders and integer bounds passed.')

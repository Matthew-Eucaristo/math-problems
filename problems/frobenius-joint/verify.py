"""Exact regression checks and a rational interval for any mixed moment."""
from collections import defaultdict
from fractions import Fraction as F
from math import gcd


def params(r, s):
    q = r+s
    return F((r-1)*(s-1), r*s), F(s-1, r*q), F(r-1, s*q), F(1, q)


def conditional(r, s, m, n):
    """Integrate D^m J^n exactly, one triangle of the unit square at a time."""
    d, a, b, t = params(r, s)
    value = F(0)
    for x, y in ((a, b), (b, a)):
        forms = ({(0, 0): d, (1, 0): x+t, (0, 1): y},
                 {(0, 0): d, (1, 0): x, (0, 1): y, (1, 1): t})
        poly = {(0, 0): F(1)}
        for form, exponent in zip(forms, (m, n)):
            for _ in range(exponent):
                out = defaultdict(F)
                for (i, j), c in poly.items():
                    for (u, v), z in form.items():
                        out[i+u, j+v] += c*z
                poly = out
        value += sum(c/((i+1)*(i+j+2)) for (i, j), c in poly.items())
    return value


def interval(m, n, cutoff):
    """Uncomputed rectangles have values between 0 and 1."""
    assert min(m, n) >= 0 and cutoff >= 2
    partial, covered = F(0), F(0)
    for q in range(2, cutoff+1):
        for r in range(1, q):
            s = q-r
            if gcd(r, s) == 1:
                prob = F(2, r*s*q*q)
                covered += prob
                partial += prob*conditional(r, s, m, n)
    return partial, partial + (1-covered)


def actual(a, b):
    bound = a*b-a-b
    semigroup = [True]+[False]*bound
    for gen in (a, b):
        for x in range(gen, bound+1):
            semigroup[x] |= semigroup[x-gen]
    gaps = [x for x, good in enumerate(semigroup) if not good]
    assert len(gaps)*2 == (a-1)*(b-1)
    for c in gaps:
        new = semigroup[:]
        for x in range(c, bound+1):
            new[x] |= new[x-c]
        f = max((x for x in gaps if not new[x]), default=-1)
        yield c, (F(bound-f, a*b), F(2*(len(gaps)-new.count(False)), a*b))


def predicted(a, b, c):
    i = (-c*pow(b, -1, a)) % a
    j = (c+b*i)//a
    left, right = F(i, a), F(j, b)
    low, r, high, s = 0, 1, 1, 1
    while True:
        p, q = low+high, r+s
        if F(p, q) < left:
            low, r = p, q
        elif F(p, q) > right:
            high, s = p, q
        else:
            break
    u, v = q*(r*left-low), q*(high-s*right)
    d, alpha, beta, t = params(r, s)
    base = d+alpha*u+beta*v
    return base+t*min(u, v), base+t*u*v


if __name__ == "__main__":
    count = same = 0
    for b in range(3, 33):
        for a in range(2, b):
            if gcd(a, b) != 1:
                continue
            for c, pair in actual(a, b):
                assert pair == predicted(a, b, c), (a, b, c, pair)
                assert 0 < pair[1] <= pair[0] < 1
                count += 1
                same += pair[0] == pair[1]
    print(count, "gaps checked,", same, "equal drops after normalization")
    assert conditional(1, 1, 2, 0) == F(1, 24)
    assert conditional(1, 1, 0, 2) == F(1, 36)
    for m, n in [(1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]:
        lo, hi = interval(m, n, 100)
        # Print rigorous endpoints by rounding outwards to six places.
        print(f"D^{m} J^{n} in [{lo*10**6//1 / 10**6:.6f}, "
              f"{-(-hi*10**6//1) / 10**6:.6f}]")

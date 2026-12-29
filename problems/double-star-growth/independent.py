"""Polynomial expansion in the ordinary power basis, no sampling or subdivision."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb

ZERO = (0, 0, 0)


class Poly(dict):
    @staticmethod
    def cast(n):
        return n if isinstance(n, Poly) else Poly({ZERO: Q(n)})

    def __add__(self, other):
        ans = Poly(self)
        for key, v in Poly.cast(other).items():
            ans[key] = ans.get(key, 0) + v
        return ans

    __radd__ = __add__

    def __mul__(self, other):
        ans = defaultdict(Q)
        for p, c in self.items():
            for q, d in Poly.cast(other).items():
                ans[tuple(i+j for i, j in zip(p, q))] += c*d
        return Poly(ans)

    __rmul__ = __mul__

    def __sub__(self, other):
        return self + (-1)*other

    def __rsub__(self, other):
        return (-1)*self + other


def charts():
    p, q, r = (Poly({e: Q(1)}) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1)))
    for base, length in ((0, 5), (5, 1), (6, 2)):
        s = base + length*p
        x = s*q*Q(1, 2)
        if base == 6:
            x += (2*s-12)*(1-q)
        y = s-x
        z = y + r*(x if base != 6 else 12-2*s+x)
        yield base, x, y, z, False
        if base < 6:
            yield base, x, y, s+(12-2*s)*r, True


def check_polynomial():
    count = 0
    for base, x, y, z, above in charts():
        # Bound 4C - (heavy cost) by charging each inter-class edge to
        # its cheaper endpoint, subtracting off the unmatched edges.
        H = x+y+z
        mismatches = (2*z if above else H)*Q(15, 16)
        surplus = z*(x+y-5) if base else 0
        lx, ly, lz = (279 + 16*H - 97*t for t in (x, y, z))
        upper = lx*x*(y+z) + ly*(y*z-mismatches-surplus) + lz*surplus
        poly = 81*(3*H + 4*mismatches) - upper
        assert all(max(m) <= 3 for m, c in poly.items() if c)
        # B(p/(1+p),q/(1+q),r/(1+r)) times the three tenth powers
        # of the denominators. These are positive multiples of the
        # degree-ten Bernstein coefficients, including on the boundary.
        a = poly
        for j in range(3):
            b = defaultdict(Q)
            for key, v in a.items():
                m = key[j]
                for i in range(m, 11):
                    b[key[:j]+(i,)+key[j+1:]] += v*comb(10-m, i-m)
            a = b
        for i, j, k in product(range(11), repeat=3):
            if not base and not i and (not above or not k):
                assert a[i, j, k] == 0
            else:
                assert a[i, j, k] > 0
            count += 1
    print(count, 'homogeneous coefficients checked on five unsplit regions.')


def check_example():
    # Build an actual blow-up and count available leaves directly.
    for t in range(1, 5):
        a = 7*t
        labels = list(range(16))*t + [0]
        classes = ['1248F', '357AB', '69CDE']
        vertices = set(range(len(labels)))
        for color, block in enumerate(classes):
            used = {int(char, 16) for char in block}

            def allows(x, y):
                v = labels[x] ^ labels[y]
                return (v not in used) if v else color != 0

            for x in vertices:
                for y in range(x):
                    if not allows(x, y):
                        continue
                    leaves = {v for v in vertices - {x, y} if allows(x, v) or allows(y, v)}
                    assert len(leaves) < 2*a
    print('The 17, 33, 49 and 65 vertex examples pass every center test.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    check_polynomial()
    check_example()

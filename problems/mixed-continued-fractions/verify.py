"""Finite checks for mixed restrictions. Python 3.10+, standard library only."""
from dataclasses import dataclass
from fractions import Fraction as F
from functools import cache, total_ordering
from itertools import product
from math import gcd


@total_ordering
class Quad:
    """(p + q sqrt(5)) / d, with exact sign by comparing squares."""

    def __init__(self, p, q=0, d=1):
        if isinstance(p, F):
            assert q == 0 and d == 1
            p, d = p.numerator, p.denominator
        assert d
        k = gcd(p, q, d) * (1 if d > 0 else -1)
        self.p, self.q, self.d = p//k, q//k, d//k

    def __add__(self, x):
        x = quad(x)
        return Quad(self.p*x.d+x.p*self.d, self.q*x.d+x.q*self.d, self.d*x.d)

    __radd__ = __add__

    def __neg__(self):
        return Quad(-self.p, -self.q, self.d)

    def __sub__(self, x):
        return self + (-x)

    def __rsub__(self, x):
        return x + (-self)

    def __mul__(self, x):
        x = quad(x)
        return Quad(self.p*x.p+5*self.q*x.q, self.p*x.q+self.q*x.p, self.d*x.d)

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = quad(x)
        return self * Quad(x.d*x.p, -x.d*x.q, x.p*x.p-5*x.q*x.q)

    def __rtruediv__(self, x):
        return quad(x) / self

    def __eq__(self, x):
        t = self - x
        return t.p == t.q == 0

    def __lt__(self, x):
        t = self - x
        if t.q < 0:
            return t.p <= 0 or t.p*t.p < 5*t.q*t.q
        return t.p < 0 and t.p*t.p > 5*t.q*t.q

    def approx(self):
        # Display only. Cancelation here does not affect the tests.
        return (self.p + self.q*5**0.5) / self.d


def quad(x):
    return x if isinstance(x, Quad) else Quad(x)


tau = Quad(-1, 1, 2)
alpha = 1 - tau


@dataclass(frozen=True)
class Node:
    digits: tuple = ()
    start: int = 1

    def left(self):
        return Node(self.digits, self.start+1)

    def right(self):
        return Node(self.digits+(self.start,), 1)

    @cache
    def matrix(self):
        # Multiply the individual one-digit continued fraction matrices.
        a, b, c, d = 1, 0, 0, 1
        for n in self.digits:
            for k in (n, 1):
                a, b, c, d = b, a+k*b, d, c+k*d
        assert a*d-b*c == 1
        return a, b, c, d

    def evaluate(self, z):
        a, b, c, d = self.matrix()
        return (a*z+b)/(c*z+d)

    @cache
    def triple(self):
        lo = self.evaluate(Quad(0))
        hi = self.evaluate(1/(self.start+tau))
        after_skip = self.evaluate(1/(self.start+1+tau))
        first = self.evaluate(Quad(1, 0, self.start+1))
        return lo, hi, first-after_skip


def affine(node, shift=0, scale=1):
    lo, hi, gap = node.triple()
    return shift+scale*lo, shift+scale*hi, scale*gap


def good(x, y):
    a, b, g = x
    c, d, h = y
    return a < d and c < b and g < d-c and h < b-a


def check_nodes():
    count = 0
    for length in range(4):
        for digits in product(range(1, 6), repeat=length):
            for n in (1, 2, 3, 7, 100, 10**9):
                node = Node(digits, n)
                _, p, q, d = node.matrix()
                h, s = F(q, d), F(1, d*d)
                b = n+1+h
                a, z, g = node.triple()
                l, u, gl = node.left().triple()
                v, r, gr = node.right().triple()
                assert a == l == F(p, d) and r == z
                assert u-l == s/(b+tau)
                assert v-u == g == s*tau/(b*(b+tau))
                assert r-v == s*alpha/(b*(b-alpha))
                assert u-l > 3*g and g/2 < r-v <= g
                assert 0 < gl < g and 0 < gr < g
                _, p2, q2, d2 = node.right().matrix()
                assert v == F(p2, d2) == F(p, d)+s/b
                assert F(1, d2*d2) == s/(b*b)
                assert F(q2, d2) == 1-1/b
                assert g == F(1, d2*d2)/(2+tau-F(q2, d2))
                count += 1
    print(count, 'continued fraction nodes checked by matrix multiplication')


def move(i, j, shift, scale):
    """Use the local lemma. Returns a finite illustration, no fairness claim."""
    a, b, g = x = affine(i)
    c, d, h = y = affine(j, shift, scale)
    assert good(x, y)
    if 2*h <= g:
        nxt = (i.right() if i.right().triple()[0] < d else i.left(), j)
    elif 2*g <= h:
        nxt = (i, j.right() if affine(j.right(), shift, scale)[0] < b else j.left())
    elif a >= c:
        nxt = (i.left(), j)
    else:
        nxt = (i, j.left())
    k, l = nxt
    assert good(affine(k), affine(l, shift, scale))
    return nxt


def sums(t, steps):
    # v in D intersects t + D_2, hence v-u=t.
    i, j = Node(), Node((), 2)
    assert -alpha < t < tau
    yield i, j
    for _ in range(steps):
        i, j = move(i, j, t, F(1))
        yield i, j


def common_origins():
    # Check both constructions at origin zero for many rational scales.
    ratios = {F(p, q) for p in range(2, 44) for q in range(1, p)}
    small = large = 0
    for rho in ratios:
        if rho < 2:
            small += 1
            for m in range(1000, 1000+rho.denominator):
                n = int(rho*m)
                left = Node((), m).right()
                if any(good(affine(left), affine(Node((), k).right(), 0, rho))
                       for k in (n, n+1, n+2)):
                    break
            else:
                raise AssertionError(rho)
        else:
            large += 1
            m = 1000
            n = int(rho*m)
            while n+1+tau <= rho*(m+tau):
                n += 1
            assert n+tau <= rho*(m+tau) < n+1+tau
            a = affine(Node((), m).right())
            b = affine(Node((), n), 0, rho)
            assert b[0] < a[0] < a[1] <= b[1] and good(a, b)
    print(small, 'close scale ratios and', large, 'wide ratios checked')


def examples():
    # Check the periodic witness by polynomial coefficients in descending order.
    a, b, c, d = Node((3, 3, 1)).matrix()
    fixed = (c, d-a, -b)
    assert fixed == (34, 44, -14)
    p, q, r, s = Node((1, 1)).matrix()
    u, v, w, z = Node((2, 3, 1)).matrix()
    def mul(x, y, i, j):
        return x*i, x*j+y*i, y*j
    cross = zip(mul(p, q, w, z), mul(u, v, r, s), mul(r, s, w, z))
    assert tuple(2*(4*(x-y)-den) for x, y, den in cross) == fixed
    # Shared origin in the reader example. Take the two descendants
    # together, with lower bound 7 on the shifted side.
    i, j = Node((1, 1)), Node((), 7)
    for _ in range(20):
        i, j = move(i, j, F(1, 2), F(1))
    assert i.digits and j.digits
    print('Periodic witness and common-origin jump checked')


def fixed_digit():
    # Finite algebra checks for the delicate negative-factor cases at r=2.
    # b' = 1/(n+c'), c = 1/(2+b').
    count = 0
    for n, k in product(range(1, 41), repeat=2):
        tail = F(1, 2+F(1, k+F(2, 5)))
        b = 1/(n+tail)
        c = 1/(2+b)
        assert 1/(1-2*c) == 1+2/b
        assert 1+1/(1-2*c) == 2+2*n+2*tail
        assert 3-2*c == 2+1/(1+2/b)
        assert F(2, 3) < 2*tail < 1
        count += 1
    print(count, 'negative-factor identity checks')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled')
    examples()
    check_nodes()
    shifts = {F(p, q) for q in range(1, 34) for p in range(-q, q+1)
              if -alpha < F(p, q) < tau}
    shifts = list(shifts) + [tau-1/F(10**18), -alpha+1/F(10**18)]
    for t in shifts:
        assert len(list(sums(t, 32))) == 33
    print(32*len(shifts), 'compatible single moves on', len(shifts), 'shifts')
    common_origins()
    fixed_digit()

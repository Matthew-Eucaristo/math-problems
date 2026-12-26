"""Exact finite certificates and checks for Q220. Run with Python 3.10+."""
from ast import literal_eval
from fractions import Fraction as F
from pathlib import Path
import sys


def cf(digits, tail=F(0)):
    for n in reversed(digits):
        tail = 1 / (n + tail)
    return tail


def prefix(triple):
    a, n, m = triple
    assert a >= 1 and ((n == m == 0) or (n >= 5 and m > 0))
    return (a,) if n == 0 else triple


def params(digits):
    u = cf(digits)
    q = u.denominator
    s = F(1, q*q)
    # Infer the shape from the two endpoint values, without using q_prev.
    h = s / (u - cf(digits, F(1))) - 1
    assert 0 <= h <= 1
    for z in (F(1, 7), F(2, 5)):
        assert cf(digits, z) == u - s*z/(1+h*z)
    return u, s, h


def greedy(r, first, second, t, turns=10):
    """Recompute the residual from both finite continued fractions at each turn."""
    maps = [first[1:], second[1:]]
    streams = [[], []]
    original = t
    for i in range(turns):
        j = i % 2
        s, h = maps[j]
        p, H = maps[1-j]
        assert s/t >= r+h
        if i >= 2:
            assert p/t >= H and H*(r+h) >= r
        n = int(s/t-h)
        assert n >= r + (i == 1)
        streams[j].extend([n, 1])
        d = n+1+h
        maps[j] = (s/d**2, 1-1/d)
        paid = F(0)
        for digits, (_, scale, shape) in zip(streams, [first, second]):
            z = cf(digits)
            paid += scale*z/(1+shape*z)
        assert original - paid == t - s/d
        assert 0 < original-paid <= t/2
        t = original-paid


def rows(name):
    src = Path(__file__).with_name('Cover.lean').read_text()
    return literal_eval('[' + src.split('def '+name+' : List Row := [')[1].split(']')[0] + ']')


def intervals(name):
    for triple, other, shift in rows(name):
        assert shift in (0, 1)
        a, b = prefix(triple), prefix(other)
        u, s, h = params(a)
        v, p, H = params(b)
        # Solve the two sufficient inequalities in Section 1.
        width = min(s/(5+h), max(p*(6+h)/(6+H), F(1, 3*u.denominator*v.denominator)))
        top = u+v-shift
        yield a, b, shift, top-width, top


def even_cover(show):
    for name, start, stop, count in [('bridge', F(1, 3), F(1, 2), 1),
                                     ('chain', F(2, 3), F(1), 32)]:
        points = list(intervals(name))
        assert len(points) == count
        x = start
        for i, (a, b, j, lo, hi) in enumerate(points, 1):
            assert lo <= x < hi
            if show:
                print(name, i, a, b, j, f'[{lo}, {hi})')
            first, second = params(a), params(b)
            _, s, h = first
            _, p, H = second
            for y in (lo, x, (lo+hi)/2):
                t = hi-y
                assert t <= s/(5+h) and min(t/(6+h), t*t/s) <= p/(6+H)
                greedy(5, first, second, t)
            x = hi
        assert x == stop
        # Independently partition at all endpoints and check the left-closed cells.
        cuts = sorted({start, stop} | {v for row in points for v in row[-2:] if start < v < stop})
        for left, right in zip(cuts, cuts[1:]):
            assert any(lo <= left < right <= hi for *_, lo, hi in points)
        print(name, count, 'intervals cover', start, 'up to', stop, '(excluded)')
    for a in (1, 2):
        for b in range(3*a, 3*a+100):
            greedy(5, params((a,)), params((b,)), F(1, b*(b+1)))
        for n in range(1, 9):
            # Exact finite truncations with matching terminal parity.
            u = cf([5, 5*a*a]*n)
            delta = cf([a+5*a*a] + [5, 5*a*a]*(n-1) + [5])
            assert delta + 1/(a+u) == F(1, a)


def mixed_cover(show):
    L, U = F(7912, 10000), F(7913, 10000)
    assert L*L+3*L < 3 < U*U+3*U and 5*(1-U) > 1
    data = [((4,), 8, 235, 363), ((3,), 5, 307, 506), ((2,), 3, 442, 763),
            ((1, 3, 5), 40, 762, 786), ((1, 3, 3), 26, 768, 806), ((1,), 3, 792, 1263)]
    end = None
    for digits, n, low, high in data:
        assert n >= 3 and all(v >= 3 for v in digits[1::2])
        v, s, h = params(digits)
        # Enclose the true maximum by an interior rational and use actual CF values.
        small = F(1)/(3+U)
        w = v-cf(digits, small)
        z = F(1)/(n+U)
        assert v-w < F(low, 1000) < F(high, 1000) < v+z
        assert cf((n, 1)) - cf((n+1, 1), small) < w
        assert cf(digits+(4, 1), small) - cf(digits+(3, 1)) < z
        assert w == s/(3+U+h)
        if end is not None:
            assert low < end < high
        end = high
        if show:
            print(digits, n, f'({low}/1000, {high}/1000)')
    assert end > data[0][2]+1000
    print('Six mixed open intervals cover more than one unit')


def signs_and_holes():
    for p in range(1, 13):
        for q in range(1, 13):
            x = F(p, q)
            for r in (1, 2, 3, 5, 1000):
                a = r+1
                v = cf([p*a, q*a]*4)
                u = cf([q*a, p*a]*4)
                assert x*v == u
                assert 1-u == cf([1, q*a-1, p*a]+[q*a, p*a]*3)
                k, ell = p*a, q*a
                assert (-k+u)/(ell-v) == -x
                assert 1/(ell-v) == cf([ell-1, 1, p*a-1, q*a]+[p*a, q*a]*3)
            if x.denominator == 1:
                greedy(1, (0, x, F(0)), (0, F(1), F(0)), F(1))
            else:
                greedy(2, (0, F(1), F(0)), (0, x, F(0)), F(1, x.denominator))
    # Last bin accounts for the whole unbounded tail of first digits.
    def bins(r, end):
        return [(F(r, n*r+1), F(1, n)) for n in range(1, end)] + [(F(0), F(1, end))]
    for a, b in bins(6, 5):
        for c, d in bins(6, 5):
            assert all(not (a+c < x < b+d) for x in (F(7, 10), F(17, 10)))
    for a, b in bins(4, 2):
        assert all(not (a < x < b+F(1, 4)) for x in (F(3, 4), F(7, 4)))
    print('720 finite rational product tests and both lower-bound gaps passed')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep Python assertions enabled')
    verbose = '--show' in sys.argv
    even_cover(verbose)
    mixed_cover(verbose)
    signs_and_holes()

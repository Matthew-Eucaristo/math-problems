"""Certified finite windows of a rotation coding by integer square roots."""
from math import isqrt

D = 10**15
HALF = D//2


def phase(i, start=D//4):
    # floor(D * {start/D + i*(sqrt(2)-1)}), including negative i.
    p = isqrt(2*(D*i)**2)
    if i < 0:
        p = -p-1
    return (p + start) % D


def word(m, r, start=D//4):
    return ''.join('1' if phase(m+i, start) < HALF else '0' for i in range(-r, r+1))


def margin(i, start):
    t = phase(i, start) % HALF
    return min(t, HALF-t-1)  # lower bound in units of 1/D


def example(r):
    w = word(0, r)
    safe = min(margin(i, D//4) for i in range(-r, r+1))
    edge = min(margin(i, 0) for i in range(-r, r+1) if i)
    assert min(safe, edge) > 1
    plus = minus = home = None
    for n in range(1, 50000):
        t = phase(n)
        if t < edge and not plus:
            plus = n
        if D-t < edge and not minus:
            minus = n
        if min(phase(n, 0)+1, D-phase(n, 0)) < safe and not home:
            home = n
        if plus and minus and home:
            break
    assert plus and minus and home
    assert word(home, r) == word(-home, r) == w
    right = word(plus, r)
    left = word(minus, r)
    assert right == word(0, r, 0)
    assert left == right[:r]+'0'+right[r+1:] and right[r] == '1'
    return dict(r=r, w=w, plus=plus, minus=minus, home=home, right=right,
                left=left, safe=safe, edge=edge)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    for r in range(1, 101):
        row = example(r)
        if r in (3, 7, 11):
            print(row)
    for m in range(1, 2001):
        assert word(m, 0, 0) != word(-m, 0, 0)
    print('Checked 100 pairs of boundary windows and 2,000 opposite-time pairs.')

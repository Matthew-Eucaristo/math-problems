"""Rational interval cross-check of the twelve initial scales and the limiting tail.
Each root is bounded by squaring rational endpoints against its defining equation.
Use all cut assignments on both sides by minimizing over each pair node.
"""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt


def root(t):
    # X=(128-w,64+w,32,16,8,4,2,2-t).
    # The total changes relative to t=1 by (1-t^2)/3.
    # Thus 128w-2w^2 = (2-t)^2-1-(1-t^2)/3.
    c = (2-t)**2-1-(1-t*t)/3
    rad = 1024-c/2
    scale = 10**16
    hi = 32-F(isqrt(int(rad*scale**2)), scale)
    lo = hi-F(1, scale)
    assert 128*lo-2*lo**2 <= c <= 128*hi-2*hi**2
    return lo, hi


def prove(l, r):
    # w is decreasing in t
    eps = F(1, 10**7)
    wl, wh = root(r)[0], root(l)[1]
    bl, bh = 2*root(r/2)[0]-wh, 2*root(l/2)[1]-wl
    a = [x-eps for x in (128-wh, 64+wl, 32, 16, 8, 4, 2, 2-r)]
    b = [x-3*eps for x in (128-bh, 64+bl, 32, 16, 8, 4, 2, 2)]
    B = [x+3*eps for x in (128-bl, 64+bh, 32, 16, 8, 4, 2, 2)]
    assert all(x > 0 for x in a+b)
    for mask in range(1, 255):
        left = {i for i in range(8) if (mask >> i) & 1}
        edge = sum(a[i]*b[i] for i in left)
        for i, j in combinations(range(8), 2):
            possible = (a[i]*b[j] if i not in left else 0)+(a[j]*b[i] if j not in left else 0)
            edge -= max(0, B[i]*B[j]-possible)
        assert edge > F(99, 100)


for h in range(12):
    prove(F(1, 2**h), F(1, 2**h))
prove(F(0), F(1, 4096))
print("13 boxes and 3302 cuts pass the rational independent check.")

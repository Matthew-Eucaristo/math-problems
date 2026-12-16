"""Exact tools for periodic integer continued fractions (PICF) of sqrt(m).

Conventions follow arXiv:2612.09467:  M(c) = [[c,1],[1,0]],
[b; overline(a_1..a_l)] is of (1,l)-type and non-degenerate iff a_1...a_l != 0.

A triple (m, b, a) is *certified* (see `check_certificate`) when, with A = M(a_1)...M(a_l),
    M(b) A = E M(b),   E = [[u, m v],[v, u]],   u v > 0,
which (Brock-Elkies-Jordan, Prop. 2.1/2.2 of the paper) means that [b; overline(a)] converges to +sqrt(m).
"""
from fractions import Fraction
from functools import lru_cache
import math, sys

sys.setrecursionlimit(1000000)

def mul(X, Y):
    return ((X[0][0]*Y[0][0]+X[0][1]*Y[1][0], X[0][0]*Y[0][1]+X[0][1]*Y[1][1]),
            (X[1][0]*Y[0][0]+X[1][1]*Y[1][0], X[1][0]*Y[0][1]+X[1][1]*Y[1][1]))

def M(c):
    return ((c, 1), (1, 0))

I2 = ((1, 0), (0, 1))

def word(cs):
    X = I2
    for c in cs:
        X = mul(X, M(c))
    return X

def is_square(n):
    return n >= 0 and math.isqrt(n)**2 == n

def check_certificate(m, b, a):
    """Return (u, v) if [b; overline(a)] is certified to converge to +sqrt(m); raise otherwise.
    Exact integer arithmetic only."""
    if m < 2 or is_square(m):
        raise ValueError("m must be a positive non-square integer")
    if len(a) == 0:
        raise ValueError("empty period")
    A = word(a)
    # E = M(b) A M(b)^{-1},  M(b)^{-1} = [[0,1],[1,-b]]
    E = mul(mul(M(b), A), ((0, 1), (1, -b)))
    (e11, e12), (e21, e22) = E
    u, v = e11, e21
    if e11 != e22 or e12 != m*e21:
        raise ValueError("not on the PCF variety V(sqrt m)_(1,l)")
    if v == 0:
        raise ValueError("v = 0: divergent")
    if u*u - m*v*v != (-1)**len(a):
        raise AssertionError("determinant mismatch (cannot happen)")
    if u*v <= 0:
        raise ValueError("value is -sqrt(m), not +sqrt(m)")
    # BEJ condition (ii) for every rotation of the period (automatic, re-checked here)
    l = len(a)
    for j in range(l):
        R = word(a[j:] + a[:j])
        if R[1][0] == 0 and abs(R[1][1]) > 1:
            raise ValueError("BEJ condition (ii) fails")
    return u, v

def nondegenerate(a):
    return all(x != 0 for x in a)

def numeric_value(b, a, periods=40):
    """Exact rational convergent after `periods` periods (independent sanity check of convergence)."""
    X = mul(M(b), I2)
    A = word(a)
    for _ in range(periods):
        X = mul(X, A)
    return Fraction(X[0][0], X[1][0]) if X[1][0] != 0 else None

# ---------------------------------------------------------------- Pell and Farey graph

def pell_solutions(m, kmax):
    """(u, v, norm) for (u + v sqrt m) = eps^k, k = 1..kmax, eps the fundamental unit of Z[sqrt m] (u,v>0)."""
    a0 = math.isqrt(m)
    P, Q, a = 0, 1, a0
    h0, h1, k0, k1 = 1, a0, 0, 1
    while h1*h1 - m*k1*k1 not in (1, -1):
        P = a*Q - P; Q = (m - P*P)//Q; a = (a0 + P)//Q
        h0, h1 = h1, a*h1 + h0
        k0, k1 = k1, a*k1 + k0
    u, v = h1, k1
    x, y = u, v
    for _ in range(kmax):
        yield x, y, x*x - m*y*y
        x, y = x*u + m*y*v, x*v + y*u

def parents(p, q):
    """The two Farey neighbours of p/q (q >= 2) with smaller denominator."""
    s = pow(p, -1, q)
    r = (p*s - 1)//q
    return (r, s), (p - r, q - s)

@lru_cache(maxsize=None)
def farey_dist(p, q):
    """Distance from infinity = 1/0 to p/q (q >= 0, gcd 1) in the Farey graph."""
    if q == 0:
        return 0
    if q == 1:
        return 1
    x, y = parents(p, q)
    return 1 + min(farey_dist(*x), farey_dist(*y))

def geodesic(p, q):
    """A shortest path infinity = x_0, x_1, ..., x_r = p/q as a list of (num, den)."""
    path = [(p, q)]
    while path[-1][1] != 0:
        p, q = path[-1]
        if q == 1:
            path.append((1, 0))
        else:
            x, y = parents(p, q)
            path.append(x if farey_dist(*x) <= farey_dist(*y) else y)
    return path[::-1]

def path_to_cf(path):
    """Partial quotients c_0..c_{n-1} with M(c_0..c_{k-1}) infinity = x_k (Lemma 2.4 of the paper)."""
    cs = []
    X = I2  # M(c_0..c_{k-1})
    for (p, q) in path[1:]:
        # c = X^{-1} (p/q), must be an integer
        det = X[0][0]*X[1][1] - X[0][1]*X[1][0]
        num = X[1][1]*p - X[0][1]*q
        den = -X[1][0]*p + X[0][0]*q
        assert det in (1, -1) and den in (1, -1), "not a Farey path"
        c = num*den  # num/den with den = +-1
        cs.append(c)
        X = mul(X, M(c))
    return cs

def expansion_from_cf(m, u, v, cs):
    """Lemma 2.5 of the paper: from u/v = [c_0..c_{l-1}], u^2 - m v^2 = (-1)^l, build (b, a_1..a_l)."""
    l = len(cs)
    assert u*u - m*v*v == (-1)**l
    b = cs[0]
    C = word(cs[1:])
    gamma = C[0][1]
    for s in (1, -1):
        if (s*u - gamma) % v == 0 or True:
            num = s*u - gamma
            den = s*v
            if num % den == 0:
                a = cs[1:] + [b + num//den]
                try:
                    check_certificate(m, b, a)
                    return b, a
                except ValueError:
                    pass
    raise AssertionError("Lemma 2.5 construction failed")

def min_period_same_parity(m, l, kmax=12):
    """Smallest r <= l with r = l (mod 2) and a Pell solution of norm (-1)^l at Farey distance <= r,
    together with that solution.  Returns None if m is not in M_{1,l} (within the first kmax unit powers)."""
    best = None
    for (u, v, n) in pell_solutions(m, kmax):
        if n != (-1)**l:
            continue
        d = farey_dist(u, v)
        if d > l:
            continue
        r = d if (d - l) % 2 == 0 else d + 1
        if best is None or r < best[0]:
            best = (r, u, v, d)
    return best

# ---------------------------------------------------------------- the two moves of the proof

def lengthen_by_two(a):
    """Lemma B: a non-degenerate period a (length n) -> non-degenerate period of length n+2 with the same
    product matrix up to sign.  Pure rewriting, no search."""
    assert nondegenerate(a)
    if len(a) == 1:
        return a*3
    x, y, rest = a[0], a[1], a[2:]
    if x != 1 and y != -2:
        new = [x - 1, 2, -1, y + 2]
    elif x != -1 and y != 2:
        new = [x + 1, -2, 1, y - 2]
    elif (x, y) == (1, 2):
        new = [3, -1, 2, 1]
    else:
        assert (x, y) == (-1, -2)
        new = [-3, 1, -2, -1]
    out = new + rest
    assert nondegenerate(out)
    return out

def remove_zero(b, a):
    """Lemma A (constructive part): a period with a zero at position i < l is shortened by 2."""
    l = len(a)
    i = a.index(0)
    assert l >= 3 and i < l - 1
    if i == 0:
        return b + a[1], a[2:-1] + [a[-1] + a[1]]
    return b, a[:i-1] + [a[i-1] + a[i+1]] + a[i+2:]

def construct(m, l, kmax=12):
    """Non-degenerate (1,l)-type expansion of sqrt(m), following the proof; None if m is not in M_{1,l}."""
    best = min_period_same_parity(m, l, kmax)
    if best is None:
        return None
    r, u, v, d = best
    path = geodesic(u, v)
    cs = path_to_cf(path)
    if d < r:               # lengthen the finite expansion by one (parity fix), as in the paper
        cs = cs[:-1] + [cs[-1] - 1, 1]
    b, a = expansion_from_cf(m, u, v, cs)
    # r need not be the global minimum over all unit powers examined only up to kmax, and the geodesic
    # may have been lengthened; remove zeros while possible, falling back to a shorter period.
    guard = 0
    while not nondegenerate(a):
        guard += 1
        assert guard < 1000
        if a[-1] == 0 and 0 not in a[:-1]:
            # (2, l-2)-type; Theorem 1 of the paper guarantees a (1, l-2)-type expansion: recompute it.
            sub = construct(m, len(a) - 2, kmax)
            assert sub is not None, "Theorem 1 of the paper would be violated"
            b, a = sub
            break
        b, a = remove_zero(b, a)
        check_certificate(m, b, a)
    while len(a) < l:
        a = lengthen_by_two(a)
    assert len(a) == l
    check_certificate(m, b, a)
    assert nondegenerate(a)
    return b, a

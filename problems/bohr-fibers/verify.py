"""Finite analogues of the fiber argument and exact skew-shift computations."""
from math import gcd, isqrt, lcm


def finite_fibers():
    count = 0
    for m in range(1, 31):
        for q in range(1, 31):
            # Clock t mod m, orbit position y mod q.
            F = {(i % m, i % q) for i in range(lcm(m, q))}
            section = {y for t, y in F if t == 0}
            L = {t for t, y in F if y == 0}
            assert L == set(range(0, m, gcd(m, q)))
            assert (section == {0}) == (m % q == 0)
            for shift in range(m):
                assert ({((t+shift) % m, y) for t, y in F} == F) == (shift in L)
            for t, y in F:
                assert t % gcd(m, q) == y % gcd(m, q)
                if section == {0}:
                    assert (t in L) == (y == 0)
            count += 1
    print(count, 'pairs of finite cyclic clocks and orbits passed.')


def triangular(n):
    return n*(n-1)//2


def displacement():
    # Coefficients of the irrational angle, for positive and negative time.
    for n in range(-128, 129):
        for m in range(-128, 129):
            assert triangular(n+m)-triangular(n)-triangular(m) == n*m
    # q = denominator of a Pell convergent. q alpha is close to zero,
    # while q*q alpha is bounded away from zero modulo one.
    p, q = 3, 2
    scale = 10**30
    for iteration in range(30):
        assert abs(p*p-2*q*q) == 1
        u = isqrt(2*(q*scale)**2)
        v = isqrt(2*(q*q*scale)**2)
        assert abs(u-p*scale)+1 < scale//q
        assert scale//3 < v % scale < 2*scale//3 - 1
        p, q = p+2*q, p+q
    print('66,049 difference identities and 30 certified rotation examples passed.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    finite_fibers()
    displacement()

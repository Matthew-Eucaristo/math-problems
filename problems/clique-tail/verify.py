"""Exact integer sums by size. Rigorous small cases and numerical threshold tests."""
from fractions import Fraction as Q
from math import comb, exp, floor, log, log1p


def location(n, p):
    L = -log(p)
    K = log(n)/L
    low, high = 0., max(K, 1.)
    for _ in range(90):
        z = (low+high)/2
        if log(z)+L*(z+.5) < log(K):
            low = z
        else:
            high = z
    z = (low+high)/2
    return K-log(z)/L, K, z, L


def threshold(K, L, p):
    if K < max(3., 2/L) or log(K) < 1.5*L:
        return False
    err = log(K)/(L*K)
    return err <= .5 and 2*err+4*K*K*exp(-L*K)/p <= L/2


def log_bounds(x):
    # Reduce to [1,2], then sum the atanh series with a geometric remainder.
    assert x >= 1
    def unit(u):
        t = (u-1)/(u+1)
        main = 2*sum(t**j/j for j in range(1, 40, 2))
        return main, main+2*t**41/(41*(1-t*t))
    whole = 0
    while x > 2:
        x /= 2
        whole += 1
    d = 10**14
    return tuple(Q((v+whole*w)*d//1+i, d) for i,(v,w) in
                 enumerate(zip(unit(x), unit(Q(2)))))


def certify_pair(n, p, h):
    L, U = log_bounds(1/p)
    A, B = log_bounds(Q(n))
    low, high = A/U, B/L
    beta_low = log_bounds(low)[0]/U
    beta_high = log_bounds(high)[1]/L
    assert n*p**h+low-h+Q(1,2)-beta_high > 0
    assert n*p**(h+1)+high-h-1+Q(1,2)-beta_low < 0


def check(n, p):
    c, K, z, L = location(n, p)
    h = floor(c)
    assert 1 <= h < n and 1e-8 < c-h < 1-1e-8
    certify_pair(n, p, h)
    a, b = p.numerator, p.denominator
    # Clear the denominator b**comb(n,2).  Edges between outside vertices are free.
    def weight(k):
        return (comb(n, k)*a**comb(k, 2)
                *(b**k-a**k)**(n-k)*b**comb(n-k, 2))

    w = [weight(k) for k in range(n+1)]
    assert all(b*w[k+1]*w[k-1] < a*w[k]**2 for k in range(1, n))
    left = Q(w[h-1], w[h])
    right = Q(w[h+2], w[h+1]) if h+1 < n else Q(0)
    outside = sum(w)-w[h]-w[h+1]
    share = Q(outside, sum(w))
    if n == 64:
        # Round the measured fraction for the guide. Also verify the actual mode at p=.9.
        pair, percent = {Q(1,10): (2,48), Q(1,2): (5,1663), Q(9,10): (16,7372)}[p]
        assert h == pair and round(10000*share) == percent
        if p == Q(9,10):
            assert w[18] == max(w) and w.count(w[18]) == 1
    if threshold(K, L, p):
        assert float(max(left, right)) <= exp(-(L-1+float(p))*z)
    if max(left, right) >= 1:
        print(n, p, (h,h+1), 'inconclusive, mode', w.index(max(w)), 'outside %.6f' % float(share))
        return
    assert all(h <= k <= h+1 for k in range(n+1) if w[k] == max(w))
    bound = w[h]*left/(1-p*left)+w[h+1]*right/(1-p*right)
    assert outside <= bound
    loss = bound/(bound+w[h]+w[h+1])
    assert share <= loss <= max(left, right)
    if n == 64:
        assert -(-10000*loss//1) == (49 if p == Q(1,10) else 1754)
    print(n, p, (h,h+1), 'outside %.6f, ceiling %.6f' % (float(share), float(loss)))


def test_threshold(p):
    # Only the two outward ratios are needed at very large n.
    L = -log(p)
    k = 4
    while not threshold(k, L, p):
        k *= 2
    for j in range(40):
        n = 1 << (1+j+int(k*L/log(2)))
        c, K, z, L = location(n, p)
        assert threshold(K, L, p)
        # Evaluate the logarithm of the exact ratio, without huge powers.
        def log_ratio(i):
            u = log(n)-i*L
            x = exp(u-log(n))
            v = (1-p)*x/(1-x)
            return (u-log(i+1)+log1p(-i/n)-log1p(-x)
                    +(1-(i+1)/n)*exp(u)*(1-p)/(1-x)*(log1p(v)/v if v else 1.))
        h = floor(c)
        assert max(-log_ratio(h-1), log_ratio(h+1)) <= -(L-1+p)*z
    print('threshold tested at 40 sizes for', p, 'from K =', k)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    for p in (Q(1,10), Q(1,2), Q(9,10)):
        for n in (32, 64, 128, 256):
            check(n, p)
        test_threshold(float(p))

"""Numerical checks of the uniform expansion and transition. Natural logarithms."""
from math import comb, prod, factorial, log, log1p, exp, pi


def P(x, j):
    return prod(x-i for i in range(j))/factorial(j)


def logsum(scores):
    high = max(scores)
    return high+log(sum(exp(x-high) for x in scores))


def term(k, n, r, L):
    # log of the exact expectation at size k, computed with small k or moderate n
    weight = log(comb(n, k))
    zlog = -L*comb(k, r-1)
    if n == k:
        loss = 0
    elif zlog < -35:
        # Evaluate log(1-b) via b. Avoid underflow for the crossover examples.
        b = exp(zlog)
        loss = -exp(log(n-k)+zlog)*(1+b/2)
    else:
        loss = (n-k)*log1p(-exp(zlog))
    return weight-L*comb(k, r)+loss


def approximate(n, r, L):
    N = log(n)
    lo, hi = r-2, float(r)
    while L*P(hi, r-1) < N:
        hi *= 2
    for _ in range(80):
        mid = (lo+hi)/2
        if L*P(mid, r-1) <= N:
            lo = mid
        else:
            hi = mid
    K = (lo+hi)/2
    a = int(K)
    H = (r-1)/r*N*(K+1)-K*log(K)+K-log(2*pi*K)/2
    scores = []
    for k in range(a, a+3):
        d = k-K
        scores.append(d*(N-log(K))-L*(P(k,r)-P(K,r))
                      -exp(-L*(P(k,r-1)-P(K,r-1)))-(d*(d+1)/2+1/12)/K)
    return H+logsum(scores), K


def crossover(a, u):
    w = log(a)
    for _ in range(10):
        w -= (w+log(w)-log(a))/(1+1/w)
    # p=1/2, r=3. Round to a genuine integer without a floating-point overflow.
    x, y = (w*exp(u/(1+w))).as_integer_ratio()
    n = ((x << comb(a,2))+y//2)//y
    ratio = term(a+1, n, 3, log(2))-term(a, n, 3, log(2))
    return 1/(1+exp(-ratio))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    for r in [3, 4, 5]:
        for n in [128, 512, 2048]:
            L = log(2)
            exact = logsum([term(k, n, r, L) for k in range(r-1, n+1)])
            estimate, K = approximate(n, r, L)
            print(r, n, K, 'error', estimate-exact)
            # Check decomposition, independent of the finite-n asymptotic error.
            a = int(K)
            assert L*comb(a,r-1) <= log(n) < L*comb(a+1,r-1)
            window = [term(k,n,r,L) for k in range(a,a+3)]
            right = logsum([term(k,n,r,L) for k in range(a+3,n+1)])
            assert logsum(window) <= exact+1e-10
            log_u = log(comb(n,a+1))-L*comb(a+1,r)
            assert right <= log_u-log((a+2)*(a+3))-log1p(-1/(a+4))
            if n == 2048:
                assert abs(estimate-exact) < .01
    for u in [-2, 0, 2]:
        vals = [crossover(a, u) for a in (16, 48, 128)]
        print('scaled shift', u, 'fractions', vals)
        assert abs(vals[-1]-1/(1+exp(-u))) < 0.1

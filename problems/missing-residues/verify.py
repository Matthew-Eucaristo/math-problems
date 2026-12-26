"""Compare residue counts by direct enumeration and the short divisor formula."""
from collections import Counter
from functools import cache

N = 18


@cache
def parts(n, cap):
    if n == 0:
        return ((),)
    return tuple((x,) + p for x in range(1, min(n, cap)+1)
                 for p in parts(n-x, x))


def multiply(a, b, h):
    out = Counter()
    for (i, r), x in a.items():
        for (j, s), y in b.items():
            if i+j <= N:
                out[i+j, (r+s) % h] += x*y
    return out


def check(h):
    base, D, E = Counter(), Counter(), Counter()
    for n in range(N+1):
        for p in parts(n, n):
            sizes = len(set(p))
            base[n, (max(p, default=0)-sizes) % h] += 2**sizes
        for x in range(1, n+1):
            if n % x == 0:
                D[n, (x-1) % h] += 1
            for y in range(1, x):
                for count in range(1, (n-1)//x+1):
                    if (n-count*x) % y == 0:
                        E[n, (x-2) % h] += 1
    C = multiply(D, D, h)
    actual = Counter({(0, 0): 1})
    trials = 0
    for k in range(1, 33):
        actual = multiply(actual, base, h)
        step = 2*(k & -k)
        for n in range(1, N+1):
            for j in range(h):
                fourth = sum(D[n//4, i] for i in range(h)
                             if 4*i % h == j) if n % 4 == 0 and k % 4 == 0 else 0
                doubled = sum(D[n//2, i] for i in range(h)
                              if 2*i % h == j) if n % 2 == 0 and k % 2 == 0 else 0
                predicted = (2*k*D[n, j] + 4*k*E[n, j] +
                             2*k*(k-1)*C[n, j] + 4*k*fourth)
                val = actual[n, j]
                assert (val-predicted) % (4*step) == 0, (k, n, h, j)
                assert val % (2*step) == step*((D[n, j]+doubled) % 2)
                trials += 1
    return trials


if __name__ == '__main__':
    print(sum(check(h) for h in range(3, 11)), 'residue counts matched both congruences')

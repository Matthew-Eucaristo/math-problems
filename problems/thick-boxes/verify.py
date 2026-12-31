"""Exact first moments after multiplying by 2**(number of cells)."""
from fractions import Fraction as Q
from itertools import product
from math import comb, prod


def weight(shape, sides):
    volume = prod(sides)
    free = prod(shape)-volume
    count = 1
    for n, x in zip(shape, sides):
        line = volume//x
        free -= (n-x)*line
        count *= comb(n, x)*((1 << line)-1)**(n-x)
    return count << free


def candidates(h, gamma):
    # All logarithms and the score cutoff are divided by ln 2.
    assert list(h) == sorted(h, reverse=True)
    d = len(h)
    bound = 2*d*max(Q(h[0]*h[1], gamma**(d-2)), h[0]*gamma, gamma**d)
    for i in range(d):
        others = [j for j in range(d) if i != j]
        ranges = [range(gamma, min(2**h[j], bound//h[j])+1) for j in others]
        for parts in product(*ranges):
            t = max(h[j]*k for j, k in zip(others, parts))
            a = max(gamma, (t+h[i]-1)//h[i])
            high_mode = ((1 << h[i])+1) >> prod(parts)
            m = max(a, high_mode)
            for x in (m, m+1):
                if x <= 2**h[i]:
                    yield parts[:i]+(x,)+parts[i:]


def check(h, gamma):
    shape = tuple(2**j for j in h)
    all_sizes = product(*(range(gamma, n+1) for n in shape))
    values = {x: weight(shape, x) for x in all_sizes}
    best = max(values.values())
    modes = {x for x in values if values[x] == best}
    short = set(candidates(h, gamma))
    assert modes <= short <= set(values), (h, gamma, modes-short)
    print(shape, gamma, 'sizes', len(values), 'candidates', len(short), 'modes', sorted(modes))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    for h in [(3, 3, 3), (4, 3, 3), (5, 4, 3), (6, 3, 2), (3, 3, 2, 2)]:
        for gamma in [2, 3, 4]:
            check(h, gamma)

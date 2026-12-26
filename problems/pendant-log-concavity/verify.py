"""Exact finite checks via independent-set enumeration and integer coefficients."""
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import comb


def is_lc(seq):
    return all(b*b >= a*c for a, b, c in zip(seq, seq[1:], seq[2:]))


@cache
def real_rooted(p):
    """Sturm variations count distinct real roots, even with multiplicities."""
    q = [Fraction(x) for x in p]
    sturm = [q, [i*q[i] for i in range(1, len(q))]]
    while True:
        rem = sturm[-2].copy()
        den = sturm[-1]
        while len(rem) >= len(den):
            factor = rem[-1] / den[-1]
            j = len(rem) - len(den)
            for i, x in enumerate(den):
                rem[i+j] -= x * factor
            while rem and rem[-1] == 0:
                rem.pop()
        if not rem:
            break
        sturm.append([-x for x in rem])

    def changes(sign):
        signs = [r[-1] * sign**(len(r)-1) > 0 for r in sturm]
        return sum(x != y for x, y in zip(signs, signs[1:]))

    distinct = len(q) - len(sturm[-1])
    return changes(-1) - changes(1) == distinct


def independence_profiles(n):
    edges = [(1 << a) | (1 << b) for a, b in combinations(range(n), 2)]
    for graph in range(1 << len(edges)):
        present = [uv for i, uv in enumerate(edges) if graph >> i & 1]
        counts = [0] * (n+1)
        for s in range(1 << n):
            if not any((s & uv) == uv for uv in present):
                counts[s.bit_count()] += 1
        while counts[-1] == 0:
            counts.pop()
        yield tuple(counts)


def extend(counts, n, a, b):
    result = [0] * (b*n+1)
    for s, count in enumerate(counts):
        available = b*(n-s)
        for j in range(available+1):
            result[j+s] += count * comb(available, j) * a**j
    return result


def check():
    tested = 0
    for n in range(1, 6):
        for counts in independence_profiles(n):
            if real_rooted(counts):
                for a in (1, 2, 5):
                    for b in (3, 4, 6, 9):
                        assert is_lc(extend(counts, n, a, b))
                        tested += 1
    assert not is_lc([1, 3+7, 3, 1])  # an unpadded factor may fail
    for n in (7, 15, 40):
        for b in (3, 5, 9):
            assert is_lc(extend((1, n), n, 1, b))  # K_n
    factors = 0
    for b in range(3, 13):
        for numerator in range(17, 201, 3):
            r = b*numerator//16
            # Four times the coefficients for c = numerator/4.
            seq = [4*comb(b+r, j) + (numerator*comb(r, j-1) if j else 0)
                   for j in range(b+r+1)]
            assert is_lc(seq)
            factors += 1
    print(f'{tested} graph extensions, 9 large cliques and {factors} padded factors checked')


if __name__ == '__main__':
    check()

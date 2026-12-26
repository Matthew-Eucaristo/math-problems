"""A boundary-only family for which the hypotheses can be checked explicitly."""
from itertools import permutations
from fractions import Fraction


def rank(triple):
    return tuple(sorted(triple).index(x)+1 for x in triple)


def census(n):
    # Forbid each 4-pattern whose first triple is increasing.
    total = no_end = weighted = hits = 0
    for p in permutations(range(n)):
        if any(p[i] < p[i+1] < p[i+2] for i in range(n-3)):
            continue
        total += 1
        # Delete all 4-patterns whose last triple is increasing.
        count = sum(rank(p[i+1:i+4]) == (1,2,3) for i in range(n-3))
        assert count <= 1
        no_end += count == 0
        weighted += Fraction(1, 2**count)
        hits += count
    assert hits == total - no_end
    return total, no_end, weighted


if __name__ == "__main__":
    from math import factorial
    values = {}
    for n in range(1, 9):
        a, b, c = census(n)
        if n >= 5:
            assert a == n * values[n-1][1]
        values[n] = a, b, c
        for i in range(1, n):
            for h in range(3):
                x, y = values[i][h], values[n-i][h]
                assert values[n][h]*factorial(i)*factorial(n-i) <= x*y*factorial(n)
        print(n, a, b, c)

"""Reproduce the short searches in the Words & orders question list."""
from collections import Counter
from itertools import combinations, permutations, product
from fractions import Fraction


def rich(word):
    pal = {word[i:j] for j in range(1, len(word)+1) for i in range(j)
           if word[i:j] == word[i:j][::-1]}
    return len(pal) == len(word)


def avoids_132546(p):
    return not any(a < c < b < e < d < f
                   for a, b, c, d, e, f in combinations(p, 6))


def skew_indecomposable(p):
    return all(min(p[:j]) < max(p[j:]) for j in range(1, len(p)))


def class10(n):
    counts = Counter()
    for p in permutations(range(n)):
        if all(b < a < c or c < a < b or c < b < a
               for a, b, c in zip(p, p[1:], p[2:])):
            deficit = n-2*sum(a < b for a, b in zip(p, p[1:]))
            counts[deficit] += 1
    return counts


def inversion_sequences(n):
    return sum(all(not (b < a < c or a == b == c)
                   for a, b, c in combinations(e, 3))
               for e in product(*(range(j) for j in range(1, n+1))))


def tnorm_four():
    total = count = 0
    for a, b, c in product(range(2), range(2), range(3)):
        if a > b or b > c:
            continue
        tab = [[0, 0, 0, 0], [0, a, b, 1], [0, b, c, 2], [0, 1, 2, 3]]
        if all(tab[tab[i][j]][k] == tab[i][tab[j][k]]
               for i, j, k in product(range(4), repeat=3)):
            total += 1
            count += tab[c][2] == 0
    return total, count


def run():
    binary = [sum(rich(w) for w in product('01', repeat=n)) for n in range(1, 9)]
    assert binary == [2, 4, 8, 16, 32, 64, 128, 252]
    print('rich binary words', binary)
    last = 1
    for n in range(1, 9):
        pool = [p for p in permutations(range(n)) if avoids_132546(p)]
        available = sum(map(skew_indecomposable, pool))
        assert last <= available
        print('132546 input length', n-1, last, 'available', available)
        last = len(pool)
    totals = []
    for n in range(1, 8):
        dist = class10(n)
        totals.append(sum(dist.values()))
        print('Class 10 size', n, 'by deficit', sorted(dist.items()))
    print('Class 10 totals', totals)
    assert totals == [1, 2, 3, 6, 13, 29, 72]
    inv = [inversion_sequences(n) for n in range(1, 7)]
    print('inversion totals', inv)
    assert inv == [1, 2, 5, 14, 40, 121]
    assert tnorm_four() == (6, 2)
    assert Fraction(7, 17)-Fraction(1, 3) == Fraction(4, 51)
    assert (10383+944)*19 + 55*57 == 218348
    assert (2**16 - 2**12) == sum(
        (x & 0x1248) != 0x1248 for x in range(2**16))
    assert 27 == sum(w[0] == w[2] == w[4] == w[6] and w[1] == w[5]
                     for w in product('012', repeat=7))


if __name__ == "__main__":
    run()

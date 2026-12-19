from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, prod


def semidefinite(matrix):
    while matrix:
        pivot = matrix[0][0]
        if pivot < 0 or (pivot == 0 and any(matrix[0])):
            return False
        if pivot == 0:
            matrix = [row[1:] for row in matrix[1:]]
        else:
            matrix = [[x - row[0] * y / pivot for x, y in zip(row[1:], matrix[0][1:])]
                      for row in matrix[1:]]
    return True


def tuples(flats):
    cols = range(len(flats))
    for k in product(*(range(f.bit_count()) for f in flats)):
        support = [i for i in cols if k[i]]
        if all(sum(k[i] for i in group) < union_size(flats[i] for i in group)
               for size in range(1, len(support) + 1)
               for group in combinations(support, size)):
            yield k


def union_size(flats):
    union = 0
    for f in flats:
        union |= f
    return union.bit_count()


def check(rows, weights):
    dmax = max(map(sum, rows))
    coeff = [Q(0)] * (dmax + 1)
    for k in rows:
        g = [Q(1, prod(map(factorial, k)))]
        for power, w in zip(k, weights):
            for j in range(power):
                g = [j * a + w * b for a, b in zip(g + [0], [0] + g)]
        for i, a in enumerate(g):
            coeff[i] += a
    d = max(i for i, c in enumerate(coeff) if c)
    magic = [sum(coeff[j] * comb(d - j, i - j) * (-1)**(i - j)
                 for j in range(i + 1)) for i in range(d + 1)]

    def entry(m):
        b = (1 << (m + 2)) - 1
        total = sum(prod(prod(Q(w, b) + j for j in range(t)) / Q(factorial(t))
                         for w, t in zip(weights, k)) for k in rows)
        return Q(b, b + 1)**d * total

    moments = [entry(i) for i in range(2*d + 1)]
    psd = semidefinite([moments[j:j+d+1] for j in range(d + 1)])
    assert psd == (min(magic) >= 0), (weights, magic, moments)
    return psd


if __name__ == "__main__":
    results = []
    for flats in [(), (3,), (7,), (15,), (3, 6), (3, 12), (7, 14), (3, 7, 15), (3, 6, 12)]:
        rows = list(tuples(flats))
        for weights in product([-1, 0, 1, 2, 3], repeat=len(flats)):
            results.append(check(rows, weights))
    assert any(results) and not all(results)
    print(f"{len(results)} exact tests, {sum(results)} PSD and {results.count(False)} indefinite")

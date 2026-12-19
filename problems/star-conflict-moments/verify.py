from fractions import Fraction
from itertools import permutations
from math import factorial, prod


def profiles(available, minimum=2):
    yield ()
    for size in range(minimum, available + 1):
        for rest in profiles(available - size, size):
            yield (size,) + rest


def brute(n, sizes):
    cells = []
    for i, d in enumerate(sizes):
        start = sum(sizes[:i])
        cells.extend((i, j) for j in range(start, start + d))
    total = sum(prod(n * (p[i] == j) - 1 for i, j in cells) for p in permutations(range(n)))
    lead = (-1) ** len(cells) * prod(1 - d for d in sizes)
    return Fraction(total, factorial(n) * lead)


def f(n, k):
    return Fraction(n**k * factorial(n-k), factorial(n))


def recurrence(n, sizes):
    data = [f(n, k) for k in range(len(sizes)+1)]
    for d in sizes:
        data = [(d * y - x)/(d - 1) for x, y in zip(data, data[1:])]
    return data[0]


def check(n, sizes, direct):
    b = len(sizes)
    r = recurrence(n, sizes)
    if direct:
        assert brute(n, sizes) == r
    assert f(n, b) <= r <= f(n, 2*b)
    assert b*(b-1) <= 2*n*(r-1)
    assert (n-b*(2*b-1))*r <= n


if __name__ == "__main__":
    count = 0
    for n in range(1, 9):
        for sizes in profiles(n):
            check(n, sizes, True)
            count += 1
    print(count, "star profiles match direct centered products over all permutations")
    larger = {(n, (d,)*b) for n in (12, 25, 60, 100) for b in range(1, n//2+1)
              for d in (2, n//b)}
    for n, sizes in sorted(larger):
        check(n, sizes, False)
    print("Both bounds hold on", len(larger), "distinct larger profiles")

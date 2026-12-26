"""Exhaustive encoder/decoder checks and exact avoidance-weight identities."""
from math import factorial, prod
from fractions import Fraction
from itertools import combinations, product


def avoids(cells, n, pattern):
    # Coordinates are column and row, with row growing upward.
    for cols in combinations(range(n), len(pattern)):
        for rows in combinations(range(n), len(pattern)):
            if all((c, rows[r-1]) in cells for c, r in zip(cols, pattern)):
                return False
    return True


def color(cells, n):
    blue, red = set(), set()
    for j, r in sorted(cells):
        if any(a < j and b < r for a, b in red) or any(
                i < h < j and v < r < u for i, v in blue for h, u in blue):
            red.add((j, r))
        else:
            blue.add((j, r))
    assert avoids(blue, n, (1, 3, 2)) and avoids(red, n, (2, 1, 3))
    return {p: (int(any(i < p[0] and r < p[1] for i, r in blue)) if p in blue
                else 3-int(any(i > p[0] and r > p[1] for i, r in red)))
            for p in cells}


def encode(cells, n):
    labels = color(cells, n)
    rows = [[0]*4 for _ in range(n)]
    cols = [[0]*4 for _ in range(n)]
    for (c, r), v in cells.items():
        h = labels[c, r]
        rows[r][h] += v
        cols[c][h] += v
    return rows, cols


def allowed(records):
    pending = False
    for a, b, c, d in records:
        if pending and d == 0 and b > 0:
            return False
        pending = (a == 0 and c > 0) or (
            pending and a == d == 0)
    return True


def recover_half(rows, cols):
    # Blue recovery from the A and B margins.
    free_a = [r[0] for r in rows]
    free_b = [r[1] for r in rows]
    n = len(rows)
    occupied = {}
    low = n
    for j, v in enumerate(cols):
        for _ in range(v[1]):
            r = next(r for r in range(low+1, n) if free_b[r])
            free_b[r] -= 1
            occupied[j, r] = occupied.get((j, r), 0)+1
        for _ in range(v[0]):
            r = max(r for r in range(n) if free_a[r])
            free_a[r] -= 1
            low = min(low, r)
            occupied[j, r] = occupied.get((j, r), 0)+1
    assert sum(free_a) == sum(free_b) == 0
    return occupied


def decode(rows, cols):
    n = len(rows)
    blue = recover_half(rows, cols)
    red = {(n-1-j, n-1-r): v for (j, r), v in
           recover_half([x[::-1] for x in rows[::-1]], [x[::-1] for x in cols[::-1]]).items()}
    assert red.keys().isdisjoint(blue)
    return {**red, **blue}


def check_one(cells, n):
    rows, cols = encode(cells, n)
    assert allowed(rows), (cells, rows)
    assert allowed(cols), (cells, cols)
    assert decode(rows, cols) == cells


def test(n, maximum):
    checked = 0
    grid = list(product(range(n), repeat=2))
    for values in product(range(maximum+1), repeat=n*n):
        cells = {p: v for p, v in zip(grid, values) if v}
        if avoids(cells, n, (1, 3, 2, 4)):
            check_one(cells, n)
            checked += 1
    print(f'{n}x{n}, entries 0..{maximum}: {checked} matrices')
    return checked


def check_recurrence():
    # The presence of each color under its geometric law is Bernoulli(x).
    for x in (Fraction(1, 7), Fraction(1, 2), Fraction(3, 4)):
        alpha, blank = x*(1-x), (1-x)**4
        matrix = [[0, 0], [0, 0]]
        for a, b, c, d in product(range(2), repeat=4):
            weight = prod(x if v else 1-x for v in (a, b, c, d))
            for state in (0, 1):
                if state == 1 and d == 0 and b:
                    continue
                fresh = a == 0 and c > 0
                keep = a == d == 0
                matrix[state][int(fresh or (state == 1 and keep))] += weight
        z = alpha*(1-alpha) + blank
        assert matrix == [[1-alpha, alpha], [1-alpha-z, z]]
        assert matrix[0][0]*z-matrix[1][0]*alpha == blank
        assert matrix[0][0]+z == 1-alpha**2+blank
        assert (1+blank-alpha**2)**2 > 4*blank


def check_unit_weight():
    # At w=1, x^2=1/2 and r=x-1/2. Enclose the larger root by
    # checking the quadratic has already become positive to the right
    # of its vertex, even with upper trace and lower determinant.
    low = Fraction(707106781, 10**9)
    high = Fraction(707106782, 10**9)
    assert low**2 < Fraction(1, 2) < high**2
    trace_high = 1 - (low-Fraction(1, 2))**2 + (1-low)**4
    det_low = (1-high)**4
    root_high = Fraction(95677431, 10**8)
    assert 2*root_high > trace_high
    assert root_high**2 - trace_high*root_high + det_low > 0
    # Positive Taylor terms give a rational lower bound on exp(9.73521).
    cutoff = Fraction(973521, 100000)
    exp_lower = sum(cutoff**j/factorial(j) for j in range(46))
    assert root_high**2/(1-high)**8 < exp_lower


if __name__ == "__main__":
    check_unit_weight()
    check_recurrence()
    assert test(3, 2) == 3**9
    assert test(4, 1) == 2**16 - 2**12
    # Red C and blue B share column 2. An intervening D row resets the state.
    example = {(0, 0): 1, (1, 3): 1, (2, 1): 1, (2, 3): 1, (4, 2): 1}
    assert avoids(example, 5, (1, 3, 2, 4))
    check_one(example, 5)
    print(encode(example, 5))

"""Small instances of the box-density construction and rational bounds."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def tables(k):
    q = 1 << k
    modulus = {3: 0b1011, 4: 0b10011, 5: 0b100101,
               6: 0b1000011, 7: 0b10000011}[k]

    def mult(a, b):
        result = 0
        while b:
            if b & 1:
                result ^= a
            a <<= 1
            if a >= q:
                a ^= modulus
            b >>= 1
        return result

    table = [[mult(i, j) for j in range(q)] for i in range(q)]
    assert all(sorted(row) == list(range(q)) for row in table[1:])
    return table


def check_ratios(tab):
    q = len(tab)
    observed = Counter()
    for u, v in product(range(2, q), repeat=2):
        seq = (1, u, v, tab[u][v])
        # Enumerate outputs from all field elements, including zero.
        outputs = {tuple(tab[x][t] & 1 for t in seq) for x in range(q)}
        observed[len(outputs), (1, 1, 1, 1) in outputs] += 1
    e = int(q % 3 == 1)
    expected = Counter({(16, True): (q-2)*(q-8)+8*e,
                        (8, True): 2*(q-2)-4*e,
                        (8, False): 4*(q-2)-8*e,
                        (4, False): 4*e})
    assert observed == expected


def count(tab):
    # Bit sets store the actual array along x. Iterate over all base rectangles.
    q = len(tab)
    points = range(1, q)
    grid = [[sum((tab[tab[x][y]][z] & 1) << (x-1) for x in points)
             for z in points] for y in points]
    full = (1 << (q-1))-1
    total = 0
    for a, b in combinations(grid, 2):
        ones = [u & v for u, v in zip(a, b)]
        zeros = [full ^ (u | v) for u, v in zip(a, b)]
        for masks in (ones, zeros):
            total += sum(comb((i & j).bit_count(), 2)
                         for i, j in combinations(masks, 2))
    return total


def formula(q):
    e = int(q % 3 == 1)
    return F((q-1)**2*(q**4-26*q**3+(240+8*e)*q**2-896*q+1024), 1024)


def check_bounds(n):
    density = F(1)
    for _ in range(3):
        assert n*density >= 1
        density = (n*density**2/2-density)/(n-1)
    lo, hi = density*128, (1-F(1, n))**4
    assert 0 <= lo <= hi < 1
    assert n*(1-lo) <= 25
    return lo, hi


def main():
    for k in range(3, 8):
        tab = tables(k)
        check_ratios(tab)
        if k <= 6:
            direct = count(tab)
            assert direct == formula(2**k)
            print(f"side {2**k-1}, {direct} monochromatic boxes")
    for n in range(32, 4097):
        check_bounds(n)
    for k in range(6, 30):
        n = 2**k-1
        lo, hi = check_bounds(n)
        ratio = formula(n+1) * 128 / comb(n, 2)**3
        assert lo <= ratio <= hi
        assert abs(n*(1-ratio)-19) < F(128, n)
    print("Five ratio tables, four direct counts and rational comparisons passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()

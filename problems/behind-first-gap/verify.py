"""Direct high-precision draft simulation, independent of the budget argument."""
from decimal import Decimal as D, getcontext
from functools import cache

getcontext().prec = 50
LN2 = D(2).ln()


@cache
def w(k):
    return LN2 / D(2 * k + 2).ln()


def simulate(n, rounds):
    gains = [D(0)] * n
    size = n * rounds
    previous = D(4)
    for r in range(rounds):
        order = sorted(range(n), key=lambda i: (gains[i], i))
        for j, i in enumerate(order):
            k = r * n + j
            pick = 2 - D(k) / (20 * size) + w(k)
            assert 0 < pick < previous
            previous = pick
            gains[i] += pick
            if j == 0:
                first = pick
        assert gains[0] - gains[n - 1] >= D(1) / 20
    return max(gains) - min(gains), first - pick


if __name__ == "__main__":
    count = 0
    for n in (2, 3, 4, 5, 8, 12):
        for r in (*range(2, 33), 64, 256, 1024, 4096):
            d, delta = simulate(n, r)
            count += 1
            if n == 2 and r in (4, 16, 64, 256, 1024, 4096):
                print(f"R={r:4}  D={d:.6f}  final spread={delta:.8f}  ratio={d/delta:.2f}")
    print(f"Checked {count} drafts.")

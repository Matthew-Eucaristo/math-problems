"""Independent small-horizon minimax enumeration using direct gains."""
from itertools import permutations, product
from math import exp


def digit_sum(k, n):
    total = 0
    while k:
        k, d = divmod(k, n)
        total += d
    return total % n


def check_blocks():
    for n in range(2, 11):
        for d in (2, 3):
            for j in range(d):
                for block in (0, 1, n + 2):
                    totals = [0] * n
                    for k in range(block * n**d, (block + 1) * n**d):
                        totals[digit_sum(k, n)] += k**j
                    assert len(set(totals)) == 1


def scan(n, R):
    schedule = tuple(digit_sum(k, n) for k in range(n * R))
    values = {}
    for r in range(R // 2 + 1, R + 1):
        m = n * r
        values[r] = ([(m-k)**2 for k in range(m)], [exp(-k / m) for k in range(m)])

    def score(order):
        worst = [0., 0.]
        q_range, exp_scaled = [], []
        for r, profiles in values.items():
            for j, picks in enumerate(profiles):
                totals = [0] * n
                for player, pick in zip(order, picks):
                    totals[player] += pick
                spread = max(totals) - min(totals)
                worst[j] = max(worst[j], (r / R)**2 * spread * n / sum(picks))
                if j == 0:
                    q_range.append(spread)
                else:
                    exp_scaled.append(n*r*spread)
        assert max(q_range[-2:]) >= 1
        assert max(exp_scaled[-2:]) >= (n-1)*(exp(-1) - exp(-0.5)/2)/6 - 1e-10
        return worst

    best = [float("inf")] * 2
    count = 0
    for suffix in product(permutations(range(n)), repeat=R-1):
        order = tuple(range(n)) + sum(suffix, ())
        best = list(map(min, best, score(order)))
        count += 1
    ratios = [p/b for p, b in zip(score(schedule), best)]
    assert min(ratios) >= 1 - 1e-10
    print(f"n={n}, R={R}, {count:,} schedules, quadratic/exp ratios "
          f"{ratios[0]:.4f}, {ratios[1]:.4f}")


if __name__ == "__main__":
    check_blocks()
    for params in ((2, 12), (3, 7), (4, 4), (5, 3)):
        scan(*params)

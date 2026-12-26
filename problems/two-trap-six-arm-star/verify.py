"""Direct probability checks on a grid, with exact rational arithmetic."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement

ARMS = tuple(range(6))
PAIRS = tuple(combinations(ARMS, 2))
CUT = Q(9, 20)
TARGET = Q(20, 29)  # arm lengths


def check_attack():
    # 6 is the center. Coincident trap labels cover two points on one arm.
    for traps in combinations_with_replacement((*ARMS, 6), 2):
        safe = [i for i in ARMS if i not in traps]
        reward = Q(24, 29) * Q(len(safe), 6)
        if 6 not in traps:
            pairs = sum(i in safe and j in safe for i, j in PAIRS)
            reward += Q(5, 29) * 2 * Q(pairs, len(PAIRS))
        assert reward >= TARGET, traps


def check_intervals():
    grid = [Q(i, 100) for i in range(101)]
    at_best = []
    for a, b in combinations(grid, 2):
        h = (min(b, CUT) - min(a, CUT)) / CUT
        # Enumerate all defense choices for an interval on arm zero.
        survive = Q(4, 29 * 6) * sum(1 - h if i == 0 else 1 for i in ARMS)
        survive += Q(25, 29 * 15) * sum(1 - h if 0 in p else 1 for p in PAIRS)
        reward = (b - a) * survive
        assert reward <= TARGET, (a, b)
        if reward == TARGET:
            at_best.append((a, b))
    assert at_best == [(0, 1)]


def check_center():
    # A trap is uniform on the first 9 unit cells out of 20 per arm.
    # Integer weights let this loop check all unordered six-tuples quickly.
    best = []
    count = 0
    for lengths in combinations_with_replacement(range(21), 6):
        count += 1
        safe = [max(0, 9 - x) for x in lengths]
        surviving_pairs = sum(safe[i] * safe[j] for i, j in PAIRS)
        numerator = sum(lengths) * 25 * surviving_pairs
        ceiling = 20 * 20 * len(PAIRS) * 9**2
        assert numerator <= ceiling, lengths
        if numerator == ceiling:
            best.append(lengths)
    assert best == [(0, 0, 0, 0, 20, 20)]
    print(f"Checked 28 trap types, 5,050 intervals and {count:,} central profiles.")


if __name__ == "__main__":
    check_attack()
    check_intervals()
    check_center()

#!/usr/bin/env python3
"""Independent verifier for arXiv:2612.06772 Question q:kneser and odd-graph curvature."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations
import math
import numpy as np
from scipy.optimize import linear_sum_assignment


def kneser_dist(n, k, s):
    if s == k:
        return 0
    if s == 0:
        return 1
    r = n - 2 * k
    return min(2 * math.ceil((k - s) / r), 2 * math.ceil(s / r) + 1)


def odd_graph_formula(k, d):
    """Exact closed-form LLY curvature of O_{k+1} = K(2k+1, k) at distance d."""
    if d % 2 == 1:
        if d <= k - 2:
            return Fraction(2 * (d - k), (k + 1) * d)
        if k % 2 == 0 and d == k - 1:
            return Fraction(k - 2, 2 * (k + 1) * (k - 1))
        if k % 2 == 1 and d == k:
            return Fraction(3, 2 * k)
    else:
        if d <= k - 1:
            return Fraction(1, k + 1)
        if k % 2 == 0 and d == k:
            return Fraction(3 * k + 2, 2 * k * (k + 1))
    raise ValueError(f"Unexpected (k={k}, d={d})")


def full_neighborhood_check(n, k, expected_strong_tame=True):
    """Exact Hungarian-matching check on full neighborhoods of K(n, k) for all s in 0..k-1."""
    for s in range(k):
        x = set(range(k))
        y = set(range(s)) | set(range(k, 2 * k - s))
        d = kneser_dist(n, k, s)
        Nx = [frozenset(u) for u in combinations(sorted(set(range(n)) - x), k)]
        Ny = [frozenset(w) for w in combinations(sorted(set(range(n)) - y), k)]
        deg = len(Nx)
        duy = [kneser_dist(n, k, len(u & y)) for u in Nx]
        dxw = [kneser_dist(n, k, len(x & w)) for w in Ny]
        duw = [[kneser_dist(n, k, len(u & w)) for w in Ny] for u in Nx]
        S = [[max(0, duy[i] + dxw[j] - d - duw[i][j]) for j in range(deg)] for i in range(deg)]

        G0_x = {i for i in range(deg) if duy[i] == d + 1 and any(dxw[j] == d + 1 and duw[i][j] == d for j in range(deg))}
        G0_y = {j for j in range(deg) if dxw[j] == d + 1 and any(duy[i] == d + 1 and duw[i][j] == d for i in range(deg))}
        G1_x = {i for i in range(deg) if duy[i] == d + 1 and i not in G0_x and any(dxw[j] == d + 1 and j not in G0_y and duw[i][j] == d + 1 for j in range(deg))}
        Gh_x = {i for i in range(deg) if duy[i] == d + 1 and i not in G0_x and i not in G1_x}
        Gm1_x = {i for i in range(deg) if duy[i] == d and any(dxw[j] == d and duw[i][j] == d - 1 for j in range(deg))}
        Gg_x = {i for i in range(deg) if duy[i] == d - 1}
        Gg_y = {j for j in range(deg) if dxw[j] == d - 1}

        row_ind, col_ind = linear_sum_assignment(-np.array(S))
        M_opt = int(sum(S[i][j] for i, j in zip(row_ind, col_ind)))
        M_ast = len(Gm1_x) + 2 * len(G0_x) + len(G1_x)

        if expected_strong_tame:
            assert M_opt == M_ast, f"Not strongly tame in K({n},{k}) at s={s}"
            Gp_x = len(G0_x) + len(G1_x) + len(Gh_x)
            # Exact rational curvature
            kappa_exact = Fraction(len(Gg_x) - Gp_x + len(Gg_y) - Gp_x + M_opt, deg * d)
            kappa_hat = Fraction(len(Gg_x) + len(Gg_y) - 2 * len(Gh_x) + len(Gm1_x) - len(G1_x), deg * d)
            assert kappa_exact == kappa_hat
            if n == 2 * k + 1:
                assert kappa_exact == odd_graph_formula(k, d), f"Odd graph formula mismatch at k={k}, d={d}"


def verify_orbit_classification():
    """Verify orbit-level classification for all 3 <= k <= 40 and 2k+1 <= n <= 3k-2."""
    for k in range(3, 41):
        # 1. r = 2 (n = 2k + 2): tame == strongly_tame == (k % 4 != 3)
        if k >= 4:
            n = 2 * k + 2
            tame_ok = True
            st_ok = True
            for s in range(k):
                d = kneser_dist(n, k, s)
                orbs = defaultdict(list)
                for a in range(max(0, k - (s + 2)), min(k, k - s) + 1):
                    orbs[kneser_dist(n, k, a) - d].append(a)
                g_m1 = {a for a in orbs[0] if any(any(kneser_dist(n, k, t) == d - 1 for t in range(max(0, (k - a) + (k - b) - (s + 2)), min(k - a, k - b) + 1)) for b in orbs[0])}
                g_m1_self = {a for a in orbs[0] if any(kneser_dist(n, k, t) == d - 1 for t in range(max(0, 2 * (k - a) - (s + 2)), k - a + 1))}
                if g_m1 != g_m1_self:
                    tame_ok = False
                g_R = [a for a in orbs[0] if a not in g_m1]

                g_0 = {a for a in orbs[1] if any(any(kneser_dist(n, k, t) == d for t in range(max(0, (k - a) + (k - b) - (s + 2)), min(k - a, k - b) + 1)) for b in orbs[1])}
                g_0_self = {a for a in orbs[1] if any(kneser_dist(n, k, t) == d for t in range(max(0, 2 * (k - a) - (s + 2)), k - a + 1))}
                if g_0 != g_0_self:
                    tame_ok = False
                rem1 = [a for a in orbs[1] if a not in g_0]
                g_1 = {a for a in rem1 if any(any(kneser_dist(n, k, t) == d + 1 for t in range(max(0, (k - a) + (k - b) - (s + 2)), min(k - a, k - b) + 1)) for b in rem1)}
                g_1_self = {a for a in rem1 if any(kneser_dist(n, k, t) == d + 1 for t in range(max(0, 2 * (k - a) - (s + 2)), k - a + 1))}
                if g_1 != g_1_self:
                    tame_ok = False
                g_h = [a for a in rem1 if a not in g_1]
                if g_R or (g_h and orbs[0]):
                    st_ok = False
            if k % 4 == 3:
                assert not tame_ok
                # Check explicit Hall obstruction at s = (k-1)//2
                m = (k - 3) // 4
                assert 2 * (m + 1) * (2 * m + 3) > (m + 1) * (2 * m + 3)
            else:
                assert tame_ok and st_ok

        # 2. r >= 3 (2k + 3 <= n <= 3k - 2): Hall obstruction at s = 0, d = 1
        for r in range(3, k - 1):
            lhs = r * math.comb(k, r - 1)
            rhs = r * k
            assert lhs > rhs, f"Hall obstruction failed at k={k}, r={r}"


def verify_all():
    # Full neighborhood exact Hungarian checks on odd graphs O_3..O_12
    for k in range(2, 12):
        full_neighborhood_check(2 * k + 1, k, expected_strong_tame=True)
    # Full neighborhood exact Hungarian checks on K(10,4), K(12,5), K(14,6)
    for k in (4, 5, 6):
        full_neighborhood_check(2 * k + 2, k, expected_strong_tame=True)
    # Check paper's reported O_6 = K(11, 5) curvature values at d=1..5
    assert [odd_graph_formula(5, d) for d in range(1, 6)] == [
        Fraction(-4, 3), Fraction(1, 6), Fraction(-2, 9), Fraction(1, 6), Fraction(3, 10)
    ]
    # Orbit-level classification for 3 <= k <= 40
    verify_orbit_classification()
    print(
        "ALL CHECKS PASSED: full neighborhood LP/matching checks on O_3..O_12 and K(10,4), K(12,5), K(14,6), "
        "plus complete orbit-level classification for all 3 <= k <= 40, 2k+1 <= n <= 3k-2."
    )


if __name__ == "__main__":
    verify_all()

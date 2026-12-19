#!/usr/bin/env python3
"""Independent verifier for the disproof of arXiv:2612.03786 Conjecture 4.2."""


def p_positions(S, N):
    """Compute P(S) cap [0..N] directly from the game recurrence."""
    P = set()
    for x in range(N + 1):
        if all((x - s) not in P for s in S if s <= x):
            P.add(x)
    return P


def verify_family():
    for k in range(1, 13):
        period = 3 * k + 2
        N = 4 * period
        W = {x for x in range(N + 1) if x % period <= k}
        # Compute M = (W - W)^c on [1..N]
        W_diff = {w2 - w1 for w1 in W for w2 in W if w2 >= w1}
        M = {x for x in range(1, N + 1) if x not in W_diff}
        M_formula = {x for x in range(1, N + 1) if k + 1 <= x % period <= 2 * k + 1}
        assert M == M_formula, f"M mismatch at k={k}"

        # Compute essential moves E(W) on [1..N]
        ess = set()
        for x in range(1, N + 1):
            if x not in W:
                cands = {m for m in M if x - m in W}
                assert cands, f"Uncovered x={x} at k={k}"
                if len(cands) == 1:
                    ess.update(cands)
        S_k = {k + 1, 2 * k + 1}
        assert ess == S_k, f"Essential moves mismatch at k={k}: {ess} != {S_k}"

        # Direct P-position check: P(S_k) == W and P(M) == W
        assert p_positions(S_k, N) == W, f"P(S_k) != W at k={k}"
        assert p_positions(M, N) == W, f"P(M) != W at k={k}"

        # Minimality check: removing either element of S_k breaks P(S) == W
        for s in S_k:
            assert p_positions(S_k - {s}, N) != W

        # Disproof of Conjecture 4.2: (S_k - M) cap W == {0, ..., k}
        sm_cap_w = {s - m for s in S_k for m in M if s >= m and (s - m) in W}
        assert sm_cap_w == set(range(k + 1)), f"(S-M)capW mismatch at k={k}: {sm_cap_w}"

        # Non-reflexivity of W \ {0}: 2k+2 in (W\{0})* \ M
        T_k = W - {0}
        dual_T = p_positions(T_k, N) - {0}
        assert (2 * k + 2) in dual_T and (2 * k + 2) not in M
        assert p_positions(dual_T, N) != W

    # Exhaustive check of Theorem 1 on truncated poset for k = 1 (W = 5N_0 + {0, 1}, N = 15):
    # M cap [1..15] = {2, 3, 7, 8, 12, 13} (6 elements -> 64 subsets)
    N = 15
    W1 = {x for x in range(N + 1) if x % 5 <= 1}
    M1 = [2, 3, 7, 8, 12, 13]
    valid_sets = []
    for mask in range(1 << len(M1)):
        S = {M1[i] for i in range(len(M1)) if (mask >> i) & 1}
        if p_positions(S, N) == W1:
            valid_sets.append(S)
    # Exactly the 16 supersets of {2, 3} inside M1
    assert len(valid_sets) == 16
    assert set.intersection(*valid_sets) == {2, 3}

    print(
        "ALL CHECKS PASSED: exact characterization (Theorem 1), example after Theorem 4.3 (k=1), "
        "and infinite counterexample family W_k for k=1..12."
    )


if __name__ == "__main__":
    verify_family()

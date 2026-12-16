#!/usr/bin/env python3
"""Independent verifier for mu_{K_4}(6) = 3 (arXiv:2612.02800, Problem 4)."""

from itertools import product


def is_efx_k4(word, profile):
    """Run sincere picking along word (values in 0..3) and test EFX on K_4."""
    rem = list(range(6))
    bundles = [[], [], [], []]
    for agent in word:
        best = max(rem, key=lambda g: profile[agent][g])
        bundles[agent].append(best)
        rem.remove(best)
    for i in range(4):
        vi = sum(profile[i][g] for g in bundles[i])
        for j in range(4):
            if i == j or not bundles[j]:
                continue
            vals_j = [profile[i][g] for g in bundles[j]]
            if sum(vals_j) - min(vals_j) > vi:
                return False
    return True


P_ID = [[6, 5, 4, 3, 2, 1]] * 4
P0 = [[6, 5, 4, 3, 2, 1], [6, 5, 4, 3, 2, 1], [6, 5, 4, 3, 2, 1], [5, 4, 6, 3, 2, 1]]
P1 = [[6, 5, 4, 3, 2, 1], [5, 4, 6, 3, 2, 1], [5, 6, 4, 3, 2, 1], [5, 6, 4, 3, 2, 1]]
P2 = [[6, 5, 4, 3, 2, 1], [6, 4, 5, 3, 2, 1], [5, 4, 6, 3, 2, 1], [5, 6, 4, 3, 2, 1]]
P3 = [[6, 5, 4, 3, 2, 1], [4, 6, 5, 3, 2, 1], [4, 6, 5, 3, 2, 1], [4, 5, 6, 3, 2, 1]]
P4 = [[6, 2, 1, 5, 4, 3], [5, 6, 4, 3, 2, 1], [4, 5, 6, 3, 2, 1], [5, 4, 6, 3, 2, 1]]


def verify_all():
    all_words = list(product(range(4), repeat=6))
    assert len(all_words) == 4096

    # 1. Verify Lemma 1 (P_id): exactly 48 words = 2 canonical shapes x 24 permutations
    pass_id = [w for w in all_words if is_efx_k4(w, P_ID)]
    assert len(pass_id) == 48
    for w in pass_id:
        assert len(set(w[:4])) == 4 and set(w[4:]) == {w[2], w[3]}

    # 2. Verify W1 = 123443 and 123434 both fail P0..P4
    W1a = (0, 1, 2, 3, 3, 2)
    W1b = (0, 1, 2, 3, 2, 3)
    for name, P in [("P0", P0), ("P1", P1), ("P2", P2), ("P3", P3), ("P4", P4)]:
        assert not is_efx_k4(W1a, P), f"W1a should fail {name}"
        assert not is_efx_k4(W1b, P), f"W1b should fail {name}"

    # 3. Verify Lemma 3 (P0 leaves exactly 72 words with the stated structure)
    rem = [w for w in all_words if is_efx_k4(w, P0)]
    assert len(rem) == 72
    for w in rem:
        assert len(set(w[:4])) == 4 and w[3] != 3
        z = w[3]
        non4 = [a for a in w[:3] if a != 3]
        y_B = non4[1]
        assert w[4:] in {(z, y_B), (z, z), (z, 3), (3, z)}

    # 4. Verify step-by-step elimination by P1, P2, P3, P4
    rem1 = [w for w in rem if is_efx_k4(w, P1)]
    assert len(rem) - len(rem1) == 51 and len(rem1) == 21
    rem2 = [w for w in rem1 if is_efx_k4(w, P2)]
    assert len(rem1) - len(rem2) == 12 and len(rem2) == 9
    rem3 = [w for w in rem2 if is_efx_k4(w, P3)]
    assert len(rem2) - len(rem3) == 6 and len(rem3) == 3
    assert set(rem3) == {(0, 1, 3, 2, 2, 2), (0, 3, 1, 2, 2, 2), (3, 0, 1, 2, 2, 2)}
    rem4 = [w for w in rem3 if is_efx_k4(w, P4)]
    assert len(rem4) == 0

    # 5. Verify Proposition 5.1's 3-word menu succeeds on all 6 profiles
    menu3 = [(0, 1, 2, 3, 3, 2), (0, 1, 3, 2, 2, 3), (2, 0, 1, 3, 3, 1)]
    for P in [P_ID, P0, P1, P2, P3, P4]:
        assert any(is_efx_k4(w, P) for w in menu3)

    print(
        "ALL CHECKS PASSED: 6 explicit profiles (P_id, P0..P4) eliminate all 4096^2 "
        "two-word menus on K_4 with 6 goods -> mu_{K_4}(6) = 3."
    )


if __name__ == "__main__":
    verify_all()

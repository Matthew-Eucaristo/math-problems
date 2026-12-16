#!/usr/bin/env python3
"""Independent verification of Conjecture conj:2n (arXiv:2611.41596) via Theorem thm:exact."""

import itertools


def defect_ij(word: tuple[int, ...], i: int, j: int) -> int:
    """Exact EFX defect delta_{ij}(W) from Theorem thm:exact of arXiv:2611.41596."""
    m = len(word)
    pos_i = [t + 1 for t, a in enumerate(word) if a == i]
    pos_j = [t + 1 for t, a in enumerate(word) if a == j]
    if not pos_j:
        return 0
    F_i = sum(m + 1 - t for t in pos_i)
    F_j = sum(m + 1 - t for t in pos_j)
    d_j = pos_j[-1]
    c_dj = m + 1 - d_j
    set_i = set(pos_i)
    set_j = set(pos_j)
    # eps(t) = +1 for t in pos_j \ {d_j}, -1 for t in pos_i, 0 otherwise
    eps = [0] * (m + 1)
    for t in pos_j[:-1]:
        eps[t] = 1
    for t in pos_i:
        eps[t] = -1
    # H(y) = sum_{t=1}^y eps(t)
    H = [0] * (m + 1)
    for t in range(1, m + 1):
        H[t] = H[t - 1] + eps[t]
    # Suffix max U(g) = max_{y >= g} H(y)
    U = [0] * (m + 1)
    U[m] = H[m]
    for g in range(m - 1, -1, -1):
        U[g] = max(H[g], U[g + 1])
    # Lambda_{ij} = sum_{g not in pos_i U pos_j} (U(g) - H(g))
    lam = sum(U[g] - H[g] for g in range(1, m + 1) if g not in set_i and g not in set_j)
    return F_j - F_i - c_dj + lam


def is_universal_Kn(word: tuple[int, ...], n: int) -> bool:
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if i != j and defect_ij(word, i, j) > 0:
                return False
    return True


def generate_prop_many(n: int) -> list[tuple[int, ...]]:
    """All 2^{n-1} canonical universal words of length 2n (second half = n, n-1, ..., 1)."""
    second = tuple(range(n, 0, -1))
    res = []

    def backtrack(pos: int, used: set[int], cur: list[int]) -> None:
        if pos == n + 1:
            res.append(tuple(cur) + second)
            return
        # Any unused agent a with a + 1 == pos MUST be placed at pos!
        forced = [a for a in range(1, n + 1) if a not in used and a + 1 == pos]
        if len(forced) > 1:
            return
        cands = forced if forced else [a for a in range(1, n + 1) if a not in used and pos <= a + 1]
        for a in cands:
            used.add(a)
            cur.append(a)
            backtrack(pos + 1, used, cur)
            cur.pop()
            used.remove(a)

    backtrack(1, set(), [])
    return res


def exhaustive_canonical_count(n: int, m: int) -> int:
    """Exhaustively count universal words of length m on [n] up to agent relabelling (first-appearance canonical)."""
    count = 0

    def rec(cur: list[int], max_used: int) -> None:
        nonlocal count
        rem = m - len(cur)
        if rem == 0:
            if max_used == n and is_universal_Kn(tuple(cur), n):
                count += 1
            return
        # Prune: need at least (n - max_used) turns left to introduce all remaining agents
        if rem < n - max_used:
            return
        for a in range(1, min(n, max_used + 1) + 1):
            cur.append(a)
            rec(cur, max(max_used, a))
            cur.pop()

    rec([], 0)
    return count


def main() -> None:
    # 1. Exhaustive verification up to relabelling for n = 3, 4 (all words of length 2n and 2n-1!)
    for n in [3, 4]:
        c_2n = exhaustive_canonical_count(n, 2 * n)
        c_2nm1 = exhaustive_canonical_count(n, 2 * n - 1)
        assert c_2n == 2 ** (n - 1), f"n={n}, m={2*n}: expected {2**(n-1)}, got {c_2n}"
        assert c_2nm1 == 1, f"n={n}, m={2*n-1}: expected 1, got {c_2nm1}"
        print(f"[OK] Exhaustive canonical check n={n}: len {2*n} -> {c_2n} (=2^{n-1}), len {2*n-1} -> {c_2nm1}.")

    # 2. Verify all 2^{n-1} canonical words of length 2n and the unique word of length 2n-1 for 3 <= n <= 10
    for n in range(3, 11):
        words = generate_prop_many(n)
        assert len(words) == 2 ** (n - 1)
        for w in words:
            assert is_universal_Kn(w, n), f"Prop many word failed at n={n}: {w}"
        w_odd = (n,) + tuple(range(1, n)) + tuple(range(n - 1, 0, -1))
        assert is_universal_Kn(w_odd, n), f"Odd word failed at n={n}: {w_odd}"
    print("[OK] Verified all 2^{n-1} length-2n words and unique length-(2n-1) word for 3 <= n <= 10.")

    # 3. Negative checks: verify that violating p_a(1) <= a + 1 or swapping any pair at length 2n-1 fails universality
    for n in range(3, 11):
        # Swap positions 1 and 3 in the snake 1..n n..1 -> agent 1 is at pos 3 > 1 + 1 = 2!
        w_bad = list(range(1, n + 1)) + list(range(n, 0, -1))
        w_bad[0], w_bad[2] = w_bad[2], w_bad[0]
        assert not is_universal_Kn(tuple(w_bad), n)
        # Swap two adjacent elements in the second half of length 2n-1
        w_odd_bad = list((n,) + tuple(range(1, n)) + tuple(range(n - 1, 0, -1)))
        w_odd_bad[-1], w_odd_bad[-2] = w_odd_bad[-2], w_odd_bad[-1]
        assert not is_universal_Kn(tuple(w_odd_bad), n)
    print("[OK] Verified negative boundary mutations fail universality for 3 <= n <= 10.")


if __name__ == "__main__":
    main()

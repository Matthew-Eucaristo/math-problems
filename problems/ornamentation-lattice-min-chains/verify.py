#!/usr/bin/env python3
"""Independent verification for Question 3 (minimum part) of arXiv:2611.39188."""

import itertools
import math
from collections import Counter
from fractions import Fraction


def gen_rooted_trees(n: int) -> list[tuple]:
    if n == 1:
        return [()]
    res = set()

    def parts(rem: int, maxp: int):
        if rem == 0:
            yield ()
            return
        for p in range(min(rem, maxp), 0, -1):
            for rest in parts(rem - p, p):
                yield (p,) + rest

    sub = {k: gen_rooted_trees(k) for k in range(1, n)}
    for pt in parts(n - 1, n - 1):
        cnt = Counter(pt)
        choices = [
            list(itertools.combinations_with_replacement(sub[sz], mult))
            for sz, mult in sorted(cnt.items())
        ]
        for prod in itertools.product(*choices):
            res.add(tuple(sorted(c for grp in prod for c in grp)))
    return sorted(res)


def ml_tree(t: tuple) -> tuple[int, int]:
    """Return (H(T), ML(T)) via exact linear-extension DP on X(T)."""
    anc: dict[int, set[int]] = {}
    nxt = [0]

    def dfs(node: tuple, cur_anc: list[int]) -> None:
        v = nxt[0]
        nxt[0] += 1
        anc[v] = set(cur_anc)
        for ch in node:
            dfs(ch, cur_anc + [v])

    dfs(t, [])
    pairs = [(u, v) for v in anc for u in anc[v]]
    m = len(pairs)
    pred = [0] * m
    for i, (u1, v1) in enumerate(pairs):
        for j, (u2, v2) in enumerate(pairs):
            if i != j and (u1 == u2 or u1 in anc[u2]) and (v1 == v2 or v1 in anc[v2]):
                pred[j] |= 1 << i
    dp = {0: 1}
    for _ in range(m):
        ndp: dict[int, int] = {}
        for mask, cnt in dp.items():
            for i in range(m):
                if not ((mask >> i) & 1) and (pred[i] & mask) == pred[i]:
                    nm = mask | (1 << i)
                    ndp[nm] = ndp.get(nm, 0) + cnt
        dp = ndp
    return m, dp[(1 << m) - 1]


def main() -> None:
    # 1. Exhaustive check for n = 1..6
    expected_mins = {1: 1, 2: 1, 3: 1, 4: 2, 5: 12, 6: 112}
    for n in range(1, 7):
        trees = gen_rooted_trees(n)
        vals = [(ml_tree(t)[1], t) for t in trees]
        vals.sort()
        assert vals[0][0] == expected_mins[n], f"n={n}: got {vals[0]}"
        if len(vals) > 1:
            assert vals[1][0] > vals[0][0], f"n={n}: minimizer not unique!"
    print("[OK] Verified exact unique minimizers for all rooted trees on n = 1..6 (values 1,1,1,2,12,112).")

    # 2. Verify planted-tree ratios at n = 7 for all s in {2, 3, 4, 5}
    expected_min_ratios = {
        2: Fraction(7, 6),
        3: Fraction(7, 5),
        4: Fraction(11, 5),
        5: Fraction(286, 45),
    }
    for s in [2, 3, 4, 5]:
        ts = gen_rooted_trees(s)
        ratios = []
        for tc in ts:
            H, ml = ml_tree((tc,))
            ratio = Fraction(math.factorial(6 - s + H) * ml, math.factorial(6) * math.factorial(H))
            assert ratio > 1
            ratios.append(ratio)
        assert min(ratios) == expected_min_ratios[s], f"s={s}: min ratio {min(ratios)} != {expected_min_ratios[s]}"
    print("[OK] Verified exact planted-tree ratios at n = 7 for s = 2, 3, 4, 5 (7/6, 7/5, 11/5, 286/45).")

    # 3. Verify Lemma 1 on all rooted trees of size s = 4 and s = 5
    for s in [4, 5]:
        for tc in gen_rooted_trees(s):
            _, ml_c = ml_tree(tc)
            _, ml_p = ml_tree((tc,))
            assert ml_p >= ((s - 2) * (s + 1) // 2) * ml_c
            assert ml_p > s * ml_c
    print("[OK] Verified Lemma 1 (Planted-Tree Growth Lemma) on all rooted trees of sizes s = 4, 5.")


if __name__ == "__main__":
    main()

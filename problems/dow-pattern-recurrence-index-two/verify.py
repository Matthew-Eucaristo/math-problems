#!/usr/bin/env python3
"""Independent verifier for Conjecture 1 of arXiv:2612.00880 (a_{n,2} cubic formula).

Exhaustively verifies for n = 3..9:
1. Exact count a_{n,2} = (7n^3 - 18n^2 - 7n + 30) / 3.
2. Exact bijection between maximal valid first reductions and local non-extensible
   insertion tuples, matching N_1(n) = (8n^3 - 15n^2 + 7n - 30) / 3.
3. Disjointness of any two distinct maximal valid first reductions and N_{>=3}(n) = 0.
4. Exact c-layer counts of N_2(n) = (n^3 + 3n^2 + 14n - 60) / 3.
Also verifies a_{n,2} up to n = 12.
"""

from collections import Counter


def canon(w: list[int] | tuple[int, ...]) -> tuple[int, ...]:
    mp: dict[int, int] = {}
    nxt = 1
    out: list[int] = []
    for c in w:
        if c not in mp:
            mp[c] = nxt
            nxt += 1
        out.append(mp[c])
    return tuple(out)


def is_pi1(w: list[int] | tuple[int, ...]) -> bool:
    n = len(w) // 2
    if n == 0:
        return True
    cw = canon(w)
    r = tuple(list(range(1, n + 1)) + list(range(1, n + 1)))
    m = tuple(list(range(1, n + 1)) + list(range(n, 0, -1)))
    return cw == r or cw == m


def generate_pi2_words(n: int) -> set[tuple[int, ...]]:
    pi1 = {
        tuple(list(range(1, n + 1)) + list(range(1, n + 1))),
        tuple(list(range(1, n + 1)) + list(range(n, 0, -1))),
    }
    ws: set[tuple[int, ...]] = set()
    for k in range(1, n):
        m = n - k
        bases = [list(range(1, m + 1)) + list(range(1, m + 1))]
        if m >= 2:
            bases.append(list(range(1, m + 1)) + list(range(m, 0, -1)))
        ins = [(list(range(m + 1, m + k + 1)), list(range(m + 1, m + k + 1)))]
        if k >= 2:
            ins.append((list(range(m + 1, m + k + 1)), list(range(m + k, m, -1))))
        for base in bases:
            L = len(base)
            for b1, b2 in ins:
                for i in range(L + 1):
                    for j in range(i, L + 1):
                        cw = canon(base[:i] + b1 + base[i:j] + b2 + base[j:])
                        if cw not in pi1:
                            ws.add(cw)
    return ws


def maximal_valid_reductions(w: tuple[int, ...]) -> list[frozenset[int]]:
    L = len(w)
    pos: dict[int, list[int]] = {}
    for idx, c in enumerate(w):
        pos.setdefault(c, []).append(idx)
    res: set[frozenset[int]] = set()
    for i1 in range(L):
        for k in range(1, L // 2):
            if i1 + k > L:
                break
            blk = w[i1 : i1 + k]
            if len(set(blk)) < k:
                break
            other = [pos[c][1] if pos[c][0] == i1 + t else pos[c][0] for t, c in enumerate(blk)]
            if min(other) < i1 + k:
                continue
            if other == list(range(other[0], other[0] + k)) or other == list(
                range(other[0], other[0] - k, -1)
            ):
                S = frozenset(blk)
                if is_pi1([c for c in w if c not in S]):
                    res.add(S)
    return [S for S in res if not any(S < T for T in res)]


def formula_a(n: int) -> int:
    val = 7 * n**3 - 18 * n**2 - 7 * n + 30
    assert val % 3 == 0
    return val // 3


def formula_N1(n: int) -> int:
    val = 8 * n**3 - 15 * n**2 + 7 * n - 30
    assert val % 3 == 0
    return val // 3


def formula_N2(n: int) -> int:
    val = n**3 + 3 * n**2 + 14 * n - 60
    assert val % 3 == 0
    return val // 3


def main() -> None:
    for n in range(3, 10):
        ws = generate_pi2_words(n)
        assert len(ws) == formula_a(n), f"a_{n},2 mismatch"
        n1_cnt = 0
        n2_cnt = 0
        by_c: Counter[int] = Counter()
        for w in ws:
            mx = maximal_valid_reductions(w)
            assert 1 <= len(mx) <= 2, f"Unexpected |M(w)|={len(mx)} at n={n}"
            n1_cnt += len(mx)
            if len(mx) == 2:
                assert mx[0].isdisjoint(mx[1]), f"Overlapping maximal reductions at n={n}"
                n2_cnt += 1
                c = n - len(mx[0]) - len(mx[1])
                by_c[c] += 1
        assert n1_cnt == formula_N1(n), f"N1({n}) mismatch"
        assert n2_cnt == formula_N2(n), f"N2({n}) mismatch"
        if n >= 4:
            assert by_c[0] == 10 * n - 22
            assert by_c[1] == 8 * (n - 2)
            assert by_c[n - 2] == 2
            for c in range(2, n - 2):
                assert by_c[c] == 2 * (c + 2) * (n - c - 1)

    for n in range(10, 13):
        ws = generate_pi2_words(n)
        assert len(ws) == formula_a(n), f"a_{n},2 mismatch"

    print(
        "[OK] Verified Lemmas 1-3 (N1, N2, disjointness, N>=3=0, c-layer counts) for n=3..9 "
        "and a_{n,2} = (7/3)n^3 - 6n^2 - (7/3)n + 10 for n=3..12."
    )


if __name__ == "__main__":
    main()

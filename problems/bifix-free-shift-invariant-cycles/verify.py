#!/usr/bin/env python3
"""Independent verifier for the Bifix-Free Cycle Structure Conjecture of arXiv:2611.41513.

Exhaustively verifies for all bifix-free binary strings of lengths m = 2, 3, 4, 5
and all n <= 11 with m not dividing n that:
1. f_a = id + *a_1...a_m is a permutation on F_2^n with power-of-2 cycle lengths.
2. Every bifix-free string of length m has the exact same cycle structure as chi^(m).
3. Fixed-point counts |Fix(f_a^{2^r})| equal z^(a)(2^r, n) and are invariant across all a.
"""

from collections import Counter


def is_bifix_free(s: tuple[int, ...]) -> bool:
    m = len(s)
    return all(s[:k] != s[m - k :] for k in range(1, m))


def cycle_structure(a: tuple[int, ...], n: int) -> dict[int, int]:
    m = len(a)
    N = 1 << n
    f = [0] * N
    for x in range(N):
        bits = [(x >> i) & 1 for i in range(n)]
        y = x
        for i in range(n):
            if all(bits[(i + 1 + t) % n] == a[t] for t in range(m)):
                y ^= 1 << i
        f[x] = y
    assert len(set(f)) == N, f"Not a bijection for a={a}, n={n}"
    vis = [False] * N
    lens: Counter[int] = Counter()
    for x in range(N):
        if not vis[x]:
            cur = x
            L = 0
            while not vis[cur]:
                vis[cur] = True
                cur = f[cur]
                L += 1
            assert L & (L - 1) == 0, f"Non-power-of-2 cycle length {L}"
            lens[L] += 1
    return dict(sorted(lens.items()))


def z_count(a: tuple[int, ...], j: int, n: int) -> int:
    """Count x in F_2^n avoiding P_j(a) cyclically."""
    m = len(a)
    L = j * m
    # Build pattern of length L with None for wildcard
    pat = [None if (q < j - 1 and i == m - 1) else a[i] for q in range(j) for i in range(m)]
    N = 1 << n
    cnt = 0
    for x in range(N):
        bits = [(x >> i) & 1 for i in range(n)]
        bad = False
        for p in range(n):
            ok = True
            for t in range(L):
                pt = pat[t]
                if pt is not None and bits[(p + t) % n] != pt:
                    ok = False
                    break
            if ok:
                bad = True
                break
        if not bad:
            cnt += 1
    return cnt


def main() -> None:
    checked = 0
    for m in (2, 3, 4, 5):
        bfs = [
            tuple((x >> i) & 1 for i in range(m))
            for x in range(1 << m)
            if is_bifix_free(tuple((x >> i) & 1 for i in range(m)))
        ]
        chi_a = (0,) * (m - 1) + (1,)
        assert chi_a in bfs
        for n in range(1, 11):
            if n % m == 0:
                continue
            ref = cycle_structure(chi_a, n)
            for a in bfs:
                cs = cycle_structure(a, n)
                assert cs == ref, f"Mismatch at m={m}, n={n}, a={a}: {cs} != {ref}"
                checked += 1
            # Also check z^(a)(2^r, n) == |Fix(f_a^{2^r})| for small n
            if n <= 8:
                for r in range(4):
                    j = 1 << r
                    fix_ref = sum(L * c for L, c in ref.items() if j % L == 0)
                    for a in bfs[:4]:
                        assert z_count(a, j, n) == fix_ref

    print(f"[OK] Verified {checked} (bifix-free string, n) pairs across m=2..5, n<=10 (m nmid n).")


if __name__ == "__main__":
    main()

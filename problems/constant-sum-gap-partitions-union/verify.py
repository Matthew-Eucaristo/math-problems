#!/usr/bin/env python3
"""Independent verification for arXiv:2611.06417 (bivariate, union, bijection, and relaxed-center GFs)."""


def gen_partitions(n: int, max_part: int | None = None) -> list[tuple[int, ...]]:
    """Generate all integer partitions of n in nondecreasing order."""
    if max_part is None:
        max_part = n
    res: list[tuple[int, ...]] = []

    def bt(rem: int, lo: int, cur: list[int]) -> None:
        if rem == 0:
            res.append(tuple(cur))
            return
        for p in range(lo, rem + 1):
            cur.append(p)
            bt(rem - p, p, cur)
            cur.pop()

    bt(n, 1, [])
    return res


def poly_mul(a: list[int], b: list[int], N: int) -> list[int]:
    c = [0] * (N + 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j in range(min(len(b), N + 1 - i)):
            c[i + j] += ai * b[j]
    return c


def poly_inv_1_minus_qk(a: list[int], k: int, N: int) -> list[int]:
    """Divide power series a(q) by (1 - q^k) up to degree N."""
    res = list(a)
    for i in range(k, N + 1):
        res[i] += res[i - k]
    return res


def union_gf_formula(N: int) -> list[int]:
    """Compute exact coefficients of sum_{lambda in P_all} q^{|lambda|} via Theorem 1(3)."""
    ans = [0] * (N + 1)
    # 1-part partitions: q / (1 - q)
    for n in range(1, N + 1):
        ans[n] += 1

    # Odd lengths 2m+1, m >= 1
    m = 1
    while 2 * m + 1 <= N:
        # inner sum over S subset {1..m}: (-1)^|S| q^{sigma(S)} / (1 - q^{m(m+1)/2 + sigma(S)})
        tri = m * (m + 1) // 2
        inner = [0] * (N + 1)
        for mask in range(1 << m):
            sign = -1 if (mask.bit_count() & 1) else 1
            sig = sum(2 * j + 1 for j in range(m) if (mask >> j) & 1)
            step = tri + sig
            if sig <= N:
                for exp in range(sig, N + 1, step):
                    inner[exp] += sign
        # multiply by q^{2m+1} / (q; q^2)_{m+1}
        shifted = [0] * (2 * m + 1) + inner[: N + 1 - (2 * m + 1)]
        for j in range(m + 1):
            shifted = poly_inv_1_minus_qk(shifted, 2 * j + 1, N)
        for n in range(N + 1):
            ans[n] += shifted[n]
        m += 1

    # Even lengths 2m, m >= 1
    m = 1
    while 2 * m <= N:
        # inner sum over S subset {1..m-1}: (-1)^|S| q^{2 sum j} / (1 - q^{m^2 + 4 sum j})
        inner = [0] * (N + 1)
        for mask in range(1 << (m - 1)):
            sign = -1 if (mask.bit_count() & 1) else 1
            tau = sum(2 * (j + 1) for j in range(m - 1) if (mask >> j) & 1)
            step = m * m + 2 * tau
            if tau <= N:
                for exp in range(tau, N + 1, step):
                    inner[exp] += sign
        shifted = [0] * (2 * m) + inner[: N + 1 - 2 * m]
        for j in range(1, m + 1):
            shifted = poly_inv_1_minus_qk(shifted, 2 * j, N)
        for n in range(N + 1):
            ans[n] += shifted[n]
        m += 1

    return ans


def relaxed_even_gf_formula(C: int, N: int) -> list[int]:
    """Theorem 3 GF for relaxed-center even partitions across all m >= 1."""
    ans = [0] * (N + 1)
    m = 1
    while 2 * m <= N:
        shift = 2 * m + C * m * (m - 1) // 2
        if shift > N:
            break
        poly = [0] * (N + 1)
        poly[shift] = 1
        for j in range(1, m):
            # multiply by (1 - q^{2(C+1)j})
            deg = 2 * (C + 1) * j
            npoly = list(poly)
            for i in range(deg, N + 1):
                npoly[i] -= poly[i - deg]
            poly = npoly
        poly = poly_inv_1_minus_qk(poly, m, N)
        for j in range(1, m + 1):
            poly = poly_inv_1_minus_qk(poly, 2 * j, N)
        for n in range(N + 1):
            ans[n] += poly[n]
        m += 1
    return ans


def main() -> None:
    N = 24
    formula_union = union_gf_formula(N)
    relaxed_formulas = {C: relaxed_even_gf_formula(C, N) for C in range(5)}

    for n in range(1, N + 1):
        parts = gen_partitions(n)
        direct_union = 0
        direct_relaxed = {C: 0 for C in range(5)}
        for lam in parts:
            k = len(lam)
            if k == 1:
                direct_union += 1
                continue
            gaps = [lam[i + 1] - lam[i] for i in range(k - 1)]
            C0 = gaps[0] + gaps[-1]
            if all(gaps[i] + gaps[k - 2 - i] == C0 for i in range(k - 1)):
                direct_union += 1
                # Also verify Theorem 2 bijection weight identity!
                if k % 2 == 1:
                    m = (k - 1) // 2
                    mu_weight = k * lam[0] + sum((2 * j - 1) * gaps[m - j] for j in range(1, m + 1))
                    M = max(gaps[:m])
                    s = C0 - M
                    assert s >= 0 and mu_weight + (M + s) * (m * (m + 1) // 2) == n
                else:
                    m = k // 2
                    assert C0 % 2 == 0
                    D = C0 // 2
                    mu_weight = k * lam[0] + sum(2 * j * gaps[m - 1 - j] for j in range(1, m))
                    M = max(gaps[: m - 1]) if m > 1 else 0
                    s = D - ((M + 1) // 2)
                    assert s >= 0 and mu_weight + (((M + 1) // 2) + s) * (m * m) == n
            if k % 2 == 0:
                m = k // 2
                if m == 1:
                    for C in range(5):
                        direct_relaxed[C] += 1
                else:
                    Cr = gaps[0] + gaps[-1]
                    if Cr in direct_relaxed and all(gaps[i] + gaps[k - 2 - i] == Cr for i in range(m - 1)):
                        direct_relaxed[Cr] += 1
        assert direct_union == formula_union[n], f"Union mismatch at n={n}: {direct_union} vs {formula_union[n]}"
        for C in range(5):
            assert direct_relaxed[C] == relaxed_formulas[C][n], (
                f"Relaxed mismatch at C={C}, n={n}: {direct_relaxed[C]} vs {relaxed_formulas[C][n]}"
            )

    print(f"[OK] Verified Theorems 1-3 against exhaustive partition enumeration for all n=1..{N}.")


if __name__ == "__main__":
    main()

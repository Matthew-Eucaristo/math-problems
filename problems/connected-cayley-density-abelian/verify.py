#!/usr/bin/env python3
"""Independent verification for the Open Problem of arXiv:2611.26732."""

from fractions import Fraction


def c_P_formula(p: int, u: int, v: int, r: int, h: int) -> int:
    if h == 0:
        return p**r
    return p**r + (p - 1) * (p ** (r - 1)) * sum(p ** (min(k, u) + k) for k in range(1, h + 1))


def count_elements_r_h(p: int, u: int, v: int, r: int, h: int) -> int:
    def M(rr: int, hh: int) -> int:
        if rr < 0:
            return 0
        return p ** (min(rr, max(0, u - hh)) + min(rr, max(0, v - hh)))

    return M(r, h) - M(r - 1, h) - M(r, h + 1) + M(r - 1, h + 1)


def rho_gen_formula(p: int, u: int, v: int, q: int, a: int) -> Fraction:
    pu_pv = p ** (u + v)
    qa = q**a
    if p == 2 and u == 1 and v == 1:
        bases = [(2, 4)]
    elif p == 2 and u == 1 and v >= 2:
        bases = [(3, 2 + 2 * (2**v)), (4, 4 * (2**v))]
    else:
        bases = [(4, 4 * (p**v))]

    weights: dict[int, int] = {}
    for h in range(1, v):
        for r in range(1, v - h + 1):
            cnt = count_elements_r_h(p, u, v, r, h)
            if cnt > 0:
                w = c_P_formula(p, u, v, r, h)
                weights[w] = weights.get(w, 0) + cnt
    levels = sorted(weights.items(), reverse=True)

    best = Fraction(0)
    for s0, W0 in bases:
        sz = (qa - 1) + s0
        wsum = (qa - 1) * pu_pv + W0
        best = max(best, Fraction(wsum, pu_pv * sz))
        for w, m in levels:
            sz += m
            wsum += w * m
            best = max(best, Fraction(wsum, pu_pv * sz))
    return best


def verify_c_P_direct(p: int, u: int, v: int) -> None:
    pu, pv = p**u, p**v
    elems = [(x, y) for x in range(pu) for y in range(pv)]
    cyc = {}
    for g in elems:
        s = set()
        cur = (0, 0)
        while cur not in s:
            s.add(cur)
            cur = ((cur[0] + g[0]) % pu, (cur[1] + g[1]) % pv)
        cyc[g] = s

    def vp(n: int) -> int:
        c = 0
        while n % p == 0:
            n //= p
            c += 1
        return c

    counts_rh: dict[tuple[int, int], int] = {}
    for t in elems:
        if t == (0, 0):
            continue
        direct = sum(
            1
            for g in elems
            if cyc[g] <= cyc[((g[0] + t[0]) % pu, (g[1] + t[1]) % pv)]
            or cyc[((g[0] + t[0]) % pu, (g[1] + t[1]) % pv)] <= cyc[g]
        )
        # order = p^r
        ord_t = len(cyc[t])
        r = 0
        tmp = ord_t
        while tmp > 1:
            tmp //= p
            r += 1
        # p-height h = max k s.t. t in p^k P
        hx = vp(t[0]) if t[0] != 0 else v
        hy = vp(t[1]) if t[1] != 0 else v
        h = min(hx, hy)
        assert direct == c_P_formula(p, u, v, r, h), f"c_P mismatch at {(p,u,v)}, t={t}"
        counts_rh[(r, h)] = counts_rh.get((r, h), 0) + 1
    for (r, h), cnt in counts_rh.items():
        assert cnt == count_elements_r_h(p, u, v, r, h)


def rho_gen_bruteforce_dp(p: int, u: int, v: int, q: int, a: int) -> Fraction:
    pu, pv, qa = p**u, p**v, q**a
    N = pu * pv * qa
    elems = [(x, y, z) for x in range(pu) for y in range(pv) for z in range(qa)]
    idx = {e: i for i, e in enumerate(elems)}
    cyc = []
    for e in elems:
        s = set()
        cur = (0, 0, 0)
        while cur not in s:
            s.add(cur)
            cur = ((cur[0] + e[0]) % pu, (cur[1] + e[1]) % pv, (cur[2] + e[2]) % qa)
        cyc.append(s)
    seen = {0}
    orbits = []
    for i in range(1, N):
        if i in seen:
            continue
        e = elems[i]
        ne = ((-e[0]) % pu, (-e[1]) % pv, (-e[2]) % qa)
        j = idx[ne]
        orb = (i,) if i == j else (i, j)
        seen.update(orb)
        w = sum(
            1
            for gi, g in enumerate(elems)
            if cyc[gi] <= cyc[idx[((g[0] + e[0]) % pu, (g[1] + e[1]) % pv, (g[2] + e[2]) % qa)]]
            or cyc[idx[((g[0] + e[0]) % pu, (g[1] + e[1]) % pv, (g[2] + e[2]) % qa)]] <= cyc[gi]
        )
        orbits.append((orb, w))
    dp = {(frozenset([0]), 0): 0}
    for orb, w in orbits:
        elen = len(orb)
        wadd = w * elen
        e = elems[orb[0]]
        ndp = dict(dp)
        for (H, sz), val in dp.items():
            if orb[0] in H:
                nH = H
            else:
                nH_set = set(H)
                queue = list(H)
                while queue:
                    x = elems[queue.pop()]
                    nx_i = idx[((x[0] + e[0]) % pu, (x[1] + e[1]) % pv, (x[2] + e[2]) % qa)]
                    if nx_i not in nH_set:
                        nH_set.add(nx_i)
                        queue.append(nx_i)
                nH = frozenset(nH_set)
            key = (nH, sz + elen)
            if val + wadd > ndp.get(key, -1):
                ndp[key] = val + wadd
        dp = ndp
    full = frozenset(range(N))
    return max(Fraction(val, N * sz) for (H, sz), val in dp.items() if H == full and sz > 0)


def main() -> None:
    for p, u, v in [(2, 1, 1), (2, 1, 2), (2, 1, 3), (2, 2, 2), (2, 2, 3), (3, 1, 1), (3, 1, 2), (3, 2, 2), (5, 1, 2)]:
        verify_c_P_direct(p, u, v)
    print("[OK] Verified Theorem 1 (c_P(t) and N(r,h)) against direct group enumeration on 9 p-groups.")

    for params in [(2, 1, 1, 3, 1), (2, 1, 2, 3, 1), (2, 1, 1, 5, 1), (3, 1, 1, 2, 1), (2, 1, 1, 3, 2), (2, 1, 2, 5, 1)]:
        f_val = rho_gen_formula(*params)
        bf_val = rho_gen_bruteforce_dp(*params)
        assert f_val == bf_val, f"Mismatch at {params}: {f_val} vs {bf_val}"
    print("[OK] Verified Theorem 3 against exhaustive inverse-orbit DP on 6 product groups.")


if __name__ == "__main__":
    main()

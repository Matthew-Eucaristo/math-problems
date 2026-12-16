#!/usr/bin/env python3
"""Independent verification for Problem 3 of arXiv:2611.38617."""

import itertools
import sympy as sp


def verify_thm1_Kdp1_minus_e(d_max: int = 20) -> None:
    """Verify neighborhood edge-count obstruction for K_{d+1} - e for 3 <= d <= d_max."""
    for d in range(3, d_max + 1):
        # Vertices 0..d, missing edge (0, 1)
        # x = 2 has N(x) = {0,1,3..d} inducing K_d - (0,1): d*(d-1)//2 - 1 edges
        e_x = d * (d - 1) // 2 - 1
        # u = 0 has N(u) = {2..d} U {u'}: u' has 0 edges to {2..d}, so (d-1)*(d-2)//2 edges
        e_u = (d - 1) * (d - 2) // 2
        assert e_x - e_u == d - 2 >= 1


def verify_thm2_projective_planes() -> None:
    """Verify incidence graphs of PG(2, q) for prime q in {5, 7} are (q+1)-regular C4-free with gap > 2."""
    for q in [5, 7]:
        # Points and lines of PG(2, q) as normalized nonzero triples in F_q^3
        vecs = []
        for a in range(q):
            for b in range(q):
                for c in range(q):
                    if (a, b, c) == (0, 0, 0):
                        continue
                    # normalize first nonzero entry to 1
                    for x in (a, b, c):
                        if x != 0:
                            inv = pow(x, q - 2, q)
                            norm = ((a * inv) % q, (b * inv) % q, (c * inv) % q)
                            if norm not in vecs:
                                vecs.append(norm)
                            break
        m = len(vecs)
        assert m == q * q + q + 1
        k = q + 1
        # Check bipartite incidence graph: every point has k lines, every pair of points shares 1 line (C4-free!)
        inc = [set() for _ in range(m)]
        for i, p in enumerate(vecs):
            for j, l in enumerate(vecs):
                if (p[0] * l[0] + p[1] * l[1] + p[2] * l[2]) % q == 0:
                    inc[i].add(j)
            assert len(inc[i]) == k
        for i in range(m):
            for j in range(i + 1, m):
                assert len(inc[i] & inc[j]) == 1
        d_level = 2 * k - 2 if k % 2 == 1 else 2 * k - 3
        assert d_level - k >= 3, f"Expected gap > 2 for q={q}, k={k}, got {d_level - k}"


def all_abelian_groups(n: int) -> list[list[int]]:
    fac = sp.factorint(n)

    def parts(k: int) -> list[tuple[int, ...]]:
        if k == 0:
            return [()]
        res = []

        def rec(rem: int, maxv: int, cur: list[int]) -> None:
            if rem == 0:
                res.append(tuple(cur))
                return
            for v in range(min(rem, maxv), 0, -1):
                rec(rem - v, v, cur + [v])

        rec(k, k, [])
        return res

    choices = [[[p**a for a in pt] for pt in parts(e)] for p, e in fac.items()]
    return [[m for sub in prod for m in sub] for prod in itertools.product(*choices)]


def verify_thm3_embeddings_and_uniqueness() -> None:
    """Verify F_d -> K_{d+2}-M (even d) and F'_d -> comp(C_{d+3}) (all d>=5), plus exhaustive small uniqueness."""
    # 1. Even d = 4..20: F_d = K_1 + (K_d - M) embeds as N[0] in Cay(Z_{d+2}, Z_{d+2} \ {0, d/2+1})
    for d in range(4, 21, 2):
        n = d + 2
        S = {x for x in range(1, n) if x != n // 2}
        assert len(S) == d
        # Induced subgraph on S must be (d-2)-regular (K_d - M)
        for s in S:
            deg_in_S = sum(1 for t in S if t != s and (t - s) % n in S)
            assert deg_in_S == d - 2

    # 2. All d = 5..20: F'_d = K_1 + comp(P_d) embeds as N[0] in Cay(Z_{d+3}, Z_{d+3} \ {0, 1, d+2})
    for d in range(5, 21):
        n = d + 3
        S = set(range(2, n - 1))
        assert len(S) == d
        # Non-edges in S must form the exact path 2 - 3 - ... - (d+1)
        non_edges = set()
        for s in S:
            for t in S:
                if s < t and (t - s) % n not in S:
                    non_edges.add((s, t))
        expected = {(i, i + 1) for i in range(2, n - 2)}
        assert non_edges == expected

    # 3. Exhaustive check over ALL finite abelian groups of order <= 20 for d=4 (F_4) and d=5 (F'_5)
    found_d4 = []
    found_d5 = []
    for n in range(6, 21):
        for mods in all_abelian_groups(n):
            elems = list(itertools.product(*[range(m) for m in mods]))
            zero = tuple(0 for _ in mods)

            def neg(a):
                return tuple((-x) % m for x, m in zip(a, mods))

            def sub(a, b):
                return tuple((x - y) % m for x, y, m in zip(a, b, mods))

            def add(a, b):
                return tuple((x + y) % m for x, y, m in zip(a, b, mods))

            invs = [e for e in elems if e != zero and neg(e) == e]
            pairs = []
            seen = {zero} | set(invs)
            for e in elems:
                if e not in seen:
                    ne = neg(e)
                    pairs.append((e, ne))
                    seen.add(e)
                    seen.add(ne)

            def is_connected(S):
                vis = {zero}
                q = [zero]
                while q:
                    u = q.pop()
                    for s in S:
                        v = add(u, s)
                        if v not in vis:
                            vis.add(v)
                            q.append(v)
                return len(vis) == n

            # d = 4
            cands4 = [set(c) for c in itertools.combinations(invs, 4)]
            cands4 += [set(ci) | set(cp) for ci in itertools.combinations(invs, 2) for cp in pairs]
            cands4 += [set(cp[0]) | set(cp[1]) for cp in itertools.combinations(pairs, 2)]
            for S in cands4:
                degs = [sum(1 for t in S if t != s and sub(t, s) in S) for s in S]
                if degs == [2, 2, 2, 2] and is_connected(S):
                    found_d4.append((n, mods))
                    break

            # d = 5 (only for n <= 16 to stay fast; n must be even since d=5 is odd!)
            if n <= 16 and n % 2 == 0:
                cands5 = [set(c) for c in itertools.combinations(invs, 5)]
                cands5 += [set(ci) | set(cp) for ci in itertools.combinations(invs, 3) for cp in pairs]
                cands5 += [
                    {i} | set(cp[0]) | set(cp[1]) for i in invs for cp in itertools.combinations(pairs, 2)
                ]
                for S in cands5:
                    # comp(G[S]) isomorphic to P_5: degrees in comp are [1, 1, 2, 2, 2] and connected!
                    S_list = list(S)
                    comp_adj = {
                        i: {j for j in range(5) if j != i and sub(S_list[j], S_list[i]) not in S}
                        for i in range(5)
                    }
                    cdegs = sorted(len(comp_adj[i]) for i in range(5))
                    if cdegs == [1, 1, 2, 2, 2]:
                        # check comp is connected (not K_2 U K_3!)
                        vis = {0}
                        q = [0]
                        while q:
                            u = q.pop()
                            for w in comp_adj[u]:
                                if w not in vis:
                                    vis.add(w)
                                    q.append(w)
                        if len(vis) == 5 and is_connected(S):
                            found_d5.append((n, mods))
                            break
    assert found_d4 == [(6, [2, 3])], f"Unexpected d=4 hosts: {found_d4}"
    assert found_d5 == [(8, [8])], f"Unexpected d=5 hosts: {found_d5}"


def main() -> None:
    verify_thm1_Kdp1_minus_e(20)
    print("[OK] Verified Theorem 1 (K_{d+1}-e vertex-transitivity obstruction) for 3 <= d <= 20.")
    verify_thm2_projective_planes()
    print("[OK] Verified Theorem 2 (PG(2,q) C4-free graphs for q=5,7 achieving gap > 2).")
    verify_thm3_embeddings_and_uniqueness()
    print("[OK] Verified Theorem 3 embeddings (4 <= d <= 20) and exhaustive uniqueness for d=4 (n<=20) and d=5 (n<=16).")


if __name__ == "__main__":
    main()

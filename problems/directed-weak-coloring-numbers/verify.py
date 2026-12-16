#!/usr/bin/env python3
"""
Exact zero-dependency verifier for directed generalized coloring numbers
from Li, Nesetril, and Yang (arXiv:2611.33681, Section 3.2):
  - Theorem 1: Disproof of the wcol_k parts of Problems 3.5 and 3.6 on paths P_n.
  - Theorem 2: Affirmative resolution of Problems 3.5 and 3.6 for k = 1.
"""
from itertools import permutations, product


def reach_sizes_bruteforce(n, out_adj, in_adj, order, k, weak=False, both=False):
    """Exact max_y |R_{D, order}(y)| directly from the definitions in arXiv:2611.33681."""
    pos = [0] * n
    for idx, v in enumerate(order):
        pos[v] = idx
    mx = 0
    for y in range(n):
        py = pos[y]
        reached = {y}

        def explore(adj):
            if not weak:
                # Strongly (k, +/-)-reachable: path of length <= k from y to x <=_sigma y
                # with all internal vertices z >_sigma y.
                frontier = {y}
                vis_int = {y}
                for _ in range(k):
                    nxt = set()
                    for u in frontier:
                        for w in adj[u]:
                            if pos[w] <= py:
                                reached.add(w)
                            elif w not in vis_int:
                                vis_int.add(w)
                                nxt.add(w)
                    frontier = nxt
                    if not frontier:
                        break
            else:
                # Weakly (k, +/-)-reachable: path of length <= k from y to x <=_sigma y
                # with all vertices z on the path satisfying z >=_sigma x.
                for x in range(n):
                    px = pos[x]
                    if px >= py or x in reached:
                        continue
                    vis = {y}
                    fr = [y]
                    found = False
                    for _ in range(k):
                        nfr = []
                        for u in fr:
                            for w in adj[u]:
                                if w == x:
                                    found = True
                                    break
                                if pos[w] >= px and w not in vis:
                                    vis.add(w)
                                    nfr.append(w)
                            if found:
                                break
                        if found or not nfr:
                            break
                        fr = nfr
                    if found:
                        reached.add(x)

        explore(out_adj)
        if both:
            explore(in_adj)
        if len(reached) > mx:
            mx = len(reached)
    return mx


def exact_params_bruteforce(n, arcs, k):
    """Exact (col_k^+, col_k, wcol_k^+, wcol_k) of a digraph D by enumerating all n! orderings."""
    out_adj = [[] for _ in range(n)]
    in_adj = [[] for _ in range(n)]
    for u, v in arcs:
        out_adj[u].append(v)
        in_adj[v].append(u)
    best_cp = best_c = best_wp = best_w = n
    for order in permutations(range(n)):
        cp = reach_sizes_bruteforce(n, out_adj, in_adj, order, k, weak=False, both=False)
        if cp < best_cp:
            best_cp = cp
        c = reach_sizes_bruteforce(n, out_adj, in_adj, order, k, weak=False, both=True)
        if c < best_c:
            best_c = c
        wp = reach_sizes_bruteforce(n, out_adj, in_adj, order, k, weak=True, both=False)
        if wp < best_wp:
            best_wp = wp
        w = reach_sizes_bruteforce(n, out_adj, in_adj, order, k, weak=True, both=True)
        if w < best_w:
            best_w = w
    return best_cp, best_c, best_wp, best_w


def exact_col_dp(n, arcs, k, both=False):
    """Independent O(2^n * n^2) subset DP for strong directed k-coloring numbers."""
    out_mask = [0] * n
    in_mask = [0] * n
    for u, v in arcs:
        out_mask[u] |= 1 << v
        in_mask[v] |= 1 << u
    full = (1 << n) - 1
    dp = [n + 1] * (1 << n)
    dp[0] = 0
    for U in range(full):
        cur_best = dp[U]
        if cur_best > n:
            continue
        rem = full ^ U
        x = rem
        while x:
            lsb = x & -x
            y = lsb.bit_length() - 1
            x ^= lsb
            R = rem ^ lsb

            def reach(adj):
                reached = 0
                frontier = adj[y]
                reached |= frontier & U
                vis_int = frontier & R
                cur_f = vis_int
                for _ in range(k - 1):
                    if not cur_f:
                        break
                    nxt = 0
                    cf = cur_f
                    while cf:
                        lb = cf & -cf
                        u = lb.bit_length() - 1
                        cf ^= lb
                        nxt |= adj[u]
                    reached |= nxt & U
                    new_int = (nxt & R) & ~vis_int
                    vis_int |= new_int
                    cur_f = new_int
                return reached

            r = reach(out_mask)
            if both:
                r |= reach(in_mask)
            val = 1 + r.bit_count()
            if cur_best > val:
                val = cur_best
            nU = U | lsb
            if val < dp[nU]:
                dp[nU] = val
    return dp[full]


def exact_wcol_inf_path_dp(n):
    """Exact wcol_{n-1}(P_n) via interval DP (independent of the closed form floor(log2 n) + 1)."""
    # For a path of length m, choosing the first vertex i in 0..m-1 splits into subpaths of lengths i and m-1-i.
    dp = [0] * (n + 1)
    dp[1] = 1
    for m in range(2, n + 1):
        dp[m] = 1 + min(max(dp[i], dp[m - 1 - i]) for i in range(m))
    return dp[n]


def verify_all():
    print("=== Verifying Theorem 1 (Paths P_n) ===")
    # 1. Exhaustive check over ALL orientations of P_4 at k=2 and P_5 at k=4
    for n, k, expected_wcol in [(4, 2, 3), (5, 4, 3)]:
        edges = [(i, i + 1) for i in range(n - 1)]
        wp_vals = set()
        max_w = 0
        for bits in product([0, 1], repeat=len(edges)):
            arcs = [(u, v) if b else (v, u) for (u, v), b in zip(edges, bits)]
            cp, c, wp, w = exact_params_bruteforce(n, arcs, k)
            assert cp == 1 and wp == 1, f"Expected col^+=wcol^+=1 on P_{n}, got {(cp, wp)}"
            assert exact_col_dp(n, arcs, k, both=False) == cp
            assert exact_col_dp(n, arcs, k, both=True) == c
            wp_vals.add(wp)
            if w > max_w:
                max_w = w
        assert wp_vals == {1}
        assert max_w == expected_wcol, f"Expected wcol_{k}(P_{n})={expected_wcol}, got {max_w}"
        print(
            f"  P_{n} (k={k}): ALL {1 << len(edges)} orientations verified: "
            f"wcol^+={max(wp_vals)}, wcol={max_w}, achieved wcol^+={sorted(wp_vals)}"
        )

    # 2. Exact directed path check for P_7 (k=6) and P_8 (k=7) via interval DP + brute force for n=7
    arcs_p7 = [(i, i + 1) for i in range(6)]
    cp7, c7, wp7, w7 = exact_params_bruteforce(7, arcs_p7, 6)
    assert (cp7, c7, wp7, w7) == (1, 2, 1, 3)
    print(f"  vec(P_7) (k=6): exact brute force wcol^+={wp7}, wcol={w7} (formula floor(log2 7)+1 = 3)")

    # 3. Verify interval DP matches floor(log2 n) + 1 for all n = 1..64
    for n in range(1, 65):
        val = exact_wcol_inf_path_dp(n)
        expected = n.bit_length()  # floor(log2 n) + 1 for n >= 1
        assert val == expected, f"Mismatch at n={n}: DP={val}, formula={expected}"
    print("  P_n (k >= n-1) for n=1..64: exact interval DP matches floor(log2 n) + 1 (e.g. P_8 -> 4, P_64 -> 7)")

    print("\n=== Verifying Theorem 2 (k = 1) ===")
    graphs = [
        ("P_4", 4, [(0, 1), (1, 2), (2, 3)]),
        ("C_5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
        ("K_4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
        ("K_{2,3}", 5, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)]),
        ("K_5", 5, [(u, v) for u in range(5) for v in range(u + 1, 5)]),
    ]
    for name, n, edges in graphs:
        cp_vals = set()
        max_c = 0
        for bits in product([0, 1], repeat=len(edges)):
            arcs = [(u, v) if b else (v, u) for (u, v), b in zip(edges, bits)]
            cp = exact_col_dp(n, arcs, 1, both=False)
            c = exact_col_dp(n, arcs, 1, both=True)
            cp_vals.add(cp)
            if c > max_c:
                max_c = c
        target = (max_c + 1) // 2
        assert max_c <= 2 * max(cp_vals)
        assert target in cp_vals, f"{name}: target {target} not in {cp_vals}"
        print(f"  {name:8s} (k=1): col_1={max_c}, ceil(col_1/2)={target}, achieved col_1^+={sorted(cp_vals)}")

    print("\nAll checks PASSED.")


if __name__ == "__main__":
    verify_all()

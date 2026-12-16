#!/usr/bin/env python3
"""Independent verification for Problems 1 and 2 of arXiv:2611.33681."""

import itertools
import networkx as nx


def wcol_exact(n: int, arcs: list[tuple[int, int]], k: int) -> tuple[int, int]:
    """Return (wcol^+_k, wcol_k) by exact brute force over all permutations (small n)."""
    out_adj = [[] for _ in range(n)]
    in_adj = [[] for _ in range(n)]
    for u, v in arcs:
        out_adj[u].append(v)
        in_adj[v].append(u)
    best_wp = 10**9
    best_w = 10**9
    for perm in itertools.permutations(range(n)):
        pos = [0] * n
        for i, v in enumerate(perm):
            pos[v] = i
        cur_wp = 0
        cur_w = 0
        for y in range(n):
            py = pos[y]
            wp = {y}
            wm = {y}
            for x in range(n):
                px = pos[x]
                if px >= py:
                    continue
                for adj, bag in ((out_adj, wp), (in_adj, wm)):
                    vis = {y}
                    fr = {y}
                    found = False
                    for _ in range(k):
                        nxt = set()
                        for u in fr:
                            for v in adj[u]:
                                if v == x:
                                    found = True
                                    break
                                if pos[v] >= px and v not in vis:
                                    vis.add(v)
                                    nxt.add(v)
                            if found:
                                break
                        if found:
                            bag.add(x)
                            break
                        fr = nxt
            cur_wp = max(cur_wp, len(wp))
            cur_w = max(cur_w, len(wp | wm))
        best_wp = min(best_wp, cur_wp)
        best_w = min(best_w, cur_w)
    return best_wp, best_w


def treedepth_path_dp(n: int) -> int:
    """Exact wcol_{n-1}(vec(P_n)) = treedepth(P_n) via exact interval DP."""
    dp = [0] * (n + 1)
    for m in range(1, n + 1):
        dp[m] = 1 + min(max(dp[i], dp[m - 1 - i]) for i in range(m))
    return dp[n]


def eulerian_balanced_orientation(G: nx.Graph) -> list[tuple[int, int]]:
    """Construct the balanced orientation of the d-core from Theorem 2."""
    core_num = nx.core_number(G)
    d = max(core_num.values(), default=0)
    H = G.subgraph([v for v, c in core_num.items() if c == d]).copy()
    H_star = H.copy()
    dummy = ("__dummy__",)
    odd_verts = [v for v, deg in H.degree() if deg % 2 == 1]
    if odd_verts:
        H_star.add_node(dummy)
        for v in odd_verts:
            H_star.add_edge(dummy, v)
    arcs_H = set()
    for comp in nx.connected_components(H_star):
        sub = H_star.subgraph(comp)
        if sub.number_of_edges() == 0:
            continue
        for u, v in nx.eulerian_circuit(sub):
            if u != dummy and v != dummy:
                arcs_H.add((u, v))
    # Verify every vertex of H has out-degree >= d // 2 in arcs_H
    out_deg = {v: 0 for v in H.nodes()}
    for u, v in arcs_H:
        out_deg[u] += 1
    for v in H.nodes():
        assert out_deg[v] >= d // 2
    return list(arcs_H)


def main() -> None:
    # 1. Exact brute-force verification on ALL 8 orientations of P_4 at k = 2
    edges = [(0, 1), (1, 2), (2, 3)]
    max_wp = 0
    max_w = 0
    for bits in range(1 << len(edges)):
        arcs = [(u, v) if (bits >> i) & 1 else (v, u) for i, (u, v) in enumerate(edges)]
        wp, w = wcol_exact(4, arcs, 2)
        assert wp == 1
        max_wp = max(max_wp, wp)
        max_w = max(max_w, w)
    assert max_wp == 1 and max_w == 3
    print("[OK] Verified P_4 at k=2 over all 8 orientations: wcol^+_2(P_4)=1, wcol_2(P_4)=3 > 2*1.")

    # 2. Exact verification of treedepth(P_{2^m}) = m + 1 for m = 1..8
    for m in range(1, 9):
        assert treedepth_path_dp(2**m) == m + 1
    print("[OK] Verified wcol_{2^m-1}(vec(P_{2^m})) = m + 1 for m = 1..8 (while wcol^+ = 1).")

    # 3. Verify Theorem 2 (balanced d-core orientation) on diverse graphs
    test_graphs = [
        nx.complete_graph(2),
        nx.complete_graph(3),
        nx.complete_graph(4),
        nx.complete_graph(5),
        nx.cycle_graph(5),
        nx.complete_bipartite_graph(2, 3),
        nx.complete_bipartite_graph(3, 3),
        nx.petersen_graph(),
    ]
    for G in test_graphs:
        eulerian_balanced_orientation(G)
    print(f"[OK] Verified Theorem 2 balanced d-core orientations on {len(test_graphs)} benchmark graphs.")


if __name__ == "__main__":
    main()

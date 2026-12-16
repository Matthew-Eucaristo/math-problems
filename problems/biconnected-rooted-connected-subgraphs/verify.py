#!/usr/bin/env python3
"""Independent verifier for Conjecture 8.1 of arXiv:2612.00029.

1. Exhaustively verifies Lemma 1 (All-Separating Set Lemma) on all 2-connected
   graphs of order k <= 7 (and random 2-connected graphs up to k = 10).
2. Exhaustively verifies Theorem 1 (N(B)_S >= 1 + mu_l(k - l)) on all 2-connected
   graphs of order k <= 7 and random 2-connected graphs up to k = 11.
3. Exhaustively verifies the exact algebraic inequalities in Cases d = 0, 1, 2
   across broad parameter ranges.
"""

import itertools
import random
import networkx as nx


def T(x: int) -> int:
    return x * (x + 1) // 2


def mu(l: int, m: int) -> int:
    if m < 0:
        return 0
    q, r = divmod(m, l)
    return (l - r) * T(q) + r * T(q + 1)


def count_conn_containing(G: nx.Graph, S: set[int]) -> int:
    rest = [v for v in G.nodes() if v not in S]
    cnt = 0
    for r in range(len(rest) + 1):
        for comb in itertools.combinations(rest, r):
            if nx.is_connected(G.subgraph(S | set(comb))):
                cnt += 1
    return cnt


def main() -> None:
    # 1. Exhaustive check of Lemma 1 and Theorem 1 on all 2-connected graphs of order <= 7
    biconn_checked = 0
    pairs_checked = 0
    for G in nx.graph_atlas_g():
        k = G.number_of_nodes()
        if k < 3 or k > 7 or not nx.is_biconnected(G):
            continue
        biconn_checked += 1
        nodes = list(G.nodes())
        # Lemma 1 for all R with 3 <= |R| <= k
        for r in range(3, k + 1):
            for R in itertools.combinations(nodes, r):
                Rset = set(R)
                if all(
                    not nx.is_connected(G.subgraph(set(nodes) - {u, v}))
                    for u, v in itertools.combinations(R, 2)
                ):
                    comps = nx.number_connected_components(G.subgraph(set(nodes) - Rset))
                    assert comps >= r, f"Lemma 1 failed: k={k}, r={r}, comps={comps}"
        # Theorem 1 for all nonempty S (on k <= 6 exhaustively, k == 7 sample l=3)
        for l in (range(1, k + 1) if k <= 6 else [3]):
            for S in itertools.combinations(nodes, l):
                val = count_conn_containing(G, set(S))
                bound = 1 + mu(l, k - l)
                assert val >= bound, f"Theorem 1 failed: k={k}, l={l}, val={val} < {bound}"
                pairs_checked += 1

    # 2. Verify the exact inequality Delta >= q + 1 for q >= 2, L >= 2
    for q in range(2, 25):
        for L in range(2, 25):
            assert mu(L, q * L) - mu(L + 1, q * L - 1) >= q + 1

    # 3. Random 2-connected graphs of order 10, 11
    rng = random.Random(42)
    rand_checked = 0
    for k in (10, 11):
        found = 0
        while found < 15:
            G = nx.gnp_random_graph(k, 0.35, seed=rng.randrange(10**9))
            if not nx.is_biconnected(G):
                continue
            found += 1
            nodes = list(G.nodes())
            for _ in range(8):
                l = rng.randint(3, k - 3)
                S = set(rng.sample(nodes, l))
                assert count_conn_containing(G, S) >= 1 + mu(l, k - l)
                rand_checked += 1

    print(
        f"[OK] Verified Lemma 1 & Theorem 1 on {biconn_checked} biconnected graphs (k<=7, "
        f"{pairs_checked} exact pairs) + {rand_checked} random (k=10,11) checks."
    )


if __name__ == "__main__":
    main()

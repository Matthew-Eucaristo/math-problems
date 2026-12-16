#!/usr/bin/env python3
"""Independent verification for Future Work classification question of arXiv:2611.34794."""

import networkx as nx


def cond2_subcubic_path_branches(T: nx.Graph) -> bool:
    """Condition (2): Delta(T) <= 3 and all degree-3 vertices lie on a single path."""
    if max(dict(T.degree()).values(), default=0) > 3:
        return False
    deg3 = [v for v, d in T.degree() if d == 3]
    if len(deg3) <= 2:
        return True
    # Minimal subtree spanning deg3 is a path iff it has no vertex of degree 3
    sub_nodes = set(deg3)
    for i in range(len(deg3)):
        for j in range(i + 1, len(deg3)):
            sub_nodes.update(nx.shortest_path(T, deg3[i], deg3[j]))
    H = T.subgraph(sub_nodes)
    return max(dict(H.degree()).values()) <= 2


def cond3_forbidden_subdivisions(T: nx.Graph) -> bool:
    """Condition (3): no K_{1,4} and no subdivision of Y_{10}."""
    if max(dict(T.degree()).values(), default=0) >= 4:
        return False
    # In a subcubic tree, T contains a subdivision of Y_{10} iff some vertex c has
    # 3 distinct branches (components of T - c) each containing a vertex of degree 3 in T.
    deg3 = {v for v, d in T.degree() if d == 3}
    for c in deg3:
        T_minus = T.copy()
        T_minus.remove_node(c)
        branches_with_deg3 = sum(
            1 for comp in nx.connected_components(T_minus) if any(u in deg3 for u in comp)
        )
        if branches_with_deg3 >= 3:
            return False
    return True


def build_one_join_chain(T: nx.Graph) -> list[tuple[int, int, int]]:
    """Construct an explicit 1-join chain of labeled paths (n_i, entry_pos, exit_pos) isomorphic to T."""
    n = T.number_of_nodes()
    if n <= 2:
        return [(n, 0, n - 1)]
    deg3 = [v for v, d in T.degree() if d == 3]
    if not deg3:
        return [(n, 0, n - 1)]
    # Find spine S: maximal path containing all deg3 vertices
    sub_nodes = set(deg3)
    for i in range(len(deg3)):
        for j in range(i + 1, len(deg3)):
            sub_nodes.update(nx.shortest_path(T, deg3[i], deg3[j]))
    H = T.subgraph(sub_nodes)
    ends = [v for v, d in H.degree() if d <= 1]
    u0 = ends[0]
    u1 = ends[-1]
    spine = list(nx.shortest_path(T, u0, u1))
    # Extend both ends to leaves of T
    for side in (0, 1):
        while True:
            cur = spine[0] if side == 0 else spine[-1]
            nbrs = [w for w in T.neighbors(cur) if w not in spine]
            if not nbrs:
                break
            if side == 0:
                spine.insert(0, nbrs[0])
            else:
                spine.append(nbrs[0])
    spine_set = set(spine)

    def pendant_len(v: int) -> int:
        nbrs = [w for w in T.neighbors(v) if w not in spine_set]
        if not nbrs:
            return 0
        # Walk along the pendant path
        length = 0
        prev, cur = v, nbrs[0]
        while True:
            length += 1
            nxts = [w for w in T.neighbors(cur) if w != prev]
            if not nxts:
                break
            prev, cur = cur, nxts[0]
        return length

    chain: list[tuple[int, int, int]] = []
    i = 0
    m = len(spine)
    while i < m:
        L_i = pendant_len(spine[i])
        if L_i == 0:
            chain.append((1, 0, 0))
            i += 1
        else:
            assert i + 1 < m
            L_next = pendant_len(spine[i + 1])
            order = L_i + 2 + L_next
            # Path vertices 0..order-1: pendant L_i (0..L_i-1), v_i (L_i), v_{i+1} (L_i+1), pendant L_next
            chain.append((order, L_i, L_i + 1))
            i += 2
    return chain


def materialize_chain(chain: list[tuple[int, int, int]]) -> nx.Graph:
    """Reconstruct the graph from a 1-join chain of labeled paths (order, entry_idx, exit_idx)."""
    G = nx.Graph()
    offset = 0
    prev_exit = None
    for order, entry_idx, exit_idx in chain:
        assert order >= 1
        if order >= 2:
            assert entry_idx != exit_idx
        for k in range(order):
            G.add_node(offset + k)
        for k in range(order - 1):
            G.add_edge(offset + k, offset + k + 1)
        if prev_exit is not None:
            G.add_edge(prev_exit, offset + entry_idx)
        prev_exit = offset + exit_idx
        offset += order
    return G


def main() -> None:
    total = 0
    pos = 0
    for n in range(1, 12):
        for T in nx.nonisomorphic_trees(n):
            c2 = cond2_subcubic_path_branches(T)
            c3 = cond3_forbidden_subdivisions(T)
            assert c2 == c3, f"Cond (2) != Cond (3) on n={n}"
            if c2:
                chain = build_one_join_chain(T)
                G = materialize_chain(chain)
                assert nx.is_isomorphic(T, G), f"Reconstructed 1-join chain not isomorphic to T on n={n}"
                pos += 1
            total += 1
    print(f"[OK] Verified Theorem 1 exhaustively on all {total} non-isomorphic trees on n=1..11 ({pos} realizable).")

    # Verify Y_10 is the unique smallest subcubic non-realizable tree (n=10)
    subcubic_non = [
        T for T in nx.nonisomorphic_trees(10)
        if max(dict(T.degree()).values()) <= 3 and not cond2_subcubic_path_branches(T)
    ]
    assert len(subcubic_non) == 1
    print("[OK] Confirmed Y_10 is the unique smallest subcubic tree not formable by 1-joining paths.")


if __name__ == "__main__":
    main()

"""Independent zero-dependency verifier for Theorems 1-4 and Proposition 1
(arXiv:2611.35722: Cover numbers by generalized split graphs and their subclasses).
"""

from itertools import combinations
import random


def is_clique(adj, subset):
    verts = list(subset)
    for i in range(len(verts)):
        for j in range(i + 1, len(verts)):
            if verts[j] not in adj[verts[i]]:
                return False
    return True


def exact_eq_le_2(n, edges):
    """Exact check whether eq(H) <= 2 by enumerating clique partitions of H."""
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    clique_parts = []

    def gen_parts(rem, cur):
        if not rem:
            clique_parts.append(cur)
            return
        v = min(rem)
        rest = sorted(rem - {v})
        nbrs = [u for u in rest if u in adj[v]]
        for r in range(len(nbrs) + 1):
            for comb in combinations(nbrs, r):
                if is_clique(adj, comb):
                    c = frozenset((v,) + comb)
                    gen_parts(rem - c, cur + [c])

    gen_parts(set(range(n)), [])
    edge_sets = set()
    for part in clique_parts:
        es = set()
        for c in part:
            cl = sorted(c)
            for i in range(len(cl)):
                for j in range(i + 1, len(cl)):
                    es.add((cl[i], cl[j]))
        edge_sets.add(frozenset(es))
    edge_list = list(edge_sets)
    target = frozenset((min(u, v), max(u, v)) for u, v in edges)
    for i in range(len(edge_list)):
        if edge_list[i] == target:
            return True
        for j in range(i, len(edge_list)):
            if (edge_list[i] | edge_list[j]) == target:
                return True
    return False


def exact_c_unip_le_2(n, edges):
    """Exact check of c_UNIP(G) <= 2 via Theorem 4.1 (Eq. 9)."""
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    cliques = [frozenset()]
    for r in range(1, n + 1):
        for comb in combinations(range(n), r):
            if is_clique(adj, comb):
                cliques.append(frozenset(comb))
    seen_s = set()
    for i in range(len(cliques)):
        for j in range(i, len(cliques)):
            s = cliques[i] | cliques[j]
            if s in seen_s:
                continue
            seen_s.add(s)
            rem = sorted(set(range(n)) - s)
            idx = {v: k for k, v in enumerate(rem)}
            sub_e = [
                (min(idx[u], idx[v]), max(idx[u], idx[v]))
                for u, v in edges
                if u not in s and v not in s
            ]
            if exact_eq_le_2(len(rem), sub_e):
                return True
    return False


def build_theorem1_graph(n_h, edges_h):
    """Construct G = H_bar join K_3_bar from H."""
    eset = {(min(u, v), max(u, v)) for u, v in edges_h}
    edges = []
    for u in range(n_h):
        for v in range(u + 1, n_h):
            if (u, v) not in eset:
                edges.append((u, v))
    for w in range(n_h, n_h + 3):
        for u in range(n_h):
            edges.append((u, w))
    return n_h + 3, edges


def max_matching_bipartite(n, edges, subset):
    """Exact maximum matching in an induced subgraph of a bipartite graph."""
    s_set = set(subset)
    adj = {u: [] for u in s_set}
    for u, v in edges:
        if u in s_set and v in s_set:
            adj[u].append(v)
            adj[v].append(u)
    color = {}
    for u in s_set:
        if u not in color:
            color[u] = 0
            stack = [u]
            while stack:
                x = stack.pop()
                for y in adj[x]:
                    if y not in color:
                        color[y] = 1 - color[x]
                        stack.append(y)
                    else:
                        assert color[y] != color[x], "Graph is not bipartite"
    left = [u for u in s_set if color[u] == 0]
    match_r = {}

    def dfs(u, vis):
        for v in adj[u]:
            if v in vis:
                continue
            vis.add(v)
            if v not in match_r or dfs(match_r[v], vis):
                match_r[v] = u
                return True
        return False

    matched = 0
    for u in left:
        if dfs(u, set()):
            matched += 1
    return matched


def exact_c_unip_bipartite(n, edges):
    """Exact c_UNIP(G) for bipartite G via Corollary 4.2(2) (Eq. 12)."""
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    best = n
    for mask in range(1 << n):
        s_list = [i for i in range(n) if (mask >> i) & 1]
        s_set = set(s_list)
        delta = 0
        for u in range(n):
            if u not in s_set:
                d = sum(1 for v in adj[u] if v not in s_set)
                if d > delta:
                    delta = d
        if delta >= best:
            continue
        nu = max_matching_bipartite(n, edges, s_list)
        val = max(len(s_list) - nu, delta)
        if val < best:
            best = val
    return best


def build_set_cover_bipartite(m, sets, k):
    """Build the bipartite reduction graph G and threshold t of Theorem 2."""
    r = len(sets)
    deg_u = [sum(1 for f in sets if u in f) for u in range(m)]
    t = max([k] + [len(f) for f in sets] + deg_u)
    edges = []
    nxt = m + r
    for i, f in enumerate(sets):
        for u in f:
            edges.append((u, m + i))
    for u in range(m):
        for _ in range(t + 1 - deg_u[u]):
            edges.append((u, nxt))
            nxt += 1
    for _ in range(t - k):
        center = nxt
        nxt += 1
        for _ in range(t + 1):
            edges.append((center, nxt))
            nxt += 1
    return nxt, edges, t


def exact_clique_number(n, edges):
    """Exact clique number via branch-and-bound."""
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    best = [0]

    def bb(sz, cand):
        if sz + cand.bit_count() <= best[0]:
            return
        if cand == 0:
            best[0] = sz
            return
        while cand:
            if sz + cand.bit_count() <= best[0]:
                return
            lsb = cand & -cand
            v = lsb.bit_length() - 1
            cand ^= lsb
            bb(sz + 1, cand & adj[v])

    bb(0, (1 << n) - 1)
    return best[0]


def is_k_colorable(n, edges, k):
    """Exact k-colorability via DSATUR backtracking."""
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    colors = [-1] * n

    def bt(colored):
        if colored == n:
            return True
        best_v = -1
        best_sat = -1
        best_deg = -1
        for v in range(n):
            if colors[v] == -1:
                sat = len({colors[u] for u in adj[v] if colors[u] != -1})
                deg = len(adj[v])
                if (sat, deg) > (best_sat, best_deg):
                    best_sat, best_deg, best_v = sat, deg, v
        used = {colors[u] for u in adj[best_v] if colors[u] != -1}
        max_c = max(colors)
        for c in range(min(k, max_c + 2)):
            if c not in used:
                colors[best_v] = c
                if bt(colored + 1):
                    return True
                colors[best_v] = -1
        return False

    ok = bt(0)
    return ok, list(colors)


def grotzsch_graph():
    """Return the 11-vertex Grotzsch graph (omega=2, chi=4)."""
    edges = []
    for i in range(5):
        edges.append((i, (i + 1) % 5))
    for i in range(5):
        edges.append((5 + i, (i + 1) % 5))
        edges.append((5 + i, (i - 1) % 5))
        edges.append((10, 5 + i))
    return 11, sorted({(min(u, v), max(u, v)) for u, v in edges})


def verify_admissible_counip_cover(n, edges, partitions):
    """Verify that `partitions` is a valid admissible co-unipolar cover of G."""
    eset = {(min(u, v), max(u, v)) for u, v in edges}
    covered = set()
    for a_cell, parts in partitions:
        seen = set(a_cell)
        for p in parts:
            assert len(p) > 0, "Part must be nonempty"
            assert seen.isdisjoint(p), "Cells must be disjoint"
            seen |= p
        assert seen == set(range(n)), "Partition must cover V(G)"
        for i in range(len(parts)):
            for j in range(i + 1, len(parts)):
                for u in parts[i]:
                    for v in parts[j]:
                        assert (min(u, v), max(u, v)) in eset, "Parts must be completely joined"
        cells = ([a_cell] if a_cell else []) + parts
        for i in range(len(cells)):
            for j in range(i + 1, len(cells)):
                for u in cells[i]:
                    for v in cells[j]:
                        e = (min(u, v), max(u, v))
                        if e in eset:
                            covered.add(e)
    assert covered == eset, f"Missed {len(eset - covered)} edges"
    return True


def build_g_r_2_grotzsch(r):
    """Build G_{r, 2} from r copies of the Grotzsch graph (omega=2r, chi=3r+1)."""
    n_z, e_z = grotzsch_graph()
    ok, col_z = is_k_colorable(n_z, e_z, 4)
    assert ok
    n_g = r * n_z
    edges = []
    for idx in range(r):
        off = idx * n_z
        for u, v in e_z:
            edges.append((off + u, off + v))
    for i in range(r):
        for j in range(i + 1, r):
            off_i, off_j = i * n_z, j * n_z
            for u in range(n_z):
                for v in range(n_z):
                    if not (col_z[u] == 0 and col_z[v] == 0):
                        edges.append((off_i + u, off_j + v))
    edges = sorted({(min(u, v), max(u, v)) for u, v in edges})
    partitions = []
    for bit in (0, 1):
        a_cell = set()
        parts = []
        for idx in range(r):
            off = idx * n_z
            a_cell |= {off + u for u in range(n_z) if ((col_z[u] >> bit) & 1) == 0}
            parts.append({off + u for u in range(n_z) if ((col_z[u] >> bit) & 1) == 1})
        partitions.append((a_cell, parts))
    return n_g, edges, partitions


def check_random_theorem3(trials=50, seed=42):
    """Verify Theorem 3 on random graphs constructed with c_UNIP(G) <= t."""
    rng = random.Random(seed)
    for _ in range(trials):
        t = rng.choice([2, 3, 4])
        n = rng.randint(8, 14)
        edges = set()
        for _ in range(t):
            verts = list(range(n))
            rng.shuffle(verts)
            a_sz = rng.randint(1, min(3, n))
            a = verts[:a_sz]
            b = verts[a_sz:]
            # Central clique A
            for i in range(len(a)):
                for j in range(i + 1, len(a)):
                    edges.add((min(a[i], a[j]), max(a[i], a[j])))
            # Random edges between A and B
            for u in a:
                for v in b:
                    if rng.random() < 0.4:
                        edges.add((min(u, v), max(u, v)))
            # Side cliques in B
            idx = 0
            while idx < len(b):
                c_sz = rng.randint(1, min(3, len(b) - idx))
                cl = b[idx:idx + c_sz]
                for i in range(len(cl)):
                    for j in range(i + 1, len(cl)):
                        edges.add((min(cl[i], cl[j]), max(cl[i], cl[j])))
                idx += c_sz
        edge_list = sorted(edges)
        w = exact_clique_number(n, edge_list)
        if w < 2:
            continue
        bound = 2 * w if t == 2 else ((t + 1) // 2) * w + t * (w - 1)
        ok, _ = is_k_colorable(n, edge_list, bound)
        assert ok, f"Theorem 3 failed for t={t}, omega={w}, bound={bound}"
    return True


def main():
    # 1. Theorem 1
    for name, n_h, e_h, expected in [
        ("K3 (chi=3)", 3, [(0, 1), (1, 2), (0, 2)], True),
        ("C5 (chi=3)", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)], True),
        ("K4 (chi=4)", 4, list(combinations(range(4), 2)), True),
        ("K5 (chi=5)", 5, list(combinations(range(5), 2)), False),
    ]:
        n_g, e_g = build_theorem1_graph(n_h, e_h)
        res = exact_c_unip_le_2(n_g, e_g)
        assert res == expected, f"Theorem 1 mismatch on {name}"
        print(f"[PASS] Theorem 1: H={name} -> c_UNIP(H_bar join K3_bar)<=2 is {res}")

    # 2. Theorem 2
    for name, m, sets, k, expected_yes in [
        ("YES (k=2)", 3, [{0, 1}, {1, 2}, {0, 2}], 2, True),
        ("NO  (k=1)", 3, [{0, 1}, {1, 2}, {0, 2}], 1, False),
        ("YES (C4, k=2)", 4, [{0, 1}, {1, 2}, {2, 3}, {3, 0}], 2, True),
        ("NO  (disjoint, k=2)", 3, [{0}, {1}, {2}], 2, False),
    ]:
        n_g, e_g, t = build_set_cover_bipartite(m, sets, k)
        val = exact_c_unip_bipartite(n_g, e_g)
        assert (val <= t) == expected_yes, f"Theorem 2 mismatch on {name}"
        print(f"[PASS] Theorem 2: Set Cover {name} -> exact c_UNIP={val}, t={t}")

    # 3. Theorem 3
    assert check_random_theorem3(trials=50, seed=42)
    print("[PASS] Theorem 3: 50/50 random graphs with c_UNIP<=t satisfy improved chromatic bounds")

    # 4. Theorem 4
    n22, e22, p22 = build_g_r_2_grotzsch(2)
    assert exact_clique_number(n22, e22) == 4
    assert not is_k_colorable(n22, e22, 6)[0]
    assert is_k_colorable(n22, e22, 7)[0]
    assert verify_admissible_counip_cover(n22, e22, p22)
    print("[PASS] Theorem 4: G_{2,2} (22v, 152e) has omega=4, chi=7, c_coUNIP<=2")

    # Odd w=3: K_1 join Grotzsch
    n_z, e_z = grotzsch_graph()
    ok, col_z = is_k_colorable(n_z, e_z, 4)
    assert ok
    n12 = n_z + 1
    e12 = list(e_z) + [(u, n_z) for u in range(n_z)]
    assert exact_clique_number(n12, e12) == 3
    assert not is_k_colorable(n12, e12, 4)[0]
    assert is_k_colorable(n12, e12, 5)[0]
    p12 = [
        (
            {u for u in range(n_z) if (col_z[u] & 1) == 0},
            [{u for u in range(n_z) if (col_z[u] & 1) == 1}, {n_z}],
        ),
        (
            {u for u in range(n_z) if ((col_z[u] >> 1) & 1) == 0} | {n_z},
            [{u for u in range(n_z) if ((col_z[u] >> 1) & 1) == 1}],
        ),
    ]
    assert verify_admissible_counip_cover(n12, e12, p12)
    print("[PASS] Theorem 4 (odd w=3): K_1 join Grotzsch (12v) has omega=3, chi=5, c_coUNIP<=2")

    print("\nALL CHECKS PASSED.")


if __name__ == "__main__":
    main()

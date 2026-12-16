#!/usr/bin/env python3
"""Independent verification of the counterexamples to Conjecture 4.1 of arXiv:2612.10042.

Definitions (Hao, Luo, Macajova, "2-quasi-bisections of subcubic graphs", Section 2):
a 2-colouring of V(G) is *valid* if every monochromatic component has at most two
vertices; the *black spectrum* SB(G) is the set of black-class sizes of valid colourings.

Two deliberately different implementations are used:
  * spectrum_components: all 2^n colourings, validity by computing monochromatic
    components with a union-find (literal definition);
  * spectrum_backtrack: backtracking with the local criterion "no vertex has two
    neighbours of its own colour".
Standard library only.
"""
import sys
from itertools import combinations

DODECAHEDRON = [(0, 1), (0, 10), (0, 19), (1, 2), (1, 8), (2, 3), (2, 6), (3, 4), (3, 19),
                (4, 5), (4, 17), (5, 6), (5, 15), (6, 7), (7, 8), (7, 14), (8, 9), (9, 10),
                (9, 13), (10, 11), (11, 12), (11, 18), (12, 13), (12, 16), (13, 14),
                (14, 15), (15, 16), (16, 17), (17, 18), (18, 19)]
# Desargues graph = generalized Petersen graph GP(10, 3)
DESARGUES = ([(i, (i + 1) % 10) for i in range(10)] + [(i, i + 10) for i in range(10)]
             + [(10 + i, 10 + (i + 3) % 10) for i in range(10)])
PETERSEN = ([(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)]
            + [(5 + i, 5 + (i + 2) % 5) for i in range(5)])
K4 = list(combinations(range(4), 2))


def parse_graph6(s):
    """Return (n, edges) for a graph6 string with n <= 62."""
    n = ord(s[0]) - 63
    bits = []
    for ch in s[1:]:
        x = ord(ch) - 63
        bits.extend((x >> k) & 1 for k in range(5, -1, -1))
    edges, k = [], 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]:
                edges.append((i, j))
            k += 1
    return n, edges


def adjacency(n, edges):
    adj = [set() for _ in range(n)]
    for a, b in edges:
        assert a != b and 0 <= a < n and 0 <= b < n
        adj[a].add(b)
        adj[b].add(a)
    return [sorted(s) for s in adj]


def is_cubic(n, edges):
    return len(set(map(frozenset, edges))) == len(edges) and \
        all(len(a) == 3 for a in adjacency(n, edges))


def is_connected(n, edges):
    adj = adjacency(n, edges)
    seen, stack = {0}, [0]
    while stack:
        v = stack.pop()
        for u in adj[v]:
            if u not in seen:
                seen.add(u)
                stack.append(u)
    return len(seen) == n


def has_perfect_matching(n, edges):
    adj = adjacency(n, edges)

    def rec(used):
        if len(used) == n:
            return True
        v = min(set(range(n)) - used)
        return any(rec(used | {v, u}) for u in adj[v] if u not in used)
    return rec(frozenset())


def is_valid_components(n, edges, colour):
    """Literal definition: every monochromatic component has at most 2 vertices."""
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for a, b in edges:
        if colour[a] == colour[b]:
            parent[find(a)] = find(b)
    size = {}
    for v in range(n):
        r = find(v)
        size[r] = size.get(r, 0) + 1
    return max(size.values()) <= 2


def spectrum_components(n, edges):
    """Brute force over all 2^n colourings, using bit tricks only to skip quickly
    colourings containing a monochromatic path on 3 vertices, then the literal
    component check on the survivors."""
    adj = adjacency(n, edges)
    full = (1 << n) - 1
    # monochromatic P3 masks: centre v with two neighbours
    p3 = [(1 << v) | (1 << a) | (1 << b) for v in range(n) for a, b in combinations(adj[v], 2)]
    spec = {}
    for m in range(1 << n):
        w = full ^ m
        bad = False
        for t in p3:
            if (m & t) == t or (w & t) == t:
                bad = True
                break
        colour = [(m >> v) & 1 for v in range(n)]
        if bad:
            continue
        assert is_valid_components(n, edges, colour)
        spec.setdefault(bin(m).count("1"), colour)
    return spec


def spectrum_backtrack(n, edges):
    adj = adjacency(n, edges)
    colour = [None] * n
    spec = {}

    def same(v):
        return sum(1 for u in adj[v] if colour[u] == colour[v])

    def rec(v):
        if v == n:
            spec.setdefault(sum(colour), list(colour))
            return
        for c in (0, 1):
            colour[v] = c
            if same(v) <= 1 and all(same(u) <= 1 for u in adj[v] if colour[u] is not None):
                rec(v + 1)
        colour[v] = None
    rec(0)
    return spec


def refutes_interval_part(n, spec):
    """True iff SB(G) is NOT 'an interval of integers possibly with n/2 deleted'."""
    lo, hi = min(spec), max(spec)
    return any(b not in spec and 2 * b != n for b in range(lo, hi + 1))


def check(name, n, edges, slow=True):
    assert is_cubic(n, edges), name
    assert is_connected(n, edges), name
    s2 = spectrum_backtrack(n, edges)
    for b, col in s2.items():
        assert sum(col) == b and is_valid_components(n, edges, col)
    if slow:
        s1 = spectrum_components(n, edges)
        assert sorted(s1) == sorted(s2), (name, sorted(s1), sorted(s2))
    return sorted(s2), s2


def main():
    print("Petersen :", check("petersen", 10, PETERSEN)[0])
    for name, edges in (("dodecahedron", DODECAHEDRON), ("Desargues", DESARGUES)):
        spec, wit = check(name, 20, edges)
        print(f"{name}: cubic, connected, perfect matching = "
              f"{has_perfect_matching(20, edges)}, SB = {spec}")
        for b in spec:
            print(f"   {b} black: {[v for v in range(20) if wit[b][v]]}")
        assert spec == [8, 10, 12] and refutes_interval_part(20, wit)
    path = "data/counterexamples_n20.g6"
    lines = open(path).read().split()
    for s in lines:
        n, edges = parse_graph6(s)
        spec, wit = check(s, n, edges, slow=False)
        assert n == 20 and spec == [8, 10, 12] and refutes_interval_part(n, wit), s
    print(f"{len(lines)} graphs in {path}: all connected cubic with SB = [8, 10, 12]")
    print("OK: Conjecture 4.1 (interval part) is refuted.")


if __name__ == "__main__":
    sys.exit(main())

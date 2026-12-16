#!/usr/bin/env python3
"""Exact finite check of edge indifference over F_3 (arXiv:2612.12450, Question 1).

Definitions (Section 2 and 4 of the paper), over F_3 = {0,1,2}:
  * an F_3-graph is a symmetric matrix G; G[v][v] is the colour of vertex v;
  * v is positive iff G[v][v] is a nonzero square, i.e. G[v][v] == 1;
  * pressing a positive v:  G'(x,y) = G(x,y) - G(x,v) G(y,v) / G(v,v);
  * a pressing sequence is successful iff it ends in the zero matrix;
  * (Gamma, c) is edge indifferent iff all F_3-graphs with support Gamma and
    diagonal c have the same set of successful pressing sequences.

This script does NOT use the switching argument of the proof.  It enumerates
every successful pressing sequence by brute force for every one of the
2^(#edges) nonzero edge colourings and compares the sets.
"""
import itertools, sys
import networkx as nx


def press(G, v):
    n = len(G)
    gv = G[v][v]
    assert gv == 1
    return tuple(tuple((G[x][y] - G[x][v] * G[y][v]) % 3 for y in range(n)) for x in range(n))


def successful_sequences(G):
    """Set of all successful pressing sequences of the F_3-graph G (tuple of tuples)."""
    n = len(G)
    zero = tuple(tuple(0 for _ in range(n)) for _ in range(n))
    out = set()

    def rec(H, seq):
        if H == zero:
            out.add(seq)
        for v in range(n):
            if H[v][v] == 1:
                rec(press(H, v), seq + (v,))

    rec(G, ())
    return frozenset(out)


def matrix(n, edges, signs, colours):
    G = [[0] * n for _ in range(n)]
    for (a, b), s in zip(edges, signs):
        G[a][b] = G[b][a] = s
    for v, c in enumerate(colours):
        G[v][v] = c
    return tuple(map(tuple, G))


def check_graph(n, edges, stop_at_first=True):
    """Return None if edge indifferent, else a witness (colours, signs1, signs2, sigma)."""
    for colours in itertools.product(range(3), repeat=n):
        ref = ref_signs = None
        for signs in itertools.product((1, 2), repeat=len(edges)):
            S = successful_sequences(matrix(n, edges, signs, colours))
            if ref is None:
                ref, ref_signs = S, signs
            elif S != ref:
                sigma = min(S ^ ref)
                a, b = (signs, ref_signs) if sigma in S else (ref_signs, signs)
                return colours, a, b, sigma
    return None


def trees(n):
    if n == 1:
        yield []
        return
    for T in nx.nonisomorphic_trees(n):
        yield sorted(tuple(sorted(e)) for e in T.edges())


TREE_COUNTS = {1: 1, 2: 1, 3: 1, 4: 2, 5: 3, 6: 6, 7: 11, 8: 23, 9: 47}


def main(max_n):
    for n in range(1, max_n + 1):
        cnt = 0
        for edges in trees(n):
            cnt += 1
            w = check_graph(n, edges)
            if w is not None:
                print("COUNTEREXAMPLE tree", n, edges, w)
                return 1
        assert cnt == TREE_COUNTS[n], (n, cnt)
        print(f"n={n}: all {cnt} trees edge indifferent over F_3 "
              f"(3^{n} vertex colourings x 2^{n-1} edge colourings, all sequences)", flush=True)
    # teeth: cycles must fail (Proposition 4.3 of the paper)
    for k in (3, 4, 5):
        edges = [(i, (i + 1) % k) if i < (i + 1) % k else ((i + 1) % k, i) for i in range(k)]
        w = check_graph(k, edges)
        assert w is not None
        print(f"C_{k}: not edge indifferent, witness colours={w[0]} signs={w[1]} vs {w[2]} sigma={w[3]}")
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]) if len(sys.argv) > 1 else 6))

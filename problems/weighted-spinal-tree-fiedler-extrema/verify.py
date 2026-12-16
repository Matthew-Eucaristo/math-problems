#!/usr/bin/env python3
"""Independent verifier for the negative resolution of arXiv:2612.02764 Question q:weights."""

import math
import numpy as np


def bfs_dist(adj, src):
    n = len(adj)
    d = [-1] * n
    d[src] = 0
    q = [src]
    for u in q:
        for v in adj[u]:
            if d[v] == -1:
                d[v] = d[u] + 1
                q.append(v)
    return d


def weighted_laplacian(n, edges):
    L = np.zeros((n, n), dtype=float)
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        L[u, u] += w
        L[v, v] += w
        L[u, v] -= w
        L[v, u] -= w
        adj[u].append(v)
        adj[v].append(u)
    return L, adj


def verify_theorem_1():
    """Verify Theorem 1 on caterpillars T_k = S(k, k, 1, 1) for k = 2..25."""
    for k in range(2, 26):
        D = 2 * k
        n = D + 3
        mu_k = 2.0 - 2.0 * math.cos(math.pi / (2 * k + 1))
        w_bound = mu_k / (2 * k + 2)
        for frac in (0.1, 0.5, 0.95):
            w = frac * w_bound
            edges = [(i, i + 1, 1.0) for i in range(D)] + [(k, D + 1, w), (k, D + 2, w)]
            L, adj = weighted_laplacian(n, edges)
            evals, evecs = np.linalg.eigh(L)
            # lambda_2 == w and strictly simple
            assert abs(evals[1] - w) < 1e-12, f"k={k}: l2={evals[1]} vs w={w}"
            assert evals[2] - evals[1] > 1e-10, f"k={k}: not simple"
            u = evecs[:, 1]
            mx = int(np.argmax(u))
            mn = int(np.argmin(u))
            assert {mx, mn} == {D + 1, D + 2}, f"k={k}: extrema {mx},{mn}"
            dist_xy = bfs_dist(adj, mx)[mn]
            assert dist_xy == 2 and dist_xy < D


def verify_theorem_2():
    """Verify Theorem 2 on the 6-vertex spider S(2, 2, 1) across threshold w_* = (3-sqrt(5))/2."""
    w_star = (3.0 - math.sqrt(5.0)) / 2.0
    for w in (0.01, 0.1, 0.25, w_star - 1e-4):
        edges = [(0, 1, 1.0), (1, 2, 1.0), (2, 3, 1.0), (3, 4, 1.0), (2, 5, w)]
        L, adj = weighted_laplacian(6, edges)
        evals, evecs = np.linalg.eigh(L)
        assert evals[1] < w_star and evals[2] - evals[1] > 1e-6
        u = evecs[:, 1]
        if u[5] < 0:
            u = -u
        # Unique global max at leaf 5; global minima at 0 and 4
        assert int(np.argmax(u)) == 5
        assert abs(u[0] - u[4]) < 1e-12 and u[0] < u[1] < u[2] < 0 < u[5]
        assert bfs_dist(adj, 5)[0] == 3 and bfs_dist(adj, 5)[4] == 3

    for w in (w_star + 1e-4, 0.5, 1.0, 5.0):
        edges = [(0, 1, 1.0), (1, 2, 1.0), (2, 3, 1.0), (3, 4, 1.0), (2, 5, w)]
        L, adj = weighted_laplacian(6, edges)
        evals, evecs = np.linalg.eigh(L)
        assert abs(evals[1] - w_star) < 1e-12 and evals[2] - evals[1] > 1e-6
        u = evecs[:, 1]
        mx, mn = int(np.argmax(u)), int(np.argmin(u))
        assert {mx, mn} == {0, 4} and bfs_dist(adj, mx)[mn] == 4


def verify_all():
    verify_theorem_1()
    verify_theorem_2()
    print(
        "ALL CHECKS PASSED: Theorem 1 verified for k=2..25 (dist=2 vs diam=2k), "
        "and Theorem 2 verified across sharp threshold w_* = (3-sqrt(5))/2 on S(2,2,1)."
    )


if __name__ == "__main__":
    verify_all()

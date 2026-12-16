# Complete Classification of Trees Formed by $1$-Joining Labeled Paths (`arXiv:2611.34794`)

Complete analytic resolution of the **Future Work classification question** of Daniel Pinzon, Daniel Pragel, Joshua Roberts, Zack Marshall, and Olivia Strain, *Monoid Representation of the Determinants of the Adjacency Matrices of $1$-joined Path Graphs* ([arXiv:2611.34794](https://arxiv.org/abs/2611.34794), November 2026).

## Main Results

In `arXiv:2611.34794`, the $1$-join $G \stackrel{1}{\asymp} H$ of two labeled graphs adds an edge from the maximum-labeled vertex of $G$ (the exit) to vertex $1$ of $H$ (the entry) and shifts the labels of $H$ by $|V(G)|$. The paper asks in Section *Future Work*:
> *Which trees can be formed by one-joining paths? Can we classify those trees?*

We prove **Theorem 1 (Complete Classification — Three Equivalent Characterizations):** For any finite tree $T$, the following are equivalent:
1. $T$ can be formed as a $1$-join chain of labeled paths $P_{n_1}|\sigma_1 \stackrel{1}{\asymp} P_{n_2}|\sigma_2 \stackrel{1}{\asymp} \dots \stackrel{1}{\asymp} P_{n_k}|\sigma_k$ ($n_i \ge 1$).
2. $\Delta(T) \le 3$ and all vertices of degree $3$ in $T$ lie on a single path $S$ in $T$ (equivalently, $T$ is a **subcubic subdivided caterpillar**: smoothing all degree-$2$ vertices of $T$ yields a subcubic caterpillar).
3. $T$ contains no subgraph isomorphic to $K_{1,4}$ and no subdivision of the $10$-vertex tree $Y_{10}$ (formed by attaching a $K_{1,2}$ to each leaf of $K_{1,3}$).

Moreover, **Theorem 2 (Greedy Linear-Time Decomposition and Exact Path-Count Bound):** Every such tree $T$ with $r$ vertices of degree $3$ admits an explicit $O(|V(T)|)$-time $1$-join decomposition into labeled paths, and the minimum number of $1$-joined paths satisfies $k_{\min}(T) \ge \lceil r/2 \rceil$ (and $\le r + 1$). We also record the exact modification when $P_1$ is forbidden ($n_i \ge 2$).

## Proof vs. Computation

- **Analytic proofs** of Theorems 1–2 are completely self-contained in [`proof.tex`](proof.tex).
- **Computational verification** in [`verify.py`](verify.py) and [`test_verify.py`](test_verify.py) independently checks:
  - exact equivalence of conditions (1), (2), and (3) across **all** non-isomorphic unlabeled trees on $1 \le n \le 11$ vertices (exhaustive check, including verifying every positive tree's explicit labeled $1$-join chain reconstructs a graph isomorphic to $T$, and every negative tree contains $K_{1,4}$ or a subdivision of $Y_{10}$);
  - direct verification of the $10$-vertex minimal forbidden subcubic tree $Y_{10}$ and $K_{1,4}$.

## Running Verification

```bash
python3 -W error verify.py
python3 -W error -m unittest -v test_verify.py
```

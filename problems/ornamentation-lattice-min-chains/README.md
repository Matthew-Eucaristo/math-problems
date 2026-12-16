# Minimum Number of Maximum-Length Chains in Ornamentation Lattices (`arXiv:2611.39188`)

Complete analytic resolution of the **minimum part of Question 3 (`q:extremal-ML`)** of *Chains of Maximum Length in Ornamentation Lattices* ([arXiv:2611.39188](https://arxiv.org/abs/2611.39188), November 2026).

## Main Results

For a finite rooted tree $T$ on $n$ vertices, let $\mathrm{ML}(T)$ denote the number of chains of maximum length in the ornamentation lattice $\mathcal{O}(T)$. By Corollary `cor:linext` of `arXiv:2611.39188`, $\mathrm{ML}(T) = e(\mathcal{X}(T))$, the number of linear extensions of the poset $\mathcal{X}(T)$ of proper ancestor–descendant pairs $(u, v)$ ($u \prec_T v$) ordered componentwise. Question 3 (`q:extremal-ML`) asks which rooted trees on $n$ vertices minimize or maximize $\mathrm{ML}(T)$.

We completely determine the minimizer for **every** $n \ge 1$:

1. **Lemma 1 (Universal Planted-Tree Growth Lemma):** For every rooted tree $T_c$ on $s \ge 4$ vertices, attaching a new root $r$ above the root $c$ of $T_c$ to form the planted tree $T^+$ satisfies
   $$\mathrm{ML}(T^+) \ge \frac{(s - 2)(s + 1)}{2}\,\mathrm{ML}(T_c) > s\,\mathrm{ML}(T_c).$$
2. **Theorem 1 (Complete Classification of Minimizers for All $n \ge 1$):**
   - For $n \in \{1, 2, 3, 4, 5\}$, the unique minimizer is the rooted path $P_n$, with $\mathrm{ML}(P_n) = 1, 1, 1, 2, 12$.
   - For $n = 6$, the unique minimizer is the tree $S_2 + P_4$ (root with two leaves and one $3$-edge path), with $\mathrm{ML} = 112 < 120 = 5! = \mathrm{ML}(S_6)$.
   - For **every $n \ge 7$**, the **unique** rooted tree on $n$ vertices minimizing $\mathrm{ML}(T)$ is the **star $S_n$**, with
     $$\mathrm{ML}(S_n) = (n - 1)!.$$

## What Remains Open

- The **maximum** part of Question 3 (`q:extremal-ML`): whether a broom always maximizes $\mathrm{ML}(T)$ for every $n \ge 1$.

## Proof vs. Computation

- **Analytic proofs** of Lemma 1 and Theorem 1 are completely self-contained in [`proof.tex`](proof.tex).
- **Computational verification** in [`verify.py`](verify.py) and [`test_verify.py`](test_verify.py) independently checks:
  - exact $\mathrm{ML}(T)$ on all rooted trees for $1 \le n \le 6$ (confirming the exact base cases $n \le 6$ and all planted-tree ratios at $n = 7$ for $s \in \{2, 3, 4, 5\}$);
  - Lemma 1 on all rooted trees of size $s = 4, 5$ and sampled trees of size $s = 6$;
  - exact $\mathrm{ML}(T) > (n-1)!$ on all non-star trees on $n = 7$ vertices with $|\mathcal{X}(T)| \le 15$.

## Running Verification

```bash
python3 -W error verify.py
python3 -W error -m unittest -v test_verify.py
```

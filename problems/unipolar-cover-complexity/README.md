# Complexity and Chromatic Bounds for Unipolar and Co-Unipolar Graph Covers

Resolution of **Question 3** (both complexity problems and an improved chromatic bound for Proposition 4.5) and a sharp asymptotic improvement for **Question 2** from Donát Ákos Köller and Márton Marits, *Cover numbers by generalized split graphs and their subclasses* ([arXiv:2611.35722](https://arxiv.org/abs/2611.35722), November 26, 2026).

## Main Results

Let $c_{\mathrm{UNIP}}(G)$ and $c_{\mathrm{coUNIP}}(G)$ denote the minimum number of unipolar and co-unipolar subgraphs of $G$ whose edge sets cover $E(G)$.

### Theorem 1 (Question 3, Part 1 — Complexity of $c_{\mathrm{UNIP}}(G) \le 2$)

Deciding whether $c_{\mathrm{UNIP}}(G) \le 2$ is **$\mathsf{NP}$-complete**. Combined with Theorem 4.7 of Köller–Marits, this completes the exact complexity dichotomy for every fixed $t \ge 1$:

```math
\text{Deciding } c_{\mathrm{UNIP}}(G) \le t \text{ is }
\begin{cases}
\text{in }\mathsf{P} & \text{if } t = 1, \\
\mathsf{NP}\text{-complete} & \text{if } t \ge 2.
\end{cases}
```

The hardness proof is a short reduction from 3-vs-5 graph coloring (Khanna–Linial–Safra 2000; Guruswami–Khanna 2004) via $G = \overline{H} \vee \overline{K_3}$, where $\chi(H) \le 3 \implies c_{\mathrm{UNIP}}(G) \le 2 \implies \chi(H) \le 4$.

### Proposition 1 (Bounded-Clique-Number Contrast)

For every fixed $\omega_0 \ge 1$, deciding $c_{\mathrm{UNIP}}(G) \le 2$ on graphs with $\omega(G) \le \omega_0$ (in particular, triangle-free graphs) is in **$\mathsf{P}$**, because $\mathrm{eq}(H) \le 2$ holds if and only if $H$ is the line graph of a bipartite multigraph (decidable in polynomial time after collapsing true twins). Thus unbounded clique number is essential for the hardness of $t = 2$, contrasting with $t = 3$ where hardness already holds on triangle-free graphs.

### Theorem 2 (Question 3, Part 2 — Complexity of $c_{\mathrm{UNIP}}$ on Bipartite Graphs)

Given a **bipartite** graph $G$ and an integer $t$, deciding whether $c_{\mathrm{UNIP}}(G) \le t$ is **$\mathsf{NP}$-complete**, answering the second part of Question 3 in the negative (unless $\mathsf{P} = \mathsf{NP}$). The proof reduces from Set Cover using Equation (12) of Köller–Marits.

### Theorem 3 (Question 3, Part 3 — Improved Chromatic Bounds for Proposition 4.5)

Every graph $G$ with $c_{\mathrm{UNIP}}(G) \le t$ ($t \ge 2$) and $\omega(G) = \omega \ge 2$ satisfies

```math
\chi(G) \le 2\omega \quad (t = 2),
\qquad
\chi(G) \le \left\lceil \frac{t}{2} \right\rceil \omega + t(\omega - 1) \quad (t \ge 2),
```

halving Proposition 4.5's bound $4\omega - 1$ at $t = 2$ (via perfection of co-bipartite graphs and Kőnig's line-coloring theorem on bipartite multigraphs) and improving the leading coefficient in $t$ from $2\omega - 1$ to $\frac{3}{2}\omega - 1$.

### Theorem 4 (Question 2 — Sharp Asymptotic Lower Bound for $g(w, t)$)

For $g(w, t) = \max\lbrace \chi(G) : \omega(G) \le w,\; c_{\mathrm{coUNIP}}(G) \le t \rbrace$, every even $w \ge 2$ and $t \ge 2$ satisfy

```math
w \cdot 2^{t-1} - \frac{w}{2} + 1 \;\le\; g(w, t) \;\le\; w \cdot 2^{t-1},
```

and every odd $w \ge 3$ and $t \ge 2$ satisfy

```math
(w - 1) \cdot 2^{t-1} - \frac{w - 1}{2} + 2 \;\le\; g(w, t) \;\le\; w \cdot 2^{t-1}.
```

This improves Proposition 3.3's lower bound $w \cdot 2^{t-2}$ by a factor of $2 - 2^{1-t}$, closing the multiplicative factor-of-2 gap in Question 2 to an additive gap of at most $w/2 - 1$ for even $w$.

## What Remains Open

- **Question 1** of Köller–Marits: whether there exists a constant $C$ such that every graph covered by $t$ perfect graphs satisfies $\chi(G) \le C^t \omega(G)$.
- The exact additive value of $g(w, t)$ within $[w \cdot 2^{t-1} - w/2 + 1,\; w \cdot 2^{t-1}]$ for $w \ge 3$ and $t \ge 2$.
- The exact sharp maximum of $\chi(G)$ over graphs with $c_{\mathrm{UNIP}}(G) \le t$ and $\omega(G) \le \omega$ for $t \ge 3$ and $\omega \ge 3$.

## Verification

All proofs in `proof.tex` are 100% analytic. The zero-dependency script `verify.py` and unit test suite `test_verify.py` independently cross-check:

- Exact `c_UNIP(G) <= 2` on the Theorem 1 reduction $G = \overline{H} \vee \overline{K_3}$ for $H \in \lbrace K_3, C_5, K_4, K_5 \rbrace$.
- Exact bipartite `c_UNIP(G)` via Equation (12) on YES and NO Set Cover reductions (Theorem 2).
- The chromatic bounds of Theorem 3 on random and extremal graphs with $c_{\mathrm{UNIP}}(G) \le t$.
- Exact clique number $\omega(G_{2,2}) = 4$, chromatic number $\chi(G_{2,2}) = 7$, and explicit admissible 2-cover ($c_{\mathrm{coUNIP}}(G_{2,2}) \le 2$) for the 22-vertex construction $G_{2,2}$ built from two copies of the Grötzsch graph, as well as $K_1 \vee \text{Grötzsch}$ ($\omega = 3, \chi = 5, c_{\mathrm{coUNIP}} = 2$).

```bash
python3 -W error verify.py
python3 -W error -m unittest -v test_verify.py
```

## Files

- `proof.tex` — Complete self-contained LaTeX proofs of Theorems 1–4 and Proposition 1.
- `verify.py` — Independent zero-dependency exact verification script.
- `test_verify.py` — Unit tests for the verifiers and constructions.

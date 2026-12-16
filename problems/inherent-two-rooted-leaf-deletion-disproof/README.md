# Disproof of the Leaf-Root Edge Deletion Conjecture for Non-Induced Inherent Graphs

This repository disproves the second conjecture in Section 5 of Vladimir Gurvich, Matjaž Krnc, Martin Milanič, and Mikhail Vyalyi, *Non-induced inherent graphs* ([arXiv:2611.06636](https://arxiv.org/abs/2611.06636)).

## Conjecture (Section 5 of arXiv:2611.06636)

> Let $(H, s, t)$ be a two-rooted inherent graph (in the not-necessarily-induced setting) such that $s \neq t$ and $d_H(s) = 1$, and let $H'$ be obtained from $H$ by deleting the unique edge incident with $s$. Then $(H', s, t)$ is inherent.

## Main Result (Disproof)

**Theorem 1 (Infinite Family of Counterexamples).**
For every integer $m \ge 2$, let $H_m = P_{2m+2}$ be the path $v_0 - v_1 - \dots - v_{2m+1}$ with roots $s = v_0$ and $t = v_{m+1}$. Then:
1. $(H_m, s, t)$ is **inherent** (by the characterization of inherent two-rooted paths in arXiv:2611.06636, since $s$ is an endpoint of the path $H_m$), with $s \neq t$ and $d_{H_m}(s) = 1$.
2. Deleting the unique edge $v_0 v_1$ incident with $s$ yields $H'_m = P_{2m+1} + K_1$, where $t = v_{m+1}$ is the middle vertex of the $(2m+1)$-vertex path $v_1 - \dots - v_{2m+1}$ and $s = v_0$ is isolated.
3. $(H'_m, s, t)$ is **not inherent**: it is confined by the connected $(4m+1)$-vertex windmill graph $G_m = W_4(K_{m+1})$, formed by four cliques $K_{m+1}$ sharing a single center vertex $0$.

In particular, for $m = 2$, $(P_6, v_1, v_4)$ is an inherent two-rooted graph whose leaf-edge deletion $(P_5 + K_1, v_1, v_4)$ is confined by the $9$-vertex friendship graph $F_4 = W_4(K_3)$.

## Proof Summary

In $G_m = W_4(K_{m+1})$, deleting the center vertex $0$ leaves four disjoint copies of $K_m$, each having longest path of $m$ vertices. Therefore every copy $\widetilde{P}_{2m+1}$ of $P_{2m+1}$ in $G_m$ must contain $0$ as its exact middle vertex (so $\tilde{t} = 0$) and consume all $2m$ vertices of two $K_m$-components. The isolated root $\tilde{s}$ must lie in one of the two remaining $K_m$-components $A$, leaving at least one vertex $s' \in A \setminus \{\tilde{s}\}$ (since $m \ge 2$) adjacent to $\tilde{s}$, and at least one vertex $t'$ in the fourth $K_m$-component $B$ adjacent to $\tilde{t} = 0$. Adding the pendant edges $\tilde{s} s'$ and $\tilde{t} t'$ gives an extension of $(\widetilde{H}'_m, \tilde{s}, \tilde{t})$ in $G_m$ that is not closable because $0 \in V(\widetilde{H}'_m)$ separates $A$ from $B$ in $G_m$.

## What Remains Open

- Conjecture 1 of Section 5 of arXiv:2611.06636 (whether $(H + H', s, t)$ inherent implies $(H, s, t)$ inherent).
- Whether the leaf-root edge deletion property holds for asymmetric inherent two-rooted paths where one side of $H - s$ has length $1$, such as $(P_5, v_1, v_3)$.

## Files

- `proof.tex` — Self-contained analytic proof of Theorem 1.
- `verify.py` — Independent exhaustive verifier checking every copy of $(H'_m, s, t)$ in $W_4(K_{m+1})$ for $m = 2, 3$ (and verifying that $W_3(K_3) + K_3$ does have an avoidable copy, illustrating sharpness of the 4-clique windmill).
- `test_verify.py` — Unit tests.

## Running Verification

```bash
python3 -W error verify.py
python3 -W error -m unittest -v test_verify.py
```

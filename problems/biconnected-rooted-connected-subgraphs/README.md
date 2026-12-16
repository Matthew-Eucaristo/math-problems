# Lower Bound on Rooted Connected Induced Subgraphs in 2-Connected Graphs (`arXiv:2612.00029`)

This repository proves **Conjecture 8.1 (`s:8.1`)** of *Graphs with a given number of cut vertices and the fewest connected induced subgraphs* ([arXiv:2612.00029](https://arxiv.org/abs/2612.00029), November 2026).

## Main Result

For integers $\ell \ge 1$ and $m \ge 0$, write $T(x) = \binom{x+1}{2}$ and
$$\mu_\ell(m) = \min\left\{\sum_{i=1}^\ell T(g_i) : g_i \in \mathbb{Z}_{\ge 0},\ \sum_{i=1}^\ell g_i = m\right\} = (\ell - \rho) T(q) + \rho T(q + 1) \qquad (m = q\ell + \rho,\ 0 \le \rho < \ell).$$

**Theorem 1 (Proof of Conjecture 8.1 of `arXiv:2612.00029`).** For every $2$-connected graph $B$ of order $k \ge 3$ and every nonempty subset $S \subseteq V(B)$ of size $|S| = \ell \ge 1$, the number $N(B)_S$ of connected induced subgraphs of $B$ containing $S$ satisfies
$$N(B)_S \ge 1 + \mu_\ell(k - \ell).$$

## Proof Overview

1. **All-Separating Set Lemma (Lemma 1):** If $B$ is $2$-connected and $R \subseteq V(B)$ has size $|R| \ge 3$ such that $B - \{u, v\}$ is disconnected for every pair of distinct $u, v \in R$, then $B - R$ has at least $|R|$ connected components. This immediately settles the boundary regime $k - \ell = \ell + 1$ (giving $N(B)_S \ge (k - \ell) + 2 = 1 + \mu_\ell(\ell + 1)$).
2. **Ear-Step Induction with Rooted Ears (Theorem 1):** By induction on $k$, the regimes $k - \ell \le \ell + 1$ and $\ell \le 2$ (as well as $r = 0$ and $\ell' = 0$) are already settled. For an ear $P$ containing $r \ge 1$ internal vertices of $S$ and $g = g_0 + \dots + g_r$ non-$S$ vertices, partitioning $\mathcal{C}(B', S')$ by incidence with the ear endpoints $\{x, y\}$ gives
   $$N(B)_S \ge a_{xy}\Bigl(1 + \sum_{i=0}^r T(g_i)\Bigr) + a_x(g_r + 1) + a_y(g_0 + 1).$$
   Applying the induction hypothesis to $(B', S' \cup \{x, y\})$, $(B', S' \cup \{x\})$, and $(B', S' \cup \{y\})$ together with the exact bin-merging identity $T(a + b) = T(a) + T(b) + ab$ closes all three cases $d = |\{x, y\} \setminus S'| \in \{0, 1, 2\}$ cleanly.

## Files

- `proof.tex` — Complete self-contained analytic proof of Lemma 1 and Theorem 1.
- `verify.py` — Independent verifier: exhaustively verifies Lemma 1 on all $2$-connected graphs of order $k \le 7$, verifies Theorem 1 on all $2$-connected graphs of order $k \le 7$ and random $2$-connected graphs up to $k = 12$, and verifies the exact bin-merging inequalities across all parameter regimes.
- `test_verify.py` — Unit tests (`python3 -W error -m unittest`).

## Usage

```bash
python3 -W error verify.py
python3 -W error -m unittest -v
```

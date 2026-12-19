# Disproof of the Weak Directed Coloring Number Problems and Resolution of the $k=1$ Case in Li–Nešetřil–Yang (arXiv:2611.33681)

This repository contains a self-contained analytical proof and exact computational verifier addressing **Problems 3.5 and 3.6** of Wenwen Li, Jaroslav Nešetřil, and Daqing Yang, *Generalized oriented chromatic numbers and directed generalized coloring numbers of graphs* ([arXiv:2611.33681](https://arxiv.org/abs/2611.33681), November 2026).

## Problems Addressed

For a finite simple undirected graph $`G = (V, E)`$, an orientation $`\vec{G} \in \mathcal{O}(G)`$, a total ordering $`\sigma \in \Pi(V)`$, and an integer $`k \ge 1`$:

- A vertex $`x \le_\sigma y`$ is **weakly $`(k,+)`$-reachable** from $`y`$ in $`(\vec{G}, \sigma)`$ if there is a directed path $`\vec{P}`$ from $`y`$ to $`x`$ of length at most $`k`$ whose vertices all satisfy $`x \le_\sigma z`$. If, in addition, every internal vertex $`z`$ of $`\vec{P}`$ satisfies $`y <_\sigma z`$, then $`x`$ is **$`(k,+)`$-reachable** from $`y`$.
- Weak and strong $`(k,-)`$-reachability are defined symmetrically using directed paths from $`x`$ to $`y`$.
- Let $`W^{k,+}_{\vec{G},\sigma}(y)`$, $`W^{k,-}_{\vec{G},\sigma}(y)`$, $`S^{k,+}_{\vec{G},\sigma}(y)`$, $`S^{k,-}_{\vec{G},\sigma}(y)`$ be the corresponding reachable sets (each containing $`y`$), and set $`W^k = W^{k,+} \cup W^{k,-}`$ and $`S^k = S^{k,+} \cup S^{k,-}`$.
- Define $`\overrightarrow{\mathrm{wcol}}^+_k(\vec{G}) = \min_\sigma \max_y |W^{k,+}_{\vec{G},\sigma}(y)|`$, $`\overrightarrow{\mathrm{wcol}}_k(\vec{G}) = \min_\sigma \max_y |W^k_{\vec{G},\sigma}(y)|`$, and maximize over all $`\vec{G} \in \mathcal{O}(G)`$ to obtain $`\overrightarrow{\mathrm{wcol}}^+_k(G)`$ and $`\overrightarrow{\mathrm{wcol}}_k(G)`$ (and analogously $`\overrightarrow{\mathrm{col}}^+_k(G)`$, $`\overrightarrow{\mathrm{col}}_k(G)`$).

In Section 3.2 of [arXiv:2611.33681](https://arxiv.org/abs/2611.33681), the authors posed:

- **Problem 3.5:** Are there linear functions $`f, g`$ such that for every graph $`G`$ and every $`k \ge 1`$, $`\overrightarrow{\mathrm{col}}_k(G) \le f(\overrightarrow{\mathrm{col}}^+_k(G))`$ and $`\overrightarrow{\mathrm{wcol}}_k(G) \le g(\overrightarrow{\mathrm{wcol}}^+_k(G))`$? In particular, do $`\overrightarrow{\mathrm{col}}_k(G) \le 2\,\overrightarrow{\mathrm{col}}^+_k(G)`$ and $`\overrightarrow{\mathrm{wcol}}_k(G) \le 2\,\overrightarrow{\mathrm{wcol}}^+_k(G)`$ hold?
- **Problem 3.6:** For every graph $`G`$ and every $`k \ge 1`$, is there an orientation $`\vec{G}`$ of $`G`$ such that
  ```math
  \overrightarrow{\mathrm{col}}^+_k(\vec{G}) = \left\lceil \frac{\overrightarrow{\mathrm{col}}_k(G)}{2} \right\rceil \qquad \text{and} \qquad \overrightarrow{\mathrm{wcol}}^+_k(\vec{G}) = \left\lceil \frac{\overrightarrow{\mathrm{wcol}}_k(G)}{2} \right\rceil?
  ```

## Lean verification

[Path.lean](Path.lean) refutes Problem 3.6 for the weak parameter at $k=2$ on the four-vertex path. Three bits describe all orientations. The maximum over orientations of the minimum two-sided score is three, while each orientation admits a ranking with outgoing scores at most one. Thus no orientation reaches the required ceiling of two. Run `lean -DwarningAsError=true Path.lean` with Lean 4.37.1. The general growth result for Problem 3.5 is a written argument.

## Main Results

### Theorem 1 (Disproof of the Weak Coloring Number Parts of Problems 3.5 and 3.6)

For every integer $`n \ge 1`$ and every integer $`k \ge 1`$, the $`n`$-vertex path $`P_n`$ satisfies:

1. $`\overrightarrow{\mathrm{wcol}}^+_k(\vec{P}_n) = 1`$ for **every** orientation $`\vec{P}_n \in \mathcal{O}(P_n)`$, hence $`\overrightarrow{\mathrm{wcol}}^+_k(P_n) = 1`$.
2. $`\overrightarrow{\mathrm{wcol}}_k(P_n) = \mathrm{wcol}_k(P_n)`$ (achieved by the directed path orientation $`v_1 \to v_2 \to \dots \to v_n`$).
3. In particular:
   - At $`k = 2`$, $`P_4`$ satisfies $`\overrightarrow{\mathrm{wcol}}^+_2(P_4) = 1`$ and $`\overrightarrow{\mathrm{wcol}}_2(P_4) = 3 > 2\,\overrightarrow{\mathrm{wcol}}^+_2(P_4)`$, disproving $`\overrightarrow{\mathrm{wcol}}_k(G) \le 2\,\overrightarrow{\mathrm{wcol}}^+_k(G)`$ already at $`k = 2`$.
   - For $`k \ge n - 1`$, $`\overrightarrow{\mathrm{wcol}}_k(P_n) = \lfloor \log_2 n \rfloor + 1`$. Taking $`n = 2^m`$ and $`k = 2^m - 1`$ gives $`\overrightarrow{\mathrm{wcol}}^+_k(P_{2^m}) = 1`$ while $`\overrightarrow{\mathrm{wcol}}_k(P_{2^m}) = m + 1`$, ruling out **any** function $`g : \mathbb{N} \to \mathbb{N}`$ independent of $`k`$ satisfying $`\overrightarrow{\mathrm{wcol}}_k(G) \le g(\overrightarrow{\mathrm{wcol}}^+_k(G))`$.
   - For every $`n \ge 4`$ and $`k \ge 2`$, $`\lceil \overrightarrow{\mathrm{wcol}}_k(P_n)/2 \rceil \ge 2`$, whereas every orientation $`\vec{P}_n`$ has $`\overrightarrow{\mathrm{wcol}}^+_k(\vec{P}_n) = 1`$, disproving the weak part of Problem 3.6.

### Theorem 2 (Complete Affirmative Resolution for $`k = 1`$)

For every finite graph $`G`$:

1. $`\overrightarrow{\mathrm{col}}_1(G) = \overrightarrow{\mathrm{wcol}}_1(G) = \mathrm{degen}(G) + 1 \le 2\,\overrightarrow{\mathrm{col}}^+_1(G) = 2\,\overrightarrow{\mathrm{wcol}}^+_1(G)`$ (proved via an Eulerian orientation of a subgraph $`H \subseteq G`$ with $`\delta(H) = \mathrm{degen}(G)`$).
2. There always exists an orientation $`\vec{G} \in \mathcal{O}(G)`$ achieving $`\overrightarrow{\mathrm{col}}^+_1(\vec{G}) = \overrightarrow{\mathrm{wcol}}^+_1(\vec{G}) = \lceil \overrightarrow{\mathrm{col}}_1(G)/2 \rceil`$ (proved by discrete interpolation from an acyclic orientation to the Eulerian orientation, reversing one arc at a time).

### What Remains Open

The **strong** directed coloring number parts of Problems 3.5 and 3.6 for $`k \ge 2`$ remain open: whether $`\overrightarrow{\mathrm{col}}_k(G) \le 2\,\overrightarrow{\mathrm{col}}^+_k(G)`$ (or $`\le f(\overrightarrow{\mathrm{col}}^+_k(G))`$) holds for all $`G`$ and $`k \ge 2`$, and whether every graph admits an orientation with $`\overrightarrow{\mathrm{col}}^+_k(\vec{G}) = \lceil \overrightarrow{\mathrm{col}}_k(G)/2 \rceil`$ for $`k \ge 2`$.

## Exact Computational Verification

The zero-dependency script `verify.py` verifies Theorem 1 and Theorem 2 directly from the definitions (exhaustive permutation enumeration and independent subset DP cross-checks):

| Graph | $`k`$ | $`\overrightarrow{\mathrm{wcol}}^+_k(G)`$ | $`\overrightarrow{\mathrm{wcol}}_k(G)`$ | $`\lceil \overrightarrow{\mathrm{wcol}}_k(G)/2 \rceil`$ | Achieved $`\overrightarrow{\mathrm{wcol}}^+_k(\vec{G})`$ |
|---|---|---|---|---|---|
| $`P_4`$ | $`2`$ | $`1`$ | $`3`$ | $`2`$ | $`\{1\}`$ |
| $`P_5`$ | $`4`$ | $`1`$ | $`3`$ | $`2`$ | $`\{1\}`$ |
| $`P_7`$ | $`6`$ | $`1`$ | $`3`$ | $`2`$ | $`\{1\}`$ |
| $`P_8`$ | $`7`$ | $`1`$ | $`4`$ | $`2`$ | $`\{1\}`$ |

## Running the Verification

```bash
python3 -W error verify.py
python3 -W error -m unittest test_verify.py
```

## Files

- `proof.tex` — Complete, self-contained LaTeX proof of Theorems 1 and 2.
- `verify.py` — Zero-dependency exact verifier for directed generalized coloring numbers.
- `test_verify.py` — Unit tests including cross-checks between brute-force permutation evaluation and subset DP on random digraphs.

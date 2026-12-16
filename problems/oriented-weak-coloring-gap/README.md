# Unbounded Gap Between Oriented Weak Coloring Numbers and Complete $k=1$ Resolution (`arXiv:2611.33681`)

Complete analytic resolution of the **weak coloring number halves of Problems 1 and 2 (`CON--dd-+-` and `half2`)** — and full positive resolution of **both problems at $k = 1$** — of *Generalized oriented chromatic numbers and oriented generalized coloring numbers of graphs* ([arXiv:2611.33681](https://arxiv.org/abs/2611.33681), November 2026).

## Main Results

In `arXiv:2611.33681`, Problem 1 (`CON--dd-+-`) asks whether there exist linear functions $f, g$ (and in particular $2x$) such that for every graph $G$ and every $k \ge 1$,
$$\overrightarrow{\mathrm{col}}_k(G) \le f\bigl(\overrightarrow{\mathrm{col}}^+_k(G)\bigr) \qquad\text{and}\qquad \overrightarrow{\mathrm{wcol}}_k(G) \le g\bigl(\overrightarrow{\mathrm{wcol}}^+_k(G)\bigr),$$
and Problem 2 (`half2`) asks whether for every graph $G$ and $k \ge 1$ there exists an orientation $\vec{G}$ with $\overrightarrow{\mathrm{col}}^+_k(\vec{G}) = \lceil \overrightarrow{\mathrm{col}}_k(G)/2 \rceil$ and $\overrightarrow{\mathrm{wcol}}^+_k(\vec{G}) = \lceil \overrightarrow{\mathrm{wcol}}_k(G)/2 \rceil$.

We prove:

1. **Theorem 1 (Strong Refutation of Problems 1 & 2 for $\overrightarrow{\mathrm{wcol}}_k$):**
   - For **every forest $F$**, every orientation $\vec{F} \in \mathcal{O}(F)$, and every $k \ge 1$,
     $$\overrightarrow{\mathrm{wcol}}^+_k(\vec{F}) = \overrightarrow{\mathrm{col}}^+_k(\vec{F}) = 1$$
     (take $\sigma$ to be any topological ordering of the DAG $\vec{F}$).
   - For the **directed path** $\vec{P}_{2^m}$ ($m \ge 1$) and any $k \ge 2^m - 1$,
     $$\overrightarrow{\mathrm{wcol}}_k(P_{2^m}) \ge \overrightarrow{\mathrm{wcol}}_k(\vec{P}_{2^m}) = m + 1.$$
   - Consequently, **no function $g : \mathbb{N} \to \mathbb{N}$** (linear or arbitrary) can satisfy $\overrightarrow{\mathrm{wcol}}_k(G) \le g(\overrightarrow{\mathrm{wcol}}^+_k(G))$ for all graphs $G$ and all $k \ge 1$.
   - Already at **$k = 2$ on $P_4$**, $\overrightarrow{\mathrm{wcol}}_2(P_4) = 3 > 2 = 2\overrightarrow{\mathrm{wcol}}^+_2(P_4)$ and $\lceil \overrightarrow{\mathrm{wcol}}_2(P_4)/2 \rceil = 2 > 1 = \overrightarrow{\mathrm{wcol}}^+_2(P_4)$, refuting both the $2\times$ bound in Problem 1 and the weak-coloring half of Problem 2 for every $k \ge 2$.
2. **Theorem 2 (Complete Positive Resolution of Problems 1 & 2 at $k = 1$):** For **every finite graph $G$**,
   $$\overrightarrow{\mathrm{col}}_1(G) = \overrightarrow{\mathrm{wcol}}_1(G) = \mathrm{degen}(G) + 1 \le 2\overrightarrow{\mathrm{col}}^+_1(G),$$
   and there **always** exists an orientation $\vec{G}$ of $G$ satisfying
   $$\overrightarrow{\mathrm{col}}^+_1(\vec{G}) = \overrightarrow{\mathrm{wcol}}^+_1(\vec{G}) = \left\lceil \frac{\overrightarrow{\mathrm{col}}_1(G)}{2} \right\rceil.$$

## What Remains Open

- The strong coloring number halves of Problems 1 and 2 for $k \ge 2$: whether $\overrightarrow{\mathrm{col}}_k(G) \le f(\overrightarrow{\mathrm{col}}^+_k(G))$ (in particular $\le 2\overrightarrow{\mathrm{col}}^+_k(G)$) and whether there always exists an orientation $\vec{G}$ with $\overrightarrow{\mathrm{col}}^+_k(\vec{G}) = \lceil \overrightarrow{\mathrm{col}}_k(G)/2 \rceil$ for $k \ge 2$.

## Proof vs. Computation

- **Analytic proofs** of Theorems 1–2 are completely self-contained in [`proof.tex`](proof.tex).
- **Computational verification** in [`verify.py`](verify.py) and [`test_verify.py`](test_verify.py) independently verifies:
  - exact brute-force $\overrightarrow{\mathrm{wcol}}^+_k$ and $\overrightarrow{\mathrm{wcol}}_k$ on $P_4$ ($k=2$: $1$ vs $3$) and $\vec{P}_8$ ($k=7$: $1$ vs $4$, via exact subset DP);
  - exact verification of Theorem 2 ($k=1$ inequality and existence of an orientation hitting $\lceil \mathrm{col}(G)/2 \rceil$) on $K_2, K_3, K_4, K_5, C_4, C_5, K_{2,3}, K_{3,3}$, and Petersen graph.

## Running Verification

```bash
python3 -W error verify.py
python3 -W error -m unittest -v test_verify.py
```

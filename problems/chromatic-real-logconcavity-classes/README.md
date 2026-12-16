# Real Log-Concavity of Chromatic Polynomials Beyond Chordal Graphs (`arXiv:2611.32465`)

Exact cycle dichotomy, non-chordal closure theorems, and sign-parity obstructions for **Problem 1 (`prob:real-clique-bound`)** of *A sharp form of Welsh's log-concavity inequality for chromatic polynomials* ([arXiv:2611.32465](https://arxiv.org/abs/2611.32465), November 2026).

## Main Results

Problem 1 (`prob:real-clique-bound`) of `arXiv:2611.32465` asks to identify classes of graphs, beyond chordal graphs, satisfying
$$P_G(x)^2 \ge P_G(x - 1) P_G(x + 1) \qquad \text{for every real } x \ge \omega(G).$$

We prove:

1. **Theorem 1 (Exact Cycle Dichotomy):**
   - For **every odd cycle $C_{2m+1}$** ($m \ge 1$) and for **$C_4$**, both $Q_G(x) = P_G(x)/x$ and $P_G(x)$ satisfy the log-concavity inequality for **all real $x \ge 2 = \omega(G)$**.
   - Conversely, for **every even cycle $C_{2m}$ with $m \ge 3$**, the inequality **fails** at $x = 7/3 > 2 = \omega(C_{2m})$.
2. **Theorem 2 (Nonnegative Closure Theorem — Infinite Non-Chordal Classes):** Let $\mathcal{Q}_+$ be the class of graphs $G$ with $E(G) \ne \varnothing$ whose reduced chromatic polynomial $Q_G(x) = P_G(x)/x$ satisfies both $Q_G(x - 1) \ge 0$ and $Q_G(x)^2 \ge Q_G(x - 1) Q_G(x + 1)$ for all real $x \ge \omega(G)$. Then:
   - $\mathcal{Q}_+$ contains **all chordal graphs** and **$C_4$**.
   - $\mathcal{Q}_+$ is closed under **$1$-sums** (cut-vertex gluing), **disjoint unions**, and **joins with $K_r$** ($G \mapsto G \vee K_r$).
   - Every graph $G \in \mathcal{Q}_+$ (hence every $C_4$-chordal block graph, every $C_4$-cactus, $W_4$, and all their iterated joins with $K_r$) satisfies Problem 1.
3. **Theorem 3 (Odd-Cycle Sign-Parity Phenomenon):**
   - Combining **a single** odd cycle $C_{2m+1}$ ($m \ge 2$) via $1$-sum or disjoint union with any $G \in \mathcal{Q}_+$ (and then taking any join with $K_r$) preserves Problem 1 — in particular, **every odd-cycle unicyclic graph** and **every odd wheel $W_{2m+1}$** satisfies Problem 1.
   - Conversely, combining **two** odd cycles $C_{2m_1+1}$ and $C_{2m_2+1}$ ($m_1, m_2 \ge 2$) via $1$-sum or disjoint union **violates** Problem 1 near $x = 2^+$ (e.g., $C_5 \oplus_1 C_5$ and $C_5 \sqcup C_5$ fail at $x = 21/10$), because two negative factors $Q_{C_{2m+1}}(x - 1) < 0$ multiply to a positive value.

## Proof vs. Computation

- **Analytic proofs** of Theorems 1–3 are completely self-contained in [`proof.tex`](proof.tex).
- **Computational verification** in [`verify.py`](verify.py) and [`test_verify.py`](test_verify.py) independently checks:
  - exact symbolic polynomial positivity in $t = x - 2 \ge 0$ for $Q_{C_4}(x)^2 - Q_{C_4}(x-1)Q_{C_4}(x+1)$;
  - exact rational failure witnesses for $C_6, C_8, \dots, C_{20}$ at $x = 7/3$ and for $C_5 \oplus_1 C_5$, $C_5 \sqcup C_5$, $C_7 \oplus_1 C_7$ at $x = 21/10$;
  - numerical grid checks on $[\omega(G), 20]$ for odd cycles $C_3, \dots, C_{21}$, odd wheels $W_5, W_7, W_9$, $W_4$, $C_4$-cacti, and odd-cycle unicyclic graphs.

## Running Verification

```bash
python3 -W error verify.py
python3 -W error -m unittest -v test_verify.py
```

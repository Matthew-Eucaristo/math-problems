# Exact Extremal Function and Multigraph Gap for the Alon–Tarsi Ohba Number

Complete analytical resolution of **Questions 9.2 and 9.3** from Witold Sikora, *An Alon–Tarsi Analogue of Ohba's Theorem* ([arXiv:2611.37757](https://arxiv.org/abs/2611.37757), November 27, 2026).

For a finite simple graph $G$, let $f(G) = \min\lbrace k \ge 0 : \mathrm{AT}(G \vee K_k) = \chi(G) + k \rbrace$ be the minimum number of universal vertices needed so that the Alon–Tarsi number equals the chromatic number, and let $F(n) = \max\lbrace f(G) : |V(G)| = n \rbrace$.

## Main Results

### 1. Exact Extremal Function (Question 9.3 — Affirmatively Settled)

**Theorem 1.** For every integer $n \ge 2$, the balanced complete bipartite graph is exactly extremal:

```math
F(n) = f(K_{\lceil n/2 \rceil, \lfloor n/2 \rfloor}) = \left\lfloor \frac{(\lceil n/2 \rceil - 1)(\lfloor n/2 \rfloor - 1)}{2} \right\rfloor.
```

Moreover, for every $n \ge 5$ and every graph $G$ on $n$ vertices with $\chi(G) \ne 2$, we have the strict inequality $f(G) < F(n)$.

*Proof idea.* For $\chi = 2$, $G \subseteq K_{m_1, m_2}$ gives $f(G) \le f(K_{m_1, m_2}) = \lfloor (m_1 - 1)(m_2 - 1)/2 \rfloor$ by Lemma 3.1 and Theorem 1.4 of Sikora (2026). For $\chi \ge 3$, embedding $G \subseteq K_{m_1, \dots, m_\chi}$ (same $\chi$) and applying Lemma 3.1, Theorem 1.3, and the torus positivity bound (Lemma 5.3) directly to $M^+(m_1, \dots, m_\chi)$ with $\mu_{ij} = (m_i - 1)(m_j - 1) + 1$ yields

```math
f(G) \le \max_{1 \le i \le \chi} \left\lfloor \frac{(m_i - 1)(n - \chi - (m_i - 1))}{2} \right\rfloor \le \left\lfloor \frac{(n - 3)^2}{8} \right\rfloor < F(n) \quad (n \ge 5).
```

### 2. Complete Classification of All Extremal Graphs ($n \ge 5$)

**Theorem 2.** For every $n \ge 5$, a graph $G$ on $n$ vertices satisfies $f(G) = F(n)$ if and only if:
- $n = 2m + 1$ ($m \ge 2$): $G \cong K_{m+1, m}$ (unique);
- $n = 2m$ with $m \ge 3$ odd ($n \equiv 2 \pmod 4$): $G \cong K_{m, m}$ (unique);
- $n = 2m$ with $m \ge 4$ even ($n \equiv 0 \pmod 4$): $G \in \lbrace K_{m, m},\; K_{m, m} - e,\; K_{m+1, m-1} \rbrace$ (exact three graphs).

### 3. Disproof of Bounded Multigraph Gap (Question 9.2 — Negatively Settled)

For each proper $\chi(G)$-colour partition $\pi$ of $G$, let $M_\pi$ be the multigraph on $\lbrace 1, \dots, \chi \rbrace$ with multiplicities $\mu_{ij}(\pi) = \max\lbrace 1, e(V_i, V_j) - |V_i| - |V_j| + 2 \rbrace$. Question 9.2 asks whether $\Delta(G) = |f(G) - \max_\pi (\mathrm{AT}(M_\pi) - \chi(G))|$ is bounded by a function of $\chi(G)$.

**Theorem 3.** The answer to Question 9.2 is **no** for every $\chi \ge 2$:
- For $\chi = 2$, $G_t = t \cdot K_{2,3}$ satisfies $f(G_t) = t$ and $\mathrm{AT}(M_\pi) - 2 = \lceil t/2 \rceil$ for every proper $2$-colouring $\pi$, so $\Delta(G_t) = \lfloor t/2 \rfloor \to \infty$.
- For every $\chi \ge 3$, the $(\chi - 2)$-connected graph $H_{t, \chi} = (t \cdot K_{2,3}) \vee K_{\chi - 2}$ ($t \ge \chi - 2$) has $\chi(H_{t, \chi}) = \chi$, $f(H_{t, \chi}) = t - (\chi - 2)$, and $\mathrm{AT}(M_\pi) - \chi \le \lceil t/2 \rceil$ for every proper $\chi$-colouring $\pi$, so $\Delta(H_{t, \chi}) \ge \lfloor t/2 \rfloor - (\chi - 2) \to \infty$.

## What Remains Open

The other open problems in Section 9 of [arXiv:2611.37757](https://arxiv.org/abs/2611.37757) remain open: Conjecture 7.5 / Question 9.1 (exact $\mathrm{AT}(M^+(\vec{m})) = D_0(\vec{m}) + 1$ for general complete multipartite graphs), Question 9.4 (purely combinatorial proof of Theorem 1.3), and Question 9.5 (paint-number analogue).

## Repository Contents

- `proof.tex` — self-contained LaTeX proof of Theorems 1, 2, and 3.
- `verify.py` — independent exact computational verification (direct graph polynomial expansion for small graphs, exhaustive check of all partitions for $n \le 40$, exhaustive extremal classification on small bipartite graphs, and exact polynomial checks of Theorem 3).
- `test_verify.py` — unit test suite (`python3 -W error -m unittest -v`).

## Verification

```bash
python3 -W error verify.py
python3 -W error -m unittest -v test_verify.py
```

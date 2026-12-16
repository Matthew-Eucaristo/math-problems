# Complete Classification of Tame and Strongly Tame Kneser Graphs ($2k + 1 \le n \le 3k - 2$)

Complete resolution of **Question `q:kneser`** from Víctor Mijailovic and Mircea Petrache, *Lin–Lu–Yau Curvature by Counting: Closed Formulas at Pairs of Vertices* ([arXiv:2612.06772](https://arxiv.org/abs/2612.06772), December 2026), together with the exact closed-form Lin–Lu–Yau curvature of every odd graph $O_{k+1} = K(2k+1, k)$ at every distance.

## Main Results

**Theorem 1 (Complete Classification of Tameness and Strong Tameness).** For all integers $k \ge 3$ and $2k + 1 \le n \le 3k - 2$, the following three conditions are equivalent for the Kneser graph $K(n, k)$:
1. $K(n, k)$ is **tame** at every pair of distinct vertices;
2. $K(n, k)$ is **strongly tame** at every pair of distinct vertices;
3. Either **$n = 2k + 1$** (all odd graphs $O_{k+1}$, $k \ge 3$), or **$n = 2k + 2$ and $k \not\equiv 3 \pmod 4$** (all $k \ge 4$ with $k \equiv 0, 1, 2 \pmod 4$).

Specifically:
- **Obstruction 1 ($2k + 3 \le n \le 3k - 2$, $r = n - 2k \ge 3$):** At every adjacent pair ($s = 0, d = 1$), the orbit $O_{k-r+1} \subseteq \Gamma^0_y(x)$ of size $r\binom{k}{r-1}$ has all its $B^0$-neighbors inside $O'_{k-1}$ of size $rk < r\binom{k}{r-1}$, violating Hall's Marriage Condition.
- **Obstruction 2 ($n = 2k + 2$, $k = 4m + 3$, $m \ge 1$):** At intersection size $s = 2m + 1$ ($d = 2m + 2$), the orbit $O_{2m+1} \subseteq \Gamma^{-1}_y(x)$ of size $(2m+2)(2m+3)$ has all its $B^{-1}$-neighbors inside $O'_{2m+2}$ of size $(m+1)(2m+3) = \frac{1}{2}|O_{2m+1}|$, violating Hall's Marriage Condition.
- **Positive cases ($n = 2k + 1$, and $n = 2k + 2$ with $k \not\equiv 3 \pmod 4$):** Every orbit in $\Gamma^{-1}, \Gamma^0, \Gamma^1$ admits a witness in its own twin orbit (yielding regular nonempty bipartite subgraphs, hence perfect matchings), and no mixed pair touches $\Gamma^R$ or $\Gamma^h$ (yielding strong tameness via the covering condition).

**Theorem 2 (Exact Lin–Lu–Yau Curvature of All Odd Graphs).** For every $k \ge 2$ and every pair of vertices $x, y$ of the odd graph $O_{k+1} = K(2k + 1, k)$ at distance $d = d(x, y) \in \{1, \dots, k\}$,
$$\kappa_{\mathrm{LLY}}(x, y) = \begin{cases}
\dfrac{2(d - k)}{(k + 1)d} & \text{if } d \text{ is odd and } 1 \le d \le k - 2, \\[8pt]
\dfrac{k - 2}{2(k + 1)(k - 1)} & \text{if } k \text{ is even and } d = k - 1, \\[8pt]
\dfrac{3}{2k} & \text{if } k \text{ is odd and } d = k, \\[8pt]
\dfrac{3k + 2}{2k(k + 1)} & \text{if } k \text{ is even and } d = k, \\[8pt]
\dfrac{1}{k + 1} & \text{if } d \text{ is even and } 2 \le d \le k - 1.
\end{cases}$$
In particular, the sign alternation between negative curvature at odd distances ($d \le k - 2$) and positive curvature at even distances ($2 \le d \le k - 1$) holds for every odd graph $O_{k+1}$.

## Files

- `proof.tex`: Complete self-contained LaTeX proof.
- `verify.py`: Independent verifier checking exact maximum-weight matchings on full neighborhoods of $O_3, \dots, O_{12}$, $K(10, 4)$, $K(12, 5)$, $K(14, 6)$, Hall obstructions on $K(16, 7)$, $K(13, 5)$, $K(15, 6)$, $K(16, 6)$, and orbit-level strong tameness for $K(2k+2, k)$ ($k \le 50$).
- `test_verify.py`: Unit tests.

## Verification

```bash
python3 -W error verify.py
python3 -W error -m unittest
```

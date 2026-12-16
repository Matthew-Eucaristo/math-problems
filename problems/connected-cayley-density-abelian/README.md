# Closed Formula for Connected Intersection Density of $(C_{p^u} \times C_{p^v}) \times C_{q^a}$ (`arXiv:2611.26732`)

Complete analytic resolution of the **Open Problem** (Section 7) of *Connected Cayley Approximation of Power Graphs of Finite Groups* ([arXiv:2611.26732](https://arxiv.org/abs/2611.26732), November 2026).

## Main Results

For a finite group $G$, the connected intersection density is
$$\rho_{\mathrm{gen}}(G) = \frac{1}{|G|} \max_{\substack{S = S^{-1} \subseteq G \setminus \{e\} \\ \langle S \rangle = G}} \frac{\sum_{s \in S} c_G(s)}{|S|},$$
where $c_G(s) = |\{g \in G : g \text{ and } sg \text{ are power-adjacent in } G\}|$. The Open Problem of `arXiv:2611.26732` asks for a closed formula for $\rho_{\mathrm{gen}}\bigl((C_{p^u} \times C_{p^v}) \times C_{q^a}\bigr)$ in terms of distinct primes $p, q$ and integers $1 \le u \le v$, $a \ge 1$.

We prove:

1. **Theorem 1 (Exact Local Count on $P = C_{p^u} \times C_{p^v}$):** For every nonidentity $t \in P$ of order $p^r$ ($1 \le r \le v$) and $p$-height $h = \max\{k \ge 0 : t \in p^k P\} \in \{0, \dots, v - r\}$,
   $$c_P(t) = p^r + (p - 1)p^{r - 1} \sum_{k = 1}^{h} p^{\min(k, u) + k},$$
   and the exact number of elements of $P$ with order $p^r$ and height $h$ is
   $$N(r, h) = \Delta_r \Delta_h \bigl(p^{\min(r, \max(0, u - h)) + \min(r, \max(0, v - h))}\bigr).$$
2. **Theorem 2 (Exact Reduction to $P$):** Every optimal generating symmetric connection set $S$ of $G = P \times Q$ ($Q = C_{q^a}$) has the exact form
   $$S = \bigl(\{0\} \times (Q \setminus \{0\})\bigr) \;\sqcup\; \bigl(T \times \{0\}\bigr),$$
   where $T = -T \subseteq P \setminus \{0\}$ generates $P$, with density
   $$D(T) = \frac{(q^a - 1) p^{u+v} + \sum_{t \in T} c_P(t)}{p^{u+v}\bigl((q^a - 1) + |T|\bigr)}.$$
3. **Theorem 3 (Closed Formula for $\rho_{\mathrm{gen}}\bigl((C_{p^u} \times C_{p^v}) \times C_{q^a}\bigr)$):** Ordering the distinct weights $w_1 > w_2 > \dots > w_L$ of $c_P$ on $pP \setminus \{0\}$ with multiplicities $m_1, \dots, m_L$,
   $$\rho_{\mathrm{gen}}\bigl((C_{p^u} \times C_{p^v}) \times C_{q^a}\bigr) = \max_{(s_0, W_0) \in \mathcal{B}} \; \max_{0 \le j \le L} \frac{(q^a - 1) p^{u+v} + W_0 + \sum_{i=1}^{j} m_i w_i}{p^{u+v}\bigl((q^a - 1) + s_0 + \sum_{i=1}^{j} m_i\bigr)},$$
   where the minimal primitive base set $\mathcal{B}$ is:
   - $\{(2, 4)\}$ if $p = 2, u = v = 1$ (collapsing directly to $\rho_{\mathrm{gen}}(C_2^2 \times C_{q^a}) = \frac{q^a}{q^a + 1}$);
   - $\{(3,\, 2 + 2^{v+1}),\; (4,\, 2^{v+2})\}$ if $p = 2, u = 1, v \ge 2$;
   - $\{(4,\, 4 p^v)\}$ in all remaining cases ($p$ odd, or $u \ge 2$).

## Proof vs. Computation

- **Analytic proofs** of Theorems 1–3 are completely self-contained in [`proof.tex`](proof.tex).
- **Computational verification** in [`verify.py`](verify.py) and [`test_verify.py`](test_verify.py) independently checks:
  - exact agreement of Theorem 1 ($c_P(t)$ and $N(r,h)$) against direct group enumeration on $15$ groups $C_{p^u} \times C_{p^v}$;
  - exact agreement of Theorem 3 against exhaustive inverse-orbit dynamic programming (matching the GAP algorithm of `arXiv:2611.26732`) across $8$ groups $(C_{p^u} \times C_{p^v}) \times C_{q^a}$, including $C_6 \times C_2$ ($3/4$, matching Table 1 of `arXiv:2611.26732`).

## Running Verification

```bash
python3 -W error verify.py
python3 -W error -m unittest -v test_verify.py
```

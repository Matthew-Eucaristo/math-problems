# Bivariate, Union, and Relaxed-Center Generating Functions for Constant-Sum Gap Partitions (`arXiv:2611.06417`)

Complete analytic resolution of the generating-function summation and odd--even asymmetry questions from the Conclusion of *On Partitions with Constant-Sum Gap Sequences* ([arXiv:2611.06417](https://arxiv.org/abs/2611.06417), November 2026).

## Main Results

For a fixed integer $C \ge 0$, $\mathcal{P}_C$ is the set of nonempty integer partitions $\lambda = (\lambda_1 \le \lambda_2 \le \dots \le \lambda_k)$ whose successive gaps $d_i = \lambda_{i+1} - \lambda_i$ ($1 \le i \le k - 1$) satisfy $d_i + d_{k-i} = C$ for all $1 \le i \le k - 1$. The Conclusion of `arXiv:2611.06417` asks what generating function results from summing or combining $\mathcal{P}_C$ over all $C \ge 0$, and asks to investigate the asymmetry between the odd- and even-length cases (notably the vanishing of $\mathcal{P}_C^{\mathrm{even}}$ for odd $C$).

We prove:

1. **Theorem 1 (Overlap Structure, Bivariate GF, and Exact Union GF for $\mathcal{P}_{\mathrm{all}} = \bigcup_{C \ge 0} \mathcal{P}_C$):**
   - For $C \ne C'$, $\mathcal{P}_C \cap \mathcal{P}_{C'} = \mathcal{P}(1)$ (the $1$-part partitions), whereas for every length $k \ge 2$ the families $\mathcal{P}_C(k)$ are pairwise disjoint (since $C = d_1 + d_{k-1}$).
   - Summing $x^C \sum_{\lambda \in \mathcal{P}_C} q^{|\lambda|}$ over all $C \ge 0$ yields the exact closed-form bivariate generating functions
     $$F^{\mathrm{odd}}(q, x) = \frac{1}{1-x}\frac{q}{1-q} + \sum_{m \ge 1} \frac{q^{2m+1}}{(q; q^2)_{m+1}} \sum_{S \subseteq \{1,\dots,m\}} (-1)^{|S|} \frac{q^{\sum_{j \in S}(2j-1)}}{1 - x \, q^{\binom{m+1}{2} + \sum_{j \in S}(2j-1)}},$$
     $$F^{\mathrm{even}}(q, x) = \sum_{m \ge 1} \frac{q^{2m}}{(q^2; q^2)_m} \sum_{S \subseteq \{1,\dots,m-1\}} (-1)^{|S|} \frac{q^{2\sum_{j \in S} j}}{1 - x^2 \, q^{m^2 + 4\sum_{j \in S} j}}.$$
   - Setting $x = 1$ on $k \ge 2$ and counting $1$-part partitions once gives the exact generating function of the union $\mathcal{P}_{\mathrm{all}} = \bigcup_{C \ge 0} \mathcal{P}_C$.
2. **Theorem 2 (Exact Unbounded-Multiplicity Bijection for $\mathcal{P}_{\mathrm{all}}$):**
   For every $m \ge 1$, $\mathcal{P}_{\mathrm{all}}^{\mathrm{odd}}(2m+1)$ bijects onto $\mathcal{U}_m^{\mathrm{odd}} \times \mathbb{Z}_{\ge 0}$ (unrestricted partitions into odd parts $\le 2m+1$ containing $2m+1$) with weight relation $|\lambda| = |\mu| + (M(\mu) + s)\binom{m+1}{2}$, where $M(\mu) = \max_{1 \le j \le m} \mathrm{mult}_{2j-1}(\mu)$. Analogously, $\mathcal{P}_{\mathrm{all}}^{\mathrm{even}}(2m)$ bijects onto $\mathcal{U}_m^{\mathrm{even}} \times \mathbb{Z}_{\ge 0}$ with $|\lambda| = |\mu| + (\lceil M(\mu)/2 \rceil + s) m^2$.
3. **Theorem 3 (Relaxed-Center Even Family & Exact Parity Decomposition):**
   Dropping the self-paired central constraint $2 d_m = C$ (keeping $d_i + d_{2m-i} = C$ for $1 \le i \le m - 1$ with $d_m \ge 0$ free) defines a family $\widetilde{\mathcal{P}}_C^{\mathrm{even}}(2m)$ that is nonempty for **all** $C \ge 0$ (odd and even) with exact generating function
   $$\sum_{\lambda \in \widetilde{\mathcal{P}}_C^{\mathrm{even}}(2m)} q^{|\lambda|} = \frac{q^{2m + C\binom{m}{2}}}{(1 - q^m)(q^2; q^2)_m} \prod_{j=1}^{m-1} \bigl(1 - q^{2(C+1)j}\bigr).$$
   Re-imposing $2 d_m = C$ extracts the single term $d_m = C/2$ of weight $m d_m = Cm/2$ when $C$ is even (giving $C\binom{m}{2} + Cm/2 = Cm^2/2$) and vanishes identically when $C$ is odd.

## Proof vs. Computation

- **Analytic proofs** of Theorems 1–3 are completely self-contained in [`proof.tex`](proof.tex).
- **Computational verification** in [`verify.py`](verify.py) and [`test_verify.py`](test_verify.py) exhaustively generates all integer partitions of $n$ for $1 \le n \le 26$ and verifies exact coefficient-by-coefficient equality with:
  1. the bivariate generating functions $F^{\mathrm{odd}}(q, x)$ and $F^{\mathrm{even}}(q, x)$,
  2. the union generating function $\sum_{\lambda \in \mathcal{P}_{\mathrm{all}}} q^{|\lambda|}$,
  3. the unbounded-multiplicity bijections of Theorem 2, and
  4. the relaxed-center generating function of Theorem 3 for both odd and even $C \in \{0, 1, 2, 3, 4\}$.

## Running Verification

```bash
python3 -W error verify.py
python3 -W error -m unittest -v test_verify.py
```

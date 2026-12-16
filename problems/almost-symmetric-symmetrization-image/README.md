# Non-Surjectivity and Image Obstructions for the Symmetrization Map on Almost Symmetric Numerical Semigroups (`arXiv:2611.14268`)

Complete analytic resolution of the open surjectivity question from *A Symmetrization for Almost Symmetric Numerical Semigroups* ([arXiv:2611.14268](https://arxiv.org/abs/2611.14268), November 2026).

## Main Results

In `arXiv:2611.14268`, the symmetrization map $\Phi : \mathcal{AS} \to \mathcal{S}$ sends each proper almost symmetric numerical semigroup $S$ (of type $t$ and pseudo-Frobenius numbers $f_1 < \dots < f_t = \mathrm{F}(S)$) to the symmetric numerical set $S' = \Phi(S)$ obtained by deleting rows $R_{f_1}, \dots, R_{f_{t-1}}$ from the Young diagram $Y_S$. Section 5 asks whether $\Phi : \mathcal{AS} \to \mathcal{S}$ is surjective and asks to characterize its image.

We prove:

1. **Theorem 1 (Non-surjectivity & Universal Obstruction):** For every proper almost symmetric numerical semigroup $S \in \mathcal{AS}$, its symmetrization $S' = \Phi(S)$ satisfies $1 \notin S'$ (equivalently, $\min(S' \setminus \{0\}) \ge 2$ and $\mathrm{F}(S') - 1 \in S'$). In particular, $\Phi$ misses all $2^{(F'-3)/2}$ symmetric numerical sets containing $1$ at every odd Frobenius number $F' \ge 3$, so $\Phi : \mathcal{AS} \to \mathcal{S}$ is **not surjective**.
2. **Theorem 2 (Complete Classification of $\mathrm{im}(\Phi)$ with $2 \in S'$):** A proper symmetric numerical set $S' \in \mathcal{S}$ with $2 \in S'$ belongs to $\mathrm{im}(\Phi)$ **if and only if** $S'$ is the hyperelliptic symmetric numerical semigroup
   $$S' = \langle 2, F' + 2 \rangle = \{0, 2, 4, \dots, F' - 1, F' + 1, \rightarrow\}.$$
   Consequently, for every odd $F' \ge 5$, $\Phi$ misses at least $\frac{3}{4} \cdot 2^{(F'-1)/2} - 1$ of the $2^{(F'-1)/2}$ symmetric numerical sets with Frobenius number $F'$; in particular, $S'_* = \{0, 2, 3, 6, 8, \rightarrow\}$ is the smallest counterexample with $1 \notin S'$.
3. **Theorem 3 (Exact Infinite Fibers at $F' = 1$ and $F' = 3$):**
   - $\Phi^{-1}(\{0, 2, \rightarrow\}) = \{\{0, m, m+1, \rightarrow\} : m \ge 2\}$ (all ordinary numerical semigroups).
   - $\Phi^{-1}(\{0, 2, 4, \rightarrow\}) = \{\langle 2, 5 \rangle\} \cup \{\{0, m, m+2, m+3, \rightarrow\} : m \ge 3\}$.
   - For every odd $F' \ge 5$, $\Phi^{-1}(\langle 2, F' + 2 \rangle) = \{\langle 2, F' + 2 \rangle\}$ is a singleton.

## Proof vs. Computation

- **Analytic proofs** of Theorems 1–3 are completely self-contained in [`proof.tex`](proof.tex).
- **Computational verification** in [`verify.py`](verify.py) and [`test_verify.py`](test_verify.py) exhaustively generates all $789$ almost symmetric numerical semigroups with Frobenius number $F \le 21$, computes $\Phi(S)$ for each, and verifies:
  1. $1 \notin \Phi(S)$ for every $S$,
  2. whenever $2 \in \Phi(S)$, $\Phi(S) = \langle 2, F' + 2 \rangle$ and $S$ belongs to the exact fiber classification of Theorem 3, and
  3. the exact counts $|\mathcal{AS}_F|$, $|\mathcal{S}_F|$, $|\mathcal{NS}_F|$ for $F \le 15$ match Table 1 of `arXiv:2611.14268`.

## Running Verification

```bash
python3 -W error verify.py
python3 -W error -m unittest -v test_verify.py
```

# Complete Classification of Maximal Universal EFX Drafts on $K_n$ (`arXiv:2611.41596`)

Complete analytic proof of **Conjecture `conj:2n`** (**Problem 2: Maximal drafts**) of Marcin Anholcer, Maciej Bartkowiak, Bartłomiej Bosek, and Jarosław Grytczuk, *How long can a draft be fair? Picking orders that guarantee EFX for every Borda profile* ([arXiv:2611.41596](https://arxiv.org/abs/2611.41596), November 2026).

## Main Results

For $n \ge 3$ agents on the complete envy graph $K_n$, a picking sequence (word) $W \in [n]^m$ of length $m$ is **universal** if sincere greedy picking along $W$ yields an EFX allocation for every positive-Borda valuation profile. In `arXiv:2611.41596`, the authors prove that $2n$ is the maximum universal length for $n \ge 5$, construct $n!\, 2^{n-1}$ universal words of length $2n$ (Proposition `prop:many`) and $n!$ universal words of length $2n - 1$, verify computationally for $3 \le n \le 6$ that no other universal words of these lengths exist, and conjecture that this classification holds for all $n \ge 3$ (Conjecture `conj:2n` / Problem 2).

We prove **Theorem 1 (Complete Proof of Conjecture `conj:2n` for all $n \ge 3$):**

1. **Length $m = 2n$:** A word $W \in [n]^{2n}$ is universal for $K_n$ if and only if, after relabelling agents so that the second half of $W$ is $n\,(n-1)\cdots 1$, the first half is a permutation of $[n]$ in which every agent $a \in [n]$ occupies a position $p_a(1) \le a + 1$. In particular, there are **exactly $n!\, 2^{n-1}$** universal words of length $2n$ for $K_n$.
2. **Length $m = 2n - 1$:** A word $W \in [n]^{2n-1}$ is universal for $K_n$ if and only if it is one of the **exact $n!$** agent relabellings of
   $$n\, 1\, 2 \cdots (n - 1)\, (n - 1) \cdots 2\, 1.$$

Both halves follow in elementary closed form from the paper's count-gap and late-pick witness (Corollary `cor:tests`):
- At length $2n$, every agent owns $2$ goods and satisfies $p_i(1) + p_i(2) \le 2n + 2$, which immediately forbids any agent from having $p_i(1) \ge n + 1$ (else $p_i(1) + p_i(2) \ge 2n + 3$); hence the two halves are both permutations of $[n]$ and $p_a(1) \le a + 1$ after ordering by second picks.
- At length $2n - 1$, there is one singleton (forced to turn $1$) and $n - 1$ pair owners, each satisfying $p_i(1) + p_i(2) \le 2n + 1$. Summing over all $n - 1$ pairs gives $\sum_{t=2}^{2n-1} t = (n - 1)(2n + 1)$, forcing exact equality $p_i(1) + p_i(2) = 2n + 1$ for every pair owner and uniquely fixing the word up to relabelling.

## Proof vs. Computation

- **Analytic proof** of Theorem 1 (both lengths $2n$ and $2n - 1$, for all $n \ge 3$) is completely self-contained in [`proof.tex`](proof.tex).
- **Computational verification** in [`verify.py`](verify.py) and [`test_verify.py`](test_verify.py) implements the exact $O(m)$-per-arc defect formula of Theorem `thm:exact` (`arXiv:2611.41596`) from scratch and independently verifies:
  - exhaustive enumeration of all canonical words of lengths $2n$ and $2n - 1$ for $n = 3, 4, 5$ confirms exact counts $2^{n-1}$ (up to relabelling) and $1$ (up to relabelling);
  - exact defect $\delta_{ij}(W) \le 0$ for all $2^{n-1}$ canonical words of length $2n$ and the canonical word of length $2n - 1$ for $3 \le n \le 10$, plus negative mutation checks confirming any violation of $p_a(1) \le a + 1$ or $p_i(1) + p_i(2) = 2n + 1$ breaks universality.

## Running Verification

```bash
python3 -W error verify.py
python3 -W error -m unittest -v test_verify.py
```

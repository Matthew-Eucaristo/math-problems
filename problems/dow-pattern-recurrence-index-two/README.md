# Exact Enumeration of Double Occurrence Words with Pattern Recurrence Index Two (`arXiv:2612.00880`)

This repository proves **Conjecture 1 (`conj:two`)** of *Pattern Recurrence Indices of Double Occurrence Words* ([arXiv:2612.00880](https://arxiv.org/abs/2612.00880), December 2026).

## Main Result

**Theorem 1 (Proof of Conjecture 1 of `arXiv:2612.00880`).** For every integer $n \ge 3$, the number of leximin double occurrence words (DOWs) of size $n$ with pattern recurrence index $\mathrm{PI}(w) = 2$ is
$$a_{n, 2} = \frac{7}{3} n^3 - 6 n^2 - \frac{7}{3} n + 10.$$

## Proof Overview

For any leximin DOW $w$ of size $n \ge 3$ with $\mathrm{PI}(w) = 2$, call a subset $B \subsetneq [n]$ a *valid first reduction* if $B$ occurs as two disjoint contiguous blocks forming a repeat ($u \cdots u$) or return ($u \cdots u^R$) in $w$ whose removal leaves a $\mathrm{PI} = 1$ word ($R_m$ or $M_m$).

1. **Exact count of maximal valid pairs (Lemma 1):** Every inclusion-maximal valid first reduction $B$ corresponds bijectively to a local non-extensible insertion tuple $(k, \mathrm{btype}, \mathrm{itype}, i, j)$, yielding the exact count
   $$N_1(n) = \frac{8}{3} n^3 - 5 n^2 + \frac{7}{3} n - 10 \qquad (n \ge 3).$$
2. **Disjointness and at-most-two bound (Lemma 2):** Distinct inclusion-maximal valid first reductions $B_1, B_2$ of a $\mathrm{PI}(w) = 2$ word are always disjoint, and every such word admits at most two inclusion-maximal valid first reductions.
3. **Exact count of two-reduction words (Lemma 3):** Partitioning by $c = n - |B_1| - |B_2|$ gives $10n - 22$ ($c = 0$), $8(n - 2)$ ($c = 1$), $2(c + 2)(n - c - 1)$ ($2 \le c \le n - 3$), and $2$ ($c = n - 2$) for all $n \ge 4$ (and $N_2(3) = 12$), summing to
   $$N_2(n) = \frac{1}{3} n^3 + n^2 + \frac{14}{3} n - 20 \qquad (n \ge 3).$$
4. **Inclusion–exclusion:** $a_{n, 2} = N_1(n) - N_2(n) = \frac{7}{3} n^3 - 6 n^2 - \frac{7}{3} n + 10$.

## Files

- `proof.tex` — Complete self-contained analytic proof of Theorem 1 and Lemmas 1–3.
- `verify.py` — Independent verifier: checks $a_{n, 2}$, $N_1(n)$, $N_2(n)$, $N_{\ge 3}(n) = 0$, disjointness of $B_1, B_2$, the insertion bijection, and the exact $c$-layer counts exhaustively for $n = 3, \dots, 9$ (and $a_{n, 2}$ up to $n = 12$).
- `test_verify.py` — Unit tests (`python3 -W error -m unittest`).

## Usage

```bash
python3 -W error verify.py
python3 -W error -m unittest -v
```

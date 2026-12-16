# Cycle Structure of Bifix-Free Shift-Invariant Maps (`arXiv:2611.41513`)

This repository proves the **Bifix-Free Cycle Structure Conjecture** of *Shift-invariant functions with the polynomial composition property* ([arXiv:2611.41513](https://arxiv.org/abs/2611.41513), November 2026).

## Main Result

**Theorem 1 (Proof of Conjecture of `arXiv:2611.41513`).** For every integer $m \ge 2$, every bifix-free binary string $a = a_1 \ldots a_m \in \{0, 1\}^m$, and every integer $n \ge 1$ not divisible by $m$:
1. The shift-invariant map $f_a = \mathrm{id} + *a_1 \ldots a_m$ on $\mathbb{F}_2^n$ is a permutation whose cycle lengths are all powers of $2$.
2. For every $j \ge 1$, the number $z^{(a)}(j, n)$ of cyclic binary words of length $n$ avoiding the iterated landscape pattern $P_j(a) = (a_1 \ldots a_{m-1}\, *)^{j-1} a_1 \ldots a_m$ is independent of the choice of bifix-free string $a \in \{0, 1\}^m$.
3. Consequently, the cycle structure of $f_a$ on $\mathbb{F}_2^n$ is identical to the cycle structure of $\chi^{(m)}$ on $\mathbb{F}_2^n$.

## Proof Overview

Because $a = a_1 \ldots a_m$ is bifix-free, the landscape $c = *a_1 \ldots a_m$ is quasi-conserved with special index $q = m$, so its iterates satisfy $f_a^{2^r} = \mathrm{id} + \gamma_{2^r}^{(a)}$ on $\mathbb{F}_2^n$. Thus $|\mathrm{Fix}(f_a^{2^r})| = z^{(a)}(2^r, n)$.

The key structural lemma (Lemma 1) shows that whenever two occurrences of $P_j(a)$ in $\mathbb{Z}_n$ ($m \nmid n$) overlap—or a single occurrence wraps around when $jm > n$—at a shift $s \not\equiv 0 \pmod m$, the suffix $a_{r+1} \ldots a_m$ of the last block of one copy must coincide with the prefix $a_1 \ldots a_{m-r}$ of a block of the other copy ($r = s \bmod m \in \{1, \dots, m-1\}$), contradicting bifix-freeness. At shifts $s \equiv 0 \pmod m$, every overlapping pair of fixed bits compares identical indices of $a$ and therefore matches automatically. By inclusion–exclusion over all $S \subseteq \mathbb{Z}_n$, every term $N_a(S)$ is independent of $a$, proving $z^{(a)}(j, n) = z^{(\chi^{(m)})}(j, n)$ for all $j, n$ ($m \nmid n$), and Möbius inversion over powers of $2$ gives identical cycle counts.

## Files

- `proof.tex` — Complete self-contained analytic proof of Theorem 1 and Lemma 1.
- `verify.py` — Independent verifier: exhaustively checks all bifix-free strings of lengths $m = 2, 3, 4, 5$ on $\mathbb{F}_2^n$ ($n \le 11$, $m \nmid n$), verifying identical cycle structures, identical fixed-point counts $z^{(a)}(2^r, n)$, and the non-overlap lemma.
- `test_verify.py` — Unit tests (`python3 -W error -m unittest`).

## Usage

```bash
python3 -W error verify.py
python3 -W error -m unittest -v
```

# Cyclic Hamilton Cycle Decompositions of Carousel Tournaments

Complete resolution of the prime-power and semiprime cases of **Problem 1.2** in Hongci Liao, Yongju Peng, Guang Li, and Yingbin Ma, *Cyclic Hamilton Cycle Decompositions of Carousel Tournaments of Order* $pq$ ([arXiv:2610.07102](https://arxiv.org/abs/2610.07102), October 2026).

## Problem

For an odd integer $n \ge 3$, the **carousel tournament** is the Cayley tournament

```math
T_n = \mathrm{Cay}\bigl(\mathbb{Z}_n,\, \lbrace 1, 2, \dots, (n-1)/2 \rbrace\bigr).
```

A Hamilton cycle decomposition of $T_n$ is **cyclic** if it is invariant under translation $x \mapsto x + 1$. Liao, Peng, Li, and Ma asked for which odd integers $n$ the tournament $T_n$ admits a cyclic Hamilton cycle decomposition (Problem 1.2), proving existence for $n = pq$ with primes $7 \le p < q$ and leaving open $p \in \lbrace 3, 5 \rbrace$ and all other odd composite orders.

## Main Results

All results below are proved analytically in [`proof.tex`](proof.tex):

1. **Theorem 1 (Prime-Power Obstruction):** For every odd prime $p \ge 3$ and every integer $k \ge 2$, the carousel tournament $T_{p^k}$ admits **no** cyclic Hamilton cycle decomposition.
2. **Theorem 2 (Impossibility for $T_{15}$ and $T_{21}$):** Neither $T_{15}$ nor $T_{21}$ admits a cyclic Hamilton cycle decomposition.
3. **Theorem 3 (Exact Resolution for $p = 3$):** For every prime $q \ge 11$, $T_{3q}$ admits a cyclic Hamilton cycle decomposition.
4. **Theorem 4 (Exact Resolution for $p = 5$):** For every prime $q \ge 7$, $T_{5q}$ admits a cyclic Hamilton cycle decomposition.
5. **Corollary 1 (Complete Classification of Odd Semiprimes):** Combined with Liao–Peng–Li–Ma ($7 \le p < q$), for any two odd primes $3 \le p \le q$,

```math
T_{pq} \text{ admits a cyclic Hamilton cycle decomposition} \iff p < q \text{ and } pq \notin \lbrace 15, 21 \rbrace.
```

## Proof Idea

- **Obstruction (Theorems 1–2):** Under the conjugation action of $\mathbb{Z}_n$ on a cyclic decomposition $\mathcal{F}$ of size $(n-1)/2 < n$, every orbit has size $d \mid n$ with $d < n$, and its step set $D(\mathcal{O})$ cannot contain any multiple of $d$ (when $d > 1$) or any non-unit (when $d = 1$). For $n = p^k$, every divisor $d < p^k$ divides the arc step $p^{k-1} \in S_{p^k}$, trapping the cycle through $0 \to p^{k-1}$ inside the proper subgroup $p^{k-1}\mathbb{Z}_{p^k}$. For $n = 15$, steps $3$ and $5$ force orbits of sizes $5$ and $3$, exceeding $|S_{15}| = 7$. For $n = 21$, all three choices for the size-$3$ orbit containing $7$ violate the modular sum condition $\gcd(\sum D_r, 21) = r$.
- **Universal Zigzag Lemma (no primitive roots, no Hall's theorem):** For every odd $q = 2m + 1 \ge 5$, an explicit two-half zigzag cycle on $\mathbb{Z}_q$ (odd differences in the first half, even differences in the remaining contiguous interval) yields a Hamiltonian difference sequence missing $m + 1$, doubling $\lbrace 1, m \rbrace$, and using every other nonzero residue once. Scaling by $p \in \mathbb{Z}_q^*$ automatically places the missing residue $p(m+1) \equiv -pm \pmod q$ outside $A_q = p\lbrace 1, \dots, m \rbrace$, giving a direct constructive proof for all $T_{3q}$ ($q \ge 11$) and $T_{5q}$ ($q \ge 7$).

## Remaining Open Directions

Problem 1.2 of [arXiv:2610.07102](https://arxiv.org/abs/2610.07102) remains open for general odd composite orders $n$ that are neither prime powers nor semiprimes, such as $n = p^2 q$ (e.g., $n = 45, 63, 75$) and products of three or more distinct odd primes (e.g., $n = 105 = 3 \cdot 5 \cdot 7$).

## Verification

Run the zero-dependency independent verifier and unit test suite:

```bash
python3 -W error verify.py
python3 -W error -m unittest -v test_verify.py
```

`verify.py` verifies:
- the Universal Zigzag Lemma for every odd $q \in [5, 199]$;
- exhaustive non-existence checks for $T_9, T_{15}, T_{21}, T_{25}, T_{27}$;
- full constructive decompositions of $T_{3q}$ for all primes $11 \le q < 200$ and $T_{5q}$ for all primes $7 \le q < 200$;
- direct definition-level arc-partition and translation-invariance verification on $T_{33}, T_{35}, T_{39}, T_{51}, T_{55}, T_{57}, T_{65}$.

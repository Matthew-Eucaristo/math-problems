# Defective moduli from the Fibonacci residue image

[Yubo Ding, arXiv:2612.29266v1, §7, open problem 3](https://arxiv.org/pdf/2612.29266v1#page=15) asks for the moduli with incomplete block differences in terms of Fibonacci residues. Use $m\ge2$, $F_0=0$, $F_1=1$, and write $B(k)=\sum_j c_j F_j$ modulo $m$ for the base-$m$ digits $c_j$ of $k$ starting with the units digit. Put $I=\{F_j\bmod m:0\le j<m^2\}$.

**Criterion.** A positive shift $q$ with $\Delta_m(q)\ne\mathbb Z/m\mathbb Z$ exists exactly when $I$ omits a residue. Shift one witnesses every defective modulus, since $\Delta_m(1)=I-1$. If $I$ is full, every positive shift has full coverage. Shift zero always gives just zero.

## A test for each individual shift

Take $h=m^d\ge q$. For each $0\le x<h$ include the following residues, then take the union.

- If $x+q<h$, include $B(x+q)-B(x)$.
- If $x+q\ge h$, include $B(x+q-h)-B(x)-F_{d+1}+I$.

This union is exactly $\Delta_m(q)=\{B(k+q)-B(k):k\ge0\}$. In particular this also tests shifts of a defective modulus where coverage may return. For $m=8,11,12$ the missing residues at shift one are respectively $\{3,5\},\{3,5,6,8\},\{5\}$. To use the paper's formula for a particular remainder $r$, apply the test to both $q$ and $q+1$ and use (3.3). A missing block difference need not lower the number of distinct Parikh vectors for every remainder.

## Proof

The recurrence on adjacent Fibonacci residues is invertible on $m^2$ pairs. A repeated pair therefore supplies a period from the start, of length at most $m^2$. Every tail has image $I$.

Let $B_s$ use weights $F_{s+j}$. Adding one to a number with $t$ trailing digits $m-1$ changes $B_s$ by $F_{s+t+2}-F_{s+1}$, by summing the Fibonacci recurrence. Every $t$ occurs at $m^t-1$. This proves the shift-one formula. Write $k=x+hy$. Adding $q$ either leaves $y$ alone or increments it once. In the latter case its contribution ranges over $I-F_{d+1}$ independently of $x$. This proves both clauses of the test. When $q>0$, taking $x=h-q$ forces a carry, so a full image suffices for every such $q$.

## Reproduce

Use the repository's existing Lean 4.33.1 Mathlib environment. From the repository root run `cd problems/f3-forest-edge-indifference`, then `lake env lean -DwarningAsError=true ../pisano-defective-moduli/Coverage.lean`. The key theorems are `BlockDifference.exact_test`, `BlockDifference.unit_shift` and `BlockDifference.defective`. Run `python3 verify.py` in this directory to compare with an independent digit-by-digit carry automaton over 672 modulus and shift pairs.

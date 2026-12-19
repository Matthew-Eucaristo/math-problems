# Integrality when the two extremes straddle the middle

[Eric Babson and Einar Steingrímsson, arXiv:2612.05763v1, Question 7, pp. 11–12](https://arxiv.org/pdf/2612.05763v1#page=12) ask, in particular, which additional assumptions yield integrality for higher-degree means. This answers the sufficient-hypotheses part. For the different, unrestricted question, [a prior counterexample construction by NSXSHINOBI](https://itsdavis.com/solved-conjectures/results/babson-steingrimsson-integrality/audit/) addresses degrees at least four.

## A sufficient condition with no dash bound

Take a real linear combination of distinct open vincular patterns of lengths at most $d$. For a pattern of length $m$ number positions from zero and put $h=\lfloor m/2\rfloor$. Require the position of the smallest letter to be strictly less than $h$, and that of the largest strictly greater than $h$. Patterns shorter than three may instead be contiguous with any order. There is no restriction on the internal dashes for lengths at least three.

If the statistic is integer-valued on permutations through length $2d-1$, **each coefficient is an integer**. This recovers the coefficients themselves, so any nonnegative expression under the hypotheses stays nonnegative with the same support and length limit. For example, fully dashed increasing patterns of every length $m\ge3$ qualify. Their means are $\binom{n}{m}/m!$, of unbounded degree as $m$ varies.

## Separating the coefficients

A dash just before position $j$ permits a gap there, including one of size zero. For a target pattern $p$ of length $m$, put an extra letter at each of its dashes, then replace all letters by their ranks.

* At $j\le h$ insert letters above all originals, decreasing from left to right.
* At $j>h$ insert letters below all originals, also decreasing from left to right.

For example 1-2-3 gives 1, high, 2, low, 3 and standardizes to 2, 5, 3, 1, 4 using one-based values.

Consider an allowed occurrence of length $s\ge m$. If a high letter is used, the first such letter is the maximum. It has at most $h$ preceding selected letters, contradicting the condition that its position exceeds $\lfloor s/2\rfloor$. If a low letter is used, the last one is the minimum. It has at most $m-h-1$ following selected letters, whereas at least $s-\lfloor s/2\rfloor$ are needed. The short contiguous targets have no inserted letters.

Thus every occurrence at least as long as the target uses exactly the original letters. Its order is fixed and its dash set must contain the target's. The target itself occurs exactly once. Proceed by increasing length, and within each length by decreasing number of dashes. Subtracting the already integral contributions from the statistic on this permutation leaves exactly the desired coefficient.

## Reproduce

From the repository root run `cd problems/f3-forest-edge-indifference`, then `lake env lean -DwarningAsError=true ../vincular-integrality/Integral.lean` with the existing Lean 4.33.1 Mathlib environment. The theorem `Vincular.finite_integrality` uses actual permutations of `Fin n` with adjacency constraints. The argument includes the standardization of the auxiliary diagrams. The degree example above is explanatory and is not needed in the formal theorem.

Run `python3 verify.py` in this directory for an independent subsequence check through pattern length six.

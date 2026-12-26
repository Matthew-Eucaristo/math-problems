# How likely is a prescribed admissible-overlap set?

Karolína Jediná and Vít Jelínek ask for the proportion of permutations with exactly the overlaps 0, 1 and n, and more generally for the limiting law of any fixed profile X with n appended. See [*Avoiding All Patterns Except One*, §5, PDF p. 16](https://arxiv.org/pdf/2612.14788v1#page=16) and the [definition on p. 3](https://arxiv.org/pdf/2612.14788v1#page=3).

**Answer.** For X = {0,1} the limiting probability is approximately **0.427218619920270**. The recurrence below computes every finite probability and the limit to any prescribed precision. In fact the finite probability is the limit times (1−1/n), up to an additive error O_X(1/n²). These claims concern the question as stated in v1 and make no priority claim.

## A small square controls the law

A length j is an overlap when the first j entries, replaced by their ranks, form the same permutation as the j smallest entries in order of appearance. Write AO for the set of overlaps. Let

* F(n,X) be the probability of AO = X ∪ {n} for a uniform permutation of length n, with {0,1} ⊆ X and m = max X < n.
* F(1,{0}) = 1 and b = F(m,X ∖ {m}).
* H(n,j,s) = binom(j,s) binom(n−j,j−s) / binom(n,j), with impossible binomials zero.
* W(n,j,Y) = ∑ over s in Y of H(n,j,s) s! / j!.

Draw a dot at (position, value) for each entry. The first j columns and bottom j rows intersect in a square containing s dots with probability H(n,j,s). Given s, the permutation P induced by the first j columns is uniform. The s lowest entries of P specify the relative order of the first s entries of the permutation Q in the bottom j rows.

Conditional on P and s, these are the only constraints on Q. Indeed the s selected low values are a uniform subset of the j low values, and the other j−s low values appear in uniform order outside the first j columns. Thus Q is uniform among j!/s! possibilities. In particular Q = P is possible exactly when s ∈ AO(P), in which case its probability is s!/j!.

When Q = P, every overlap up to j is precisely an overlap of P. Consequently the probability of seeing exactly Y through j, with j ∈ Y, is

```text
W(n,j,Y) · F(j,Y ∖ {j}).
```

This identity accounts for the dependence between the two strips even when they occupy most of the matrix.

## Exact computation and convergence

Start with the event that the overlaps through m are X. Remove all cases with a **first** extra overlap j strictly between m and n. This disjoint decomposition gives

```text
F(n,X) = W(n,m,X) · b − ∑_{m<j<n} W(n,j,X ∪ {j}) · F(j,X).
```

For X = {0,1} the exact counts n! F(n,X) for n = 2,…,8 are 2, 2, 8, 40, 248, 1792 and 14744.

The limiting answer is the absolutely convergent series

```text
L(X) = b/m! − ∑_{j>m} F(j,X)/j!.
```

Here is a quantitative justification. In W(n,j,X ∪ {j}) separate the s = j term, equal to 1/binom(n,j). In the remaining sum put the factor s! when s ∈ X and zero otherwise. This random factor is 1 for s = 0 or 1, and bounded by m! in all cases. The probability that s ≥ 2 is at most the expected number of pairs in the square, namely binom(j,2)² / binom(n,2). The remaining sum is therefore 1/j! with error bounded by m! binom(j,2)² / (j! binom(n,2)). The same estimate applies directly to W(n,m,X) against 1/m!, keeping every term.

Summing these errors costs O_X(1/n²), since ∑ j⁴/j! converges. Among the separated terms the range 2 ≤ j ≤ n−2 contributes O(1/n²). The two endpoints cost 2/binom(n,2), and each interior term costs at most 1/binom(n,3) for n ≥ 6. The omitted factorial tail starting at n is O(1/n!). Hence

```text
F(n,X) = L(X) − F(n−1,X)/n + O_X(1/n²).
```

Boundedness first gives convergence with error O_X(1/n). Substitution at n−1 now gives the stated correction.

## Error certificate and support

We have F(j,X) ≤ b by the recurrence and W ≤ 1. Truncating after R ≥ m therefore overestimates L(X) by at most b/(R R!), since 1/(k+1)! ≤ 1/(k k!) − 1/((k+1)(k+1)!). In particular the limit is positive exactly when X occurs as the full overlap set of a permutation of size m. For b > 0 and m ≥ 2 use the bound at R = m. For m = 1 take R = 2 to obtain L ≥ 1/4.

Run `python3 -I -B verify.py` for rational enclosures at R = 18 and exhaustive checks against **every** permutation and possible profile through n = 8. Besides the example above the program gives L({0,1,2}) ≈ 0.375802612462685 and L({0,1,3}) ≈ 0.051902874848919.

Run `lean -DwarningAsError=true Tail.lean` under Lean 4.37.1 for the first-hit partition lemma and the cleared-denominator telescoping inequality. The conditional probability calculation and asymptotic estimates are proved in prose above.

# The CRY index is affine in the position of 2

Joel B. Lewis and Alejandro H. Morales, [A new way to compute values of the Kostant partition function](https://arxiv.org/abs/2612.15223), [§4.4, pp. 16–17](https://arxiv.org/pdf/2612.15223#page=17). The authors report two empirical patterns and ask for a formula. Does moving 1 preserve the index? Does moving 2 give an arithmetic progression with triangular common difference?

**Moving 1 preserves the index. Moving 2 gives an arithmetic progression once 1 is ignored. Its difference need not be triangular.**

| Permutation | 234651 | 324651 | 342651 | 346251 | 346521 |
|---|---:|---:|---:|---:|---:|
| CRY index | 16 | 28 | 40 | 52 | 64 |

The difference is 12, strictly between 10 and 15. If the 2 crosses the 1 there is a repeated value. The progression is indexed by the number of larger letters preceding 2.

## The coefficient counts partial flows

For each letter i let dᵢ count the larger entries to its left. Subtracting the paper's staircase from the inversion composition gives a demand dᵢ at i, since the larger entries to its right number n−i−dᵢ. The first coordinate is the source, with supply equal to the sum of these demands. The positive roots are the directed edges from earlier to later indices in the order source, 1, 2, …, n. A nonnegative integer flow on these edges is precisely a vector partition in the paper's definition.

Process the letters from n down to 3. At each letter, its outgoing flow has already been chosen. Split its demand plus that outgoing flow arbitrarily into nonnegative amounts from earlier vertices, including the source. Call the resulting set of partial flows P. It depends only on the relative order of the letters greater than 2. For p in P let u(p) be the flow already sent out of vertex 2.

There are exactly d₂ + u(p) + 1 ways to split the input to 2 between the source and 1. At 1 the source alone supplies the required amount. Conservation then settles the source. This gives

```text
cry(w) = |P| · d₂ + ∑ over p in P of (u(p) + 1).
```

For the order 3465 the only positive demand above 2 is one unit at 5. Each partial flow routes it from one of the source, 1, or 2 through any subset of 3 and 4 in increasing order. That gives 3 × 4 = 12 choices, of which four start at 2. The intercept is 12 + 4 = 16.

## Verification

[Index.lean](Index.lean) represents a flow by its incoming rows in descending order. Entries in a row also use descending order, ending with the source. `CRY.subtract_staircase` checks the demand conversion on permutations. `CRY.exhaustive`, `CRY.unique` and `CRY.conserves` check that the enumeration captures precisely the feasible row assignments, without duplicates, and that their total source supply is correct.

`CRY.affine_count` gives the slope as the number of assignments of the partial flows, and `CRY.unique_partial` checks that these assignments have no duplicates. `CRY.progression` proves the affine law for every size at least two. `CRY.one_invariant` proves invariance under removing 1 with the ambient size held fixed. The first argument of `cry` is the number of letters above 2. `CRY.nontriangular` proves the displayed formula for every placement with core 3465. The claim about the Ehrhart polynomial in §4.4 is motivation for the statistic and is outside this result.

```sh
(cd problems/f3-forest-edge-indifference && lake env lean -DwarningAsError=true ../cry-index/Index.lean)
python3 problems/cry-index/verify.py
```

The Python cross-check uses simple-root coordinates. It chooses multiplicities of all nonsimple positive roots, then fills the simple roots uniquely. It checks all 872 permutations of sizes two through six.

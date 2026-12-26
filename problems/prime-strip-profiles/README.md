# Realizing every increasing-root profile at lengths pᵃq

Mathilde Bouvel, Guillaume Fertin and Stéphane Vialette ask which lengths realize every upward-closed subset of the divisor poset in [*Equitable Increasing Decompositions of Permutations*, §5.2, PDF p. 33](https://arxiv.org/pdf/2612.05879v1#page=33). The paper confirms n = 12 by a complete search.

**Result.** This holds for every n = pᵃq with distinct primes p, q and a ≥ 1. The proof constructs a witness directly. The general question for unrestricted n remains open here.

A root count k means a partition into k increasing subsequences, all of length n/k. We consider only divisors strictly between 1 and n. Any multiple of a feasible count that divides n is feasible by cutting the subsequences into shorter pieces.

## Reduction to two counts

An upward-closed set is specified by its minimal elements. They are incomparable by divisibility. The divisors of n form two chains, the powers of p and q times powers of p. Thus there are at most two minima.

* With no minimum, take the decreasing permutation.
* With one minimum d, take d increasing blocks of length n/d in descending order of their value ranges. No increasing subsequence crosses blocks, so the feasible counts are exactly the multiples of d.
* With two minima, they are pⁱ and qpʲ with i > j. Set g = pʲ. Construct a permutation on N = n/g entries and concatenate g copies, again in descending order of value ranges. Equal length forces the same number of subsequences in each copy, so this multiplies the possible counts by g.

It remains to realize the two minima pⁱ⁻ʲ and q at length N. Write these coprime counts in numerical order as k < ℓ and put N = kℓt. Each count is at least two.

## Constructing the links

Use k consecutive increasing blocks of m = ℓt entries each. Start with all values in earlier blocks larger than those in later blocks. The k-root is present by construction. We want an ℓ-root of length h = kt.

For each boundary i from 1 to k−1 let rᵢ be the remainder of iℓ modulo k. It lies between 1 and k−1. Reserve the **first** rᵢ t entries of block i and the **last** (k−rᵢ)t entries of block i+1. These are adjacent ranges in value order. Redistribute their union so the entries in block i get the smallest rᵢ t values and the entries in block i+1 get the rest, keeping both blocks increasing.

For example, k = 3, ℓ = 5 and t = 1 gives these positions and values. The A and B portions each form a crossing increasing subsequence. Dots within each block are taken together.

```text
block             1             2             3
values       10 11 13 14 15 | 4 7 8 9 12 | 1 2 3 5 6
portion       A  A  .  .  . | B . . .  A | . . . B B
```

The allocations are disjoint. In units of t, an interior block i uses k−rᵢ₋₁ at its end and rᵢ at its beginning. Since rᵢ = (rᵢ₋₁+ℓ) mod k and ℓ > k, their sum is at most ℓ and differs from ℓ by a multiple of k. The first block uses ℓ mod k at its beginning. The last uses k−rₖ₋₁ = ℓ mod k at its end. This proves the same remainder property at both ends.

Each boundary gives one increasing subsequence of length h. The leftover entries in each block split into subsequences of length h, proving feasibility of ℓ.

## Ruling out unwanted counts

The only cross-block increasing pairs lie in the two reserved portions at one boundary. This follows because each redistribution acts on a disjoint interval of consecutive values and preserves comparisons with every value outside that interval. In particular no increasing subsequence can use three blocks. Any subsequence meeting two blocks has length at most h.

A count d < ℓ would require longer subsequences, all confined to individual blocks. Hence N/d must divide m, or equivalently k must divide d. Finally every divisor d of N that is a multiple of neither q nor pⁱ⁻ʲ is a power of p smaller than pⁱ⁻ʲ, hence smaller than or equal to ℓ and distinct from ℓ. These are exactly the unwanted divisors, and the argument excludes all of them.

## Checks

Run `python3 -I -B verify.py` to construct every permitted profile for n = 6, 10, 12, 18 and 20. An independent search over subsequence assignments recovers the profiles. The counts are 4, 4, 8, 8 and 8.

Run `lean -DwarningAsError=true Bridges.lean` with Lean 4.37.1 to check the arithmetic lemma that both reserved portions fit in an interior block and leave an integral number of tiles. The permutation construction and its completeness proof are in the text.

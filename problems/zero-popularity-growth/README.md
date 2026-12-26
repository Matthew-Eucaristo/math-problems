# A growth criterion for deleting rare consecutive patterns

Igor Kleiner asks for hypotheses under which deleting a pattern of zero limiting popularity preserves the other limits in [*Asymptotic popularities of consecutive patterns in permutations*, §11, PDF p. 27](https://arxiv.org/pdf/2612.19116v2#page=27). Here is a sufficient condition. It also applies when several rare patterns are deleted at once.

## Statement

Let Aₙ be the permutations avoiding a fixed finite set of **consecutive** patterns. Choose uniformly from Aₙ. Let R count all occurrences of a second finite family to be deleted, each of zero limiting popularity, so E[R] = o(n). Put Bₙ = {π in Aₙ with R = 0}.

1. If the factorial-normalized growth rate ρ = lim (|Aₙ|/n!)^(1/n) is positive, then B has this same growth rate. Equivalently the cost of conditioning on survival is subexponential, log(|Aₙ|/|Bₙ|) = o(n).
2. For any other consecutive pattern with occurrence count N, assume the original log moment rate
   Λ(t) = lim n⁻¹ log E[exp(tN)] exists near zero and is differentiable at zero. Then the limiting popularity in **both** classes is Λ′(0).

Thus growth and regularity of the original class suffice. The hypotheses do not require evaluating the new class's transfer operator. The zero-growth regime and nondifferentiable moment rates are outside this result.

## Why deletion costs no exponential rate

For 0 ≤ u ≤ 1 write Zₙ(u) = (1/n!) ∑ over Aₙ of u^R, with 0⁰ = 1. Split a uniform permutation of size n+m into two consecutive blocks. The two relative orders are independent uniform permutations, as each pair has the same binomial number of interleavings of value sets. Avoidance on the whole implies avoidance on each block. Each counted occurrence in a block persists in the full permutation and additional crossing occurrences only lower the weight. Therefore

```text
Zₙ₊ₘ(u) ≤ Zₙ(u) Zₘ(u).
```

The submultiplicative limit equals infₙ Zₙ(u)^(1/n), including when some term vanishes. For fixed positive u Jensen gives

```text
Zₙ(1) · exp(E[R] log u) ≤ Zₙ(u) ≤ Zₙ(1).
```

Hence the limit of the n-th roots is ρ for every positive u. In particular **each finite n** has Zₙ(u) ≥ ρⁿ. Send u down to zero in this finite polynomial to obtain |Bₙ|/n! ≥ ρⁿ. The reverse asymptotic bound follows from inclusion. This order of the two steps avoids any unproved uniform convergence.

## Why the other limits survive

Put μ = Λ′(0). Given δ > 0 choose a small t > 0 such that Λ(t) < t(μ+δ/2). Markov's inequality bounds the probability of N/n ≥ μ+δ by exp(−ct n) for some c > 0 and large n. Using a small negative t similarly bounds the opposite tail. Conditioning on R = 0 multiplies these estimates by at most |Aₙ|/|Bₙ| = exp(o(n)), so both tails still vanish. Since 0 ≤ N/n ≤ 1, the normalized means converge to μ in both classes.

## A nonempty test family

Forbid the length-four patterns whose first three entries increase. An increasing triple can then occur only at the right boundary. Delete also the length-four patterns whose last three entries increase. At most one deleted occurrence is possible in any permutation. Avoiding all increasing triples has positive factorial-normalized growth because it includes all permutations alternating between the lower and upper halves of the values, starting low. These have proportion 1/binom(n,⌊n/2⌋) ≥ 2⁻ⁿ. Thus the first conclusion applies even though the deleted patterns do occur. For every n ≥ 5 the old count is n times the new count at n−1, by appending an arbitrary final rank.

Run `python3 -I -B verify.py` for exact counts and the block inequalities at u = 0, 1/2 and 1 through size eight. Run `lean -DwarningAsError=true Blocks.lean` with Lean 4.37.1 for the block penalty implication under the stated power rules and the finite count inequality for conditioning. The limit and concentration arguments are written proofs above.

# Locating the Aldous transition by a single scan

Chenhui Lv and Sanming Zhou, [The Aldous property for normal Cayley graphs on symmetric groups defined by support sizes](https://arxiv.org/abs/2612.27624), [Problem 7.2](https://arxiv.org/pdf/2612.27624#page=36). In the intermediate case of Theorem 1.4(c)(iii), locate the switch between the representations indexed by (n−3,3) and (n−1,1), including a possible equality.

## Answer

Take t = tₙ from (39). Keep n−1 and n−t in I. Write a bit for each c from t+1 through n−2 in that order, with 1 meaning that n−c belongs to I. These are exactly the coordinates of (3).

Let w(c) be the difference between (9) and (11) multiplied by n(n−1)(n−5). For k = n−c use derangement numbers D₀ = 1 and Dₖ = kDₖ₋₁ + (−1)ᵏ. Then

```text
w(c) = choose(n,k) · [
    (n(n−5)(c−1) − c(c−1)(c−5)) Dₖ
    − 3(c−1)k(k−1) Dₖ₋₂
    − 2k(k−1)(k−2) Dₖ₋₃ ]
```

At k = 2 the last term vanishes. The formula then also follows directly from the character polynomial with no three-cycles.

1. Start with credit equal to w(1) + w(t) plus the sum of the positive optional weights.
2. For each optional c in order, subtract max(w(c), 0). If the result is nonnegative, write 0. Otherwise write 1 and add w(c) back.
3. Read the resulting bits as an unsigned binary integer. This is the zero-based position of the first nonnegative difference. Final credit zero gives a tie exactly at this word. Positive final credit gives a direct switch.

If the initial credit is negative there is no such word. In the specified large-n regime the paper proves the two extreme signs, so the scan succeeds. After computing the weights it takes one pass to total the positive terms and one decision per coordinate. The arithmetic is exact and the integers can be large.

At n = 19 and t = 6, the boundary is 10000000000, position 1024. At n = 41 and t = 7, it is 11 followed by thirty zeros, position 3221225472. Both give positive differences. For the small input n = 7 and t = 4 the two formulas tie at the first word. The paper's large-n conclusions need not hold at such inputs.

## Why this locates the transition

The credit is the largest possible scaled difference among completions of the prefix. The tentative subtraction computes that maximum after a zero. If it is negative, the entire zero branch is impossible. Otherwise the lexicographically first feasible completion belongs to the zero branch. The invariant determines the first feasible word even for arbitrary signed weights.

[Transition.lean](Transition.lean) defines the two scaled formulas separately, proves their difference additive and proves `first_nonnegative` for all n and t. The theorem `transition` also proves the strict signs on each side and that equality can occur only at the reported word, using the weight separation supplied by [Lemma 6.4](https://arxiv.org/pdf/2612.27624#page=31). Its `separated` hypothesis says that each optional weight exceeds the sum of later positive weights. The paper proves positivity and this separation for sufficiently large n. The interpretation of the formulas as eigenvalues and the reduction to these two representations are results of the paper. The Lean development starts from the explicit integer formulas and verifies the location algorithm, including the examples.

```sh
(cd problems/f3-forest-edge-indifference && lake env lean -DwarningAsError=true ../aldous-transition/Transition.lean)
python3 problems/aldous-transition/verify.py
```

The Python check uses the independent expression (53), enumerates permutation characters for 6 ≤ n ≤ 9, compares against a lexicographic search through n = 21, and checks all intermediate inputs through 800.

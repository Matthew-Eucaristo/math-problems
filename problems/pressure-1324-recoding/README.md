# A strict pressure improvement for 1324 at every positive weight

Reza Rastegar asks for sharper bounds on the pressure of 1324 in [*A Quadratic Bound for Stanley–Wilf Limits and Weighted Enumeration of Pattern-Avoiding Matrices*, §7, PDF p. 23](https://arxiv.org/pdf/2612.41305v1#page=23).

**Result.** For every finite w > 0, put

```text
x = √(w/(1+w))        r = x(1−x)        d = (1−x)⁴
T = 1 − r² + d        λ = (T + √(T²−4d))/2.
```

Then

```text
p₁₃₂₄(w) ≤ 2p₁₂₃(w) + 2 log λ  <  2p₁₂₃(w).
```

For example at w = 1 this lowers the upper bound from about 9.82358 to 9.73520. The result answers the request for a sharper bound. The exact function remains undetermined. We use Rastegar's coloring and a restriction on the possible color counts in **both** rows and columns.

## Weighted counting via multiplicities

A binary matrix avoids 1324 if no four ones, read by strictly increasing column, lie in four distinct rows of relative heights 1,3,2,4. Heights increase upward. The pressure is the limit of n⁻¹ log Zₙ, where Zₙ sums w to the number of ones over all avoiding n by n matrices.

Allow arbitrary nonnegative integer entries and give each individual copy of a point weight x². Require the support to avoid 1324. Summing positive multiplicities at one occupied cell gives

```text
x² + x⁴ + x⁶ + ... = x²/(1−x²) = w.
```

This preserves Zₙ exactly. A color belongs to the whole occupied cell, so all its copies have the same color.

## Four labels and a decoder

Use [Proposition 5.4 and its proof on pp. 17–18](https://arxiv.org/pdf/2612.41305v1#page=18). Scan columns left to right and within each column bottom to top. Color a point red if coloring it blue would complete a blue 132, or if a red point is strictly southwest of it. Otherwise color it blue. Strictly southwest means smaller in **both** coordinates. The cited proposition's construction gives a blue 132-avoider and a red 213-avoider. Split these further.

| Label | Definition |
| --- | --- |
| A | Blue with no blue point strictly southwest |
| B | All other blue points |
| C | Red with a red point strictly northeast |
| D | All other red points |

Record the four multiplicity totals in every row and every column. These two sequences determine the matrix.

* Across successive columns the A row indices can only decrease weakly. Thus their row multiset, read in descending order and cut at the column counts, fixes all A entries.
* To place the B entries in column j, find the least A row in earlier columns. If none exists there are no B entries in j. Otherwise the eligible B rows are exactly those strictly above this threshold, among the unused B row copies. The definition gives the necessary threshold because any blue predecessor can be traced down to an A point. Take the prescribed number of **smallest** eligible copies. Indeed, using a higher copy now and saving a strictly lower eligible copy for a later column would make a blue 132 with the threshold point. Ties represent identical copies.
* Turn the grid through 180 degrees. The red 213-avoider becomes a 132-avoider, with D playing the role of A and C that of B. The same decoding applies.

The argument concerns valid records. We can include additional records when deriving an upper bound.

## A forbidden configuration in either sequence

Call a record a **start** if C is present and A absent. Call a record an **end** if B is present and D absent. A start cannot be followed by an end at a strictly later index if every intervening record has both A and D absent. This includes consecutive indices. The rule applies separately from left to right for columns, and from bottom to top for rows.

To prove the rule, choose a C point c in the start and a B point b in the end. By their definitions there exist an A point a strictly southwest of b and a D point h strictly northeast of c. We may trace a chain of strictly comparable blue or red points to obtain these extreme labels.

**For columns**, a must be strictly left of c, and h strictly right of b. If c is below b then b would be red by the southwest rule. If c is at the same height as b, its reason for being red also forces b to be red. A red predecessor persists, and an earlier blue pair that would complete 132 with c would also complete it with b. Thus c is higher than b. Now a,c,b,h form 1324.

**For rows**, a must be strictly below c, and h strictly above b. If c lies left of b then b would be red. If c lies right of b then a,b,c,h form 1324. It remains to handle a common column. A red southwest predecessor of c would also be one for b. Therefore c was forced red by a blue pair u,v in earlier columns with heights

```text
height(u) < height(c) < height(v).
```

If v is higher than b, that pair also forces b red. Otherwise v is strictly below h, and u,v,c,h form 1324. This resolves the tie and proves the rule.

## Counting records with two states

Give each row copy weight x and each column copy weight x, exactly recovering the weight x² per point. A single unrestricted record has total weight (1−x)⁻⁴. After normalization, the four counts are independent geometric random variables with probabilities (1−x)xʲ for j ≥ 0. Each label is present with probability x. The start and end events each have probability r and are independent within one record.

State 1 means that an earlier start is still active, with no intervening A or D. State 0 is the initial state. From state 1 an end is forbidden. Otherwise a new start activates state 1, and an old start stays active when A and D are both absent. The resulting matrix of allowed transition probabilities is

```text
         to 0       to 1
from 0   1−r         r
from 1   1−r−z       z          z = r(1−r) + d.
```

Indeed, from state 1 a fresh start without an end has probability r(1−r). Staying active without a fresh start or end requires an entirely blank record, with probability d. These alternatives are disjoint.

This matrix has trace T and determinant d. Both off-diagonal entries are positive. For example a record with only A present sends 1 to 0. Thus its larger eigenvalue λ is real and positive. Both row sums are at most one and each row has positive probability to reach state 1, where a fraction r of the next steps is forbidden. The square has both row sums strictly below one, so λ < 1.

It follows by the two distinct eigenvalues that the probability a sequence of n independent records meets the rule is O(λⁿ). The total weight for one axis is at most (1−x)^(−4n) times this probability. Count row and column sequences independently, dropping compatibility between them. Injectivity of the decoder gives

```text
Zₙ ≤ O(1) (1−x)^(−8n) λ^(2n),
p₁₃₂₄(w) ≤ −8 log(1−x) + 2 log λ.
```

Finally 1/(1−x) = 1+w+√(w(1+w)). By [Theorem 5.1 and equation (29), p. 16](https://arxiv.org/pdf/2612.41305v1#page=16), the first term is exactly 2p₁₂₃(w). This proves the claimed strict improvement.

## Verification

Run `python3 -I -B verify.py` to test the support coloring, both record restrictions and the decoder on all 19,683 three-by-three matrices with entries 0,1,2 and every one of the 61,440 binary four-by-four avoiders. A five-by-five example also tests a C and a B sharing a column. The program independently sums the 16 presence patterns for three rational x values to check the transition weights. Rational bounds on the larger eigenvalue and a positive Taylor sum for exp(9.73521) certify that the new upper bound at w = 1 is below 9.73521.

Run `lean -DwarningAsError=true Forbidden.lean` using Lean 4.37.1. The kernel checks the geometric obstruction, including both tie cases, given the coloring rules and the southwest and northeast witnesses. It takes the witness order along one axis as a hypothesis. The reconstruction, weighted count and limiting argument are written proofs.

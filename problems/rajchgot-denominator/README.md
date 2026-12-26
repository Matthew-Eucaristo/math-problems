# A denominator for every pair of Rajchgot defects

William T. Dugan, GaYee Park and Jesse Selover, [A note on enumerating permutations by their Rajchgot index](https://arxiv.org/abs/2612.29788v1), [Conjecture 5.11, pp. 17–18](https://arxiv.org/pdf/2612.29788v1#page=17).

## Result

Write $I=\mathrm{raj}-\mathrm{inv}$ and $J=\mathrm{raj}-\mathrm{maj}$. For all $i,j\ge0$,

$$
V_{i,j}(x)=\sum_{n\ge1}\#\{w\in S_n:I(w)=i,\ J(w)=j\}x^n
=\frac{P_{i,j}(x)}{(1-2x)^{i+1}(1-x)^j},\qquad P_{i,j}\in\mathbb Z[x].
$$

This proves the proposed denominator up to the overall sign convention. Put $B=2i+j+1$. The proof gives the degree bound $\deg P_{i,j}\le B+2i+2j+Bj$. No assertion about cancellation is needed. We use the definition on p. 10, starting at $n=1$. Thus $V_{0,0}=x/(1-2x)$. Including the empty permutation adds 1, giving the convention in Table 1.

For example the numerators for $(i,j)=(2,0),(0,2),(2,1)$ are respectively $x^4(3-5x)$, $x^4(3-2x)$ and $x^5(7-23x+19x^2)$.

## Insertion costs

Encode a nonempty permutation by starting with 1 and appending each next letter at its rank $k$ in the enlarged prefix, increasing old values at least $k$ by one. Removing the final letter and standardizing is the unique inverse.

For an entry $v$, let $L_v$ be the length of a longest increasing subsequence starting at that entry. Its contributions to $I,J$ are respectively

* the number of later larger letters minus $(L_v-1)$,
* the number of ascents in the suffix starting there minus $(L_v-1)$.

These follow from Definitions 2.1–2.3. Both quantities are nonnegative. Each increase in a subsequence must cross at least one ascent, and the intervals crossed by successive increases are disjoint.

Recall the append rule ([Lemma 5.3, (14)](https://arxiv.org/pdf/2612.29788v1#page=12)). Let $n$ be the old length and $a$ the last letter.

* If $k\le a$, this is a **lower** insertion. No old longest increasing subsequence can grow. Otherwise its old endpoint had rank below $k$ and we could already have extended it with $a$. Thus $(\Delta I,\Delta J)=(k-1,0)$.
* If $k>a$, put $r=n+1-k$. Among the old letters of rank below $k$, let $e$ count those for which no longest increasing subsequence starting there can extend to the new letter. All $r$ old letters at least $k$ also fail to extend. The number of ascents increases by one and the number of later larger letters increases precisely for the old letters below $k$. Therefore $(\Delta I,\Delta J)=(e,e+r)$.

A new maximum costs $(0,0)$. Call the other upper insertions **special**. There are at most $j$ specials and each has $1\le r\le j$. Every lower insertion satisfies $k\le i+1$. A lower insertion with $k=1$ will be called a minimum.

## No late maximum before a special

Suppose a maximum is followed at some later time by a special. Select the first such special and the last maximum before it. Let $p$ be the length just after this maximum, and $t$ the number of intervening lower insertions. Every longest increasing subsequence starting in that prefix then ends at the maximum at position $p$. Lower insertions do not increase its length.

Consider a letter of rank $s\ge i+1$ at time $p$. All intervening lower insertions are below it, so its rank becomes $s+t$ and **no** increasing subsequence starting there can use an intervening letter. Its longest subsequences still all end at the maximum. For the special with parameter $r$, every $i+1\le s\le p-r$ is therefore counted in $e$, since $s+t<p+t+1-r$ and the old maximum cannot extend. Thus

$$
p-r-i\le e\le i,\qquad p\le 2i+j < B.
$$

In particular no maximum inserted after length $B$ can precede a special.

## Compressing the prefix

Handle lengths below $B$ by a polynomial. For every longer word, keep its first $B$ letters in the rank encoding. If $J=j$ there, the prefix is finished. Otherwise continue through the last special, exactly the step that brings $J$ to $j$. The rest of the word has zero additional $J$.

Between length $B$ and the end of this prefix, the only choices are specials and lower insertions. At most $i$ lower insertions have positive cost. Once a minimum occurs, the only further lower insertion possible is another minimum. Thus every maximal run of minima in this segment ends immediately before a special. There are at most $j$ runs.

**Run lemma.** A run of length at least $B$ can be shortened to $B$ or lengthened arbitrarily while preserving the prefix defects. Keep every other lower rank $k$ and every other special parameter $r$ fixed.

To see this, take a run of length $L\ge B$ in an admissible prefix and consider its first $L-i$ letters. At the end of the run they form a decreasing interval of ranks from $L$ to $i+1$. There are at least $B$ larger letters from before the run. All later lower insertions fall below this interval because $k\le i+1$. All later specials fall above it because $r\le j<B$. Consequently these $L-i$ letters remain consecutive both in position and in value. They are smaller than every letter before the run.

The protected letters have identical individual contributions to both defects. From any of them, an increasing subsequence must skip the rest of this decreasing interval. The choices of larger letters beyond it are identical, and its internal steps contribute no ascents. There are at least $B-i=i+j+1$ protected letters. Since the sum of all contributions to the two defects is at most $i+j$, each protected contribution must be zero.

For $L>B$, delete the first protected letter and standardize. For $L\ge B$, insert a duplicate immediately before it, just above it in rank. These operations preserve the relations of all remaining letters to one another. No earlier letter can use either copy in an increasing subsequence or count it as a larger letter. The entry into the run and the step between copies are descents. All later letters have unchanged suffix data, and each copy has the same zero contributions. Hence the defects are unchanged.

In rank encoding the duplicated letter is a minimum at the time of insertion. Later lower ranks are unchanged and later specials retain their numbers $r$ of larger preceding letters. Their comparison with the preceding letter is unchanged, including the special immediately following the run. Thus these operations do change just the claimed run length. Iteration proves the lemma, also for several runs independently.

Replace each run of length at least $B$ by exactly $B$ minima. Only finitely many compressed prefixes remain, of length at most $B+i+j+Bj$. Conversely every run now of length $B$ admits any number of extra minima independently. Compression and recording these extra lengths are inverse to expansion, so a compressed prefix of length $b$ with $h$ such runs contributes $x^b/(1-x)^h$ before counting its tail. Its final rank is either fixed by the initial $B$ letters or at least $B+1-j\ge i+1$ at a last special. Extra minima therefore do not change the capped rank used below.

## Counting the tail

Let $u$ be the remaining $I$ budget and $d$ the last rank minus one, capped at $u$. Since the current length is at least $B$, a new maximum always resets the cap to $u$. Only maxima and lower insertions are allowed. Let $T_{u,d}$ enumerate tails by additional length with **exact** cost $u$. The empty tail contributes only for $u=0$. The maximum and the minimum are distinct free choices. A paid lower insertion of rank $c+1$ reduces the budget to $u-c$ and resets the cap to $\min(c,u-c)$. Thus, allowing redundant caps above the budget,

$$
Q_{u,d}=\sum_{c=1}^{\min(d,u)} T_{u-c,c},\qquad
T_{u,d}=[u=0]+x(T_{u,0}+T_{u,u}+Q_{u,d}).
$$

For $u=0$ this gives $T_{0,d}=1/(1-2x)$. For $u>0$, adding the equations for $d=0,u$ gives

$$
T_{u,d}=xQ_{u,d}+\frac{x^2 Q_{u,u}}{1-2x}.
$$

Induction gives denominator $(1-2x)^{u+1}$ and an integral numerator of degree at most $2u$. Indeed each $T_{u-c,c}$ padded to denominator $(1-2x)^u$ has numerator degree at most $2(u-c)+c-1\le2u-2$.

Now sum $x^b T_{u,d}/(1-x)^h$ over the finitely many compressed prefixes and add the short polynomial. We have $h\le j$, $u\le i$, and more precisely $b\le B+(i-u)+j+Bj$ by charging the paid lower insertions. Padding this summand to the common denominator gives degree at most $b+2u+(i-u)+(j-h)\le B+2i+2j+Bj$. The short polynomial also fits this bound. This proves the result.

## Verification scope

[Denominator.lean](Denominator.lean) uses Lean 4.37.1 with Std. The theorem `Rajchgot.zero_second_defect` proves the denominator for every $i$ at $j=0$ from the exact insertion recursion (14), starting with a singleton. The theorem `Rajchgot.denominator` handles all $i,j$ given the finite prefix decomposition. It checks the tail recursion, the effect of arbitrary extra minima, shifts and finite sums. On a coefficient stream, $f(n+1)-a f(n)$ gives the coefficients of $(1-ax)F$ starting at index one. Eventual vanishing after repeated differences is the polynomial numerator criterion. The full correspondence between insertion histories and the finite list of compressed prefixes, including the rank bookkeeping that produces the protected block, and the degree bound remain written arguments.

[Runs.lean](Runs.lean) independently checks the structural lemmas on lists using strict comparisons. `longest` certifies the longest increasing subsequence recursion. `score_spec` relates the two sums of individual defects to the Rajchgot index, using the complementary codes for distinct letters. `lower_rule`, `maximum_rule` and `upper_rule` check the exact lower and maximum costs and the lower bound on the second cost of a special. `record_cutoff` proves the position bound from the rank split above. `run_invariance` checks that duplicating a protected letter preserves each score when the block length exceeds the score. It takes as hypotheses the decreasing comparisons in the block and the inequalities to surrounding letters.

[verify.py](verify.py) builds compressed prefixes, expands them with the tail recurrence, and compares nine defect pairs with direct LIS, inversion and major-index computations on all 409,113 nonempty permutations through length nine. It also prints sample numerators. The finite comparisons are regression checks.

```sh
cd problems/rajchgot-denominator
lean -DwarningAsError=true Denominator.lean
lean -DwarningAsError=true Runs.lean
python3 verify.py
```

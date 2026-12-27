# Increasing-root profiles with a shared final block

**Q178, partial answer.** [Bouvel, Fertin and Vialette, page 33](https://arxiv.org/pdf/2612.05879v1#page=33) ask for which lengths $n$ every upward-closed profile occurs. We give a decision rule through **11,190,218,702,500**. Up to **100,000,000,000,000** the same rule works except for **two undecided lengths**. At each, just one profile remains to be tested. The unrestricted question is open here.

A count $j$ is eligible if $1<j<n$ and $j\mid n$. A $j$-root partitions all entries of a permutation into $j$ increasing subsequences of size $n/j$. Its profile records the eligible counts that work. Splitting classes shows that a profile contains every eligible multiple of its members. We call a length universal if every set with this closure property occurs, allowing a different permutation for each set.

## A small example

Take the word

$$8,9,10,11\quad|\quad 1,2,3,4,5,6,7\quad|\quad 12.$$

For three classes of size four, take the first block, the first four entries of the second, and the remaining three entries followed by 12. For four classes of size three, the first block needs two classes and the second needs three. They cannot share a class because every value in the first exceeds every value in the second. Four classes are insufficient. The profile is exactly $\{3,6\}$ since 2 would force 4.

## The rule and its dependencies

- With at most two distinct prime factors the answer is yes. With at least four it is no. See the [earlier classification](../profile-cuts/README.md).
- With three primes $p<q<r$, write $n=PQR$ using the full powers of $p,q,r$, respectively. If any power is a nonnegative integer combination of the other two **primes**, or if $D=n/(pqr)$ is a nonnegative integer combination of the three **powers**, the answer is no. An [addition theorem](../profile-sums/README.md) forces an extra count outside the desired upward closure.
- Otherwise the answer is yes by the [previous reduction and cut lemma](../profile-powers/README.md) unless $P=p^\alpha$ with $\alpha=3,4$, $Q=q^2$ and $R=r$. In these two families our finite verification gives yes for $n\le10^{14}$ except at **11,190,218,702,501** and **11,376,897,279,593**, where we leave the answer open.

We give a new construction for the profile that caused the earlier cut test to fail at 750,168,042,779. We also give certificates proving the limits of this construction at both outstanding lengths.

## A slot count for arbitrary block sizes

Take positive sizes $B_1,\ldots,B_m$ summing to at most $n$. Form increasing blocks in decreasing order of their value ranges. Append the unused largest values in increasing order as a shared final block. With $h=n/j$, define

$$C(j)=\sum_i\left\lceil B_i/h\right\rceil.$$

**Claim.** A $j$-root exists exactly when $C(j)\le j$. Each class can meet at most one of the first $m$ blocks. This proves necessity. For sufficiency, partition each such block into groups of size $h$ with at most one shorter group. Put each group in a distinct class. Include empty classes to make $j$ classes. There are exactly as many vacancies as final entries. Fill from the final block in order. All classes increase.

Fix an eligible unwanted count $d$ and put $H=n/d$. To exclude $d$ while keeping specified counts, it suffices within this construction to search

$$B_i=t_iH+1,\qquad t_i\ge0,\qquad \sum_i(t_i+1)=d+1,\qquad \sum_i B_i\le n.$$

Indeed, from any successful list reduce the positive demands $\lceil B_i/H\rceil$ one unit at a time to total $d+1$, deleting blocks that reach zero. Realize each remaining demand with the smallest length that gives it. This can only reduce other demands. Conversely these sizes require $d+1$ classes at $d$. For a requested $j$ their individual costs are

$$c_j(t)=1+\lfloor tj/d\rfloor,$$

since $\lceil(tH+1)/h\rceil=1+\lfloor tH/h\rfloor$. Thus a short list of integers certifies a permutation even when its length is far too large to print.

With two blocks the parameters must be $t,d-1-t$. Their total cost is $j+2+\lfloor tj/d\rfloor-\lceil(t+1)j/d\rceil$. It fits exactly when some $i/j$ lies strictly inside $(t/d,(t+1)/d)$. All requested grids must therefore hit the **same** open cell. Three or more blocks remove this restriction.

## The first length beyond the earlier proof

Take $n=37^3\cdot131^2\cdot863=750\,168\,042\,779$. Request all eligible multiples of $r=863$, $Q=17161$ or $P=50653$. These are exactly the eligible counts **not dividing** $D=37^2\cdot131=179339$. Making those three counts feasible and $D$ impossible settles the whole profile. Every divisor of $D$ would force $D$ by splitting.

No open $D$-cell contains interior points of all three grids. The previous word actually allows a $D$-root. To see why, temporarily reverse the order inside each of its equal blocks. Consecutive chunks of size $n/j$ in this temporary order form increasing classes when read in the original positions. A chunk crossing a boundary uses precisely the prefix and suffix joined by the requested rectangle in the [construction](../profile-powers/README.md). Every consecutive chunk on the $D$-grid lies inside one requested chunk, since some requested grid has no interior point there. Taking these smaller chunks gives the unwanted root.

Instead use $t=(2078,3532,173727)$ and $H=4182961$. The three sizes are 8,692,192,959, 14,774,218,253 and 726,693,265,648. The final block has 8,365,919 entries.

| Available classes | First block | Second | Third | Total needed |
|---:|---:|---:|---:|---:|
| 863 | 10 | 17 | 836 | 863 |
| 17,161 | 199 | 338 | 16,624 | 17,161 |
| 50,653 | 587 | 998 | 49,068 | 50,653 |
| 179,339 | 2,079 | 3,533 | 173,728 | **179,340** |

For the earlier failed cut with minimum 863 and excluded count 179339, omitting 17161 allows boundary 389. Omitting 50653 allows boundary 70. The next argument explains why this covers all profiles at that length.

## How the certificates cover every profile

Consider a residual length with $P=p^\alpha,Q=q^2,R=r$. We have $D=p^{\alpha-1}q$. For a nonempty upward-closed set let $K$ be its minimal members under divisibility and $k=\min K$. An empty set uses the decreasing word. For a given $K$ choose **one** construction before testing any exclusions.

1. Normally use the earlier insertion construction with all of $K$. It realizes its requests and excludes all counts below $k$. For each undesired count $d>k$ we have $k\nmid d$. Its cut need only account for members of $K$ below $d$. Use the superset consisting of $k$ and all eligible $k<j<d$ with $j\nmid d$ and $k\nmid j$. The cut inequalities are preserved when requests are removed. Thus one cut covers all such $K$.
2. At the 42 lengths in [blocks.txt](blocks.txt), split the test for $(d,k)=(D,r)$ into two cuts. One drops $Q$ from the superset, the other drops $P$. This covers every such $K$ missing either of them. Larger multiples are retained if they occur in the superset. Every other pair uses the ordinary test.
3. The only remaining possibility at those lengths has $D$ undesired and $r,Q,P\in K$. Every eligible nondivisor of $D$ is a multiple of one of these three. No divisor of $D$ can be requested. Thus $K=\{r,Q,P\}$ exactly. Use the shared final block **for this entire profile** at the 40 lengths marked `B`. At the two marked `W` this profile is left open.

The bounds from the previous reduction give odd primes, $(pq)^3<n$, $q<p^2$ and $q^2/p<r<pq$. Through $10^{14}$ the four arithmetic tests leave 104,463 lengths with exponent 3 and 560 with exponent 4. There are 11,783,078 one-sided and 861,724 two-sided cuts. The 40 lists use three blocks in 33 cases, four in four cases and five in three cases, before the final block. These are witness sizes. No minimality beyond the failure of two blocks is claimed.

## Two exact limitations

Here $j$ runs over $r,Q,P$ in that order. For each row the integer weights $w$ and multiplier $u$ satisfy

$$\sum_j w_j j < u(D+1),\qquad \sum_j w_j c_j(t)\ge u(t+1)\quad(0\le t<D).$$

| $n$ | $(p,q,r)$ | $D$ | $w$ | $u$ |
|---:|---|---:|---|---:|
| 11,190,218,702,501 | $(19,181,2621)$ | 1,241,479 | $(2644,82,31)$ | 11 |
| 11,376,897,279,593 | $(19,191,2393)$ | 1,310,069 | $(374,33,4)$ | 2 |

Both have $\alpha=4$. The weighted totals on the left of the first inequality are $11D+8$ and $2D+1$. Both programs check the second inequality for **every** integer in its range. For any block of length $B$, put $t=\lfloor(B-1)/H\rfloor$. This block costs at least $c_j(t)$ at each requested count and exactly $t+1$ at $D$. Summing gives $uC(D)\le\sum_jw_j C(j)\le\sum_jw_j j<u(D+1)$ if all requests work. Then $D$ works too. This rules out the entire shared-final-block construction at these two profiles. It gives no obstruction for arbitrary permutations.

## A reduction for permutations avoiding 132 or 213

For a list of required counts and **one** forbidden count $d$, the block test is complete within the 132-avoiding permutations. The same holds separately for 213-avoiders. More generally it works when the graph joining pairs in increasing order can be built by disjoint unions and adding vertices adjacent to all existing vertices. Such graphs are called trivially perfect. The reduction can introduce extra counts other than $d$.

Here is the proof. A 132 pattern has positions $i<j<k$ with values $\pi_i<\pi_k<\pi_j$. In its absence, write the word as $A\,M\,B$ at its maximum. Every entry of $A$ exceeds every entry of $B$. The graph is a disjoint union of the graph on $B$ and the graph on $A$ with one universal vertex added. Reverse-complementation exchanges 132 with 213 while preserving all root counts.

Use the bounded-length partition recurrence in [Theorem 3.10, pages 22–23](https://arxiv.org/pdf/2612.05879v1#page=23) of the source. Increasing classes are cliques in the graph. Let $f_h(G)$ be the fewest cliques of size at most $h$ partitioning its vertices. The empty graph on zero vertices costs zero. Costs add under disjoint union. At a universal vertex extension with $s$ vertices in total the cost is

$$f_h(G)=\max\{f_h(G-v),\lceil s/h\rceil\}.$$

Indeed, insert the new vertex in a class with room, or open a new class if every class is full. In particular a $j$-root exists exactly when $f_{n/j}(G)\le j$.

**Extract one list at capacity $H=n/d$.** Recurse through the construction. Combine lists at disjoint unions. When adding a universal vertex, keep the previous list if the old cost attains the maximum at $H$. Otherwise replace it by the one size $s$. The list starts empty. Its total size never exceeds the number of vertices. Its sum of rounded costs is exactly $f_H(G)$ at $H$ and at most $f_h(G)$ at **every** capacity $h$. This follows by induction since either branch of a maximum gives a lower bound even when a different branch wins at $h$.

Use this list as the initial blocks, appending the unused entries as before. When $d$ fails, the extracted list has cost above $d$ at $H$, so the new word still excludes $d$. Every originally feasible count still works. The new word avoids 132 because an inversion must go from an earlier block to a lower block, leaving no smaller entry before its upper endpoint. For 213 use its reverse complement. Conversely every block witness belongs to the stated graph class.

In particular, at each of the two outstanding lengths, a permutation realizing the missing profile **must contain both a 132 and a 213 pattern** and its increasing-pair graph cannot be trivially perfect. The recurrence is from the paper. Selecting the branches once for one exclusion is the step that permits simultaneous comparison at all other capacities.

## Replay

Keep [profile-powers](../profile-powers/README.md) and [profile-sums](../profile-sums/README.md) as sibling directories. From this directory use Python 3.10+, Lean 4.37.1 and a C++17 compiler.

```sh
python3 -I -B verify.py
python3 -I -B words.py
python3 -I -B flatten.py
lean -DwarningAsError=true Forest.lean
lean -DwarningAsError=true Blocks.lean
python3 -I -B survey.py > cuts.txt
g++ -std=c++17 -O2 -Wall -Wextra -Werror -pedantic replay.cpp -o replay
./replay < cuts.txt
```

[verify.py](verify.py) checks the exceptional rows, including the failure of every two-block choice. [words.py](words.py) constructs actual classes and compares with an inversion-graph search on 2,680 block lists, with 9,060 root decisions and 597 additional grid checks. [Blocks.lean](Blocks.lean) checks the capacity arithmetic, reduction to endpoints, lifting and applying a weighted inequality, and the four displayed costs. [Forest.lean](Forest.lean) proves three facts about list extraction for the numerical recurrence. [flatten.py](flatten.py) checks all 23,234 permutations avoiding 132 at lengths 4, 6, 8, 9 and 10. In 37,748 tests an excluded count stays excluded while all originally feasible counts are preserved. These tests may use the same input word several times. The graph interpretation, permutation arguments and finite survey are outside Lean.

[survey.py](survey.py) generates one row per residual length in ascending order. Each row starts with $n,p,q,r,\alpha$, then one boundary index per $(d,k)$ in lexicographic order, with the two omissions in order $Q,P$ when split. The LF stream has SHA-256 `580945103be814874a58162a6b29991d6fd7b8483cbb14ce96bbde2758808296`. [replay.cpp](replay.cpp) independently regenerates candidates by trial division and direct coefficient searches. It checks all 12,644,802 cuts by rounding to neighboring grid points and checks the separate block file using actual lengths. A row of that file starts with $n,D$ followed by `B` and the $t_i$, or `W` and $u,w_r,w_Q,w_P$. All coordinates before rounding are at most $10^{14}$. The three weights are below 10,000, so even the sum of three weighted costs fits signed 64-bit arithmetic. These results are proposed for review without a claim of priority.

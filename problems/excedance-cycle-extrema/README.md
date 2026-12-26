# Extremal orders on cacti and a sharper chromatic bound

[Yaqubi and Mirzavaziri, arXiv:2612.39302v1, Question 8.5, p. 12](https://arxiv.org/pdf/2612.39302v1#page=12) ask which orders minimize and maximize excedance variance, and whether its minimum gives a sharper chromatic bound. We classify the orders for cacti and give an improved bound for **all** graphs. The order problem on general graphs remains open here.

A permutation $\sigma$ is supported if each vertex stays fixed or moves to a neighbor. Give it probability proportional to $x_0^{\mathrm{cyc}(\sigma)} y_0^{\mathrm{fix}(\sigma)}$ for positive fixed parameters. An excedance is an upward move in the chosen order. For a traversed cycle $C$ with $a$ rises and $d$ falls write $g(C)=|a-d|$. By Theorem 5.1 of the paper,

$$Q(<)=4\operatorname{Var}(\mathrm{exc}_{<})-\operatorname{Var}(\mathrm{fix})
=\mathbb E\sum_{C\text{ in }\sigma,\ |C|\ge3} g(C)^2.$$

Every simple graph cycle has positive weight in this sum, since either rotation with all other vertices fixed is supported.

## Exact orders for cacti

Suppose every edge is in at most one simple cycle. An order minimizes variance exactly when every simple cycle has rise and fall counts differing by at most one. It maximizes variance exactly when every simple cycle has just one rise or just one fall. Thus the extrema of $Q$ are obtained by replacing $g(C)^2$ in the expectation by $|C|\bmod 2$ and $(|C|-2)^2$, respectively.

Indeed, a cycle of length $m$ has $a+d=m$ with both positive. Its minimum imbalance is zero or one according to parity, and its maximum is $m-2$. To realize all desired counts at once, orient each cycle edge in the desired rising direction. These choices are independent because cycles are edge-disjoint. Orient bridges arbitrarily. A directed cycle would contain a directed simple cycle, impossible since each simple cycle was given both directions. Any topological ordering now realizes every choice. Strict positivity of the cycle weights forces the stated conditions for every extremizer.

## A bound using short color sequences

Let $q=\min_{<} Q(<)$ and let $w_m$ be the expected number of $m$-cycles in the random supported permutation. Both quantities are independent of any candidate coloring. For integers $m\ge3$ and $k\ge2$, consider cyclic words of length $m$ on at most $k$ symbols with consecutive symbols different, including the last and first. Randomly order the symbols uniformly and count rises and falls around the word. Let $B_k(m)$ be the **maximum over such words of the mean squared imbalance**, taking zero for an empty family. This finite quantity depends only on $k,m$.

If $G$ admits a proper $k$-coloring, then

$$\boxed{q\le\sum_{m\ge3} w_m B_k(m).}$$

Take one proper coloring and put the vertices in a uniformly random order of color classes, with arbitrary tie breaks. Every simple cycle reads a permitted word. Averaging the variance identity over the random class order gives the bound, since the minimum is at most this average. No independence between cycles is required. The right side is nondecreasing in $k$, so any violation rules out a $k$-coloring.

The total rise in color ranks equals the total fall. Hence $a\le(k-1)d$ and $d\le(k-1)a$. In every word both counts are at least $\lceil m/k\rceil$. For admissible words,

$$B_k(m)\le (m-2\lceil m/k\rceil)^2\le m^2(1-2/k)^2.$$

The last expression is also an upper bound when no word exists. This recovers or improves the chromatic test of Theorem 5.2. Longer cycles may use that coarse bound if enumeration is expensive.

| Number of colors | $B_k(3)$ | $B_k(4)$ | $B_k(5)$ |
|---|---|---|---|
| 3 | 1 | 0 | 1 |
| 4 | 1 | 4/3 | 1 |
| 5 or more | 1 | 4/3 | 5/3 |

For distinct symbols the mean squared imbalance is $m/3$. Indeed signs on disjoint edges have zero correlation, and consecutive signs have product of mean $-1/3$ by the six possible relative orders of three symbols. On lengths four and five, a repeated symbol implies a two-step backtrack somewhere around the cycle. Erasing it deletes one rise and one fall, leaving respectively an out-and-back or a triangle. These contribute zero and one, proving the table.

**Strict improvement.** For $K_5$ with uniform permutations, $w_m=1/m$ by choosing the cycle vertices, their cyclic order and the remaining permutation. Every order gives the same $Q$ by symmetry. Averaging over orders and using the distinct-symbol calculation gives $q=1$. The new test for four colors gives $1/3+1/3+1/5=13/15<1$, certifying five colors. Theorem 5.2's upper bound even for three colors is $(3+4+5)/9=4/3$, so it does not exclude three.

## Checks

[Cycles.lean](Cycles.lean) verifies the per-cycle extrema, their equality cases, the integer color bound and the short backtrack arithmetic. The orientation and averaging arguments are written above. [verify.py](verify.py) directly computes permutation variances for every order of a seven-vertex cactus at two parameter pairs, checks $K_5$, and enumerates the short color words and their orders.

```sh
lean -DwarningAsError=true Cycles.lean
python3 verify.py
```

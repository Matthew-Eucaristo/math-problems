# Local antimagic total weights on spiders

[Gee-Choon Lau, Problems 2.1 and 3.5](https://arxiv.org/pdf/2612.16288) asks which spiders need only two weights and how to determine the minimum for equal legs. Here is a finite necessary and sufficient condition in the leg lengths and an exact recurrence for the value. It works for unequal lengths as well. The state count can be exponential. There is also a uniform result for length four.

For positive lengths $s=(a_1,\ldots,a_k)$ put $m=\sum a_i$, $N=2m+1$, $U=\{1,\ldots,N\}$ and $B=N(N+1)/2$. A labeling uses every integer in $U$ exactly once on the vertices and edges. The weight of a vertex adds its own label to all its incident edge labels. Adjacent vertices must have distinct weights.

## The test

For each proposed palette $W\subseteq\{0,\ldots,B\}$ form tables of triples $(R,e,w)$. Here $R$ records the labels seen so far, $e$ the edge closest to the hub and $w$ the weight of that edge's outer endpoint. Start with $T_0=\{(\varnothing,0,0)\}$.

* From $(R,e,w)\in T_j$, pick $f\in U$ and $z\in W$ different from $w$. When $v=z-e-f\in U$, insert $(R\cup\{f,v\},f,z)$ into $T_{j+1}$.
* For $H\in W$ discard triples with $w=H$ at each **finished** length. Replace the remaining triples by pairs $(R,e)$.
* Multiply the resulting sets of pairs over the leg lengths. One pair multiplies another by $(R,t)(S,u)=(R\cup S,t+u)$. Start from $(\varnothing,0)$. For $k$ equal lengths use a single table raised to the $k$th power.
* Accept when some choice of $H$ gives a final pair $(R,t)$ with $t\le H$ and $R\cup\{H-t\}=U$.

**Problem 2.1.** Exactly the spiders passing this test for some two-element $W$ have $\chi_{\rm lat}=2$. For example, the three legs $(1,1,2)$ admit three possible pairs. For $(3,3,3)$ a witness with weights 23 and 25 uses hub label 8. Reading alternating edge and vertex labels outward gives the three lists $(9,13,1,19,5,18)$, $(2,17,4,10,11,12)$ and $(6,14,3,15,7,16)$.

**Problem 3.5.** Take the smallest cardinality of a passing palette, using $T_{2n-1}$ for the odd question and $T_a$ for the even one. This is an exact finite formula for every parameter pair, including the exceptional values in Theorem 2.6. It does not give a closed list of the transition points for each length.

## Why it works

Induction from a leaf proves that the triples record exactly the legal strings with labels from $U$, temporarily allowing repetitions. The next vertex label is forced by the two incident edge labels and the desired weight. Testing the finished legs at $H$ checks all remaining adjacencies. Their first edge labels sum to $t$, which forces the hub label to be $H-t$. The final union equals $U$ precisely when all $N$ slots use different labels in $U$. Intermediate repetitions can therefore be pruned. Every feasible weight is at most $B$. Every edge requires at least two weights.

The minimum exists for positive leg lengths and $k\ge2$. Number the noncentral vertices from 1 to $m$ in consecutive blocks, decreasing outwards along each leg. Give vertex $j$ label $j$, its inward edge label $m+j$, and the hub label $2m+1$. Weights decrease along each leg. At the hub the large label and at least one other incident edge more than cover the first vertex label and its possible outward edge.

## Four edges per leg

With $k\ge3$ and $0\le i<k$, give the hub label $k+1$ and use the rows below on leg $i$, beginning next to the hub.

| Step | Inward edge | Vertex |
|---|---|---|
| 1 | $k+2+i$ | $3k+2+i$ |
| 2 | $8k-2i$ | $2k+2+i$ |
| 3 | $1+i$ | $8k+1-2i$ |
| 4 | $4k+2+i$ | $6k+1-i$ |

The labels cover $1$ through $8k+1$. The two noncentral weights alternate between $12k+4$ and $10k+3$. The hub has weight $(3k^2+5k+2)/2$, which never equals its neighbors' weight at an integer $k$. Thus three weights suffice.

If only two weights were used, each leaf would have the hub's weight. The hub sums $k+1$ distinct positive labels, so its weight is at least $(k+1)(k+2)/2$. The leaf uses just two labels, each at most $8k+1$. At $k\ge30$ the former bound exceeds $16k+2$. Hence **the minimum is three for all $k\ge30$**. This settles the length-four case of Conjecture 3.2. The general eventual threshold for every length remains open here.

## Verification

~~~sh
(cd problems/f3-forest-edge-indifference && lake env lean -DwarningAsError=true ../spider-arm-transfer/Transfer.lean)
python3 problems/spider-arm-transfer/verify.py
~~~

Lean proves the transfer, the exact minimum and the two-weight criterion from lists of edge and vertex labels, plus both bounds at length four. The independent check compares the complete list of passing two-weight palettes to all label permutations for each of the eleven unordered shapes with one through four edges. It verifies the length-three witness and the four-edge construction through 300 legs.

# When a cycle beats a path for variance

[Geneson, Lu and Worley, Question 8.6](https://arxiv.org/pdf/2612.35538v1#page=30) asks for extremizers of the variance of the number of independent uniform vertex draws with replacement until all objects are distinguished by their distances. We determine the **minimum** and all minimizers for vertices and, separately, for edges. Edge distance is the smaller endpoint distance. The maxima and mixed problem remain open here.

## Proposed classification

For connected simple graphs of order $n\ge2$ the answer is the same in both models. Graphs are listed up to isomorphism.

| Order | Minimizers | Minimum variance |
|---|---|---|
| 2 | Path | 0 |
| 3 | Path and cycle | $3/4$ |
| Odd, at least 5 | Cycle | $n/(n-1)^2$ |
| 4, 6, 8, 10 | Path | $3(n-2)/(n-1)^2$ |
| Even, at least 12 | Cycle | $2n/(n-2)^2$ |

For example, at order 10 a path has variance $8/27$ and a cycle has $5/16$. At order 12 the order reverses, with $30/121$ for the path and $6/25$ for the cycle. The source proves that paths always minimize the mean in these two models.

## First two discoveries

Let $J$ be the number of **distinct** sampled vertices when the process stops. In the source's [Section 3.4](https://arxiv.org/pdf/2612.35538v1#page=8), the waiting time $T_i$ after $i$ discoveries up to and including the next new one is geometric. Its mean and variance are

$$\mu_i=\frac{n}{n-i},\qquad v_i=\frac{ni}{(n-i)^2}.$$

The waits are mutually independent and independent of the discovery order, since conditional on a new draw its identity is uniform among unseen vertices regardless of the wait. Thus, writing $M$ for the total number of draws,

$$\operatorname{Var} M =
\mathbb E \sum_{i<J} v_i + \operatorname{Var}\left(\sum_{i<J}\mu_i\right).$$

Consider a nonpath with $n\ge3$. No singleton resolves. For vertices a successful singleton would have at most one vertex at each distance, forcing a path. For edges a breadth-first tree would have at most one edge leaving each distance layer towards the next, again forcing one vertex per layer and a path.

Let $p=\Pr(J>2)$, the fraction of unordered vertex pairs failing to resolve in the chosen model. The first term above is at least $v_1+p v_2$. In the second, the inner sum equals $1+\mu_1$ on $J=2$ and is at least $1+\mu_1+\mu_2$ otherwise. Conditioning on these two groups gives

$$\operatorname{Var} M\ \ge B(p)=
\frac n{(n-1)^2}+\frac{2np+n^2p(1-p)}{(n-2)^2}.$$

This also holds when one group is empty. Equality holds if $J\le3$ almost surely. A useful factorization is

$$B(p)-\frac{2n}{(n-2)^2}=
\frac{n((n-1)p-1)(n(n-1)(1-p)+n-2)}{(n-1)^2(n-2)^2}.$$

Thus just $n/2$ failing pairs suffice to reach the even cycle's variance. The bound is strict when there are more. This comparison avoids assuming that an ordering by mean gives an ordering by variance.

## A branching vertex forces failures

Every connected graph other than a path or a cycle has a vertex $v$ with three distinct neighbors $a,b,c$.

**Edges.** From any landmark $x\ne v$, the distances to $va,vb,vc$ take at most two values, $d(x,v)-1$ and $d(x,v)$. From $v$ they all vanish. Thus every pair containing $v$ fails, giving at least $n-1$ pairs.

**Vertices.** Assign each $x\ne v$ to one of the six pairs among $v,a,b,c$ that it fails to distinguish. This is possible since the four distances take only three possible values. If the assigned pair is among the neighbors, $\{x,v\}$ fails as $v$ also ties those neighbors. Let $d$ be the number of such assignments. Partition the remaining landmarks according to which of the three pairs involving $v$ they are assigned to, with class sizes $r,s,t$. Any two in the same class fail together. These failures are all distinct and exclude $v$. Hence the total is at least

$$d+\binom r2+\binom s2+\binom t2
\ \ge\ d+r+s+t-3=n-4.$$

There is always at least one failure, even at order four. In the subgraph on $a,b,c$, some vertex has degree zero or two since three odd degrees are impossible. From that neighbor the other two are equally distant, and $v$ ties them as well.

## Finishing the comparison

The path and cycle profiles are given in [Sections 4.1–4.3](https://arxiv.org/pdf/2612.35538v1#page=9) and their variances in Corollary 3.6. For $n\ge3$ the path stops at the first discovery with probability $2/n$ and otherwise at the second. An odd cycle stops at the second, an even cycle at the second unless the pair is antipodal, in which case it stops at the third. These give the three formulas in the table. At order two the vertex process needs one draw and the single edge needs none.

* On odd orders the odd cycle attains $v_1$. Any branching graph has $p>0$ and strictly exceeds it. The path ties only at three.
* On even orders $n\ge8$, branching graphs have at least $n-4\ge n/2$ failures, strictly more for $n>8$. At eight, the path already beats the cycle.
* At four and six, respectively, $p\ge1/6$ and $p\ge2/15$. The concave quadratic $B$ takes its minimum on either interval up to 1 at an endpoint. The two lower-end values are $4/3$ and $3/5$, and $B(1)$ is larger in each case. Both bounds strictly exceed the corresponding path variance.

Finally comparing the path to the even cycle reduces to the sign of $3(n-2)^3-2n(n-1)^2$. This is negative at $4,6,8,10$. Writing $n=12+m$ gives $m^3+22m^2+130m+96$, positive for $m\ge0$. This proves all equality claims.

## Independent checks

[verify.py](verify.py) enumerates connected graphs through order six, allowing repeated isomorphism types. Every connected graph has an ordering in which each vertex after the first has a neighbor earlier in the order. There are 9,765 such labeled encodings at order six. The code builds distances by shortest-path relaxation. At each unresolved set $S$ with $k$ marks it computes remaining first and second raw moments $A,B$ by conditioning on **one more draw**, including the chance $k/n$ of staying put.

$$(n-k) A(S)=n+\sum_{x\notin S}A(S\cup\{x\}),$$
$$(n-k) B(S)=n(2A(S)-1)+\sum_{x\notin S}B(S\cup\{x\}).$$

Both moments vanish on success. These recursions give exact variances without using the discovery decomposition. They also check paths and cycles through order 80. [Bounds.lean](Bounds.lean) checks the local distance pigeonhole steps, the class-size inequality, the cleared polynomial identity with $p=L/D$ and the crossover expansion. The graph and probability arguments are written proofs.

```sh
python3 -I -B verify.py
lean -DwarningAsError=true Bounds.lean
```

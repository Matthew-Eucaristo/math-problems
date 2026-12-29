# Which vertices can be centers of two large stars?

A copy of two disjoint stars has two centers. If we forbid a long path, can it ever pay to lose some choices of leaves at the best centers in exchange for more centers elsewhere?

**Answer to [Kittipassorn and Tulabadee, Section 6, last question](https://arxiv.org/pdf/2612.43713v1#page=19).** For each fixed $k\ge7$ and all sufficiently large $a$ depending only on $k$, set $t=\lfloor(k-2)/2\rfloor$ and $r=a-1$. For **every** $n\ge2a$,
$$\operatorname{ex}(n,2S_a,P_k)=
\binom{t}{2}\binom{n-2}{r}\binom{n-2-r}{r}.$$
Below $2a$ the count is zero. Here $P_k$ has $k$ vertices, $S_a$ has one center and $r$ leaves, and copies need not be induced. The paper handles $P_6$ in [Theorem 3](https://arxiv.org/pdf/2612.43713v1#page=2) with a much smaller star size.

Make $t$ vertices into a clique, join them to everyone else, and leave the other vertices independent. A path uses at most $t+1$ independent vertices. Only clique vertices can be centers. For each pair, choose the leaves for the first center, then for the second. Order the centers by vertex label so there is no extra factor of two.

## How large is sufficient?

Here are sufficient values for the two-star formula. They are upper bounds on the onset, with no claim of sharpness.

| Forbidden $k$ | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|
| $t$ | 2 | 3 | 3 | 4 | 4 | 5 |
| $a$ at least | 49 | 71 | 73 | 98 | 100 | 126 |

We prove the result for any number $2\le\ell\le t$ of equal stars. Write $h=n-\ell$ and assume $n\ge\ell a$. For a specified set of $\ell$ centers, the maximum possible number of choices is
$$B=\prod_{i=0}^{\ell-1}\binom{h-ir}{r}.$$
The answer is $\binom{t}{\ell}B$ provided
$$r\ge4(t+1),\qquad
q^{r-\ell-1}\,t(t+2)(4k)^\ell<\ell!,\qquad
q=1-\frac{1}{2(t+1)}.$$
This explicit condition holds eventually for each $k,\ell$.

## Two bounds for anyone outside the top group

Let $T$ be $t$ vertices of highest degree in a $P_k$-free graph, breaking ties arbitrarily. Call an outside vertex **good** if it is adjacent to everyone in $T$. Let $b$ be the number of other outside vertices.

First, $d(v)\le qh$ for every $v$ outside $T$. Indeed, $T\cup\{v\}$ has at most $t+1$ common neighbors. With $t+2$ we could alternate through $2t+3\ge k$ vertices. Counting nonneighbors, including each vertex itself, gives
$$(t+1)(n-d(v))\ge n-t-1.$$
This implies the claimed bound since $n\ge 2(t+1)(\ell+1)$.

Second, if there are at least $t+3$ good vertices, $v$ has at most one good neighbor. Otherwise two such neighbors $x,y$ and another $t$ good vertices distinct from $x,y,v$ give the path
$$x,v,y,T_1,x_1,T_2,x_2,\ldots,T_t,x_t.$$
Thus $d(v)\le t+b+1$ in this case. In particular, for $b=0$ all outside degrees are at most $t+1$.

If $b\ge1$, we always have
$$d(v)\le(t+2)b.$$
With at least $t+3$ good vertices this follows from $t+b+1\le(t+2)b$. Otherwise $n\le2t+b+2$ and $b\ge2$ by the size assumption, so $d(v)\le n-1\le(t+2)b$.

## Comparing extra center choices with missing leaves

Put $z_v=d(v)/h$. Their sum is at most $4k$. In every nonempty subgraph an endpoint of a longest path has degree at most $k-2$. Repeated deletion bounds the edge count by $(k-2)n$, and $n/h\le2$.

For a fixed center set $S$, draw one of the $B$ possible disjoint leaf assignments uniformly. A particular center receives a uniform $r$-set of the $h$ noncenters. The chance that all these leaves are neighbors is at most $z_v^r$, by sampling without replacement. Consequently the fraction of assignments that work simultaneously is at most $\min_{v\in S}z_v^r$, with no independence assumption.

Suppose $b\ge1$. If $S$ includes any outside vertex, the two bounds above give
$$\min_{v\in S} z_v^r
\le q^{r-\ell-1}\frac{(t+2)b}{h}\prod_{v\in S}z_v.$$
Use one factor of the minimum for each center, one for the bound proportional to $b$, and all remaining factors for $q$. Summing these fractions over such sets gives at most
$$q^{r-\ell-1}\frac{(t+2)b}{h}\frac{(4k)^\ell}{\ell!}
<\frac b{th}.$$
Here expanding $(\sum_v z_v)^\ell$ counts every product of distinct terms $\ell!$ times.

But some vertex in $T$ misses at least $b/t$ outside neighbors. For even **one** center set inside $T$ containing that vertex, the first randomly ordered leaf at it fails with probability at least $b/(th)$. The loss in that one set exceeds the total possible gain. This proves strict suboptimality whenever $b>0$.

## Equality

If $b=0$ no outside vertex can be a center. Thus $\binom{t}{\ell}B$ is an upper bound, attained by the construction above.

In fact all edges across the two parts are forced. Inside $T$ all edges are forced if $\ell<t$, since a missing edge could have one endpoint chosen as a center and the other available as its leaf. For $\ell=t$ the edges inside $T$ are irrelevant.

For even $k$, a single outside edge would extend an alternating path to $2t+2$ vertices. For odd $k$, two adjacent outside edges give the longer path used above, and two disjoint ones can be placed at opposite ends of an alternating path to reach $2t+3$. Thus the outside is independent for even $k$ and may have at most one edge for odd $k$. These conditions suffice since using that one edge adds at most one vertex to the path bound.

## Reproduce

Run `python3 -IB verify.py` for the [integer inequalities and counts](verify.py). Run `python3 -IB independent.py` for [direct path and star searches](independent.py). These finite checks illustrate the argument. The proof of the formula for unbounded $n$ is the comparison above.

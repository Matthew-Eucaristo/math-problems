# How far apart can two minimal Roman repairs be?

**Q81. Partial answer to [Paleta, Problem 2, page 16](https://arxiv.org/pdf/2612.33352v1#page=16).** The following gives the maximum and the extremizers throughout $d+3\le n\le 2d+3$, $d\ge2$. It also determines exactly when the bound $n-4$ is attainable for $2\le d\le n-3$. The maximum for $n>2d+3$ remains open here.

In a connected simple graph of order $n$ and maximum degree $d$, label each vertex 0, 1 or 2. Every zero needs a neighbor labeled 2. Write $\Gamma$ for the minimum total label weight. A repair adds missing edges so that this minimum drops. A repair is minimal if deleting any one purchase spoils it. Write $r$ and $u$ for the smallest and largest sizes of minimal repairs. The spread is $u-r$.

## The answer in this range

| Parameters | Maximum spread | Extremizers |
| --- | ---: | --- |
| $n=d+3$, $d\ge3$ | $n-4$ | A leaf with at most one maximum-degree nonneighbor |
| $(n,d)=(5,2)$ | 0 | Both the path and the cycle |
| $d+4\le n\le 2d+3$, $d\ge4$ | $n-4$ | The two-center criterion below |
| $d=3$, $n=8,9$ | $n-4$ | The same criterion |
| $(n,d)=(7,3)$ | 2 | The finite list described below |
| $d=2$, $n=6,7$ | $n-5$ | The path |

Beyond the table the spread is at most $n-5$.

## Why two centers are forced

For all the parameters considered, $n\ge5$ and $d\le n-3$, so $\Gamma\ge4$. In fact weight at most three is equivalent to a vertex of degree at least $n-2$. Weight at most four is equivalent to a vertex of degree at least $n-3$ or a pair whose closed neighborhoods cover the graph (a dominating pair). These tests follow by counting the available twos, then labeling uncovered vertices one.

If $\Gamma=4$, the goal is to raise a vertex's degree to $n-2$. Hence $r=n-2-d$. Every minimal repair is a star raising its center to exactly this target. When $d\le n-4$ the leaves each gain just one edge and cannot attain the target. Thus the spread is $d$ minus the minimum degree, at most $n-5$.

For $d=n-3$ we always have $\Gamma=4$ and $r=1$. A star at $v$ must buy all but one of its missing incident edges. If its size exceeds one, it is minimal precisely when it buys no edge to a vertex of degree $d$, since such a single purchase already succeeds. Therefore the maximum possible spread $n-4$ requires and suffices to have a leaf with at most one maximum-degree nonneighbor. For $d\ge3$ start with a star of degree $d$ and subdivide one edge twice. Its center is the unique maximum-degree vertex. In the five-vertex path and cycle every eligible repair has size one.

Now suppose $d\le n-4$ and $\Gamma\ge5$. For a largest minimal repair, take a successful labeling and let $S$ be its $s$ twos. Each needed edge must supply a different vertex outside the **original** closed neighborhood $N[S]$. We need exactly enough such edges to reach weight $\Gamma-1$, since any larger purchase could discard an edge. Thus, as in [Corollary 9 and Theorem 18](https://arxiv.org/pdf/2612.33352v1#page=10),

$$
u=n+1-\Gamma+2s-|N[S]|\le n-\Gamma+s,\qquad 1\le s\le\lfloor(\Gamma-1)/2\rfloor .
$$

Here $|N[S]|\ge s+1$ by connectivity. For $\Gamma\ge6$ we get $u\le n-4$. For $\Gamma=5$ we get $u\le n-3$. Consequently spread $n-4$ forces

$$
\Gamma=5,\quad r=1,\quad s=2,\quad |N[S]|=3,\quad u=n-3.
$$

Weight five can cover at most $2(d+1)+1$ vertices. This proves the claim for $n>2d+3$. Also, when $\Gamma=5<n$, an optimum labeling has a two and at least one one. A one cannot already see a two. Joining it to a two gives $r=1$.

## Two-center criterion for equality

Assume $d\le n-4$. The spread is $n-4$ if and only if $\Gamma=5$ and the following test succeeds.

1. Find $x,y$ whose closed neighborhoods together consist of just $x,y,z$.
2. Partition all other vertices into $X,Y$. Write $H$ for the graph obtained by joining $x$ to $X$ and $y$ to $Y$.
3. Require $\Delta(H)\le n-4$ and require $\{x,y\}$ to be the unique dominating pair of $H$.

This only tests pairs and a two-coloring outside a three-vertex set. In particular it avoids enumerating arbitrary subsets of nonedges. For necessity, the $n-3$ purchases found above must cover each outside vertex once. A vertex reaching degree $n-3$ would already succeed using at most $n-4$ purchases, since its original degree is at least one. The degree cap therefore holds and forces $|X|,|Y|\ge2$, since each is at most $n-5$. A competing pair omits at least one of $x,y$. It can use at most one edge incident with the omitted center to supply that center itself. At least one other purchase at that center could be removed. This contradicts minimality.

Conversely the test gives a successful repair. Deleting any purchase leaves its receiver uncovered by the designated pair. Deletion cannot create a competing pair or increase any degree. Thus every purchase is necessary.

## One tree for the whole main range

Use $d\ge4$ and $d+4\le n\le2d+3$, or $d=3$ and $n=8,9$. Start with the tree

```text
x     b
 \    |
  z---c---u---w
 /
y
```

Attach $d-3$ additional leaves at $z$ and $n-d-4$ leaves at $w$. This gives $n$ vertices and maximum degree $d$. The pair $z,w$ misses just $b$. A dominating pair avoiding $z$ would need both $x,y$ and would miss $b$. With $z$ the other center must cover $b,u,w$, which no vertex can do. The original maximum degree is at most $n-4$, proving $\Gamma=5$.

Choose $X=\{b,u\}$ and put the remaining outside vertices in $Y$. After purchase $x,y$ have degrees 3 and $n-4$. Other receivers gain one. If $n=d+4$, the only original degree-$d$ vertex is $z$ (here $d\ge4$). Otherwise $d+1\le n-4$. Thus the cap holds.

* A pair containing $x$ but not $y$ needs $z$ or a vertex of $Y$ to cover $y$. The choice $z$ misses $w$. A vertex of $Y$ would need to dominate $Y$ within its induced graph, impossible since $c$ and $w$ are in different components. With $y$ alone the symmetric test fails because $z$ misses $b$ and the vertices of $X$ are nonadjacent.
* A pair avoiding $x,y$ but containing $z$ could already cover the original graph if it covered the repaired one. For a pair avoiding all three, any extra leaf at $z$ must itself be chosen, since the new edge from that leaf goes to an unchosen center. Replacing this leaf by $z$ still covers all vertices outside $x,y$ and covers $x,y$ as well, which would give an original dominating pair.
* If $d=3$ there is no extra leaf at $z$. A pair avoiding all three must contain $c$ to cover $z$ and a member of $X$ to cover $x$. This pair misses every leaf at $w$, and there is at least one.

The criterion now gives $u=n-3$ and $r=1$. For example, on eight vertices with $d=4$ the one-edge repair is $zb$. The five-edge repair joins $x$ to $b,u$ and $y$ to $c,w$ and the extra leaf at $z$.

## Small boundary cases

When $(n,d)=(7,3)$ equality in the two-center test would require both centers to be leaves, each gaining two edges. They share $z$. Every receiver has original degree at most two and $z$ is the only possible degree-three vertex. The remaining four vertices therefore form a path attached at one end to $z$. But $z$ and the third vertex along this path dominate the original graph. Hence the spread is at most two.

A maximum-degree-three tree on seven vertices with a dominating pair and a leaf attains two. Take two degree-three vertices at distance two, each with two leaves. This has seven vertices and the degree-three vertices cover all seven.

The full classification at $(7,3)$ is as follows. For $\Gamma=4$ take exactly the graphs with a leaf. For $\Gamma=5$ take the following three graphs up to relabeling, with each two-digit string denoting an edge on vertices 0 through 6.

| Edges | Description |
| --- | --- |
| `01 05 06 12 14 23` | Tree with two adjacent vertices of degree three |
| `02 03 06 13 15 24` | Tree with three arms of lengths one, two and three |
| `03 04 05 15 16 23 24` | Four-cycle with a pendant path of length three |

This last list is a finite computation. In maximum degree two the only possibilities are the path and cycle. Their $(r,u)$ are $(2,3),(2,2)$ at order six and $(1,3),(1,2)$ at order seven respectively, also checked by enumeration.

## Replay and scope

In this folder run

```sh
python3 verify.py
g++ -std=c++20 -O3 seven.cpp -o /tmp/roman-seven && /tmp/roman-seven
lean -DwarningAsError=true Spread.lean
```

Python generates degree-ordered graphs, identifies isomorphism classes by permutations preserving the degrees and extends unsuccessful purchases one edge at a time. It also tests the construction for 296 parameter pairs through degree 24, including deletion of each purchased edge. The separate C++ replay starts from all $2^{21}$ adjacency masks, tests every purchase subset on the representatives and minimizes the label weight directly over the choices of twos. Both find 62 connected classes at $(7,3)$ and 29 extremizers, three with $\Gamma=5$. The finite classification uses these checks. Lean 4.37.1 verifies the numerical upper bound with its equality constraints, the receiver inequalities and the order limit. The graph reductions and the infinite construction are written proofs.

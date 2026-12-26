# Updating the landmark process after a graph edit

[Geneson, Lu and Worley, Question 8.4](https://arxiv.org/pdf/2612.35538v1#page=30) asks how local graph operations change the three expectations. Here is an exact update using the old distance matrix, the edit and unions of sets of distinguishing vertices. It applies to adding an edge, adding a vertex with any prescribed nonempty neighborhood, and deleting a bridge. It can take exponential time. We also give simultaneous decreases and a family where a single added vertex increases **each** expectation by order $n\log n$, the largest possible order of growth.

## A decrease in two ways

Take a triangle on 1, 2, 3, a square in cyclic order 1, 2, 5, 4, and a leaf 0 attached to 1. Call this six-vertex graph $H$.

```text
    3
   / \
0—1———2
  |   |
  4———5
```

| Graph before or after | Vertex mean | Edge mean | Mixed mean |
|---|---:|---:|---:|
| Delete vertex 5 from $H$ | 15/4 | 65/12 | 125/12 |
| Delete only edge 45 from $H$ | 19/5 | 59/10 | 25/2 |
| Restore $H$ | 7/2 | 27/5 | 101/10 |

Either restoration lowers all three means, even though new objects must be distinguished. A new route can make old comparisons easier. In particular, among vertices 0 and 4, which were leaves at the same parent in the middle row, landmark 5 now sees 4 at distance one and 0 at distance three.

## The update

Let the old and new vertex counts be $n,N$. Use the same model on each graph. Its objects are either the vertices, the edges, or their union. Report the distance to a vertex and the smaller endpoint distance to an edge. Each draw is independent and uniform, with replacement.

For any two objects, call the set of vertices giving different reports a **test**. A successful set of marks hits every test. Keep just the distinct inclusion-minimal tests since hitting a subset guarantees hitting its superset. All tests are nonempty since the zero-distance sets of distinct objects differ.

Compute new distances from the old matrix $d$ as follows.

* For a new edge $uv$, take the minimum of $d(x,y)$, $d(x,u)+1+d(v,y)$ and $d(x,v)+1+d(u,y)$.
* For a new vertex $w$ adjacent to $U$, set $r(x)=1+\min_{u\in U}d(x,u)$. Its distances to old vertices are $r(x)$, and the new old-to-old distance is $\min(d(x,y),r(x)+r(y))$.
* For deletion of a bridge $uv$, split the vertices by $d(x,u)<d(x,v)$ versus the reverse strict inequality. Keep within-part distances and set cross distances to infinity, as in [Section 5](https://arxiv.org/pdf/2612.35538v1#page=18).

A shortest path uses a new edge or vertex at most once. Conversely every candidate length is realized by a walk, enough for the upper bound. A bridge separates its endpoints and cannot be used on a shortest path within one part. These observations prove the rules. In particular, after deletion we still compare objects across different components.

View old tests as subsets of the new vertex universe, so the added vertex belongs to no old test. Write the two reduced test families as $C\cup A$ and $C\cup B$, with $C$ their intersection. For a family $F$ define a table on vertex subsets

$$c_F(S)=\sum_{\substack{J\subseteq F\\\bigcup J=S}}(-1)^{|J|},\qquad
L(c)=-\sum_{S\ne\varnothing}\frac{c(S)}{|S|}.$$

Start with coefficient one at the empty set. To append a test $D$, keep the old entries and, for every old entry $c(S)$, add $-c(S)$ at $S\cup D$. This is the split into subfamilies omitting or including $D$. Delete zero coefficients. Build $c_C$ once and extend two copies with $A$ and $B$. When the old mean is cached, only the new branch needs extending from the common table.

Writing $m,m'$ for the old and new means, the signed update is

$$m'-m=\frac{N-n}{n}m+
N L\left(c_{C\cup B}-c_{C\cup A}\right).$$

In fact a process on $N$ vertices with tests $F$ succeeds by draw $t$ with probability $\sum_S c_F(S)(1-|S|/N)^t$. This is inclusion–exclusion on the missed tests, with the zeroth power interpreted as one. The empty union contributes one. Summing failure probabilities over $t\ge0$ gives $N L(c_F)$. Applying this identity with each graph's own order proves the update. In the vertex insertion case the first term accounts for dilution of the old draws. The second term accounts for changed tests, including the new landmark's information.

This is a general formula, with no guarantee that only a few tests change. For a pendant insertion the [specialized leaf rule](../pendant-landmark-update/README.md) gives a simpler probabilistic explanation.

## A large increase from one vertex

Add a universal vertex $w$ to a base graph of order $n$, forming its cone. Let $\Delta$ be the maximum base degree. If $n>2\Delta$ and $n\ge3$, the edge and mixed means of the cone are exactly

$$m_e=(n+1)(H_n-1),\qquad m_m=(n+1)H_n,$$

where $H_n=\sum_{j=1}^n 1/j$.

The spokes $wi,wj$ can be distinguished only by $i,j$. All but one base vertex must therefore be drawn to resolve edges. This suffices. Zero reports identify the marked endpoints of each edge. Two distinct base edges cannot have the same marked endpoints with only one vertex missing, since a missing endpoint is then determined. The only possible confusion with a spoke is a base edge with one endpoint missing. Some marked base vertex lies outside the union of its endpoint closed neighborhoods, whose size is at most $2\Delta$ by adjacency. There the base edge has distance two and the spoke has distance one.

For mixed resolution the objects $w$ and $wi$ force $i$ for each base vertex. Once all are present, zero reports distinguish everything except potentially $i$ and $wi$. Some base landmark outside the closed neighborhood of $i$ separates them. Collecting all but one or all of the $n$ base vertices gives the displayed means.

### Vertex landmarks on fans and wheels

Let the base be $P_n$ or $C_n$ and $T$ the vertex stopping time in the cone. We obtain

$$\Pr\left(\frac{3T}{n+1}-\log n\le s\right)
\ \longrightarrow\ e^{-e^{-s}}(1+e^{-s}),$$

$$\mathbb E T=\frac{n+1}{3}\left(\log n+\gamma-1+o(1)\right),$$

where $\gamma$ is Euler's constant. Thus all three means jump by order $n\log n$. Before insertion the vertex and edge means are bounded and the mixed mean is at most linear by Sections 4.1 and 4.3 of the source. No larger order of increase is possible since collecting every vertex always suffices.

Here is a proof of the limit with its expectation. Give every cone vertex an independent rate-one Poisson process. The successive labels are independent uniform draws and the gaps are independent of the labels with mean $1/(n+1)$. Write $\tau$ for the continuous stopping time. At $t=(\log n+s)/3$ each base vertex is still absent independently with probability $q=e^{-t}$.

Call a base vertex dark if its entire closed base neighborhood is absent. Any two dark vertices give identical reports, since every drawn base landmark has distance two to each, and $w$ has distance one to both. The number $D$ of dark degree-two vertices converges to a Poisson variable with mean $\lambda=e^{-s}$.

Indeed for fixed $k$, the $k$th factorial moment sums over ordered distinct centers. Disjoint triples contribute $(n^k+O_k(n^{k-1}))q^{3k}\to\lambda^k$. Group overlapping triples into $h<k$ connected components under intersection. There are $O_k(n^h)$ choices since each group has bounded span, and the union size is at least $3h+1$. Each such contribution is $O_k(n^hq^{3h+1})=o(1)$. This gives Poisson convergence by factorial moments. The path ends contribute at most $2q^2$ in probability.

Conversely, a colliding pair of base vertices at base distance at least three must both be dark. Their closed neighborhoods are disjoint, and any mark in either would distinguish them. Two degree-two vertices at distance one or two have four distinguishing base marks for all sufficiently large $n$. For consecutive centers these are the centers and their two outer neighbors. At distance two they are the centers and their two nonshared neighbors. Endpoints create only boundedly many exceptional close pairs with at least the two centers distinguishing. Confusion of $w$ with a base vertex requires all marks outside its closed base neighborhood to be absent. Hence the probability of any of these extra failures is at most

$$2nq^4+4q^2+nq^{n-3}.$$

It tends to zero. Thus success has limiting probability $\Pr(\operatorname{Poisson}(\lambda)\le1)$.

For the expectation, put $Y=3\tau-\log n$. For $s\ge0$ the right tail is bounded by the extra failures above plus $nq^3+2q^2$ for the presence of any dark vertex. This is at most a constant times $e^{-2s/3}$ for large $n$. For the left tail use time $(\log n-s)/3$ when nonnegative. At least $n/4$ disjoint degree-two triples can be selected for large $n$. The number missed has binomial law with mean at least $e^s/4$. Success requires at most one miss. Using $\Pr(X\le1)\le 2\mathbb E[2^{-X}]$ gives an upper bound $2\exp(-e^s/8)$. At negative time the left tail vanishes. The two bounds permit taking means in the limit.

The limiting law is $-\log Z$ for $Z$ with density $z e^{-z}$ on $z>0$. Its mean is $-\Gamma'(2)=\gamma-1$ by the gamma recurrence. Finally $\mathbb E T=(n+1)\mathbb E\tau$ by conditioning on the label sequence. The mean squared difference between $\tau$ and $T/(n+1)$ is $\mathbb E T/(n+1)^2=O(\log n/n)$ by the independent exponential gaps. This transfers the distributional limit to the draw count.

## Checks

Run `python3 -I -B verify.py`. [The script](verify.py) tests all 755 edits of the three specified kinds from connected labeled graphs of orders two through four, with all three models. It compares edited distances to fresh breadth-first searches and signed updates to independent first-step recursions on sets of marks. It also checks both six-vertex examples, and checks the edge and mixed cone criteria directly for both base families through order twelve. The limit law and the general update are written arguments.

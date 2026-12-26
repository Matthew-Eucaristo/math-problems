# When are the costs of successive Roman improvements convex?

[Paleta, arXiv:2612.33352v1, §7, Problem 5, p. 17](https://arxiv.org/pdf/2612.33352v1#page=17) asks when the cost increments are nondecreasing, including under restrictions on permissions and prices.

## The unit-cost classification

Let $G$ be a finite simple graph with $n$ vertices, maximum degree $\Delta$, and Roman domination number $\Gamma>2$. A Roman labeling assigns each vertex 0, 1 or 2, with every zero adjacent to a two. Its weight is the sum of labels, minimized by $\Gamma$. Let $C_q$ be the cheapest purchase of missing edges that allows weight at most $\Gamma-q$, for $0\le q\le L=\Gamma-2$.

With all edges available at unit cost and **at least one existing edge**, the following are equivalent.

1. The increments $C_q-C_{q-1}$ are nondecreasing.
2. $C_q=q$ for every $q$.
3. $\Gamma=n+1-\Delta$, or equivalently some optimum labeling uses just one two.

For an edgeless graph, $C_q=q+1$ for $q>0$, so the increments are nondecreasing only for $n=3$ under the stated assumption $\Gamma>2$.

### Why the last step decides the question

Each purchased edge saves at most one unit. When deleting it, at most one zero loses its required neighbor, and changing that zero to one repairs the labeling. Thus $C_1\ge1$, and removing one edge from a cheapest purchase at level $q$ proves $C_q-C_{q-1}\ge1$.

At target weights two and three only one two can fit. A labeling with no two costs at least $n$. At weight two we must make a vertex universal, costing $n-1-\Delta$. At weight three we may leave one nonneighbor labeled one, costing $n-2-\Delta$. This holds also when $\Gamma=3$, since $\Delta\ge1$ and $3\le n+1-\Delta$ then imply equality. The last increment therefore equals one. Nondecreasing increments force all of them to equal one, giving $n-1-\Delta=L$.

Conversely, when $\Gamma=n+1-\Delta$, put a two on a maximum-degree vertex and ones on its nonneighbors. Buying any $q$ missing edges from this vertex saves $q$ by changing the corresponding ones to zeros. For the exceptional edgeless graph, any improvement needs some $s\ge1$ twos and at least $q+s$ zeros, each requiring a distinct purchased edge. A star with $q+1$ edges realizes the bound.

For example, two disjoint triangles have $\Gamma=4$, $\Delta=2$ and costs $(0,2,3)$. The price of the first improvement already exceeds the price of the last one.

## Exact tests with permissions and prices

Let $A$ be the allowed edges, all of positive cost. Define a finite family $\mathcal P_q$ directly from the original neighborhoods. Take $\mathcal P_0=\{\varnothing\}$. For $q>0$ consider every nonempty set $S$ of centers with $2|S|\le\Gamma-q$. Write

$$D_S=V\setminus N[S],\qquad d_S=2|S|+|D_S|-\Gamma\ge0.$$

Include every purchase joining exactly $q+d_S$ distinct receivers in $D_S$ to $S$, using **one** allowed edge per receiver. Every such purchase succeeds. Conversely a successful labeling with twos on $S$ leaves at most $\Gamma-q-2|S|$ vertices of $D_S$ labeled one. Every other receiver needs a new link to $S$, so the purchase contains a listed plan. The finite range ends at the last nonempty family. For unrestricted unit costs this gives the center profile $C_q=\min_S(q+d_S)$ with the displayed size constraint. For $q=0$ the same profile works when $\Delta\ge1$, because a singleton has weight at most $n$ and a center-free labeling costs $n$.

**Fixed prices.** For each center set, sort the cheapest available links per receiver. Retain the prefix of length $q+d_S$ if it exists. At every interior finite level $q$, and for each pair of retained plans $F,H$ at levels $q-1,q+1$, respectively, some retained middle plan must cost at most $(c(F)+c(H))/2$. Use the empty plan at zero. This is necessary and sufficient by taking the cheapest endpoints. If an optimum singleton can reach all its nonneighbors and its links are the $L$ cheapest allowed edges, all levels cost the corresponding prefix sums, giving a simple sufficient rule.

**Uniform guarantee over a price range.** Fix $R\ge1$. The following test uses the full families, before price-dependent pruning. It characterizes all permission sets preserving convexity for **every** positive price vector of ratio at most $R$. For each interior finite $q$ and each $F\in\mathcal P_{q-1}$, $H\in\mathcal P_{q+1}$, find a probability distribution on $B\in\mathcal P_q$ such that, writing $z_e=2\Pr(e\in B)-1_{e\in F}-1_{e\in H}$,

$$\sum_{e\in A} z_e+(R-1)\sum_{e\in A}\max(0,z_e)\le0.$$

This is a linear feasibility test using upper bounds on the positive parts. For a guarantee over **all** positive prices replace the inequality by $z_e\le0$ for every edge.

Indeed prices may be scaled into $[1,R]^A$. For a fixed endpoint pair, the required worst-case gap is the maximum over this box of the minimum of $2c(B)-c(F)-c(H)$ over middle plans. Allowing distributions leaves the inner minimum unchanged. By finite minimax, applied to the box corners and middle plans, this equals the minimum over distributions of the maximum of $\sum_e c(e)z_e$ over the box. Each positive coefficient chooses $R$ and each negative one chooses one, yielding the test. For unbounded ratios take integer $R\to\infty$ and a convergent subsequence in the finite probability simplex. Since $\sum_e z_e$ is bounded, the total positive part tends to zero. Conversely a nonpositive vector works for every positive price. These tests may require exponentially many plans.

## Verification boundary

[Increments.lean](Increments.lean) proves the last-step identity, lower step bound and convexity equivalence for an arbitrary unrestricted center profile with $C_0=0$. The graph reduction, edgeless exception and price tests above are written proofs. [verify.py](verify.py) independently enumerates Roman labelings and uses all single-edge additions to compute the costs on every labeled graph of orders three through six, including the edgeless exception.

```sh
lean -DwarningAsError=true Increments.lean
python3 verify.py
```

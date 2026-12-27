# How much coverage do repeated neighborhoods cost?

**Q82. Proposed answer to [Paleta, Problem 4, page 16](https://arxiv.org/pdf/2612.33352v1#page=16).** We give lower and upper bounds using the adjacency eigenvalues, with equality criteria for connected strongly regular graphs. Both improve the corresponding degree estimates for Roman reinforcement on the Petersen graph. We give a spectrum for which the two endpoints of the resulting integer interval for three centers are both attained. We do not assert optimality at every spectrum.

## Count the extra visits

Place $s$ centers in a finite simple connected $d$-regular graph of order $n$. Each visits itself and its $d$ neighbors. Write $D=d+1$. If a vertex receives three visits it contributes two repeats. The fewest possible repeats are

$$
\eta_s=sD-M_s,\qquad M_s=\max_{|S|=s}|N[S]|.
$$

For example, two nonadjacent vertices of the Petersen graph have one common neighbor. Adjacent vertices count each other as well, so they have two common closed neighbors. The best pair covers seven vertices in eight visits.

We have $\eta_1=0$. For a complete graph $\eta_s=n(s-1)$. Below the graph is noncomplete and $2\le s\le n$. The elementary lower bound is $\max(0,sD-n)$.

## A spectral lower bound

For every consecutive pair $x<y$ of **distinct restricted** adjacency eigenvalues (discard the single eigenvalue $d$), put

$$
a=-xy-d,\quad b=2+x+y,\quad
L_{xy}(s)=as+\min(0,b)s(s-1)+(dD-a-bd)s^2/n.
$$

There are at least two restricted eigenvalues, since a single one would make the adjacency matrix constant off the diagonal. Then

$$
\eta_s\ \ge\ \frac{\max_{x,y}L_{xy}(s)}{\min(s,D)}. \tag{1}
$$

Indeed, let $A$ be the adjacency matrix, $B=A+I$, $z$ the indicator of $S$ and $m=Bz$. Count ordered pairs of different visits to the same vertex. With $h=\min(s,D)$,

$$
Q=\sum_v m_v(m_v-1)=z^T(B^2-DI)z
\le h\sum_v\max(0,m_v-1)=h(sD-|N[S]|).
$$

For each restricted eigenvalue $t$, $(t-x)(t-y)\ge0$. Thus $t^2+2t-d\ge a+bt$. On the constant subspace the left side is $dD$, and the squared length of the projection of $z$ there is $s^2/n$. By the spectral theorem,

$$
Q\ge as+bz^TAz+(dD-a-bd)s^2/n\ge L_{xy}(s),
$$

since $z^TAz$ is twice the number of edges among the centers. This proves (1).

## An upper bound from one good pair

Write $T=\mathrm{tr}(A^3)$, the sum of the cubes of all adjacency eigenvalues, and set

$$
\delta=\min\left(2+\frac{T}{nd},\ \frac{nd(d-1)-T}{n(n-D)}\right),\qquad U=n-2D+\delta .
$$

These entries are the average closed-neighborhood intersections over adjacent and nonadjacent ordered pairs. The first counts the two endpoints and the common neighbors. The second follows by subtracting $T$ from the total number $nd(d-1)$ of ordered two-step walks with distinct endpoints.

Choose a pair with intersection at most $\delta$. At most $U$ vertices are still uncovered. For any such vertex all $D$ centers that could cover it are among the remaining $n-2$ choices. Add a uniformly random $(s-2)$-subset there. Linearity of expectation gives

$$
\eta_s\ \le\ sD-n+U\,\frac{\binom{n-2-D}{s-2}}{\binom{n-2}{s-2}}. \tag{2}
$$

A binomial with top smaller than bottom counts zero choices. If $n-2<D$, already $U=0$ since every pair covers the graph. In general $U\ge0$ since it is a mean number of uncovered vertices for one pair type.

## All equality cases for strongly regular graphs

Take the usual noncomplete connected parameters $(n,d,\lambda,\mu)$, with $\lambda$ common neighbors for adjacent vertices and $\mu$ for nonadjacent ones. Here $d>1$, $\mu>0$ by connectivity, and $\lambda\le d-2$ since otherwise adjacent vertices would be true twins throughout the connected graph. Counting edges from a vertex's neighbors to its nonneighbors gives

$$
\mu(n-d-1)=d(d-1-\lambda).
$$

The matrix identity $A^2=(d-\mu)I+(\lambda-\mu)A+\mu J$, with $J$ all ones, gives the two restricted roots. Conversely, for a connected regular graph with just two restricted eigenvalues the same quadratic relation follows by projection onto the constants. In particular the parameters here are determined by the spectrum.

Now $\delta=\min(\lambda+2,\mu)$ and (1) becomes $\delta s(s-1)/h$. Indeed $Q$ counts ordered pairs of centers weighted by the intersection of their closed neighborhoods. The spectral inequality before replacing $z^TAz$ is exact.

**Equality in (1), before rounding.**

* For $2\le s\le D$ there must exist $s$ closed neighborhoods with the **same intersection of size $\delta$ for every pair**. This criterion is also sufficient. Equivalently they share a core of size $\delta$ and the parts outside the core are disjoint. The centers form a clique or an independent set. The clique is allowed only if $\lambda+2\le\mu$, the independent set only if $\mu\le\lambda+2$.
* For $s>D$ equality holds precisely when $s=n$ and $\lambda+2=\mu$.

To see this, equality requires every pair to have intersection $\delta$ and every multiply visited vertex to receive exactly $h$ visits. When $h=s$ that vertex must be in every chosen neighborhood. Any adjacent pair of centers then belongs to the common core and forces all centers to be adjacent to each other. Conversely a shared core gives exactly the required multiplicities. When $h=D<s$, some vertex receives all $D$ visits since $\delta>0$. It and all its neighbors are centers. Each of these neighbors receives at least two visits and hence $D$. Connectivity propagates this to every vertex. All pairs then have minimum intersection exactly in the stated parameter case.

**Equality in (2), before rounding, holds precisely when**
$s=2$, $s>n-D$, **or** $U=0$.

These cases follow by choosing a best pair, or because the complement of any closed neighborhood has size $n-D$. To prove strictness otherwise, fix a best pair $P$ and let $W$ be the uncovered set, of size $U>0$. Write $k=s-2$, so $1\le k\le n-2-D$. Equality would force **every** $k$-element completion of $P$ to leave the same number uncovered. For a fixed $v$ outside $P$, sum this number over completions containing $v$. The result is

$$
(U-|N[v]\cap W|)\binom{n-3-D}{k-1}.
$$

The binomial is positive and the number of completions containing $v$ does not depend on $v$. Thus $|N[v]\cap W|$ is constant off $P$, necessarily $DU/(n-2)$ by double counting.

Choose $i\in P$ and put $p=|N[i]\cap P|$. Sum the constant over $N[i]\setminus P$. Each vertex of $W$ is nonadjacent to $i$ and contributes $\mu$. Cancelling $U$ forces

$$
\mu(n-2)=D(D-p).
$$

For an adjacent pair $p=2$. Combining with the parameter relation yields $\mu=\lambda+1+\lambda/(d-1)<\lambda+2$, contradicting minimality of this pair. For a nonadjacent pair $p=1$, it gives $\mu=d(\lambda+2)/(d-1)>\lambda+2$, again a contradiction.

## Where the bounds are sharp

At $s=2$ both bounds equal $\delta$ on every connected noncomplete strongly regular graph. For a larger lower-bound equality, choose the three neighbors of a Petersen vertex. Their closed neighborhoods have just that vertex as the common core.

A more informative test uses the **same spectrum for two different answers**. On 16 vertices the rook graph and the Shrikhande graph both have parameters $(16,6,2,2)$ and spectrum $6^1,2^6,(-2)^9$ where powers indicate multiplicities. At $s=3$ the volume bound gives $\eta_3\ge5$, while (2) gives $\eta_3<7$ by strictness. Thus the only possibilities are 5 and 6.

* On the four-by-four rook board three centers miss at least the intersection of an unused row and column. Diagonal centers in the first three rows miss just one square. Hence $\eta_3=6$.
* On the Shrikhande board use coordinates modulo four with steps $\pm(1,0),\pm(0,1),\pm(1,1)$. Centers $(0,0),(1,2),(2,1)$ cover all 16 squares, giving $\eta_3=5$.

The intersection parameters follow by counting common neighbors, also checked for each pair in the replay. Consequently the interval cannot be tightened using that adjacency spectrum alone.

## Roman reinforcement

A Roman labeling uses labels 0, 1, 2 with each zero adjacent to a two. Its minimum weight is $\Gamma$. Assume $\Gamma>2$ and allow every missing edge at unit cost. To lower the weight, place twos at $1\le s\le\lfloor(\Gamma-1)/2\rfloor$ centers. Each uncovered vertex costs a one unless we buy an edge to a center. Each purchase covers at most one new vertex. Thus [Corollary 12, page 8](https://arxiv.org/pdf/2612.33352v1#page=8) gives

$$
r_R=\min_s\big(n+1-\Gamma-s(d-1)+\eta_s\big).
$$

Insert the lower bounds rounded up and the upper bound rounded down, taking the minimum separately on each side. A strict upper bound at an integer may be reduced by one. The equality tests above apply to the real spectral inequalities themselves.

The Petersen graph has $\Gamma=6$. One center covers four, two cover at most seven and three suffice to cover ten. The degree bounds in Theorem 14 give $1\le r_R\le3$. The terms for one and two centers are 3 and 2 by our pair calculation, so **both bounds become 2**.

## Verification and scope

Run `python3 verify.py` and `lean -DwarningAsError=true Overlap.lean` with Lean 4.37.1 here. The Python check uses exact integer and rational arithmetic. It enumerates center sets for 24 strongly regular examples, checks both equality descriptions at 240 sizes, tests two non-strongly-regular cubes and independently enumerates Petersen labelings and single-edge additions. The Lean file proves the multiplicity inequality, its equality criterion and the final parameter contradiction. The spectral and graph arguments are written proofs. These estimates use elementary spectral projection and averaging. No priority claim is made.

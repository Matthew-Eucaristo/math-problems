# Landmark variance on graphs, from paths to coupon collection

[Geneson, Lu and Worley, Question 8.6](https://arxiv.org/pdf/2612.35538v1#page=30) asks for extremizers of the variance of the number of independent uniform vertex draws with replacement until all objects are distinguished by their distances. We determine the **minimum** and all minimizers for vertices and, separately, for edges. Edge distance is the smaller endpoint distance. For the mixed process distinguishing vertices and edges together, we determine the **maximum** and every maximizer by a general coupon-collection argument. The mixed minimum and the two single-type maxima remain open here.

## Proposed classification for the single-type minima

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

## The mixed maximum

For every $n\ge2$ the largest mixed variance is

$$V_n=\sum_{i=0}^{n-1}\frac{ni}{(n-i)^2}.$$

The maximizers are exactly the graphs in which **all but at most one vertex** $x$ have some neighbor $y$ with $N[x]\subseteq N[y]$. Here $N[x]$ consists of $x$ and its neighbors. The complete graph and the star both qualify. The source's [Proposition 6.4](https://arxiv.org/pdf/2612.35538v1#page=21) requires every vertex to have such a neighbor to maximize the mixed **mean**.

We prove a general bound for drawing coupons. Call a subset successful according to any increasing rule on $n$ labels, with the empty set failing and the full set succeeding. Write $M$ for the number of independent uniform draws until success.

**Claim.** $\operatorname{Var}M\le V_n$. Equality holds precisely when success requires collecting all of a fixed set of $n$ or $n-1$ labels.

### A one-crossing comparison

Give each label an independent rate-one Poisson process and write $\tau$ for the continuous time of success. The combined gaps are independent exponentials of rate $n$, independent of the labels. Conditional means and variances therefore give

$$\frac{\operatorname{Var} M}{n^2}=\operatorname{Var}\tau-\frac{\mathbb E\tau}{n}.$$

At time $t$ each label is present independently with probability $p=1-e^{-t}$. Let $F(p)$ be the success probability. We use the derivative form of the biased edge-isoperimetric inequality for increasing events, as in [Ellis, Keller and Lifshitz, Theorem 1.6](https://arxiv.org/pdf/1702.01675v2#page=4). In our notation it reads

$$pF'(p)\ge F(p)\frac{\log F(p)}{\log p}\qquad (0<p<1).$$

Here is a short proof. Include the two constant rules using $0\log 0=0$. Induct on the number of labels, splitting on the last label to write $F=(1-p)g+ph$ where $0\le g\le h$ are the two conditional probabilities as functions of $p$. The induction bounds the derivatives of $g,h$. Since $\log p<0$, the remaining inequality to prove is

$$(1-p)g\log g+ph\log h-F\log F\le -p(h-g)\log p.$$

If $h=0$ this is immediate. Divide by $h$ and set $u=g/h$. The left side becomes $(1-p)u\log u-v\log v$ with $v=(1-p)u+p$. This is convex in $u$, having second derivative $p(1-p)/(uv)$ for $u>0$. At zero and one it equals the right side after division, which is affine in $u$. This proves the inequality.

Consequently $r(p)=\log F(p)/\log p$ is nonincreasing, by differentiation. Compare $\tau$ with a random variable $X_a$ having distribution function $(1-e^{-t})^a$ on $t\ge0$, for any real $a>0$. As $t$ increases, the difference of distribution functions $F(p)-p^a$ can change sign only from negative to positive, since $p^{r(p)}=F(p)$.

Suppose some proper subset succeeds. Then some $(n-1)$-set succeeds, so $F(p)\ge p^{n-1}$. Choose $a\in(0,n-1]$ with $\mathbb E X_a=\mathbb E\tau$. This is possible because the mean increases continuously from zero and $\tau$ is stochastically bounded by $X_{n-1}$. Continuity follows by dominated convergence using that same bound.

The survival difference $\Pr(\tau>t)-\Pr(X_a>t)$ integrates to zero and goes from nonnegative to nonpositive. Multiplying it by $t-t_0$ at a crossing $t_0$ makes it nonpositive everywhere. Integrating shows $\mathbb E\tau^2\le\mathbb E X_a^2$ by the tail moment formula. If there is no sign change, the equal means already force identical distributions. In all cases equality of variances requires identical distributions by continuity.

### Why the discrete correction still permits the bound

Define $B_n(a)=\operatorname{Var}X_a-\mathbb E X_a/n$. The change of variables $p=1-e^{-t}$ gives

$$\mathbb E e^{zX_a}=a\int_0^1 p^{a-1}(1-p)^{-z}\,dp
=\frac{\Gamma(a+1)\Gamma(1-z)}{\Gamma(a+1-z)}\quad(z<1).$$

Taking the first two derivatives of the log at zero, or using Euler's product for the gamma function, yields

$$\mathbb E X_a=\sum_{k\ge1}\left(\frac1k-\frac1{k+a}\right),\qquad
\operatorname{Var}X_a=\sum_{k\ge1}\left(\frac1{k^2}-\frac1{(k+a)^2}\right).$$

The derivatives in $a$ converge locally uniformly by comparison with inverse squares. The ratio of the variance derivative to the mean derivative is

$$\frac{\sum_{k\ge1}2/(k+a)^3}{\sum_{k\ge1}1/(k+a)^2}
=\frac{\int_0^\infty t\,w(t)e^{-(a+1)t}\,dt}
{\int_0^\infty w(t)e^{-(a+1)t}\,dt},\qquad w(t)=\frac{t}{1-e^{-t}}.$$

The integral identity follows by expanding the denominator of $w$ as a geometric series. The weight is strictly increasing since $e^t>1+t$ for $t>0$. Weighting an exponential variable of rate $a+1$ by this function strictly increases its mean. Indeed for independent copies $U,V$, the product $(U-V)(w(U)-w(V))$ is almost surely positive, so the covariance is positive. The ratio is therefore strictly greater than $1/(a+1)$, which is at least $1/n$ for $a\le n-1$. Thus $B_n$ is strictly increasing up to $n-1$.

We conclude that $\operatorname{Var} M/n^2\le B_n(a)\le B_n(n-1)$. For integer parameters the sums telescope, giving $B_n(n-1)=B_n(n)=V_n/n^2$. The case when only the full set succeeds is exactly the ordinary coupon collector and achieves this value too.

In the proper-subset case equality requires $F(p)=p^{n-1}$. Some fixed $(n-1)$-set already ensures success, and the event of containing it alone has that full probability. Every particular subset has positive probability for $0<p<1$, so no set missing any required label can succeed. Conversely collecting $n-1$ fixed labels achieves equality. This proves the claim.

For mixed resolution, [Lemma 2.3 of the source](https://arxiv.org/pdf/2612.35538v1#page=4) says that omitting $x$ alone fails exactly when $x$ has a neighbor with the stated closed-neighborhood inclusion. Thus the condition counts mandatory labels. If exactly one omission succeeds, every successful set contains the other $n-1$ vertices by monotonicity, and that set itself succeeds. If no omission succeeds all vertices are required. The complete graph attains the bound for every order, so the claim gives the asserted classification.

In the two single-type models every one-vertex omission succeeds. The general coupon bound is then strict for $n\ge3$ and leaves their sharp maxima undetermined.

## Independent checks

[verify.py](verify.py) enumerates connected graphs through order six, allowing repeated isomorphism types. Every connected graph has an ordering in which each vertex after the first has a neighbor earlier in the order. There are 9,765 such labeled encodings at order six. The code builds distances by shortest-path relaxation. At each unresolved set $S$ with $k$ marks it computes remaining first and second raw moments $A,B$ by conditioning on **one more draw**, including the chance $k/n$ of staying put.

$$(n-k) A(S)=n+\sum_{x\notin S}A(S\cup\{x\}),$$
$$(n-k) B(S)=n(2A(S)-1)+\sum_{x\notin S}B(S\cup\{x\}).$$

Both moments vanish on success. These recursions give exact variances without using the discovery decomposition. They also check paths and cycles through order 80. [Bounds.lean](Bounds.lean) checks the local distance pigeonhole steps, the class-size inequality, the cleared polynomial identity with $p=L/D$ and the crossover expansion. The graph and probability arguments are written proofs. The same code checks the mixed maximum and its equality condition on the connected graph encodings through order six. As a separate test it enumerates every nonconstant increasing rule on two through five labeled coupons by its minimal successful sets, including all 7,579 such rules on five labels.

```sh
python3 -I -B verify.py
lean -DwarningAsError=true Bounds.lean
```

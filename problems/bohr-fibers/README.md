# The single-fiber test for Bohr recurrence

**Q387 · characterization for [Goswami and Nagar, Problem 3.27](https://arxiv.org/pdf/2612.16640v1#page=18).** Let $T$ be a homeomorphism of a compact Hausdorff space. For a point $x$ take its own orbit closure $X_x$ and the maximal equicontinuous factor $\pi:X_x\to Y$. Then

$$
 x\ \text{is Bohr-zero recurrent}\quad\Longleftrightarrow\quad
 \pi^{-1}(\pi(x))=\{x\}.
$$

In particular this is a necessary and sufficient condition for a distal point. The proof does not require distality. In plain terms, after passing to the largest factor whose iterates preserve closeness uniformly, no other point should have the same image as $x$.

**Prior result.** In the minimal compact metric setting this is the order-one case of Huang, Shao and Ye, [Theorem 6.8](https://arxiv.org/pdf/1110.6599v1#page=30) and [Theorem 8.2.1](https://arxiv.org/pdf/1407.1179v1#page=79). See also [their Definition 1.2 and the following identification of the order-one family](https://arxiv.org/pdf/1110.6599v1#page=5). We give a direct compact Hausdorff argument in the terminology of the question and a test showing why distality alone is insufficient.

## A compact clock

Use two-sided returns to neighborhoods of $x$, as in [Q385](../bohr-translates/README.md). Write $K=b\mathbb Z$ for the Bohr compactification and $e:\mathbb Z\to K$ for its dense embedding. A Bohr-zero set contains $e^{-1}(V)$ for some neighborhood $V$ of zero in $K$. One can think of $e(n)$ as recording every rotation angle after $n$ steps. See [Definitions 2.3 and 2.4](https://arxiv.org/pdf/2612.16640v1#page=6).

Record the clock and position together in the compact set

$$
 F=\overline{\{(e(n),T^n x):n\in\mathbb Z\}}\subseteq K\times X_x.
$$

The clock-zero fiber consists only of $(0,x)$ exactly when $x$ is Bohr-zero recurrent. Indeed if $(0,y)\in F$ with $y\ne x$, choose disjoint neighborhoods of $x$ and $y$. Every clock neighborhood of zero permits a visit to the second one, contradicting the return condition at the first. Conversely, for an open neighborhood $U$ of $x$, project the closed subset of $F$ with position outside $U$ onto $K$. This compact projection misses zero under the singleton assumption. Its complement gives the required neighborhood.

## From the clock to a factor

Assume this fiber is a singleton. Under translation by $e(1)$ in the first coordinate and $T$ in the second, $F$ is minimal. Indeed every nonempty closed invariant subset projects onto $K$ by density of the rotation. It contains $(0,x)$ and hence its whole orbit closure.

Let $F+t$ mean translation in the clock coordinate only. Two such translates that meet coincide, since they are minimal under the same action. Thus

$$
 L=\{t\in K:(t,x)\in F\}=\{t\in K:F+t=F\}
$$

is a closed subgroup. If $(a,y),(b,y)\in F$, the translate $F+(b-a)$ meets $F$, so $b-a\in L$. Consequently

$$
 y\longmapsto a+L\quad\text{for any }(a,y)\in F
$$

is well defined on $X_x$. Its graph is a compact image of $F$, which proves continuity by closed projection. It is onto $K/L$ and intertwines the dynamics with rotation by $e(1)+L$. The fiber at the zero coset contains only $x$, by translating a clock value in $L$ back to zero. This rotation is equicontinuous. Its factor map therefore factors through $\pi$, so the fiber of $\pi$ at $x$ is also a singleton.

## Back to return times

Suppose $\pi^{-1}(\pi(x))=\{x\}$. For any open neighborhood $U$ of $x$, the set $W=Y\setminus\pi(X_x\setminus U)$ is a neighborhood of $\pi(x)$ with $\pi^{-1}(W)\subseteq U$.

Write $S$ for the transformation on $Y$. The closure of its powers in the topology of pointwise convergence is a compact topological group of homeomorphisms by equicontinuity, as recalled in [§2.1](https://arxiv.org/pdf/2612.16640v1#page=4). The map $n\mapsto S^n$ extends to $K$ by its universal property. Evaluate at $\pi(x)$ and take the inverse image of $W$. This gives a neighborhood of zero in $K$ whose integer times take $x$ into $U$.

## A distal example that fails

On the two-dimensional torus set $T(s,t)=(s+\alpha,t+s)$ with irrational $\alpha$. Distinct first coordinates maintain a fixed separation, and with equal first coordinates the second-coordinate separation stays fixed. Thus the system is distal.

The vertical displacement after $n$ steps is $D(n)=ns+\binom n2\alpha$ modulo one. If some point passed the return test, there would be a Bohr neighborhood on which $\|D(n)\|<1/10$. Shrink it to a symmetric Bohr neighborhood $B$ whose pairwise sums stay inside the original one. For $m,n\in B$ we would have

$$
 \|mn\alpha\|=\|D(m+n)-D(m)-D(n)\|<3/10.
$$

Yet the closure of $\{m\alpha:m\in B\}$ contains an open arc around zero. Indeed take a smaller Bohr neighborhood $B'$ with $B'-B'\subseteq B$. Finitely many translates of $B'$ cover the integers by compactness, as in Q385. The corresponding translates of the closed image of $B'$ cover the circle by irrationality. A finite union of closed sets with empty interior cannot cover the circle, so this closed image contains an arc. Taking differences proves the assertion for $B$.

Choose $n\in B$ so large that multiplication by $n$ sends this arc onto the circle. The displayed inequality confines the entire closed image to the arc of radius $3/10$, a contradiction. Thus even in this explicit distal system no point passes the return test.

## Replay

Run `python3 -IB verify.py`. [The checks](verify.py) use all 900 pairs of cyclic orders through 30, test the displacement identity on 66,049 integer pairs, and certify 30 examples where $q\alpha$ approaches zero and $q^2\alpha$ stays away for $\alpha=\sqrt2-1$. These finite calculations illustrate distinct steps. The compactness and all-frequency arguments are mathematical proofs, without formal verification.

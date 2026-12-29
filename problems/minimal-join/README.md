# Minimal counterexamples of unbounded volume

[Oliver Clarke, Question 6.6](https://arxiv.org/pdf/2610.17988v1#page=27), considers counterexamples to effectiveness for an involution. Could minimality force exactly $n+2$ lattice points, normalized volume four and a zero quadratic coefficient in the ordinary $h^*$-polynomial?

**Answer.** No to all three. Here is a nine-dimensional example with 12 lattice points, volume 40 and quadratic coefficient 6. There are also examples of arbitrarily large volume in the fixed dimension 13.

The construction uses the free join with a reflected square attributed to Aran S. Ziegler in [Clarke, Example 9.2](https://arxiv.org/pdf/2610.17988v1#page=40). The minimality argument below applies to that whole construction, including the earlier examples. We supply a different small input simplex and vary the volume.

## What minimal means here

For an involution $\sigma$ preserving a lattice polytope $P$, let $\varphi_P$ be the equivariant Ehrhart numerator. Its two character evaluations are the ordinary $h^*$-polynomial and the trace series. Effectiveness requires the trivial and sign multiplicities to be nonnegative in every degree. A counterexample has a polynomial numerator with at least one negative multiplicity.

Minimality here concerns inclusion. There must be no proper full-dimensional invariant lattice subpolytope having exactly the same fixed section $P^\sigma$. This does not ask for the lowest possible dimension among all examples.

Let $Q$ be any full-dimensional lattice polytope in dimension $r$. Write
$$
R(Q)=\operatorname{conv}\left(
\{(a,b,0,1):a,b\in\{0,1\}\}
\cup\{(0,0,z,0):z\in Q\}\right)
$$
in coordinates $(x,y,z,u)$, omitting the final height one. It has dimension $r+3$. Set $\sigma(x,y,z,u)=(u-x,y,z,u)$.

Consider any invariant lattice subpolytope with the same fixed section. At $u=0$ the entire copy of $Q$ is fixed, so it is required. At $u=1$ the section contains the two points with $x=1/2$ and $y=0,1$. To retain either one requires both endpoints of its unit edge. Indeed a convex combination attaining the extremes of $u$ and $y$ uses only that edge, whose only lattice points are its endpoints. Thus all four square vertices are required. These points and $Q$ generate the entire join. **Whenever this join is a counterexample it is minimal.**

## A simplex of volume twenty

Take
$$Q=\operatorname{conv}(0,e_1,\ldots,e_5,(-1,-1,-1,-1,-6,20))\subset\mathbb R^6.$$
The numerator of its Ehrhart series counts lattice points by height in the half-open parallelepiped on the homogenized vertices. This follows by taking integer and fractional parts of the unique cone coefficients. The last vertex has coefficient $j/20$, with $0\le j<20$ integral. The coefficients on the five unit vectors are forced by integrality. The coefficient on the origin completes the height to
$$\left\lceil\frac{5j+(6j\bmod20)}{20}\right\rceil.$$
Consequently
$$
h^*_Q=1+t+5t^2+4t^3+3t^4+5t^5+t^6=(1+t)g(t),
\qquad g(t)=1+5t^2-t^3+4t^4+t^5.
$$

## Where the negative coefficient occurs

At height $k$, the slice with last coordinate $u$ contains a square of side $u$ times $(k-u)Q$. The square contributes $(u+1)^2$ points and, under reflection, $u+1$ fixed points when $u$ is even and none otherwise. Its two series are
$$\frac{1+t}{(1-t)^3},\qquad\frac{1+t^2}{(1-t^2)^2}.$$
Multiply each by the ordinary Ehrhart series of $Q$. To pass to numerators multiply by $(1-t)^{r+4}$ at the identity and $(1-t)^{r+3}(1+t)$ at the reflection, whose negative eigenspace is one-dimensional. We obtain
$$
h^*_{R(Q)}=(1+t)^2g(t),\qquad
\varphi_{R(Q)}(t)(\sigma)=(1+t^2)g(t).
$$
Both are polynomials. Half their difference, the sign multiplicity polynomial, is $tg(t)$. Its coefficient in degree four is $-1$. In that degree the ordinary coefficient is seven but the trace is nine.

The ordinary polynomial has coefficients $1,2,6,9,7,8,6,1$. Their sum is the normalized volume 40, the linear coefficient gives $10+2=12$ lattice points, and the quadratic coefficient is six.

## A fixed dimension with no upper volume bound

Replace $Q$ by its free lattice join with the tetrahedron
$$\operatorname{conv}(0,e_1,e_2,(1,1,m)),\qquad m\ge2.$$
Use separate coordinate blocks and a join coordinate equal to zero or one on the respective factors, with the action trivial on both. Its Ehrhart series is the product by the same slicing argument. The tetrahedron contributes $1+(m-1)t^2$, since every nonzero residue in its parallelepiped has height two.

The new $R$ has dimension $6+3+1+3=13$ and volume $40m$. Its sign coefficient at degree four remains $-1$ since the former degree-two sign coefficient was zero. Minimality still follows from the two end slices.

## Reproduction

Run `python3 -IB verify.py` for the [parallelepiped computation](verify.py), including the tetrahedra for $2\le m\le500$. Run `python3 -IB independent.py` for [direct integer slicing](independent.py) of the nine-dimensional example and recovery of both numerators through degree 21. The minimality and infinite-family arguments are written proofs, without proof-assistant verification.

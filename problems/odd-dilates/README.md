# Which dilations preserve effectiveness?

[Oliver Clarke, Conjecture 8.7 and Question 8.8](https://arxiv.org/pdf/2610.17988v1#page=39), concern lattice polytopes with an involution. A character is effective if each irreducible representation has nonnegative multiplicity. A series is effective if every coefficient is.

**Conjecture 8.7 holds.** If the equivariant Ehrhart numerator of $P$ is effective, the same is true of every positive integer dilate $mP$.

**Partial answer to Question 8.8.** Let $E$ be the set of odd positive integers $m$ giving effectiveness. Either it is empty or it contains all but finitely many odd positive integers. It is closed under odd multiples. The example below realizes exactly
$$E=\{3,5,7,9,\ldots\}.$$
Thus the suggested choice between the empty set and all odd positive integers misses a third case. We give a finite test for a specified $P$. Which sets occur as $P$ varies remains a separate classification problem.

## Keep every $m$-th coefficient

Write $\epsilon$ for the sign character and $p,q$ for the dimensions of the positive and negative eigenspaces on the homogenized space of dimension $n+1$. Work in the representation ring, where $\epsilon^2=1$. Let $F_P$ be the series whose degree $k$ counts the permutation representation on lattice points at height $k$ in the cone. Its equivariant numerator is
$$\varphi_P(t)=D(t)F_P(t),\qquad D(t)=(1-t)^p(1-\epsilon t)^q.$$
Use the action on the dilate induced by scaling. The homogenized representations are conjugate over the reals, so the determinant factor $D$ is unchanged. Write $V_m(\sum f_i t^i)=\sum f_{mj}t^j$. Then $F_{mP}=V_m(F_P)$ and $V_m(g(t^m)f(t))=g(t)V_m(f(t))$.

If $m$ is odd then $\epsilon^m=\epsilon$. With $S_m(x)=1+x+\cdots+x^{m-1}$ we get
$$
\varphi_{mP}(t)=V_m\left(\frac{D(t^m)}{D(t)}\varphi_P(t)\right)
=V_m\left(S_m(t)^p S_m(\epsilon t)^q\varphi_P(t)\right).
$$
Every factor multiplying $\varphi_P$ is effective. Products of true representations and selection of coefficients preserve effectiveness. This proves the odd case and closure under odd multiples, by starting with any effective dilate.

For even $m$, use [Stapledon, Theorems 1.4 and 1.5](https://arxiv.org/pdf/2311.17273v3#page=3). Since the group has order two, $P$ has an invariant regular triangulation with vertices in the lattice divided by $m$. Scaling gives an invariant regular lattice triangulation of $mP$, hence effectiveness. [Clarke, Section 6.2](https://arxiv.org/pdf/2610.17988v1#page=25) explains this route around a gap in an older proof. This completes Conjecture 8.7.

## An explicit cutoff for each dimension and action

An effective numerator is polynomial since its dimensions are the coefficients of the ordinary $h^*$-polynomial of degree at most $n$. By [Clarke, Proposition 6.5](https://arxiv.org/pdf/2610.17988v1#page=25), if $\varphi_P$ is nonpolynomial then so is every odd dilate, and $E$ is empty. For instance, this occurs for a unit square reflected across a midline. All odd integers occur for the unit square reflected across a diagonal, which has an invariant triangulation.

Suppose now that $\varphi_P$ is polynomial. The dimension and trace of $\varphi_P$ are $h^*$ and $T=(1+t)^{q-p}H$, where $H/(1-t^2)^p$ counts fixed points and $H$ is nonnegative by [Lemma 8.1](https://arxiv.org/pdf/2610.17988v1#page=35). The degree of $T$ is at most $n$ because the two constituent fixed-point polynomials have degree at most $p-1$. Indeed multiplying their even and odd series by $(1-t^2)^p$ kills coefficients from degree $2p$ on, so $\deg H\le 2p-1$. The extraction formula then bounds the dilated numerator degree by
$$\left\lfloor\frac{(m-1)(n+1)+n}{m}\right\rfloor=n.$$

Let $V=h^*(1)>0$. We use the [mixed parameter inequality](https://matthew-eucaristo.github.io/math-problems/explore/q401.html) at one, giving $H(1)\le 2^{p-q}V$. Assume $q\ge1$, since a trivial action is immediate.

Fix $1\le k\le n$ and odd $m\ge 2n$. Write $A_{m,k},B_{m,k}$ for the dimension and trace in degree $k$. The dimension is the coefficient at $mk$ in $S_m(t)^{n+1} h^*$. The coefficients of $S_m^{n+1}$ are symmetric and unimodal. For example a symmetric unimodal sequence is a nonnegative sum of indicators of intervals about its center. Convolving two such indicators gives a symmetric trapezoid, proving the claim by induction. For $0\le i\le n$ the index $mk-i$ has distance at least $m-n-1$ from both ends. At index $m-n-1$ the upper bound $m-1$ on each exponent is inactive, so stars and bars gives
$$A_{m,k}\ge V\binom{m-1}{n}.$$

The fixed count at $j$ is at most $H(1)\binom{\lfloor j/2\rfloor+p-1}{p-1}$. Multiply the series of fixed counts at $0,m,2m,\ldots$ by $(1-t)^p(1+t)^q$, whose absolute coefficient sum is at most $2^{p+q}$. This gives
$$|B_{m,k}|\le 2^{2p}V\binom{\lfloor nm/2\rfloor+p-1}{p-1}.$$
The dimension bound grows as $m^n$ and the trace bound as $m^{n-q}$. For a concrete sufficient test use $\binom{m-1}{n}\ge(m/2)^n/n!$ and $\lfloor nm/2\rfloor+p-1\le nm$. All odd $m$ with
$$m\ge2n,\qquad m^q>2^{2p+n}\frac{n!\,n^{p-1}}{(p-1)!}$$
give effectiveness. Indeed $A_{m,k}\ge|B_{m,k}|$ is exactly the multiplicity test, and degree zero is trivial. This cutoff is deliberately generous. It proves cofiniteness and leaves finitely many smaller scales to test.

## An exact exception at one

Use [Clarke's Example 5.6](https://arxiv.org/pdf/2610.17988v1#page=20). The involution exchanges the first and last blocks of three coordinates. Take the convex hull of the orbits of
$$
(1,0,0,0,0,0),\quad (0,0,1,0,0,0),\quad
(0,1,0,1,1,0),\quad (0,0,1,1,1,0).
$$
Here $p=4,q=3$ and the paper gives
$$h^*=1+t+t^3+t^4,\qquad T=1-t+2t^2-t^3+t^4.$$
The sign multiplicity at degree two is $-1$ for $m=1$. For $m=3$ the degree-two dimension and trace become $728$ and $26$, giving sign multiplicity $351$.

For every $k=0,\ldots,6$ the two multiplicities at $m=3+2a$ are polynomials in $a$ of degree at most six. Indeed the ordinary point counts at $(3+2a)j$ are degree at most six and the fixed counts use one parity for each $j$, of degree at most three. Multiplication by the fixed denominator factors gives fixed linear combinations of those counts.

For a polynomial $f$ of degree at most six, Newton interpolation gives
$$f(a)=\sum_{j=0}^6\Delta^j f(0)\binom{a}{j},\qquad \Delta f(a)=f(a+1)-f(a).$$
Here are the seven forward differences, starting with the value at zero. The input uses only $m=3,5,\ldots,15$. Every entry is nonnegative, proving effectiveness for every integer $a\ge0$.

```text
type    k  value  first through sixth differences
trivial 0 1 0 0 0 0 0 0
trivial 1 53 299 819 1301 1208 608 128
trivial 2 377 5027 22542 48507 54904 31584 7296
trivial 3 623 13998 81167 203968 255984 158464 38656
trivial 4 377 9251 60859 168960 229104 150784 38656
trivial 5 53 1296 8870 26243 38104 26784 7296
trivial 6 1 19 119 349 536 416 128
sign 0 0 0 0 0 0 0 0
sign 1 53 295 814 1299 1208 608 128
sign 2 351 4970 22495 48493 54904 31584 7296
sign 3 623 13961 81099 203936 255984 158464 38656
sign 4 351 9166 60767 168928 229104 150784 38656
sign 5 53 1287 8847 26229 38104 26784 7296
sign 6 0 15 114 347 536 416 128
```

## Two ways to reproduce the table

Run `python3 -IB verify.py` for the [counting calculation](verify.py). It uses the series $h^*/(1-t)^7$ and $(1+t)T/(1-t^2)^4$, subsamples each and multiplies by the two determinant factors.

Run `python3 -IB independent.py` for the [vertex calculation](independent.py). In the order of the four representatives each followed by its image, number the vertices $0,\ldots,7$. The relation $v_0+v_4=v_1+v_5$ splits the polytope into the simplices omitting 0 or 4. Subtract the smaller coefficient on 0 and 4 from both and add it to 1 and 5 to see the covering. The shared facet is included just once. The program counts half-open parallelepipeds for these cones and for the fixed simplex with rays at height two. It then uses geometric sums to extract the characters. Both scripts print the same certificate. These are exact finite computations supporting the written argument.

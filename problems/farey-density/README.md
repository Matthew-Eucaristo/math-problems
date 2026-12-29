# Counting gaps in a thinned fan and pairing two kinds of rays

**Q332 and Q333.** Two proposed answers to Doan Quang Tien, [Questions 7.2 and 7.3](https://arxiv.org/pdf/2612.35329v1#page=18). For Q332 we compute the limit as a convergent series of rational areas with an explicit error bound. For Q333 we give a direct geometric bijection valid for every sufficiently large norm ball. These results concern different questions about the same fan.

## Q332 · How many singular fixed points survive?

List all primitive integer vectors of sup norm at most $h$ by angle. Delete each independently with fixed probability $0<q<1$, and put $p=1-q$. Count the fraction $\delta_k$ of fixed points with singularity index at least $k$ for a fixed integer $k\ge2$, using [Yang's denominator in `5.2](https://arxiv.org/abs/1605.08739). With probability tending to one each octant contains a retained interior ray, so that each consecutive retained pair gives a fixed point and its determinant gives the index. Set the ratio to zero if there are no points. Values assigned on the exceptional noncomplete fans do not affect the limit.

Take the Farey triangle $\Omega=\{0<x,y\le1,\ x+y>1\}$ and use twice ordinary area as probability measure. Put $(x_0,x_1)=(x,y)$ and

$$d_s=\left\lfloor\frac{1+x_{s-1}}{x_s}\right\rfloor,\qquad x_{s+1}=d_s x_s-x_{s-1}.$$

Set $D_{-1}=0,\ D_0=1,\ D_s=d_s D_{s-1}-D_{s-2}$. Define $P_{r,k}=2\,\mathrm{area}\{(x,y)\in\Omega:D_r\ge k\}$. The answer is

$$\delta_k \ \xrightarrow{\ \mathrm{prob.}\ }\ p\sum_{r=0}^\infty q^r P_{r,k}.$$

**A computable error bound.** Keep only $r\le R$ and digit strings with every digit at most $M\ge1$. This gives a lower bound and misses at most

$$q^{R+1}+\frac qp\,\frac4{(M+1)(M+2)}.$$

For fixed digits, each $x_s$ is a linear form. Clip the triangle successively to $x_{s+1}\le1$ and $x_s+x_{s+1}>1$. These inequalities enforce the chosen floor and keep the next pair in the triangle. Hence each summand after truncation is a finite sum of rational polygon areas.

### Proof

Within the first octant the rays are consecutive Farey fractions written as (denominator, numerator). The starting pairs of denominators are precisely the coprime integer points in $h\Omega$ (see Lemma 2.2 and Remark 3.6 of the paper). In the other octants, ordered unimodular coordinate symmetries preserve the same statistics, with reversal where needed. For fixed $r$ we can ignore at most $O(r+1)$ starts per octant crossing an endpoint. The recurrence for adjacent primitive vectors is $v_{s+1}=d_s v_s-v_{s-1}$. Taking determinants with the start gives $\det(v_0,v_{r+1})=D_r$.

The normalized coprime points become uniform in $\Omega$. For any fixed polygon, Möbius inversion of the ordinary area count gives the number in its $h$-dilate as $h^2\,\mathrm{area}/\zeta(2)+O(h\log h)$, by summing the boundary errors $O(h/d+1)$ for $d\le h$. The digit map $(x,y)\mapsto (y,d_1 y-x)$ permutes these coprime pairs, with inverse $(X,Y)\mapsto(\lfloor(1+Y)/X\rfloor X-Y,X)$, and preserves area by its unit Jacobian on each piece. The single digit tail $d_1>M$ has normalized area $4/((M+1)(M+2))$, by integrating over $x+y>1$, $(M+1)y\le1+x$. A union bound for $r$ digits, also valid asymptotically on the finite grids, lets us remove the digit cutoff. The empirical fraction of starts meeting the determinant test therefore tends to $P_{r,k}$.

With $N$ initial rays, a fixed admissible gap of $r$ deletions has probability $p^2q^r$. For fixed $r$, the count of such gaps with determinant at least $k$ has variance $O_r(N)$ since disjoint windows are independent. Dividing by $N$ gives convergence in probability to $p^2 q^rP_{r,k}$. The retained count divided by $N$ tends to $p$. A longer gap requires the next $R+1$ rays after a retained start to be missing. Its expected count summed over starts is at most $Np q^{R+1}$. Markov's inequality allows passage from finite sums to the infinite limit. Summing the geometric and digit tails gives the displayed error bound since $p\sum r q^r=q/p$.

For $q=1/3$, $k=2$, $R=5$ and $M=16$, exact clipping places the limit between $931768/3903795$ and $962638/3903795$.

## Q333 · A direct pairing for all norms

Let $K$ be any closed norm ball containing $[-2,2]^2$. Include all primitive vectors in $K$ as rays. In particular the sup-norm statement holds for every integer $h\ge2$. Write the index of a ray $y$ with predecessor $x$ and successor $z$ as $\kappa(y)$ where $x+z=\kappa(y)y$. We pair rays of index one with rays of index at least three.

Consecutive vectors have determinant one by the empty-triangle argument in Lemma 6.1 of the source. Conversely an ordered determinant-one pair $u,v$ in $K$ is consecutive precisely when $u+v$ is outside $K$. Indeed any intervening primitive vector is $a u+b v$ with positive integral $a,b$, and the triangle with vertices $u,v,au+bv$ contains $u+v$.

Fix a primitive vector $c\in K$. List all $d_j=d_0+jc$ with $\det(c,d_j)=1$. Let $B$ be the greatest index with $d_B\in K$, and put $P_j=c+2d_j$. The feasible indices for each list form integer intervals. If $P_j\in K$, both $d_j=(P_j-c)/2$ and $d_{j+1}=(P_j+c)/2$ belong to $K$ by convexity and symmetry.

**Why the second interval is nonempty.** For a unit coordinate vector $c$ take a perpendicular unit vector $d$ with determinant one. Otherwise let $L=|c|_2\ge\sqrt2$ and choose $d$ in the list with $|c\cdot d|\le L^2/2$. Its perpendicular component has length $1/L$. Thus $b=|c\cdot d|\ge\sqrt{L^2-1}$. Choose the sign of $c$ in $2d\pm c$ to reduce the parallel component. Either sign gives a member of the $P$ list. The vector obtained is a convex combination of $c$ or $-c$ with weight $1-2b/L^2$ and a perpendicular vector of length $L/b\le\sqrt2$ with weight $2b/L^2$. Both belong to $K$.

**The shared test is $P_{B-1}\notin K$.** The two descriptions below use the same parameter $c$.

1. A ray of index one with predecessor $c$ must equal $c+d_j$ with successor $d_j$. The two adjacency tests are $d_{j+2}\notin K$ and $P_j\notin K$. Since $d_j,d_{j+1}\in K$, this forces $j=B-1$. Conversely the shared test gives exactly this ray, $d_B$.
2. For a high-index ray $y$ with predecessor $x$, set $c=x-y$. Then $x-3y\in K$ by convexity between $x$ and $-z$, and $c\in K$ by convexity between $x$ and $x-3y$. Also $\det(c,y)=1$. Writing $y=d_j$ gives $P_j=x+y\notin K$ and $P_{j-1}=2y-c\in K$. Conversely require both tests and $j+1\le B$. The midpoint observation gives $d_{j-1},d_j\in K$. Convexity now gives $d_{j+1}\in K$ as well. Hence $x=d_{j+1}$ and $y=d_j$ are consecutive. Since $x-3y\in K$, the chord formula of Lemma 6.1 (or consecutive lattice points from $x$ to $-z$) gives $\kappa(y)\ge3$.

In detail, let $J=\max\{i:P_i\in K\}$. Always $J\le B-1$. The high-index candidate has $j=J+1$ and is available precisely when $J\le B-2$, the shared test. Hence the bijection is $d_B\leftrightarrow d_{J+1}$ for each qualifying $c$. The low ray recovers $c$ as its predecessor and the high ray recovers it as predecessor minus itself. This argument also explains why a size assumption matters: the unit square has diagonal rays of index one but no rays of index three or more.

## Reproduction

Run `python3 -IB verify.py`. [The program](verify.py) clips polygons over rational numbers, checks the single-digit masses against the integrated values, tests the determinant recurrence, and independently constructs and pairs 31,000 pairs across 161 fans from six norm families. These are finite checks of the formulas, not a simulation of convergence.

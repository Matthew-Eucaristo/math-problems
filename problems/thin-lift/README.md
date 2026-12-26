# A linear-size lift of frozen crossing-free partitions

In [§6, p. 27](https://arxiv.org/pdf/2612.34065v1#page=27), Gómez-Galicia, Maldonado, Oliveros and Torres ask whether the $k2^{d-2}$ points of Corollary 4.10 can be reduced in general position. **Yes for every $d>3$ and $k\ge6$.** Put $m=d-3$, $r=\lfloor m/2\rfloor$, $s=\lceil m/2\rceil$. There is a general-position configuration of

$$
n=(2+r)+(k-1)(2+s)
$$

points in $\mathbb R^d$ with an isolated vertex in the graph of partitions into $k$ nonempty parts with pairwise disjoint convex hulls. Edges move a single point. For $k=6$ the first sizes in dimensions $4,5,6,7$ are $17,18,23,24$. From dimension five on, even $n<3\cdot 2^{d-2}-1$ does not guarantee connectivity, already for six parts.

## Keep one endpoint thin

Use the surrounded family of $k$ skew lines in $\mathbb R^3$ from Lemmas 4.3–4.5. Write the endpoints of segment $i$ as $a_i=c_i-Lu_i$ and $b_i=c_i+Lu_i$. For each directed move of either endpoint $x$ of segment $i$ to segment $j$ there is a third segment $\ell$ and a relation

$$
\alpha x+\beta a_j+\gamma b_j=\delta a_\ell+\epsilon b_\ell,
\qquad \alpha+\beta+\gamma=\delta+\epsilon=1
$$

with all five coefficients positive, $\alpha\to0$ and the other four tending to $1/2$ as $L\to\infty$.

Here is the extra limit detail. Write $x=c_i+Lv$, where $v=\pm u_i$. The half-plane from line $j$ towards $v$ meets a third line $\ell$ transversally by surrounding and skewness. Solve
$$
c_j+t u_j+w\big(v+(c_i-c_j)/L\big)=c_\ell+z u_\ell.
$$
At $1/L=0$ the matrix is invertible and $w>0$. The solutions therefore stay bounded with positive $w$ for large $L$. Take $\alpha=w/L$, $\gamma-\beta=t/L$, $\epsilon-\delta=z/L$. This gives the limits, simultaneously for finitely many moves.

## Give each pair enough directions

Choose linear subspaces $U_i$ of $\mathbb R^m$ of dimensions $r,s,\ldots,s$ such that **each pair spans** $\mathbb R^m$. In the first $2r$ coordinates use the graphs $(z,\lambda_i z)$ for distinct slopes. With $m$ odd, add the last coordinate axis to every space except the first. In each $U_i$ take the vertices $V_i$ of a fixed full simplex with zero in its relative interior, using $\{0\}$ in dimension zero.

Replace segment $i$ by the part consisting of $(a_i,0)$ and all $(b_i,y)$ with $y\in V_i$. Distinct hulls remain disjoint by projection. For a move of $(x,y)$, lift the displayed relation by choosing
$$
u\in U_j,\quad v'\in U_\ell,\qquad
\gamma u-\epsilon v'=-\alpha y .
$$
There are solutions tending to zero. Indeed, take a fixed linear right inverse for the surjection $(u_1,u_2)\mapsto u_1-u_2$, apply it to $-\alpha y$, then divide the two outputs by $\gamma,\epsilon$. Thus $u,v'$ eventually lie in the relative interiors of the two simplices. Their strictly positive barycentric coordinates split the weights $\gamma,\epsilon$ among all the lifted vertices. Every transfer is blocked by an actual intersection.

## Perturb without losing the obstruction

The combined affine span of the intersecting sets has all $m$ vertical directions by the pair condition. Its projection contains the endpoints of two skew lines, so its dimension is $d$. The equations for a crossing have two separate weight-sum rows and $d$ difference rows. Their rank is $d+2$ because the within-side directions span $\mathbb R^d$ when the two affine hulls meet and together span it. Fix all nonpivot coefficients at their positive values and solve for a nonsingular pivot block. Small perturbations preserve strict positivity. The original disjoint compact hulls also remain disjoint. Intersect these finitely many open conditions and choose a general-position perturbation there. Sorting along a generic direction supplies a second partition with singletons, hence disconnection.

The choice of dimensions minimizes total size **within this pair-spanning construction**. The two smallest dimensions must sum to at least $m$, and each other one is at least the second smallest. A global minimum over all constructions remains unknown.

## Even with a common radial center

For $d\ge4$ one can also keep the disconnected example in **general position** for the radial graph of Definition 5.1. Require the projections onto the first three coordinates to be pairwise distinct as points, while keeping the projected hulls of different parts disjoint. This is possible because the original projected segments have positive separation and the extra distinctness condition is dense. The perturbation above can meet both requirements.

Choose another partition by cutting a generic projected order into $k-1$ singletons and a remaining part. Both partitions admit strict pairwise separators $a\cdot x=c$ in projection. For the first extra coordinate $y_1$ replace each separator by
$$
a\cdot x-c(1-y_1/T)=0.
$$
These hyperplanes all contain the point with $x=0$, $y_1=T$ and the remaining coordinates zero. For sufficiently large common $T$ all signs on the finitely many relevant points are preserved. Thus the frozen vertex and a second vertex coexist even with this fixed center, and also in the graph allowing the center to vary. Isolation holds because ordinary transfers are already impossible. Small changes of the center are allowed by shifting each hyperplane parallel to itself, preserving all strict signs.

## Independent checks

Run `lean -DwarningAsError=true Dimensions.lean` with Lean 4.37.1. It checks the pair budget, its conditional optimality (bound the sum by the smallest plus $k-1$ times the second smallest), strict saving, and six-part cutoff. The geometric and perturbation arguments are written mathematics.

Run `python3 -I verify.py` to check all transfers of explicit six-part examples for $4\le d\le12$ using integer determinants and exact rational weights. The script checks the pre-perturbation certificates. It uses the rational slope 2 in the cube construction with $L=10000$, without assuming that the resulting lines are surrounded.

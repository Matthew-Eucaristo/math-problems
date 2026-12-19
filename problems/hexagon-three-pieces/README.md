# Three and four pieces in the Sophie Taeuber-Arp problem

[Érika Roldán, arXiv:2612.12915v1, §§6, 7 and 10](https://arxiv.org/pdf/2612.12915v1) asks for proofs about partitions of a regular lattice hexagon of side $n$ into pairwise noncongruent convex polyiamonds. Area counts unit triangles and defect is largest minus smallest area. Write $D_r(n)$ for the least defect with $r$ pieces. All references below use that version. These are proposed proofs, without a priority or peer-review claim.

## Conjecture 6.3 holds

Let $x=\lfloor\sqrt{3}n\rfloor$, $a=3n^2-x^2$, $b=(x+1)^2-3n^2$ and $S=a+b=2x+1$. For $n\ge4$ the answer is

$$
D_3(n)=\min\{II(x),II(x+1),\max(S,2a-b,2b-a)\}\le S.
$$

Here $II(y)=\max(g,(3|y^2-3n^2|+g)/2)$ with $g=(3n-y)\operatorname{dist}(y-n,4\mathbb Z)$. At $n=2,3$ only $II(x)$ is needed, giving 6 and 8.

## Three pieces in Lean

The statement in §6 asks for the least possible defect, including the cases where the optimal second cut could conceivably give congruent pieces. Theorem `Hive.conjecture_6_3` is an `IsLeast` statement. It quantifies over all admissible triples and proves both existence and minimality. Here is the discrete proof.

### Representing the pieces

Use the paper's cube coordinates $x+y+z=0$. The three floors of the coordinates of an interior point of a unit triangle sum to $-1$ or $-2$. Each such triple indexes exactly one triangle. A lattice polygon whose sides follow the three line directions is convex precisely when it is the intersection of its supporting half-planes. Thus the six coordinate bounds in `Box` represent the convex polyiamonds of §§2.1 and 4.1. The lower bounds $l_i$ and upper bounds $h_i$ are integers, with $l_i<h_i$. Tightness requires $h_i+l_j+l_k\le0$ and $l_i+h_j+h_k\ge0$ for each coordinate. These inequalities say that all six values are attained. A cell belongs to a piece when its floors lie in the three half-open intervals $[l_i,h_i)$. A tiling requires disjoint cell sets covering the whole hexagon.

The geometric interpretation uses the usual correspondence between lattice polygons and their cells. As in §2.1, a plane isometry between two such polygons maps corners and edge directions to corners and edge directions. In cube coordinates this means an axis permutation, an optional simultaneous sign change and a lattice translation. Lean uses these discrete transformations directly. It does not develop the ambient Euclidean plane.

Write $L=-\sum l_i$, $H=\sum h_i$ and $w_i=h_i-l_i$. The region with only lower bounds is a triangle of area $L^2$. The three upper bounds remove disjoint corner triangles of areas $(L-w_i)^2$. Subtracting gives $2LH-\sum w_i^2$. The proof counts the cells of the first triangle by putting the two orientations in bijection with complementary halves of an $L$ by $L$ square. Lean also proves that congruence is equivalent to having the same unordered widths and the same unordered pair $\{L,H\}$.

### Why the short list suffices

Suppose a tiling beat the formula. Its defect would be below $4n$. For any three areas with mean $2n^2$, an absolute deviation $M$ forces defect at least $3M/2$.

Two disjoint pieces must have disjoint coordinate intervals on at least one axis. Otherwise the coordinatewise intersection has room for a cell. For instance, at least two of its lower bounds come from one piece. Tightness for that piece and overlap on the remaining axis force the sum of the three lower bounds to be negative. The same argument makes the upper sum positive. The lemma `fill_ranges` constructs the cell.

Choose one separating cut for each pair, oriented cyclically from the second piece toward the first. No cell can be on the positive side of all three, or on the negative side of all three. If no piece occupies a whole side of any cut, all six other sign patterns occur. Indeed, each oriented side must contain some cell outside the piece assigned to it, and the other two cuts then have forced signs.

All six patterns force the three cuts onto different axes. After permuting axes and possibly reversing all signs, they must be $x\ge u$, $y\ge v$, $z\ge w$. A mixed orientation would give a cell strictly larger in all three coordinates than another cell, impossible for sums $-1,-2$. The absence of the two constant sign patterns forces $u+v+w=0$. The pieces are then three sectors, for example $x\ge u$, $z<w$. If two thresholds have opposite strict signs, a sector has area at most $2(n-1)^2$ or at least $2n^2+4n$ by inclusion. Either contradicts the defect bound. At zero thresholds the sectors are congruent.

A whole cut side therefore occurs. A cap containing at least half the hexagon has area at least $3n^2$. For the remaining caps, a chord of length $y$ cuts off $y^2-n^2$ cells. Except at the two neighboring lengths in the formula the absolute deviation is at least $2x$. If there are two full caps, equal lengths would give congruent pieces. The only surviving pair has deviations $-a,b,a-b$. Two parallel cuts on opposite sides realize it.

### The second cut

With a short cap $x_1\ge u$, take $m=n-u$, $y=n+m$ and cut the rest at $x_2=w$. For $0\le w<m$ the signed difference of the other two areas is $(n+u)(m-4w)$. Negative $w$ only increases the difference from its value at zero. Thus $w=\lfloor(m+1)/4\rfloor$ minimizes the absolute difference and gives $II(y)$. At this cut the three width triples are

$$
(m,y,y),\qquad(n+u,n-w,2n-w),\qquad(n+u,n+w,n+u+w).
$$

They are pairwise distinct up to permutation, even at $w=0$. Theorem `Hive.minimum_II` proves the minimum over transverse cuts without imposing noncongruence. Theorem `Hive.attained` constructs an admissible tiling for the winning candidate, including sides two and three.

## Four pieces, §10 item (2)

There is a four-piece analogue of Corollary 5.2. For $n\ge2$ put $e=\min_{n<y<2n}|2y^2-5n^2|$ over integer lengths. Then

$$
D_4(n)\ge\min\{\lceil n/2\rceil,\lceil 2e/3\rceil\}.
$$

In particular **defect one is impossible**. For even $n$ the sum of four areas is divisible by four and cannot have the form $4a+j$ for $1\le j\le3$. For odd $n\ge3$, the error is odd and cannot be one since twice a square modulo five is 0, 2 or 3. For $n=1$ defect one would require two unit triangles.

To prove the bound suppose $d<n/2$. Each area is within $3d/4$ of $3n^2/2$, hence greater than $n^2$. We claim a whole piece must be a short chord cap. We use Proposition 7.1.

* **Chord.** A one-piece side gives the claim immediately by area. A two-against-two split must be central. Indeed the sum of two areas is within $d$ of half the total, and the first noncentral chord changes this by $4n-1$. Each half is cut by a straight line. In the coordinates of Lemma 7.3 a parallel cut gives a cap, a positive transverse cut creates a triangle of area at most $n^2$, and the remaining type creates a parallelogram of area $2n(n+c)$. Two such parallelograms would have the same area, thus the same sides and angle, contradicting admissibility.
* **Two Y-junctions.** By Lemma 7.2 the outer areas are values of $\Phi(\lambda,\mu)=2\lambda\mu-(\lambda-n)_+^2-(\mu-n)_+^2$ at two arguments differing by a diagonal shift, after swapping coordinates. Equality forces congruence. At the smaller point each coordinate exceeds $n/4$ since both are below $2n$ and the area exceeds $n^2$. Even the first diagonal step adds more than $n/2$ by the difference formulas in that lemma.
* **Y and T.** Two original Y sectors survive as in the proof of Theorem 3. Equality forces congruence. Each nonzero difference between these sectors exceeds $n/2$ by the factors $q(6n-4p-3q)$ and $2p(3n+q)$ of Proposition 4.3, where $p+q<n$.
* **Pinwheel.** After inversion if needed the inner triangle is $z_i\ge a_i$ for all three indices, with $\sum a_i<0$. Its corners are interior. The three outer pieces are the intersections with $z_i\le a_i, z_j\ge a_j$ for cyclic pairs $(i,j)$, choosing the cyclic order according to the extensions of the sides. Their areas are $\Phi(n+a_i,n-a_j)$ by Proposition 4.2. Equal thresholds would give rotational symmetry. Otherwise choose a minimum threshold followed by a threshold at least as large as the successor of a maximum threshold. This is possible in either cyclic order of three distinct values, and with a tie choose the minimum immediately before a maximum. The point for the maximum dominates the one for the minimum coordinatewise and strictly in the first coordinate. The smaller first coordinate is below $n$, so its first unit increase adds twice the second coordinate, greater than $n/2$. Subsequent increases can be taken monotonically in area. Indeed both endpoints satisfy $|\lambda-\mu|<n$ since the triangle corners are interior. Advance both coordinates together until one is finished, then the other, or take individual steps staying in this strip. The first horizontal step also stays in the closed strip since $\lambda<n$ and $\mu\ge1$. In that strip a unit increase has positive increment by the formula for $\Phi$. This contradicts the defect bound.

Thus some area is $y^2-n^2$, proving $2e\le3d$. This leaves the full classification of defect two unresolved. Questions 10.1–10.3 on arbitrary numbers of pieces also remain outside these results.

## Reproduce

From the repository root, run `problems/hexagon-three-pieces/check.sh`. It uses the existing Lean 4.33.1 Mathlib environment in `problems/f3-forest-edge-indifference`. The modules compile with warnings as errors. The final statement for three pieces is `Hive.conjecture_6_3` in `Three.lean`. There is no assumed structural lemma about tilings. For four pieces, `Four.even_area` uses the area sum and `Four.exclude_one` still requires `NearChord` for odd side lengths. The four-piece geometric argument above is separate from the three-piece theorem.

The independent Python check compares the formula to the cut minima through side 100 and tests the pinwheel inequality through side 20. For sides two through six it enumerates triples of actual cell sets with areas close enough to tie or improve the candidate. Congruence is tested directly on triangle centers under all twelve symmetries and translations. The respective minimum defects are 6, 8, 5, 9 and 12.

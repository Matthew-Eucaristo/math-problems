# Three and four pieces in the Sophie Taeuber-Arp problem

[Érika Roldán, arXiv:2612.12915v1, §§6, 7 and 10](https://arxiv.org/pdf/2612.12915v1) asks for proofs about partitions of a regular lattice hexagon of side $n$ into pairwise noncongruent convex polyiamonds. Area counts unit triangles and defect is largest minus smallest area. Write $D_r(n)$ for the least defect with $r$ pieces. All references below use that version. These are proposed proofs, without a priority or peer-review claim.

## Conjecture 6.3 holds

Let $x=\lfloor\sqrt{3}n\rfloor$, $a=3n^2-x^2$, $b=(x+1)^2-3n^2$ and $S=a+b=2x+1$. For $n\ge4$ the answer is

$$
D_3(n)=\min\{II(x),II(x+1),\max(S,2a-b,2b-a)\}\le S.
$$

Here $II(y)=\max(g,(3|y^2-3n^2|+g)/2)$ with $g=(3n-y)\operatorname{dist}(y-n,4\mathbb Z)$. At $n=2,3$ only $II(x)$ is needed, giving 6 and 8.

**Attainment.** Proposition 5.3 constructs the two parallel chords. For either eligible $n<y<2n$, use the T-cut in Lemma 6.4 with $m=y-n$, $\alpha=n-m$ and $w=\lfloor(m+1)/4\rfloor$. This rounds $m/4$ to a nearest integer, breaking ties down, with $0\le w<m$. The lemma gives exactly $II(y)$ before checking congruence.

In cube coordinates the first piece is the trapezoid above $z_2=\alpha$, with parallel sides $n,y$. Below it cut on $z_1=w$. For $w>0$ the boundary lists of the two pentagons, obtained by following the lines in Proposition 6.1 with this new cut, have lengths

$$
(n-w,n,\alpha,m-w,n+\alpha),\qquad(n+\alpha,w,n,\alpha,n+w).
$$

One has only one side longer than $n$ and the other has two. For $w=0$ the first remains a pentagon. The second becomes a trapezoid with parallel sides $\alpha,n+\alpha$ and cannot match the first chord piece since $\alpha<n$. Thus ignoring congruence in this minimization was harmless.

**Upper bound.** For $n\ge4$, $3n\le2x$ and $x+1<2n$ by squaring (for the first inequality use $\lceil3n/2\rceil^2\le3n^2$). Both T candidates have $g\le2x$. If $3\min(a,b)\le S$, the T candidate at the smaller error costs at most $S$. Otherwise $2a-b$ and $2b-a$ are both at most $S$, so use the two parallel chords.

**Exclusion.** Three deviations sum to zero, hence a single absolute deviation $M$ costs at least $3M/2$. Theorem 1 and Proposition 4.6 exclude admissible Y-partitions at defect at most $S$. A chord piece of at least $n$ strips has absolute deviation at least $n^2$ by Lemma 2.2, also too large. A shorter one has deviation $y^2-3n^2$. Outside the two neighboring lengths its absolute value is at least $2x$ by comparison with $(x-1)^2,(x+2)^2$. Thus every optimal T-partition costs at least the corresponding $II$. With two full chords the two outer caps cannot have the same length because that would make them congruent. Their deviations must therefore be $-a,b$, and the remaining deviation is $a-b$. This gives the third candidate. At $n=2,3$ the same exclusions apply against 6 and 8 respectively (no admissible Y at 2 by Lemma 4.5). At 2 the large-cap lower bound is exactly 6, hence cannot improve the result. Only one short length survives at each size and its T-cut attains the claimed minimum.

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

## Verification scope

Run `lean -DwarningAsError=true Defect.lean`, `lean -DwarningAsError=true Four.lean` and `python3 verify.py`. Lean 4.37.1 proves the minimum over the reduced possibilities (`Bound`) for every $n\ge2$ in `Hexagon.all_sizes`. This includes the two small cases and the strict square-root brackets. For four ordered areas, `Four.even_area` excludes defect one directly from the total for even side lengths. `Four.exclude_one` still requires the geometric implication `NearChord` for odd side lengths. The geometric reduction, realizability, congruence arguments and the source paper's lemmas are **not** formalized. The independent script compares against all short chord pairs and all second cut positions, checks the pinwheel separation numerically, and uses no floating point.

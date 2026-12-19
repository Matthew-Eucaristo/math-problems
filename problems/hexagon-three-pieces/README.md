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

For $n\ge1$, **defect one never occurs**. Four pieces attain defect two exactly when $n=2m$ and $x^2-10m^2=1$ for positive integers $x,m$. The first sides are $12,456,17316$. For every $n\ge2$ put $e=\min_{n<y<2n}|2y^2-5n^2|$, using integer $y$. Every admissible four-piece partition has

$$
d\ge\min\{n,\lceil 2e/3\rceil\}.
$$

The first two statements have earlier formal solutions in the trureturing project. See its [defect-one record](https://www.trureturing.org/research/roldan-2026-taeuber-arp-four-piece-defect-one/) and [defect-two record](https://www.trureturing.org/research/roldan-2026-taeuber-arp-four-piece-defect-two/). The proof here uses the same lattice model as the three-piece proof above. It uses six boundary cells to obtain a sharp enough cap lemma for every $d<n$. The divisibility argument at a Y-junction draws on [the earlier side-difference lemma](https://github.com/the-omega-institute/trureturing/blob/main/D5/S3/Geometry/Polygons/Roldan/FourPiece/DefectTwo/CapArithmetic.lean).

### Why a straight cut must isolate one piece

Write $x,y,z$ for the lower integer coordinates of a unit cell, with sum $-1$ or $-2$. A line at $x=t$ separates the cells with $x<t$ from those with $x\ge t$. The same convention applies to the other two coordinates. Let $n\ge2$ and $d<n$. The area $A$ of any piece satisfies $|4A-6n^2|\le3d<n^2$. A cut at distance at least $n/2$ from the center leaves at most $5n^2/4$ on the short side. Thus every line separating two pieces has its mark in $[-h,h]$, where $h=\lfloor(n-1)/2\rfloor$. Bounds outside this interval can be ignored inside the hexagon. A cell beyond such a bound would have to belong to another piece, and the separating line would supply a violated bound inside the interval.

Inspect the cells $(n-1,-1-h,-1-h)$ and $(h,h,-n)$ and their cyclic rotations, in that order around the boundary. Unless a single cut isolates a piece, each piece owns at most two of these cells and a pair must be adjacent. For example, owning the displayed pair leaves only the constraints $x\ge A,z<C$ effective. Its area is $F(A,-C)$, where

$$
F(u,v)=2(n-u)(n-v)-\min(u,0)^2-\min(v,0)^2.
$$

For these sectors exchanging $u,v$ preserves shape. A strict increase in both arguments lowers area by at least $n$, as does a change in one argument when the other stays zero. Equal pairs imply congruence. The six cells leave three possibilities up to symmetry.

* **Two adjacent pairs.** A gap between their separating marks would put another piece in a strip connecting the two pairs. That piece would own one of their boundary cells. Thus the sectors are $x\ge A,z<C$ and $y\ge B,x<A$. If $A+B+C=0$, the pairs $(A,-C)$ and $(-A,B)$ are strictly comparable or equal. Otherwise a cell next to their junction forces the two remaining pieces to separate at $x=A$. Any cut separating two pieces from two others must pass through the center by area, so $A=0$. The zero-argument comparison applies.
* **Opposite pairs.** Write the second sector as $z\ge E,x<D$. Separation forces the other pieces into $x<A,z<E$ and $x\ge D,z\ge C$. Alignment in either coordinate gives the central cut just considered. Otherwise coverage and disjointness force $A>D,E>C$. The cells immediately across both sector corners force a common separating line at $y=-A-C=-D-E$. Consequently $(A,-C)$ and $(E,-D)$ are strictly comparable or equal.
* **Three pairs.** With aligned marks their parameters are $(A,-C),(B,-A),(C,-B)$. Some two are strictly comparable or equal. A gap at $D<A$ in the first coordinate confines the remaining piece to $D\le x<A$, so both other marks must align. Coverage gives $D+B+C\le0\le A+B+C$. If both inequalities are strict, put $t=-B-C$. The remaining piece must contain $(t,B-1,C-1)$ and $(t-1,B,C)$, which makes it overlap the third sector. Equality gives two sectors of the first type above.

This proves that a piece is a cap of area $(2n-u)^2-n^2$, with $0<u<n$. Applying the area estimate to that piece gives the claimed lower bound. The error $|2y^2-5n^2|$ cannot be zero by descent, or one by reduction modulo five. Side one cannot accommodate four distinct shapes.

### Why only the positive Pell family survives

For $n\ge3$ and defect two, set $D=3n^2-8nu+2u^2$, the doubled deviation of the cap from the mean. Then $D\in\{-3,-2,2,3\}$. The case $D=2$ gives the positive Pell equation immediately with $x=2n-u$. In the other cases $n\ge5$ and $2n/5\le u\le3n/7$. The three remaining deviations are all $1$ for $D=-3$, all $-1$ for $D=3$, and in $\{-2,0,2\}$ for $D=-2$.

The three remaining pieces cover $x<u$. Pairwise separators either isolate one whole side of a cut in this region or give three distinct axes with consistent orientations. In the latter case the three marks $p,q,r$ sum to zero, since any other sum leaves an uncovered cell. Here are the exclusions verified by the proof.

1. **Y-junction.** Two areas are $F(p,-r)-F(u,-r)$ and $F(q,-p)$. The area bounds force $p<0$, $q\ge0$, and $0<4r<n+u$. Put $k=-p$. The second area $2(n-q)(n-k)$ rules out $D=3$ by parity. For $D=-2$ it has zero deviation, the first has deviation two, and the equations contradict each other modulo three. For $D=-3$ both equal $(3n^2+1)/2$. The two equations and the cap equation imply $n+u\mid4(k-q)=4r$, impossible.
2. **Parallel cut.** A second cap would be congruent to the first. A strip next to the first cap forces a central chord by area. A transverse cut of the remaining half has a piece with deviation $n(n-4t)$ for an integer $t$, which forces $4\mid n$ and contradicts the residual cases.
3. **Transverse cut.** Isolating $y\ge v$ forces $v>0$. Its deviation $l$ satisfies $n+u\mid5D+13l$. This excludes all three residual cases, using the small-side list below. Isolating $y<v$ forces $v<0$ and $2(n+u+v)^2=8nu+D+l$. Square residues leave only $D=3,l=-1$. For this case $n>36$. The last split either isolates an upper transverse piece again or gives $w=n-v\mid5n^2-1$. Since $(n+u+v)^2=4nu+1$, we then have $w\mid5u^2-1$ and $w\mid8nu+2$. Squaring and subtracting gives $w\mid36$, contradicting $w>36$.

For $3\le n\le36$, the only residual cap pairs $(n,u)$ are $(5,2),(7,3),(31,13)$. Lean checks this list directly. At side two the allowed areas lie in $[5,7]$. There is one shape of area five and two of area six, one of which is a unit hexagon. Four noncongruent pieces of total area 24 would require that hexagon. It has a centered coordinate interval. Cells just outside its two ends with the other two coordinates inside the hexagon must each belong to a piece of area five. They cannot belong to the same piece, a contradiction.

For the converse use the construction of Corollary 5.5. With $u=2n-x$ and $w=n/4$, the four regions are $x_1\ge u$, $0\le x_1<u$, $x_1<0$ with $x_2\ge w$, and $x_1<0$ with $x_2<w$. Their areas relative to $3n^2/2$ are $+1,-1,0,0$. The last two have different shapes.

## Reproduce

Run `problems/hexagon-three-pieces/check.sh` from the repository root with the existing Lean 4.33.1 Mathlib environment in `problems/f3-forest-edge-indifference`. The script rebuilds every module with warnings as errors. The final theorems are `Hive.conjecture_6_3` and `Hive.minimum_II` in `Three.lean`, `Hive.Quad.lower_bound` in `Bounds.lean`, and `Hive.Quad.minimum` and `Hive.Quad.defect_two_iff` in `FourPieces.lean`. The proofs quantify over the integer cell model described above. The correspondence between that model and convex polygons in the plane uses the paper’s geometric description. The results leave the questions for arbitrary numbers of pieces open.

The independent Python check compares the three-piece cut minima through side 100 and tests pinwheel separation through side 20. It enumerates three-piece partitions near the optimum for sides two through six, finding minima $6,8,5,9,12$. For four pieces it exhausts spreads at most two for sides one through eight and twelve using actual cells and all twelve lattice symmetries. It finds zero such tilings at the first eight sides and twelve at side twelve before symmetry reduction. Integer polygon areas are checked for twenty Pell constructions.

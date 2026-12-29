# An odd alphabet forces the Hamming graph under equal transmissions

**Q368 · partial answer to [Hayat and Khan, Problem 7.1](https://arxiv.org/pdf/2612.41461v1#page=15).** In $H(d,q)$ the vertices are words of length $d$ on $q$ symbols. Edges change one letter. The distance matrix lists all pairwise shortest-path lengths. Its eigenvalues with multiplicities form the distance spectrum.

**Proposed theorem.** Let $q\ge3$ be odd. A connected graph with the distance spectrum of $H(d,q)$ in which the **sum of distances from each vertex is the same** is isomorphic to $H(d,q)$, for every $d\ge1$.

The condition on the sums is called transmission regularity. It says nothing directly about the number of neighbors. For example, the [paper's Theorem 1.5](https://arxiv.org/pdf/2612.41461v1#page=2) separates the two notions when $q=4$. We do not assume an embedding in a Hamming graph as in their Theorem 1.6. Whether transmission regularity follows from the spectrum in general is their Problem 7.3. [Suil O](https://arxiv.org/pdf/2611.00126v1#page=2) gives examples with three distinct distance eigenvalues including zero where transmission regularity fails, for other spectra.

Here is the idea. Each ordinary edge becomes a step of length $\sqrt2$. All the steps along a shortest path are perpendicular. We decompose the available step directions into independent groups. For an odd alphabet, each group ends up giving one choice of a letter. The only finite enumeration needed for the theorem concerns one exceptional six-dimensional group when $q=3$.

## 1. Turn shortest paths into perpendicular steps

Write
$$
 n=q^d,\qquad b=d(q-1),\qquad c=q^{d-1}.
$$
By [Lemma 2.2](https://arxiv.org/pdf/2612.41461v1#page=4), the distance matrix $D$ has eigenvalues $bc,-c,0$ with multiplicities $1,b,n-b-1$. Since the row sums are constant, the all-ones vector belongs to the $bc$ eigenspace. Thus
$$
 (b/q)J-D=UU^\top,\qquad U^\top U=cI_b,\qquad U^\top\mathbf 1=0.
$$
Indeed take the columns of $U$ to be an orthonormal basis of the negative eigenspace scaled by $\sqrt c$. The rows $u_x$ have squared norm $b/q$ and
$$
 \lVert u_x-u_y\rVert^2=2D_{xy}.
$$

The edge differences generate a full-rank integral lattice $L$. They span because the graph is connected and the points sum to zero. Their inner products are integers by taking four entries of $D$ with alternating signs. This gives discreteness by pairing with any basis of edge differences. The lattice is even, since every generator has squared norm two and all cross terms occur twice. Call its vectors of squared norm two roots.

On a geodesic, the squared length of the sum of any consecutive steps is twice their number. Subtract the two sums of squared lengths of the paths obtained by omitting one end, then add back the one omitting both ends. For a segment of two or more steps this shows that its first and last steps are perpendicular.

## 2. The possible groups of directions

Here is a short derivation of the part of the ADE classification we need. Order the finite set of roots by a generic linear functional. The positive ones that cannot be split into two positive roots generate all roots, by induction on the functional. Two distinct such generators have inner product zero or $-1$. An inner product of one would make their difference a root, splitting one of them. They are linearly independent. Otherwise separate a relation into two nonnegative sums with disjoint support. Their inner product is nonpositive, so both sums vanish, impossible for a nonempty positive sum.

Join two generators when their inner product is $-1$. Their Gram matrix is twice the identity minus adjacency. Positive definiteness forbids a cycle (sum its vertices), a vertex with four neighbors (use weights two at the center and one on four neighbors), or two vertices of degree three (use weight two along the joining path and one on two extra neighbors at each end). Thus each component is a path or a tree with three arms. For arm lengths $a\le f\le h$ the Schur complement at the central vertex requires
$$
 \frac1{a+1}+\frac1{f+1}+\frac1{h+1}>1.
$$
Indeed the path matrix on $a$ vertices has determinant $a+1$ by expansion, with inverse endpoint diagonal $a/(a+1)$. This gives paths $A_r$, arms $(1,1,r-3)$ for $D_r$, and $(1,2,2),(1,2,3),(1,2,4)$ for $E_6,E_7,E_8$.

Every root lies in just one of these orthogonal components, since each nonzero lattice part has squared norm at least two. Project $u_x$ onto a rank $r$ component and call the result $p_x$. Its squared norm is constant. Across an edge either this projection stays fixed or every other projection stays fixed. Connectivity and the full norm give the assertion. In orthonormal coordinates on the component we have
$$
 \sum_x p_x=0,\qquad
 \sum_x p_xp_x^\top=cI_r,\qquad
 \lVert p_x\rVert^2=r/q .
$$
The last equality follows by taking the trace. The projection belongs to the dual lattice since its pairing with each generating edge is an integer difference of distances. All projections in one component lie in the same lattice coset. Also $np_x$ lies in the lattice since it equals $\sum_y(p_x-p_y)$.

There are two more useful restrictions.

* If the projections of two vertices differ by a root, that direction is used by an edge. Indeed the projected steps along a shortest path are mutually orthogonal and have squared norm two when nonzero. In this case exactly one survives.
* For every edge direction $v$ in this component, $|\langle p_x,v\rangle|\le1$ for every vertex $x$. This is the triangle inequality at the two ends of that edge.

We keep the calculations for even $q\ge4$ as well. They will be used in [Q369](https://matthew-eucaristo.github.io/math-problems/explore/q369.html) and [Q370](https://matthew-eucaristo.github.io/math-problems/explore/q370.html).

## 3. Path components and a descent

Realize $A_{m-1}$ by the simple roots $e_i-e_{i+1}$ in the hyperplane of coordinate sum zero. Its roots are all $e_i-e_j$ with $i\ne j$. Orthogonal roots have disjoint supports. Along any shortest path a given coordinate therefore changes by at most one. Its variance is positive by the second moment identity. It takes exactly two consecutive values and its mean is zero.

The dual condition makes all coordinates congruent modulo one, and the common coset makes that fraction the same at every vertex. Hence the two possible values are the same in every coordinate. Each projection is
$$
 \mathbf 1_K-(k/m)\mathbf 1,\qquad |K|=k,\qquad 1\le k\le m/2,
$$
where we may negate the whole component. The norm and the zero means give
$$
 qk(m-k)=m(m-1),\qquad \frac{m}{\gcd(k,m)}\mid q^d.
$$

Put $g=\gcd(k,m)$, $a=k/g$, $t=(m-k)/g$ and $B=a+t$. Then $a,t$ are coprime, $a\le t$ and
$$
 h=B/g=B^2-qat=a^2+t^2-(q-2)at
$$
is a positive integer dividing $B$. It divides $q$ since it is coprime to $at$. Every prime of $B$ divides $q$ and hence $h$, so $h>1$.

Replace $t$ by $t'=(q-2)a-t=(a^2-h)/t$. If $a^2>h$, this gives $0<t'<a$ and preserves the quadratic equation, coprimality and divisibility of the sum by $h$. Reorder and repeat. Equality $a^2=h$ is impossible by coprimality with $h$. At termination $a^2<h$, and
$$
 h-a\le t\le h-a^2.
$$
The first bound uses $h\mid a+t$ and the second uses the negative integer $t'$. Thus $a=1,t=h-1$, and substitution gives $h=q$.

Reverse the steps starting at $(1,q-1)$ by $(a,t)\mapsto(t,(q-2)t-a)$. When $q=3$ even the first reversal would be out of order. For $q\ge4$ the sums are $B=qU_j$ with
$$
 U_0=0,\quad U_1=1,\quad U_{j+1}=(q-2)U_j-U_{j-1}.
$$
In particular $g=U_j$ and $m=qU_j^2$. If $q$ is odd and at least five, an even $j$ gives $q-2\mid U_j$ by the recurrence, impossible since $B\mid q^d$. For $j=2l+1\ge3$,
$$
 U_j=U_{l+1}^2-U_l^2 .
$$
This follows from $U_{s+t}=U_sU_{t+1}-U_{s-1}U_t$ by induction on $t$. The factor $U_{l+1}+U_l$ is greater than one and congruent to $(-1)^l$ modulo $q$, since $U_i\equiv(-1)^{i-1}i\pmod q$ for $i\ge1$. This too is impossible. Hence for odd $q$ only $m=q,k=1$ survives.

## 4. The fork and exceptional trees

For $D_r$ use $e_i-e_{i+1}$ together with $e_{r-1}+e_r$. These generate the integer vectors of even coordinate sum and the roots are $\pm e_i\pm e_j$ for distinct positions. Dual vectors have coordinates all integral or all half-integral. For odd $q$, $np_x$ integral forces integral coordinates. Each coordinate then has sum zero and sum of squares $c$ odd. This contradicts $z^2\equiv z\pmod2$.

For later use, if $q\ge4$ is even, half-integral coordinates require $r/q\ge r/4$, hence $q=4$ and every coordinate is $\pm1/2$. In the integral case $q\mid r$. Each coordinate changes by at most two along a geodesic, since mutually orthogonal roots meeting a fixed position must use the same second position and there are at most two. Positive variance and zero mean then force all values into $\{-1,0,1\}$.

For the exceptional trees, using simple-root coordinates and their Gram matrix $G$, the dual is $G^{-1}\mathbb Z^r$. The determinants and possible squared norms modulo two are

| Type | Determinant | Squared norms modulo two |
|---|---:|---|
| $E_6$ | 3 | $0,4/3$ |
| $E_7$ | 2 | $0,3/2$ |
| $E_8$ | 1 | $0$ |

Indeed the determinant is the product of the three arm determinants times the central Schur complement. The dual modulo the original lattice has that order, by the index formula. In the first two cases the dual basis vector at the end of the longest arm has squared norm $4/3$ and $3/2$ respectively, by the corresponding principal minor. It generates the quotient. Norm modulo two is constant on cosets by evenness. In $E_6$ the two nonzero classes are negatives.

Comparison with $r/q$ leaves only $E_8$ at $q=4$ and $E_6$ at $q=3$. In each case the projections themselves are roots. The following finite argument eliminates the latter in the full graph.

## 5. A finite lemma in six dimensions

When $q=3$, **an irreducible $E_6$ component permits at most 26 different projections**. Here are the finite test and two ways to reproduce it.

Identify opposite roots to form 36 lines. Call a line used when at least one of its two roots occurs as a projection. Three lines form a triangle if representatives can be chosen to add to zero. Every pair of nonorthogonal distinct lines completes a unique triangle, by adding or subtracting their representatives to make a root.

If all three lines of a triangle are used, every pairing of actual projections on different lines of this triangle is $-1$. For otherwise the pairing would be one, so their difference would be a root on the third line. By Section 2 an edge would use that direction, but the projection on the third line would pair with it to $\pm2$. Therefore each of the three lines carries just one sign and those signs must have the stated pairings. The three negative pairings are consistent on a single triangle. Consistency across **all** triangles matters.

For a set $S$ of used lines let $T$ be the union of its complete triangles. We have the upper bound $2|S|-|T|$ on the number of projections. A second necessary condition comes from their second moments. Write $v_i$ for a representative in simple-root coordinates and $m_i$ for the total number of vertices on line $i$, counting both signs. Pair the second moment identity with two simple roots and reduce modulo two. Since $c$ is odd,
$$
 \sum_{i\in S}(m_i\bmod2)(Gv_i)(Gv_i)^\top=G\pmod 2.
$$

The finite test gives the following.

| Test for at least 27 projections | Result |
|---|---|
| Some line carries both signs | No support passes the sign, size and parity tests |
| No line carries both signs | 40 supports pass, each of size 27 |
| Directions outside each surviving support | Three mutually orthogonal groups, each a triangle of lines |

No edge direction can be a used line, again by the bound of one on pairings. Hence in the second row all edge directions lie in the three groups of the last row. This contradicts irreducibility. Indeed the generating edges would split into orthogonal groups and, by evenness, every root would then belong to a single group. The simple-root tree could not be connected and span rank six. This proves the finite lemma.

**First enumeration.** Run `python3 -IB verify.py`. It lists all roots by the bounds $v_i^2\le2(G^{-1})_{ii}$ on their six coefficients. It solves the parity equation on all lines by elimination. Of 32,768 parity masks, 9,944 admit consistent signs on their own complete triangles. These form nine orbits under simple reflections, which preserve all the tests. For one representative of each orbit it includes or omits every remaining line. It keeps the relative signs in connected groups of triangles, allowing a group to flip as a whole. A contradiction cannot be repaired by adding lines. The only size pruning gives every remaining line two possible signs. Across those nine runs there are 22 surviving extensions, counting repetitions and omitting the reflected copies. The check inspects the unused directions for each one.

**Second enumeration.** Compile `c++ -O3 -std=c++20 directions.cpp -o directions` and run `./directions`. It generates all 36 lines by reflecting a single one, so a line with both signs, if present, can be taken to be the first. It branches on the support **before** solving any parity equation. The search with single signs allows at most one point per line. The other search excludes a triangle through the first line and allows two signs per line unless its two partners in a triangle are already present. The program checks the span of the selected parity columns separately at each qualifying support. It tests 40 and 2,673,202 supports respectively and obtains the table above.

The two algorithms use integer computations. The finite lemma is computer-assisted, with no claim of verification by a proof assistant.

## 6. Count vertices to finish

For odd $q\ge5$, every component is now $A_{q-1}$ with $k=1$. The $q$ choices are the letters of one coordinate. For $q=3$, an $E_6$ component would contribute six dimensions but at most 26 choices, strictly less than the $3^3$ choices of three ordinary components of the same total rank. Since the ranks sum to $d(q-1)$, even one such exceptional component would reduce the product of all the numbers of choices below $q^d$. There are $q^d$ distinct points, a contradiction.

Thus in every odd case there are exactly $d$ ordinary components, each admitting $q$ letters. All possible words have to occur once. Different letters in a component have squared distance two, so the distance is exactly the number of differing coordinates. This identifies the graph.

In particular, for odd $q$ a counterexample to Problem 7.1 in any dimension would also be a counterexample to Problem 7.3. The proof leaves that possibility open.

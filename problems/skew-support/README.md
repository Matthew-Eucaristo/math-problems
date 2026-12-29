# Can one skew matrix replace all the vertex orders?

**Q374 · [Mira-Albanés, Remark 6.7](https://arxiv.org/pdf/2612.29742v1#page=24).** For each vertex order put $+1$ on a forward edge, $-1$ on its reverse and zero elsewhere in a skew matrix $B$. Can one write
$$
 \overline A(G;w_1,w_2)=\mathbb E\det(w_1 I+s B)=\det(w_1 I+s X),\qquad s^2=w_2,
$$
with a real skew-symmetric $X$ supported on the edges and canonically attached to the graph?

The word “canonically” affects the answer. Here are the precise versions we can settle.

* **Existence with zeros allowed on edges.** Yes, one can use just a maximum matching.
* **Invariance under graph symmetries.** No, even if we require only the absolute values of the entries to respect each symmetry. The four-cycle is a counterexample.
* **A choice up to isomorphism of decorated graphs.** Yes, one can give a rule for which all choices of coordinates yield isomorphic outputs. This is weaker than invariance of a matrix on the original vertex set.

These conclusions concern real weights. If support is required to be exactly the edge set and no symmetry is required, we give a sufficient condition below.

## 1. The size of a largest matching gives the number of factors

Write $n=|V(G)|$ and let $\nu$ be the largest number of disjoint edges. Expand the determinant using subsets of diagonal entries. The coefficient of $w_1^{n-2j}w_2^j$ is the average over orders of
$$
 \sum_{|U|=2j}\det B[U]=\sum_{|U|=2j}\operatorname{Pf}(B[U])^2.
$$
Odd skew determinants vanish. The Pfaffian is the signed sum of products over pairings, so a nonzero term requires a perfect matching on $U$. Thus $j\le\nu$.

For a matching with $\nu$ edges let $U$ be its endpoints. Arrange each matched pair in a consecutive block, put all blocks in a fixed order, then place any other vertices last. Flip each pair independently. With the endpoints indexed in their original block order, each matched entry above the diagonal is now a variable $\epsilon_i=\pm1$ and the cross-block entries do not change. In the Pfaffian the coefficient of $\prod_i\epsilon_i$ is one, from just that matching. Multiply by $\prod_i\epsilon_i$ and average over flips. Every other term vanishes. Consequently at least one order gives a nonzero Pfaffian, so the coefficient at $j=\nu$ is strictly positive.

By [Q373](https://matthew-eucaristo.github.io/math-problems/explore/q373.html) the monic polynomial $\overline A(G;x,-1)$ has only real roots. The powers above show that the zero at the origin has multiplicity $n-2\nu$ and the remaining roots come in opposite pairs $\pm r_j$, with $r_j>0$. Matching coefficients now gives
$$
 \overline A(G;w_1,w_2)=w_1^{n-2\nu}\prod_{j=1}^{\nu}(w_1^2+r_j^2w_2).
$$
Put blocks $\left(\begin{smallmatrix}0&r_j\\-r_j&0\end{smallmatrix}\right)$ on the chosen disjoint edges, with zeros elsewhere. This realizes the determinant, including the empty matching case.

For a rule up to isomorphism, take the lexicographically smallest adjacency string over all numberings. In that numbered graph take the lexicographically first maximum matching, assign the sorted $r_j$ to the edges in order and use positive entries from smaller to larger indices. Pull the matrix back to the original vertices. Any two minimizing numberings differ by a graph automorphism, so the resulting weighted oriented graphs are isomorphic. The matrix itself can depend on the numbering.

## 2. Four vertices rule out a symmetry-respecting matrix

Label the cycle edges $01,12,23,03$. As calculated in [the source, p. 23](https://arxiv.org/pdf/2612.29742v1#page=23), the average is
$$
 w_1^4+4w_1^2w_2+\tfrac43 w_2^2.
$$
Indeed the Pfaffian is $B_{01}B_{23}+B_{03}B_{12}$. Its square is four for eight orders and zero for the other sixteen.

All four edges are equivalent under automorphisms. If $|X_{uv}|$ is invariant, then the coefficient of $w_1^2w_2$ forces all four magnitudes to be one. The Pfaffian square is then either zero or four. It cannot be $4/3$. This obstruction still applies when symmetries may reverse signs, including changes of sign at individual vertices.

Allowing unequal magnitudes makes even full support possible on this example. Take $a=1+1/\sqrt3$, $b=1-1/\sqrt3$, $X_{01}=X_{23}=\sqrt a$, $X_{12}=\sqrt b$ and $X_{03}=-\sqrt b$. The two coefficients are $2(a+b)=4$ and $(a-b)^2=4/3$.

## 3. When all edges can be made nonzero

Suppose the $r_j$ are distinct. Start with the matching realization. Vary the positive entries on its edges, and treat the other edge weights as independent small parameters. At zero values of those parameters the $\nu$ nonleading coefficients are exactly the elementary symmetric functions of the squared matching entries. Their Jacobian in the matching entries is invertible. Indeed, an infinitesimal change $\delta_j$ of the squared entries that fixes all coefficients would give
$$
 \sum_j\delta_j\prod_{k\ne j}(t+r_k^2)=0.
$$
Evaluation at $-r_j^2$ forces each $\delta_j=0$, and squaring has nonzero derivative at each $r_j$. The implicit function theorem lets us keep all coefficients fixed while giving sufficiently small nonzero values to every other edge. There are no further coefficients by the matching bound. This argument leaves repeated positive roots aside.

## Reproduce

Run `python3 -IB verify.py`. It tests the signed Pfaffian coefficient on a maximum matching for every labelled graph on one through six vertices. It checks all 24 orders and all 16 unit signings of the four-cycle and verifies the unequal weights with rational arithmetic.

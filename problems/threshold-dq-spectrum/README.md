# A creation-word formula and cospectral mates for one in four threshold graphs

**Q346.** [Open Problem 15.1](https://arxiv.org/pdf/2610.22838v1#page=20) asks for the distance signless Laplacian spectrum of a threshold graph and whether it determines the graph. We give an explicit algebraic formula from the word. A formula in arithmetic operations and radicals alone is impossible in general, already on eight vertices. The determination part already has a negative answer in [Theorem 12.1 of the very same survey](https://arxiv.org/pdf/2610.22838v1#page=15). We include an independent proof and make its count explicit. **At least one quarter** of connected unlabelled threshold graphs of each order $n\ge5$ have a nonisomorphic threshold mate for this matrix.

## Read the spectrum from the creation word

Write $w_1=0$ for the first vertex. At each later step a zero adds an isolated vertex and a one adds a vertex adjacent to all earlier vertices. For $n\ge2$ connectivity means $w_n=1$. Every distance from vertex $i$ to an earlier vertex is $b_i=2-w_i$, since the last vertex is universal. Set
$$
 T_i=(i-1)b_i+\sum_{j>i}b_j,\qquad
 e_i=T_i-b_i-x,\qquad
 f_i=e_i+e_{i+1}+b_i-b_{i+1},
$$
using $b_{n+1}=e_{n+1}=0$. The spectrum, with multiplicity, consists of the ordered real roots of the following monic polynomial specified by the bits alone. Here $M$ runs over matchings of the path $1,\ldots,n$.
$$
 P_w(x)=(-1)^n\sum_M(-1)^{|M|}
 \prod_{\{i-1,i\}\in M} e_i^2\prod_{j\notin V(M)}f_j.
$$
For instance, take $w=00011$. The factors are $(x-11)(x-4)^3(x-3)$. For a single vertex the eigenvalue is zero.

To verify the formula, the distance signless Laplacian is $D^Q=\operatorname{diag}(T)+D$. Its shifted matrix $D^Q-xI$ has entries $b_{\max(i,j)}$ plus $e_i$ on the diagonal. In the quadratic form replace $s_i$ by $u_i-u_{i-1}$, with $u_0=0$. This determinant-one substitution gives
$$
\sum_{i=1}^n(b_i-b_{i+1})u_i^2+\sum_{i=1}^n e_i(u_i-u_{i-1})^2.
$$
The diagonal is $f_i$ and the neighboring entries are $-e_i$. Only the matching terms survive in the determinant. For computation start at $1,f_1$ and use $p_i=f_i p_{i-1}-e_i^2 p_{i-2}$ before applying the overall sign.

## Why a radical formula fails

The word $01010101$ gives $(x-9)(x-8)^2 F(x)$ with
$$
F=x^5-55x^4+1139x^3-11261x^2+53580x-98676.
$$
Modulo 5 the reduction $x^5-x^3-x^2-1$ has no monic linear or quadratic divisor, hence is irreducible. Modulo 29 the reduction is
$$
(x^2+6x-8)(x^3-3x^2+5x-5)
$$
with neither factor having a root. Both reductions are square-free. By the standard Frobenius cycle-type theorem for polynomial factorization modulo primes, the Galois group contains a 5-cycle and a permutation of type $(2,3)$. Cubing the latter gives a transposition. Conjugating by powers of the 5-cycle yields transpositions on a connected graph on five points, and these generate $S_5$. This group is not solvable. Thus the exact algebraic specification above cannot in general be replaced by a radical expression for all individual eigenvalues.

## Two different starts with the same spectrum

Choose any suffix of length $n-4$ ending in 1. Compare the prefixes $0001$ and $0110$. On the first four vertices these are a three-leaf star and a triangle plus an isolated vertex. This uses the generalized signless Laplacian pair in [Wang and Huang, Theorem 17](https://arxiv.org/pdf/2507.16730v1#page=10).

Let $Q$ denote the ordinary signless Laplacian. On the first four coordinates use the orthogonal reflection $R=J_4/2-I_4$ and on all other coordinates use the identity. It fixes the all-ones vector. In the sum
$$
 Q=\sum_{ij\in E}(e_i+e_j)(e_i+e_j)^t
$$
the $e_i$ here denote coordinate vectors. The reflection sends each initial edge vector to the vector of the complementary pair. Thus it sends the three spokes to the three triangle edges. A later vertex joins either all four original vertices or none. Its contribution involving these four vertices has a scalar first block and a constant cross column, both unchanged by the reflection. Edges entirely in the suffix are unchanged too.

For a connected graph of diameter at most two,
$$
 D^Q=2(n-2)I+2J-Q.
$$
The same reflection therefore conjugates the two distance signless Laplacians. At order five, the degrees in the two graphs are $2,2,2,4,4$ and $1,3,3,3,4$.

To see the counting assertion for every $n$, distinct creation words with first bit fixed give distinct unlabelled threshold graphs. One can recover the last bit from the presence of an isolated or a universal vertex, remove any such vertex (they are twins), and repeat until only one vertex remains. There are $2^{n-2}$ connected words, of which $2\cdot2^{n-5}$ have one of the prescribed prefixes.

Run [verify.py](verify.py) for the independent characteristic-polynomial checks, small prime calculations, and direct comparison of the paired matrices. The proof uses the ordinary signless Laplacian only to transport a symmetry. The spectrum being compared throughout is that of $D^Q$.

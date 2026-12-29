# One repeated degree can hide the order around a cycle

Record the degrees in the host graph as you go around a simple cycle. Regard rotations and reversals as equivalent. Suppose one degree occurs twice and all other entries occur once. Can the weighted spectra of the complete truncation recover the number of cycles with that pattern?

**Answer to [Meng, Bian and Lin, Section 8](https://arxiv.org/pdf/2612.41696v1#page=29).** The spacing matters. If the two equal entries have cyclic distance one or two, recovery always works. For every pair of arc lengths both at least three, there is a pattern with those lengths that fails recovery, even for connected hosts. This classifies which spacings guarantee recovery for all assignments of the degrees. It leaves room for particular recoverable assignments at larger spacings.

## The observations available

At each vertex of a simple graph replace its incident edges by separate positions in a clique, joining the two positions of each old edge by an external edge. An internal step stays in a clique. Each position keeps the original vertex degree. Weight all edges between degrees $b,c$ by the same variable $x_{bc}=x_{cb}$, including internal edges when $b=c$.

The spectra at all positive weights determine every polynomial $W_j=\operatorname{tr}(A^j)$ of the weighted adjacency matrix of the truncation. The coefficient of a monomial counts rooted closed walks of that weight. For a cyclic list $\pi=(d_1,\ldots,d_k)$ put
$$M_\pi=\prod_{i=1}^k x_{d_i d_i}x_{d_i d_{i+1}},\qquad
D_\pi=\frac{[M_\pi]W_{2k}}{4k}.$$
Each desired cycle contributes one to $D_\pi$ by alternating external and internal steps, with both directions and all $2k$ roots. We must control any other walks with the same weight.

The paper's [Theorems 1 and 4](https://arxiv.org/pdf/2612.41696v1#page=4) already give recovery for $k\le5$ and for arbitrary cycles with distinct degrees. Take $k\ge6$ and all degrees at least two since otherwise the count is zero. Write $a$ for the repeated degree.

## Adjacent copies of the same degree

Collapse the two adjacent entries $a,a$ to one $a$, giving a list $\sigma$ of length $k-1$. All off-diagonal factors in $M_\pi$ are distinct. They trace the cycle on these distinct labels in one of its two directions, since the only way to leave each label is along its unused incident factor. At every other degree exactly one diagonal step must link the incoming and outgoing external edges. It must be internal since every position has only one external edge.

At degree $a$ there are three diagonal steps. The first and last must be internal. If the middle one is external we get the desired cycle on $k$ distinct vertices. Otherwise we have a cycle of pattern $\sigma$ and a three-step walk within a single clique between distinct fixed positions. There are
$$g_a=((J-I)^3)_{12}=a^2-3a+3$$
such walks, with $J$ the $a$ by $a$ all-ones matrix. Each extension still has both directions and $2k$ different roots, as any specified off-diagonal factor occurs just once. Hence
$$c_k(G;\pi)=D_\pi-g_a c_{k-1}(G;\sigma).$$
The last count is known by Theorem 4.

## One entry between them

Write the pattern as $a,b,a,c_1,\ldots,c_{k-3}$. The two $ab$ crossings give the only access to label $b$. Its single diagonal step must occur between those crossings, and must be internal. Thus the two crossings use different positions in the same $b$-clique. They lead to **different original vertices** of degree $a$ by simplicity.

All remaining off-diagonal factors are singletons forming one chain from $a$ back to $a$. The chain must be followed in order, with one internal step at each $c_i$. Each visit to $a$ needs at least one internal step to change external edges. There are just two steps available in total there. This leaves only simple cycles of the specified pattern, so $c_k(G;\pi)=D_\pi$.

## Two long arcs

Take lengths $d,e\ge3$ and $k=d+e$. Use three hubs numbered modulo three. For each $i$ put a path of length $d$ from $i$ to $i+1$, with new interior vertices of degrees
$$B=(b_1,\ldots,b_{d-1}).$$
Use new vertices again to put a path of length $e$ from each $i$ to $i+1$ in $G$ and to $i-1$ in $H$, with interior degrees
$$C=(c_1,\ldots,c_{e-1}).$$
Choose all entries of $B,C$ pairwise distinct, at least two and different from four. Attach the necessary number of pendant leaves at each interior vertex. The hubs have degree four and all graphs are connected and simple. Path directions here specify only the order of the decorations.

Consider the pattern $(4,B,4,C)$. Because each list contains at least two distinct labels, an orientation reading $B$ and then $C$ forces both stated path directions. In $G$ the net change of hub is $+2$ modulo three and there are no such cycles. In $H$ it is zero and there are three, one for each starting hub. A leaf cannot lie on a cycle. For $k=6$ take $B=(2,3)$ and $C=(5,6)$.

### Why every weighted spectrum agrees

Fix weights and put $s=x_{44}$. Let $U$ have the three indicator columns of the hub cliques in the truncation. The block matrix
$$\begin{pmatrix}
L & sU\\
U^\top & I_3
\end{pmatrix},
\qquad L=\lambda I-A+sUU^\top,$$
has determinant $\det(\lambda I-A)$ by eliminating the lower identity block.

Adding $sUU^\top$ cancels the off-diagonal entries within each hub clique. Thus $L$ splits into six independent blocks, one per decorated path including its two terminal hub positions. There are three blocks of each type in either graph. Work over rational functions of $\lambda$ so these blocks are invertible.

Eliminating $L$ now gives
$$\det L\ \det(I_3-sU^\top L^{-1}U).$$
A path contributes a fixed symmetric two-by-two matrix on its two hub indices, obtained by restricting its inverse block to the terminal positions. Reversing a path exchanges the two diagonal contributions and preserves the off-diagonal entry. Every hub receives one start and one end of each type, and every unordered hub pair receives one path of each type. Both factors are unchanged. This proves equality as characteristic polynomials for every choice of weights.

## Checks

Run `python3 -IB verify.py` for [cycle enumeration and determinant comparisons](verify.py) on the two families. Run `python3 -IB independent.py` to [extract the walk coefficients directly](independent.py) in the two small-spacing cases. Finite determinant evaluations serve as tests. The block identity proves the universal quantifier.

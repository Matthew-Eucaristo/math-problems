# Eight vertices break the Dilworth bound, and one extra dimension repairs it

**Q344.** [Mandal and Manna, Conjecture 5.5](https://arxiv.org/pdf/2610.08599v1#page=11) is false. For connected $\mathcal C$-graphs the proposed upper bound $\nabla(G)$ on a nonlocal distance signless Laplacian multiplicity can be replaced by **$\nabla(G)+1$**, and the additive constant is best possible. This also addresses the restatement as [Conjecture 10.10](https://arxiv.org/pdf/2611.06981v1#page=21), counted here only once.

**Q345.** The proof gives a closed matching sum for the quotient determinant requested in [Manna, Mandal and Tura, Problem 14.6](https://arxiv.org/pdf/2611.06981v1#page=23). Other questions there, such as the sharp second eigenvalue, are separate.

## A counterexample that fits on one page

Use the source notation $D^Q=\operatorname{diag}(T)+D$, where $D$ is the matrix of distances and $T$ lists its row sums (transmissions). Take $G=\mathcal C(1,1,1,1,1,1,1,1)$. In ordinary graph notation, for $i<j$ in $\{1,\ldots,8\}$ put in the edge $ij$ exactly when $j$ is even. Vertex 8 is universal, so every missing edge has distance two. The rows of $D^Q$ are

```text
10  1  2  1  2  1  2  1
 1 10  2  1  2  1  2  1
 2  2 11  1  2  1  2  1
 1  1  1  9  2  1  2  1
 2  2  2  2 12  1  2  1
 1  1  1  1  1  8  2  1
 2  2  2  2  2  2 13  1
 1  1  1  1  1  1  1  7
```

Direct multiplication gives eigenvalue 8 on each of the independent vectors
$$
 (-1,-1,1,1,0,0,0,0)^t,\qquad
 (2,2,-2,0,-1,1,-1,1)^t.
$$
The excluded set $\mathcal T^Q$ in the paper is empty because all prescribed blocks have size one. Even if one merges the two initial true twins, their difference gives 9, so 8 is still nonlocal. The graph has Dilworth number one. Indeed each new vertex is isolated or universal at birth, and any two vertices are comparable in the order $u\preceq v$ defined by $N(u)\subseteq N[v]$. This proves the violation $2>1$.

## The determinant

Take an even number $m\ge2$ of blocks of positive sizes $a_1,\ldots,a_m$. In the final graph odd blocks are cliques and even blocks are independent. Two distinct blocks are joined completely exactly when the later index is even. This is the [paper's block convention](https://arxiv.org/pdf/2610.08599v1#page=8). Write
$$
 b_i=\begin{cases}2&i\text{ odd},\\1&i\text{ even},\end{cases}
 \qquad c_i=3-b_i,\qquad b_{m+1}=0.
$$
Here $b_i$ is the distance to earlier blocks, with $b_1$ just a placeholder, and $c_i$ is the within-block distance. Thus
$$
 T_i=(a_i-1)c_i+b_i\sum_{j<i}a_j+\sum_{j>i}a_j b_j.
$$
On the zero-sum space inside block $i$ the eigenvalue is $T_i-c_i$, with $a_i-1$ local dimensions. On block constants the quotient $Q$ has diagonal $T_i+(a_i-1)c_i$ and off-diagonal $a_j b_{\max(i,j)}$. The quotient is similar to a real symmetric matrix.

Put
$$
 h_i=T_i-c_i+(c_i-b_i)a_i,\qquad e_i=(h_i-x)/a_i,
 \qquad e_{m+1}=0,\qquad
 f_i=e_i+e_{i+1}+b_i-b_{i+1}.
$$
On the path with vertices $1,\ldots,m$, let $M$ run over matchings, including the empty one. Then
$$
\det(xI-Q)=(-1)^m\left(\prod_i a_i\right)
\sum_M (-1)^{|M|}
    \prod_{\{i-1,i\}\in M} e_i^2
    \prod_{j\notin V(M)} f_j .
$$
There are no denominators involving $x$, so this also works at repeated eigenvalues.

To see the formula, scale column $j$ of $Q-xI$ by $1/a_j$. The resulting symmetric matrix has entries $b_{\max(i,j)}$ plus the diagonal correction $e_i$. Replace its quadratic-form variables $s_i$ by $u_i-u_{i-1}$, with $u_0=0$. This unit triangular change turns the form into
$$
 \sum_{i=1}^m (b_i-b_{i+1})u_i^2+\sum_{i=1}^m e_i(u_i-u_{i-1})^2.
$$
The tridiagonal matrix has diagonal $f_i$ and neighboring entry $-e_i$ between $i-1$ and $i$. Its determinant expansion uses only fixed points and disjoint adjacent transpositions, giving the sum.

## The sharp additive correction

Let $L$ count indices $i\ge3$ with $a_i>1$. Then $\nabla(G)=1+L$. The first two blocks form a chain. A later singleton is comparable to all previous vertices. A later block of size at least two has one twin class and each of its vertices is incomparable to every earlier vertex:

* At an odd step the new vertex has a new clique neighbor the old vertex misses. The old vertex has a neighbor in the connected earlier graph that the new one misses.
* At an even step the old vertex sees a second new vertex the first new vertex misses. The new vertex sees a vertex from another component of the disconnected prefix that the old vertex misses.

Later additions treat each existing pair identically. Hence taking one vertex from each large later block and one from the first two gives an antichain of size $1+L$. Covering each large block by its own chain gives the matching upper bound.

For fixed $x$, cut the tridiagonal path at every $i\ge2$ where $h_i=x$. Each remaining piece has nullity at most one, since its first coordinate determines the rest by the successive row equations. At most $L$ cuts come from large later blocks. To count the others let $E$ be the total size of the even blocks, $C=2n-2-E$, and let $E_{<i}, O_{<i}$ be earlier even and odd totals. Substitution gives
$$
 h_i=\begin{cases}
 C+E_{<i}-2a_i & i\text{ odd},\\
 C-O_{<i}+2a_i-2 & i\text{ even}.
 \end{cases}
$$
Among singleton blocks at $i\ge3$ the odd values strictly increase and are at least $C-1$. The even values strictly decrease and are at most $C-2$. Thus they cause at most one cut altogether.

Only the possible cut at $i=2$ needs care. If present then
$f_1=e_1+1=2(1-a_2)/a_1$.

* If $a_2>1$, the isolated first coordinate is nonsingular, cancelling the extra piece in the count.
* If $a_2=1$, then $x=C-a_1$. No later even singleton can attain this. The only possible singleton collision is $a_1=a_2=a_3=1$ at $i=3$. In that case the second coordinate is isolated with $f_2=b_2-b_3=-1$, again removing one piece from the nullity count.

Consequently the quotient nullity is at most $L+2=\nabla(G)+1$. Scaling and changing coordinates preserved nullity. For $x\notin\mathcal T^Q$ the local spaces add nothing, so this bounds the full multiplicity. The eight-vertex example makes the extra one necessary.

## If odd lengths are allowed too

The source uses even length in its quotient theorem. The result also extends to the full recursion, with $b_i=1$ if $i$ has the parity of $m$, and $b_i=2$ otherwise. Thus at odd length the independent blocks joined to their predecessors have odd indices, and the isolated clique blocks have even indices. The determinant proof is unchanged. For $m=1$ the only connected case is a single vertex, immediate by inspection.

At odd $m\ge3$ the first two blocks are isolates and a clique, still a chain. The same width proof works with odd and even exchanged for the subsequent blocks. In the formulas for $h_i$ use $E$ for the total size of the joined independent blocks and $O$ for that of the isolated clique blocks, with $C=2n-2-E$ as before. A singleton cut at $i\ge3$ has value $C-O_{<i}\le C-1$ on the joined side, strictly decreasing, or $C+E_{<i}-2\ge C$ on the clique side, strictly increasing. A cut at $i=2$ now gives $f_1=2(a_2-1)/a_1$. If $a_2=1$ the cut value $C+a_1-2$ cannot recur at any later singleton clique. A later joined singleton can match it only at $i=3$ with $a_1=a_2=a_3=1$, isolating the nonsingular coordinate $f_2=1$. This gives the same bound.

## Replay

[verify.py](verify.py) constructs graphs by the original complement recursion and checks the two vectors directly. On all 1,013 compositions of length at least two through order ten it compares the full characteristic determinant with the path formula at enough integer arguments to identify the polynomial. It computes the width independently by antichains and checks the multiplicity bound at every possible path cut.

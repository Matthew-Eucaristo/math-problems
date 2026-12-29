# Three independent cycles and three distance eigenvalues

**Q372 · [Hayat and Khan, Problem 5.1](https://arxiv.org/pdf/2612.32925v1#page=14).** Which connected simple graphs with $n$ vertices and $n+2$ edges have exactly three distinct eigenvalues of the matrix of shortest-path distances?

**Proposed answer.** Just $K_{2,4}$. Join each of two vertices to each of four others. The six vertices give eight edges. On vectors summing to zero separately on the two parts the distance matrix acts by $-2$. On vectors constant on each part its matrix is
$$
 \begin{pmatrix}2&4\\2&6\end{pmatrix},
$$
giving the other eigenvalues $4\pm2\sqrt3$.

The difficulty is excluding graphs of **arbitrary** size. Replacing an edge by a long chain preserves the number of independent cycles. We first prove that no chain can contain six consecutive internal vertices of degree two. The remaining calculation is finite and uses exact integers. The proof is computer-assisted.

## 1. A bound on chains

Let $D$ be the distance matrix of any connected graph with three distinct distance eigenvalues $\rho>\mu>\nu$. Set $s=\mu+\nu$ and $p=\mu\nu$. We use [Lemmas 2.1 and 2.2](https://arxiv.org/pdf/2612.32925v1#page=3) of the source. There is a positive vector $\alpha$ with
$$
 Q=D^2-sD+pI=\alpha\alpha^\top,\qquad \mu\ge1-\sqrt3,\qquad \nu\le-2.
$$
The first assertion follows by evaluating the quadratic on the three eigenspaces, since $\rho$ is simple by Perron–Frobenius. Interlacing on a shortest path of two edges gives the inequalities.

Suppose there is a path $x_0,\ldots,x_7$ of eight **distinct** vertices with $x_1,\ldots,x_6$ of degree two. Let $L$ be seven plus the length of a shortest route from $x_0$ to $x_7$ avoiding the six internal vertices, or infinity if none exists. Thus $L\ge8$. Within the path the distance at separation $a$ is $\min(a,L-a)$. For $1\le i\le6$ put
$$
 g_i=e_{x_{i-1}}-2e_{x_i}+e_{x_{i+1}},\quad h_i=Dg_i,\quad b_i=\alpha^\top g_i.
$$

Here $h_i(y)$ is a second difference of the distances to $y$. It equals two at $x_i$. It is nonpositive everywhere else, since at least one neighbor is one step closer to $y$ and the other is at most one step farther. We need two observations.

* At a path vertex $x_j$ with $1\le |j-i|\le3$, $h_i(x_j)=0$. At separation four, when the three terms are defined, it is $-c$ where $c=2,1,0$ for $L=8,9,\ge10$ respectively.
* For fixed $y$, the negative entries of $(h_i(y))_{i=1}^6$ are confined to one index or two consecutive indices. If $y$ is off the path, the distances to it are the minimum of two affine functions of the path index, with slopes $+1$ and $-1$, since a route must exit at an end. The downward bend occurs at one integer or between consecutive integers. If $y=x_j$, use $\min(|i-j|,L-|i-j|)$. A downward bend can occur only around separation $L/2$ and only on one side of $j$, since the path has length seven and $L\ge8$.

**Each $b_i$ is nonzero.** From $x_i$ choose a direction in the path with at least three steps remaining. Call the next three vertices $z_1,z_2,z_3$. For every $y$ with $h_i(y)<0$ we have $D(z_1,y)\le D(x_i,y)$, since the other neighbor can save at most one step. Thus a shortest path from $z_1$ to $y$ cannot go via $x_i$. It goes through $z_2,z_3$ because $z_1,z_2$ have degree two and neither can be $y$. Hence $D(z_3,y)-D(z_2,y)=-1$. At $y=x_i$ the difference is one. At both $z_2,z_3$ the vectors $g_i,h_i$ vanish. Subtracting those coordinates of $Qg_i$ gives
$$
 b_i(\alpha_{z_3}-\alpha_{z_2})=2+\sum_{h_i(y)<0}|h_i(y)|>0 .
$$

**Two separations now contradict each other.** For $j-i=2$ or $3$ the two observations give $h_i^\top h_j=0$. The positive entries do not meet a nonzero entry of the other vector. The negative supports do not intersect. At separation two, $g_i^\top g_j=1$ and $g_i^\top h_j=0$. At separation three the corresponding values are $0$ and $-c$. Expand $g_i^\top Qg_j$ to obtain
$$
 b_i b_{i+2}=p\quad (1\le i\le4),\qquad b_i b_{i+3}=cs\quad(1\le i\le3).
$$
All products are nonzero, so $c\ge1$. The first set gives $b_1=b_5$ and $b_2=b_6$. The second gives $b_4=b_2$ and $b_3=b_1$. Hence $p=b_1^2=b_2^2>0$ and $p=|cs|\ge|s|$. But $p>0$ implies $-1<\mu<0$ and $\nu<0$, giving $p<|\nu|<|s|$. This proves the chain bound.

## 2. Nineteen small multigraphs

By the paper's [Corollary 3.3 and Lemma 3.4](https://arxiv.org/pdf/2612.32925v1#page=6) there is at most one leaf, and if present it is attached to a vertex of degree at least three. The star is excluded by the edge count. [Lemma 3.6](https://arxiv.org/pdf/2612.32925v1#page=8) excludes a cycle attached at just one vertex.

Write $l\in\{0,1\}$ for the number of leaves. Call vertices of degree at least three branch vertices and let $k$ count them. The sum of $\deg v-2$ is four, so $k\le4+l$. Replace every chain of degree-two vertices by a single edge. A loop would be an attached cycle, so all the chain endpoints are distinct within each chain. Parallel edges are allowed. The leaf edge needs no subdivision. Set it aside and, when present, name its support vertex zero. We have a connected loopless multigraph on $2\le k\le4+l$ branch vertices with $k+2$ edges, and all degrees at least three after the leaf is restored.

The bound in Section 1 gives lengths one through six for each of these edges. Equal-endpoint pairs get unordered lists of lengths with at most one unit length, since the final graph is simple. A group of $f$ parallel edges thus has
$$
 \binom{f+4}{f}+\binom{f+3}{f-1}
$$
choices, according as length one is absent or present. There are at most $5+1+7\cdot5=41$ vertices. With $r\ge2$ independent cycles in place of three the same reasoning gives at most $2r-1$ branch vertices, $3r-2$ nonleaf edges after suppression and $17r-10$ vertices in total.

## 3. Finite test

The number of distinct eigenvalues of a real symmetric matrix is the degree of its minimal polynomial. It equals three exactly when $I,D,D^2$ are linearly independent but $D^3$ is in their span.

| Leaf | Branch vertices | Multigraphs | Length assignments | Up to symmetry | Passed |
|---:|---:|---:|---:|---:|---:|
| 0 | 2 | 1 | 105 | 105 | 1 |
| 0 | 3 | 1 | 2,400 | 1,260 | 0 |
| 0 | 4 | 2 | 61,056 | 6,861 | 0 |
| 1 | 2 | 1 | 105 | 105 | 0 |
| 1 | 3 | 4 | 7,600 | 5,710 | 0 |
| 1 | 4 | 6 | 121,776 | 70,416 | 0 |
| 1 | 5 | 4 | 608,256 | 246,456 | 0 |

The survivor has four parallel paths of length two between two vertices and no leaf. This is exactly $K_{2,4}$. The complete graph $K_4$ occurs in the enumeration but has just two distinct eigenvalues.

### Reproduce from this directory

```sh
python3 -IB verify.py
c++ -std=c++17 -O3 exhaust.cpp -o /tmp/tri-check
/tmp/tri-check
```

The Python checker enumerates nonnegative multiplicities summing to $k+2$ on the vertex pairs. It keeps a maximal tuple over permutations, fixing the support if present. It identifies length assignments related by an automorphism of the multigraph fixing that support. For the 330,913 representatives it computes distances by breadth-first search and tests rank by exact row elimination on the four flattened matrices.

The C++ checker generates nondecreasing lists of $k+2$ vertex pairs. It retains a least list up to renaming and tests all 801,298 length assignments without reducing by the remaining automorphisms. To test $D^3=aD^2+bD+cI$, eliminate $b,c$ using one edge and one diagonal entry. The resulting equations $y=ax$ must have at least one $x\ne0$ for the first three matrices to be independent, and must all agree by cross multiplication. Entries of $D^2,D^3$ are at most $41\cdot40^2$ and $41^2\cdot40^3$ respectively. Even allowing a factor of 41 on each bound after elimination, the products fit in signed 64-bit integers. Neither checker uses numerical approximations to eigenvalues.

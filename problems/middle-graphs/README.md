# Middle graphs of stars, paths and cycles

[Xu, Lau and Zhang, Problem 6.4](https://arxiv.org/pdf/2610.14486v1#page=13), asks for the local antimagic chromatic number of a middle graph. Keep the original vertices of a graph, add a vertex for each edge and join each added vertex to its two original endpoints. Join two added vertices whenever their edges share an endpoint. Call the added vertices hubs.

A local antimagic labelling uses $1,\ldots,E$ exactly once on the $E$ edges. Adjacent vertices must have different sums of incident labels. Write $\chi_{\mathrm{la}}$ for the smallest possible number of distinct sums.

**Partial result.** The following table uses $m$ for the number of edges of the original path.

| Original graph | Number of sums in its middle graph |
|---|---:|
| Star with $d\ge2$ leaves | $2d$ |
| One edge | 3 |
| Path with $2\le m\le7$ | 4 |
| Path with $m\ge8$ | 4 or 5 |
| Even cycle | 3 |
| Odd cycle | 4 |

The even-cycle result is [the paper's Corollary 4.2](https://arxiv.org/pdf/2610.14486v1#page=7). The odd-cycle result follows from the base-order case of [the odd hub calculation](https://matthew-eucaristo.github.io/math-problems/explore/q407.html), since the middle graph of a cycle has one connector between each successive pair of hubs. The result for one edge follows by labelling a two-edge path.

## A star forces twice its number of leaves

Write $K=d(d+1)/2$. The middle graph consists of a clique of $d$ hubs and the original center, with a leaf on each hub. There are $E=K+d$ edges. All leaf sums are distinct and at most $E$. Each hub has degree $d+1$, so its sum is at least $(d+1)(d+2)/2=E+1$. The hubs form a clique. This forces at least $2d$ sums.

Give the center-to-hub edges labels $1,\ldots,d$ in hub order. Give the leaf edges $K,K+1,\ldots,K+d-1$ in the same order. The center has sum $K$, which can coincide with a leaf because those vertices are nonadjacent. Assign the remaining labels in increasing order to the hub pairs in lexicographic order. For two hubs $i<j$, their mutual edge is common, and each edge from $j$ to a third hub has larger label than the corresponding edge from $i$. Both the center and leaf contributions also increase. Thus the hub sums increase strictly. This attains $2d$.

## Why a path needs at least four

The $m\ge2$ hubs form a path. Each consecutive pair lies in a triangle with an original vertex, and both ends have an additional leaf. There are $E=3m-1$ edges.

Assume there are only three weights. The two leaves have different weights at most $E$. The sum of the hub weights is at least
$$\binom{E+1}{2}+\binom m2=5m^2-2m,$$
since every edge is counted and the $m-1$ hub-to-hub edges count twice.

The third weight must exceed $2E-1$. Indeed, this weight can occur at most $\lceil m/2\rceil$ times on the path of hubs, so otherwise the total would be at most
$$\lceil m/2\rceil(2E-1)+\lfloor m/2\rfloor E<5m^2-2m.$$
For even $m$ the gap is $m^2/2$, and for odd $m$ it is $(m-1)(m-2)/2$.

No original vertex can have that large weight, since each has degree at most two. Each triangle must use all three weights. Thus on the path of hubs the third weight alternates with one of the two low weights. If $k$ hubs are low, then $k=\lfloor m/2\rfloor$ or $\lceil m/2\rceil$. Their incident edges include all $m-1$ edges of the hub path and $2k$ further edges. It follows that
$$kE\ge\binom{m+2k}{2}.$$
This fails already at $k=\lfloor m/2\rfloor$, with excess $2r^2-r$ for $m=2r$ and $2r^2$ for $m=2r+1$. Increasing $k$ by one increases the right side by $2(m+2k)+1>E$. This contradiction proves the lower bound.

## A path construction with at most five

Write $a_i,b_i$ for the labels joining hub $i$ to the original vertices on its left and right, respectively. Use the following alternating list of the $m$ largest labels.
$$z_1,z_2,\ldots,z_m=3m-1,\ 2m,\ 3m-2,\ 2m+1,\ldots$$
Take $z_i$ on the edge between hubs $i$ and $i+1$ for $1\le i<m$. Use
$$
a_1=2m-1,\quad a_i=m+i-2\ (2\le i\le m),\qquad
b_i=m-i\ (1\le i<m),\quad b_m=z_m.
$$
This is a bijection. All original vertices except the last have weight $2m-1$. The last has weight $z_m$. The first hub has weight $6m-3$, and each subsequent one has weight $2m-2+z_{i-1}+z_i$, alternating between $7m-3$ and $7m-4$. Adjacent weights therefore differ.

For example with four edges a better choice is
$$a=(11,3,2,4),\qquad b=(8,9,7,10),\qquad (z_1,z_2,z_3)=(1,6,5).$$
The original weights are $11,11,11,11,10$ and the hub weights $20,19,20,19$. Six explicit labellings in [the checker](verify.py) give four weights for all path lengths from two to seven. The general gap of one remains here.

## Checks

Run `python3 -IB verify.py` to reconstruct the middle graphs directly from the original edges for stars through 150 leaves and paths through 500 edges. Run `python3 -IB independent.py` for a [separate enumeration](independent.py) through three original edges and exact checks of the inequalities through 100,000. The small enumeration counts 403,440 labellings with the two descriptions of the two-edge case both included.

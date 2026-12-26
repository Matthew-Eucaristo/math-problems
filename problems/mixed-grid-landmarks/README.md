# A closed count for mixed landmarks on rectangular grids

[Question 8.3 of arXiv:2612.35538v1, p. 30](https://arxiv.org/pdf/2612.35538v1#page=30) asks about probabilistic dimensions of grids. This formula solves the **mixed** version for all rectangular grids. The vertex-only and edge-only counts are outside its scope.

Write $G=P_a\square P_b$ with $a,b\ge2$ and $n=ab$. Landmarks are drawn uniformly and independently with replacement. Each gives distances to all vertices and edges, an edge having the smaller of its endpoint distances. Stop when all these objects have distinct vectors.

## Geometric test

Put ones at the landmark positions in the rectangular array and zeros elsewhere. The set resolves precisely when it satisfies both conditions.

1. **Every side is hit.** The first and last rows and columns all contain a one.
2. **No diagonal separation.** There is no cut between consecutive rows together with a cut between consecutive columns leaving all ones in two opposite quadrants.

For example, the two corners on a diagonal of the square hit all four sides but fail the second condition. The other two corners remain indistinguishable.

### Why these conditions suffice

Comparing a boundary edge pointing inward with its inward endpoint forces a landmark on that side. A diagonal separation leaves the two opposite vertices at the intersection of the cuts, in the two empty quadrants, equidistant from every landmark.

Conversely assume both conditions. If two vertices have the same vector, reflections let us write them as $(i,j)$ and $(k,l)$ with $i\le k$ and $j\le l$. A landmark on the left side forces $k-i\le l-j$ because the vertical distance difference cannot exceed $l-j$. A bottom landmark gives the reverse bound. Distinct vertices therefore have $k-i=l-j>0$. A landmark $(x,y)$ equidistant from the pair must satisfy

$$x\le i\quad\Longleftrightarrow\quad y\ge l.$$

Indeed the horizontal difference reaches its full extreme precisely for $x\le i$, and only the opposite vertical extreme can cancel it. This is a forbidden diagonal separation.

Color the grid like a checkerboard. Distances from a fixed landmark have parity determined by the colors of landmark and destination. For each edge exactly one endpoint is closer. Both endpoints are chosen by some landmarks, because the two opposite sides are represented. This excludes equality between an edge and a vertex, whose color is fixed.

For two horizontal edges with equal vectors, the left endpoints must have the same color by using a left-side landmark. Thus at every landmark the nearer endpoints are either both left or both right. Distances to the left endpoints also agree, since both increase by one in the second case. The vertices are already resolved, so these left endpoints and consequently the edges coincide. Vertical edges work identically.

For a horizontal and a vertical edge, the choice of nearer endpoint depends respectively on the column cut through the first edge and the row cut through the second. Equal distances force the two nearer endpoints to have the same color at every landmark. Exactly two opposite quadrants have that color agreement. This again contradicts condition two.

## Counting by the occupied rows and columns

Delete empty rows and columns. The reduced array has $r,s\ge2$ rows and columns, each occupied. Diagonal separation is preserved in both directions because the original four sides are occupied. The deleted positions can be restored in $\binom{a-2}{r-2}\binom{b-2}{s-2}$ ways.

Let $A_{rs}(z)$ count binary arrays without empty lines by their number of ones. Inclusion–exclusion gives

$$A_{rs}(z)=\sum_{i=0}^r\sum_{j=0}^s(-1)^{r+s-i-j}\binom ri\binom sj(1+z)^{ij}.$$

Use $A=\sum_{r=1}^a\sum_{s=1}^b A_{rs}(z)u^rv^s$. A direct cut puts all ones in the upper-left and lower-right blocks. Every array has a unique decomposition into blocks admitting no direct cut. Indeed any two direct cuts are strictly ordered in both coordinates. Otherwise a row or column between them would be empty. Cutting at all of them gives the unique decomposition. Thus if $D$ counts nonempty directly indecomposable arrays, $A=D+D^2+\cdots$ in the required degrees, so $D=A/(1+A)$ there.

Reflection gives the same count for the other diagonal orientation. Both separation types cannot occur in a single array. A one in the top row must then be to the left of the direct cut and to the right of the reflected cut, while a one in the bottom row forces the reverse order. Hence the count avoiding either type is $2D-A$.

The number $R_k$ of mixed resolving $k$-subsets is therefore the finite expression

$$R_k=\sum_{r=2}^a\sum_{s=2}^b
\binom{a-2}{r-2}\binom{b-2}{s-2}
[u^rv^sz^k]\left(2\sum_{h=1}^{\min(a,b)}(-1)^{h-1}A^h-A\right).$$

The paper's Theorem 3.1 converts this to the requested expectation

$$\operatorname{pdim}_m(G)=\sum_{k=0}^{n-1}\frac{n}{n-k}\left(1-\frac{R_k}{\binom nk}\right).$$

There is no subset enumeration in this formula. If just one dimension is one and $n\ge2$, the path requires and is resolved by both endpoints, giving mean $3n/2$. A single vertex needs no draws.

## Checks

[Grid.lean](Grid.lean) verifies the one-dimensional distance arithmetic, vertex obstruction, parity and incompatibility of the two cut directions. The edge reduction and generating-function count are written proofs. [verify.py](verify.py) evaluates the count by its equivalent first-block recurrence and compares it to every subset's vertex and edge distance vectors on eight grids up through $4\times5$.

| Grid | Resolving subsets | Mean draws |
|---|---|---|
| 2 × 2 | 5 | 13/3 |
| 2 × 3 | 26 | 11/2 |
| 3 × 3 | 282 | 1819/280 |
| 4 × 4 | 49,508 | 8584/1001 |
| 4 × 5 | 855,250 | 56215021/5819814 |

```sh
lean -DwarningAsError=true Grid.lean
python3 verify.py
```

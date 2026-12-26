# Three stopping rules for rectangular grids

[Geneson, Lu and Worley, Question 8.3, p. 30](https://arxiv.org/pdf/2612.35538v1#page=30) asks for closed forms for the probabilistic dimensions of $P_a\square P_b$. Draw vertices independently and uniformly with replacement. A landmark reports its distance to each vertex and its smaller endpoint distance to each edge. Stop when the chosen objects have distinct vectors of reports.

**Answer proposed here.** The vertex and edge processes stop on exactly the same draw, for every draw sequence on a genuine rectangle. Their common profile and the mixed profile follow from one finite coefficient formula. On an $N\times N$ square the means divided by $N$ tend to $11/12$ for either single type and $25/12$ for mixed resolution.

For context, [Andersen, Grigorious and Miller, Theorem 3](https://arxiv.org/pdf/1409.4510v1#page=10) study locally resolved neighborhoods. [Huang, Theorem 3.4](https://arxiv.org/pdf/2609.35896v2#page=6) reduces vertex tests with specified opposite-side landmarks to diagonal pairs and studies **minimal** resolving sets. The stopping problem needs counts of **all** resolving sets. We extend the [earlier mixed count](../mixed-grid-landmarks/README.md) and give the argument for all three variants below.

## Which sets work?

Use integer coordinates $1\le x\le a$, $1\le y\le b$ with $a,b\ge2$. Cut the array after row $i$ and column $j$, both interior cuts between lines. A **diagonal separation** means that every landmark lies in a pair of opposite quadrants. Either of those quadrants may be empty.

* A set resolves the vertices if and only if it resolves the edges. Both require no diagonal separation and no confinement of the entire set to a single interior row or a single interior column.
* For mixed resolution require no diagonal separation and a landmark on every side.

For instance, mark both ends of the top row. For a vertex the difference of the two reports determines its column and their sum then determines its row. These marks resolve edges too. They miss the bottom side, so an upward edge there agrees with its upper endpoint at both marks.

### A common obstruction for vertices and edges

Suppose $x\le i$ exactly when $y>j$ for every landmark. The vertices $(i,j)$ and $(i+1,j+1)$ always give equal distances. Reflecting the array covers the other orientation. When all landmarks are in row $c$ strictly between the boundaries, use $(c-1,1)$ and $(c+1,1)$ instead. The column case follows by transposition. In each case the two vertices have a common neighbor. Joining each vertex to that neighbor gives two distinct edges with identical reports, by taking the minimum with the same third distance.

### Why this list suffices

Represent vertices by their positions and edges by their midpoints. The distance to an edge is the Manhattan distance to its midpoint minus $1/2$, since no integer coordinate lies strictly between consecutive integers. Thus a collision within one type gives two distinct centers $(u,v),(U,V)$ whose Manhattan distances agree at every landmark. After reflections and interchanging the axes assume $A=U-u\ge B=V-v\ge0$, with $A>0$.

Put $f(x)=|x-u|-|x-U|$ and $g(y)=|y-v|-|y-V|$. Each landmark satisfies $f(x)+g(y)=0$. Both functions are nondecreasing. The first is $2x-u-U$ clipped to $[-A,A]$, and the second has range in $[-B,B]$.

* If $A=B$, then $x\le u$ exactly when $f(x)=-A$, equivalently $g(y)=B$, or $y\ge V$. Cut after $\lfloor u\rfloor$ and $\lceil V\rceil-1$. Both cuts are internal.
* If $A>B$, then $-A<f(x)<A$, so $u<x<U$. If all first coordinates agree, we have an interior row. Otherwise $x<x'$ at two landmarks forces $f(x)<f(x')$, hence $g(y)>g(y')$ and $y>y'$. Cut after the smallest occupied row and after the largest column used in the other occupied rows. These are internal cuts and separate the set diagonally.

The empty set admits every cut. This completes the test for each single type.

For mixed resolution, missing a side makes a perpendicular boundary edge indistinguishable from its inner endpoint. Conversely, hitting all sides rules out confinement and ensures that each endpoint of every edge is the nearer endpoint for some landmark. On a checkerboard, distance parity tells whether a destination has the landmark's color. A vertex matching the edge at every landmark would therefore have to share both endpoint colors. This proves the mixed criterion.

## Counting the sets

Write $n=ab$. Let $R_k$ count successful $k$-subsets in the chosen variant. The required closed form is

$$\mathbb E M=\sum_{k=0}^{n-1}\frac{n}{n-k}\left(1-\frac{R_k}{\binom nk}\right).$$

Indeed the first $k$ distinct draws give a uniform subset, and if it fails, the mean wait to the next new vertex is $n/(n-k)$. Here are finite formulas for every coefficient.

In a set without a diagonal separation, some pair of opposite sides must both be hit. Otherwise an empty boundary row and empty boundary column can be cut off together, leaving all marks in one quadrant. Once an opposite pair is hit, a diagonal separation would have to use **both** occupied quadrants. Thus deleting empty rows and columns preserves the existence of such a cut in both directions. A cut with both quadrants occupied descends to internal cuts, and cuts of the compressed array lift through the gaps.

Let $C_{rs,k}$ count compressed $r\times s$ arrays with $k$ ones, no empty lines and no diagonal separation. Define

$$A=\sum_{r=1}^a\sum_{s=1}^b u^r v^s
\sum_{i=0}^r\sum_{j=0}^s(-1)^{r+s-i-j}\binom ri\binom sj(1+z)^{ij}.$$

Then

$$C_{rs,k}=[u^rv^sz^k]\left(2\sum_{h=1}^{\min(a,b)}(-1)^{h-1}A^h-A\right).$$

The inner sum for $A$ excludes empty lines by inclusion–exclusion. Call the upper-left and lower-right orientation direct. All direct cuts of an array counted by $A$ are strictly ordered in both coordinates. Two cuts with equal row split and unequal column splits would leave intervening columns empty. With increasing row splits and nonincreasing column splits the intervening rows would be empty. Cutting at every direct cut therefore gives a unique sequence of directly indecomposable blocks, and conversely any such sequence fits together. If $D$ counts the blocks then $A=D+D^2+\cdots$ in the retained degrees, so $D=A/(1+A)$. Both orientations cannot occur since a top-row mark would put the direct column split strictly to the right of the reflected split, and a bottom-row mark would force the reverse. Reflection preserves counts. Thus $2D-A$ counts arrays avoiding both orientations, giving the displayed coefficient.

For $r,s\ge2$ let $X_r=\binom{a-2}{r-2}$ and $Y_s=\binom{b-2}{s-2}$. Restoring rows and columns gives

$$R_k^{\mathrm{mixed}}=\sum_{r=2}^a\sum_{s=2}^b C_{rs,k}X_rY_s,$$

$$R_k^{\mathrm{vertex}}=R_k^{\mathrm{edge}}=
2\binom{a-2}{k-2}+2\binom{b-2}{k-2}
+\sum_{r=2}^a\sum_{s=2}^b C_{rs,k}
\left(X_r\binom bs+\binom ar Y_s-X_rY_s\right).$$

Out-of-range binomials vanish. The parentheses count the union of the two ways to hit an opposite pair. The extra terms count a single boundary row or column with both ends marked. In that case no diagonal cut can use both quadrants. Interior single lines fail the test.

For a path of order $n\ge3$, the two single-type means are $(2n-3)/(n-1)$ since each endpoint alone and every pair suffice, while mixed resolution needs both endpoints and has mean $3n/2$ (Propositions 4.2–4.3 of the source). At $n=2$ the three means in vertex, edge and mixed order are $1,0,3$. At $n=1$ all vanish.

## A large square

Fix $t>0$ and take $m=\lfloor tN\rfloor$ draws. The events that individual sides have been missed converge jointly to independent events of probability $e^{-t}$. Indeed any $h$ sides have union size $hN+O(1)$, so their joint miss probability tends to $e^{-ht}$. Confinement to any line has probability at most $2N^{1-m}$.

A diagonal separation with both quadrants occupied has vanishing probability too. By reflections take the two allowed quadrants to have sizes $ij$ and $(N-i)(N-j)$ with $i+j\le N$. The forbidden fraction is
$q=(i+j)/N-2ij/N^2\ge(i+j)/(2N)$.
Allowing any one of the draws to witness occupancy of the first quadrant bounds the probability for this cut by

$$m\frac{ij}{N^2}(1-q)^{m-1}
\le \frac{t}{N}ij\,e^{-t(i+j)/4}$$

for large $N$. The double series converges and there are at most four orientations. Once an opposite pair is hit, this covers every possible separation.

Thus the limiting survival probabilities at scale $N$ are $(2e^{-t}-e^{-2t})^2$ for either single type and $1-(1-e^{-t})^4$ for mixed. The limits pass to means. A block of $N$ draws succeeds even for mixed resolution with probability bounded below by a positive constant for all sufficiently large $N$, by the limit at $t=1$. Independent blocks give a uniform geometric tail. Integrating the two survival functions gives $11/12$ and $25/12$ respectively.

## Checks

| Grid | Vertex or edge sets | Mixed sets | Vertex or edge mean | Mixed mean |
|---|---:|---:|---:|---:|
| 2 × 2 | 9 | 5 | 3 | 13/3 |
| 3 × 3 | 394 | 282 | 1271/280 | 1819/280 |
| 4 × 5 | 1,010,260 | 855,250 | 4181927/684684 | 56215021/5819814 |

[verify.py](verify.py) builds the grid graph and runs breadth-first search independently of the geometry. For each pair of objects it records the set of distinguishing landmarks. Keeping inclusion-minimal sets gives the exact tests every successful set must hit. It compares them with the geometric tests for every $2\le a\le b\le9$ and compares all subset counts by size on eight rectangles and six paths. [Separation.lean](Separation.lean) checks the midpoint arithmetic, extremes, monotonicity and both offset cases at individual landmarks in doubled coordinates. The global argument, counts and limits are written proofs.

```sh
python3 -I -B verify.py
lean -DwarningAsError=true Separation.lean
```

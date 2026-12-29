# The distance spectrum recognizes the five by five rook graph

**Q371 · the two-coordinate case of [Hayat and Khan, Problems 7.1–7.3](https://arxiv.org/pdf/2612.41461v1#page=15).** Place a vertex on each square of a five by five board. Two different squares are adjacent if a rook can go from one to the other in one move. This is $H(2,5)$.

**Proposed result.** A connected graph with distance eigenvalues
$$
 40\quad\text{once},\qquad -5\quad\text{eight times},\qquad 0\quad\text{sixteen times}
$$
must be the five by five rook graph. We make **no assumption on the diameter, the degrees or the row sums**. At $q=4$ the analogous spectrum forces a strongly regular graph with parameters $(16,6,2,2)$. It does not distinguish the rook and Shrikhande graphs. In the notation of Problem 7.2 this gives $3\le d_{\min}(4)\le5$, using the authors' upper bound and the immediate one-coordinate case.

We give a finite proof using integer labels on the vertices. Instead of listing graphs, we list ways to satisfy two row equations and two total equations. This also recovers the equal row sums at $q=3$, a case already covered by [Suil O, Theorem 1.1(c)](https://arxiv.org/pdf/2611.00126v1#page=2). General dimensions and alphabets are left open by this calculation.

## 1. The labels

Let $q\in\{3,4,5\}$, $n=q^2$, $c=q$, $\rho=2q(q-1)$, and let $D$ be the distance matrix. The spectrum has one positive eigenvalue $\rho$ and all remaining eigenvalues in $\{0,-c\}$. Thus $D^2+cD$ is a positive rank-one integer matrix. As in [Proposition 2.3](https://arxiv.org/pdf/2612.41461v1#page=4), write it in the form
$$
 D^2+cD=a k k^\top,\qquad Dk=\rho k,\qquad
 a\sum_i k_i^2=\rho(\rho+c).
$$
Here $a$ is a positive squarefree integer and the labels $k_i$ are positive integers. Indeed the product of any two diagonal entries is a square, so all have the same squarefree part. The last equality takes the trace.

Write $S=\sum_i k_i$ and $\tau_i=\sum_j D_{ij}$. For any two vertices,
$$
 \sum_z (D_{iz}-D_{jz})^2=2cD_{ij}+a(k_i-k_j)^2 .
$$
For adjacent vertices the left side is at most $n$. In a connected graph with nonconstant labels this forces $a\le n-2c$. Put $g=\lfloor\sqrt{(n-2c)/a}\rfloor$. Along each edge the label changes by at most $g$, so the sorted labels have no gap larger than $g$.

For different vertices the following range is necessary.
$$
 \max\left(1,\left\lceil\frac{|k_i-k_j|}{g}\right\rceil\right)
 \le D_{ij}\le
 \min\left(\frac{2ak_i k_j}{\rho+c},\frac{\rho(k_i+k_j)}S\right).
$$
Use a shortest path for the lower bound. The matrix $akk^\top/(\rho+c)-D$ is positive semidefinite, by its action on the three eigenspaces. Cauchy–Schwarz on its entries gives the first upper bound. Summing $D_{ij}\le D_{iz}+D_{jz}$ against the weights $k_z$ gives the second.

## 2. A small list of necessary tests

The trace of $D^2$ equals that for the rook graph. Since the rook distances off the diagonal are one and two, we obtain
$$
 \sum_{i\ne j}(D_{ij}-1)(D_{ij}-2)=3\big(n\rho-\sum_i\tau_i\big).
$$
In particular, diameter at most two implies constant transmissions by equality in the Rayleigh bound for the all-ones vector. When searching for nonconstant labels some pair must therefore have distance at least three.

Run `python3 -IB verify.py`. The computation tests only **necessary** conditions. Passing the tests need not give a graph.

1. For each allowed $a$ divide $\rho(\rho+c)$ by $a$, skipping nonintegral results. Enumerate nonconstant sorted positive labels with the required sum of squares, consecutive gaps at most $g$ and $ak_i^2\ge n-1$. The last bound follows from the squared distances. Stop a prefix if its least possible total exceeds $(\rho+1)k_{\min}$, since $\rho k_{\min}\ge S-k_{\min}$. Stop also if filling the remaining slots at their maximum possible label would give too small a sum of squares.
2. Form the integer ranges above. Discard an empty range, a minimum weighted row sum exceeding $\rho k_i$, or a largest pair of labels unable to support distance three by the weighted triangle bound.
3. For each distinct label $x$, take one row of that type. Choose its distances to the other labels $k_j$ within their ranges. Keep possible row sums $t$ satisfying
$$
 \sum_j D_{ij}^2=ax^2,\qquad \sum_j k_jD_{ij}=\rho x.
$$
The diagonal is omitted. Starting with three zeros, each new distance $d$ adds $(d^2,k_jd,d)$. The code shifts the starting values by the lower bounds and stores all possible third coordinates as bits. This computes every possible sum without distinguishing histories that reach the same triple.
4. Choose a row sum for each vertex from its list. Keep the profile only if
$$
 \sum_i k_i\tau_i=\rho S,\qquad
 \sum_i \tau_i(\tau_i+c)=aS^2.
$$
These equations follow by summing $Dk=\rho k$ and all entries of $D^2+cD$. The program builds a set of reachable pairs of totals, starting at $(0,0)$.

| $q$ | After the pair ranges | After all row tests | After the two total equations |
|---:|---:|---:|---:|
| 3 | 1 | 0 | 0 |
| 4 | 7 | 1 | 1 |
| 5 | 248 | 28 | 1 |

The survivors at four and five have only two labels, 4 and 6. We can finish by counting the same edges at both ends.

## 3. Four symbols

Here $a=2$. There are twelve vertices labelled 4 and four labelled 6. Call the groups $L$ and $H$. In the table below $d^m$ means $m$ copies of distance $d$. Within a row omit the vertex itself. These are all options from the two row equations and the first distance upper bound, by listing nondecreasing distances separately for each group.

| Vertex | Distances to $L$ | Distances to $H$ |
|---|---|---|
| $L$ | $1^{10},2$ | $1,2^2,3$ |
| $H$ | $1,2^{10},3$ | $2,3^2$ |
| $H$ | $2^{12}$ | $2^2,4$ |

Every low vertex has one high neighbor. Each high vertex has at most one low neighbor. The number of edges between the groups would be 12 and at most 4, impossible.

## 4. Five symbols

Now $a=3$. There are fifteen low vertices and ten high ones. The same small row enumeration gives

| Vertex | Distances to $L$ | Distances to $H$ |
|---|---|---|
| $L$ | $1^{12},2^2$ | $1^4,2^6$ |
| $H$ | $1^6,2^9$ | $2^3,3^6$ |
| $H$ | $1,2^{13},3$ | $2^7,3^2$ |
| $H$ | $2^{15}$ | $2^8,4$ |
| $H$ | $2^{15}$ | $1,2^5,3^3$ |

The low vertices supply $15\cdot4=60$ cross edges. This is the most the ten high vertices can supply, so every high vertex uses the first high row. Its six neighbors are low, and it has exactly three high vertices at distance two.

Take a high vertex $v$. Each low neighbor of $v$ has three further high neighbors. All three must be at distance two from $v$. Thus every one of the six low neighbors has the **same** set of four high neighbors. Each of those four now has all six of its available neighbors. The high vertices must split into classes of four with identical neighborhoods. Ten is not divisible by four.

## 5. Identify the graph

We have proved constant transmissions. Their common value is $\rho$. The nonnegative sum in Section 2 is now zero, so every distance is at most two. The adjacency matrix $A=2J-2I-D$ has degree $2(q-1)$ and nonprincipal eigenvalues $q-2$ and $-2$. Applying the quadratic with these two roots on the orthogonal complement of the constant vector gives
$$
 A^2=(q-4)A+2(q-2)I+2J.
$$
This says that adjacent vertices have $q-2$ common neighbors and nonadjacent vertices have two. In particular the graph is distance-regular.

For clarity, the last identification at $q=5$ also has a short direct proof. Each neighborhood is a cubic graph on eight vertices. Nonadjacent vertices in it have at most one common neighbor inside, since the center is already a common neighbor. Pick a vertex $x$ in this cubic graph. Among its three neighbors there cannot be exactly two edges. The endpoints of that two-edge path would have two common neighbors. If there are no edges, six distinct second neighbors are needed, too many. If there is one edge, the remaining four vertices must each receive one edge from the three neighbors of $x$. They must then induce a four-cycle, also impossible. In both counts, sharing one of the remaining vertices would give two common neighbors to it and $x$.

Thus every neighborhood is two disjoint copies of $K_4$. Each edge lies in just one five-clique, and each vertex in two. There are ten such cliques. Make them the vertices of another graph, using each original vertex as an edge between its two cliques. This is a simple 5-regular graph on ten vertices. It has no triangle, since the three pairwise intersections of a triangle would form an original triangle using three different cliques, contrary to the local description. The five neighbors of any vertex form an independent set and each must be joined to all five remaining vertices. The graph is $K_{5,5}$, whose edges with intersection as adjacency are exactly the squares of the five by five rook graph.

## Reproduce the finite step

Run the following from this directory with assertions enabled. The C++17 replay chooses multiplicities of labels, then lists sorted distance profiles within each label group. It independently recovers all three columns of the table in Section 2. The Python checker also enumerates the rows in Sections 3 and 4 and checks the edge counts.

```sh
python3 -IB verify.py
c++ -std=c++17 -O3 replay.cpp -o /tmp/rook-replay
/tmp/rook-replay
```

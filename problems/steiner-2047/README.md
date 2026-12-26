# A recursively doubled Steiner system with 10 and 11 colors

**Proposed counterexample to [Gionfriddo and Voloshin, Problem 2, p. 10](https://arxiv.org/pdf/2612.30869v1#page=10).** A Steiner triple system has one triple through every pair of distinct points. A coloring here is admissible when every triple has exactly two colors. We construct one system on $2047=2^{11}-1$ points with feasible set exactly $\{10,11\}$. Its entire chain starts with the three-point triple. In particular, the second alternative of the paper's [Theorem 7](https://arxiv.org/pdf/2612.30869v1#page=9) holds. There are recursively doubled systems with arbitrarily long gap-free spectra.

## The two colorings

Take the 1,023 nonzero binary vectors of length ten as the old points. The third point through $x,y$ is $x+y$ over the binary field. This system is recursively doubled by increasing the dimension from two to ten. On passing to the next dimension the points with leading bit one are paired by translation by each nonzero old vector. These translations give a partition of the new complete graph into perfect matchings, also called a 1-factorization.

Color by the highest nonzero bit. Among three distinct nonzero vectors summing to zero the highest occupied bit occurs exactly twice. This gives ten old classes, largest first. Add a last layer of 1,024 points with the following sizes.

| Class | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Old $a_i$ | 512 | 256 | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
| Added $b_i$ | 510 | 250 | 142 | 62 | 60 | 0 | 0 | 0 | 0 | 0 |
| Together | 1022 | 506 | 270 | 126 | 92 | 16 | 8 | 4 | 2 | 1 |

Each old point $x$ must label one perfect matching on the new points. Every matching edge $yz$ gives the triple $\{x,y,z\}$. If $x$ has color $i$, an edge may connect color $i$ to a different color, or have both ends in a single different color. A monochromatic edge of color $i$ and an edge between two other colors would both fail.

A second coloring keeps the old colors and assigns one fresh color to **all** added points. Thus we need only construct the matchings for the first coloring.

## Five rows specify the construction

Let $c_{ij}$ be the number of edges from new class $i$ to new class $j$ assigned to factors labeled by old points of class $i$. Use the following matrix, with zero rows and columns beyond five.

| $i$ | 1 | 2 | 3 | 4 | 5 | Sum |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 126480 | 72420 | 31620 | 30600 | 261120 |
| 2 | 1020 | 0 | 32480 | 15500 | 15000 | 64000 |
| 3 | 0 | 3020 | 0 | 7476 | 7680 | 18176 |
| 4 | 0 | 0 | 1328 | 0 | 2640 | 3968 |
| 5 | 0 | 0 | 840 | 1080 | 0 | 1920 |

For instance, $126480+1020=510\cdot250$. There are enough matching slots in the first two classes to cover all pairs between those two new groups, in the indicated proportions. In general the table has

$$c_{ii}=0,\quad c_{ij}+c_{ji}=b_i b_j\ (i\ne j),\qquad
\sum_j c_{ij}=a_i b_i,\qquad 0\le c_{ij}\le a_i b_j.$$

Every entry and every $b_j$ is even. These facts suffice. The next two steps show how to recover individual matchings without a search for a Steiner system.

### Step 1. Group the vertices

Initially use one vertex of weight $b_j$ for each positive new class. Edges may be parallel and loops are allowed. We want degree $b_j$ at this vertex in **each** factor, counting a loop twice.

For row $i$, list the other columns in order, each column $j$ repeated $c_{ij}/2$ times. Deal this single list cyclically among the $a_i$ factors of that row, continuing from where the previous column ended. Each factor gets exactly $b_i/2$ items in all. For a given $j$ each factor gets at most $\lceil c_{ij}/(2a_i)\rceil\le b_j/2$ items. If it gets $t$ items of type $j$, put $2t$ edges to $j$ from $i$ in this factor and $(b_j-2t)/2$ loops at $j$. This gives the required degrees and allowed color patterns. Rows with $b_i=0$ have only loops, in the other classes.

Summing over factors, the multiplicity between distinct groups is exactly the product of their weights. At weight $b$ the total degree is $1023b$. The edges to other groups contribute $b(1024-b)$, so the number of loops is $\binom b2$.

### Step 2. Separate the points

At any stage use weights $s$ with the same three invariants. Between distinct vertices of weights $s,t$ there are $st$ edges, at weight $s$ there are $\binom s2$ loops, and in each factor the degree there is $s$.

Split a vertex of weight $s>1$ into weights $1$ and $s-1$. Choose one incident end per factor to move to the singleton. We need exactly $t$ choices directed to each other vertex of weight $t$, and $s-1$ choices from loops. These are feasible simultaneously.

Indeed, put the factors on the left of a bipartite graph and the targets on the right, including the loop target. Connect each factor to every target it can reach. Give each incident end fractional weight $1/s$. This fills each factor to one and every target to its required integer capacity, since loops contribute both ends. For any set of factors, the total capacity of its neighbors is therefore at least its size. Replacing targets by that many copies, Hall's marriage theorem gives the required integral assignment. At most one end is moved per factor, so two ends of the same loop cannot be selected.

Each chosen loop becomes an edge between the two split vertices. The remaining loop count is $\binom{s-1}2$, and the other multiplicities and factor degrees have exactly the required values. Both split vertices retain their group color. Repeating leaves a simple complete graph with every factor of degree one everywhere. This proves the construction.

## Why there are exactly two feasible counts

Here is a self-contained argument that every admissible coloring on the nonzero vectors of a binary space of dimension $d$ uses exactly $d$ colors. Color an edge $uv$ of the complete graph on **all** vectors by the color of $u+v$. Its triangles have exactly two colors.

In a complete graph without a rainbow triangle, at most two colors can each give a connected spanning graph. To see this, use induction from two vertices. If there were three such colors, delete a vertex $v$. By induction one of those colors, say red, becomes disconnected. Every red component has a red neighbor of $v$ by original connectivity. All edges between a fixed pair of components have one common nonred color, by following red paths on either side and forbidding rainbow triangles. Any nonred edge from $v$ into one of the two components has that same color, by using a red neighbor in the other. Two nonred edges from $v$ therefore have equal colors, whether their endpoints are in distinct components or in the same component. This precludes three spanning colors.

For $d\ge3$ at least three colors occur. A complete graph on six vertices colored with two colors has a monochromatic triangle, by considering three same-color edges at a vertex. Choose a color whose spanning graph is disconnected. Its vectors span a proper nonzero subspace $W$, since its edge components are the cosets of their span. As above, between two distinct cosets all edges have one color. In particular the original vector coloring is constant on each nonzero coset. A color used inside $W$ cannot occur on such a coset, since any internal edge of that color and a point in that coset would form a monochromatic triangle. The induced colorings on $W$ and the quotient are admissible, have disjoint palettes and use all the colors. Induction on dimension now gives $d$, with dimensions one and two immediate.

Thus restriction to the old 1,023 points always uses ten colors. At most one new color can occur because any two added points belong to a triple with an old point. Both counts are attained. Applying the source's product construction and interval theorem yields, at order $2^{11m}-1$, a recursively doubled system admitting every count from $10m$ through $11m$.

## Comparison with earlier work

[Gionfriddo, Guardo and Milazzo, Theorem 1, p. 3](https://arxiv.org/pdf/1106.1762v3#page=3) give the necessary equation $\sum_i(b_i^2+2a_i b_i)=1024^2$. The text below it reports no extensions in a search described there with $v=2^h-1$ and $h\le10$. Our old exponent is ten and the doubled exponent is eleven. If the reported bound refers to the old exponent and all factorizations, this example conflicts with that reading. We could not verify the precise range in the earlier cited work. The argument here gives a specific matching construction and an independent way to test every triple. We make no claim of minimal order or priority.

## Replay

[construct.py](construct.py) writes the label of each edge among the added vertices. [check_triples.py](check_triples.py) uses no allocation table or construction functions. It reconstructs the old binary triples, checks both colorings, checks every level of doubling, and marks each pair independently. The 698,027 triples account for all 2,094,081 unordered pairs exactly once. [verify.py](verify.py) runs both in a temporary directory. [Allocation.lean](Allocation.lean) checks finite arithmetic and the split counts. Hall's theorem and the global proof are written arguments.

```sh
python3 -I -B verify.py
lean -DwarningAsError=true Allocation.lean
# To keep the certificate, choose a path that does not exist yet.
python3 -I -B construct.py factors.bin
python3 -I -B check_triples.py factors.bin
```

The certificate has 1,047,552 bytes. Visit $1024\le y<z\le2047$ in increasing $z$, then increasing $y$. Each little-endian unsigned two-byte integer gives the old point $x$ in the triple $xyz$. SHA-256 is `5feddced6270398b9b8d0a39e63f99e917c0a7968ed51cc1be22fb138bd81387`.

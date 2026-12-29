# Graphs that need every vertex as a landmark

**Q358.** For [Allikvere, Problem 5.1](https://arxiv.org/pdf/2607.28813v1#page=7), the proposed construction gives a connected graph of order $n$ and vertex multiset dimension $n$ **for every $n\ge11$**. The proof uses finite certificates and a path construction for every $n\ge78$.

**Q359.** The paths give an infinite family in [Problem 5.2](https://arxiv.org/pdf/2607.28813v1#page=7) of unbounded diameter. In fact the possible diameters for nontrivial connected graphs with this property are exactly the integers at least three. Thus diameter three is unnecessary, even allowing finitely many exceptions. The construction does not classify all extremal graphs.

## What has to fail

A set $S$ of landmarks gives vertex $v$ the multiset of distances from $v$ to the elements of $S$. It is convenient to write down how many reports are zero, how many are one, and so on. The distance zero is included when $v\in S$. The vertices are resolved when all these lists differ. The minimum size of a resolving set is the multiset dimension, taken as infinity if resolution is impossible.

Here the full set must work, and **every proper subset must fail**. Testing just the removal of one vertex at a time would leave a gap because multiset resolution is not monotone. The key is to make many landmarks compulsory in small groups.

[Allikvere's Table 1](https://arxiv.org/pdf/2607.28813v1#page=4) gives eight examples at order 11. We use $G_2$ from that table, interchanging labels 7 and 10 in zero-based graph6 order. The paper reports that extending any of the eight by one vertex failed to give dimension 12. The direct 12-vertex certificate below was sought without that extension restriction.

## A small test that works inside a large graph

Take a block of size $w$ from [blocks.txt](blocks.txt), $w=11,12,13$. Its last vertex is private and the other $w-1$ are called ports. They are the vertices used for connections to adjacent blocks. To measure **internal** distances, temporarily add a helper adjacent to all ports and to nothing else. Measure only between the $w$ real vertices. The helper is never a landmark.

For these internal distances the following facts can be checked with at most 8,192 subsets per block.

| Size | Ports | Private degree | Landmark subsets tested | Subsets separating all ports |
|---:|---:|---:|---:|---:|
| 11 | 10 | 3 | 2,048 | 1 |
| 12 | 11 | 3 | 4,096 | 1 |
| 13 | 12 | 4 | 8,192 | 1 |

The one successful subset is always the full block, **including its private vertex**. To reproduce the test, for each subset sort the distances from each port to the subset, and count distinct sorted lists. The script also performs a separate exact integer calculation. Port degrees inside the original blocks are at least two. Internal distances are at most three.

**Forcing lemma.** Suppose these internal distances hold in a larger graph, and each outside vertex is equidistant from all the ports of this block. Then every resolving set contains the whole block. Indeed any outside landmark adds exactly the same multiset to each port. An internal collision therefore survives every choice of outside landmarks. With the full block selected, different internal lists stay different after adding the same outside multiset.

## How to join blocks

Take any connected base graph with at least two positions. Replace every position by one block and every base edge by all edges between the two sets of ports. A singleton position, when used, contributes just one port.

In a block, an excursion to the outside and back can only join two ports and costs at least two. Two steps are always possible through a port of a neighboring block. These are precisely the helper distances. Between different blocks the distance is
$$
 d_{\mathrm{base}}(i,j)+\delta_u+\delta_v,
$$
where $\delta$ is 1 for a private vertex and 0 for a port. A path must traverse at least as many base edges as the base distance, and a private endpoint needs one extra edge to reach the ports. Following a shortest base path attains equality. In particular the forcing lemma applies.

## A path for every order from 78 on

Let $k=\lfloor(n-1)/11\rfloor$. Start with a path of $k\ge7$ blocks of size 11. Distribute $n-11k$ extra vertices, starting at the right, putting at most two in each block by switching to the size-12 or size-13 block. The surplus is between 1 and 11. The first block stays size 11 and the last is larger. For instance, at $n=82$ the sizes from left to right are
$$
 11,\ 11,\ 11,\ 11,\ 12,\ 13,\ 13 .
$$

All vertices are compulsory. To see that the full set works, first distinguish the roles. A port has degree at least $2+10=12$ and a private vertex has degree 3 or 4. Ports in the same block are distinguished by the small test.

Number positions $0,\ldots,k-1$ and put $h_i=\max(i,k-1-i)$. For a vertex in position $i$ the greatest distance to any vertex is $h_i+1+\delta$. This is attained at a private vertex of a far end, and $h_i\ge3$ keeps internal distances below this maximum. Two distinct positions with the same greatest distance at the same role must therefore be mirror images. For such a pair $h=h_i\ge4$, and each has a unique far end.

Read the count **one step before the maximum**, at distance $h+\delta$. It consists of all ports of the far end, plus one private vertex for every position at base distance $h-1$. The second contribution is the same by reflection. The two ends have different port counts. This distinguishes the mirror positions.

The two end private vertices are $k+1$ steps apart, the diameter. This proves both the infinite-family and unbounded-diameter assertions.

## Closing the small orders

* **11 through 26.** Use $G_2$ at 11 and the graphs in [examples.txt](examples.txt) thereafter. Each line gives the order followed by the edges, with letters starting at $a$. For these graphs we compute shortest paths from the actual edges and test all $2^n$ landmark sets. Diameter three means the counts at 0, 1 and 3 suffice, since the total is the same for every vertex. The unique success is the full set.
* **27 through 77.** Each of the 51 rows of [templates.txt](templates.txt) gives an order, the list of sizes and the connections between groups. First assign letters to the port sets in order, with a singleton for each 1. Then assign the next letters to the private vertices of the nonsingleton blocks, in order. Each two-letter entry joins the two named groups completely. Always retain the internal block edges. Some small templates use extra connections to private vertices, so we check both hypotheses of the forcing lemma on the expanded distance matrix, even for those templates that follow the ordinary joining rule. After forcing the blocks, test every subset of singletons by recomputing the sorted distance lists. There are 2,294 choices in total, including the full choice once per row.

For example, in the row at 27, $a,b$ stand for groups of 10 and 12 ports, $c,d,e$ are singletons and $f,g$ are the private vertices. The connection $df$ adds one edge, whereas $ab$ adds 120. The forced 24 vertices leave only eight subsets to inspect.

## Which diameters occur?

In a connected graph of order at least two and diameter at most two the full-set fingerprint depends only on the degree. There are at most $n-1$ possible degrees, so the full set fails. For the next few values use these certificates.

| Diameter | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|
| Order in this construction | 11 | 30 | 47 | 57 | 68 |

For each diameter $D\ge8$ take $n=11(D-1)+1$. This yields exactly $D-1$ blocks in the path above.

## Reproduce or generate an example

Save [verify.py](verify.py) and the three text files together. Run `python3 -IB verify.py`. The direct test uses bit-parallel counting, with one bit per possible subset in a batch. Binary addition is performed independently in each bit position. For each pair of vertices a subset survives only if some count differs. For smaller orders the script also accumulates distance histograms using base $n+1$ in Gray-code order. The finite tests include the three blocks, every small certificate and path checks through order 121. The path proof supplies the unbounded range.

An optional independent [C++20 replay](direct.cpp) checks all 134,215,680 subsets across the 16 direct graphs. It computes distances by Floyd–Warshall, iterates one subset at a time and compares counts at distances 0, 1 and 2. Run `c++ -std=c++20 -O3 direct.cpp -o direct` and then `./direct` in this directory.

Run `python3 -IB verify.py 82` to print a zero-based edge list. Any order from 11 on can be substituted. The search heuristics used to find the finite graphs are unnecessary for verification.

See [Q360](../landmark-growth/README.md) for how many different graphs this method can produce.

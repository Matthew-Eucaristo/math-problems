# What can anonymous sensors see after every edge is split?

**Q356.** Yes to [Problem 24 of Farhan, Klavžar, Kuziak and Yero](https://arxiv.org/pdf/2607.10311v1#page=27). In the graph $K_n^1$ obtained by subdividing each edge of $K_n$ once, **no set of vertices resolves all edges by distance multisets**, for any $n\ge3$. The proof is by hand.

**Q357.** For the vertex question immediately after Problem 24, restricted to the same one-subdivision family, the full identification spectrum is as follows. This also gives one family for [Problem 6](https://arxiv.org/pdf/2607.10311v1#page=26). The exclusions in small orders use finite enumeration.

| Original order $n$ | Total vertices | All possible sizes of vertex-resolving sets | Minimum |
|---|---:|---|---:|
| 3 | 6 | 3 | 3 |
| 4 | 10 | 3, 5, 7 | 3 |
| 6 | 21 | 9, 10, 11, 12 | 9 |
| 5 or at least 7 | $n(n+1)/2$ | none | $\infty$ |

The survey gives [small instances in Tables 1 and 2](https://arxiv.org/pdf/2607.10311v1#page=22) and further edge checks in the question. The table here classifies the first column for all orders and records every possible size, including the gaps. Subdividing each edge more than once remains outside this classification.

## One drawing in symbols

Each old pair $i,j$ becomes a path $i\,-\,p_{ij}\,-\,j$ with its own new middle vertex. A sensor sends its distance, with its name removed. A fingerprint is the list of counts at distances $0,1,2,\ldots$ from the object being identified. Distance to an edge means distance to its nearer end. The goal is to give **every** object a different list.

For a proposed sensor set write $a_i=1$ if $i$ is selected, $b_{ij}=b_{ji}=1$ if $p_{ij}$ is selected, and use zero otherwise. Let
$$
 A=\sum_i a_i,\qquad B=\sum_{i<j} b_{ij},\qquad
 d_i=\sum_{j\ne i} b_{ij},\qquad \ell_i=d_i+a_i.
$$
Think of the selected middle vertices as an auxiliary simple graph on the originals. Its degrees are the $d_i$.

## Edges force a unique pattern, which then fails

Call the half next to $i$ on the path to $j$ the edge $i\to j$. Its fingerprint is

| Distance | Number of sensors |
|---:|---|
| 0 | $a_i+b_{ij}$ |
| 1 | $a_j+d_i-b_{ij}$ |
| 2 | $A-a_i-a_j+d_j-b_{ij}$ |
| 3 | $B-d_i-d_j+b_{ij}$ |

For example, a selected middle vertex with neither index in $\{i,j\}$ is three steps from the edge. The four entries sum to $A+B$. Adding the first to each of the next two, then subtracting $A$ from the last of those sums, gives the equivalent three-number code
$$
 (a_i+b_{ij},\ \ell_i+a_j,\ d_j-a_j).
$$

**Step 1. All $\ell_i$ must differ.** Suppose $\ell_i=\ell_k$. If $a_i=a_k$, the edges $i\to k$ and $k\to i$ get the same code. Otherwise arrange $a_i=0$ and $a_k=1$. Then $d_i=d_k+1$, so for some $j$ different from both, $b_{ij}=1$ and $b_{kj}=0$. Indeed the common term $b_{ik}$ cancels in the degree difference. Now $i\to j$ and $k\to j$ get the same code.

**Step 2. There is only one pattern up to relabelling and complementation.** The $n$ distinct integers $\ell_i$ lie in $[0,n]$. They cannot include both ends since the auxiliary graph would have an isolated and a universal vertex. Complementing the entire sensor set replaces $\ell_i$ by $n-\ell_i$ and preserves edge resolution. To see the latter, the full-set fingerprint is identical on every edge by symmetry, so complementation subtracts from a fixed vector. We may therefore number the originals so that $\ell_i=i$ for $0\le i<n$.

Vertex $0$ is isolated in the auxiliary graph and has flag zero. Vertex $n-1$ can have degree at most $n-2$ and must meet this bound with flag one. Removing these two reduces each remaining $\ell_i$ by one. Repeating, with the empty case and the single zero-flag vertex as bases, gives
$$
 a_i=[2i\ge n],\qquad b_{ij}=[i+j\ge n]\quad (i\ne j).
$$

**Step 3. Two edges still coincide.** Put $j=0$ for $n=3,4$ and $j=\lfloor(n-1)/2\rfloor$ for $n\ge5$. Compare $1\to j$ with $0\to j+2$. These are valid distinct edges, $a_j=0$, $a_{j+2}=1$, and both middle vertices have flag zero. Both codes are $(0,1,j)$, since $d_t-a_t=t-2a_t$. This proves Q356 for all $n$.

## Vertices leave very little room

Here are the fingerprints, padded to length five.

| Object | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| $i$ | $a_i$ | $d_i$ | $A-a_i$ | $B-d_i$ | $0$ |
| $p_{ij}$ | $b_{ij}$ | $a_i+a_j$ | $d_i+d_j-2b_{ij}$ | $A-a_i-a_j$ | $B-d_i-d_j+b_{ij}$ |

Thus the originals must have distinct $(a_i,d_i)$, and the unordered pairs must have distinct
$$
  (a_i+a_j,\ d_i+d_j,\ b_{ij}).
$$
We impose these two within-type conditions first. We still have to compare originals against middle vertices. For instance, when $A\ne B$ they are separated by the number of even distances, which is $A$ for an original and $B$ for a middle vertex.

**A nine-sensor example.** At $n=6$ choose originals $0,1$ and the seven middle vertices on pairs $05,12,14,15,34,35,45$. The degree lists are $(1,3)$ and $(1,2,3,4)$. Pairs $04$ and $12$ tie on their flag and degree sums, both $(1,4)$, but only $12$ has its middle vertex selected. The three-number test distinguishes all fifteen pairs. There are two selected originals and seven selected middle vertices, so the two types cannot tie.

## Why the finite enumeration covers every order

1. Flipping all original flags or complementing just the auxiliary graph preserves both within-type tests. For example, the latter maps a pair's degree sum $s$ to $2(n-1)-s$ and flips its last bit. We undo **both** choices before testing across types.
2. Arrange the two flag classes to have sizes $i\le j$, $i+j=n$. No simple graph contains both degrees $0$ and $n-1$, so we may complement to keep all degrees in $0,\dots,n-2$. Sort within each flag class, with no repeated degree there. For equal sizes put the lexicographically smaller degree list first.
3. At each fixed flag sum and degree sum at most two pairs fit, because only one bit remains. Degree sums range from $0$ through $2n-4$. Consequently $\binom n2\le6(2n-3)$, which fails for $n\ge24$. Mixed pairs give $ij\le2(2n-3)$. Within the larger class the degrees must differ, so sums range from $1$ through $2n-5$ and $\binom j2\le2(2n-5)$. The last two inequalities exclude every split for $16\le n\le23$.
4. Through order 15, enumerate both increasing degree lists and check the multiplicity bounds separately for the three flag sums. Require an even total degree. For the combined degrees $d'_1\ge\cdots\ge d'_n$, discard any list violating
$$
 \sum_{t\le k} d'_t\le k(k-1)+\sum_{t>k}\min(k,d'_t).
$$
   This just counts the possible incidences of the top $k$ vertices, inside and outside that group.
5. At a remaining vertex of highest residual degree $r$, try every $r$-element set of remaining neighbors. This fixes the third bit of every pair from that vertex to the remaining ones. Reject repeated triples and impossible residual degrees. Each realization has exactly one branch at this step. On reaching the end, restore all four flag and edge choices from step 1 and check the actual distance lists by breadth-first search.

| $n$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11–15 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Lists after step 4 | 1 | 4 | 8 | 23 | 47 | 46 | 9 | 1 | 0 each |
| Realizations after step 5 before restoring flips | 1 | 1 | 0 | 4 | 0 | 0 | 0 | 0 | 0 each |

These are counts of search states. The flips and permutations can identify equivalent sensor sets.

## Reproduce

Run [verify.py](verify.py) with `python3 -IB verify.py`. It reproduces both rows, the spectrum and the edge collision examples. A second check works straight from shortest paths for $3\le n\le6$. It packs one bit per possible sensor set and compares all distance counts, including all $2^{21}$ choices at $n=6$. No degree reductions enter that second check.

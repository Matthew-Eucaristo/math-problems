# Counting graphs that need almost every landmark

**Q360 · Partial answer to [Allikvere, Problem 5.3](https://arxiv.org/pdf/2607.28813v1#page=7).** Let $f_j(n)$ count connected simple graphs up to isomorphism, of order $n$ and vertex multiset dimension exactly $n-j$. For both $j=0$ and $j=1$ the proposed bounds are
$$
 \frac{n^2}{242}-O(n\log^2 n)
 \ \le\ \log_2 f_j(n)\ \le\ \binom n2 .
$$
Thus the logarithm has order $n^2$. The same bounds apply to labelled graphs. The limiting coefficient, if one exists, and asymptotic equivalents remain open.

## Why there can be so many

We will leave all the edges among $m$ positions free. Paths of different lengths identify these positions from far away. Changing any free edge affects only short distances, so it cannot spoil that identification. Finally the [three blocks in Q358–359](../all-landmarks/README.md) force every vertex to serve as a landmark.

Recall the rule. Replace each position of a connected base graph by an 11-, 12- or 13-vertex block. Connect all ports to all ports across each base edge. A block has one private vertex and all other vertices are ports. For vertices in different blocks the distance is the base distance plus one for each private endpoint. The local test forces each whole block and separates its ports when everything is selected. A port has degree at least 12, while a private vertex has degree 3 or 4.

The remaining task is to separate **different blocks** for each role. For a vertex write $\delta=0$ for a port and $\delta=1$ for a private vertex. At radius $r+\delta\ge5$, for $r\ge4$, its full count is
$$
 \sum_{y:\ d(x,y)=r} (w_y-1)
  +\#\{y:d(x,y)=r-1\}.
$$
Here $x$ is its base position, $w_y$ the size of block $y$, and $d$ denotes base distance. Internal distances are at most three. A remote block contributes all its ports, followed one step later by its single private vertex.

## Build the base graph

Choose $k\ge3$, put $L_i=4i$ for $1\le i\le k$, $M=L_k+1$ and $R=2M+8$. Use the following edges only.

* Join a hub $h$ to $m$ free positions and to $k$ markers $b_1,\dots,b_k$. Any edges among the free positions are allowed. No two markers are adjacent.
* Give each free position a different subset of at least two markers and join it to those markers. This is possible for $m\le 2^k-k-1$.
* At each $b_i$ attach a path of length $L_i$, counting edges. Call the marker and this path branch $i$. From $h$ run a separate path of length $R$, called the long path.

Use size 11 everywhere except at the far endpoint of the long path, which has size 13. Up to ten internal positions on that path can be increased to size 12. This last freedom will handle the remainder of $n$.

## Read the long path first

Write $D$ for a position's eccentricity in the base graph. For our choices $D>5$, so the eccentricity in the expansion is $D+1+\delta$. We can recover $D$ once the role is known.

For a position off the long path, at hub distance $s\ge1$, the unique farthest position is the long endpoint and $D=R+s$. Indeed all other distances are at most $s+M$. For a position at distance $t$ along the long path, including $h$ at $t=0$,
$$
 D=\max(R-t,t+M).
$$
The only possible farthest positions are the long endpoint and the end of branch $k$.

The count at radius $D+\delta$ tells which end wins. When the long endpoint wins alone it contributes 12 ports and there is at least one private vertex from distance $D-1$. When branch $k$ wins alone it contributes 10 ports with at most two private vertices, since the next branch is four steps shorter. A tie has both ends, giving at least 22 ports. A sole long endpoint contributes at most 12 ports and two private vertices. Thus the three ranges are disjoint.

When the branch wins or there is a tie, $t=D-M$ identifies the position. When the long endpoint wins alone, $D\le R$ identifies the position $t=R-D$ on the long path. A larger $D$ leaves only positions off the path at one fixed $s=D-R$.

## Read the other paths next

Fix such an $s$. At $s=1$ the possible positions are the free positions and the markers. At $s>1$ they are points on distinct marker branches. Give each candidate the following tag.

* A free position has the subset of markers chosen for it.
* A point on branch $i$, including $b_i$, has the singleton tag $\{i\}$.

All tags at a given $s$ are distinct. Compare two of them at an index $i$ where they differ, using
$$
 r=s+1+L_i .
$$
The position without $i$ in its tag is $s+1$ steps from $b_i$. At radius $r+\delta$ the end of branch $i$ supplies ten ports and the preceding position supplies a private vertex. On the other side a free position adjacent to $b_i$ sees the endpoint one step earlier and receives just one private vertex at this radius. A point on branch $i$ itself is at distance at most $L_i$ from the entire branch and receives nothing there.

To see why another branch cannot hide this difference, **choose the largest differing index** $i$. Shorter branches end before $r-1$ on both sides. For $j>i$ the tags agree at $j$. If neither contains $j$, the distances to branch $j$ agree. If both contain $j$, two distinct candidates are possible only at $s=1$ with at least one free position. Each sees one position of branch $j$ at each of distances $r-1$ and $r$, since $L_j\ge L_i+4$. The long path contributes equally, and the remaining free positions and the hub lie too close to matter. This proves separation.

The only base distances affected by varying free edges are distances between free positions, which are one or two. After expansion even two private endpoints give distance at most four. Thus the role and all counts from radius five on identify the same block under every choice. Any isomorphism between two expansions must preserve each free position and therefore every free edge.

## Count at each sufficiently large order

Take $k=\lceil\log_2 n\rceil$. Besides the $m$ free positions the base uses
$$
 c=1+R+k+2k(k+1)
$$
positions. Choose $m=\lfloor(n-2)/11\rfloor-c$ and use the remainder $(n-2)\bmod 11$ for the internal size increases. For sufficiently large $n$, $0<m\le2^k-k-1$ and $m=n/11-O(\log^2 n)$. We have produced $2^{\binom m2}$ nonisomorphic graphs of dimension $n$.

For dimension $n-1$, start instead with this family on $n-1$ vertices. Add a single vertex adjacent exactly to every port of the hub block. This amounts to adding a singleton leaf at the hub of the base. It does not shorten any old distance, and every old block is still forced. Selecting exactly the old vertices resolves them and separates the newcomer by its lack of distance zero. Forgetting which vertex we added can identify at most $n$ old isomorphism types, one per vertex deletion. This costs at most $\log_2 n$ in the logarithm. The upper bound simply counts all labelled simple graphs.

## Finite checks

Run [verify.py](verify.py) with `python3 -IB verify.py`. It computes both roles' long-distance counts from base shortest paths, without using the decoding argument. It checks distinctness and invariance for all 64 graphs on the four free positions at $k=3$ for all eleven remainders, then 15 further examples up to 57 free positions. The separate [local block check](../all-landmarks/README.md) is needed for the forcing property. The asymptotic bounds rely on the proof above.

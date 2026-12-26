# Moving cuts around a planar radial center

[Gómez-Galicia, Maldonado, Oliveros and Torres, §6, p. 28](https://arxiv.org/pdf/2612.34065v1#page=28) ask in which dimensions below 15 the radial partition graph is always connected. We settle the plane, including collinear input and coincidences of several lines through pairs of input points.

**Theorem.** For any finite set $S$ of $n$ distinct planar points and $1\le k\le n$, the graph $G_k^\circ(S)$ is connected. For any center $p$ outside all lines through pairs of points of $S$ and outside $S$, the fixed-center graph $G_k(S,p)$ is itself nonempty and connected.

A partition has $k$ nonempty parts. For each pair of parts there must be a line through the common center strictly separating their convex hulls. Different pairs may use different lines. An edge moves one point between parts, keeping both conditions. In $G_k^\circ(S)$ each vertex may have its own center. We call centers satisfying the theorem's exclusion **generic**. One part is immediate, so assume $k\ge2$.

## 1. The angular description

At a generic center, the directions to the points are distinct and no two are opposite. List them cyclically. A radial partition consists exactly of cyclically consecutive blocks whose first-to-last angular spans are strictly less than a half-turn.

Indeed each part fits in an open semicircle by separation from another part. Its shortest containing arc is unique, and no other point can lie in it since that point would be on the same side of every strict separator containing the part on one side. This gives contiguity. Conversely, the resulting arcs of distinct blocks are disjoint. For any two blocks, translate the center to the origin and negate the second block's vectors. The convex hull of the combined list excludes zero. Otherwise a nonnegative combination from the first block would equal one from the second. Neither side can sum to zero nontrivially because each block lies in an open half-plane, and a nonzero common sum would give a direction in both arcs. Strictly separating zero from the combined hull gives the required line through the origin.

A partition exists for every $k$. Take a line through the center strictly dividing the set into two nonempty sides, then split consecutive blocks until there are $k$. The case $k=n$ has a single vertex.

## 2. Connectivity with the center fixed

If a gap between successive directions exceeds a half-turn, this gap must be a cut. The remaining points lie in an arc shorter than a half-turn, so the other cuts are arbitrary. Their graph is connected. Slide the leftmost cut to the first available position, then the next cut to the second position, continuing to obtain a common partition. This also handles collinear sets viewed from a generic center.

Otherwise **every successive angular gap is less than a half-turn** by genericity. Write the unwrapped directions as $\theta_j$, $j\in\mathbb Z$, with $\theta_{j+n}=\theta_j+2\pi$. Represent the first indices of blocks by an increasing sequence $a_i$ with

$$
a_{i+k}=a_i+n,\qquad \theta_{a_{i+1}-1}-\theta_{a_i}<\pi.
$$

Given a target sequence $b_i$, add sufficiently many full turns to its indices so that $b_i\ge a_i$ for every $i$. A cut needs to move when $a_i<b_i$. Advancing a cut by one means transferring the first point of its block to the preceding block. Change all periodic copies of that cut together. It is legal precisely when

$$
a_i+1<a_{i+1},\qquad \theta_{a_i}-\theta_{a_{i-1}}<\pi.
$$

The first condition keeps the donor nonempty. The second checks the enlarged recipient.

For example, the cut before point 4 can advance when points 2 through 4 still fit in an open semicircle.

```text
before    … | 2 3   | 4 5 6 | …
after     … | 2 3 4 | 5 6   | …
```

**Progress lemma.** Assume $k<n$. Whenever a cut needs to move, some needed cut can advance legally.

Suppose otherwise. A needed cut starting a singleton block forces the next cut to need a move as well, by strict increase of the target indices. That next cut would be movable if its block were larger than a singleton, since the preceding singleton and this next point are angular neighbors. Continuing would make every block a singleton, contradicting $k<n$.

Thus all needed cuts have nonsingleton donors. Each must be blocked by the angular condition, so $\theta_{a_i}-\theta_{a_{i-1}}\ge\pi$. The preceding cut must need a move too. Otherwise $b_{i-1}=a_{i-1}$ and $b_i-1\ge a_i$ contradict feasibility of the target. Propagate backwards around the cycle. Every difference of consecutive first directions would be at least $\pi$, in fact strictly greater since no two directions are opposite. Their sum over one turn is $2\pi$, impossible even for $k=2$.

This proves the lemma. Each step decreases the nonnegative integer $\sum_{i=1}^k(b_i-a_i)$ by one. Repeating reaches the target.

## 3. Passing between centers

A radial partition remains radial for all sufficiently nearby centers. Translate each of its finitely many strict separators by the change in center. Thus every vertex admits a generic center.

The finitely many distinct lines through pairs of input points divide the plane into regions. Within each region the cyclic order and all half-turn comparisons are constant. Join two generic centers by a polygonal path crossing one line at a time, avoiding $S$ and all intersections of distinct lines. It suffices to exhibit a partition common to the two neighboring regions at each crossing.

At a crossing point on a line $L$, group the input points into at most four nonempty chunks as follows.

* the points on each of the two rays of $L$ from the crossing point,
* the points in each of the two open half-planes of $L$.

On either side sufficiently near the crossing, these are cyclically consecutive chunks with spans less than $\pi$. The order within each on-line chunk reverses. Within the open-side chunks it stays unchanged, since no other pair line passes through the crossing. When the number of chunks is at most $k$, subdivide chunks consecutively until there are $k$ blocks. Reversal preserves each subdivision as a collection of sets.

If there are four chunks and $k=3$, merge one ray chunk with an adjacent open-side chunk. For four chunks and $k=2$ merge the opposite pair of chunks in the same way to form the second block. For three chunks and $k=2$ there is again an adjacent ray and open-side pair to merge. Each merged span is strictly less than $\pi$ at the crossing because the open-side points avoid the bounding line. This persists nearby. If all input points are collinear there are only ray chunks and the subdivision argument already applies.

The two fixed-center graphs therefore share a vertex across each crossing. Their connectivity proves the theorem.

## Dimensional scope

In dimension one a separating hyperplane through the center consists of the center alone. For $k=1$ the graph has one vertex and for $k=2$ the cuts in the linear order form a connected path. For $k\ge3$ the radial graph is empty because only two sides are available. Whether an empty graph is called connected is a convention. In dimension three the source gives Theorem 5.10. See the [higher-dimensional counterexamples](../partition-apex/README.md).

## Reproduction

[Cuts.lean](Cuts.lean) proves the progress lemma for lifted indices under the two periodic window consequences used above. They say some block ahead has at least two points and some consecutive first directions behind span less than a half-turn. It also verifies that advancing a legal cut and its periodic copies keeps the partition valid and below the target. The angular interpretation, termination argument and change of center are written proofs.

[verify.py](verify.py) compares all set partitions under exact line separation with the cyclic description on 502 subsets of nine integer directions. It checks connectivity using ordinary point transfers and tests three wall crossings, including a collinear configuration.

```sh
lean -DwarningAsError=true Cuts.lean
python3 -I verify.py
```

Use Lean 4.37.1 and Python 3.10 or later.

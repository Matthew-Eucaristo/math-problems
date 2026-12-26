# Disconnected partition graphs with a move at every vertex

Gómez-Galicia, Maldonado, Oliveros and Torres ask in [§6, pp. 27–28 of *On k-Crossing-Free Partition Graphs*](https://arxiv.org/pdf/2612.34065v1#page=27) whether a disconnected graph can have no immovable partition. **Yes, for every $k\ge6$ and every $d\ge4$.** The construction allows special position, as does this question. It also gives the dimension threshold for the paper's universal radial connectivity question when dimension is the ambient dimension.

## One point can move forever

A vertex of $G_k(S)$ is a partition into $k$ nonempty parts whose convex hulls are pairwise disjoint. A move transfers a single point, retaining both conditions. Take the configuration $B$ of $2k$ points in three dimensions from Theorem 4.6, with a frozen partition $P$ into pairs. Put it at height zero in four dimensions and add one point $z$ at height one.

The trace of any part's hull at height zero is exactly the hull of its old points, possibly empty. At most one hull leaves the base. Thus validity can be checked entirely on the traces together with nonemptiness of the full parts.

* If $z$ has a companion it can join **any** other part. The traces stay unchanged.
* If it is alone, some other part has at least two members. Move a vertex of its hull to $z$. Its old hull shrinks, and the new trace is a singleton disjoint from every other remaining trace and lies outside the shrunken donor hull by extremality.

In the second step choose a **vertex** of the donor's hull. This qualification matters for arbitrary partitions. Such a vertex exists in any finite donor.

The $k$ ways of adding $z$ to $P$ form a complete component. A first change of any base label would induce a legal move of $P$ since every donor still has its other old point. This is impossible. Labels simply follow the parts along the path. A different vertex exists by sorting the old points by a generic linear functional, isolating the first $k-1$ as singletons, keeping the rest together and adding $z$ to that last part. This proves disconnection. The construction embeds unchanged in higher dimension.

## An arbitrarily large minimum degree

Add $t$ free points whose last $t$ coordinates are the distinct standard basis vectors, and give all old points zero in those coordinates. Different parts have disjoint sets of possible positive coordinates, so their hulls can only intersect in the old base. All assignments of the free points to the $k$ frozen pairs form a component, with adjacency exactly a change of one coordinate in a word of length $t$ over $k$ letters. Every assignment still has a base pair in each part.

At any vertex, at most $k-1$ free points can be singleton parts because the base is nonempty. Each remaining free point can transfer to any other part. Distinct such transfers have distinct results: the pairs whose common-part relation changes are all pairs between the moving point and the rest of the source or destination. There are at least two of them, with a unique common endpoint. Therefore for $t\ge k$ the minimum degree is at least $(t-k+1)(k-1)$, while disconnection persists. This extension uses growing dimension.

## A dimension shift for the radial question

In Definition 5.1 the graph $G_k^\circ(S)$ is induced by partitions admitting a common point of strict separating hyperplanes. Here take **only** a finite base $B\subset\mathbb R^m$, embedded as $(x,1)$ in $\mathbb R^{m+1}$. Each affine separator $a\cdot x=c$ becomes $a\cdot x-ct=0$. All lifted separators contain the origin and keep the same strict signs on the slice. Conversely ordinary hulls in that slice correspond exactly to the original hulls. Hence the entire graph, with every edge, is preserved even for the fixed center $0$.

Apply this to Theorem 4.6 with $m=3$. For each $k\ge6$, **every ambient dimension at least four** admits a disconnected radial graph. In particular failure persists at every larger $k$ in the same dimension, answering the extension question on p. 27. Together with Theorem 5.10 this settles the universal threshold among ambient dimensions $d\ge3$ when all $k$ are allowed. The statement here only classifies $d\ge3$. The slice argument uses a flat configuration. The companion note on linear-size lifts gives a general-position radial construction. The cases $k=4,5$ in higher dimensions remain separate.

## Reproduce

Run `lean -DwarningAsError=true Component.lean` with Lean 4.37.1, and `python3 -I verify.py`. Lean proves the label invariant along arbitrary walks, the two move rules given admissible traces, and the signed integer separator identity. The convex geometry, choice of an extreme point, and passage to unlabelled partitions are written arguments.

The independent six-pair example replaces the golden ratio in Lemma 4.4 by 2 and takes parameter 30. Nonzero four-point determinants certify skewness. For each transfer the program exhibits a strictly positive affine combination of the moved point and target endpoints equal to a strictly positive combination of a third pair, after dividing by their common weight. It also checks the size argument on 792 compositions. That last check concerns counts only.

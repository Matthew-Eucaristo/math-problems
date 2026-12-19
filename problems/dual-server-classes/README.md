# When every two-dominating set admits two servers

Sandeep Kumar, Musarof Hossain, Vikash Tripathi and Mirza Galib Anwarul Husain Baig, [Dual-Server Domination in Graphs](https://arxiv.org/abs/2612.10822), §8, [p. 27](https://arxiv.org/pdf/2612.10822#page=27). Which graphs allow every two-dominating set to be split into two nonempty teams so that every outside vertex sees both teams?

## An exact test for any finite graph

Take any vertex set W of order at least two. All adjacency tests use the given graph restricted to W. For each D contained in W such that every outside vertex has at least two neighbors in D, make a row for each outside vertex, listing those neighbors.

Start with one block for each vertex. Process a row by taking the count for the remaining rows and subtracting the count for the same remaining rows with all blocks hit by this row merged. With no rows left, return two to the power of the number of blocks. **The graph passes exactly when every D gives a positive result.** The test can take exponential time.

In [Servers.lean](Servers.lean), `Servers.evaluate` proves the recursion. A merge counts exactly the assignments in which this row is monochromatic. A Boolean function constant along the merge relations factors uniquely through their quotient. For convenience we color the entire ambient vertex type. Labels outside D contribute the same positive factor to every term, so positivity tests exactly what is needed. When there are rows, any served row guarantees two nonempty teams. When D is W, split any two distinct vertices. This gives `Servers.criterion`.

## A structural description for hereditary classes

The largest hereditary class with this property has a simpler test. For each subset S of W, draw an auxiliary graph on S. Whenever a vertex of W outside S has exactly two neighbors in S, join that pair. **Every one of these auxiliary graphs must be bipartite.** No restrictions are imposed on edges within either side of the incidence relation.

Necessity follows by keeping just S and the outside vertices with two neighbors in S. A server partition on that induced graph colors every auxiliary edge properly. Sets with fewer than two vertices have no auxiliary edges.

For sufficiency fix the outsiders of a two-dominating D in an induced graph. On each subset S of D we can color the auxiliary edges from those outsiders, since dropping rows only removes edges. We show by induction that one coloring splits every row meeting S at least twice. This uses the bicoloring principle for balanced matrices, see [Ahmad Abdi's notes, §4.1](https://ahmadabdi.com/co750/packing_covering.pdf#page=11).

Choose a vertex v whose auxiliary neighbors all lie in one connected region after deleting v. To do this, grow a region with a boundary edge until it has maximum size. Its outside endpoint v cannot have another neighbor outside, since adding v would still leave a boundary edge. In the edgeless case any vertex works. The formal proof uses the precise invariant needed for the region. Any two proper binary colorings agree everywhere on it or disagree everywhere. A singleton has this property and adjoining an adjacent vertex preserves it.

Apply induction without v. That coloring is proper on the region. Compare it with a proper coloring of the auxiliary graph on S. All neighbors of v have the same color in the latter, hence also in the former. Give v the opposite color. Any row still having two neighbors without v was already split, and any remaining required row is an auxiliary edge incident to v. This proves `Servers.balanced` and `Servers.hereditary` without assuming a matrix theorem.

The distinction matters. A six-cycle fails on alternating vertices. Adding one new vertex adjacent to just the ends of one cycle edge makes the whole graph pass, while deleting it restores the obstruction.

## Reproduce

From the repository root, run the following in the existing Lean 4.33.1 Mathlib environment.

```sh
(cd problems/f3-forest-edge-indifference && lake env lean -DwarningAsError=true ../dual-server-classes/Servers.lean)
python3 problems/dual-server-classes/verify.py
```

The independent check enumerates the 1,098 labelled simple graphs on two to five vertices, the six- and eight-cycles and two extensions of the six-cycle. It compares direct partitions, block contraction and the auxiliary bipartiteness test.

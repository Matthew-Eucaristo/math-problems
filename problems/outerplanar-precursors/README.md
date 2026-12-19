# Which outerplanar graphs can be completed to a given polyhedron?

[Riccardo W. Maffucci, arXiv:2612.05817v1, Appendix B, p. 27](https://arxiv.org/pdf/2612.05817v1#page=27) asks when a Hamiltonian polyhedron with cyclic or dihedral symmetry can be built by adding exterior edges to a Hamiltonian outerplanar graph with the same abstract automorphism group. Each added edge on its own must destroy outerplanarity. The second question asks when the starting graph is unique up to isomorphism.

## A test on the given graph

For each Hamiltonian cycle $C$ of $G$, place its vertices around a circle in cycle order. Form a graph whose vertices are the remaining edges, called chords. Join two chords if their ends alternate. Enumerate its proper two-colorings, calling the color classes $I$ and $O$. Each connected component of this crossing graph offers just two choices if it is bipartite. Keep a coloring exactly when the rotations and reflections of $C$ preserving $I$ form a group isomorphic to $\operatorname{Aut}(G)$.

**Existence** is equivalent to retaining at least one coloring. The possible starting graphs are precisely $C\cup I$. **Uniqueness** is equivalent to getting one nonempty class of retained inside diagrams under rotations and reflections. In this last comparison the cyclic orders may come from different cycles of $G$. The relabeling need only match the two rims and their inside chords.

This is a finite criterion. Enumerating the Hamiltonian cycles can be expensive. It needs no outerplanarity tests on individual edge insertions, and the candidate symmetry test uses at most twice the number of vertices in permutations of a polygon. The argument works for arbitrary automorphism groups.

## Proof

Use the usual circular model of outerplanarity, also used for Hamiltonian graphs in Lemma 2.12 of the paper. A crossing means that deleting the two ends of one chord separates the ends of the other along the cycle. The two arcs are the two remaining paths. For the general circular model see [Chung, Leighton and Rosenberg, Embedding graphs in books](https://fanchung.ucsd.edu/mypaps/fanpap/fc82embedding.pdf#page=3).

1. In a noncrossing circular drawing, every spanning cycle follows the boundary. If a cycle edge were a chord, the two open arcs would both be nonempty. Deleting that edge’s endpoints leaves a connected path on the spanning cycle, which cannot get between those arcs without a crossing. Inclusion of the cycle edges in the rim gives equality since every vertex has two neighbors on either cycle.
2. Consequently an isomorphism between two such graphs must match their boundary cycles. It matches the remaining inside chords automatically. Conversely these two requirements plainly give a graph isomorphism. In particular the full automorphism group of $C\cup I$ is the stated stabilizer.
3. Every proposed construction gives a two-coloring since edges on the same side cannot alternate. Conversely a proper coloring draws inside chords in a disk and outside chords in its complementary disk on the sphere. Their common rim gives a planar embedding.
4. For **each** outside chord $ab$, deleting $a,b$ leaves $G$ connected by 3-connectivity. A path must therefore cross from one open arc to the other. The edge doing so crosses $ab$, hence it belongs to $I$. Adding $ab$ to $C\cup I$ cannot leave an outerplanar graph. Any other circular drawing would still have to follow $C$ by step 1, preserving this crossing. This proves the edge requirement and completes both directions.

## Verification

`Precursor.lean` uses the combinatorial circle model. A cyclic order is a single-orbit permutation with no cycles of length one or two. `Cross` uses a cut of its rim after the two endpoints are removed. `Plane` tests crossings within one page. `Outer` quantifies over all cyclic orders, including after an edge insertion. The correspondence of these predicates with planar drawings uses the circular model above. The graph conclusions are `Precursor.possible` and `Precursor.unique`. The group comparison is an abstract multiplicative equivalence. The only connectivity hypothesis needed is connectivity after deletion of any two distinct vertices.

Run from the repository root with the existing Lean 4.33.1 environment.

```sh
(cd problems/f3-forest-edge-indifference && lake env lean -DwarningAsError=true ../outerplanar-precursors/Precursor.lean)
python3 problems/outerplanar-precursors/verify.py
```

The independent check uses alternating endpoints and permutation enumeration. It finds one starting isomorphism class for the paper’s nine-vertex $M^{(1)}_3$ and none for the five-vertex wheel. It also compares every candidate’s full automorphisms with its rim stabilizer. These examples check the criterion on concrete graphs. The proof applies at every order.

# Proof notes

## Definitions (arXiv:2612.10042v1, Section 2 and Conjecture 4.1)

Let G be a graph. A colouring V(G) -> {black, white} is **valid** if every monochromatic
component has at most two vertices. The **black spectrum** SB(G) is the set of numbers of
black vertices over all valid colourings.

> **Conjecture 4.1.** Let G be a connected cubic graph on n vertices. Then the black spectrum
> of G is an interval of integers possibly with n/2 deleted. Moreover, if n/2 is deleted,
> then G has no perfect matching or is the Petersen graph.

**Local criterion.** A colouring is valid iff no vertex has two distinct neighbours of its
own colour. (A connected graph with at least 3 vertices has a vertex of degree at least 2;
conversely a vertex with two neighbours of its own colour lies in a monochromatic component
with at least 3 vertices.)

## Theorem

Let D be the dodecahedron graph (n = 20; cubic, connected, 3-connected, planar, Hamiltonian,
so it has a perfect matching). Then SB(D) = {8, 10, 12}.

Since 8 and 10 are in SB(D) but 9 is not, and 9 != n/2 = 10, SB(D) is not an interval of
integers with at most n/2 deleted. This refutes the first sentence of Conjecture 4.1.
(The second sentence is not contradicted by D: n/2 = 10 is attained.)

## Proof that SB(D) is contained in {8, 10, 12}

Use the planar embedding of D: 12 pentagonal faces, every vertex on exactly 3 faces, every
edge on exactly 2 faces. Fix a valid colouring with b black vertices.

1. *Each face has exactly one monochromatic edge.* Three cyclically consecutive vertices of
   a face cannot share a colour (the middle one would have two neighbours of its own
   colour). So going round the 5-cycle, the maximal monochromatic runs have length 1 or 2,
   their number is even, and their lengths sum to 5. Two runs give at most 4, so there are
   four runs with lengths 2, 1, 1, 1. Hence the face has exactly one monochromatic edge;
   the colour of that edge appears 3 times on the face and the other colour twice.

2. *Count monochromatic edges.* Each monochromatic edge lies on exactly two faces and each
   face contains exactly one, so there are 12 / 2 = 6 monochromatic edges. Let k of them be
   black (0 <= k <= 6). Then exactly 2k faces have 3 black vertices and 12 - 2k faces have 2.

3. *Double count (black vertex, face) incidences.*
   3b = 3 * 2k + 2 * (12 - 2k) = 24 + 2k, so b = 8 + 2k/3.
   Integrality forces k in {0, 3, 6}, i.e. b in {8, 10, 12}.  ∎

## Attainment

In the labelling of `verify.py` / `lean/Dodecahedron.lean`:

* 8 black: {0, 3, 6, 8, 11, 13, 15, 17}
* 10 black: {0, 1, 3, 5, 6, 9, 11, 12, 14, 17}
* 12 black: complement of the first set.

## What is machine-checked

* `lean/Dodecahedron.lean` (Lean 4 core, no Mathlib) proves
  * `black_spectrum_components`: with validity defined literally (`ValidComp`: no
    monochromatic component, given by the inductive reachability relation `Reach`, contains
    three pairwise distinct vertices),
    `(∃ c, ValidComp c ∧ black c = b) ↔ b = 8 ∨ b = 10 ∨ b = 12`;
  * `validComp_iff_valid`: the literal definition is equivalent to the local criterion
    `Valid`;
  * `black_spectrum`: the same spectrum statement for `Valid`;
  * every vertex has exactly 3 neighbours, `0-1-…-19` is a Hamiltonian path
    (connectivity), and an explicit perfect matching.

  The upper bound is a kernel-checked exhaustive depth-first search, independent of the
  hand proof above.
* `verify.py` recomputes the spectrum with the literal component definition
  (brute force over all 2^20 colourings) and with a separate backtracking search.

Not formalised in Lean: the hand proof above, the statements about other graphs, and the
identification of the edge list with "the dodecahedron" (it is the networkx
`dodecahedral_graph` edge list; `test_verify.py` does not depend on networkx).

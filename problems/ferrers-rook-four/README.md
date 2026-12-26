# Slow coloring on every Ferrers board in a 4 × 5 box

Thomas Mahoney and Joe Rose IV prove equality for up to three rows and pose [Conjectures 3.10–3.12 in *Slow Coloring of Ferrers Rook Graphs*, PDF p. 16](https://arxiv.org/pdf/2612.32287v1#page=16). The following is a finite extension checked by exact computation. The general conjectures remain open here.

| Ferrers diagrams, including empty | Diagrams checked | Distinct dynamic-program states | Full rectangle cost |
| --- | ---: | ---: | ---: |
| In a 4 × 4 box | 70 | 317 | 40 |
| In a 4 × 5 box | 126 | 1,370 | 60 |

In both boxes the minimax score and chromatic sum coincide for every diagram. The larger box includes the smaller. The rectangle calculation also gives the same values for H □ K₄ and H □ K₅ for **every** graph H on four vertices. Indeed the four row cliques force a chromatic sum of at least 4·n(n+1)/2. The slow-color score is at least that sum by marking everything each turn. It is bounded above by the full rectangle score because deleting edges only adds legal responses for Painter.

## The computation

A position B is any subset of the board. There is a graph vertex for each live cell, with conflicts between cells sharing a row or column. Thus a legal one-color response is a matching of cells, at most one per row and column. Intermediate positions need not be Ferrers diagrams.

Write f for the minimax score and g for chromatic sum, both zero on the empty board. For nonempty B,

```text
f(B) = max over nonempty M ⊆ B of
          |M| + min over nonempty matchings I ⊆ M of f(B ∖ I),
g(B) = |B| + min over nonempty matchings I ⊆ B of g(B ∖ I).
```

The first formula splits off one game round. Passing leaves the same game after paying a positive cost and cannot help Painter. The second formula charges each live cell one unit, then selects the first color class and decrements the remaining colors. This is reversible by raising each remaining color and inserting the matching at color one.

In `verify.py`, the short side has four coordinates. The board is a list of column masks. Sorting the columns and taking the lexicographically largest representation over all 24 row permutations preserves both quantities by graph isomorphism. We enumerate all starting shapes by weakly increasing column heights from 0 through 4, equivalent to drawing Ferrers boards right justified.

## Why the bitset sweep is exact

Number the k live cells consecutively. A marking M is a k-bit number, so all possible markings fit as positions in one long bitset of length 2ᵏ. Each matching I covers exactly the markings in which all its cells are marked. Compute these by intersecting the individual cell bitsets.

Visit matchings by increasing continuation cost f(B ∖ I). When a marking is first covered, the current cost is its minimum. Among markings first covered at this step we only need the largest cardinality. The program intersects with precomputed bitsets for each cardinality to get that maximum. It checks that every nonempty marking was covered. The resulting scores are integers throughout.

Run `python3 -I -B verify.py` to reproduce both tables and equality checks. Run `lean -DwarningAsError=true First.lean` with Lean 4.37.1 to verify that the first covering response in a sorted cost list realizes the minimum. The board enumeration and bitset implementation are checked by execution, outside the Lean proof.

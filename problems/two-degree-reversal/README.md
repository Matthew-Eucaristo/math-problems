# Three exact reversals with two degrees

Mostafa Mohamed Samy Mostafa, [A Cyclomatic Phase Transition for Degree–Betweenness Rank Inversion in Connected Graphs](https://arxiv.org/abs/2612.25511), [§6, problem 4, final question](https://arxiv.org/pdf/2612.25511#page=13). Can Kendall's tie-adjusted correlation and Spearman's mid-rank correlation both equal −1 when there are only two degrees?

**Yes.** Take two disjoint triangles, enlarge each by replacing one vertex with three independent twins, then match the three twins on the first side to the three on the second. Equivalently, on each side join both ends of an edge to all three independent vertices. The three matching edges are the only links across the sides. This gives ten vertices, seventeen edges and cyclomatic number eight.

| Vertices | Count | Degree | Betweenness | Degree mid-rank | Betweenness mid-rank |
|---|---:|---:|---:|---:|---:|
| Matched vertices | 6 | 3 | 13/3 | 7/2 | 15/2 |
| Edge endpoints inside the two sides | 4 | 4 | 3 | 17/2 | 5/2 |

Here is a direct count. Within one side each of the three independent pairs has two length-two routes through the two endpoints. Across the sides, each unmatched pair of independent vertices has four length-three routes. Each of the four pairs of opposing edge endpoints has three length-three routes through the matching. The remaining nonadjacent pairs each have a unique length-two route. Thus the sum of all betweennesses is 18 + 2 × 10 = 38.

An edge endpoint gets 3/2 from the three independent pairs within its side and 6 × 1/4 from the six unmatched independent pairs across sides. This gives 3. Symmetry then gives each matched vertex (38 − 4 × 3)/6 = 13/3. All 24 unequal-degree pairs are discordant and the other 21 are tied in both variables. The mid-ranks sum to 11 at every vertex. Hence γ = τᵦ = ρ = −1.

## What Lean checks

[Reversal.lean](Reversal.lean) uses vertices 0 through 9. Parity gives the two sides. The matching adds three modulo six on the first six vertices. A walk is represented by its internal vertex list. The proof checks symmetry, looplessness, connection, a duplicate-free list for each pair, and that its members are precisely the shortest walks among **all** list lengths. In an unweighted graph a shortest walk between distinct endpoints is a shortest path. Betweenness sums exact rational fractions over every unordered pair once.

`Reversal.simultaneous` checks both degree values occur and computes all three coefficients, including the real square roots. The centered rank used in the calculation is twice the usual centered mid-rank, the number below minus the number above. Both variance sums are 240 and the cross sum is −240 on this scale. The result answers the realizability question. It gives upper bounds for the separate minimum-order and minimum-cyclomatic-number questions at k = 2 and leaves those minima open.

```sh
(cd problems/f3-forest-edge-indifference && lake env lean -DwarningAsError=true ../two-degree-reversal/Reversal.lean)
python3 problems/two-degree-reversal/verify.py
```

The first command uses the existing Lean 4.33.1 Mathlib environment. The independent Python check constructs the graph from its two halves and uses a breadth-first search with exact fractions.

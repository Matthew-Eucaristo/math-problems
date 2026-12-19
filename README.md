# Math Problems

Consolidated archive and working repository for proof and verification artifacts for open mathematical problems.

Each directory under `problems/` contains a proof or research note and its verification files. Some were migrated from single-problem repositories. Those original repositories are retained as read-only historical copies and redirect here. Corrections, improved verification and new problems belong here.

Inclusion in this repository is not a claim of peer review. The exact theorem statement, proof status, machine-checking scope, caveats, and reproduction instructions are defined by the README in each problem directory.

## Layout

```text
problems/
  <problem-slug>/
    README.md       # statement, scope, caveats, reproduction
    proof.tex       # when present
    verify.py       # when present
    test_verify.py  # when present
    lean/ or wvc/   # formal artifacts, when present
```

[Search the Proof Index](https://matthew-eucaristo.github.io/math-problems/) by DOI, arXiv ID, question or author. Browse [all Lean-verified answers](https://matthew-eucaristo.github.io/math-problems/?filter=Verified) or [newly covered papers](https://matthew-eucaristo.github.io/math-problems/?filter=New) since [the first ten verified answers](https://github.com/Matthew-Eucaristo/math-problems/tree/744cb786c4ef1737a83de08edc32fd53ec4afca8). Each verified entry identifies the question, theorem and checked source revision. Related questions have their own verification scope.

## Index

| Problem | Title | Original repository or index entry |
|---|---|---|
| [`almost-symmetric-symmetrization-image`](problems/almost-symmetric-symmetrization-image/) | Non-Surjectivity and Image Obstructions for the Symmetrization Map on Almost Symmetric Numerical Semigroups (`arXiv:2611.14268`) | [`Matthew-Eucaristo/almost-symmetric-symmetrization-image`](https://github.com/Matthew-Eucaristo/almost-symmetric-symmetrization-image) |
| [`alon-tarsi-ohba-extremal-and-multigraph-gap`](problems/alon-tarsi-ohba-extremal-and-multigraph-gap/) | Exact Extremal Function and Multigraph Gap for the Alon–Tarsi Ohba Number | [`Matthew-Eucaristo/alon-tarsi-ohba-extremal-and-multigraph-gap`](https://github.com/Matthew-Eucaristo/alon-tarsi-ohba-extremal-and-multigraph-gap) |
| [`antimagic-two-weight-criterion`](problems/antimagic-two-weight-criterion/) | Two weights in a local antimagic total labeling ([arXiv:2612.15117](https://arxiv.org/abs/2612.15117)) | [Proof Index](https://matthew-eucaristo.github.io/math-problems/#antimagic-two-weight-criterion) |
| [`av-3421-4312-cycle-type`](problems/av-3421-4312-cycle-type/) | Cycle Type Is a Graph Invariant for $\mathrm{Av}(3421, 4312)$ | [`Matthew-Eucaristo/av-3421-4312-cycle-type`](https://github.com/Matthew-Eucaristo/av-3421-4312-cycle-type) |
| [`biconnected-rooted-connected-subgraphs`](problems/biconnected-rooted-connected-subgraphs/) | Lower Bound on Rooted Connected Induced Subgraphs in 2-Connected Graphs (`arXiv:2612.00029`) | [`Matthew-Eucaristo/biconnected-rooted-connected-subgraphs`](https://github.com/Matthew-Eucaristo/biconnected-rooted-connected-subgraphs) |
| [`bifix-free-shift-invariant-cycles`](problems/bifix-free-shift-invariant-cycles/) | Cycle Structure of Bifix-Free Shift-Invariant Maps (`arXiv:2611.41513`) | [`Matthew-Eucaristo/bifix-free-shift-invariant-cycles`](https://github.com/Matthew-Eucaristo/bifix-free-shift-invariant-cycles) |
| [`bipartite-even-q-kernels`](problems/bipartite-even-q-kernels/) | Linear-Excess Counterexamples for Even $q$-Kernels in Strongly Connected Bipartite Digraphs | [`Matthew-Eucaristo/bipartite-even-q-kernels`](https://github.com/Matthew-Eucaristo/bipartite-even-q-kernels) |
| [`black-spectrum-counterexample`](problems/black-spectrum-counterexample/) | The dodecahedron refutes the black-spectrum conjecture for cubic graphs | [`Matthew-Eucaristo/black-spectrum-counterexample`](https://github.com/Matthew-Eucaristo/black-spectrum-counterexample) |
| [`bruhat-intervals-polytopal-lean4`](problems/bruhat-intervals-polytopal-lean4/) | Lattice Bruhat Intervals are Polytopal (Lean 4 Formalization) | [`Matthew-Eucaristo/bruhat-intervals-polytopal-lean4`](https://github.com/Matthew-Eucaristo/bruhat-intervals-polytopal-lean4) |
| [`carousel-tournament-cyclic-hamilton`](problems/carousel-tournament-cyclic-hamilton/) | Cyclic Hamilton Cycle Decompositions of Carousel Tournaments | [`Matthew-Eucaristo/carousel-tournament-cyclic-hamilton`](https://github.com/Matthew-Eucaristo/carousel-tournament-cyclic-hamilton) |
| [`cayley-avoidance`](problems/cayley-avoidance/) | Cayley avoidance transfers and bounded pointing ([arXiv:2612.04388](https://arxiv.org/abs/2612.04388)) | — |
| [`chromatic-real-logconcavity-classes`](problems/chromatic-real-logconcavity-classes/) | Real Log-Concavity of Chromatic Polynomials Beyond Chordal Graphs (`arXiv:2611.32465`) | [`Matthew-Eucaristo/chromatic-real-logconcavity-classes`](https://github.com/Matthew-Eucaristo/chromatic-real-logconcavity-classes) |
| [`chung-conj-odd-counterexample`](problems/chung-conj-odd-counterexample/) | A counterexample to Conjecture 5.2 of arXiv:2612.11603 | [`Matthew-Eucaristo/chung-conj-odd-counterexample`](https://github.com/Matthew-Eucaristo/chung-conj-odd-counterexample) |
| [`connected-cayley-density-abelian`](problems/connected-cayley-density-abelian/) | Closed Formula for Connected Intersection Density of $(C_{p^u} \times C_{p^v}) \times C_{q^a}$ (`arXiv:2611.26732`) | [`Matthew-Eucaristo/connected-cayley-density-abelian`](https://github.com/Matthew-Eucaristo/connected-cayley-density-abelian) |
| [`constant-sum-gap-partitions-union`](problems/constant-sum-gap-partitions-union/) | Bivariate, Union, and Relaxed-Center Generating Functions for Constant-Sum Gap Partitions (`arXiv:2611.06417`) | [`Matthew-Eucaristo/constant-sum-gap-partitions-union`](https://github.com/Matthew-Eucaristo/constant-sum-gap-partitions-union) |
| [`degree-eccentricity-extrema`](problems/degree-eccentricity-extrema/) | Optimal tree diameters, positive eccentricity exponents and exact minimization ([arXiv:2612.16448](https://arxiv.org/abs/2612.16448)) | — |
| [`degree-forcing-abelian-cayley-hosts`](problems/degree-forcing-abelian-cayley-hosts/) | Nontrivially and Strongly Degree-Forcing Graphs for Abelian Cayley Hosts (`arXiv:2611.38617`) | [`Matthew-Eucaristo/degree-forcing-abelian-cayley-hosts`](https://github.com/Matthew-Eucaristo/degree-forcing-abelian-cayley-hosts) |
| [`directed-weak-coloring-numbers`](problems/directed-weak-coloring-numbers/) | Disproof of the Weak Directed Coloring Number Problems and Resolution of the $k=1$ Case in Li–Nešetřil–Yang (arXiv:2611.33681) | [`Matthew-Eucaristo/directed-weak-coloring-numbers`](https://github.com/Matthew-Eucaristo/directed-weak-coloring-numbers) |
| [`distance-hereditary-odd-chromatic`](problems/distance-hereditary-odd-chromatic/) | Exact Sharp Bound on the Odd Chromatic Number of Distance-Hereditary Graphs | [`Matthew-Eucaristo/distance-hereditary-odd-chromatic`](https://github.com/Matthew-Eucaristo/distance-hereditary-odd-chromatic) |
| [`double-star-abelian-cayley-hosts`](problems/double-star-abelian-cayley-hosts/) | Exact Abelian Cayley Hosts of Double Stars (`arXiv:2611.38607`) | [`Matthew-Eucaristo/double-star-abelian-cayley-hosts`](https://github.com/Matthew-Eucaristo/double-star-abelian-cayley-hosts) |
| [`dow-pattern-recurrence-index-two`](problems/dow-pattern-recurrence-index-two/) | Exact Enumeration of Double Occurrence Words with Pattern Recurrence Index Two (`arXiv:2612.00880`) | [`Matthew-Eucaristo/dow-pattern-recurrence-index-two`](https://github.com/Matthew-Eucaristo/dow-pattern-recurrence-index-two) |
| [`esi-set-interval-graphs-poly`](problems/esi-set-interval-graphs-poly/) | Polynomial-Time Algorithm for Externally Supported Independence on Interval Graphs (`arXiv:2611.28073`) | [`Matthew-Eucaristo/esi-set-interval-graphs-poly`](https://github.com/Matthew-Eucaristo/esi-set-interval-graphs-poly) |
| [`f3-forest-edge-indifference`](problems/f3-forest-edge-indifference/) | Forests are edge indifferent over F_3 | [`Matthew-Eucaristo/f3-forest-edge-indifference`](https://github.com/Matthew-Eucaristo/f3-forest-edge-indifference) |
| [`fault-tolerant-visibility`](problems/fault-tolerant-visibility/) | Two tests for fault-tolerant visibility ([arXiv:2612.20000](https://arxiv.org/abs/2612.20000)) | [Proof Index](https://matthew-eucaristo.github.io/math-problems/#fault-tolerant-visibility) |
| [`flow-reconfiguration-zk-to-k`](problems/flow-reconfiguration-zk-to-k/) | Group-to-Integer Flow Reconfiguration Connectivity for $k \le 5$ and Sharpness of Single-Step Edge Lifting at $k \ge 6$ | [`Matthew-Eucaristo/flow-reconfiguration-zk-to-k`](https://github.com/Matthew-Eucaristo/flow-reconfiguration-zk-to-k) |
| [`good-vertex-edge-ideal-regularity`](problems/good-vertex-edge-ideal-regularity/) | Good-Vertex Regularity Bounds and Higher-Degree Obstruction (`arXiv:2611.40114`) | [`Matthew-Eucaristo/good-vertex-edge-ideal-regularity`](https://github.com/Matthew-Eucaristo/good-vertex-edge-ideal-regularity) |
| [`hexagon-three-pieces`](problems/hexagon-three-pieces/) | The three-piece hexagon defect and a four-piece obstruction ([arXiv:2612.12915](https://arxiv.org/abs/2612.12915)) | — |
| [`inherent-two-rooted-leaf-deletion-disproof`](problems/inherent-two-rooted-leaf-deletion-disproof/) | Disproof of the Leaf-Root Edge Deletion Conjecture for Non-Induced Inherent Graphs | [`Matthew-Eucaristo/inherent-two-rooted-leaf-deletion-disproof`](https://github.com/Matthew-Eucaristo/inherent-two-rooted-leaf-deletion-disproof) |
| [`k4-six-goods-efx-menu-number`](problems/k4-six-goods-efx-menu-number/) | Exact EFX Menu Number for Four Agents and Six Goods | [`Matthew-Eucaristo/k4-six-goods-efx-menu-number`](https://github.com/Matthew-Eucaristo/k4-six-goods-efx-menu-number) |
| [`kneser-graph-tameness-classification`](problems/kneser-graph-tameness-classification/) | Complete Classification of Tame and Strongly Tame Kneser Graphs ($2k + 1 \le n \le 3k - 2$) | [`Matthew-Eucaristo/kneser-graph-tameness-classification`](https://github.com/Matthew-Eucaristo/kneser-graph-tameness-classification) |
| [`line-graph-randic-two-ninths-bound`](problems/line-graph-randic-two-ninths-bound/) | Simple-Graph Counterexamples and a $2/9$ Upper Bound for the Claw-Free Randic Problem (`arXiv:2612.04870`) | [`Matthew-Eucaristo/line-graph-randic-two-ninths-bound`](https://github.com/Matthew-Eucaristo/line-graph-randic-two-ninths-bound) |
| [`litt-two-reversals`](problems/litt-two-reversals/) | Two changes of lead in Litt’s game ([arXiv:2612.29309](https://arxiv.org/abs/2612.29309)) | [Proof Index](https://matthew-eucaristo.github.io/math-problems/#litt-two-reversals) |
| [`mesh-pattern-fibers`](problems/mesh-pattern-fibers/) | Threshold series and occurrence-preserving bijections ([arXiv:2612.02532](https://arxiv.org/abs/2612.02532)) | — |
| [`non-overlapping-unidomination-thresholds`](problems/non-overlapping-unidomination-thresholds/) | Sharp Complexity Thresholds for Non-Overlapping Uni-Domination | [`Matthew-Eucaristo/non-overlapping-unidomination-thresholds`](https://github.com/Matthew-Eucaristo/non-overlapping-unidomination-thresholds) |
| [`one-joined-path-trees-classification`](problems/one-joined-path-trees-classification/) | Complete Classification of Trees Formed by $1$-Joining Labeled Paths (`arXiv:2611.34794`) | [`Matthew-Eucaristo/one-joined-path-trees-classification`](https://github.com/Matthew-Eucaristo/one-joined-path-trees-classification) |
| [`oriented-weak-coloring-gap`](problems/oriented-weak-coloring-gap/) | Unbounded Gap Between Oriented Weak Coloring Numbers and Complete $k=1$ Resolution (`arXiv:2611.33681`) | [`Matthew-Eucaristo/oriented-weak-coloring-gap`](https://github.com/Matthew-Eucaristo/oriented-weak-coloring-gap) |
| [`ornamentation-lattice-min-chains`](problems/ornamentation-lattice-min-chains/) | Minimum Number of Maximum-Length Chains in Ornamentation Lattices (`arXiv:2611.39188`) | [`Matthew-Eucaristo/ornamentation-lattice-min-chains`](https://github.com/Matthew-Eucaristo/ornamentation-lattice-min-chains) |
| [`perfect-code-edge-repair-bounds`](problems/perfect-code-edge-repair-bounds/) | Perfect Code Edge Repair Bounds | [`Matthew-Eucaristo/perfect-code-edge-repair-bounds`](https://github.com/Matthew-Eucaristo/perfect-code-edge-repair-bounds) |
| [`permutohedron-nmp-failure-thresholds`](problems/permutohedron-nmp-failure-thresholds/) | Failure Thresholds for the Normalized Matching Property on the Permutohedron Face Lattice (`arXiv:2611.34537`) | [`Matthew-Eucaristo/permutohedron-nmp-failure-thresholds`](https://github.com/Matthew-Eucaristo/permutohedron-nmp-failure-thresholds) |
| [`picf-nondegenerate`](problems/picf-nondegenerate/) | Non-degenerate periodic integer continued fractions of √m exist for every period length | [`Matthew-Eucaristo/picf-nondegenerate`](https://github.com/Matthew-Eucaristo/picf-nondegenerate) |
| [`pisano-defective-moduli`](problems/pisano-defective-moduli/) | Which moduli miss Fibonacci block differences? ([arXiv:2612.29266](https://arxiv.org/abs/2612.29266)) | [Proof Index](https://matthew-eucaristo.github.io/math-problems/#pisano-defective-moduli) |
| [`pyranim-isomorphism-collision-limit`](problems/pyranim-isomorphism-collision-limit/) | Collision Probability Limit for Random Pyranim / Dyck-Path Isomorphisms (`arXiv:2611.16153`) | [`Matthew-Eucaristo/pyranim-isomorphism-collision-limit`](https://github.com/Matthew-Eucaristo/pyranim-isomorphism-collision-limit) |
| [`reversible-threshold-conversion-bounds`](problems/reversible-threshold-conversion-bounds/) | Universal Lower Bounds and Tree Characterizations for Minimum Conversion Sets of $f$-Reversible Processes | [`Matthew-Eucaristo/reversible-threshold-conversion-bounds`](https://github.com/Matthew-Eucaristo/reversible-threshold-conversion-bounds) |
| [`strong-2kernel-split-digraphs`](problems/strong-2kernel-split-digraphs/) | Counterexamples to the Strong 2-Kernel Half-Bound for Split Digraphs | [`Matthew-Eucaristo/strong-2kernel-split-digraphs`](https://github.com/Matthew-Eucaristo/strong-2kernel-split-digraphs) |
| [`subtraction-game-minimum-set-disproof`](problems/subtraction-game-minimum-set-disproof/) | Disproof of the Minimum Subtraction-Set Conjecture and Exact Characterization | [`Matthew-Eucaristo/subtraction-game-minimum-set-disproof`](https://github.com/Matthew-Eucaristo/subtraction-game-minimum-set-disproof) |
| [`threshold-distance-two-level-inertia`](problems/threshold-distance-two-level-inertia/) | Positive Distance Eigenvalues of Two-Level Threshold Graphs | [`Matthew-Eucaristo/threshold-distance-two-level-inertia`](https://github.com/Matthew-Eucaristo/threshold-distance-two-level-inertia) |
| [`unicyclic-sqrt-spectral-radius-degrees`](problems/unicyclic-sqrt-spectral-radius-degrees/) | Square-Root Spectral Radii and Maximum Degrees of Unicyclic Graphs (`arXiv:2611.28588`) | [`Matthew-Eucaristo/unicyclic-sqrt-spectral-radius-degrees`](https://github.com/Matthew-Eucaristo/unicyclic-sqrt-spectral-radius-degrees) |
| [`unipolar-cover-complexity`](problems/unipolar-cover-complexity/) | Complexity and Chromatic Bounds for Unipolar and Co-Unipolar Graph Covers | [`Matthew-Eucaristo/unipolar-cover-complexity`](https://github.com/Matthew-Eucaristo/unipolar-cover-complexity) |
| [`universal-efx-draft-classification`](problems/universal-efx-draft-classification/) | Complete Classification of Maximal Universal EFX Drafts on $K_n$ (`arXiv:2611.41596`) | [`Matthew-Eucaristo/universal-efx-draft-classification`](https://github.com/Matthew-Eucaristo/universal-efx-draft-classification) |
| [`vincular-13-24-24-13`](problems/vincular-13-24-24-13/) | Wilf-equivalence of the vincular patterns 13-24 and 24-13 | [`Matthew-Eucaristo/vincular-13-24-24-13`](https://github.com/Matthew-Eucaristo/vincular-13-24-24-13) |
| [`vincular-integrality`](problems/vincular-integrality/) | An integrality test for open patterns ([arXiv:2612.05763](https://arxiv.org/abs/2612.05763)) | [Proof Index](https://matthew-eucaristo.github.io/math-problems/#vincular-integrality) |
| [`weighted-spinal-tree-fiedler-extrema`](problems/weighted-spinal-tree-fiedler-extrema/) | Negative Resolution of Diametral Fiedler Extrema for Weighted Spinal Trees | [`Matthew-Eucaristo/weighted-spinal-tree-fiedler-extrema`](https://github.com/Matthew-Eucaristo/weighted-spinal-tree-fiedler-extrema) |
| [`well-ve-covered-girth-eight`](problems/well-ve-covered-girth-eight/) | No well-ve-covered graph with minimum degree ≥ 2 has girth 8 | [`Matthew-Eucaristo/well-ve-covered-girth-eight`](https://github.com/Matthew-Eucaristo/well-ve-covered-girth-eight) |

## Adding or updating a problem

1. Put the complete artifact in `problems/<problem-slug>/`.
2. State precisely what is proved, what is machine-checked, what is only computational evidence, and what remains open in that directory's README.
3. Add or update the row in the index above.
4. Run the artifact's own verification command before committing when practical.

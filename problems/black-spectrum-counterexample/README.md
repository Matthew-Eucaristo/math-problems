# The dodecahedron refutes the black-spectrum conjecture for cubic graphs

**Claim.** Conjecture 4.1 of R.-X. Hao, Y. Luo, E. Máčajová, *2-quasi-bisections of subcubic
graphs*, [arXiv:2612.10042v1](https://arxiv.org/abs/2612.10042), is false. The smallest
counterexamples have 20 vertices; one of them is the dodecahedron, another is the
Desargues graph.

A 2-colouring of a graph is *valid* if every monochromatic component has at most two
vertices; the *black spectrum* SB(G) is the set of black-class sizes of valid colourings.

> **Conjecture 4.1.** Let G be a connected cubic graph on n vertices. Then the black
> spectrum of G is an interval of integers possibly with n/2 deleted. Moreover, if n/2 is
> deleted, then G has no perfect matching or is the Petersen graph.

**Result.** For the dodecahedron D (n = 20), SB(D) = {8, 10, 12}. The values 9 and 11 are
missing and neither equals n/2 = 10, so SB(D) is not an interval with at most n/2 deleted.
There is a short hand proof (double counting over the 12 pentagonal faces) in
[PROOF.md](PROOF.md), a kernel-checked Lean 4 proof, and two independent Python
enumerations.

Only the first sentence of the conjecture is refuted. No counterexample to the second
sentence (n/2 missing implies no perfect matching or Petersen) was found.

## Exhaustive search

All connected cubic graphs on up to 22 vertices (generated with nauty `geng -c -d3 -D3`),
spectrum computed by `search/spec.cpp`:

| n  | graphs    | violate "interval minus n/2" | n/2 missing |
|----|-----------|------------------------------|-------------|
| 4–8 | 8        | 0                            | 0 |
| 10 | 19        | 0                            | 1 (Petersen) |
| 12 | 85        | 0                            | 0 |
| 14 | 509       | 0                            | 0 |
| 16 | 4 060     | 0                            | 0 |
| 18 | 41 301    | 0                            | 0 |
| 20 | 510 489   | **18**, all with SB = {8, 10, 12} | 0 |
| 22 | 7 319 447 | 0                            | 1 (no perfect matching) |

The 18 graphs on 20 vertices are in `data/counterexamples_n20.g6` (graph6). They include
the dodecahedron and the Desargues graph; 4 are bipartite, 4 are planar. The n = 22 row
comes from the C++ search only; it was not re-checked by a second implementation.

The proof index also checks `BlackSpectrum.refutation` with Lean 4.37.1 from the problem directory using `lean -DwarningAsError=true lean/Dodecahedron.lean`. It combines cubicity, reachability from zero and failure of the interval assertion. The separate midpoint implication is outside this result.

## Reproduce

```
python3 verify.py            # ~5 s, standard library only
python3 -m pytest -q         # 10 tests
cd lean && lake build        # Lean 4.22.0, no Mathlib, ~4 min (kernel-checked search)
```

`lake build` prints the axioms used: `black_spectrum_components` (literal component definition), `validComp_iff_valid`,
`black_spectrum` and `counterexample` depend only on
`propext`, `Classical.choice`, `Quot.sound`. The file contains no `sorry`, `admit`,
`native_decide`, `unsafe` or custom axioms.

Exhaustive search (needs nauty and g++):

```
cd search && g++ -O2 -o spec spec.cpp
nauty-geng -c -d3 -D3 -q 20 | ./spec     # prints the 18 violating graphs
./run.sh 22 8                             # n = 22 split over 8 processes
```

## Files

* `PROOF.md` – definitions, hand proof, and what is / is not machine-checked.
* `verify.py`, `test_verify.py` – independent Python verification.
* `lean/Dodecahedron.lean` – Lean 4 proof that SB(dodecahedron) = {8, 10, 12}.
* `search/spec.cpp` – exhaustive spectrum search over graph6 input.
* `data/counterexamples_n20.g6` – all 18 counterexamples on 20 vertices.

## Gaps

* Lean states the result with the literal component definition (`ValidComp`) and proves it
  equivalent to the local criterion used by the search (`validComp_iff_valid`). Colourings
  are functions `Nat → Bool` on vertices `0..19`; the graph is a concrete edge list, not a
  Mathlib `SimpleGraph`.
* Lean covers the dodecahedron only; the other 17 graphs and the exhaustiveness claims rest
  on the C++/Python computations.
* The paper was read from the arXiv v1 PDF; the authors have not been contacted.

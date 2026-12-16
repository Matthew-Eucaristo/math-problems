# Forests are edge indifferent over F_3

This repository answers Question 1 of

> *Algebraic Positive Definiteness and Pressing Sequences*, [arXiv:2612.12450](https://arxiv.org/abs/2612.12450), Section "Open Problems":
> **Are all acyclic graphs edge indifferent over F_3?**

**Answer: yes.** Every finite acyclic graph is edge indifferent over F_3. Together with
Proposition "No simple graph with a cycle is edge indifferent over F_3" of the paper, a finite
simple graph is edge indifferent over F_3 if and only if it is acyclic.

The argument is a short switching (gauge) argument; see [PROOF.md](PROOF.md). The statement for
forests is fully formalized in Lean 4 with Mathlib
([F3ForestEdgeIndifference/Basic.lean](F3ForestEdgeIndifference/Basic.lean)).

## Statement

Definitions as in the paper. An F-graph is a symmetric map `G : V × V → F`; a vertex `v` is
positive if `G(v,v)` is a nonzero square; pressing a positive `v` gives
`G_(v)(x,y) = G(x,y) − G(x,v)G(y,v)/G(v,v)`; a pressing sequence is successful if it ends in the
zero graph. A simple graph Γ is edge indifferent over F_q if any two F_q-graphs with support
graph Γ and the same vertex colours have the same set of successful pressing sequences.

**Theorem.** Let Γ be a finite forest and let `G`, `G'` be F_3-graphs with support graph Γ and
equal vertex colours. Then `G` and `G'` have the same successful pressing sequences.

**Generalization (any field).** If `G`, `G'` over a field F vanish off the edges of a finite
forest, agree on the diagonal, and `G'(e) = ±G(e)` on every edge, then they have the same
successful pressing sequences. This is the "sign indifference" of the paper's remark after
Proposition "Special Sigma Indifferent"; over F_3 it is edge indifference.

## What is verified, and how

| Claim | Evidence |
|---|---|
| Forests are edge indifferent over F_3 (all finite forests, all colourings, all sequences) | Lean 4 theorem `EdgeIndifference.forest_edge_indifferent_F3`, axioms `propext, Classical.choice, Quot.sound` only |
| Sign indifference of forests over every field | Lean 4 theorem `EdgeIndifference.forest_sign_indifferent` |
| Independent sanity check not using the proof idea | `verify.py`: brute force over all trees on ≤ 6 vertices (default), all 3^n vertex colourings, all 2^(n−1) edge colourings, all pressing sequences |
| The checker can detect failures | `verify.py` finds explicit witnesses for C_3, C_4, C_5; `test_verify.py` reproduces the 7-vertex example of Section 4 of the paper |

Not formalized here: the converse direction (graphs with a cycle are not edge indifferent), which
is a proposition of the paper and is only spot-checked on C_3, C_4, C_5 by `verify.py`.
The Lean statement is for a finite vertex type; pressing sequences are modelled as arbitrary
lists of vertices (a superset of the paper's sequences, since a pressed vertex has colour 0 and
cannot be pressed again).

## Reproduce

Lean (Lean 4.33.1, Mathlib v4.33.1):

```
lake exe cache get
lake build
```

`lake build` prints the `#print axioms` output for both main theorems. There is no `sorry`,
`admit`, `native_decide`, `unsafe` or custom axiom in the source.

Python (3.10+, `pip install networkx pytest`):

```
python3 verify.py        # trees on <= 6 vertices, ~25 s
python3 verify.py 7      # trees on <= 7 vertices, slower
python3 -m pytest -q test_verify.py   # ~2 min
```

## Scope

The result is elementary: the open question is resolved by observing that conjugation by a
diagonal ±1 matrix commutes with pressing and that all sign patterns on a forest are equivalent
under such conjugations. No claim beyond the statements above is made.

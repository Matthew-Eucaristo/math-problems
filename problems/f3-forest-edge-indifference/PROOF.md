# Proof

Notation as in arXiv:2612.12450. Let F be a field, V a finite set, and `G : V × V → F` an
F-graph.

## 1. Switching commutes with pressing

For `d : V → {1, −1} ⊆ F` define the switched graph `G^d(x,y) = d(x) d(y) G(x,y)`
(in matrix terms `G^d = D G D` with `D = diag(d)`).

**Lemma 1.** `G^d(v,v) = G(v,v)` for every `v`, and if `v` is positive then
`(G^d)_(v) = (G_(v))^d`.

*Proof.* `d(v)^2 = 1` gives the first claim. For the second,

    (G^d)_(v)(x,y) = d(x)d(y)G(x,y) − d(x)d(v)G(x,v) · d(y)d(v)G(y,v) / G(v,v)
                   = d(x)d(y) ( G(x,y) − G(x,v)G(y,v)/G(v,v) ).  ∎

**Corollary 2.** `G` and `G^d` have the same pressing sequences and the same successful pressing
sequences.

*Proof.* Induction on the length of the sequence, using Lemma 1: after pressing `v_1, …, v_i` the
two graphs are again related by switching with the same `d`, so they have the same vertex colours
(hence the same positive vertices), and one is the zero graph iff the other is. ∎

## 2. On a forest all sign patterns are switching equivalent

**Lemma 3.** Let Γ be a finite forest and `r : E(Γ) → {1, −1}`. Then there is
`d : V → {1, −1}` with `d(x) d(y) = r(xy)` for every edge `xy`.

*Proof.* Induction on `|E(Γ)|`. If Γ has no edges take `d ≡ 1`. Otherwise pick an edge `ab`; it
is a bridge, so `a` and `b` lie in different components of `Γ − ab`. By induction there is `d`
for `Γ − ab`. Let `c = r(ab) d(a) d(b) ∈ {1, −1}` and multiply `d` by `c` on the component of `b`
in `Γ − ab`. Edges of `Γ − ab` have both ends in the same component, so their products are
unchanged (`c^2 = 1`), and the new product on `ab` is `c d(a) d(b) = r(ab)`. ∎

## 3. Theorem

**Theorem.** Let Γ be a finite forest, and let `G, G'` be F-graphs that vanish off the edges of
Γ, have the same vertex colours, and satisfy `G'(e) = ±G(e)` for every edge `e` of Γ. Then `G`
and `G'` have the same successful pressing sequences.

*Proof.* Put `r(e) = 1` if `G'(e) = G(e)` and `r(e) = −1` otherwise. Lemma 3 gives `d` with
`G' = G^d`, and Corollary 2 finishes. ∎

**Corollary (Question 1 of arXiv:2612.12450).** Every finite acyclic graph is edge indifferent
over F_3.

*Proof.* The nonzero elements of F_3 are `±1`, so any two F_3-graphs with support Γ satisfy
`G'(e) = ±G(e)` on every edge. ∎

Combined with the paper's proposition that no graph containing a cycle is edge indifferent over
F_3: a finite simple graph is edge indifferent over F_3 iff it is acyclic.

## Remarks

* Corollary 2 holds for every graph, so for a connected graph Γ with `m` edges and `n` vertices
  the set of successful pressing sequences over F_3 (for fixed vertex colours) depends only on the
  switching class of the edge signs, of which there are `2^(m−n+1)`.
* The 7-vertex example in Section 4 of the paper is consistent with this: its two edge colourings
  differ on one edge of the triangle `{1,2,5}` and are not switching equivalent.

## Lean correspondence

| Text | `F3ForestEdgeIndifference/Basic.lean` |
|---|---|
| Lemma 1 | `press_switch`, `positive_switch` |
| Corollary 2 | `isPressing_switch`, `pressAll_switch`, `successful_switch` |
| Lemma 3 | `exists_potential` |
| Theorem | `forest_sign_indifferent` |
| Corollary | `forest_edge_indifferent_F3` |

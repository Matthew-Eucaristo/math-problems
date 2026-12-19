/-!
# The dodecahedron refutes the black-spectrum conjecture (arXiv:2612.10042, Conjecture 4.1)

Pure Lean 4 core, no Mathlib. Every finite check is done by the kernel (`decide +kernel`);
no `sorry`, `native_decide`, `unsafe` or extra axioms.

Vertices are the naturals `0, …, 19`. A colouring is `c : Nat → Bool` (`true` = black);
only its values on `0, …, 19` matter.
-/

namespace BlackSpectrum

/-- Edge list of the dodecahedron (networkx `dodecahedral_graph` labelling). -/
def edges : List (Nat × Nat) :=
  [(0, 1), (0, 10), (0, 19), (1, 2), (1, 8), (2, 3), (2, 6), (3, 4), (3, 19), (4, 5),
   (4, 17), (5, 6), (5, 15), (6, 7), (7, 8), (7, 14), (8, 9), (9, 10), (9, 13), (10, 11),
   (11, 12), (11, 18), (12, 13), (12, 16), (13, 14), (14, 15), (15, 16), (16, 17),
   (17, 18), (18, 19)]

/-- Adjacency, as a Boolean. -/
def adjB (u v : Nat) : Bool := edges.contains (u, v) || edges.contains (v, u)

/-- Adjacency. -/
def Adj (u v : Nat) : Prop := adjB u v = true

/-- Neighbours of `v`. -/
def nbrs (v : Nat) : List Nat := (List.range 20).filter (adjB v)

/-- A colouring is *valid* if no vertex has two distinct neighbours of its own colour.
This is equivalent to "every monochromatic component has at most two vertices":
a connected graph on at least three vertices has a vertex of degree at least two. -/
def Valid (c : Nat → Bool) : Prop :=
  ∀ v u w : Nat, Adj v u → Adj v w → u ≠ w → ¬ (c u = c v ∧ c w = c v)

/-- Number of black vertices. -/
def black (c : Nat → Bool) : Nat := ((List.range 20).map c).count true

/-! ## Basic facts about the graph -/

theorem edges_in_range : ∀ e ∈ edges, e.1 < e.2 ∧ e.2 < 20 := by decide +kernel

theorem cubic : ∀ v ∈ List.range 20, (nbrs v).length = 3 := by decide +kernel

/-- `0 - 1 - 2 - … - 19` is a Hamiltonian path, so the graph is connected. -/
theorem hamiltonian_path : ∀ i ∈ List.range 19, adjB i (i + 1) = true := by decide +kernel

/-- An explicit perfect matching. -/
def matching : List (Nat × Nat) :=
  [(0, 1), (2, 3), (4, 5), (6, 7), (8, 9), (10, 11), (12, 13), (14, 15), (16, 17), (18, 19)]

theorem matching_perfect :
    (∀ e ∈ matching, e ∈ edges) ∧
    (∀ v ∈ List.range 20, (matching.filter fun e => e.1 == v || e.2 == v).length = 1) := by
  decide +kernel

/-! ## Exhaustive search over colourings, as lists of Booleans -/

/-- Triples `(v, u, w)` with `u ≠ w` both adjacent to `v`. -/
def triples : List (Nat × Nat × Nat) :=
  (List.range 20).flatMap fun v =>
    (nbrs v).flatMap fun u => ((nbrs v).filter (· != u)).map fun w => (v, u, w)

/-- Triple `t` is monochromatic in the partial colouring `l`. -/
def bad (l : List Bool) (t : Nat × Nat × Nat) : Bool :=
  match l[t.1]?, l[t.2.1]?, l[t.2.2]? with
  | some a, some b, some d => b == a && d == a
  | _, _, _ => false

/-- Triples whose largest vertex is `i`; these become decided when vertex `i` is coloured. -/
def triplesAt (i : Nat) : List (Nat × Nat × Nat) :=
  triples.filter fun t => max t.1 (max t.2.1 t.2.2) == i

/-- Depth-first search. `pre` colours vertices `0, …, pre.length - 1`; `k` vertices remain.
Returns `true` iff every valid completion has a black count in `{8, 10, 12}`. -/
def search : Nat → List Bool → Bool
  | 0, pre => triples.any (bad pre) || [8, 10, 12].contains (pre.count true)
  | k + 1, pre =>
    (triplesAt (pre.length - 1)).any (bad pre) ||
      (search k (pre ++ [false]) && search k (pre ++ [true]))

theorem bad_append (pre suf : List Bool) (t : Nat × Nat × Nat) (h : bad pre t = true) :
    bad (pre ++ suf) t = true := by
  unfold bad at h ⊢
  split at h
  · next a b d ha hb hd =>
    rw [List.getElem?_append_left (List.getElem?_eq_some_iff.1 ha).1,
      List.getElem?_append_left (List.getElem?_eq_some_iff.1 hb).1,
      List.getElem?_append_left (List.getElem?_eq_some_iff.1 hd).1, ha, hb, hd]
    exact h
  · exact absurd h (by simp)

theorem search_sound : ∀ (k : Nat) (pre suf : List Bool), search k pre = true →
    suf.length = k → triples.any (bad (pre ++ suf)) = false →
    [8, 10, 12].contains ((pre ++ suf).count true) = true := by
  intro k
  induction k with
  | zero =>
    intro pre suf h hl hv
    have : suf = [] := List.length_eq_zero_iff.1 hl
    subst this
    simp only [List.append_nil] at hv ⊢
    simp only [search, Bool.or_eq_true] at h
    rcases h with h | h
    · rw [hv] at h; exact absurd h (by simp)
    · exact h
  | succ k ih =>
    intro pre suf h hl hv
    simp only [search, Bool.or_eq_true, Bool.and_eq_true] at h
    rcases h with h | ⟨h0, h1⟩
    · exfalso
      rw [List.any_eq_true] at h
      obtain ⟨t, ht, hb⟩ := h
      have ht' : t ∈ triples := (List.mem_filter.1 ht).1
      have : triples.any (bad (pre ++ suf)) = true :=
        List.any_eq_true.2 ⟨t, ht', bad_append pre suf t hb⟩
      rw [hv] at this; exact absurd this (by simp)
    · cases suf with
      | nil => simp at hl
      | cons b suf =>
        have hl' : suf.length = k := by simpa using hl
        have e : pre ++ b :: suf = (pre ++ [b]) ++ suf := by simp
        rw [e] at hv ⊢
        cases b
        · exact ih _ _ h0 hl' hv
        · exact ih _ _ h1 hl' hv

theorem search_ok : search 20 [] = true := by decide +kernel

theorem triples_good : ∀ t ∈ triples,
    t.1 < 20 ∧ t.2.1 < 20 ∧ t.2.2 < 20 ∧ adjB t.1 t.2.1 = true ∧ adjB t.1 t.2.2 = true ∧
      t.2.1 ≠ t.2.2 := by
  decide +kernel

/-! ## Main results -/

theorem getElem?_colouring (c : Nat → Bool) (i : Nat) (h : i < 20) :
    ((List.range 20).map c)[i]? = some (c i) := by
  rw [List.getElem?_map, List.getElem?_range h]; rfl

/-- Every valid colouring of the dodecahedron has 8, 10 or 12 black vertices. -/
theorem black_mem (c : Nat → Bool) (hc : Valid c) : black c = 8 ∨ black c = 10 ∨ black c = 12 := by
  have hv : triples.any (bad ((List.range 20).map c)) = false := by
    cases hany : triples.any (bad ((List.range 20).map c)) with
    | false => rfl
    | true =>
      exfalso
      obtain ⟨t, ht, hb⟩ := List.any_eq_true.1 hany
      obtain ⟨h1, h2, h3, a1, a2, hne⟩ := triples_good t ht
      unfold bad at hb
      rw [getElem?_colouring c _ h1, getElem?_colouring c _ h2, getElem?_colouring c _ h3] at hb
      simp only [Bool.and_eq_true, beq_iff_eq] at hb
      exact hc t.1 t.2.1 t.2.2 a1 a2 hne hb
  have h := search_sound 20 [] ((List.range 20).map c) search_ok (by simp) (by simpa using hv)
  simp only [List.nil_append] at h
  unfold black
  generalize ((List.range 20).map c).count true = n at h
  have h' := List.contains_iff_mem.1 h
  simp only [List.mem_cons, List.not_mem_nil, or_false] at h'
  exact h'

/-- Colouring given by a list of black vertices. -/
def ofList (bl : List Nat) : Nat → Bool := fun v => bl.contains v

/-- Boolean validity check. -/
def validB (c : Nat → Bool) : Bool := !(triples.any (bad ((List.range 20).map c)))

theorem adj_lt (a b : Nat) (h : Adj a b) : a < 20 ∧ b < 20 := by
  unfold Adj adjB at h
  simp only [Bool.or_eq_true, List.contains_iff_mem] at h
  rcases h with h | h
  · have := edges_in_range _ h; simp at this; omega
  · have := edges_in_range _ h; simp at this; omega

theorem valid_of_validB (c : Nat → Bool) (h : validB c = true) : Valid c := by
  intro v u w hu hw hne ⟨e1, e2⟩
  have hu' := adj_lt v u hu
  have hw' := adj_lt v w hw
  have mu : u ∈ nbrs v := List.mem_filter.2 ⟨List.mem_range.2 hu'.2, hu⟩
  have mw : w ∈ nbrs v := List.mem_filter.2 ⟨List.mem_range.2 hw'.2, hw⟩
  have mt : (v, u, w) ∈ triples :=
    List.mem_flatMap.2 ⟨v, List.mem_range.2 hu'.1, List.mem_flatMap.2 ⟨u, mu,
      List.mem_map.2 ⟨w, List.mem_filter.2 ⟨mw, by simpa using fun e => hne e.symm⟩, rfl⟩⟩⟩
  have hb : bad ((List.range 20).map c) (v, u, w) = true := by
    unfold bad
    simp only
    rw [getElem?_colouring c _ hu'.1, getElem?_colouring c _ hu'.2,
      getElem?_colouring c _ hw'.2]
    simp [e1, e2]
  have : triples.any (bad ((List.range 20).map c)) = true := List.any_eq_true.2 ⟨_, mt, hb⟩
  unfold validB at h
  rw [this] at h
  exact absurd h (by decide)

def c8 : Nat → Bool := ofList [0, 3, 6, 8, 11, 13, 15, 17]
def c10 : Nat → Bool := ofList [0, 1, 3, 5, 6, 9, 11, 12, 14, 17]

theorem c8_valid : Valid c8 := valid_of_validB c8 (by decide +kernel)
theorem c8_black : black c8 = 8 := by decide +kernel
theorem c10_valid : Valid c10 := valid_of_validB c10 (by decide +kernel)
theorem c10_black : black c10 = 10 := by decide +kernel

/-- The complement of a valid colouring is valid. -/
theorem valid_compl (c : Nat → Bool) (hc : Valid c) : Valid (fun v => !c v) := by
  intro v u w hu hw hne ⟨e1, e2⟩
  exact hc v u w hu hw hne ⟨by simpa using e1, by simpa using e2⟩

theorem c12_valid : Valid (fun v => !c8 v) := valid_compl c8 c8_valid
theorem c12_black : black (fun v => !c8 v) = 12 := by decide +kernel

/-- **Main theorem.** The black spectrum of the dodecahedron is exactly `{8, 10, 12}`.
In particular it contains 8 and 10 but not 9, so it is not an interval of integers with
at most `n / 2 = 10` deleted, refuting Conjecture 4.1 of arXiv:2612.10042. -/
theorem black_spectrum (b : Nat) :
    (∃ c : Nat → Bool, Valid c ∧ black c = b) ↔ b = 8 ∨ b = 10 ∨ b = 12 := by
  constructor
  · rintro ⟨c, hc, rfl⟩
    exact black_mem c hc
  · rintro (rfl | rfl | rfl)
    · exact ⟨c8, c8_valid, c8_black⟩
    · exact ⟨c10, c10_valid, c10_black⟩
    · exact ⟨_, c12_valid, c12_black⟩

theorem counterexample :
    (∃ c, Valid c ∧ black c = 8) ∧ (¬ ∃ c, Valid c ∧ black c = 9) ∧
      (∃ c, Valid c ∧ black c = 10) := by
  refine ⟨(black_spectrum 8).2 (by decide), ?_, (black_spectrum 10).2 (by decide)⟩
  intro h
  have := (black_spectrum 9).1 h
  omega

/-! ## Literal definition: monochromatic components with at most two vertices -/

/-- `Reach c v x`: `x` lies in the monochromatic component of `v`, i.e. there is a walk
from `v` to `x` all of whose edges join vertices of the same colour. -/
inductive Reach (c : Nat → Bool) (v : Nat) : Nat → Prop
  | refl : Reach c v v
  | step {x y : Nat} : Reach c v x → Adj x y → c x = c y → Reach c v y

/-- Literal validity: every monochromatic component has at most two vertices, i.e. no
component contains three pairwise distinct vertices. -/
def ValidComp (c : Nat → Bool) : Prop :=
  ∀ v x y z : Nat, Reach c v x → Reach c v y → Reach c v z → x = y ∨ x = z ∨ y = z

theorem adj_symm {u v : Nat} (h : Adj u v) : Adj v u := by
  unfold Adj adjB at h ⊢
  rw [Bool.or_comm]; exact h

theorem adj_ne {u v : Nat} (h : Adj u v) : u ≠ v := by
  intro e
  subst e
  unfold Adj adjB at h
  simp only [Bool.or_self, List.contains_iff_mem] at h
  have := (edges_in_range _ h).1
  simp at this

/-- Under the local criterion, a component is contained in `{v} ∪ (same-coloured neighbours of v)`. -/
theorem reach_of_valid {c : Nat → Bool} (hc : Valid c) {v x : Nat} (h : Reach c v x) :
    x = v ∨ (Adj v x ∧ c x = c v) := by
  induction h with
  | refl => exact Or.inl rfl
  | @step x y _ hxy hcol ih =>
    rcases ih with rfl | ⟨hvx, hcx⟩
    · exact Or.inr ⟨hxy, hcol.symm⟩
    · refine Or.inl ?_
      apply Classical.byContradiction
      intro hne
      exact hc x v y (adj_symm hvx) hxy (fun e => hne e.symm) ⟨hcx.symm, hcol.symm⟩

/-- The literal component definition is equivalent to the local criterion. -/
theorem validComp_iff_valid (c : Nat → Bool) : ValidComp c ↔ Valid c := by
  constructor
  · intro h v u w hu hw hne ⟨e1, e2⟩
    have r0 : Reach c v v := Reach.refl
    have r1 : Reach c v u := Reach.step r0 hu e1.symm
    have r2 : Reach c v w := Reach.step r0 hw e2.symm
    rcases h v v u w r0 r1 r2 with e | e | e
    · exact adj_ne hu e
    · exact adj_ne hw e
    · exact hne e
  · intro hc v x y z hx hy hz
    have key : ∀ a b : Nat, (Adj v a ∧ c a = c v) → (Adj v b ∧ c b = c v) → a = b := by
      intro a b ha hb
      apply Classical.byContradiction
      intro hne
      exact hc v a b ha.1 hb.1 hne ⟨ha.2, hb.2⟩
    rcases reach_of_valid hc hx with rfl | hx'
    · rcases reach_of_valid hc hy with rfl | hy'
      · exact Or.inl rfl
      · rcases reach_of_valid hc hz with rfl | hz'
        · exact Or.inr (Or.inl rfl)
        · exact Or.inr (Or.inr (key _ _ hy' hz'))
    · rcases reach_of_valid hc hy with rfl | hy'
      · rcases reach_of_valid hc hz with rfl | hz'
        · exact Or.inr (Or.inr rfl)
        · exact Or.inr (Or.inl (key _ _ hx' hz'))
      · exact Or.inl (key _ _ hx' hy')

/-- **Main theorem, literal form.** With validity defined as "every monochromatic
component has at most two vertices", the black spectrum of the dodecahedron is `{8, 10, 12}`. -/
theorem black_spectrum_components (b : Nat) :
    (∃ c : Nat → Bool, ValidComp c ∧ black c = b) ↔ b = 8 ∨ b = 10 ∨ b = 12 := by
  rw [← black_spectrum b]
  constructor
  · rintro ⟨c, hc, hb⟩; exact ⟨c, (validComp_iff_valid c).1 hc, hb⟩
  · rintro ⟨c, hc, hb⟩; exact ⟨c, (validComp_iff_valid c).2 hc, hb⟩

theorem counterexample_components :
    (∃ c, ValidComp c ∧ black c = 8) ∧ (¬ ∃ c, ValidComp c ∧ black c = 9) ∧
      (∃ c, ValidComp c ∧ black c = 10) := by
  refine ⟨(black_spectrum_components 8).2 (by decide), ?_,
    (black_spectrum_components 10).2 (by decide)⟩
  intro h
  have := (black_spectrum_components 9).1 h
  omega

def intervalExceptMiddle :=
  ∀ a b d, (∃ c, ValidComp c ∧ black c = a) → (∃ c, ValidComp c ∧ black c = d) →
    a ≤ b → b ≤ d → 2*b ≠ 20 → ∃ c, ValidComp c ∧ black c = b

theorem refutation :
    (∀ v ∈ List.range 20, (nbrs v).length = 3) ∧
    (∀ v ∈ List.range 20, Reach (fun _ => true) 0 v) ∧ ¬intervalExceptMiddle := by
  refine ⟨cubic,?_,?_⟩
  · intro v hv
    induction v with
    | zero => exact .refl
    | succ i ih =>
      have hi : i + 1 < 20 := List.mem_range.mp hv
      exact .step (ih (List.mem_range.mpr (by omega)))
        (hamiltonian_path i (List.mem_range.mpr (by omega))) rfl
  · intro interval
    obtain ⟨h8,h9,h10⟩ := counterexample_components
    exact h9 (interval 8 9 10 h8 h10 (by decide) (by decide) (by decide))

end BlackSpectrum

#print axioms BlackSpectrum.refutation
#print axioms BlackSpectrum.black_spectrum
#print axioms BlackSpectrum.counterexample
#print axioms BlackSpectrum.cubic
#print axioms BlackSpectrum.hamiltonian_path
#print axioms BlackSpectrum.matching_perfect
#print axioms BlackSpectrum.validComp_iff_valid
#print axioms BlackSpectrum.black_spectrum_components
#print axioms BlackSpectrum.counterexample_components

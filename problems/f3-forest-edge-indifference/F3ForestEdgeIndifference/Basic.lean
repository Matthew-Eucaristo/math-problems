import Mathlib

set_option linter.style.header false

/-!
# Forests are edge indifferent over `𝔽₃`

Answer to Question 1 of arXiv:2612.12450 ("Algebraic Positive Definiteness and
Pressing Sequences"): every acyclic graph is edge indifferent over `𝔽₃`.

The definitions follow Sections 2 and 4 of the paper.  An `F`-graph on `V` is a
map `G : V → V → F` (symmetry is assumed where the paper needs it).
-/

namespace EdgeIndifference

variable {V : Type*} {F : Type*} [Field F]

/-- `a` is positive: a nonzero square. -/
def Positive (a : F) : Prop := a ≠ 0 ∧ IsSquare a

/-- Pressing the vertex `v`: `G_(v)(x,y) = G(x,y) - G(x,v) G(y,v) / G(v,v)`. -/
def press (G : V → V → F) (v : V) : V → V → F :=
  fun x y => G x y - G x v * G y v / G v v

/-- `σ` is a pressing sequence of `G`: each vertex is positive when it is pressed. -/
def IsPressing : (V → V → F) → List V → Prop
  | _, [] => True
  | G, v :: l => Positive (G v v) ∧ IsPressing (press G v) l

/-- The graph obtained by pressing the vertices of `σ` in order. -/
def pressAll : (V → V → F) → List V → V → V → F
  | G, [] => G
  | G, v :: l => pressAll (press G v) l

/-- `σ` is a successful pressing sequence: it is a pressing sequence ending in the zero graph. -/
def Successful (G : V → V → F) (σ : List V) : Prop :=
  IsPressing G σ ∧ ∀ x y, pressAll G σ x y = 0

/-- Switching `G` by a vertex function `d`: `(x,y) ↦ d x * d y * G x y`. -/
def switch (d : V → F) (G : V → V → F) : V → V → F :=
  fun x y => d x * d y * G x y

theorem press_switch (d : V → F) (hd : ∀ x, d x * d x = 1) (G : V → V → F) (v : V) :
    press (switch d G) v = switch d (press G v) := by
  funext x y
  have h1 : d x * d v * G x v * (d y * d v * G y v)
      = (d v * d v) * (d x * d y * (G x v * G y v)) := by ring
  simp only [press, switch]
  rw [h1, hd v, one_mul, one_mul, mul_div_assoc]
  ring

theorem positive_switch (d : V → F) (hd : ∀ x, d x * d x = 1) (G : V → V → F) (v : V) :
    Positive (switch d G v v) ↔ Positive (G v v) := by
  simp [switch, hd v]

theorem isPressing_switch (d : V → F) (hd : ∀ x, d x * d x = 1) (G : V → V → F)
    (σ : List V) : IsPressing (switch d G) σ ↔ IsPressing G σ := by
  induction σ generalizing G with
  | nil => simp [IsPressing]
  | cons v l ih =>
    simp only [IsPressing]
    rw [press_switch d hd, ih, positive_switch d hd]

theorem pressAll_switch (d : V → F) (hd : ∀ x, d x * d x = 1) (G : V → V → F)
    (σ : List V) : pressAll (switch d G) σ = switch d (pressAll G σ) := by
  induction σ generalizing G with
  | nil => rfl
  | cons v l ih =>
    simp only [pressAll]
    rw [press_switch d hd, ih]

/-- Switching by a `±1`-valued vertex function does not change which sequences are successful. -/
theorem successful_switch (d : V → F) (hd : ∀ x, d x * d x = 1) (G : V → V → F)
    (σ : List V) : Successful (switch d G) σ ↔ Successful G σ := by
  have hne : ∀ x, d x ≠ 0 := fun x h => by simpa [h] using hd x
  unfold Successful
  rw [isPressing_switch d hd, pressAll_switch d hd]
  simp [switch, hne]

/-- On a finite forest every `±1` edge weighting is a coboundary. -/
theorem exists_potential [Finite V] (Γ : SimpleGraph V) (hΓ : Γ.IsAcyclic) (r : V → V → F)
    (hsymm : ∀ x y, r x y = r y x)
    (hr : ∀ x y, Γ.Adj x y → r x y * r x y = 1) :
    ∃ d : V → F, (∀ x, d x * d x = 1) ∧ ∀ x y, Γ.Adj x y → d x * d y = r x y := by
  classical
  induction h : Γ.edgeSet.ncard generalizing Γ with
  | zero =>
    have he : Γ.edgeSet = ∅ := (Set.ncard_eq_zero (Set.toFinite _)).1 h
    have hbot : Γ = ⊥ := SimpleGraph.edgeSet_eq_empty.1 he
    subst hbot
    exact ⟨fun _ => 1, by simp, by simp⟩
  | succ n ih =>
    have hne : Γ.edgeSet.Nonempty := by
      rw [← Set.ncard_pos (Set.toFinite _)]; omega
    obtain ⟨e, he⟩ := hne
    induction e using Sym2.ind with
    | _ a b =>
    have hab : Γ.Adj a b := he
    set Γ' := Γ.deleteEdges {s(a, b)} with hΓ'
    have hle : Γ' ≤ Γ := SimpleGraph.deleteEdges_le _
    have hcard : Γ'.edgeSet.ncard = n := by
      rw [hΓ', SimpleGraph.edgeSet_deleteEdges, Set.ncard_sdiff_singleton_of_mem he]
      omega
    obtain ⟨d, hd1, hd2⟩ := ih Γ' (hΓ.anti hle) (fun x y hxy => hr x y (hle hxy)) hcard
    have hbridge : ¬ Γ'.Reachable a b := by
      have := (SimpleGraph.isAcyclic_iff_forall_adj_isBridge.1 hΓ) hab
      rw [SimpleGraph.isBridge_iff] at this
      exact this
    set c : F := r a b * (d a * d b) with hc
    have hcc : c * c = 1 := by
      rw [hc]
      calc r a b * (d a * d b) * (r a b * (d a * d b))
          = (r a b * r a b) * (d a * d a) * (d b * d b) := by ring
        _ = 1 := by rw [hr a b hab, hd1, hd1]; ring
    refine ⟨fun x => if Γ'.Reachable b x then c * d x else d x, ?_, ?_⟩
    · intro x
      by_cases hx : Γ'.Reachable b x
      · simp only [hx, if_true]
        calc c * d x * (c * d x) = (c * c) * (d x * d x) := by ring
          _ = 1 := by rw [hcc, hd1]; ring
      · simp only [hx, if_false]; exact hd1 x
    · intro x y hxy
      by_cases hxy' : Γ'.Adj x y
      · have hiff : Γ'.Reachable b x ↔ Γ'.Reachable b y :=
          ⟨fun h => h.trans hxy'.reachable, fun h => h.trans hxy'.symm.reachable⟩
        by_cases hx : Γ'.Reachable b x
        · have hy := hiff.1 hx
          simp only [hx, hy, if_true]
          calc c * d x * (c * d y) = (c * c) * (d x * d y) := by ring
            _ = r x y := by rw [hcc, hd2 x y hxy', one_mul]
        · have hy : ¬ Γ'.Reachable b y := fun h => hx (hiff.2 h)
          simp only [hx, hy, if_false]
          exact hd2 x y hxy'
      · -- the edge `xy` is the deleted edge `ab`
        have hs : s(x, y) = s(a, b) := by
          by_contra hne
          apply hxy'
          rw [hΓ', SimpleGraph.deleteEdges_adj]
          exact ⟨hxy, by simpa using hne⟩
        have hba : ¬ Γ'.Reachable b a := fun h => hbridge h.symm
        have hbb : Γ'.Reachable b b := SimpleGraph.Reachable.refl b
        have key : d a * (c * d b) = r a b := by
          rw [hc]
          calc d a * (r a b * (d a * d b) * d b)
              = r a b * (d a * d a) * (d b * d b) := by ring
            _ = r a b := by rw [hd1, hd1]; ring
        rcases Sym2.eq_iff.1 hs with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
        · simp only [hba, hbb, if_true, if_false]; exact key
        · simp only [hba, hbb, if_true, if_false]
          rw [hsymm, mul_comm]; exact key

/-- **Sign indifference of forests over any field.**  If `G` and `G'` have the same vertex
colours, vanish off the edges of a finite forest `Γ`, and differ on each edge of `Γ` at most by a
sign, then they have exactly the same successful pressing sequences. -/
theorem forest_sign_indifferent [Finite V] (Γ : SimpleGraph V) (hΓ : Γ.IsAcyclic)
    (G G' : V → V → F) (hG : ∀ x y, G x y = G y x) (hG' : ∀ x y, G' x y = G' y x)
    (hdiag : ∀ x, G' x x = G x x)
    (hoff : ∀ x y, x ≠ y → ¬ Γ.Adj x y → G x y = 0 ∧ G' x y = 0)
    (hsign : ∀ x y, Γ.Adj x y → G' x y = G x y ∨ G' x y = -G x y)
    (σ : List V) : Successful G' σ ↔ Successful G σ := by
  classical
  obtain ⟨d, hd1, hd2⟩ := exists_potential Γ hΓ
    (fun x y => if G' x y = G x y then (1 : F) else -1)
    (fun x y => by rw [hG x y, hG' x y])
    (fun x y _ => by split_ifs <;> simp)
  have hsw : G' = switch d G := by
    funext x y
    simp only [switch]
    by_cases hxy : x = y
    · subst hxy; rw [hd1, one_mul, hdiag]
    · by_cases hadj : Γ.Adj x y
      · rw [hd2 x y hadj]
        split_ifs with h
        · rw [h, one_mul]
        · rcases hsign x y hadj with h' | h'
          · exact absurd h' h
          · rw [h']; ring
      · obtain ⟨h0, h0'⟩ := hoff x y hxy hadj
        rw [h0, h0', mul_zero]
  rw [hsw]
  exact successful_switch d hd1 G σ

/-- **Answer to Question 1 of arXiv:2612.12450.**  Let `Γ` be a finite acyclic graph and let `G`,
`G'` be `𝔽₃`-graphs with support graph `Γ` and the same vertex colours.  Then `G` and `G'` have
exactly the same successful pressing sequences; i.e. `Γ` is edge indifferent over `𝔽₃`. -/
theorem forest_edge_indifferent_F3 [Finite V] (Γ : SimpleGraph V) (hΓ : Γ.IsAcyclic)
    (G G' : V → V → ZMod 3) (hG : ∀ x y, G x y = G y x) (hG' : ∀ x y, G' x y = G' y x)
    (hdiag : ∀ x, G' x x = G x x)
    (hsupp : ∀ x y, x ≠ y → (G x y ≠ 0 ↔ Γ.Adj x y))
    (hsupp' : ∀ x y, x ≠ y → (G' x y ≠ 0 ↔ Γ.Adj x y))
    (σ : List V) : Successful G' σ ↔ Successful G σ := by
  have key : ∀ a b : ZMod 3, a ≠ 0 → b ≠ 0 → b = a ∨ b = -a := by decide
  refine forest_sign_indifferent Γ hΓ G G' hG hG' hdiag ?_ ?_ σ
  · intro x y hxy hadj
    exact ⟨not_not.1 fun h => hadj ((hsupp x y hxy).1 h),
      not_not.1 fun h => hadj ((hsupp' x y hxy).1 h)⟩
  · intro x y hadj
    have hxy : x ≠ y := hadj.ne
    exact key _ _ ((hsupp x y hxy).2 hadj) ((hsupp' x y hxy).2 hadj)

end EdgeIndifference

#print axioms EdgeIndifference.forest_sign_indifferent
#print axioms EdgeIndifference.forest_edge_indifferent_F3

import Std

/-! Local switching argument in the permanent bound.
Rename the column assigned by a fixed matching to i as i. -/
namespace RowFactor
variable {α : Type}

def Bad (E : α → α → Prop) (u : α) := ∃ v, E u v ∧ ¬E v u
def Triple (E : α → α → Prop) (u v w : α) :=
  u ≠ v ∧ u ≠ w ∧ v ≠ w ∧
  ∀ x, x = u ∨ x = v ∨ x = w → E x u ∧ E x v ∧ E x w

def swapped (E : α → α → Prop) (u v : α) (x y : α) : Prop :=
  (y = u ∧ E x v) ∨ (y = v ∧ E x u) ∨ (y ≠ u ∧ y ≠ v ∧ E x y)

/-- Switch a matching on a reciprocal pair. Every row still has its loop. -/
theorem switch_ok {E : α → α → Prop} (loop : ∀ x, E x x)
    {u v : α} (a : E u v) (b : E v u) : ∀ x, swapped E u v x x := by
  intro x
  by_cases h : x = u
  · subst x; exact .inl ⟨rfl, a⟩
  by_cases g : x = v
  · subst x; exact .inr (.inl ⟨rfl, b⟩)
  exact .inr (.inr ⟨h, g, loop x⟩)

def Image (E : α → α → Prop) (u v w : α) :=
  (∀ x, swapped E u v x x) ∧ Bad (swapped E u v) w ∧
    swapped E u v w v ∧ swapped E u v v u

theorem turn {E : α → α → Prop} (loop : ∀ x, E x x)
    {u v w : α} (uw : u ≠ w) (vw : v ≠ w)
    (a : E u v) (b : E v u) (c : E w u) (no : ¬E v w) :
    Image E u v w := by
  have h : swapped E u v w v := .inr (.inl ⟨rfl,c⟩)
  have g : ¬swapped E u v v w := by
    unfold swapped
    grind
  exact ⟨switch_ok loop a b, ⟨v,h,g⟩, h, .inl ⟨rfl, loop _⟩⟩

theorem switch {E : α → α → Prop} (loop : ∀ x, E x x)
    {u v w : α} (uv : u ≠ v) (uw : u ≠ w) (vw : v ≠ w)
    (a : E u v) (b : E u w) (good : ¬Bad E u) (none : ¬Triple E u v w) :
    Image E u v w ∨ Image E u w v := by
  have vu : E v u := Classical.byContradiction fun no => good ⟨v,a,no⟩
  have wu : E w u := Classical.byContradiction fun no => good ⟨w,b,no⟩
  by_cases h : E v w
  · have no : ¬E w v := by
      intro wv
      apply none
      refine ⟨uv,uw,vw,?_⟩
      intro x hx
      rcases hx with rfl | rfl | rfl
      · exact ⟨loop _,a,b⟩
      · exact ⟨vu,loop _,h⟩
      · exact ⟨wu,wv,loop _⟩
    exact .inr (turn loop uv (Ne.symm vw) b wu vu no)
  exact .inl (turn loop uw vw a vu wu h)

theorem undo {E : α → α → Prop} {u v : α} (uv : u ≠ v) :
    swapped (swapped E u v) u v = E := by
  funext x y
  apply propext
  unfold swapped
  grind

/-- The inverse switch is indexed by two binary choices along the
non-loop walk w → v → u in the new matching. -/
theorem recover {E : α → α → Prop} {u v w : α} (uv : u ≠ v) (vw : v ≠ w)
    (h : Image E u v w) (pick : α → Bool → α)
    (covers : ∀ x y, x ≠ y → swapped E u v x y → ∃ b, pick x b = y) :
    ∃ i j, pick w i = v ∧ pick (pick w i) j = u ∧
      swapped (swapped E u v) (pick (pick w i) j) (pick w i) = E := by
  obtain ⟨i,hi⟩ := covers w v (Ne.symm vw) h.2.2.1
  obtain ⟨j,hj⟩ := covers v u (Ne.symm uv) h.2.2.2
  exact ⟨i,j,hi,by rw [hi,hj],by rw [hi,hj,undo uv]⟩

theorem incidence {full good bad : Nat} (partition : full ≤ good + bad)
    (four : good ≤ 4 * bad) : full ≤ 5 * bad := by omega

theorem small_perturbation : 2 * 201^60 < 3 * 200^60 := by decide

/-- After multiplying all entries by a common denominator, each row
has one heavy entry 201 and two light entries 200. -/
def weight (heavy j : Nat) : Nat := if heavy = j then 201 else 200
def perm3 (x y z : Nat) : Nat :=
  weight x 0 * (weight y 1 * weight z 2 + weight y 2 * weight z 1) +
  weight x 1 * (weight y 0 * weight z 2 + weight y 2 * weight z 0) +
  weight x 2 * (weight y 0 * weight z 1 + weight y 1 * weight z 0)

theorem triple_max : ∀ i j k : Fin 3, perm3 i j k ≤ perm3 0 1 2 := by decide
theorem triple_value : perm3 0 1 2 = 201^3 + 3 * 201 * 200^2 + 2 * 200^3 := by decide
theorem strict_odds : 201^2 * (201 * 200 + 200^2) > 200 * (201^3 + 201 * 200^2) := by decide

#print axioms switch
#print axioms recover
#print axioms incidence
#print axioms small_perturbation
#print axioms triple_max
#print axioms triple_value
#print axioms strict_odds
end RowFactor

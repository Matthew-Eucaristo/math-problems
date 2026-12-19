import Std

namespace Split

abbrev V := Fin 43
abbrev T (u : V) := u.val < 6

abbrev arc (x y : V) : Prop :=
  let i := x.val
  let j := y.val
  (i = 0 ∧ (j = 1 ∨ j = 2 ∨ j = 6)) ∨
  (i = 1 ∧ (j = 2 ∨ j = 7)) ∨
  (i = 2 ∧ (3 ≤ j ∧ j < 6 ∨ 8 ≤ j ∧ j < 22)) ∨
  (3 ≤ i ∧ i < 6 ∧ (j < 2 ∨ j = 3 + (i-2)%3 ∨
    (22 + 7*(i-3) ≤ j ∧ j < 29 + 7*(i-3)))) ∨
  (i = 6 ∧ 2 ≤ j ∧ j < 6)

instance (x y : V) : Decidable (arc x y) := by unfold arc; infer_instance

abbrev one (x y : V) := x = y ∨ arc x y
abbrev two (x y : V) := one x y ∨ ∃ z, arc x z ∧ arc z y

instance (x y : V) : Decidable (two x y) := by unfold two; infer_instance

def split (U : V → Prop) :=
  (∀ x y, U x → U y → x ≠ y → arc x y ∨ arc y x) ∧
  ∀ x y, ¬U x → ¬U y → ¬arc x y

def strong (U : V → Prop) (K : V → Bool) :=
  (∀ x y, K x → K y → ¬arc x y) ∧
  (∀ y, ∃ x, K x ∧ two x y) ∧
  ∀ y, U y → ∃ x, K x ∧ (one x y ∨ U x ∧ two x y)

def size (K : V → Bool) := ((List.finRange 43).filter K).length

set_option maxHeartbeats 4000000
set_option maxRecDepth 8000

theorem oriented : ∀ x y, arc x y → ¬arc y x := by decide +kernel
theorem incoming : ∀ y, ∃ x, arc x y := by decide +kernel
theorem partition : split T := by unfold split; decide +kernel

theorem unique {U} (h : split U) : U = T := by
  have h1 : U 1 := by
    apply Classical.byContradiction
    intro hn
    have d : U 7 := Classical.byContradiction fun hd => h.2 1 7 hn hd (by decide)
    have a : ¬ U 0 := fun ha => (by decide : ¬ (arc 0 7 ∨ arc 7 0))
      (h.1 0 7 ha d (by decide))
    exact h.2 0 1 a hn (by decide)
  have st : ∀ x, ¬T x → ¬U x := by
    intro x hx hu
    have ha := h.1 1 x h1 hu (by intro he; subst x; exact hx (by decide))
    have : x = 7 := (by decide +kernel : ∀ z, ¬T z → arc 1 z ∨ arc z 1 → z = 7) x hx ha
    subst x
    have b : ¬ U 2 := fun hb => (by decide : ¬ (arc 2 7 ∨ arc 7 2))
      (h.1 2 7 hb hu (by decide))
    have c : ¬ U 3 := fun hc => (by decide : ¬ (arc 3 7 ∨ arc 7 3))
      (h.1 3 7 hc hu (by decide))
    exact h.2 2 3 b c (by decide)
  funext x
  apply propext
  constructor
  · exact fun hu => Classical.byContradiction fun hn => st x hn hu
  · intro hx
    obtain ⟨y,hy,ha⟩ := (by decide +kernel : ∀ z, T z → ∃ y, ¬T y ∧ arc z y) x hx
    exact Classical.byContradiction fun hn => h.2 x y hn (st y hy) ha

def forced (t x : V) := decide (x = t ∨ (7 ≤ x.val ∧ ¬two t x))

theorem count : ∀ t, T t → two t 0 → two t 6 → 22 ≤ size (forced t) := by
  decide +kernel

theorem size_mono {A B : V → Bool} (h : ∀ x, A x → B x) : size A ≤ size B := by
  unfold size
  induction List.finRange 43 with
  | nil => exact Nat.le_refl _
  | cons a l ih =>
    have ha := h a
    simp only [List.filter_cons]
    split <;> split <;> simp_all <;> omega

theorem lower {K} (hk : strong T K) : 22 ≤ size K := by
  obtain ⟨t,ht,hit⟩ := hk.2.2 0 (by decide)
  have tt : T t := hit.elim ((by decide +kernel : ∀ z, one z 0 → T z) t) And.left
  have to0 : two t 0 := hit.elim Or.inl And.right
  have others : ∀ x, K x → x = t ∨ 7 ≤ x.val := by
    intro x hx
    exact (by decide +kernel : ∀ a b, T a → two a 0 → ¬arc a b → ¬arc b a →
      b = a ∨ 7 ≤ b.val) t x tt to0 (hk.1 t x ht hx) (hk.1 x t hx ht)
  have reach : ∀ x, K x ∨ two t x := by
    intro x
    obtain ⟨y,hy,hyx⟩ := hk.2.1 x
    rcases others y hy with e|hs
    · exact Or.inr (e ▸ hyx)
    · have e : y = x := by
        have no : ∀ b, ¬arc y b := by intro b; unfold arc; dsimp; omega
        rcases hyx with (he|ha)|⟨z,ha,_⟩
        · exact he
        · exact False.elim (no _ ha)
        · exact False.elim (no _ ha)
      exact Or.inl (e ▸ hy)
  have to6 : two t 6 := by
    rcases reach 6 with h|h
    · rcases others 6 h with he|he
      · exact Or.inl (Or.inl he.symm)
      · exact False.elim ((by decide : ¬7 ≤ (6 : V).val) he)
    · exact h
  apply Nat.le_trans (count t tt to0 to6)
  apply size_mono
  intro x hx
  unfold forced at hx
  rcases of_decide_eq_true hx with rfl|⟨_,hn⟩
  · exact ht
  · exact (reach x).resolve_right hn

theorem counterexample : (∀ x y, arc x y → ¬arc y x) ∧ (∀ y, ∃ x, arc x y) ∧
    split T ∧ ∀ U K, split U → strong U K → 43 < 2 * size K := by
  refine ⟨oriented,incoming,partition,?_⟩
  intro U K h hk
  rw [unique h] at hk
  have := lower hk
  omega

#print axioms counterexample
end Split

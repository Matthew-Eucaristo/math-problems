import Std

/-! Center profiles for unit-cost prescribed decreases in Roman domination.
P k d says that k centers attain original weight Γ + d. Set L = Γ - 2.
The graph interpretation and the reduction to this profile are in README.md.
-/
namespace RomanIncrements

def Optimal (P : Nat → Nat → Prop) (L : Nat) (C : Nat → Nat) : Prop :=
  (∀ k d, P k d → k > 0) ∧
  ∀ q, q ≤ L →
    (∃ k d, P k d ∧ 2*k + q ≤ L + 2 ∧ C q = q + d) ∧
    (∀ k d, P k d → 2*k + q ≤ L + 2 → C q ≤ q + d)

def Convex (L : Nat) (C : Nat → Nat) : Prop :=
  ∀ i, i + 2 ≤ L → C (i + 1) + C (i + 1) ≤ C i + C (i + 2)

variable {P : Nat → Nat → Prop} {C : Nat → Nat} {L : Nat}

theorem step_lower (h : Optimal P L C) (i : Nat) (hi : i < L) :
    C i + 1 ≤ C (i + 1) := by
  obtain ⟨k, d, hp, fit, cost⟩ := (h.2 (i + 1) hi).1
  have := (h.2 i (by omega)).2 k d hp (by omega)
  omega

theorem final_step (h : Optimal P (L+1) C) : C (L+1) = C L + 1 := by
  obtain ⟨k, d, hp, fit, cost⟩ := (h.2 L (by omega)).1
  have := (h.2 (L+1) (by omega)).2 k d hp (by omega)
  have := step_lower h L (by omega)
  omega

theorem propagate (h : Optimal P L C) (hc : Convex L C)
    (i : Nat) (hi : i < L) (step : C (i+1) = C i + 1) (zero : C 0 = 0) :
    C (i+1) = i+1 := by
  induction i with
  | zero => omega
  | succ i ih =>
    change C (i+2) = C (i+1) + 1 at step
    have := hc i hi
    have := step_lower h i (by omega)
    have := ih (by omega) (by omega)
    change C (i+2) = i+2
    omega

theorem convex_iff (h : Optimal P L C) (hl : 0 < L) (zero : C 0 = 0) :
    Convex L C ↔ P 1 0 := by
  constructor
  · intro hc
    cases L with
    | zero => omega
    | succ m =>
      have last := propagate h hc m (by omega) (final_step h) zero
      obtain ⟨k, d, hp, fit, cost⟩ := (h.2 (m+1) (by omega)).1
      have := h.1 k d hp
      have hk : k = 1 := by omega
      have hd : d = 0 := by omega
      exact hk ▸ hd ▸ hp
  · intro hp
    have exactCost : ∀ i, i ≤ L → C i = i := by
      intro i hi
      obtain ⟨k, d, _, _, cost⟩ := (h.2 i hi).1
      have := (h.2 i hi).2 1 0 hp (by omega)
      omega
    intro i hi
    rw [exactCost i (by omega), exactCost (i+1) (by omega), exactCost (i+2) hi]
    omega

#print axioms step_lower
#print axioms final_step
#print axioms convex_iff
end RomanIncrements

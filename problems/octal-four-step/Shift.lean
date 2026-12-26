import Std

namespace OctalShift

-- Replies in the short-game order. B represents the finite barrier list.
-- P n is n copies of D. Left options of P (n+1) all have value P n.
theorem bound {G : Type} (le : G → G → Prop) (B : G → Prop)
    (R : G → G → Prop) (P : Nat → G)
    (base : ∀ b, B b → le (P 0) b ∧ ¬ le b (P 0))
    (order : ∀ n b, (¬ le b (P n)) →
      (∀ t, R b t → ¬ le t (P (n+1))) → le (P (n+1)) b)
    (reply : ∀ b, B b → ∀ t, t = b ∨ R b t →
      ∃ a, B a ∧ ∀ n, le (P n) a → ¬ le t (P (n+1))) :
    ∀ n b, B b → le (P n) b ∧ ¬ le b (P n) := by
  intro n
  induction n with
  | zero => exact base
  | succ n ih =>
    intro b hb
    have aux : ∀ t, t = b ∨ R b t → ¬ le t (P (n+1)) := by
      intro t ht
      obtain ⟨a, ha, step⟩ := reply b hb t ht
      exact step n (ih a ha).1
    exact ⟨order n b (ih b hb).2 (fun t ht => aux t (.inr ht)), aux b (.inl rfl)⟩

-- Reuse the previous four comparisons. For a split we can always
-- translate the longer component back by four.
theorem shiftSplit (h a b r : Nat) (hh : h ≥ 22)
    (hr : 1 ≤ r ∧ r ≤ 2) (sum : a+b+r = h+4) :
    (8 ≤ a-4 ∧ a-4 < h ∧ (a-4)+b+r = h) ∨
    (8 ≤ b-4 ∧ b-4 < h ∧ a+(b-4)+r = h) := by omega

theorem period (P : Nat → Prop) (base : ∀ i, 18 ≤ i → i < 22 → P i)
    (next : ∀ i, 18 ≤ i → P i → P (i+4)) :
    ∀ i, 18 ≤ i → P i := by
  intro i
  induction i using Nat.strongRecOn with
  | ind i ih =>
    intro hi
    by_cases small : i < 22
    · exact base i hi small
    have r := next (i-4) (by omega) (ih (i-4) (by omega) (by omega))
    rwa [Nat.sub_add_cancel (by omega : 4 ≤ i)] at r

theorem rankStep (h : Nat) (hh : 9 ≤ h) :
    (h+4-7)/2 = (h-7)/2 + 2 := by omega

#print axioms bound
#print axioms shiftSplit
#print axioms period
#print axioms rankStep
end OctalShift

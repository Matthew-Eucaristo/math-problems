import Std
namespace GapTail

-- After clearing common denominators: a/b bounds the sum of gap weights.
def Chain (a b : Nat) : Nat → Nat → List Nat → Prop
  | _, _, [] => True
  | j, c, x::xs => (j+1)*b*x ≤ a*c ∧ Chain a b (j+1) x xs

theorem total_bound (a b j c : Nat) (xs : List Nat)
    (h : Chain a b j c xs) :
    (j+1)*b*xs.sum ≤ a*(c+xs.sum) := by
  induction xs generalizing j c with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨step,tail⟩ := h
    have weak : (j+1)*b*xs.sum ≤ a*(x+xs.sum) := by
      have mono := Nat.mul_le_mul_right xs.sum
        (Nat.mul_le_mul_right b (show j+1 ≤ j+1+1 by omega))
      exact Nat.le_trans mono (ih _ _ tail)
    rw [List.sum_cons, Nat.mul_add, Nat.mul_add a c]
    exact Nat.add_le_add step weak

theorem certificate (a b r next : Nat) (rest : List Nat)
    (h : Chain a b (r+1) next rest) (_unit : a ≤ b) :
    ((r+2)*b-a)*rest.sum ≤ a*next := by
  have hb := total_bound a b _ _ _ h
  rw [Nat.mul_add a next] at hb
  rw [Nat.sub_mul]
  exact Nat.sub_le_iff_le_add.mpr hb

theorem uniform (a b r next : Nat) (rest : List Nat)
    (h : Chain a b (r+1) next rest) (unit : a ≤ b) (positive : 0 < b) :
    (r+1)*rest.sum ≤ next := by
  have hb := total_bound a b _ _ _ h
  have hx := Nat.le_trans hb (Nat.mul_le_mul_right _ unit)
  rw [Nat.mul_comm (r+1+1), Nat.mul_assoc] at hx
  have := Nat.le_of_mul_le_mul_left hx positive
  rw [Nat.succ_mul] at this
  omega

#print axioms total_bound
#print axioms certificate
#print axioms uniform
end GapTail

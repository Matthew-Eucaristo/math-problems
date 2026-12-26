import Std
namespace Profile

theorem grow (b d : Nat) (hb : 2 ≤ b) (hd : 3 ≤ d)
    (h : 2*d*d+1 < b^d) : 2*(d+1)*(d+1)+1 < b^(d+1) := by
  have h2 : 2*(d+1)*(d+1)+1 < 2*(2*d*d+1) := by
    obtain ⟨x,rfl⟩ := Nat.exists_eq_add_of_le hd
    grind
  rw [Nat.pow_succ]
  exact Nat.lt_trans h2 (by rw [Nat.mul_comm 2]; exact Nat.mul_lt_mul_of_lt_of_le h hb (by omega))

theorem exponential (b d : Nat) (h : (3 ≤ b ∧ 4 ≤ d) ∨ (2 ≤ b ∧ 8 ≤ d)) :
    2*d*d+1 < b^d := by
  induction d with
  | zero => omega
  | succ d ih =>
    by_cases e : d+1 = 4
    · have hb : 3 ≤ b := by omega
      rw [e]
      exact Nat.lt_of_lt_of_le (by decide : 2*4*4+1 < 3^4) (Nat.pow_le_pow_left hb _)
    by_cases e8 : d+1 = 8
    · have hb : 2 ≤ b := by omega
      rw [e8]
      exact Nat.lt_of_lt_of_le (by decide : 2*8*8+1 < 2^8) (Nat.pow_le_pow_left hb _)
    exact grow b d (by omega) (by omega) (ih (by omega))

theorem dominance (b m d productBound : Nat)
    (h : (3 ≤ b ∧ 4 ≤ d) ∨ (2 ≤ b ∧ 8 ≤ d))
    (hm : m ≤ 2*d) (hf : productBound ≤ d) :
    (m-1)*productBound+1 < b^d := by
  have e := Nat.mul_le_mul (show m-1 ≤ 2*d by omega) hf
  have := exponential b d h
  omega

theorem eight : 7 * (4*8) < (2^4-1) * (3*7) := by decide

#print axioms dominance
#print axioms eight
end Profile

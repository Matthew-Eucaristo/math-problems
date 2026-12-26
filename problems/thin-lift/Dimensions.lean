import Std

namespace Lift
def small (d : Nat) := (d-3)/2
def big (d : Nat) := (d-3+1)/2
def size (d k : Nat) := 2 + small d + (k-1)*(2+big d)

theorem span_budget {d a b : Nat} (hd : 3 ≤ d)
    (ha : small d ≤ a) (hb : big d ≤ b) : d+1 ≤ (2+a)+(2+b) := by
  unfold small at ha
  unfold big at hb
  omega

theorem optimal_for_pair_span {d k a b : Nat}
    (hab : a ≤ b) (h : d - 3 ≤ a + b) (hk : 2 ≤ k) :
    size d k ≤ 2 + a + (k - 1)*(2+b) := by
  have hb : big d ≤ b := by unfold big; omega
  have hh : small d + big d ≤ a + b := by unfold small big; omega
  have hmul := Nat.mul_le_mul_left (k - 2) (Nat.add_le_add_left hb 2)
  unfold size
  rw [show k-1 = k-2+1 by omega, Nat.add_mul, Nat.add_mul (k-2) 1]
  omega

theorem strict_saving {d k : Nat} (hd : 4 ≤ d) (hk : 2 ≤ k) :
    size d k < k * 2^(d-2) := by
  have h : d ≤ 2^(d-2) := by
    induction d with
    | zero => omega
    | succ d ih =>
      by_cases base : d+1 = 4
      · rw [base]; decide
      specialize ih (by omega)
      rw [show d+1-2 = d-2+1 by omega, Nat.pow_succ]
      omega
  have hb : 2 + big d ≤ d := by unfold big; omega
  have hs : 2 + small d < d := by unfold small; omega
  have hm := Nat.mul_le_mul_left (k-1) (Nat.le_trans hb h)
  have e : (k-1)*2^(d-2) + 2^(d-2) = k*2^(d-2) := by
    rw [← Nat.succ_mul, show (k-1).succ = k by omega]
  unfold size
  omega

-- In the six-part case the new example is below the paper's queried cutoff.
theorem below_cutoff {d : Nat} (hd : 5 ≤ d) :
    size d 6 + 1 < 3*2^(d-2) := by
  have h : 2*d-2 ≤ 2^(d-2) := by
    induction d with
    | zero => omega
    | succ d ih =>
      by_cases base : d+1 = 5
      · rw [base]; decide
      specialize ih (by omega)
      rw [show d+1-2 = d-2+1 by omega, Nat.pow_succ]
      omega
  by_cases e : d = 5
  · subst d; decide
  unfold size small big
  omega

#print axioms span_budget
#print axioms optimal_for_pair_span
#print axioms strict_saving
#print axioms below_cutoff
end Lift

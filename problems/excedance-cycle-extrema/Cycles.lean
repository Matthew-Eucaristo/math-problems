import Std

namespace CycleExtrema

/-- Counts of ascending and descending edges on one directed simple cycle. -/
def gap (a d : Nat) := (a - d) + (d - a)

theorem range_bound (a d : Nat) (ha : 0 < a) (hd : 0 < d) :
    (a+d)%2 ≤ gap a d ∧ gap a d ≤ a+d-2 := by
  unfold gap
  omega

theorem minimum_iff (a d : Nat) :
    gap a d = (a+d)%2 ↔ a ≤ d+1 ∧ d ≤ a+1 := by
  unfold gap
  omega

theorem maximum_iff (a d : Nat) (ha : 0 < a) (hd : 0 < d) :
    gap a d = a+d-2 ↔ a = 1 ∨ d = 1 := by
  unfold gap
  omega

/-- In a proper k-color order, each rise costs at least one color step,
and a fall can supply at most k-1. The two inequalities below are the
resulting constraints, multiplied through by k. -/
theorem color_bound (a d k : Nat) (hk : 0 < k)
    (ha : a+d ≤ k*a) (hd : a+d ≤ k*d) :
    gap a d + 2*((a+d+k-1)/k) ≤ a+d := by
  have ceil_le (u : Nat) (h : a+d ≤ k*u) : (a+d+k-1)/k ≤ u := by
    apply Nat.le_of_lt_succ
    rw [Nat.div_lt_iff_lt_mul hk, Nat.succ_mul, Nat.mul_comm u]
    omega
  have := ceil_le a ha
  have := ceil_le d hd
  unfold gap
  omega

/-- A repeated color on either short cycle cancels a two-step backtrack.
In a linear color order the two steps necessarily have opposite signs. -/
theorem cancel_backtrack (a d : Nat) : gap (a+1) (d+1) = gap a d := by
  unfold gap
  omega

theorem repeat_four (a d : Nat) (ha : 0 < a) (hd : 0 < d) (hm : a+d = 2) :
    gap (a+1) (d+1) = 0 := by
  rw [cancel_backtrack]
  unfold gap
  omega

theorem repeat_five (a d : Nat) (ha : 0 < a) (hd : 0 < d) (hm : a+d = 3) :
    gap (a+1) (d+1) = 1 := by
  rw [cancel_backtrack]
  unfold gap
  omega

#print axioms range_bound
#print axioms minimum_iff
#print axioms maximum_iff
#print axioms color_bound
#print axioms repeat_four
#print axioms repeat_five
end CycleExtrema

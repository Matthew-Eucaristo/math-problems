import Std
namespace Ignition

-- x is the scaled deficit multiplied by degree, b the scaled burning
-- neighbor count, r the degree times the scaled drying rate.
theorem forecast (x b r k : Nat) (hr : 0 < r) :
    (x - b + (r - 1)) / r ≤ k ↔ x ≤ b + k*r := by
  rw [← Nat.lt_succ_iff, Nat.div_lt_iff_lt_mul hr, Nat.succ_mul]
  omega

theorem zeroRate (x b k : Nat) : (x ≤ b + k*0 ↔ x ≤ b) := by simp

theorem advance (t u v r : Nat) (htu : t ≤ u) (huv : u ≤ v) :
    (u-t)*r + (v-u)*r = (v-t)*r := by
  rw [← Nat.add_mul]
  congr 1
  omega

theorem sameBatch (u r : Nat) : (u-u)*r = 0 := by simp

#print axioms forecast
#print axioms zeroRate
#print axioms advance
#print axioms sameBatch
end Ignition

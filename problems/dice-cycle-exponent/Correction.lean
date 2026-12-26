import Std

namespace Dice

/-- Low ranks 1,3,5 have multiplicities c,d,a. Ranks 2,4 have b,s-b. -/
theorem lowRanks (s k : Nat) (hs : 0 < s) (hk : k ≤ s*s) :
    ∃ a b c d : Nat, b ≤ s ∧ c+d+a = s ∧
      d*b + a*s = k ∧ b*c + (s-b)*(c+d) + k = s*s := by
  let a := k / s
  let b := k % s
  have hb : b < s := Nat.mod_lt k hs
  have hx : b + s*a = k := Nat.mod_add_div k s
  have ha : a ≤ s := by
    apply Nat.le_of_not_lt
    intro h
    have := Nat.mul_lt_mul_of_pos_left h hs
    omega
  have hsb : (s-b)+b = s := by omega
  by_cases h : a = s
  · have hz : b = 0 := by rw [h] at hx; omega
    refine ⟨a,b,0,0,by omega,by omega,?_,?_⟩ <;> grind
  · have hn : (s-a-1)+1+a = s := by omega
    refine ⟨a,b,s-a-1,1,by omega,hn,?_,?_⟩ <;> grind

/-- The required change has either sign, depending on the edge direction. -/
theorem correction (sSq z : Int) (h : -sSq ≤ 2*z ∧ 2*z ≤ sSq)
    (t : Int) (even : sSq = 2*t) :
    0 ≤ t+z ∧ t+z ≤ sSq ∧ 0 ≤ t-z ∧ t-z ≤ sSq ∧
      sSq+t+(t+z) = 2*sSq+z ∧ 4*sSq-(sSq+t+(t-z)) = 2*sSq+z := by
  omega

/-- Twice the deviations add under ordered concatenation of face blocks. -/
theorem stack (a b x y : Int) :
    2*(x+y+a*b) - (a+b)*(a+b) = 2*x-a*a + (2*y-b*b) := by
  grind

/-- If base sizes have equal parity with total size, a prescribed integer
    target is achieved with the stated correction. -/
theorem hit (target z w m n actual : Int)
    (calibrate : 2*z = (2*target-n*n) - (2*w-m*m))
    (sum : 2*actual-n*n = 2*w-m*m + 2*z) :
    actual = target := by omega

#print axioms lowRanks
#print axioms correction
#print axioms stack
#print axioms hit

end Dice

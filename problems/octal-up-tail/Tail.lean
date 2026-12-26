import Std

namespace OctalTail

theorem split (d h k i j : Nat) (hd : 4 ≤ d) (hh : 2*d+2 ≤ h)
    (hk : 1 ≤ k ∧ k ≤ 2) (hi : 1 ≤ i) (hj : 1 ≤ j)
    (total : i+j+k = h) :
    i < h ∧ j < h ∧
    ((d ≤ i ∧ d ≤ j ∧ (i-d)+(j-d)+(d+k) = h-d) ∨
      (i < d ∧ d ≤ j ∧ (j-d)+(i+k) = h-d) ∨
      (j < d ∧ d ≤ i ∧ (i-d)+(j+k) = h-d)) := by omega

theorem positiveChoice (h d : Nat) (hd : 4 ≤ d) (hh : 2*d+2 ≤ h) :
    d ≤ h-2 ∧ 2 ≤ h-2-d ∧ h-2-d+2 = h-d := by omega

theorem even (m : Nat) (h : 3 ≤ m) :
    (2*m-4) % 2 = 0 ∧ 2*m-4 ≥ 2 := by omega

theorem odd (m : Nat) (h : 2 ≤ m) :
    (2*m+1-4) % 2 = 1 := by omega

#print axioms split
#print axioms positiveChoice
#print axioms even
#print axioms odd

end OctalTail

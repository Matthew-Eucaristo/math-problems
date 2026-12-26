import Std

namespace OctalGrowth

-- In units of U, k positives have upper bound 8k. Appending
-- 8k negative blocks makes this nonpositive but leaves a prefix
-- of at least 65k positives strictly positive.
theorem distinguish (k m : Nat) (hk : k ≥ 1) (hm : m ≥ 65*k) :
    8*k ≤ 8*k ∧ m > 8*(8*k) := by omega

theorem splitLeft (h i j : Nat) (hh : h ≥ 43) (hs : i+j+2 = h) :
    (i ≥ 21 ∨ j ≥ 21) ∧ h-4 ≥ 21 := by omega

theorem splitRight (h i j : Nat) (hh : h ≥ 33) (hs : i+j+1 = h) :
    (i ≥ 16 ∨ j ≥ 16) ∧ h-3 ≥ 16 := by omega

theorem neutralSplit (h : Nat) (hh : h ≥ 18) :
    7+(h-8)+1=h ∧ h-8 ≥ 10 := by omega

#print axioms distinguish
#print axioms splitLeft
#print axioms splitRight
#print axioms neutralSplit

end OctalGrowth

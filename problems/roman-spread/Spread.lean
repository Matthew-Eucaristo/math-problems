import Std

namespace RomanSpread

/-- Numerical part of the spread bound. The graph supplies the budget,
coverage, quota and the small-weight bound on the minimum price. -/
theorem dense_limit (n d g s covered r u : Nat)
    (deg : d + 4 ≤ n) (weight : 4 ≤ g) (budget : 2*s + 1 ≤ g)
    (nonempty : 0 < s) (boundary : s+1 ≤ covered)
    (quota : u + g + covered = n + 1 + 2*s)
    (positive : 1 ≤ r) (small : g = 4 → r+d+2 = n) :
    u+4 ≤ n+r ∧
    (u+4 = n+r → g = 5 ∧ s = 2 ∧ covered = 3 ∧ r = 1 ∧ u+3 = n) := by
  omega

/-- At equality each original receiver has just one purchased edge.
If the degree test passes, both centers have at least two receivers. -/
theorem receivers (n a b dx dy : Nat)
    (total : a+b+3 = n) (xpos : dx ≥ 1) (ypos : dy ≥ 1)
    (xcap : dx+a+4 ≤ n) (ycap : dy+b+4 ≤ n) :
    2 ≤ a ∧ 2 ≤ b ∧ (n = 7 → dx = 1 ∧ dy = 1) := by
  omega

/-- A weight-five labeling has at most two centers. -/
theorem order_limit (d n twos ones : Nat) (deg : d ≥ 2)
    (cost : 2*twos+ones = 5) (cover : n ≤ twos*(d+1)+ones) :
    n ≤ 2*d+3 := by
  have h : twos = 0 ∨ twos = 1 ∨ twos = 2 := by omega
  rcases h with h|h|h <;> subst twos <;> omega

#print axioms dense_limit
#print axioms receivers
#print axioms order_limit
end RomanSpread

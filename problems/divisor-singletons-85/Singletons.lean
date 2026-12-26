import Std

namespace Singletons

/-- a occupied row labels, b occupied column labels,
    s and t labels represented exactly once. -/
def capacity (a b s t : Nat) := a*(3-b) + b*(3-a) + s*t

/-- If four or more rows occur before the cut, at least one
    row label repeats. At most three column labels can occur. -/
theorem many {a b s t y : Nat} (ra : a ≤ 3) (rp : s < a)
    (cb : b ≤ 3) (ct : t ≤ b) (cy : b ≤ y) (dup : b = y ∨ t < b) :
    capacity a b s t + min 3 y ≤ 9 := by
  have ub := Nat.mul_le_mul (show s ≤ a-1 by omega) (Nat.le_refl t)
  unfold capacity
  have ca : a = 1 ∨ a = 2 ∨ a = 3 := by omega
  have cc : b = 0 ∨ b = 1 ∨ b = 2 ∨ b = 3 := by omega
  rcases ca with rfl|rfl|rfl <;> rcases cc with rfl|rfl|rfl|rfl <;> omega

theorem few {a b s t x y : Nat} (ra : a ≤ x) (cb : b ≤ y) (rs : s ≤ a)
    (ct : t ≤ b) (xx : x ≤ 2) (yy : y ≤ 2) :
    capacity a b s t ≤ 3*x+3*y-x*y ∧ capacity a b s t ≤ 6+y := by
  have ub := Nat.mul_le_mul rs ct
  unfold capacity
  have ca : a = 0 ∨ a = 1 ∨ a = 2 := by omega
  have cx : x = 0 ∨ x = 1 ∨ x = 2 := by omega
  rcases ca with rfl|rfl|rfl <;> rcases cx with rfl|rfl|rfl <;> omega

/-- A small row class and a small column class force the four
    intersections with the large classes to contribute at most 28. -/
theorem corner {x y p q r s : Nat} (xx : x ≤ 2) (yy : y ≤ 2)
    (both : p ≤ 6) (row : q + y ≤ 9) (col : r + x ≤ 9)
    (small : s ≤ 3*x+3*y-x*y) : p+q+r+s ≤ 28 := by
  have cx : x = 0 ∨ x = 1 ∨ x = 2 := by omega
  rcases cx with rfl|rfl|rfl <;> omega

theorem sparse {p q r s : Nat} (a : p ≤ 28) (b : q ≤ 15)
    (c : r ≤ 15) (d : s ≤ 9) : p+q+r+s ≤ 67 := by omega

/-- If disjoint colors single out the two variable endpoints,
    two pairs of blocks each contribute at most 13. -/
theorem disjoint {special other w : Nat} (pair : special ≤ 13)
    (rest : other ≤ 36) (wide : w ≤ 18) : special + other + w ≤ 67 := by omega

/-- The other case forces two perfect off-diagonal blocks. -/
theorem forced {a b c d e f w : Nat}
    (aa : a ≤ 7) (dd : d ≤ 7) (bb : b ≤ 9) (cc : c ≤ 9)
    (ee : e ≤ 9) (ff : f ≤ 9) (wide : w ≤ 18)
    (high : 68 ≤ a+b+c+d+e+f+w) :
    a = 7 ∧ d = 7 ∧ b = 9 ∧ c = 9 := by omega

/-- A row-linked label i has T_i ⊆ V_i.
    At least four active columns in its diagonal and only three
    in (j,i) require the first row of i to precede that of j.
    Reversing the roles leads to conflicting inequalities. -/
theorem linked {i j v w : Nat} (ai : i ≤ v) (crossI : v < j)
    (aj : j ≤ w) (crossJ : w < i) : False := by omega

/-- For a mixed pair the first two rows of j also appear as
    its first two active columns. Their degrees are one and two. -/
theorem mixed {a b c : Nat} (first : a ≤ 1) (second : b ≤ 2)
    (last : c ≤ 3) : a+b+c < 7 := by omega

theorem total {d f h : Nat} (ds : d ≤ 8) (fs : f ≤ 8) (upper : h ≤ 67) :
    2 + d + f + h ≤ 85 := by omega

#print axioms many
#print axioms few
#print axioms corner
#print axioms sparse
#print axioms disjoint
#print axioms forced
#print axioms linked
#print axioms mixed
#print axioms total
end Singletons

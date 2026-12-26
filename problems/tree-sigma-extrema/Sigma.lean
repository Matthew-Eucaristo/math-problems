import Std
namespace Sigma

/-- Gap between the edge estimate and an actual contribution, multiplied by
    the smaller endpoint degree. This replaces 1/x by 1/D. -/
theorem edge (D x y : Int) (hy : 1 ≤ y) (hxy : y ≤ x) (hx : x ≤ D) :
    0 ≤ y * ((D-1)*(D-1) - (x-y)*(x-y)) - (4*D-6)*(y-1) := by
  have h1 : 0 ≤ y*(D-x)*(D+x-2*y) :=
    Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) (by omega)
  have h2 : 0 ≤ (y-1)*(y-2)*(2*D-y-3) := by
    by_cases a : y = 1
    · simp [a]
    by_cases b : y = 2
    · simp [b]
    exact Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) (by omega)
  grind

theorem surplus (e : Int) (h : 1 ≤ e) :
    2*(e-1) ≤ e*(e-1) := by
  by_cases a : e = 1
  · simp [a]
  have : 0 ≤ (e-2)*(e-1) := Int.mul_nonneg (by omega) (by omega)
  grind

theorem combine (n l b t sigma : Int)
    (extra : 0 < l-2-b)
    (direct : 0 ≤ t ∧ 2*l+b-n ≤ t)
    (lower : 2*l+2*(l-2-b)+2+2*t ≤ sigma) :
    2*l+2*max 0 (3*l-2-n) < sigma := by omega

#print axioms edge
#print axioms surplus
#print axioms combine
end Sigma

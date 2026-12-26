import Std

/-! Rational inequalities for the determinant estimate in README.md.
Polynomial identities also hold over the reals by the same expansions. -/
namespace PendantFactors

private theorem sq (x : Rat) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact Rat.mul_nonneg h h
  · have := Rat.mul_nonneg (show 0 ≤ -x by grind) (show 0 ≤ -x by grind)
    grind

/-- Bare factors with small extra linear coefficient. -/
theorem small (b c : Rat) (hb : 3 ≤ b) (hc : c ≤ 4) :
    2*c*(b-2) ≤ b*(b+1) := by
  have h := Rat.mul_le_mul_of_nonneg_right hc (show 0 ≤ b-2 by grind)
  have hsq := sq (2*b-7)
  grind

/-- Clearing the denominators H and j+1 in the mixed determinant. -/
theorem cross (s b H j : Rat) (h : H = s + b - 1) (hs : 0 ≤ s)
    (hj : 0 ≤ j) (hb : 3 ≤ b) :
    -(j+1)*(b-1)*(b-2) ≤
      2*s*H*(j+1) - s*(s-1)*(j+1) - (j-1)*(H-1)*H := by
  have hp := Rat.mul_nonneg hs (show 0 ≤ j+1 by grind)
  have hq := Rat.mul_nonneg (show 0 ≤ H by grind) (show 0 ≤ H-1 by grind)
  have eq : 2*s*H*(j+1) - s*(s-1)*(j+1) - (j-1)*(H-1)*H =
      -(j+1)*(b-1)*(b-2) + 2*(s*(j+1)) + 2*(H*(H-1)) := by subst H; grind
  grind

/-- P is the hypergeometric probability of two marked elements. -/
theorem absorbed (b c r P : Rat) (hb : 3 ≤ b) (hc : 0 ≤ c)
    (hp : P ≤ 1) (budget : b*c ≤ 4*(r+1)) :
    2*(b-2)*c*P ≤ b*(r+1) := by
  have prod := Rat.mul_nonneg (show 0 ≤ b-2 by grind) hc
  have prob := Rat.mul_le_mul_of_nonneg_right hp prod
  have hsq := Rat.mul_nonneg (sq (b-4)) hc
  have hbgt := Rat.mul_le_mul_of_nonneg_right budget (show 0 ≤ b by grind)
  grind

#print axioms small
#print axioms cross
#print axioms absorbed
end PendantFactors

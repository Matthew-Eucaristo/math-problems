import Std

namespace ParityBox

-- One coordinate of a sum whose summands have opposite signs or include zero.
theorem opposite {x y h : Int} (hx : -h ≤ x ∧ x ≤ h)
    (hy : -h ≤ y ∧ y ≤ h) (sign : x*y ≤ 0) :
    -h ≤ x+y ∧ x+y ≤ h := by
  by_cases a : 0 < x
  · by_cases b : 0 < y
    · have := Int.mul_pos a b
      omega
    · omega
  · by_cases b : y < 0
    · by_cases c : x < 0
      · have := Int.mul_pos (show 0 < -x by omega) (show 0 < -y by omega)
        grind
      · omega
    · omega

-- The exceptional column has two positives. Its opposite column has
-- strict opposite signs. Bound x+y by the magnitude of the determinant.
theorem corner {x y u v : Int} (hx : 0 < x) (hy : 0 < y)
    (hu : 0 < u) (hv : v < 0) : x+y ≤ u*y-x*v := by
  have a := Int.mul_nonneg (show 0 ≤ u-1 by omega) (show 0 ≤ y by omega)
  have b := Int.mul_nonneg (show 0 ≤ x by omega) (show 0 ≤ -v-1 by omega)
  grind

-- In one column either use opposite signs or the corner bound.
theorem coordinate {x y u v h : Int} (hx : -h ≤ x ∧ x ≤ h)
    (hy : -h ≤ y ∧ y ≤ h) (det : -h ≤ x*v-u*y ∧ x*v-u*y ≤ h)
    (mix : (x < 0 ∨ y < 0 ∨ u < 0 ∨ v < 0) ∧
           (0 < x ∨ 0 < y ∨ 0 < u ∨ 0 < v))
    (rule : x*y ≤ 0 ∨ 0 < x*u ∨ 0 < y*v) : -h ≤ x+y ∧ x+y ≤ h := by
  by_cases s : x*y ≤ 0
  · exact opposite hx hy s
  have pos : 0 < x ∧ 0 < y ∨ x < 0 ∧ y < 0 := by
    have a : x ≤ 0 → 0 ≤ y → x*y ≤ 0 := fun i j => Int.mul_nonpos_of_nonpos_of_nonneg i j
    have b : 0 ≤ x → y ≤ 0 → x*y ≤ 0 := fun i j => Int.mul_nonpos_of_nonneg_of_nonpos i j
    omega
  rcases pos with ⟨a,b⟩ | ⟨a,b⟩
  · have c : 0 < u ∨ 0 < v := by
      by_cases e : 0 < u
      · exact .inl e
      by_cases f : 0 < v
      · exact .inr f
      have k := Int.mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ x by omega) (show u ≤ 0 by omega)
      have l := Int.mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ y by omega) (show v ≤ 0 by omega)
      omega
    rcases c with e | e
    · have := corner a b e (show v < 0 by omega)
      omega
    · have := corner b a e (show u < 0 by omega)
      grind
  · have c : u < 0 ∨ v < 0 := by
      by_cases e : u < 0
      · exact .inl e
      by_cases f : v < 0
      · exact .inr f
      have k := Int.mul_nonpos_of_nonpos_of_nonneg (show x ≤ 0 by omega) (show 0 ≤ u by omega)
      have l := Int.mul_nonpos_of_nonpos_of_nonneg (show y ≤ 0 by omega) (show 0 ≤ v by omega)
      omega
    have i : 0 < -x := by omega
    have j : 0 < -y := by omega
    rcases c with e | e
    · have := corner i j (show 0 < -u by omega) (show -v < 0 by omega)
      grind
    · have := corner j i (show 0 < -v by omega) (show -u < 0 by omega)
      grind

theorem determinant (a b c d : Int) :
    (a+c)*d-(b+d)*c = a*d-b*c ∧ a*(b+d)-b*(a+c) = a*d-b*c ∧
    (a+b)*d-b*(c+d) = a*d-b*c ∧ a*(c+d)-(a+b)*c = a*d-b*c := by
  grind

#print axioms opposite
#print axioms corner
#print axioms coordinate
#print axioms determinant
end ParityBox

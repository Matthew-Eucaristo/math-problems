import Std

namespace Rectangle

-- Work in doubled coordinates, so a midpoint may have an odd coordinate.
def gap (x u : Int) := if x ≤ u then u-x else x-u
def delta (x u w : Int) := gap x u - gap x w

theorem midpoint (x i : Int) :
    gap (2*x) (2*i+1) = 2 * min (gap x i) (gap x (i+1)) + 1 := by
  unfold gap
  omega

theorem extremes (x u w : Int) (h : u < w) :
    (delta x u w = u-w ↔ x ≤ u) ∧ (delta x u w = w-u ↔ w ≤ x) := by
  unfold delta gap
  omega

theorem bounds (x u w : Int) (h : u ≤ w) :
    u-w ≤ delta x u w ∧ delta x u w ≤ w-u := by
  unfold delta gap
  omega

theorem monotone (x y u w : Int) (h : u ≤ w) (hxy : x ≤ y) :
    delta x u w ≤ delta y u w := by
  unfold delta gap
  omega

theorem equalOffsets (x y u v w z : Int) (h : u < w) (eq : w-u = z-v)
    (p : delta x u w + delta y v z = 0) : x ≤ u ↔ z ≤ y := by
  rw [← (extremes x u w h).1, ← (extremes y v z (by omega)).2]
  omega

theorem unequalOffsets (x y u v w z : Int) (h : v ≤ z) (lt : z-v < w-u)
    (p : delta x u w + delta y v z = 0) :
    u < x ∧ x < w ∧ delta x u w = 2*x-u-w := by
  have lim := bounds y v z h
  unfold delta gap at p ⊢
  omega

theorem reversedOrder (x y r s u v w z : Int) (h : v ≤ z) (lt : z-v < w-u)
    (p : delta x u w + delta y v z = 0) (q : delta r u w + delta s v z = 0)
    (hx : x < r) : s < y := by
  have f := unequalOffsets x y u v w z h lt p
  have g := unequalOffsets r s u v w z h lt q
  by_cases hs : y ≤ s
  · have := monotone y s v z h hs
    omega
  · omega

#print axioms midpoint
#print axioms extremes
#print axioms bounds
#print axioms monotone
#print axioms equalOffsets
#print axioms unequalOffsets
#print axioms reversedOrder
end Rectangle

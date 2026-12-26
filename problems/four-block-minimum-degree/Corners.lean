import Std

namespace FourBlock

/-- X and Y partition the surviving boundary. t,r,u count the separating
    vertices inside the side, on the boundary, and outside respectively. -/
theorem corners (x y t r u : Nat)
    (boundary : x+y+r = 3) (cut : t+r+u ≤ 3)
    (left : 4 ≤ x+t+r) (right : 4 ≤ y+t+r) :
    u = 0 ∧ 0 < x ∧ 0 < y := by omega

/-- A three-vertex side with no universal boundary vertex. Internal degrees
    are at most two. Each boundary vertex can meet at most two side vertices. -/
theorem sizeThree (a b c d e f x y z : Nat)
    (inside : a ≤ 2 ∧ b ≤ 2 ∧ c ≤ 2)
    (degree : 4 ≤ a+d ∧ 4 ≤ b+e ∧ 4 ≤ c+f)
    (boundary : x ≤ 2 ∧ y ≤ 2 ∧ z ≤ 2)
    (count : x+y+z = d+e+f) :
    a = 2 ∧ b = 2 ∧ c = 2 ∧ d = 2 ∧ e = 2 ∧ f = 2 ∧
    x = 2 ∧ y = 2 ∧ z = 2 := by omega

theorem sizeTwo (inside outside : Nat)
    (ha : inside ≤ 1) (hb : outside ≤ 3)
    (degree : 4 ≤ inside+outside) :
    inside = 1 ∧ outside = 3 := by omega

/-- On K3,3 every choice of four vertices repeats one bipartition side. -/
theorem lower (left right : Nat) (h : 4 ≤ left+right) :
    2 ≤ left ∨ 2 ≤ right := by omega

#print axioms corners
#print axioms sizeThree
#print axioms sizeTwo
#print axioms lower

end FourBlock

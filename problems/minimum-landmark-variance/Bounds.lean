import Std

namespace LandmarkVariance

-- Three neighbors at distances within one of the center.
theorem unavoidableTie (x a b c : Int)
    (ha : x-1 ≤ a ∧ a ≤ x+1) (hb : x-1 ≤ b ∧ b ≤ x+1)
    (hc : x-1 ≤ c ∧ c ≤ x+1) :
    a = b ∨ a = c ∨ b = c ∨ x = a ∨ x = b ∨ x = c := by
  omega

theorem incidentTie (x a b c : Int)
    (ha : x-1 ≤ a) (hb : x-1 ≤ b) (hc : x-1 ≤ c) :
    min x a = min x b ∨ min x a = min x c ∨ min x b = min x c := by
  omega

-- Numbers in the three center-neighbor classes and in the union of the others.
def pairs (x : Nat) := x*(x-1)/2

theorem classBound (x : Nat) : x ≤ pairs x + 1 := by
  unfold pairs
  by_cases h : 2 ≤ x
  · have e := Nat.mul_le_mul_right (x-1) h
    omega
  · omega

theorem count (a b c d n : Nat) (h : a+b+c+d+1 = n) :
    n ≤ d + pairs a + pairs b + pairs c + 4 := by
  have := classBound a
  have := classBound b
  have := classBound c
  omega

-- Multiply the comparison B(p) - V_cycle by (n-1)^2 (n-2)^2 D^2 / n.
-- Write p=L/D. The first factor is zero at p=1/(n-1).
theorem comparison (n L D : Int) :
    (n-2)^2*D^2 + (2*L*D + n*L*(D-L) - 2*D^2)*(n-1)^2 =
    ((n-1)*L-D) * (n*(n-1)*(D-L) + (n-2)*D) := by
  grind

theorem crossover (m : Int) :
    3*((m+12)-2)^3 - 2*(m+12)*((m+12)-1)^2 =
      m^3 + 22*m^2 + 130*m + 96 := by
  grind

#print axioms unavoidableTie
#print axioms incidentTie
#print axioms classBound
#print axioms count
#print axioms comparison
#print axioms crossover
end LandmarkVariance

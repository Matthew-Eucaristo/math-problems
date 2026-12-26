import Std

namespace CubePairs

def B (m : Int) := (m-1)*(m^2*(m-2)-4*(m+1))
def C (m : Int) := m*(m^2-1)*(m^2+2)

theorem sum (m : Int) :
    ((B m + 6*m^3)*(B m + 6*m^3-6))^2 - (B m*(B m-6))^2 = 24*(C m)^3 := by
  unfold B C
  grind

theorem evenB (u : Int) :
    64*B (3*u-1) = 6*(54*(2*u)^4-252*(2*u)^3+312*(2*u)^2-144*(2*u)+64) := by
  unfold B
  grind

theorem oddB (u : Int) :
    64*B (3*u+1) = 6*(54*(2*u+1)^4-180*(2*u+1)^3+96*(2*u+1)^2-12*(2*u+1)+42) := by
  unfold B
  grind

theorem evenC (u : Int) :
    64*C (3*u-1) = 6*(81*(2*u)^5-270*(2*u)^4+396*(2*u)^3-312*(2*u)^2+96*(2*u)) := by
  unfold C
  grind

theorem oddC (u : Int) :
    64*C (3*u+1) = 6*(81*(2*u+1)^5-135*(2*u+1)^4+126*(2*u+1)^3-66*(2*u+1)^2-15*(2*u+1)+9) := by
  unfold C
  grind

#print axioms sum
#print axioms evenB
#print axioms oddB
#print axioms evenC
#print axioms oddC
end CubePairs

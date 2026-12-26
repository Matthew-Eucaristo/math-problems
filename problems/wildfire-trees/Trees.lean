import Std

namespace WildfireTrees

-- k internal vertices, e off-path vertices.
theorem envelope (k e H : Nat) :
    k*(H+1) + e*H + 1 ≤ (k+e)*(H+1)+1 := by grind

theorem arms (m : Nat) :
    (2*m*15 + 1) = (m*15 + m*11 + 1) + 4*m := by omega

theorem degree (d : Nat) (h : 2 ≤ d) :
    2*(d-1) ≤ (d-1)*d := by
  rw [Nat.mul_comm 2]
  exact Nat.mul_le_mul_left _ h

#print axioms envelope
#print axioms arms
#print axioms degree
end WildfireTrees

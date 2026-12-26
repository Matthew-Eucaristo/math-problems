import Std

namespace Balance

/-- Opposite products inside a list with no missing common colour,
    one omission, or two omissions. -/
def factor (q : Nat) (x y : Bool) : Nat :=
  q - (x.toNat + y.toNat)

def opposite (q : Nat) (a b c d : Bool) : Nat :=
  factor q a c * factor q b d

theorem mixedProduct (q : Nat) (a b c d : Bool)
    (hx : a.toNat+b.toNat = 1) (hy : c.toNat+d.toNat = 1) :
    opposite q a b c d * opposite q a b d c =
      ((q-2)*q)*((q-1)*(q-1)) := by
  cases a <;> cases b <;> cases c <;> cases d <;>
    simp [opposite, factor, Bool.toNat] at * <;> grind

theorem omittedProduct (q : Nat) (a b c d : Bool)
    (h : 3 ≤ a.toNat+b.toNat+c.toNat+d.toNat) :
    opposite q a b c d = opposite q a b d c := by
  cases a <;> cases b <;> cases c <;> cases d <;>
    simp [opposite, factor, Bool.toNat] at * <;> grind

/-- Move one copy each of 11 and 22 to 12 and 21.
    Preserve all four mixed-pair counts, and reduce the discrepancy. -/
theorem exchange (a b c d : Nat)
    (diag : a+d ≥ b+c+45) (imb : a ≤ d+4 ∧ d ≤ a+4) :
    0 < a ∧ 0 < d ∧
    (a-1)+(b+1) = a+b ∧ (c+1)+(d-1) = c+d ∧
    (a-1)+(c+1) = a+c ∧ (b+1)+(d-1) = b+d ∧
    ((a-1)+(d-1)) + 4 + (b+c) = a+d + ((b+1)+(c+1)) := by omega

/-- Compare scaled quartet sums before and after the exchange.
    Q=(q-1)^2, P=q(q-2), X,Y have a common denominator. -/
theorem decreases (P Q X Y : Nat) (gap : Q = P+1) (h : Q*X < P*Y) :
    Q*Q*X + P*P*Y < P*Q*(X+Y) := by
  have eq : Q*Q*X + P*P*Y + P*Y = P*Q*(X+Y) + Q*X := by grind
  omega

/-- For zero omissions, twice the leading coefficient apart from the
    crossing displacement has the parity of the total number of lists. -/
theorem coefficientParity (a b c d p : Int) :
    (p+(a-d)*(a-d)+(b-c)*(b-c)) % 2 = (a+b+c+d+p) % 2 := by
  have h (v : Int) : v*v%2 = v%2 := by
    rw [Int.mul_emod]
    have : v%2 = 0 ∨ v%2 = 1 := by omega
    cases this with
    | inl h0 => rw [h0]; decide
    | inr h1 => rw [h1]; decide
  have := h (a-d)
  have := h (b-c)
  omega

def crossed (q t : Nat) : Bool :=
  16*(q*(q-2))^t < (q-1)^(2*t)

theorem windows :
    [(3,10),(4,24),(5,43),(6,68),(7,99),(8,135),(9,177)].all
      (fun (q,t) => crossed q t && !crossed q (t-1)) = true := by
  decide +kernel

#print axioms coefficientParity
#print axioms windows
#print axioms mixedProduct
#print axioms omittedProduct
#print axioms exchange
#print axioms decreases

end Balance

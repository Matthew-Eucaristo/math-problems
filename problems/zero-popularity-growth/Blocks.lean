import Std

namespace RareDeletion

/-- A multiplicative penalty with base in [0,1] on an ordered
nonnegative scalar system is bounded by the product over blocks.
The exponent counts all occurrences, including crossing occurrences. -/
theorem blockPenalty {R : Type} (le : R → R → Prop) (power : Nat → R)
    (prod : R → R → R) (anti : ∀ a b, a ≤ b → le (power b) (power a))
    (add : ∀ a b, power (a+b) = prod (power a) (power b))
    (insideA insideB crossing : Nat) :
    le (power (insideA + insideB + crossing)) (prod (power insideA) (power insideB)) := by
  rw [← add]
  exact anti _ _ (Nat.le_add_right _ _)

/-- For an integer multiplier, lower and upper event counts both
transfer to the smaller class by the same denominator penalty. -/
theorem eventTransfer (hitsSmall hitsLarge small large factor : Nat)
    (subset : hitsSmall ≤ hitsLarge) (survival : large ≤ factor * small) :
    hitsSmall * large ≤ (hitsLarge * factor) * small := by
  rw [Nat.mul_assoc]
  exact Nat.mul_le_mul subset survival

#print axioms blockPenalty
#print axioms eventTransfer
end RareDeletion

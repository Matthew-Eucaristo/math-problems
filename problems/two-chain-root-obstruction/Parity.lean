import Std

namespace TwoChains

/-- Removing the cross-pair from two odd chains leaves enough
internal pairs for a perfect partition. -/
theorem repair (m : Nat) (h : m % 2 = 1) :
    m - 1 = 2 * (m / 2) ∧ 1 + m/2 + m/2 = m := by
  omega

/-- No element of the other chain can sit between two increasing
entries if all cross pairs are decreasing. -/
theorem no_interleave (a b c : Nat)
    (inc : a < c) (left : b < a) (right : c < b) : False := by
  omega

#print axioms repair
#print axioms no_interleave
end TwoChains

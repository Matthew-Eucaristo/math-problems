import Std

namespace PrimeStrip

/-- The two reserved portions fit in a chain and leave an integral
number of tiles. Here r is the previous partial remainder. -/
theorem fit (k ell r : Nat) (hk : 0 < k) (h : k ≤ ell) (hr : r < k) :
    ∃ q, ell = (k-r) + (r+ell) % k + k*q := by
  have hs := Nat.mod_add_div (r+ell) k
  have hm := Nat.mod_lt (r+ell) hk
  cases hv : (r+ell)/k with
  | zero =>
    rw [hv, Nat.mul_zero] at hs
    omega
  | succ q =>
    rw [hv, Nat.mul_succ] at hs
    exact ⟨q, by omega⟩

#print axioms fit
end PrimeStrip

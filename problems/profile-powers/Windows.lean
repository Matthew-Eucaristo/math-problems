import Std

namespace Windows

/-- A chain has at most u members through its last entry in the left
block, and at most L+1-v members starting at the first one on the right.
An individual rectangle must therefore be long enough. -/
theorem activeBox (L H u v a b left right : Nat)
    (used : H ≤ left + right) (low : left ≤ u) (high : right + v ≤ L + 1)
    (pre : u ≤ a) (suf : L < v + b) : H ≤ a + b := by
  omega

/-- No chain with strictly increasing local ranks can pass through the
overlap of a suffix of size b and a prefix of size a when a+b ≤ L. -/
theorem isolated (L a b u v : Nat) (fit : a + b ≤ L)
    (incoming : L < u + b) (order : u ≤ v) (outgoing : v ≤ a) : False := by
  omega

/-- When X = t*H+s, after the deletions the two sets have more than
t*H and (d-t-1)*H entries. Disjoint sets of classes cannot cover both. -/
theorem cover (H d t left right m n : Nat)
    (largeLeft : t * H < left) (largeRight : (d - t - 1) * H < right)
    (capacityLeft : left ≤ m * H) (capacityRight : right ≤ n * H)
    (separate : m + n ≤ d) : False := by
  have a : t < m := by
    apply Nat.lt_of_not_ge
    intro h
    have := Nat.mul_le_mul_right H h
    omega
  have b : d - t - 1 < n := by
    apply Nat.lt_of_not_ge
    intro h
    have := Nat.mul_le_mul_right H h
    omega
  omega

/-- The remainder of T modulo a positive number at most T cannot
exceed half of T. -/
theorem shortRemainder (T h : Nat) (pos : 0 < h) (small : h ≤ T) :
    T % h + T % h ≤ T := by
  have eq := Nat.mod_add_div T h
  have lt := Nat.mod_lt T pos
  cases hc : T / h with
  | zero => rw [hc, Nat.mul_zero] at eq; omega
  | succ c => rw [hc, Nat.mul_succ] at eq; omega

/-- The previous suffix fits if either T is small enough, the
current request vanishes, or the previous suffix is at most L-T. -/
theorem combine (L T current prev : Nat) (fit : T ≤ L)
    (left : current ≤ T) (right : prev ≤ L)
    (casesBound : (T + T ≤ L ∧ prev + prev ≤ L) ∨
        current = 0 ∨ prev ≤ L - T) : current + prev ≤ L := by
  omega

#print axioms activeBox
#print axioms isolated
#print axioms cover
#print axioms shortRemainder
#print axioms combine
end Windows

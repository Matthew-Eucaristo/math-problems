import Std

namespace Board

-- n = q*b+r. The 3*b complete multiples split into triples.
-- At worst one extra multiple in the final incomplete block is discarded.
theorem remainder_bound (q r : Nat) (hq : q > 0) (hr : r < q) :
    (2*r)/q ≤ (4*r)/q - 1 := by
  have h₂ : (2*r)/q < 2 := (Nat.div_lt_iff_lt_mul hq).mpr (by omega)
  by_cases h : 2*r < q
  · have hz : (2*r)/q < 1 := (Nat.div_lt_iff_lt_mul hq).mpr (by omega)
    omega
  · have hh : 2 ≤ (4*r)/q := (Nat.le_div_iff_mul_le hq).mpr (by omega)
    omega

theorem quota (b q r : Nat) (hq : q > 0) (hr : r < q) :
    (2*(q*b+r))/q ≤ 2*b + ((4*r)/q - 1) := by
  have e : 2*(q*b+r) = q*(2*b)+2*r := by
    rw [Nat.mul_add, ← Nat.mul_assoc, Nat.mul_comm 2 q, Nat.mul_assoc]
  rw [e, Nat.mul_add_div hq]
  exact Nat.add_le_add_left (remainder_bound q r hq hr) _

-- Split one column at a factor g. Decode and encode undo each other.
theorem split_join (x g : Nat) :
    g*(x/g) + x%g = x := Nat.div_add_mod x g

theorem join_split (x d g : Nat) (hd : d < g) :
    (g*x+d)/g = x ∧ (g*x+d)%g = d := by
  rw [Nat.mul_add_div (by omega : g > 0), Nat.div_eq_of_lt hd,
      Nat.mul_add_mod, Nat.mod_eq_of_lt hd]
  exact ⟨rfl, rfl⟩

theorem split_bounds (x g h : Nat) (hg : 0 < g) :
    x < g*h ↔ x/g < h := by
  rw [Nat.div_lt_iff_lt_mul hg, Nat.mul_comm g h]

-- If a ternary resource is needed only after all ordinary columns,
-- a request for a factor coprime to 3 leaves it unmodified.
theorem marked (x : Nat) (hx : x % 3 ≠ 0) : Nat.gcd 3 x = 1 := by
  rw [Nat.gcd_rec]
  have ht := Nat.mod_lt x (by decide : 0 < 3)
  have h : x % 3 = 1 ∨ x % 3 = 2 := by omega
  rcases h with e | e <;> rw [e] <;> decide

#print axioms remainder_bound
#print axioms quota
#print axioms split_join
#print axioms join_split
#print axioms split_bounds
#print axioms marked
end Board

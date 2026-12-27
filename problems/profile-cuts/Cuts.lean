import Std

namespace ProfileCuts

/-- A partition into classes of size h uses h entries at a time on the left, except
for the left portions of its crossing classes. -/
theorem noPartition (x h exposed : Nat) (short : exposed < x % h) :
    ¬ ∃ whole mixed, x = whole*h + mixed ∧ mixed ≤ exposed := by
  rintro ⟨whole, mixed, eq, le⟩
  have bound := Nat.mod_le mixed h
  rw [eq, Nat.add_comm, Nat.mul_comm whole, Nat.add_mul_mod_self_left] at short
  omega

/-- One generator at a time: the end portion, the beginning portion
and the full classes in the middle use exactly L places. -/
theorem fill (L h r : Nat) (pos : 0 < h) (fits : h ≤ L) (small : r < h) :
    ∃ c, L = (h-r)%h + (r+L)%h + h*c := by
  by_cases hr : r = 0
  · subst r
    exact ⟨L/h, by simpa using (Nat.mod_add_div L h).symm⟩
  rw [Nat.mod_eq_of_lt (show h-r < h by omega)]
  have eq := Nat.mod_add_div (r+L) h
  have lt := Nat.mod_lt (r+L) pos
  cases hv : (r+L)/h with
  | zero => rw [hv, Nat.mul_zero] at eq; omega
  | succ c =>
    rw [hv, Nat.mul_succ] at eq
    exact ⟨c, by omega⟩

theorem half (L h : Nat) (pos : 0 < h) (fits : h ≤ L) :
    L%h + L%h ≤ L := by
  have eq := Nat.mod_add_div L h
  have lt := Nat.mod_lt L pos
  cases hv : L/h with
  | zero => rw [hv, Nat.mul_zero] at eq; omega
  | succ c => rw [hv, Nat.mul_succ] at eq; omega

/-- At the modular-inverse cut, the previous suffix for any
generator has one of these two forms. -/
theorem previous (L h t a b : Nat) (pos : 0 < h) (fits : h ≤ L)
    (small : t+t ≤ L) (left : a ≤ t)
    (form : b = L%h ∨ b = (L-t)%h) : a+b ≤ L := by
  have := half L h pos fits
  have := Nat.mod_le (L-t) h
  omega

/-- The two-prime argument has a nonzero remainder
in multiples of q*t, where q is the second prime.
Here the unit is left abstract. -/
theorem strictGap (a t unit rem : Nat) (bound : a ≤ t)
    (large : t < unit) (nonzero : rem ≠ 0) (multiple : unit ∣ rem) :
    a < rem := by
  exact Nat.lt_of_lt_of_le (Nat.lt_of_le_of_lt bound large)
    (Nat.le_of_dvd (by omega) multiple)

/-- If s*b and D have the same residue modulo a and D cannot be
represented by a,b, the least candidate already overshoots. -/
theorem coinGap (a b D s : Nat) (same : D%a = (s*b)%a)
    (gap : ¬ ∃ x y, D = x*a + y*b) : D < s*b := by
  apply Nat.lt_of_not_ge
  intro h
  have one := Nat.mod_add_div D a
  have two := Nat.mod_add_div (s*b) a
  apply gap
  refine ⟨D/a - (s*b)/a,s,?_⟩
  rw [Nat.mul_comm _ a, Nat.mul_sub]
  omega

/-- Each pair fails on its complementary full power while all three full
powers together force the displayed divisor. The prime-power reduction
and the minimality search are separate arguments in the note. -/
theorem threeNeeded :
    (¬ ∃ x y : Nat, 1331 = x*23 + y*197) ∧
    (¬ ∃ x y : Nat, 529 = x*11 + y*197) ∧
    (¬ ∃ x y : Nat, 197 = x*11 + y*23) ∧
    138707503 = 11^3 * 23^2 * 197 ∧
    2783 ∣ (138707503 : Nat) ∧
    (¬ 1331 ∣ (2783 : Nat)) ∧ (¬ 529 ∣ (2783 : Nat)) ∧
    (¬ 197 ∣ (2783 : Nat)) ∧ 2783 = 1331 + 2*529 + 2*197 := by
  refine ⟨?_, ?_, ?_, by decide, by decide, by decide, by decide, by decide, rfl⟩
  all_goals
    rintro ⟨x, y, h⟩
    omega

#print axioms threeNeeded
#print axioms noPartition
#print axioms fill
#print axioms half
#print axioms previous
#print axioms strictGap
#print axioms coinGap

end ProfileCuts

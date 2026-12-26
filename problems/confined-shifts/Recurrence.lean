import Std

-- The integer iteration in the Heinz program for OEIS A000382.
-- Same data and bound as the @maxarndt132-svg formalization, using Std.
namespace ConfinedShifts

def row : Nat → Int × Int × Int × Int
  | 0 => (11, 7, 4, 2)
  | k+1 =>
    let (w, x, y, z) := row k
    (2*w-z, w, x, y)

def entry (n : Nat) : Int :=
  if n < 4 then 0 else if n = 4 then 6 else (row (n-2)).2.2.2

theorem invariant (k : Nat) :
    (row k).1 - (row k).2.1 - (row k).2.2.1 - (row k).2.2.2 = -2 := by
  induction k with
  | zero => decide
  | succ k ih =>
    cases h : row k with
    | mk w rest =>
      obtain ⟨x, y, z⟩ := rest
      simp [row, h] at ih ⊢
      omega

theorem recurrence (n : Nat) (h : 8 ≤ n) :
    entry n = entry (n-1) + entry (n-2) + entry (n-3) - 2 := by
  obtain ⟨k, rfl⟩ : ∃ k, n = k+8 := ⟨n-8, by omega⟩
  have inv := invariant (k+3)
  obtain ⟨w, x, y, z, eq⟩ : ∃ w x y z, row (k+3) = (w,x,y,z) := by
    obtain ⟨w,x,y,z⟩ := row (k+3)
    exact ⟨_,_,_,_,rfl⟩
  change (row (k+6)).2.2.2 = (row (k+5)).2.2.2 + (row (k+4)).2.2.2 +
    (row (k+3)).2.2.2 - 2
  rw [row, row, row, eq]
  simp [eq] at inv
  change w = x+y+z-2
  omega

theorem exception : entry 7 ≠ entry 6 + entry 5 + entry 4 - 2 := by decide

#print axioms invariant
#print axioms recurrence
#print axioms exception
end ConfinedShifts

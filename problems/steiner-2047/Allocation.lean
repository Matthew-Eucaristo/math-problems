import Std

namespace SteinerDouble

def old : Fin 5 → Nat := fun i => #[512,256,128,64,32][i.val]!
def fresh : Fin 5 → Nat := fun i => #[510,250,142,62,60][i.val]!
def crossed (i j : Fin 5) : Nat :=
  #[#[0,126480,72420,31620,30600],
    #[1020,0,32480,15500,15000],
    #[0,3020,0,7476,7680],
    #[0,0,1328,0,2640],
    #[0,0,840,1080,0]][i.val]![j.val]!

def total (f : Fin 5 → Nat) := f 0 + f 1 + f 2 + f 3 + f 4

theorem rowTotals : ∀ i : Fin 5,
    crossed i i = 0 ∧ total (crossed i) = old i * fresh i := by decide

theorem pairTotals : ∀ i j : Fin 5, i ≠ j →
    crossed i j + crossed j i = fresh i * fresh j := by decide

theorem allocations : ∀ i j : Fin 5,
    crossed i j % 2 = 0 ∧ fresh j % 2 = 0 ∧ crossed i j ≤ old i * fresh j := by decide

theorem population : total old + (16+8+4+2+1) = 1023 ∧ total fresh = 1024 := by decide

-- Each detached edge of a non-loop reduces one target degree by one,
-- then restores it when it is joined to the new singleton.
theorem splitCounts (t u : Nat) :
    (t+1)*u - u = t*u ∧ (t+1)*t - 2*t = t*(t-1) := by
  constructor
  · rw [Nat.add_mul, Nat.one_mul, Nat.add_sub_cancel]
  · cases t with
    | zero => decide
    | succ t =>
      rw [Nat.add_mul, Nat.one_mul, Nat.mul_succ, Nat.succ_sub_one]
      omega

#print axioms population
#print axioms rowTotals
#print axioms pairTotals
#print axioms allocations
#print axioms splitCounts
end SteinerDouble

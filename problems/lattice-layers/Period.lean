import Std

namespace LatticeCounts

-- 144 times the stated quasipolynomial.
def correction : Nat → Int
  | 0 => 0 | 1 => 13 | 2 => 8 | 3 => -45 | 4 => 40 | 5 => -19
  | 6 => 0 | 7 => -5 | 8 => 8 | 9 => -27 | 10 => 40 | _ => -37

def cubic (n : Int) (r : Nat) : Int :=
  97*n^3 - 120*n^2 + (if r % 2 = 0 then 132 else 141)*n + 2*correction r

def a (n : Nat) := cubic n (n % 12)

def residual (n : Nat) : Int :=
  a (n+10) - a (n+9) - a (n+8) + 2*a (n+5) - a (n+2) - a (n+1) + a n

set_option maxHeartbeats 4000000

theorem fourth (n : Nat) :
    a (n+48) - 4*a (n+36) + 6*a (n+24) - 4*a (n+12) + a n = 0 := by
  have h (k : Nat) (hk : k % 12 = 0) : (n+k)%12 = n%12 := by omega
  unfold a
  rw [h 48 rfl, h 36 rfl, h 24 rfl, h 12 rfl]
  simp only [Int.natCast_add]
  unfold cubic
  grind

theorem step (n : Nat) :
    residual (n+48) - 4*residual (n+36) + 6*residual (n+24) -
    4*residual (n+12) + residual n = 0 := by
  unfold residual
  have h0 := fourth n
  have h1 := fourth (n+1)
  have h2 := fourth (n+2)
  have h5 := fourth (n+5)
  have h8 := fourth (n+8)
  have h9 := fourth (n+9)
  have h10 := fourth (n+10)
  simp only [Nat.add_assoc, Nat.reduceAdd] at *
  grind

theorem base : ∀ i : Fin 48, residual i.val = 0 := by decide

theorem recurrence (n : Nat) : residual n = 0 := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases h : n < 48
    · exact base ⟨n, h⟩
    · obtain ⟨k, rfl⟩ : ∃ k, n = k+48 := ⟨n-48, by omega⟩
      have eq := step k
      rw [ih (k+36) (by omega), ih (k+24) (by omega), ih (k+12) (by omega),
          ih k (by omega)] at eq
      omega

def initial (n : Nat) :=
  a n - (if 1 ≤ n then a (n-1) else 0) - (if 2 ≤ n then a (n-2) else 0)
    + (if 5 ≤ n then 2*a (n-5) else 0) - (if 8 ≤ n then a (n-8) else 0)
    - (if 9 ≤ n then a (n-9) else 0)

theorem numerator :
    (List.range 10).map initial =
    ([0, 1, 3, 8, 17, 21, 21, 16, 7, 3] : List Int).map (144 * ·) := by decide

#print axioms fourth
#print axioms recurrence
#print axioms numerator

end LatticeCounts

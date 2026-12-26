import Std

namespace DiceDensity

def faces (x : Fin 3) : List Nat :=
  if x = 0 then [2,3,5] else if x = 1 then [1,4,5] else [1,3,6]

def wins (x y : Fin 3) : Nat :=
  ((faces x).flatMap fun a => (faces y).filter fun b => b < a).length

theorem letter : ∀ x y : Fin 3, wins x y = 3 + if x = y then 0 else 1 := by
  decide

def nz (x : Fin 3) : Nat := if x = 0 then 0 else 1

/-- Differences on the three affected columns after crossing either way. -/
theorem internal : ∀ s t : Fin 3, s ≠ 0 → t ≠ 0 →
    nz (1+s) + nz (1-s) + nz t = 2 ∧
    nz (1-s) + nz (1+s) + nz (0-t) = 2 := by
  decide

def change (a z : Fin 3) : Int := (nz (a+z) : Int) - nz a

theorem externalTable :
    (change 0 1, change 0 2) = (1, 1) ∧
    (change 1 2, change 1 1) = (-1, 0) ∧
    (change 1 1, change 1 2) = (0, -1) := by
  decide

/-- At most H shared zeros and 4H shared ones are sufficient. -/
theorem repair (a b goal H : Int)
    (ha : -H ≤ a-goal ∧ a-goal ≤ H) (hb : -H ≤ b-goal ∧ b-goal ≤ H) :
    ∃ k f s : Int, 0 ≤ k ∧ k ≤ H ∧ 0 ≤ f ∧ 0 ≤ s ∧ f+s ≤ 4*H ∧
      a+k-f = goal ∧ b+k-s = goal := by
  let k := max 0 (max (goal-a) (goal-b))
  refine ⟨k, a+k-goal, b+k-goal, ?_⟩
  unfold k
  omega

/-- Two available signs can achieve any residual sum. -/
theorem lastTwo : ∀ r : Fin 3, ∃ a b : Fin 3,
    a ≠ 0 ∧ b ≠ 0 ∧ r+a+b = 0 := by
  decide

/-- A load within a unit of a balanced average is in the required range.
    Here c is the number of flexible columns and t the total remaining load. -/
theorem balanced (m d c t k : Int) (hm : 0 < m) (hd : 0 ≤ d ∧ 100*d ≤ m)
    (hc : c = m-2*d)
    (ht : 6*48*m ≤ 100*t ∧ 100*t ≤ 7*51*m)
    (hk : (k-1)*c < t ∧ t < (k+1)*c) : 2 ≤ k ∧ k ≤ 4 := by
  have cp : 0 ≤ c := by omega
  constructor
  · by_cases h : 2 ≤ k
    · exact h
    have hmul := Int.mul_le_mul_of_nonneg_right (show k+1 ≤ 2 by omega) cp
    omega
  · by_cases h : k ≤ 4
    · exact h
    have hmul := Int.mul_le_mul_of_nonneg_right (show 4 ≤ k-1 by omega) cp
    omega

/-- For any admissible number of ordinary nodes, the attainable lengths
    fill the central interval using at most twelve extra cycles. -/
theorem residues (L M : Nat) (lo : 156+12*129999 ≤ L) (hi : L ≤ 13*M) :
    ∃ q k : Nat, q ≤ 12 ∧ 12 ≤ k ∧ k ≤ M ∧ L = 13*k+q*129999 := by
  let q := (13 - L % 13) % 13
  refine ⟨q, (L-q*129999)/13, ?_⟩
  unfold q
  omega

#print axioms letter
#print axioms internal
#print axioms externalTable
#print axioms repair
#print axioms lastTwo
#print axioms balanced
#print axioms residues

end DiceDensity

import Std

namespace ClusteringForest

def trace (F T : Nat → Nat) : Nat → Nat → List Nat
  | 0, _ => []
  | k+1, i => F i :: trace F T k (T i)

def avoids (edge : Nat → Prop) (T : Nat → Nat) : Nat → Nat → Prop
  | 0, _ => True
  | k+1, i => ¬ edge i ∧ avoids edge T k (T i)

/-- For a stable shift on contiguous blocks, equality of the two adjacent
traces is exactly absence of a block end on the lower trajectory.
Using an explicit bound lets us work with zero-based natural indices. -/
theorem adjacent (F T : Nat → Nat) (edge : Nat → Prop) (n : Nat)
    (color : ∀ i, i+1 < n → (F i = F (i+1) ↔ ¬edge i))
    (shift : ∀ i, i+1 < n → ¬edge i → T (i+1) = T i + 1)
    (bound : ∀ i, i < n → T i < n)
    (k i : Nat) (hi : i+1 < n) :
    trace F T k i = trace F T k (i+1) ↔ avoids edge T k i := by
  induction k generalizing i with
  | zero => simp [trace, avoids]
  | succ k ih =>
    simp only [trace, avoids, List.cons.injEq, color i hi]
    by_cases h : edge i
    · simp [h]
    · have ht := shift i hi h
      have hb := bound (i+1) hi
      rw [ht] at hb
      rw [ht, ih (T i) hb]

#print axioms adjacent
end ClusteringForest

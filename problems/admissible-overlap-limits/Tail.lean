import Std

namespace AdmissibleOverlaps

/-- Clearing k! (k+1)! and k (k+1) from the telescoping bound
1/(k+1)! ≤ 1/(k k!) − 1/((k+1)(k+1)!). -/
theorem factorial_step (k : Nat) : k * (k+1) + k ≤ (k+1) * (k+1) := by
  rw [Nat.add_mul, Nat.one_mul]
  omega

/-- Each excluded class has a unique first unwanted overlap. -/
theorem first_hit (overlap : Nat → Prop) (m n : Nat) :
    (∃ i, m < i ∧ i ≤ n ∧ overlap i) →
    ∃ j, (m < j ∧ j ≤ n ∧ overlap j ∧ ∀ i, m < i → i < j → ¬overlap i) ∧
    ∀ a, (m < a ∧ a ≤ n ∧ overlap a ∧ ∀ i, m < i → i < a → ¬overlap i) → a = j := by
  intro h
  have aux : ∀ t, (∃ i, m < i ∧ i ≤ t ∧ overlap i) →
      ∃ j, m < j ∧ j ≤ t ∧ overlap j ∧ ∀ i, m < i → i < j → ¬overlap i := by
    intro t
    induction t with
    | zero => rintro ⟨i, hi, ht, _⟩; omega
    | succ t ih =>
      rintro ⟨i, hi, ht, ho⟩
      by_cases h' : ∃ i, m < i ∧ i ≤ t ∧ overlap i
      · obtain ⟨j, hj, hle, hjo, hz⟩ := ih h'
        exact ⟨j, hj, by omega, hjo, hz⟩
      · exact ⟨i, hi, ht, ho, fun a ha hb hc => h' ⟨a, ha, by omega, hc⟩⟩
  obtain ⟨j, hj, ht, hjo, hz⟩ := aux n h
  refine ⟨j, ⟨hj, ht, hjo, hz⟩, ?_⟩
  rintro i ⟨hi, _, hio, hw⟩
  by_cases h1 : i < j
  · exact (hz i hi h1 hio).elim
  by_cases h2 : j < i
  · exact (hw j hj h2 hjo).elim
  omega

#print axioms factorial_step
#print axioms first_hit
end AdmissibleOverlaps

import Std

namespace RomanOverlap

def pairs (ms : List Nat) : Nat := (ms.map (fun m => m * (m-1))).sum
def excess (ms : List Nat) : Nat := (ms.map (fun m => m-1)).sum

theorem bound (cap : Nat) (ms : List Nat) (h : ∀ m ∈ ms, m ≤ cap) :
    pairs ms ≤ cap * excess ms := by
  induction ms with
  | nil => simp [pairs, excess]
  | cons x xs ih =>
    have first := Nat.mul_le_mul_right (x-1) (h x (by simp))
    have tail := ih (fun y hy => h y (by simp [hy]))
    simp only [pairs, excess, List.map_cons, List.sum_cons, Nat.mul_add] at *
    exact Nat.add_le_add first tail

theorem tight (cap : Nat) (ms : List Nat) (h : ∀ m ∈ ms, m ≤ cap) :
    pairs ms = cap * excess ms ↔ ∀ m ∈ ms, m ≤ 1 ∨ m = cap := by
  induction ms with
  | nil => simp [pairs, excess]
  | cons x xs ih =>
    have hx := h x (by simp)
    have ht : ∀ m ∈ xs, m ≤ cap := fun m hm => h m (by simp [hm])
    have first := Nat.mul_le_mul_right (x-1) hx
    have tail := bound cap xs ht
    have eq : x*(x-1) = cap*(x-1) ↔ x ≤ 1 ∨ x = cap := by
      constructor
      · intro he
        by_cases h1 : x ≤ 1
        · exact Or.inl h1
        · exact Or.inr (Nat.eq_of_mul_eq_mul_right (by omega : 0 < x-1) he)
      · rintro (h1|he)
        · simp [show x-1 = 0 by omega]
        · rw [he]
    change x*(x-1) + pairs xs = cap*((x-1) + excess xs) ↔ _
    rw [Nat.mul_add, List.forall_mem_cons, ← ih ht, ← eq]
    omega

/-- Algebra after counting the incidence of the uncovered set with one
endpoint of a minimizing pair. The SRG parameter relation is an input. -/
theorem strict_extension (n d l m p : Int)
    (hd : 1 < d) (hl : 0 ≤ l) (hgap : l ≤ d-2)
    (rel : m*(n-d-1) = d*(d-1-l))
    (choice : (p=2 ∧ l+2 ≤ m) ∨ (p=1 ∧ m ≤ l+2)) :
    m*(n-2) ≠ (d+1)*(d+1-p) := by
  intro bad
  rcases choice with ⟨rfl,h⟩|⟨rfl,h⟩
  · have aux := Int.mul_nonneg (show 0 ≤ d-1 by omega) (show 0 ≤ m-(l+2) by omega)
    grind
  · have aux := Int.mul_nonneg (show 0 ≤ d-1 by omega) (show 0 ≤ l+2-m by omega)
    grind

#print axioms bound
#print axioms tight
#print axioms strict_extension
end RomanOverlap

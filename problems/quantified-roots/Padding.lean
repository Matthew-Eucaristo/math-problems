import Std

namespace Padding

/-- No core class has room left when their collective capacity is used. -/
theorem full (M : Nat) (xs : List Nat) (bound : ∀ a ∈ xs, a ≤ M)
    (total : xs.sum = xs.length * M) : ∀ a ∈ xs, a = M := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have top : x ≤ M := bound x (by simp)
    have rest : ∀ a ∈ xs, a ≤ M := fun a ha => bound a (by simp [ha])
    have cap : ∀ ys : List Nat, (∀ a ∈ ys, a ≤ M) → ys.sum ≤ ys.length * M := by
      intro ys
      induction ys with
      | nil => simp
      | cons y ys h =>
        intro hle
        have hy := hle y (by simp)
        have hz := h (fun a ha => hle a (by simp [ha]))
        simp only [List.sum_cons, List.length_cons, Nat.succ_mul]
        omega
    have h := cap xs rest
    simp only [List.sum_cons, List.length_cons, Nat.succ_mul] at total
    intro a ha
    rcases List.mem_cons.mp ha with eq | mem
    · omega
    · exact ih rest (by omega) a mem

/-- Each of the r added decreasing blocks uses each old class once.
The list records the original contributions, allowing zero a priori. -/
theorem recover (m r : Nat) (xs : List Nat)
    (limit : ∀ a ∈ xs, a + r ≤ m + r)
    (cover : (xs.map (· + r)).sum = xs.length * (m+r)) :
    ∀ a ∈ xs, a = m := by
  have h := full (m+r) (xs.map (· + r)) (by
    intro b hb
    obtain ⟨a, ha, rfl⟩ := List.mem_map.mp hb
    exact limit a ha) (by simpa using cover)
  intro a ha
  have eq := h (a+r) (List.mem_map.mpr ⟨a, ha, rfl⟩)
  omega

/-- Position tags are false in the core and true in the lower tail.
If the last entry is in the tail, the middle one exceeds it in value. -/
theorem noCross312 (a b c : Nat) (tailA tailB tailC : Bool)
    (pos : tailA = true → tailB = true) (pos' : tailB = true → tailC = true)
    (desc : tailC = true → b > c) (pat : a > c ∧ c > b) :
    tailA = false ∧ tailB = false ∧ tailC = false := by
  have hn : tailC ≠ true := fun t => (Nat.not_lt_of_ge (Nat.le_of_lt (desc t))) pat.2
  cases tailA <;> cases tailB <;> cases tailC <;> simp_all

theorem size (k m r t M : Nat) (hm : M = m+r) (pos : 0 < M) :
    k*m + r*k + t + (M-1)*t = (k+t)*M := by
  have h : (M-1).succ = M := by omega
  have core : k*m + r*k = k*M := by rw [hm, Nat.mul_add, Nat.mul_comm r]
  rw [core, Nat.add_mul, Nat.add_assoc, Nat.mul_comm (M-1),
    Nat.add_comm t (t * (M-1)), ← Nat.mul_succ, h]

#print axioms full
#print axioms recover
#print axioms noCross312
#print axioms size

end Padding

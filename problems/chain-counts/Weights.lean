import Std

namespace ChainWeights

/-- The labels available to a chain are exactly its unoccupied slots. -/
theorem vacancies (m : Nat) (ds : List Nat) (bound : ∀ d ∈ ds, d ≤ m) :
    (ds.map (m - ·)).sum + ds.sum = ds.length*m := by
  induction ds with
  | nil => simp
  | cons d ds ih =>
    have hd := bound d (by simp)
    have h := ih (fun a ha => bound a (by simp [ha]))
    simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.succ_mul]
    omega

theorem extend (m w : Nat) (ds : List Nat) (bound : ∀ d ∈ ds, d ≤ m) :
    (ds.map (fun d => w * (m-d))).sum = w * (ds.length*m - ds.sum) := by
  have factor : ∀ l : List Nat, (l.map (fun x => w*x)).sum = w*l.sum := by
    intro l
    induction l with
    | nil => simp
    | cons x l ih => simp [ih, Nat.mul_add]
  have h := vacancies m ds bound
  have eq : ds.length*m - ds.sum = (ds.map (m - ·)).sum := by omega
  rw [eq, ← factor]
  simp [Function.comp_def]

/-- Full capacity forces every chain to have the same length. -/
theorem terminal (m : Nat) (ds : List Nat) (bound : ∀ d ∈ ds, d ≤ m)
    (sat : ds.sum = ds.length*m) : ∀ d ∈ ds, d = m := by
  induction ds with
  | nil => simp
  | cons d ds ih =>
    have hd := bound d (by simp)
    have rest : ∀ a ∈ ds, a ≤ m := fun a ha => bound a (by simp [ha])
    have h := vacancies m ds rest
    simp only [List.sum_cons, List.length_cons, Nat.succ_mul] at sat
    intro x hx
    rcases List.mem_cons.mp hx with eq | mem
    · omega
    · exact ih rest (by omega) x mem

#print axioms vacancies
#print axioms extend
#print axioms terminal

end ChainWeights

import Std

namespace RootSums

/-- The list repeats a summand for each copy of that partition. -/
theorem outgoing (ks : List Nat) (m : Nat) :
    (ks.map (fun k => m*k)).sum = m*ks.sum := by
  induction ks with
  | nil => simp
  | cons k ks ih => simp [ih, Nat.mul_add]

/-- Incoming totals on the neighboring slots, restricted to the chosen entries. -/
theorem hall (n u : Nat) (pos : 0 < n) (weights : List Nat)
    (bounded : ∀ w ∈ weights, w ≤ n)
    (total : weights.sum = u*n) : u ≤ weights.length := by
  have cap : ∀ ws : List Nat, (∀ w ∈ ws, w ≤ n) → ws.sum ≤ ws.length*n := by
    intro ws
    induction ws with
    | nil => simp
    | cons w ws ih =>
      intro hw
      have h := hw w (by simp)
      have hr := ih (fun a ha => hw a (by simp [ha]))
      simp only [List.sum_cons, List.length_cons, Nat.succ_mul]
      omega
  apply Nat.le_of_mul_le_mul_right _ pos
  rw [← total]
  exact cap weights bounded

/-- Every odd d at least an odd p is forced by a 2-root and a p-root,
provided the closure property is available at d. -/
theorem oddTail (p d : Nat) (hp : p%2=1) (hd : d%2=1) (le : p ≤ d) :
    ∃ r, d = p+2*r := by
  exact ⟨d/2-p/2, by omega⟩

theorem forbidden30 (feasible : Nat → Prop)
    (add : feasible 2 → feasible 3 → feasible 5)
    (profile : ∀ d, d ∈ [2,3,5,6,10,15] → (feasible d ↔ 2 ∣ d ∨ 3 ∣ d)) :
    False := by
  have a := (profile 2 (by simp)).mpr (by decide)
  have b := (profile 3 (by simp)).mpr (by decide)
  have c := (profile 5 (by simp)).mp (add a b)
  exact (by decide : ¬ (2 ∣ 5 ∨ 3 ∣ 5)) c

#print axioms outgoing
#print axioms hall
#print axioms oddTail
#print axioms forbidden30

end RootSums

import Std

namespace Forest

/-- An expression for a graph built by disjoint union and adjoining a
universal vertex. The interpretation as a graph is in the written proof. -/
inductive Expr where
  | empty
  | union (a b : Expr)
  | add (a : Expr)

def size : Expr → Nat
  | .empty => 0
  | .union a b => size a + size b
  | .add a => size a + 1

def fee (h b : Nat) := (b + h - 1) / h

def cost (h : Nat) : Expr → Nat
  | .empty => 0
  | .union a b => cost h a + cost h b
  | .add a => max (cost h a) (fee h (size a + 1))

def pick (H : Nat) : Expr → List Nat
  | .empty => []
  | .union a b => pick H a ++ pick H b
  | .add a =>
    if cost H a < fee H (size a + 1) then [size a + 1] else pick H a

def bill (h : Nat) (bs : List Nat) := (bs.map (fee h)).sum

theorem sizes (H : Nat) (g : Expr) :
    (pick H g).sum ≤ size g ∧ ∀ b ∈ pick H g, 0 < b := by
  induction g with
  | empty => simp [pick, size]
  | union a b ia ib =>
    constructor
    · simp only [pick, size, List.sum_append]
      exact Nat.add_le_add ia.1 ib.1
    · intro x hx
      simp only [pick, List.mem_append] at hx
      exact hx.elim (ia.2 x) (ib.2 x)
  | add a ih =>
    simp only [pick, size]
    split
    · simp
    · exact ⟨Nat.le_succ_of_le ih.1, ih.2⟩

theorem tight (H : Nat) (g : Expr) : bill H (pick H g) = cost H g := by
  induction g with
  | empty => rfl
  | union a b ia ib =>
    simp only [bill, pick, cost, List.map_append, List.sum_append] at *
    rw [ia, ib]
  | add a ih =>
    simp only [pick, cost]
    split
    next h => simp [bill, Nat.max_eq_right (Nat.le_of_lt h)]
    next h => rw [ih, Nat.max_eq_left (Nat.le_of_not_lt h)]

theorem dominated (H h : Nat) (g : Expr) : bill h (pick H g) ≤ cost h g := by
  induction g with
  | empty => exact Nat.le_refl _
  | union a b ia ib =>
    simp only [bill, pick, cost, List.map_append, List.sum_append] at *
    exact Nat.add_le_add ia ib
  | add a ih =>
    simp only [pick, cost]
    split
    · simp only [bill, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, Nat.add_zero]
      exact Nat.le_max_right _ _
    · exact Nat.le_trans ih (Nat.le_max_left _ _)

#print axioms sizes
#print axioms tight
#print axioms dominated
end Forest

import Std

namespace Blocks

/-- A positive block has length x+1. -/
def fee (h x : Nat) := x / h + 1

theorem capacity (x h k : Nat) (pos : 0 < h) :
    fee h x ≤ k ↔ x + 1 ≤ k * h := by
  unfold fee
  exact Nat.div_lt_iff_lt_mul pos

theorem endpoint (x H h : Nat) (pos : 0 < H) :
    fee H (x / H * H) = fee H x ∧ fee h (x / H * H) ≤ fee h x := by
  unfold fee
  rw [Nat.mul_div_cancel _ pos]
  exact ⟨rfl, Nat.add_le_add_right (Nat.div_le_div_right (Nat.div_mul_le_self x H)) 1⟩

def cost (h : Nat) (xs : List Nat) := (xs.map (fee h)).sum

/-- Lift a weighted bound tested only at the lower endpoints of the
demand intervals to every list of positive blocks with lengths ≤ n. -/
theorem lift (H a b c u v w z n : Nat) (pos : 0 < H)
    (bound : ∀ t, t * H < n →
      u * fee H (t * H) ≤ v * fee a (t * H) + w * fee b (t * H) + z * fee c (t * H))
    (xs : List Nat) (small : ∀ x ∈ xs, x < n) :
    u * cost H xs ≤ v * cost a xs + w * cost b xs + z * cost c xs := by
  induction xs with
  | nil => simp [cost]
  | cons x xs ih =>
    have rest := ih (fun y hy => small y (List.mem_cons_of_mem x hy))
    have step := bound (x / H) (Nat.lt_of_le_of_lt (Nat.div_mul_le_self x H)
      (small x (by simp)))
    rw [(endpoint x H a pos).1] at step
    have va := Nat.mul_le_mul_left v (endpoint x H a pos).2
    have wb := Nat.mul_le_mul_left w (endpoint x H b pos).2
    have zc := Nat.mul_le_mul_left z (endpoint x H c pos).2
    simp only [cost, List.map_cons, List.sum_cons, Nat.mul_add] at rest ⊢
    omega

theorem transfer (x y z d a b c k u v w s : Nat)
    (bound : u * d ≤ v * x + w * y + s * z)
    (hx : x ≤ a) (hy : y ≤ b) (hz : z ≤ c)
    (gap : v * a + w * b + s * c < u * (k + 1)) : d ≤ k := by
  apply Nat.le_of_not_lt
  intro fail
  have := Nat.mul_le_mul_left u (show k + 1 ≤ d by omega)
  have := Nat.mul_le_mul_left v hx
  have := Nat.mul_le_mul_left w hy
  have := Nat.mul_le_mul_left s hz
  omega

def exampleCost (j : Nat) :=
  cost (750168042779 / j) [8692192958, 14774218252, 726693265647]

theorem fees :
    exampleCost 863 = 863 ∧ exampleCost 17161 = 17161 ∧
    exampleCost 50653 = 50653 ∧ exampleCost 179339 = 179340 := by decide

#print axioms capacity
#print axioms endpoint
#print axioms lift
#print axioms transfer
#print axioms fees
end Blocks

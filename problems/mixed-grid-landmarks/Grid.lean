import Std

namespace GridLandmarks

def dist (x y : Nat) := (x-y) + (y-x)
def equalAt (i j k l x y : Nat) : Prop :=
  dist x i + dist y j = dist x k + dist y l

theorem left_side (i k x : Nat) (h : i < k) :
    dist x k ≤ dist x i + (k-i) ∧
    (dist x k = dist x i + (k-i) ↔ x ≤ i) := by
  by_cases a : x ≤ i <;> by_cases b : x ≤ k <;>
    unfold dist <;> omega

theorem right_side (i k x : Nat) (h : i < k) :
    dist x i ≤ dist x k + (k-i) ∧
    (dist x i = dist x k + (k-i) ↔ k ≤ x) := by
  by_cases a : x ≤ i <;> by_cases b : x ≤ k <;>
    unfold dist <;> omega

theorem offsets (i j k l x y : Nat) (hx : i < k) (hy : j < l)
    (left : equalAt i j k l 0 y) (bottom : equalAt i j k l x 0) :
    k-i = l-j := by
  have a := (left_side i k 0 hx).2.mpr (Nat.zero_le _)
  have b := (left_side j l 0 hy).2.mpr (Nat.zero_le _)
  have c := (right_side j l y hy).1
  have d := (right_side i k x hx).1
  unfold equalAt at *
  omega

theorem opposite_quadrants (i j k l x y : Nat) (hx : i < k) (hy : j < l)
    (offsets_eq : k-i = l-j) (h : equalAt i j k l x y) :
    x ≤ i ↔ l ≤ y := by
  rw [← (left_side i k x hx).2, ← (right_side j l y hy).2]
  unfold equalAt at h
  omega

theorem step (x i : Nat) :
    dist x (i+1) = if x ≤ i then dist x i + 1 else dist x i - 1 := by
  unfold dist
  split <;> omega

theorem diagonal (i j x y : Nat) (h : x ≤ i ↔ j < y) :
    equalAt i j (i+1) (j+1) x y := by
  unfold equalAt
  rw [step, step]
  split <;> split <;> unfold dist <;> omega

theorem parity (i x : Nat) : (dist x i + x)%2 = i%2 := by
  by_cases h : x ≤ i <;> unfold dist <;> omega

theorem incompatible (top bottom p q : Nat)
    (a : top ≤ p) (b : p < bottom) (c : q < top) (d : bottom ≤ q) : False := by
  omega

#print axioms offsets
#print axioms opposite_quadrants
#print axioms diagonal
#print axioms parity
#print axioms incompatible
end GridLandmarks

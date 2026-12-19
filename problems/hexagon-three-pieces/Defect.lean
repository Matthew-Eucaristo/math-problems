import Std

namespace Hexagon

def rho (m : Nat) := (m + 4*((m+1)/4) - 2*min m (4*((m+1)/4)))

theorem best_cut (m : Nat) (hm : 0 < m) :
    (m+1)/4 < m ∧ rho m ≤ 2 ∧
    ∀ w : Nat, rho m ≤ m + 4*w - 2*min m (4*w) := by
  unfold rho
  refine ⟨by omega, by omega, ?_⟩
  intro w
  by_cases h : w ≤ (m+1)/4 <;> omega

theorem different_sides (n x : Nat) (lo : n < x) (hi : x < 2*n) :
    let w := (x-n+1)/4
    let a := 2*n-x
    let b := n-a-w
    0 < a ∧ a < n ∧ 0 < b ∧ b < n ∧
    (w = 0 ∨ (n-w ≤ n ∧ n < n+a ∧ n < n+w)) ∧
    (w = 0 → a < n ∧ n < x) := by
  dsimp
  omega

def tCost (n y e : Nat) :=
  let g := (3*n-y)*rho (y-n)
  max g ((3*e+g+1)/2)

def chords (a b : Nat) := max (a+b) (max (2*a-b) (2*b-a))

def optimum (n x a b : Nat) :=
  min (tCost n x a) (min (tCost n (x+1) b) (chords a b))

theorem two_neighbor_bound (n x a b : Nat) (hx : 3*n ≤ 2*x) (hs : a+b = 2*x+1)
    (lo : n < x) :
    optimum n x a b ≤ 2*x+1 := by
  have h (y : Nat) (p : x ≤ y) :
      (3*n-y)*rho (y-n) ≤ 2*x := by
    have := Nat.mul_le_mul (show 3*n-y ≤ x by omega) (best_cut (y-n) (by omega)).2.1
    omega
  have := h x (by omega)
  have := h (x+1) (by omega)
  simp only [optimum, tCost, chords]
  omega

def err (n y : Nat) := (3*n*n - y*y) + (y*y - 3*n*n)

theorem remote (n x y : Nat) (lo : x*x < 3*n*n) (hi : 3*n*n < (x+1)*(x+1))
    (p : y ≠ x) (q : y ≠ x+1) : 2*x ≤ err n y := by
  unfold err
  by_cases e : y < x
  · have h : y*y + 2*x ≤ x*x + 1 := by
      have le := Nat.mul_le_mul (show y ≤ x-1 by omega) (show y ≤ x-1 by omega)
      have eq : (x-1)*(x-1)+2*x = x*x+1 := by
        cases x with
        | zero => omega
        | succ x => simp only [Nat.add_sub_cancel]; grind
      omega
    omega
  · have := Nat.mul_le_mul (show x+2 ≤ y by omega) (show x+2 ≤ y by omega)
    have eq : (x+2)*(x+2) = (x+1)*(x+1)+2*x+3 := by grind
    omega

inductive Bound (n : Nat) (d : Nat) : Prop where
  | apex : 12*n-5 ≤ d → Bound n d
  | large : 3*(n*n) ≤ 2*d → Bound n d
  | tee (y : Nat) : tCost n y (err n y) ≤ d → Bound n d
  | parallel (y z : Nat) : y < z →
      3*err n y ≤ 2*d → 3*err n z ≤ 2*d →
      (y*y < 3*n*n → 3*n*n < z*z → chords (err n y) (err n z) ≤ d) → Bound n d

theorem lower_bound (n x d : Nat) (hn : 4 ≤ n) (hx : 3*n ≤ 2*x) (h2 : x+1 < 2*n)
    (lo : x*x < 3*n*n) (hi : 3*n*n < (x+1)*(x+1)) (hd : Bound n d) :
    optimum n x (err n x) (err n (x+1)) ≤ d := by
  have eq : (x+1)*(x+1) = x*x+2*x+1 := by grind
  have hs : err n x + err n (x+1) = 2*x+1 := by unfold err; omega
  have ub := two_neighbor_bound n x _ _ hx hs (by omega)
  have close (y : Nat) (h : 3*err n y ≤ 2*d) (small : d ≤ 2*x+1) : y = x ∨ y = x+1 := by
    by_cases p : y = x
    · exact .inl p
    by_cases q : y = x+1
    · exact .inr q
    have := remote n x y lo hi p q
    omega
  by_cases small : d ≤ 2*x+1
  · cases hd with
    | apex h => omega
    | large h =>
      have := Nat.mul_le_mul_right n hn
      omega
    | tee y h =>
      have h' : 3*err n y ≤ 2*d := by simp only [tCost] at h; omega
      rcases close y h' small with rfl | rfl <;> unfold optimum <;> omega
    | parallel y z hyz h g both =>
      have := close y h small
      have := close z g small
      have ey : y = x := by omega
      have ez : z = x+1 := by omega
      subst y z
      have := both lo hi
      unfold optimum
      omega
  · omega

theorem exact_minimum (n x : Nat) (hn : 4 ≤ n) (hx : 3*n ≤ 2*x) (h2 : x+1 < 2*n)
    (lo : x*x < 3*n*n) (hi : 3*n*n < (x+1)*(x+1)) :
    let d := optimum n x (err n x) (err n (x+1))
    Bound n d ∧ ∀ other, Bound n other → d ≤ other := by
  dsimp only
  refine ⟨?_, fun other => lower_bound n x other hn hx h2 lo hi⟩
  generalize ea : err n x = a
  generalize eb : err n (x+1) = b
  unfold optimum
  by_cases h : tCost n x a ≤ min (tCost n (x+1) b) (chords a b)
  · rw [Nat.min_eq_left h]
    exact Bound.tee x (by simp [ea])
  · rw [Nat.min_eq_right (by omega)]
    by_cases g : tCost n (x+1) b ≤ chords a b
    · rw [Nat.min_eq_left g]
      exact Bound.tee (x+1) (by simp [eb])
    · rw [Nat.min_eq_right (by omega)]
      apply Bound.parallel x (x+1) (by omega)
      all_goals simp only [ea, eb, chords] <;> omega

#print axioms exact_minimum
#print axioms best_cut
#print axioms different_sides
#print axioms two_neighbor_bound
#print axioms lower_bound
end Hexagon

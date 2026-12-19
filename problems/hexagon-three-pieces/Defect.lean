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

namespace Hexagon

theorem not_square (n y : Nat) (hn : 0 < n) : y*y ≠ 3*n*n := by
  induction n using Nat.strongRecOn generalizing y with
  | ind n ih =>
    intro eq
    have div (a : Nat) (h : (a*a)%3 = 0) : a%3 = 0 := by
      rw [Nat.mul_mod] at h
      have : a%3 = 0 ∨ a%3 = 1 ∨ a%3 = 2 := by omega
      rcases this with h'|h'|h'
      · exact h'
      · simp [h'] at h
      · simp [h'] at h
    have y3 : y = 3*(y/3) := by
      have := div y (by rw [eq,Nat.mul_assoc]; omega)
      omega
    have e : n*n = 3*(y/3)*(y/3) := by
      have h : (3*(y/3))*(3*(y/3)) = 3*n*n := by rw [← y3,eq]
      grind
    have n3 : n = 3*(n/3) := by
      have := div n (by rw [e,Nat.mul_assoc]; omega)
      omega
    apply ih (n/3) (by omega) (y/3) (by omega)
    have h : (3*(n/3))*(3*(n/3)) = 3*(y/3)*(y/3) := by rw [← n3,e]
    grind

theorem brackets (n : Nat) (hn : 4 ≤ n) :
    let x := Nat.sqrt (3*n*n)
    x*x < 3*n*n ∧ 3*n*n < (x+1)*(x+1) ∧ 3*n ≤ 2*x ∧ x+1 < 2*n := by
  let x := Nat.sqrt (3*n*n)
  have lo : x*x < 3*n*n := Nat.lt_of_le_of_ne (Nat.sqrt_le _) (not_square n x (by omega))
  have hi : 3*n*n < (x+1)*(x+1) := Nat.lt_succ_sqrt _
  refine ⟨lo,hi,?_,?_⟩
  · apply Classical.byContradiction
    intro h
    have le : 2*(x+1) ≤ 3*n+1 := by omega
    have a := Nat.mul_le_mul le le
    have b := Nat.mul_le_mul_right n hn
    grind
  · apply Classical.byContradiction
    intro h
    let t := 2*n-1
    have te : t+1 = 2*n := by omega
    have le : t ≤ x := by omega
    have a := Nat.mul_le_mul le le
    have b := Nat.mul_le_mul_right n hn
    have e : t*t + 4*n = 4*n*n+1 := by
      have hsq := congrArg (fun z : Nat => z*z) te
      grind
    rw [Nat.mul_assoc 3] at lo
    rw [Nat.mul_assoc 4] at e
    omega

def formula (n : Nat) :=
  let x := Nat.sqrt (3*n*n)
  if n < 4 then tCost n x (err n x) else optimum n x (err n x) (err n (x+1))

theorem small (n : Nat) (hn : n = 2 ∨ n = 3) :
    Bound n (formula n) ∧ ∀ d, Bound n d → formula n ≤ d := by
  constructor
  · unfold formula
    rw [ite_eq_left (by omega)]
    exact Bound.tee _ (Nat.le_refl _)
  · intro d hd
    have a : formula 2 = 6 := by decide +kernel
    have b : formula 3 = 8 := by decide +kernel
    have f : formula n = (if n = 2 then 6 else 8) := by rcases hn with rfl|rfl <;> assumption
    have near (y : Nat) (e : 3*err n y ≤ 2*d) (bad : d < formula n) :
        (n = 2 ∧ y = 3) ∨ (n = 3 ∧ y = 5) := by
      unfold err at e
      have sq (i : Nat) : y ≤ i → y*y ≤ i*i := fun h => Nat.mul_le_mul h h
      have sq' (i : Nat) : i ≤ y → i*i ≤ y*y := fun h => Nat.mul_le_mul h h
      have := sq 2
      have := sq 4
      have := sq' 4
      have := sq' 6
      rcases hn with rfl|rfl <;> simp at f e <;> omega
    apply Nat.le_of_not_gt
    intro bad
    cases hd with
    | apex => rcases hn with rfl|rfl <;> omega
    | large => rcases hn with rfl|rfl <;> omega
    | tee y le =>
      have e : 3*err n y ≤ 2*d := by simp only [tCost] at le; omega
      rcases near y e bad with ⟨rfl,rfl⟩|⟨rfl,rfl⟩
      · rw [show tCost 2 3 (err 2 3) = 6 by decide] at le; omega
      · rw [show tCost 3 5 (err 3 5) = 8 by decide] at le; omega
    | parallel y z lt e g => have := near y e bad; have := near z g bad; omega

theorem all_sizes (n : Nat) (hn : 2 ≤ n) :
    Bound n (formula n) ∧ ∀ d, Bound n d → formula n ≤ d := by
  by_cases h : n < 4
  · exact small n (by omega)
  have b := brackets n (by omega)
  unfold formula
  rw [ite_eq_right h]
  exact exact_minimum n _ (by omega) b.2.2.1 b.2.2.2 b.1 b.2.1

#print axioms all_sizes
end Hexagon

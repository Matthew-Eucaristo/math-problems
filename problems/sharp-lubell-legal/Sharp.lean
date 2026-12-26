import Std

/-! Yuan Si's strong Lubell conjecture. Weights are scaled by n(n-1).
Local ratios are stated with the binomial denominator cleared. -/
namespace SharpLubell

section Structure
variable {α : Type} (lt : α → α → Prop)
def tied (x y : α) := ¬lt x y ∧ ¬lt y x
def legal := ∀ x y z, lt x y → tied lt x z → tied lt y z → False

theorem trans_tied (ok : legal lt) {x y z} (h : tied lt x y) (g : tied lt y z) :
    tied lt x z :=
  ⟨fun l => ok x z y l h ⟨g.2,g.1⟩, fun l => ok z x y l ⟨g.2,g.1⟩ h⟩

theorem ordered_classes (ok : legal lt) (tr : ∀ x y z, lt x y → lt y z → lt x z)
    {x y x' y'} (h : lt x y) (p : tied lt x x') (q : tied lt y y') : lt x' y' := by
  have a : lt x' y := by
    apply Classical.byContradiction
    intro no
    exact ok x y x' h p ⟨fun r => p.1 (tr x y x' h r), no⟩
  apply Classical.byContradiction
  intro no
  exact ok x' y y' a ⟨no, fun r => q.2 (tr y' x' y r a)⟩ q
end Structure

def C : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _+1 => 0
  | n+1, k+1 => C n k + C n (k+1)

theorem C_pascal (n k : Nat) : C (n+1) (k+1) = C n k + C n (k+1) := rfl
theorem C_zero (n : Nat) : C n 0 = 1 := by simp [C]

theorem C_inc (n m j : Nat) (h : n ≤ m) : C n j ≤ C m j := by
  induction h with
  | refl => exact Nat.le_refl _
  | step h ih =>
    cases j with
    | zero => simp [C]
    | succ j => rw [C]; omega

theorem C_above (n k : Nat) (h : n < k) : C n k = 0 := by
  induction n generalizing k with
  | zero => cases k <;> simp_all [C]
  | succ n ih =>
    cases k with
    | zero => omega
    | succ k => rw [C, ih k (by omega), ih (k+1) (by omega)]

theorem C_reflect (n a b : Nat) (h : a + b = n) : C n a = C n b := by
  induction n generalizing a b with
  | zero => have : a = b := by omega
            rw [this]
  | succ n ih =>
    cases a with
    | zero =>
      rw [show b = n+1 by omega, C_pascal n n, C_above n (n+1) (by omega),
          ih n 0 (by omega)]
      simp [C]
    | succ a =>
      cases b with
      | zero =>
        rw [show a = n by omega, C_pascal n n, C_above n (n+1) (by omega),
            ih n 0 (by omega)]
        simp [C]
      | succ b =>
        rw [C, C_pascal n b, ih a (b+1) (by omega), ih (a+1) b (by omega), Nat.add_comm]

theorem C_mid (n a b : Nat) (lo : a ≤ b) (hi : a + b ≤ n) : C n a ≤ C n b := by
  induction n generalizing a b with
  | zero => have : a = b := by omega
            rw [this]; exact Nat.le_refl _
  | succ n ih =>
    by_cases endpt : a + b = n+1
    · exact Nat.le_of_eq (C_reflect _ _ _ endpt)
    cases b with
    | zero => have : a = 0 := by omega
              rw [this]; exact Nat.le_refl _
    | succ b =>
      rw [C_pascal n b]
      cases a with
      | zero =>
        have g := ih 0 b (by omega) (by omega)
        rw [C] at g ⊢
        omega
      | succ a =>
        rw [C]
        exact Nat.add_le_add (ih a b (by omega) (by omega)) (ih (a+1) (b+1) lo (by omega))

theorem C_one (n : Nat) : C n 1 = n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [C_pascal n 0, C_zero, ih, Nat.add_comm]

theorem C_ratio (n j : Nat) : (j+1) * C (n+1) (j+1) = (n+1) * C n j := by
  induction n generalizing j with
  | zero =>
    cases j with
    | zero => rfl
    | succ j => rw [C_above 1 _ (by omega), C_above 0 _ (by omega)]; simp
  | succ n ih =>
    cases j with
    | zero => rw [C_one, C_zero]; simp
    | succ j =>
      have a := ih j
      have b := ih (j+1)
      rw [C_pascal (n+1) (j+1), C_pascal n j, C_pascal n (j+1)]
      rw [C_pascal n j] at a
      rw [C_pascal n (j+1)] at b
      grind

theorem C_two (n : Nat) : 2 * C n 2 = n * (n-1) := by
  cases n with
  | zero => rfl
  | succ m => rw [C_ratio m 1, C_one, Nat.add_sub_cancel]

/-- Minimum rank separation s from the ends in dimension n gives
the factor s/n, if the local layer embeds in layer s-1 of dimension n-1. -/
theorem layer_bound {n k d j : Nat} (h : d < n) (low : j+1 ≤ k) (high : j+1+k ≤ n) :
    n * C d j ≤ (j+1) * C n k := by
  have g := C_inc d (n-1) j (by omega)
  have f := C_ratio (n-1) j
  rw [Nat.sub_add_cancel (by omega : 1 ≤ n)] at f
  exact Nat.le_trans (Nat.mul_le_mul_left n g)
    (f ▸ Nat.mul_le_mul_left (j+1) (C_mid n (j+1) k low high))

theorem left_layer {n d j : Nat} (h : d ≤ n) (pos : 0 < j) (lt : j < d) :
    n * C d j ≤ d * C n j := by
  cases d with
  | zero => omega
  | succ d =>
    cases n with
    | zero => omega
    | succ n =>
      cases j with
      | zero => omega
      | succ j =>
        apply Nat.le_of_mul_le_mul_left _ (by omega : 0 < j+1)
        rw [Nat.mul_left_comm (j+1), C_ratio, Nat.mul_left_comm (j+1), C_ratio,
          Nat.mul_left_comm (n+1)]
        exact Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (C_inc d n j (by omega)))

theorem edge_layer {n a d j : Nat} (edge : a = 0 ∨ a+d = n) (fit : a+d ≤ n)
    (pos : 0 < j) (lt : j < d) : n * C d j ≤ d * C n (a+j) := by
  rcases edge with rfl | edge
  · rw [Nat.zero_add]; exact left_layer (by omega) pos lt
  rw [C_reflect n (a+j) (d-j) (by omega), C_reflect d j (d-j) (by omega)]
  exact left_layer (by omega) (by omega) (by omega)

theorem wide_layer {n a d j : Nat} (wide : 3 ≤ d) (left : 0 < a) (right : a+d < n)
    (pos : 0 < j) (lt : j < d) : n * C d j ≤ (d-1) * C n (a+j) := by
  by_cases low : 2*j ≤ d
  · exact Nat.le_trans (layer_bound (d := d) (j := j) (n := n) (k := a+j)
      (by omega) (by omega) (by omega)) (Nat.mul_le_mul_right _ (by omega))
  rw [C_reflect d j (d-j) (by omega)]
  exact Nat.le_trans (layer_bound (d := d) (j := d-j) (n := n) (k := a+j)
    (by omega) (by omega) (by omega)) (Nat.mul_le_mul_right _ (by omega))

def block (n a d : Nat) : Nat :=
  if d = 1 then 0 else
  if a = 0 ∨ a+d = n then d*(n-1) else d*(n-1)-2

def cut (n t : Nat) : Nat :=
  if t = n then 0 else if t = 1 ∨ t+1 = n then n-1 else 2

/-- Scaled contribution of a singleton boundary. -/
theorem cut_bound {n t : Nat} (_hn : 4 ≤ n) (l : 0 < t) (r : t < n) :
    n*(n-1) ≤ cut n t * C n t := by
  unfold cut
  rw [ite_eq_right (by omega : t ≠ n)]
  split
  next h =>
    have eq : C n t = n := by
      rcases h with rfl | h
      · exact C_one n
      rw [C_reflect n t 1 h, C_one]
    rw [eq, Nat.mul_comm]; exact Nat.le_refl _
  next h =>
    rw [← C_two]
    exact Nat.mul_le_mul_left _ (C_mid n 2 t (by omega) (by omega))

/-- Each full internal layer in the interval [a,a+d] is within the
block budget. The d=2 case is tight when n=4. -/
theorem block_bound {n a d j : Nat} (hn : 4 ≤ n) (fit : a+d ≤ n)
    (pos : 0 < j) (lt : j < d) :
    n*(n-1)*C d j ≤ block n a d * C n (a+j) := by
  unfold block
  rw [ite_eq_right (by omega : d ≠ 1)]
  split
  next h =>
    rw [Nat.mul_comm n, Nat.mul_assoc, Nat.mul_comm d, Nat.mul_assoc]
    exact Nat.mul_le_mul_left _ (edge_layer h fit pos lt)
  next h =>
    by_cases two : d = 2
    · subst d
      have hj : j = 1 := by omega
      subst j
      rw [C_one, ← C_two, Nat.mul_comm _ 2, ← Nat.mul_assoc]
      exact Nat.mul_le_mul (by omega) (C_mid n 2 (a+1) (by omega) (by omega))
    have bound := wide_layer (n := n) (d := d) (a := a) (j := j)
      (by omega) (by omega) (by omega) pos lt
    have step : (n-1)*(d-1) ≤ d*(n-1)-2 := by
      rw [Nat.mul_sub, Nat.mul_one, Nat.mul_comm (n-1) d]; omega
    rw [Nat.mul_comm n, Nat.mul_assoc]
    apply Nat.le_trans (Nat.mul_le_mul_left (n-1) bound)
    rw [← Nat.mul_assoc]
    exact Nat.mul_le_mul_right _ step

def slack (n a : Nat) := if a = 0 then 0 else if a+1 = n then n-1 else 2
def potential (n a : Nat) := a * (n-1) + slack n a

theorem payment {n a d : Nat} (hn : 4 ≤ n) (hd : 0 < d) (fit : a+d ≤ n) :
    potential n a + block n a d + cut n (a+d) ≤ potential n (a+d) := by
  have lower : n-1 ≤ d*(n-1) := by
    simpa using Nat.mul_le_mul_right (n-1) (show 1 ≤ d by omega)
  unfold potential
  rw [Nat.add_mul]
  unfold block slack cut
  split <;> split <;> split <;> split <;> try omega
  all_goals repeat' first | omega | split

/-- Use a common positive denominator L for global and local LYM weights.
A list of cells records the local rank j of each member and the two sums. -/
inductive Cells (n a d L : Nat) : Nat → Nat → Prop
  | nil : Cells n a d L 0 0
  | cons {j l g u v : Nat} (left : 0 < j) (right : j < d)
      (loc : C d j * l = L) (glob : C n (a+j) * g = L)
      (rest : Cells n a d L u v) : Cells n a d L (l+u) (g+v)

theorem weighted {n a d L u v : Nat} (hn : 4 ≤ n) (hL : 0 < L) (fit : a+d ≤ n)
    (c : Cells n a d L u v) : n*(n-1)*v ≤ block n a d * u := by
  induction c with
  | nil => simp
  | @cons j l g u v left right loc glob _ ih =>
    rw [Nat.mul_add, Nat.mul_add]
    apply Nat.add_le_add _ ih
    apply Nat.le_of_mul_le_mul_right _ hL
    have b := Nat.mul_le_mul_right (l*g) (block_bound hn fit left right)
    calc
      n*(n-1)*g * L = n*(n-1)*C d j*(l*g) := by rw [← loc]; ac_rfl
      _ ≤ block n a d * C n (a+j) * (l*g) := b
      _ = block n a d * l * L := by rw [← glob]; ac_rfl

/-- Legal-family certificate after splitting at the distinct boundary sets.
The cut after each block may be absent. The local LYM inequality is u ≤ L. -/
inductive Tiling (n L : Nat) : Nat → Nat → Prop
  | done : Tiling n L n 0
  | next {a d u v w rest : Nat} (hd : 0 < d) (fit : a+d ≤ n)
      (cells : Cells n a d L u v) (lym : u ≤ L)
      (boundary : w = 0 ∨ (a+d < n ∧ C n (a+d) * w = L))
      (tail : Tiling n L (a+d) rest) : Tiling n L a (v+w+rest)

theorem budget {n L a total : Nat} (hn : 4 ≤ n) (hL : 0 < L)
    (tiling : Tiling n L a total) :
    potential n a * L + n*(n-1)*total ≤ potential n n * L := by
  induction tiling with
  | done => simp
  | @next a d u v w rest hd fit cells lym boundary _ ih =>
    have b := Nat.le_trans (weighted hn hL fit cells) (Nat.mul_le_mul_left _ lym)
    have c : n*(n-1)*w ≤ cut n (a+d)*L := by
      rcases boundary with rfl | ⟨lt,eq⟩
      · simp
      have g := Nat.mul_le_mul_right w (cut_bound hn (by omega) lt)
      rw [Nat.mul_assoc (cut n (a+d)), eq] at g
      exact g
    have pay := Nat.mul_le_mul_right L (payment hn hd fit)
    rw [Nat.add_mul, Nat.add_mul] at pay
    rw [Nat.mul_add, Nat.mul_add]
    omega

theorem sharp {n L total : Nat} (hn : 4 ≤ n) (hL : 0 < L)
    (tiling : Tiling n L 0 total) :
    n*(n-1)*total ≤ (n*(n-1)+2)*L := by
  have h := budget hn hL tiling
  simpa [potential, slack, show n ≠ 0 by omega, show n+1 ≠ n by omega] using h

#print axioms trans_tied
#print axioms ordered_classes
#print axioms block_bound
#print axioms cut_bound
#print axioms payment
#print axioms sharp
end SharpLubell

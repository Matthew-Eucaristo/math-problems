import Std

namespace Score7631

abbrev Pos := List Nat

-- Zero entries are inert padding. The usual inputs consist of positive heaps.
def weight (h : Nat) : Int := if h ≥ 2 then (h:Int) - 3 else 0
def big (h : Nat) : Int := if h ≥ 2 then 1 else 0
def total (w : Nat → Int) : Pos → Int
  | [] => 0
  | h :: r => w h + total w r

abbrev K := total weight
abbrev B := total big
abbrev N := total (fun h => (h:Int))

def left (x : Pos) : Prop :=
  (K x ≥ 0 ∧ B x > 0) ∨ (K x ≥ -1 ∧ N x % 2 = 1)
def right (x : Pos) : Prop :=
  K x < 0 ∨ (K x = 0 ∧ N x % 2 = 1)

theorem totals {x y : Pos} (p : x.Perm y) (w : Nat → Int) :
    total w x = total w y := by
  induction p with
  | nil => rfl
  | cons _ _ ih => simp only [total, ih]
  | swap _ _ _ => simp only [total]; omega
  | trans _ _ ih jh => exact ih.trans jh

theorem changeL {x y : Pos} (p : x.Perm y) : left x ↔ left y := by
  unfold left K B N
  rw [totals p weight, totals p big, totals p (fun h => (h:Int))]

theorem changeR {x y : Pos} (p : x.Perm y) : right x ↔ right y := by
  unfold right K N
  rw [totals p weight, totals p (fun h => (h:Int))]

theorem bound (x : Pos) : B x ≥ 0 ∧ (B x = 0 → K x = 0) := by
  induction x with
  | nil => decide
  | cons h r ih =>
    simp only [B,K,total] at *
    unfold big weight at *
    split <;> omega

theorem noTwo (x : Pos) (h : 2 ∉ x) : K x ≥ 0 := by
  induction x with
  | nil => decide
  | cons n r ih =>
    simp only [List.mem_cons, not_or] at h
    have g := ih h.2
    simp only [K,total] at *
    unfold weight at *
    split <;> omega

theorem small (x : Pos) (h : ∀ n ∈ x, n ≤ 2) : K x = -B x := by
  induction x with
  | nil => decide
  | cons n r ih =>
    have a := h n (by simp)
    have b := ih (fun m p => h m (List.mem_cons_of_mem _ p))
    simp only [B,K,total] at *
    unfold big weight at *
    split <;> omega

theorem singles (x : Pos) (h : ∀ n ∈ x, n ≤ 1) :
    B x = 0 ∧ (N x % 2 = 1 → 1 ∈ x) := by
  induction x with
  | nil => simp [B,N,total]
  | cons n r ih =>
    have a := h n (by simp)
    have b := ih (fun m p => h m (List.mem_cons_of_mem _ p))
    rcases (show n=0 ∨ n=1 by omega) with eq | eq
    · subst n
      simpa [B,N,total,big] using b
    · subst n
      simp [B,N,total,big] at *
      exact b.1

inductive LMove (x : Pos) : Pos → Prop
  | take (r) (p : x.Perm (1::r)) : LMove x r
  | one (h r) (p : x.Perm (h::r)) (a : h ≥ 2) : LMove x ((h-1)::r)
  | two (h r) (p : x.Perm (h::r)) (a : h ≥ 3) : LMove x ((h-2)::r)
  | split (h r i j k) (p : x.Perm (h::r)) (a : i ≥ 1) (b : j ≥ 1)
      (c : k = 1 ∨ k = 2) (d : i+j+k = h) : LMove x (i::j::r)

inductive RMove (x : Pos) : Pos → Prop
  | take (r) (p : x.Perm (1::r)) : RMove x r
  | takeTwo (r) (p : x.Perm (2::r)) : RMove x r
  | one (h r) (p : x.Perm (h::r)) (a : h ≥ 2) : RMove x ((h-1)::r)

theorem leftNeeded {x y : Pos} (m : LMove x y) (g : ¬ right y) : left x := by
  cases m with
  | take r p =>
    apply (changeL p).mpr
    have b := bound y
    simp only [left,right,B,N,K,total,weight,big] at *
    repeat' first | split at g | split
    all_goals omega
  | one h r p a =>
    apply (changeL p).mpr
    have b := bound r
    simp only [left,right,B,N,K,total,weight,big] at *
    repeat' first | split at g | split
    all_goals omega
  | two h r p a =>
    apply (changeL p).mpr
    have b := bound r
    simp only [left,right,B,N,K,total,weight,big] at *
    repeat' first | split at g | split
    all_goals omega
  | split h r i j k p a b c d =>
    apply (changeL p).mpr
    have e := bound r
    simp only [left,right,B,N,K,total,weight,big] at *
    repeat' first | split at g | split
    all_goals omega

theorem rightNeeded {x y : Pos} (m : RMove x y) (g : ¬ left y) : right x := by
  cases m with
  | take r p =>
    apply (changeR p).mpr
    have b := bound y
    simp only [left,right,B,N,K,total,weight] at *
    repeat' first | split at g | split
    all_goals omega
  | takeTwo r p =>
    apply (changeR p).mpr
    have b := bound y
    simp only [left,right,B,N,K,total,weight] at *
    repeat' first | split at g | split
    all_goals omega
  | one h r p a =>
    apply (changeR p).mpr
    have b := bound r
    simp only [left,right,B,N,K,total,weight,big] at *
    repeat' first | split at g | split
    all_goals omega

theorem solveLeft (x : Pos) : left x ↔ ∃ y, LMove x y ∧ ¬ right y := by
  constructor
  · intro win
    by_cases two : 2 ∈ x
    · have p := List.perm_cons_erase two
      have g := (changeL p).mp win
      refine ⟨_, LMove.one 2 _ p (by decide), ?_⟩
      simp only [left,right,B,K,N,total,big,weight] at g ⊢
      repeat' first | split at g | split
      all_goals omega
    have k := noTwo x two
    by_cases three : 3 ∈ x
    · have p := List.perm_cons_erase three
      have a := totals p weight
      by_cases odd : N x % 2 = 1
      · have b := totals p (fun n => (n:Int))
        refine ⟨_, LMove.split 3 _ 1 1 1 p (by decide) (by decide)
                   (by decide) (by decide), ?_⟩
        simp only [right,N,K,total,weight] at k a odd b ⊢
        repeat' first | split at a | split
        all_goals omega
      · have b := totals p (fun n => (n:Int))
        refine ⟨_, LMove.two 3 _ p (by decide), ?_⟩
        simp only [right,N,K,total,weight] at k a odd b ⊢
        repeat' first | split at a | split
        all_goals omega
    by_cases heavy : ∃ h ∈ x, 4 ≤ h
    · obtain ⟨h,m,lo⟩ := heavy
      have p := List.perm_cons_erase m
      have a := totals p weight
      have b := totals p (fun n => (n:Int))
      have kr := noTwo (x.erase h) (fun mem => two (p.mem_iff.mpr (List.mem_cons_of_mem h mem)))
      by_cases special : h=4 ∧ (N x % 2 = 0)
      · refine ⟨_, LMove.split h _ 1 1 2 p (by decide) (by decide)
                   (by decide) (by omega), ?_⟩
        simp only [right,N,K,total,weight] at a b kr special ⊢
        repeat' first | split at a | split
        all_goals omega
      · refine ⟨_, LMove.one h _ p (by omega), ?_⟩
        simp only [right,N,K,total,weight] at a b kr special ⊢
        repeat' first | split at a | split
        all_goals omega
    have sm : ∀ n ∈ x, n ≤ 1 := by
      intro n m
      have lo : n < 4 := by
        apply Classical.byContradiction; intro q
        exact heavy ⟨n,m,by omega⟩
      have a : n ≠ 2 := fun e => two (e ▸ m)
      have b : n ≠ 3 := fun e => three (e ▸ m)
      omega
    obtain ⟨a,b⟩ := singles x sm
    have odd : N x % 2 = 1 := by unfold left at win; omega
    have p := List.perm_cons_erase (b odd)
    have c := totals p weight
    have d := totals p (fun n => (n:Int))
    refine ⟨_, LMove.take _ p, ?_⟩
    simp only [right,N,K,total,weight] at k odd c d ⊢
    split at c <;> omega
  · rintro ⟨y,m,g⟩
    exact leftNeeded m g

theorem solveRight (x : Pos) : right x ↔ ∃ y, RMove x y ∧ ¬ left y := by
  constructor
  · intro win
    by_cases heavy : ∃ h ∈ x, 3 ≤ h
    · obtain ⟨h,m,lo⟩ := heavy
      have p := List.perm_cons_erase m
      have g := (changeR p).mp win
      refine ⟨_, RMove.one h _ p (by omega), ?_⟩
      simp only [right,left,N,K,B,total,weight,big] at g ⊢
      repeat' first | split at g | split
      all_goals omega
    have sm : ∀ n ∈ x, n ≤ 2 := by
      intro n m
      apply Classical.byContradiction; intro a
      exact heavy ⟨n,m,by omega⟩
    by_cases two : 2 ∈ x
    · have p := List.perm_cons_erase two
      have a := small (x.erase 2) (fun n m => sm n (p.mem_iff.mpr (List.mem_cons_of_mem _ m)))
      by_cases odd : N (x.erase 2) % 2 = 1
      · refine ⟨_, RMove.one 2 _ p (by decide), ?_⟩
        simp only [left,N,K,B,total,weight,big] at odd a ⊢
        repeat' split
        all_goals omega
      · exact ⟨_, RMove.takeTwo _ p, by unfold left; omega⟩
    have lo : ∀ n ∈ x, n ≤ 1 := by
      intro n m
      have a := sm n m
      have b : n ≠ 2 := fun e => two (e ▸ m)
      omega
    obtain ⟨a,b⟩ := singles x lo
    have c := small x sm
    have odd : N x % 2 = 1 := by unfold right at win; omega
    have p := List.perm_cons_erase (b odd)
    have d := totals p big
    have e := totals p (fun n => (n:Int))
    refine ⟨_, RMove.take _ p, ?_⟩
    simp only [left,N,B,total,big] at odd a d e ⊢
    split at d <;> omega
  · rintro ⟨y,m,g⟩
    exact rightNeeded m g

theorem shorterL {x y : Pos} (m : LMove x y) : N y < N x := by
  cases m with
  | take _ p | one _ _ p _ | two _ _ p _ | split _ _ _ _ _ p _ _ _ _ =>
    unfold N
    rw [totals p _]
    simp only [total]
    omega

theorem shorterR {x y : Pos} (m : RMove x y) : N y < N x := by
  cases m with
  | take _ p | takeTwo _ p | one _ _ p _ =>
    unfold N
    rw [totals p _]
    simp only [total]
    omega

theorem nonnegative (x : Pos) : 0 ≤ N x := by
  induction x with
  | nil => decide
  | cons h r ih => simp only [N,total] at *; omega

-- Every pair of normal-play outcome predicates equals the displayed formula.
theorem unique (L R : Pos → Prop)
    (hl : ∀ x, L x ↔ ∃ y, LMove x y ∧ ¬ R y)
    (hr : ∀ x, R x ↔ ∃ y, RMove x y ∧ ¬ L y) (x : Pos) :
    (L x ↔ left x) ∧ (R x ↔ right x) := by
  suffices ∀ n : Nat, ∀ z, N z < n → (L z ↔ left z) ∧ (R z ↔ right z) from
    this ((N x).toNat+1) x (by omega)
  intro n
  induction n with
  | zero =>
    intro z h
    have q := nonnegative z
    omega
  | succ n ih =>
    intro z h
    constructor
    · rw [hl, solveLeft]
      apply exists_congr
      intro y
      by_cases m : LMove z y
      · have q := shorterL m
        rw [(ih y (by omega)).2]
      · simp [m]
    · rw [hr, solveRight]
      apply exists_congr
      intro y
      by_cases m : RMove z y
      · have q := shorterR m
        rw [(ih y (by omega)).1]
      · simp [m]

theorem previous (x : Pos) : (¬ left x ∧ ¬ right x) ↔ (B x = 0 ∧ N x % 2 = 0) := by
  have a := bound x
  unfold left right
  omega

theorem copies (w : Nat → Int) (n h : Nat) (r : Pos) :
    total w (List.replicate n h ++ r) = (n:Int) * w h + total w r := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [List.replicate_succ, List.cons_append, total, ih]
    rw [show (↑(Nat.succ n) : Int) = n + 1 by omega, Int.add_mul, Int.one_mul]
    omega

-- A mixed budget would require a positive singleton and a zero-weight
-- position containing some positive number of copies of that singleton.
theorem noCancellation (h k p q : Nat) (hp : p ≥ 1)
    (lh : left [h]) (rh : ¬ right [h]) :
    let x := List.replicate p h ++ List.replicate q k
    ¬ (¬ left x ∧ ¬ right x) := by
  intro x cancel
  have e := ((previous x).mp cancel).1
  unfold x B at e
  rw [copies] at e
  have high : h ≥ 2 := by
    simp only [left,right,K,N,B,total,weight,big] at lh rh
    repeat' first | split at lh | split at rh
    all_goals omega
  have a := (bound (List.replicate q k)).1
  unfold B at a
  rw [show big h = 1 by simp [big,high],Int.mul_one] at e
  omega

def blocks (m n : Nat) : Pos := List.replicate m 2 ++ List.replicate n 4

theorem twoBlocks (m n : Nat) (hm : m ≥ 1) : left (blocks m n) ↔ m ≤ n := by
  unfold left blocks N K B
  have h (w : Nat → Int) : total w (List.replicate n 4) = (n:Int)*w 4 := by
    simpa [total] using copies w n 4 []
  simp only [copies,h]
  simp [big,weight]
  omega

-- Any deterministic prefix-state representation of Left's first-player
-- answers must use distinct states after all positive runs of twos.
theorem distinguish {State : Type} (prefixState : Nat → State)
    (suffixAnswer : State → Nat → Prop)
    (correct : ∀ i j, suffixAnswer (prefixState i) j ↔ left (blocks i j))
    (i j : Nat) (ipos : i ≥ 1) (lt : i < j) :
    prefixState i ≠ prefixState j := by
  intro equal
  have a := (correct i i).mpr ((twoBlocks i i ipos).mpr (by omega))
  rw [equal] at a
  have b := (twoBlocks j i (by omega)).mp ((correct j i).mp a)
  omega

#print axioms solveLeft
#print axioms solveRight
#print axioms unique
#print axioms previous
#print axioms noCancellation
#print axioms distinguish

end Score7631

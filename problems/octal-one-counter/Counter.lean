import Std

namespace Octal
abbrev P := List Nat

/-- A, B select the optional two-token moves. Shift uses effective
    sizes h+1 for 0.57 : 0.33, so all its nonempty heaps have size ≥ 2. -/
inductive Code where
  | base (A B : Bool)
  | shift

def Code.low : Code → Nat
  | .base _ _ => 1
  | .shift => 2

inductive Left : Code → Nat → P → Prop where
  | take2 (g) : Left g 2 []
  | take3 : Left .shift 3 []
  | split (g : Code) (h a b : Nat) (ha : g.low ≤ a) (hb : g.low ≤ b)
      (sum : h + g.low = a+b+2 ∨ h + g.low = a+b+3) : Left g h [a,b]
  | reduce (B : Bool) (k : Nat) (hk : 1 ≤ k) : Left (.base true B) (k+2) [k]
  | reduceS (k : Nat) (hk : 2 ≤ k) : Left .shift (k+2) [k]

inductive Right : Code → Nat → P → Prop where
  | one (g : Code) (k : Nat) (hk : g.low ≤ k) : Right g (k+1) [k]
  | two (g : Code) (k : Nat) (hk : g.low ≤ k) : Right g (k+2) [k]
  | take2 (A : Bool) : Right (.base A true) 2 []
  | take2S : Right .shift 2 []
  | take3S : Right .shift 3 []

def Turn (move : Nat → P → Prop) (s t : P) : Prop :=
  ∃ h r out, s.Perm (h::r) ∧ move h out ∧ t = out ++ r

def twos (s : P) := (s.map (fun h => if h = 2 then 1 else 0)).sum
def debt (s : P) := (s.map (fun h => if h = 3 then 1 else 0)).sum
def big (s : P) := (s.map (fun h => if 4 ≤ h then 1 else 0)).sum
def cap (s : P) := (s.map (fun h => (h-4)/2)).sum

def L (s : P) :=
  debt s + twos s % 2 ≤ cap s + 1 ∧ (big s > 0 ∨ cap s > 0 ∨ debt s + twos s % 2 > 0)
def R (s : P) := cap s < debt s + twos s % 2

private theorem perms {s t : P} (h : s.Perm t) (f : Nat → Nat) :
    (s.map f).sum = (t.map f).sum := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp [ih]
  | swap => simp [Nat.add_left_comm]
  | trans _ _ ih jh => exact ih.trans jh

private theorem permute {s t : P} (h : s.Perm t) : (L s ↔ L t) ∧ (R s ↔ R t) := by
  simp only [L,R,cap,twos,big,debt,perms h, and_self]

private theorem nobig (s : P) : big s = 0 → cap s = 0 := by
  induction s with
  | nil => simp [cap]
  | cons a s ih =>
    simp [big, cap] at *
    omega

private theorem find (s : P) (f : Nat → Prop) [DecidablePred f]
    (h : (s.map (fun k => if f k then 1 else 0)).sum > 0) :
    ∃ k r, s.Perm (k::r) ∧ f k := by
  induction s with
  | nil => simp at h
  | cons k s ih =>
    by_cases hk : f k
    · exact ⟨k,s,List.Perm.refl _,hk⟩
    simp [hk] at h
    obtain ⟨j,r,e,p⟩ := ih h
    exact ⟨j,k::r,(e.cons k).trans (.swap _ _ _),p⟩

set_option maxHeartbeats 2000000

private theorem soundL {g h out} (m : Left g h out) (r : P) :
    ¬R (out ++ r) → L (h::r) := by
  cases m with
  | split g h a b ha hb hs =>
    have lo : 1 ≤ g.low ∧ g.low ≤ 2 := by cases g <;> simp [Code.low]
    have hl : 3 ≤ h := by omega
    have mono : (a-4)/2 + (b-4)/2 ≤ (h-4)/2 := by omega
    by_cases eq : h = 3
    · have ea : a = 1 := by omega
      have eb : b = 1 := by omega
      subst h a b
      simp [R,L,twos,debt,big,cap]; omega
    · simp [R,L,twos,debt,big,cap, show h ≠ 3 by omega, show h ≠ 2 by omega,
        show 4 ≤ h by omega]
      omega
  | _ =>
    simp [R,L,twos,debt,big,cap]
    repeat' first | omega | split

private theorem soundR {g h out} (m : Right g h out) (r : P) :
    ¬L (out ++ r) → R (h::r) := by
  have lo : 1 ≤ g.low := by cases g <;> simp [Code.low]
  cases m <;> simp [R,L,twos,debt,big,cap] <;> repeat' first | omega | split

private theorem get2 {s : P} (h : 0 < twos s) : ∃ r, s.Perm (2::r) := by
  obtain ⟨k,r,m,e⟩ := find s (fun k => k = 2) h
  subst k
  exact ⟨r,m⟩

private theorem get3 {s : P} (h : 0 < debt s) : ∃ r, s.Perm (3::r) := by
  obtain ⟨k,r,m,e⟩ := find s (fun k => k = 3) h
  subst k
  exact ⟨r,m⟩

private theorem getBig {s : P} (h : 0 < big s) : ∃ k r, s.Perm (k::r) ∧ 4 ≤ k :=
  find s (fun k => 4 ≤ k) h

private theorem playL (g : Code) (s : P) (win : L s) :
    ∃ t, Turn (Left g) s t ∧ ¬R t := by
  by_cases d : 0 < debt s
  · obtain ⟨r,m⟩ := get3 d
    have w := (permute m).1.mp win
    cases g with
    | base A B =>
      refine ⟨[1,1] ++ r, ⟨3,r,[1,1],m,.split _ _ _ _ (by simp [Code.low])
        (by simp [Code.low]) (by simp [Code.low]),rfl⟩,?_⟩
      simp [L,R,twos,debt,big,cap] at w ⊢; omega
    | shift =>
      refine ⟨r, ⟨3,r,[],m,.take3,rfl⟩,?_⟩
      simp [L,R,twos,debt,big,cap] at w ⊢; omega
  by_cases o : twos s % 2 = 1
  · obtain ⟨r,m⟩ := get2 (show 0 < twos s by omega)
    have w := (permute m).1.mp win
    refine ⟨r,⟨2,r,[],m,.take2 _,rfl⟩,?_⟩
    simp [L,R,twos,debt,big,cap,perms m] at w o ⊢
    omega
  have b : 0 < big s := by
    have := nobig s
    unfold L at win
    omega
  obtain ⟨k,r,m,hk⟩ := getBig b
  have z : debt r = 0 ∧ twos r % 2 = 0 := by
    simp [debt,twos,perms m,show k ≠ 2 by omega,show k ≠ 3 by omega] at d o ⊢
    omega
  by_cases a : k = 4 ∨ k = 5
  · rcases a with e|e <;> subst k
    · cases g with
      | base A B =>
        refine ⟨[1,1] ++ r, ⟨4,r,[1,1],m,.split _ _ _ _ (by simp [Code.low])
          (by simp [Code.low]) (by simp [Code.low]),rfl⟩,?_⟩
        simp [R,twos,debt,cap] at z ⊢; omega
      | shift =>
        refine ⟨[2,2] ++ r, ⟨4,r,[2,2],m,.split _ _ _ _ (by decide)
          (by decide) (by decide),rfl⟩,?_⟩
        simp [R,twos,debt,cap] at z ⊢; omega
    · have lo : 1 ≤ g.low ∧ g.low ≤ 2 := by cases g <;> simp [Code.low]
      refine ⟨[2,2] ++ r, ⟨5,r,[2,2],m,.split _ _ _ _ lo.2 lo.2 (by omega),rfl⟩,?_⟩
      simp [R,twos,debt,cap] at z ⊢; omega
  have h : 4 ≤ k-2 := by omega
  have hh : k-2 ≠ 3 ∧ k-2 ≠ 2 := by omega
  cases g with
  | base A B =>
    refine ⟨[1,k-2] ++ r, ⟨k,r,[1,k-2],m,.split _ _ _ _ (by simp [Code.low])
      (by simp [Code.low]; omega) (by simp [Code.low]; omega),rfl⟩,?_⟩
    simp [R,twos,debt,cap,hh.1,hh.2] at z ⊢; omega
  | shift =>
    have move := Left.reduceS (k-2) (by omega)
    rw [Nat.sub_add_cancel (by omega)] at move
    refine ⟨[k-2] ++ r, ⟨k,r,[k-2],m,move,rfl⟩,?_⟩
    simp [R,twos,debt,cap,hh.1,hh.2] at z ⊢; omega

private theorem playR (g : Code) (s : P) (win : R s) :
    ∃ t, Turn (Right g) s t ∧ ¬L t := by
  have lo : g.low ≤ 2 := by cases g <;> simp [Code.low]
  by_cases b : 0 < big s
  · obtain ⟨k,r,m,hk⟩ := getBig b
    have w := (permute m).2.mp win
    by_cases e : k = 4
    · subst k
      refine ⟨[3] ++ r, ⟨4,r,[3],m,.one _ 3 (by omega),rfl⟩,?_⟩
      simp [L,R,twos,debt,big,cap] at w ⊢; omega
    have move := Right.two g (k-2) (by omega)
    rw [Nat.sub_add_cancel (by omega)] at move
    refine ⟨[k-2] ++ r, ⟨k,r,[k-2],m,move,rfl⟩,?_⟩
    by_cases a : k = 5
    · subst k
      simp [L,R,twos,debt,big,cap] at w ⊢; omega
    · simp [L,R,twos,debt,big,cap,show k ≠ 3 by omega,show k ≠ 2 by omega,
        show k-2 ≠ 3 by omega,show k-2 ≠ 2 by omega] at w ⊢
      omega
  have c := nobig s (by omega)
  unfold R at win
  by_cases a : twos s % 2 = 1 ∧ debt s ≠ 1
  · obtain ⟨r,m⟩ := get2 (show 0 < twos s by omega)
    cases g with
    | base A B =>
      refine ⟨[1] ++ r, ⟨2,r,[1],m,.one _ 1 (by simp [Code.low]),rfl⟩,?_⟩
      simp [L,twos,debt,big,cap,perms m] at a b c ⊢; omega
    | shift =>
      refine ⟨r, ⟨2,r,[],m,.take2S,rfl⟩,?_⟩
      simp [L,twos,debt,big,cap,perms m] at a b c ⊢; omega
  obtain ⟨r,m⟩ := get3 (show 0 < debt s by omega)
  by_cases d : debt s + twos s % 2 = 1
  · cases g with
    | base A B =>
      refine ⟨[1] ++ r, ⟨3,r,[1],m,.two _ 1 (by simp [Code.low]),rfl⟩,?_⟩
      simp [L,twos,debt,big,cap,perms m] at d b c ⊢; omega
    | shift =>
      refine ⟨r, ⟨3,r,[],m,.take3S,rfl⟩,?_⟩
      simp [L,twos,debt,big,cap,perms m] at d b c ⊢; omega
  · refine ⟨[2] ++ r, ⟨3,r,[2],m,.one _ 2 lo,rfl⟩,?_⟩
    simp [L,twos,debt,big,cap,perms m] at a d b c ⊢; omega

/-- The two normal-play equations for all heaps, including the empty position. -/
theorem counter (g : Code) (s : P) :
    (L s ↔ ∃ t, Turn (Left g) s t ∧ ¬R t) ∧
    (R s ↔ ∃ t, Turn (Right g) s t ∧ ¬L t) := by
  refine ⟨⟨playL g s,?_⟩, ⟨playR g s,?_⟩⟩
  · rintro ⟨_, ⟨_,r,_,m,mv,rfl⟩, good⟩
    exact (permute m).1.mpr (soundL mv r good)
  · rintro ⟨_, ⟨_,r,_,m,mv,rfl⟩, good⟩
    exact (permute m).2.mpr (soundR mv r good)

/-- A measure of the physical number of tokens. -/
def tokens (g : Code) (s : P) := (s.map (fun h => h + 1 - g.low)).sum

private theorem smallerL {g s t} (m : Turn (Left g) s t) : tokens g t < tokens g s := by
  obtain ⟨h,r,out,e,m,rfl⟩ := m
  have lo : 1 ≤ g.low ∧ g.low ≤ 2 := by cases g <;> simp [Code.low]
  unfold tokens
  rw [perms e]
  cases m <;> simp <;> omega

private theorem smallerR {g s t} (m : Turn (Right g) s t) : tokens g t < tokens g s := by
  obtain ⟨h,r,out,e,m,rfl⟩ := m
  have lo : 1 ≤ g.low ∧ g.low ≤ 2 := by cases g <;> simp [Code.low]
  unfold tokens
  rw [perms e]
  cases m <;> simp <;> omega

/-- Whether the side to move wins. True denotes Left's turn. -/
noncomputable def wins (g : Code) (s : P) (left : Bool) : Prop :=
  if left then ∃ t, ∃ _ : Turn (Left g) s t, ¬wins g t false
  else ∃ t, ∃ _ : Turn (Right g) s t, ¬wins g t true
termination_by tokens g s
decreasing_by
  · exact smallerL ‹_›
  · exact smallerR ‹_›

theorem outcomes (g : Code) (s : P) :
    (wins g s true ↔ L s) ∧ (wins g s false ↔ R s) := by
  generalize en : tokens g s = n
  induction n using Nat.strongRecOn generalizing s with
  | ind n ih =>
    obtain ⟨l,r⟩ := counter g s
    have il : ∀ t, Turn (Left g) s t → (wins g t false ↔ R t) :=
      fun t m => (ih _ (en ▸ smallerL m) t rfl).2
    have ir : ∀ t, Turn (Right g) s t → (wins g t true ↔ L t) :=
      fun t m => (ih _ (en ▸ smallerR m) t rfl).1
    constructor
    · rw [wins, l]
      simp only [ite_true]
      constructor
      · rintro ⟨t,m,w⟩
        exact ⟨t,m,fun h => w ((il t m).mpr h)⟩
      · rintro ⟨t,m,w⟩
        exact ⟨t,m,fun h => w ((il t m).mp h)⟩
    · rw [wins, r]
      simp only [Bool.false_eq_true, ite_false]
      constructor
      · rintro ⟨t,m,w⟩
        exact ⟨t,m,fun h => w ((ir t m).mpr h)⟩
      · rintro ⟨t,m,w⟩
        exact ⟨t,m,fun h => w ((ir t m).mp h)⟩

end Octal

#print axioms Octal.counter
#print axioms Octal.outcomes

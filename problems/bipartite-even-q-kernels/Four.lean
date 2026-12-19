import lean_statement

namespace BipartiteFour
open OMA.S_arxiv_2608_00825

abbrev Vertex (s : ℕ) := Fin (24*s+2)
abbrev start (s j : ℕ) := 20*s+2+4*j

def arc (s x y : ℕ) : Prop :=
  (x < 20*s ∧ (y = x+1 ∧ y < 20*s ∨ x+1 = 20*s ∧ y = 0)) ∨
  (x < 20*s ∧ x%2 = 1 ∧ y = 20*s) ∨
  (x = 20*s ∧ ∃ j < s, y = start s j) ∨
  (∃ j < s, start s j ≤ x ∧ x < start s j+3 ∧ y = x+1) ∨
  (∃ j < s, x = start s j+3 ∧ y = 20*s+1) ∨
  (x = 20*s+1 ∧ y = 0)

variable {s : ℕ}

theorem parity (x y : ℕ) (h : arc s x y) :
    (if 20*s+2 ≤ x then (x+1)%2 else x%2) ≠
    (if 20*s+2 ≤ y then (y+1)%2 else y%2) := by
  unfold arc start at h
  rcases h with h|h|⟨_,j,_,_⟩|⟨j,_,_⟩|⟨j,_,_⟩|h <;> split <;> split <;> omega

def graph (s : ℕ) (_hs : 1 ≤ s) : OMA.S_arxiv_2608_00825.Digraph (Vertex s) where
  adj x y := arc s x.val y.val
  loopless x h := parity x.val x.val h rfl

variable (hs : 1 ≤ s)

theorem colors : IsBipartite (graph s hs) := by
  let c (x : Vertex s) := if 20*s+2 ≤ x.val then (x.val+1)%2 else x.val%2
  refine ⟨fun x => decide (c x = 1),?_⟩
  intro x y h
  have hn := parity x.val y.val h
  simp only [ne_eq, decide_eq_decide, c]
  split_ifs at * <;> omega

abbrev R (x y : Vertex s) := ∃ k, ReachableWithin (graph s hs) k x y

theorem concat {x y z : Vertex s} (h : R hs x y) (g : R hs y z) : R hs x z := by
  obtain ⟨k,h⟩ := h
  induction h with
  | refl => exact g
  | step a _ ih =>
    obtain ⟨d,p⟩ := ih g
    exact ⟨d+1,.step a p⟩

theorem connected : StronglyConnected (graph s hs) := by
  let zero : Vertex s := ⟨0,by omega⟩
  let w : Vertex s := ⟨20*s,by omega⟩
  let z : Vertex s := ⟨20*s+1,by omega⟩
  let y (j i : ℕ) (hj : j < s) (hi : i ≤ 3) : Vertex s :=
    ⟨start s j+i,by unfold start; omega⟩
  have step (a b : Vertex s) (e : arc s a.val b.val) : R hs a b :=
    ⟨1,.step e (.refl _ _)⟩
  have cycle (i : ℕ) (hi : i < 20*s) : R hs zero ⟨i,by omega⟩ := by
    induction i with
    | zero => exact ⟨0,.refl _ _⟩
    | succ i ih =>
      exact concat hs (ih (by omega)) (step _ _ (.inl ⟨by dsimp; omega,.inl ⟨rfl,hi⟩⟩))
  have back (i : ℕ) (hi : i < 20*s) : R hs ⟨i,by omega⟩ zero := by
    have hh : i ≤ 20*s-1 := by omega
    induction hh using Nat.decreasingInduction with
    | self => exact step _ _ (.inl ⟨hi,.inr ⟨by dsimp; omega,rfl⟩⟩)
    | of_succ i h ih =>
      exact concat hs (step _ _ (.inl ⟨hi,.inl ⟨rfl,by dsimp; omega⟩⟩)) (ih (by omega))
  have zw : R hs zero w :=
    concat hs (cycle 1 (by omega)) (step ⟨1,by omega⟩ w (.inr (.inl ⟨by change 1 < 20*s; omega,rfl,rfl⟩)))
  have ret : R hs z zero := step _ _ (.inr (.inr (.inr (.inr (.inr ⟨rfl,rfl⟩)))))
  have branch (j : ℕ) (hj : j < s) (i : ℕ) (hi : i ≤ 3) :
      R hs w (y j i hj hi) ∧ R hs (y j i hj hi) z := by
    constructor
    · induction i with
      | zero => exact step _ _ (.inr (.inr (.inl ⟨rfl,j,hj,rfl⟩)))
      | succ i ih =>
        refine concat hs (ih (by omega)) (step _ _ (.inr (.inr (.inr (.inl ⟨j,hj,?_,?_,?_⟩)))))
        all_goals dsimp [y]; omega
    · induction hi using Nat.decreasingInduction with
      | self => exact step _ _ (.inr (.inr (.inr (.inr (.inl ⟨j,hj,rfl,rfl⟩)))))
      | of_succ i h ih =>
        refine concat hs (step _ _ (.inr (.inr (.inr (.inl ⟨j,hj,?_,?_,?_⟩))))) ih
        all_goals dsimp [y]; omega
  have wz : R hs w z := (branch 0 (by omega) 0 (by omega)).elim (concat hs)
  have both (u : Vertex s) : R hs zero u ∧ R hs u zero := by
    by_cases h : u.val < 20*s
    · exact ⟨cycle _ h,back _ h⟩
    by_cases hw : u = w
    · subst u; exact ⟨zw,concat hs wz ret⟩
    by_cases hz : u = z
    · subst u; exact ⟨concat hs zw wz,ret⟩
    let t := u.val - (20*s+2)
    have hu : 20*s+2 ≤ u.val := by simp [w,z,Fin.ext_iff] at hw hz; omega
    have hj : t/4 < s := by dsimp [t]; omega
    have hi : t%4 ≤ 3 := by omega
    have eq : u = y (t/4) (t%4) hj hi := by
      apply Fin.ext
      dsimp [y,start,t]
      omega
    rw [eq]
    have b := branch _ hj _ hi
    exact ⟨concat hs zw b.1,concat hs b.2 ret⟩
  exact fun u v => concat hs (both u).2 (both v).1

theorem cycle {k} {x y : Vertex s} (h : ReachableWithin (graph s hs) k x y)
    (hy : k ≤ y.val) (hy' : y.val < 20*s) :
    x.val ≤ y.val ∧ y.val ≤ x.val + k := by
  induction h with
  | refl => omega
  | @step k x z y ha _ ih =>
    obtain ⟨a,b⟩ := ih (by omega) hy'
    change arc _ _ _ at ha
    unfold arc start at ha
    rcases ha with h|h|⟨_,j,_,_⟩|⟨j,_,_⟩|⟨j,_,_⟩|h <;> omega

theorem arm {k j} {x y : Vertex s} (h : ReachableWithin (graph s hs) k x y)
    (lo : start s j + k ≤ y.val + 1) (hi : y.val ≤ start s j+3)
    (hy : start s j ≤ y.val) :
    (x.val = 20*s ∧ y.val + 1 = start s j + k) ∨
    (start s j ≤ x.val ∧ x.val ≤ y.val ∧ y.val ≤ x.val+k) := by
  induction h with
  | refl => omega
  | @step k x z y ha _ ih =>
    have hz := ih (by omega) hi hy
    change arc _ _ _ at ha
    unfold arc at ha
    unfold start at *
    rcases ha with h|h|⟨_,i,_,_⟩|⟨i,_,_⟩|⟨i,_,_⟩|h <;> omega

theorem bound_four (Q : Finset (Vertex s)) (hq : IsQKernel (graph s hs) 4 Q) :
    5*s ≤ Q.card := by
  have count (f : Vertex s → ℕ) (h : ∀ i < 5*s, ∃ x ∈ Q, f x = i) :
      5*s ≤ Q.card := by
    have hsub : Finset.range (5*s) ⊆ Q.image f := fun i hi =>
      Finset.mem_image.mpr (h i (Finset.mem_range.mp hi))
    exact (Finset.card_range _).symm.le.trans
      ((Finset.card_le_card hsub).trans Finset.card_image_le)
  let w : Vertex s := ⟨20*s,by omega⟩
  by_cases hw : w ∈ Q
  · apply count (fun x => if x = w then 5*s-1 else (x.val-1)/4)
    intro i hi
    by_cases last : i = 5*s-1
    · exact ⟨w,hw,by simp [last]⟩
    obtain ⟨x,hx,h⟩ := hq.2 ⟨4*i+5,by omega⟩
    have a := cycle hs h (by dsimp; omega) (by dsimp; omega)
    dsimp at a
    have ne : x ≠ w := by intro he; subst x; dsimp [w] at a; omega
    have ev : x.val%2 ≠ 1 := fun e => hq.1 x hx w hw (.inr (.inl ⟨by omega,e,rfl⟩))
    exact ⟨x,hx,by rw [if_neg ne]; omega⟩
  · apply count (fun x => if x.val < 20*s then x.val/5 else 4*s+(x.val-(20*s+2))/4)
    intro i hi
    by_cases small : i < 4*s
    · obtain ⟨x,hx,h⟩ := hq.2 ⟨5*i+4,by omega⟩
      have a := cycle hs h (by dsimp; omega) (by dsimp; omega)
      dsimp at a
      exact ⟨x,hx,by split <;> omega⟩
    · let j := i-4*s
      obtain ⟨x,hx,h⟩ := hq.2 ⟨start s j+3,by unfold start j; omega⟩
      have a := arm hs (j := j) h (by dsimp; omega) (by dsimp; omega) (by dsimp; omega)
      have ne : x.val ≠ 20*s := by
        intro e
        exact hw ((show x = w from Fin.ext e) ▸ hx)
      dsimp [start,j] at a
      exact ⟨x,hx,by split <;> omega⟩

theorem no_constant : ¬ bound 4 := by
  rintro ⟨C,h⟩
  let t := 5*C+3
  have ht : 1 ≤ t := by omega
  obtain ⟨Q,hQ,small⟩ := h (24*t+2) (by omega) (graph t ht) (connected ht) (colors ht)
  have := bound_four ht Q hQ
  omega

theorem counterexample : ¬ question := fun h => no_constant (h 4 (by decide) ⟨2,rfl⟩)

#print axioms no_constant
#print axioms counterexample
end BipartiteFour

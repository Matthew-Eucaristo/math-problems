import Mathlib.Algebra.Group.End
import Mathlib.Algebra.Group.Subgroup.Lattice
import Mathlib.Logic.Function.Iterate
import Mathlib.Data.Nat.Find

namespace Precursor
open Equiv Function

abbrev Graph (V : Type) := V → V → Prop

variable {V : Type} {G H J : Graph V} {a b x y : V}

structure Simple (G : Graph V) : Prop where
  symm : ∀ ⦃a b⦄, G a b → G b a
  loop : ∀ a, ¬G a a

structure Cycle (V : Type) where
  step : Perm V
  full : ∀ a b, ∃ n : ℕ, (step^[n]) a = b
  long : ∀ a, step (step a) ≠ a

def Cycle.rim (C : Cycle V) : Graph V := fun x y => C.step x = y ∨ C.step y = x

def Away (a b x : V) := x ≠ a ∧ x ≠ b

def Cut (G : Graph V) (a b : V) (P : V → Prop) :=
  ∀ ⦃x y : V⦄, G x y → Away a b x → Away a b y → (P x ↔ P y)

def Linked (G : Graph V) (a b : V) :=
  ∀ P, Cut G a b P → ∀ ⦃x y⦄, Away a b x → Away a b y → (P x ↔ P y)

def ThreeConnected (G : Graph V) := ∀ ⦃a b⦄, a ≠ b → Linked G a b

def Hamilton (G : Graph V) (C : Cycle V) := ∀ ⦃x y⦄, C.rim x y → G x y

def Cross (C : Cycle V) (a b x y : V) :=
  Away a b x ∧ Away a b y ∧ ∃ P, Cut C.rim a b P ∧ P x ∧ ¬ P y

def Plane (C : Cycle V) (G : Graph V) :=
  ∀ ⦃a b x y⦄, G a b → G x y → ¬Cross C a b x y

def Outer (G : Graph V) := ∃ C : Cycle V, Plane C G

variable {C D : Cycle V}

theorem Cycle.ne (C : Cycle V) (a : V) : C.step a ≠ a := by
  intro e
  exact C.long a (by rw [e,e])

theorem Cycle.simple (C : Cycle V) : Simple C.rim where
  symm _ _ h := Or.symm h
  loop a h := h.elim (C.ne a) (C.ne a)

noncomputable def Cycle.dist (C : Cycle V) (a x : V) : ℕ := by
  classical
  exact Nat.find (C.full a x)

theorem Cycle.hit (C : Cycle V) (a x : V) : (C.step^[C.dist a x]) a = x := by
  classical
  exact Nat.find_spec (C.full a x)

theorem Cycle.minimal (C : Cycle V) (a x : V) {n : ℕ} (p : (C.step^[n]) a = x) :
    C.dist a x ≤ n := by
  classical
  exact Nat.find_min' (C.full a x) p

theorem Cycle.start (C : Cycle V) (a : V) : C.dist a a = 0 :=
  Nat.eq_zero_of_le_zero (C.minimal a a rfl)

theorem Cycle.pos (C : Cycle V) (e : x ≠ a) : 0 < C.dist a x := by
  have h := C.hit a x
  by_contra! ne
  rw [Nat.eq_zero_of_le_zero ne] at h
  exact e h.symm

theorem Cycle.next (C : Cycle V) (e : C.step x ≠ a) : C.dist a (C.step x) = C.dist a x+1 := by
  have l : C.dist a (C.step x) ≤ C.dist a x+1 := C.minimal _ _ (by rw [iterate_succ_apply',C.hit])
  have p := C.pos e
  have h := C.hit a (C.step x)
  cases m : C.dist a (C.step x) with
  | zero => omega
  | succ k =>
    rw [m,iterate_succ_apply'] at h
    have le := C.minimal _ _ (C.step.injective h)
    omega

theorem Cycle.cut_nonedge (C : Cycle V) (e : a ≠ b) (ne : ¬C.rim a b) :
    ¬Linked C.rim a b := by
  intro h
  let P (x : V) := C.dist a x < C.dist a b
  have step (x : V) (hy : Away a b (C.step x)) :
      P x ↔ P (C.step x) := by
    have diff : C.dist a (C.step x) ≠ C.dist a b := by
      intro eq
      apply hy.2
      rw [← C.hit a (C.step x),← C.hit a b,eq]
    unfold P
    have := C.next hy.1
    omega
  have cut : Cut C.rim a b P := by
    rintro x y (rfl|rfl) hx hy
    · exact step _ hy
    · exact (step _ hx).symm
  have i : Away a b (C.step a) := ⟨C.ne a,fun v => ne (Or.inl v)⟩
  have j : Away a b (C.step b) := ⟨fun v => ne (Or.inr v),C.ne b⟩
  have same := h P cut i j
  have db := C.pos e.symm
  have nb : C.dist a b ≠ 1 := by
    intro eq
    have t := C.hit a b
    rw [eq] at t
    exact ne (Or.inl t)
  unfold P at same
  rw [C.next i.1,C.start,C.next j.1] at same
  omega

theorem Cycle.forward (C : Cycle V) (a : V) : Linked C.rim a (C.step a) := by
  intro P h
  let b := C.step a
  have lin (n : ℕ) (w : Away a b ((C.step^[n]) b)) : P ((C.step^[n]) b) ↔ P (C.step b) := by
    induction n with
    | zero => exact False.elim (w.2 rfl)
    | succ n ih =>
      rw [iterate_succ_apply'] at w ⊢
      by_cases eq : (C.step^[n]) b = b
      · rw [eq]
      have away : Away a b ((C.step^[n]) b) :=
        ⟨fun t => w.2 (congrArg C.step t),eq⟩
      exact (h (Or.inl rfl) away w).symm.trans (ih away)
  intro x y i j
  obtain ⟨k,rfl⟩ := C.full b x
  obtain ⟨l,rfl⟩ := C.full b y
  exact (lin k i).trans (lin l j).symm

theorem Cycle.link (e : C.rim a b) : Linked C.rim a b := by
  rcases e with h|h
  · subst b; exact C.forward a
  · subst a
    intro P t x y i j
    exact C.forward b P (fun _ _ u r s => t u (And.symm r) (And.symm s)) (And.symm i) (And.symm j)

theorem lift_cut (p : Plane C G) (e : G a b) {P : V → Prop} (s : Cut C.rim a b P)
    (sym : Simple G) : Cut G a b P := by
  intro x y t i j
  constructor
  · intro hx
    by_contra hy
    exact p e t ⟨i,j,P,s,hx,hy⟩
  · intro hy
    by_contra hx
    exact p e (sym.symm t) ⟨j,i,P,s,hy,hx⟩

theorem rim_rigid (h : ∀ ⦃x y⦄, C.rim x y → D.rim x y) : C.rim = D.rim := by
  have local_eq (x : V) : C.step x = D.step x ∨ C.step (D.step x) = x := by
    rcases h (x := x) (y := C.step x) (Or.inl rfl) with i|i
    · exact Or.inl i.symm
    have j := h (x := x) (y := C.step.symm x) (Or.inr (C.step.apply_symm_apply x))
    rcases j with t|t
    · exact Or.inr (by rw [t,C.step.apply_symm_apply])
    · have e := D.step.injective (i.trans t.symm)
      exact False.elim (C.long x (by rw [e,C.step.apply_symm_apply]))
  funext x y
  apply propext
  refine ⟨fun e => h e,?_⟩
  rintro (eq|eq)
  · subst y
    exact local_eq x
  · subst x
    exact Or.symm (local_eq y)

theorem unique_rim (simple : Simple G) (p : Plane C G) (h : Hamilton G D) :
    D.rim = C.rim := by
  apply rim_rigid
  intro x y e
  by_contra n
  have ne : x ≠ y := by rintro rfl; exact D.simple.loop x e
  apply C.cut_nonedge ne n
  intro P cp
  exact Cycle.link e P (fun _ _ edge => lift_cut p (h e) cp simple (h edge))

def Respects (G H : Graph V) (f : Perm V) := ∀ a b, G a b ↔ H (f a) (f b)

def Iso (G H : Graph V) := ∃ f, Respects G H f

def aut (G : Graph V) : Subgroup (Perm V) where
  carrier := {f | Respects G G f}
  one_mem' := fun _ _ => Iff.rfl
  mul_mem' := by
    intro f g hf hg x y
    exact (hg x y).trans (hf (g x) (g y))
  inv_mem' := by
    intro f h x y
    change G x y ↔ G (f.symm x) (f.symm y)
    simpa only [apply_symm_apply] using (h (f.symm x) (f.symm y)).symm

def transport (C : Cycle V) (f : Perm V) : Cycle V where
  step := (f.symm.trans C.step).trans f
  full x y := by
    let s := (f.symm.trans C.step).trans f
    have e (n : ℕ) : (s^[n]) x = f ((C.step^[n]) (f.symm x)) := by
      induction n with
      | zero => exact (f.apply_symm_apply x).symm
      | succ n ih =>
        rw [iterate_succ_apply',ih,iterate_succ_apply']
        simp only [s,trans_apply,symm_apply_apply]
    obtain ⟨n,t⟩ := C.full (f.symm x) (f.symm y)
    exact ⟨n,(e n).trans (by rw [t,apply_symm_apply])⟩
  long x := by
    simp only [trans_apply,symm_apply_apply]
    intro e
    exact C.long _ (f.symm_apply_eq.mpr e.symm).symm

theorem respects_transport (C : Cycle V) (f : Perm V) : Respects C.rim (transport C f).rim f := by
  intro a b
  simp [Cycle.rim,transport]

theorem rim_map (c : Hamilton G C) (p : Plane D H) (h : Simple H)
    {f : Perm V} (r : Respects G H f) : Respects C.rim D.rim f := by
  have t := respects_transport C f
  have k : Hamilton H (transport C f) := by
    intro x y e
    obtain ⟨a,rfl⟩ := f.surjective x
    obtain ⟨b,rfl⟩ := f.surjective y
    exact (r a b).mp (c ((t a b).mpr e))
  rw [← unique_rim h p k]
  exact t

def Join (C : Cycle V) (I : Graph V) : Graph V := fun x y => C.rim x y ∨ I x y
def Minus (G H : Graph V) : Graph V := fun a b => G a b ∧ ¬H a b

def Add (H : Graph V) (a b : V) : Graph V :=
  fun x y => H x y ∨ (x = a ∧ y = b) ∨ (x = b ∧ y = a)

theorem plane_join (p : Plane C G) : Plane C (Join C G) := by
  rintro a b x y (ab|ab) xy w
  · obtain ⟨i,j,P,h,s,t⟩ := w
    exact t ((Cycle.link ab P h i j).mp s)
  · rcases xy with xy|xy
    · obtain ⟨i,j,P,h,s,t⟩ := w
      exact t ((h xy i j).mp s)
    exact p ab xy w

def stabilizer (C : Cycle V) (I : Graph V) := aut C.rim ⊓ aut I

theorem map_join {I J : Graph V} {f : Perm V} (p : Plane D (Join D J))
    (h : Simple (Join D J)) (ci : ∀ ⦃a b⦄, I a b → ¬C.rim a b)
    (dj : ∀ ⦃a b⦄, J a b → ¬D.rim a b) :
    Respects (Join C I) (Join D J) f ↔ Respects C.rim D.rim f ∧ Respects I J f := by
  constructor
  · intro r
    have w := rim_map (G:=Join C I) (C:=C) (fun _ _ e => Or.inl e) p h r
    refine ⟨w,?_⟩
    intro a b
    have t := r a b
    unfold Join at t
    have l := ci (a:=a) (b:=b)
    have k := dj (a:=f a) (b:=f b)
    have z := w a b
    tauto
  · rintro ⟨w,z⟩ a b
    exact or_congr (w a b) (z a b)

theorem group_eq {I : Graph V} (p : Plane C (Join C I)) (h : Simple (Join C I))
    (ci : ∀ ⦃a b⦄, I a b → ¬C.rim a b) : aut (Join C I) = stabilizer C I :=
  SetLike.ext fun _ => map_join p h ci ci

structure Test (G : Graph V) (C : Cycle V) (I : Graph V) : Prop where
  cycle : Hamilton G C
  symmetric : ∀ ⦃x y⦄, I x y → I y x
  chords : ∀ ⦃x y⦄, I x y → G x y ∧ ¬C.rim x y
  inside : Plane C I
  outside : Plane C (Minus G (Join C I))
  group : Nonempty (aut G ≃* stabilizer C I)

structure Source (G H : Graph V) : Prop where
  simple : Simple H
  sub : ∀ ⦃x y⦄, H x y → G x y
  embedding : ∃ C, Hamilton H C ∧ Plane C H ∧ Plane C (Minus G H)
  group : Nonempty (aut G ≃* aut H)
  essential : ∀ ⦃x y⦄, G x y → ¬ H x y → ¬Outer (Add H x y)

variable {I : Graph V}

theorem Test.simple (t : Test G C I) (sg : Simple G) : Simple (Join C I) where
  symm _ _ e := e.imp (fun e => C.simple.symm e) (fun i => t.symmetric i)
  loop a e := sg.loop a (e.elim (fun x => t.cycle x) (fun i => (t.chords i).1))

theorem Test.sub (t : Test G C I) : ∀ ⦃x y⦄, Join C I x y → G x y :=
  fun _ _ e => e.elim (fun x => t.cycle x) (fun i => (t.chords i).1)

theorem Test.forced (t : Test G C I) (sg : Simple G) (h : ThreeConnected G)
    (e : G a b) (missing : ¬Join C I a b) :
    ∃ x y, I x y ∧ Cross C a b x y := by
  have ne : a ≠ b := by rintro rfl; exact sg.loop a e
  have nr : ¬ C.rim a b := fun r => missing (Or.inl r)
  by_contra! fail
  apply C.cut_nonedge ne nr
  intro P cut
  apply h ne P
  intro x y edge i j
  by_cases inc : Join C I x y
  · rcases inc with r|v
    · exact cut r i j
    · exact ⟨fun l => Classical.byContradiction fun m => fail x y v ⟨i,j,P,cut,l,m⟩,
        fun m => Classical.byContradiction fun l => fail y x (t.symmetric v) ⟨j,i,P,cut,m,l⟩⟩
  have symm : Simple (Minus G (Join C I)) :=
    ⟨fun _ _ z => ⟨sg.symm z.1,fun k => z.2 ((t.simple sg).symm k)⟩,
      fun a z => sg.loop a z.1⟩
  exact lift_cut t.outside ⟨e,missing⟩ cut symm ⟨edge,inc⟩ i j

theorem Test.source (t : Test G C I) (sg : Simple G) (h : ThreeConnected G) :
    Source G (Join C I) where
  simple := t.simple sg
  sub := t.sub
  embedding := ⟨C,fun _ _ e => .inl e,plane_join t.inside,t.outside⟩
  group := by
    rw [group_eq (plane_join t.inside) (t.simple sg) (fun _ _ e => (t.chords e).2)]
    exact t.group
  essential := by
    rintro a b e m ⟨D,p⟩
    obtain ⟨x,y,i,w⟩ := t.forced sg h e m
    have s : Simple (Add (Join C I) a b) := by
      constructor
      · intro x y r
        rcases r with edge|eq|eq
        · exact Or.inl ((t.simple sg).symm edge)
        · exact Or.inr (.inr (And.symm eq))
        · exact Or.inr (.inl (And.symm eq))
      · intro x r
        have ne : a ≠ b := by rintro rfl; exact sg.loop _ e
        rcases r with t'|t'|t'
        · exact (t.simple sg).loop x t'
        · exact ne (t'.1.symm.trans t'.2)
        · exact ne (t'.2.symm.trans t'.1)
    have eq := unique_rim (D:=C) s p (fun _ _ z => Or.inl (.inl z))
    apply p (a:=a) (b:=b) (x:=x) (y:=y) (.inr (.inl ⟨rfl,rfl⟩)) (.inl (.inr i))
    unfold Cross at *
    rwa [← eq]

theorem Source.test (w : Source G H) : ∃ C I, Test G C I ∧ H = Join C I := by
  obtain ⟨C,r,p,out⟩ := w.embedding
  let I := Minus H C.rim
  have ci : ∀ ⦃x y⦄, I x y → ¬ C.rim x y := fun _ _ e => e.2
  have eq : H = Join C I := by
    funext x y
    have sub : C.rim x y → H x y := fun e => r e
    apply propext
    unfold Join I Minus
    tauto
  have pp : Plane C I := fun _ _ _ _ e f => p e.1 f.1
  have s : Simple (Join C I) := eq ▸ w.simple
  refine ⟨C,I,⟨fun _ _ e => w.sub (r e),?_,?_,pp,?_,?_⟩,eq⟩
  · exact fun _ _ e => ⟨w.simple.symm e.1,fun t => e.2 (C.simple.symm t)⟩
  · exact fun _ _ e => ⟨w.sub e.1,e.2⟩
  · rwa [← eq]
  · rw [← group_eq (plane_join pp) s ci,← eq]
    exact w.group

def Unique (G : Graph V) :=
  (∃ H, Source G H) ∧ ∀ ⦃H K⦄, Source G H → Source G K → Iso H K

def OneClass (G : Graph V) :=
  (∃ C I, Test G C I) ∧ ∀ ⦃C D I J⦄, Test G C I → Test G D J →
    ∃ f, Respects C.rim D.rim f ∧ Respects I J f

theorem possible (sg : Simple G) (h : ThreeConnected G) :
    (∃ H, Source G H) ↔ ∃ C I, Test G C I := by
  constructor
  · rintro ⟨H,s⟩
    obtain ⟨C,I,t,_⟩ := s.test
    exact ⟨C,I,t⟩
  · rintro ⟨C,I,t⟩
    exact ⟨_,t.source sg h⟩

theorem unique (sg : Simple G) (h : ThreeConnected G) : Unique G ↔ OneClass G := by
  constructor
  · rintro ⟨w,r⟩
    refine ⟨(possible sg h).mp w,?_⟩
    intro C D I J t u
    obtain ⟨f,m⟩ := r (t.source sg h) (u.source sg h)
    exact ⟨f,(map_join (plane_join u.inside) (u.simple sg) (fun _ _ e => (t.chords e).2)
      (fun _ _ e => (u.chords e).2)).mp m⟩
  · rintro ⟨w,r⟩
    refine ⟨(possible sg h).mpr w,?_⟩
    intro H K x y
    obtain ⟨C,I,t,rfl⟩ := x.test
    obtain ⟨D,J,u,rfl⟩ := y.test
    obtain ⟨f,m⟩ := r t u
    exact ⟨f,(map_join (plane_join u.inside) (u.simple sg) (fun _ _ e => (t.chords e).2)
      (fun _ _ e => (u.chords e).2)).mpr m⟩

#print axioms unique_rim
#print axioms Test.forced
#print axioms possible
#print axioms unique

end Precursor

import Sectors

namespace Hive

inductive Axis where
  | X | Y | Z
  deriving DecidableEq

open Axis

def Axis.coord (d : Axis) (p : Cell) :=
  match d with
  | X => p.x
  | Y => p.y
  | Z => p.z

structure Cut where
  axis : Axis
  pos : Bool
  mark : ℤ

def Cut.test (d : Cut) (p : Cell) :=
  if d.pos then d.mark ≤ d.axis.coord p else d.axis.coord p < d.mark

def Cut.rev (d : Cut) : Cut := ⟨d.axis,!d.pos,d.mark⟩

theorem test_rev (d : Cut) (p : Cell) : d.rev.test p ↔ ¬d.test p := by
  cases d with
  | mk i s u => cases s <;> simp [Cut.rev,Cut.test]

def Split (a b : Box) (d : Cut) :=
  (∀ p, a.has p → d.test p) ∧ ∀ p, b.has p → ¬d.test p

def InHex (n : ℕ) (p : Cell) := Unit p ∧ (hex n).has p

variable {n : ℕ} {a b c : Box} {i j k : Cut}

theorem split_exists (ha : a.tight) (hb : b.tight) (d : Disjoint a.cells b.cells) :
    ∃ i, Split a b i := by
  rcases separated ha hb d with e|e|e|e|e|e
  · refine ⟨⟨X,false,b.xl⟩,?_⟩
    constructor <;> intro p e' <;> simp [Cut.test,Axis.coord,Box.has] at e' ⊢ <;> omega
  · refine ⟨⟨X,true,a.xl⟩,?_⟩
    constructor <;> intro p e' <;> simp [Cut.test,Axis.coord,Box.has] at e' ⊢ <;> omega
  · refine ⟨⟨Y,false,b.yl⟩,?_⟩
    constructor <;> intro p e' <;> simp [Cut.test,Axis.coord,Box.has] at e' ⊢ <;> omega
  · refine ⟨⟨Y,true,a.yl⟩,?_⟩
    constructor <;> intro p e' <;> simp [Cut.test,Axis.coord,Box.has] at e' ⊢ <;> omega
  · refine ⟨⟨Z,false,b.zl⟩,?_⟩
    constructor <;> intro p e' <;> simp [Cut.test,Axis.coord,Box.has] at e' ⊢ <;> omega
  · refine ⟨⟨Z,true,a.zl⟩,?_⟩
    constructor <;> intro p e' <;> simp [Cut.test,Axis.coord,Box.has] at e' ⊢ <;> omega

theorem Bad.no_half (h : Bad n a b c) (d : Cut)
    (side : ∀ p, InHex n p → (a.has p ↔ d.test p)) : False := by
  obtain ⟨ax,s,u⟩ := d
  have pos (A B C : Box) (bad : Bad n A B C)
      (e : ∀ t, InHex n t → (A.has t ↔ (if s then u ≤ t.x else t.x < u))) : False := by
    cases s
    · apply (bad.move motion_negate).no_cap (u := -u)
      intro t ut et
      have ht : InHex n t.negate :=
        ⟨motion_negate.unit _ ut,motion_negate.region _ _ et⟩
      rw [motion_negate.action,e _ ht]
      simp [Cell.negate]
      omega
    · exact bad.no_cap (u := u) fun t ut et => (e _ ⟨ut,et⟩).trans (by simp)
  cases ax with
  | X => exact pos _ _ _ h side
  | Y =>
    apply pos _ _ _ (h.move motion_spin)
    intro t ht
    rw [motion_spin.action,side _ ⟨motion_spin.unit _ ht.1,motion_spin.region _ _ ht.2⟩]
    rfl
  | Z =>
    apply pos _ _ _ ((h.move motion_spin).move motion_spin)
    intro t ht
    have hu := motion_spin.unit _ ht.1
    have he := motion_spin.region _ _ ht.2
    rw [motion_spin.action,motion_spin.action,
      side _ ⟨motion_spin.unit _ hu,motion_spin.region _ _ he⟩]
    rfl

theorem Bad.extra (h : Bad n a b c) (d : Cut) (s : ∀ p, a.has p → d.test p) :
    ∃ p, InHex n p ∧ d.test p ∧ ¬a.has p := by
  by_contra! e
  exact h.no_half d fun p hp => ⟨s p,e p hp⟩

theorem Bad.witnesses (h : Bad n a b c) (x : Split a b i) (y : Split b c j)
    (z : Split c a k) :
    (∃ p, InHex n p ∧ i.test p ∧ ¬j.test p ∧ k.test p) ∧
    (∃ p, InHex n p ∧ ¬i.test p ∧ j.test p ∧ ¬k.test p) := by
  obtain ⟨p,hp,ip,na⟩ := h.extra i x.1
  obtain ⟨q,hq,kq,na'⟩ := h.extra k.rev fun t ha => (test_rev k t).mpr (z.2 t ha)
  rw [test_rev] at kq
  have cp : c.has p := (h.cover _ hp.1 hp.2).resolve_left na |>.resolve_left
    (fun hb => x.2 p hb ip)
  have bq : b.has q := (h.cover _ hq.1 hq.2).resolve_left na' |>.resolve_right
    (fun hc => kq (z.1 q hc))
  exact ⟨⟨p,hp,ip,y.2 p cp,z.1 p cp⟩,⟨q,hq,x.2 q bq,y.1 q bq,kq⟩⟩

def Cross (i j k : Cut) :=
  (∃ p, Unit p ∧ i.test p ∧ ¬j.test p ∧ k.test p) ∧
  (∃ p, Unit p ∧ ¬i.test p ∧ j.test p ∧ ¬k.test p)

theorem Cross.distinct (a : Cross i j k) (b : Cross j k i) : i.axis ≠ j.axis := by
  obtain ⟨⟨p,_,ip,jp,_⟩,⟨q,_,iq,jq,_⟩⟩ := a
  obtain ⟨⟨r,_,jr,_,ir⟩,⟨s,_,js,_,is'⟩⟩ := b
  intro eq
  simp only [Cut.test,eq] at ip jp iq jq jr ir js is'
  cases hi : i.pos <;> cases hj : j.pos <;>
    simp [hi,hj] at ip jp iq jq jr ir js is' <;> omega

theorem Cross.signs (a : Cross i j k) (b : Cross j k i) (c : Cross k i j) (hx : i.pos = true) : j.pos = true ∧ k.pos = true := by
  have dx := a.distinct b
  have dy := b.distinct c
  have dz := c.distinct a
  have bounds (p : Cell) (hp : Unit p) :
      -2 ≤ i.axis.coord p + j.axis.coord p + k.axis.coord p ∧
      i.axis.coord p + j.axis.coord p + k.axis.coord p ≤ -1 := by
    unfold Unit at hp
    cases hi : i.axis <;> cases hj : j.axis <;> cases hk : k.axis <;>
      simp [hi,hj,hk,Axis.coord] at dx dy dz ⊢ <;> omega
  obtain ⟨⟨p,hp,ip,jp,kp⟩,⟨q,hq,iq,jq,kq⟩⟩ := a
  obtain ⟨⟨r,hr,jr,kr,ir⟩,⟨s,hs,js,ks,is'⟩⟩ := b
  obtain ⟨⟨t,ht,kt,it',jt⟩,⟨u,hu,ku,iu,ju⟩⟩ := c
  have := bounds p hp
  have := bounds q hq
  have := bounds r hr
  have := bounds s hs
  have := bounds t ht
  have := bounds u hu
  cases hj : j.pos <;> cases hk : k.pos <;>
    simp [Cut.test,hx,hj,hk] at ip jp kp iq jq kq jr kr ir js ks is' kt it' jt ku iu ju ⊢ <;>
    omega

theorem Bad.cross (h : Bad n a b c) (x : Split a b i) (y : Split b c j) (z : Split c a k) :
    Cross i j k := by
  obtain ⟨⟨p,hp,r⟩,⟨q,hq,s⟩⟩ := h.witnesses x y z
  exact ⟨⟨p,hp.1,r⟩,⟨q,hq.1,s⟩⟩

theorem Bad.distinct (h : Bad n a b c) (x : Split a b i) (y : Split b c j)
    (z : Split c a k) : i.axis ≠ j.axis :=
  (h.cross x y z).distinct (h.cycle.cross y z x)

theorem Bad.signs (h : Bad n a b c) (x : Split a b i) (y : Split b c j)
    (z : Split c a k) (hx : i.pos = true) : j.pos = true ∧ k.pos = true :=
  (h.cross x y z).signs (h.cycle.cross y z x) (h.cycle.cycle.cross z x y) hx

end Hive

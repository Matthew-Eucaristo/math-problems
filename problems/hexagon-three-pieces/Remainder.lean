import Transverse

namespace Hive.Quad
open Axis Finset

structure Fits (n u : ℤ) (a : Box) : Prop where
  good : Good n a
  wide : Wide n a
  area : Allowed n u a.area
  diff : a.sig ≠ (cap n u).sig

structure Rest (n u : ℤ) (a b c : Box) : Prop where
  pro : Profile n u
  ga : Fits n u a
  gb : Fits n u b
  gc : Fits n u c
  ab : Disjoint a.cells b.cells
  bc : Disjoint b.cells c.cells
  ca : Disjoint c.cells a.cells
  sum : discr n u+dev n a.area+dev n b.area+dev n c.area = 0
  all : ∀ p, Unit p → (hex n).has p → (a.has p ∨ b.has p ∨ c.has p ↔ p.x < u)

variable {n u t : ℤ} {a b c : Box} {s : Finset Box}

theorem Rest.cycle (h : Rest n u a b c) : Rest n u b c a where
  pro := h.pro
  ga := h.gb
  gb := h.gc
  gc := h.ga
  ab := h.bc
  bc := h.ca
  ca := h.ab
  sum := by have := h.sum; omega
  all p w z := by have := h.all p w z; tauto

theorem Rest.swap (h : Rest n u a b c) : Rest n u a c b where
  pro := h.pro
  ga := h.ga
  gb := h.gc
  gc := h.gb
  ab := h.ca.symm
  bc := h.bc.symm
  ca := h.ab.symm
  sum := by have := h.sum; omega
  all p w z := by have := h.all p w z; tauto

theorem Fits.mirror (h : Fits n u a) : Fits n u a.mirror :=
  ⟨motion_mirror.good _ _ h.good,by
    have := h.wide
    simp only [Wide,Box.mirror] at this ⊢
    omega,by rw [motion_mirror.size _ h.good.1]; exact h.area,
    by rw [sig_mirror]; exact h.diff⟩

theorem Rest.mirror (h : Rest n u a b c) : Rest n u a.mirror b.mirror c.mirror where
  pro := h.pro
  ga := h.ga.mirror
  gb := h.gb.mirror
  gc := h.gc.mirror
  ab := move_disjoint motion_mirror h.ab
  bc := move_disjoint motion_mirror h.bc
  ca := move_disjoint motion_mirror h.ca
  sum := by
    rw [motion_mirror.size _ h.ga.good.1,motion_mirror.size _ h.gb.good.1,
      motion_mirror.size _ h.gc.good.1]
    exact h.sum
  all p w z := by
    simp only [motion_mirror.action]
    exact h.all _ (motion_mirror.unit _ w) (motion_mirror.region _ _ z)

theorem Near.rest (h : Near n s) (r : Range s 2) (pro : Profile n u) (m : cap n u ∈ s) :
    ∃ a b c, Rest n u a b c := by
  obtain ⟨a,b,c,ab,ac,bc,eq⟩ := card_eq_three.mp
    (show (s.erase (cap n u)).card = 3 by rw [card_erase_of_mem m,h.count])
  have e : s = {cap n u,a,b,c} := by rw [← eq,insert_erase m]
  have other (d : Box) (md : d ∈ ({a,b,c} : Finset Box)) : d ∈ s ∧ cap n u ≠ d := by
    rw [← eq] at md
    exact ⟨mem_of_mem_erase md,Ne.symm (ne_of_mem_erase md)⟩
  obtain ⟨ma,na⟩ := other a (by simp)
  obtain ⟨mb,nb⟩ := other b (by simp)
  obtain ⟨mc,nc⟩ := other c (by simp)
  have sum := h.total (by have := h.side; omega) na nb nc ab ac bc e
  have ar := cap_area pro.lo.le pro.hi
  have w : discr n u + dev n a.area + dev n b.area + dev n c.area = 0 := by
    unfold dev discr
    linarith
  have dif (d : Box) (md : d ∈ s) : |dev n d.area - discr n u| ≤ 4 := by
    rw [abs_le]
    unfold dev discr
    constructor <;> linarith [r d md _ m,r _ m d md]
  have fit (d : Box) (md : d ∈ s) (ne : cap n u ≠ d) (ok : Allowed n u d.area) : Fits n u d :=
    ⟨h.good d md,h.wide md,ok,h.shape _ md _ m ne.symm⟩
  refine ⟨a,b,c,pro,fit _ ma na (pro.other w (dif a ma) (dif b mb) (dif c mc)),
    fit _ mb nb (pro.other (B := c.area) (C := a.area) (by omega) (dif b mb) (dif c mc) (dif a ma)),
    fit _ mc nc (pro.other (B := a.area) (C := b.area) (by omega) (dif c mc) (dif a ma) (dif b mb)),
    h.disj _ ma _ mb ab,h.disj _ mb _ mc bc,h.disj _ mc _ ma ac.symm,w,?_⟩
  intro p t z
  have all : (cap n u).has p ∨ a.has p ∨ b.has p ∨ c.has p := by simpa [e] using h.cover p t z
  have ca := apart.mp (h.disj _ m _ ma na) p t
  have cb := apart.mp (h.disj _ m _ mb nb) p t
  have cc := apart.mp (h.disj _ m _ mc nc) p t
  rw [cap_has t z] at all ca cb cc
  grind

theorem chooseSplit (g : Fits n u a) (h : Fits n u b) (d : Disjoint a.cells b.cells) :
    ∃ i : Cut, Split a b i ∧ mark n i.mark := by
  have x := g.wide
  have y := h.wide
  unfold Wide at x y
  rcases separated g.good.1 h.good.1 d with e|e|e|e|e|e
  · refine ⟨⟨X,false,b.xl⟩,?_,by simp only [mark]; omega⟩
    constructor <;> intro p e' <;> simp [Cut.test,Axis.coord,Box.has] at e' ⊢ <;> omega
  · refine ⟨⟨X,true,a.xl⟩,?_,by simp only [mark]; omega⟩
    constructor <;> intro p e' <;> simp [Cut.test,Axis.coord,Box.has] at e' ⊢ <;> omega
  · refine ⟨⟨Y,false,b.yl⟩,?_,by simp only [mark]; omega⟩
    constructor <;> intro p e' <;> simp [Cut.test,Axis.coord,Box.has] at e' ⊢ <;> omega
  · refine ⟨⟨Y,true,a.yl⟩,?_,by simp only [mark]; omega⟩
    constructor <;> intro p e' <;> simp [Cut.test,Axis.coord,Box.has] at e' ⊢ <;> omega
  · refine ⟨⟨Z,false,b.zl⟩,?_,by simp only [mark]; omega⟩
    constructor <;> intro p e' <;> simp [Cut.test,Axis.coord,Box.has] at e' ⊢ <;> omega
  · refine ⟨⟨Z,true,a.zl⟩,?_,by simp only [mark]; omega⟩
    constructor <;> intro p e' <;> simp [Cut.test,Axis.coord,Box.has] at e' ⊢ <;> omega

def Side (n u : ℤ) (a : Box) (i : Cut) :=
  ∀ p, Unit p → (hex n).has p → (a.has p ↔ p.x < u ∧ i.test p)

theorem Rest.under (h : Rest n u a b c) (p : Cell) (w : Unit p) (z : (hex n).has p) :
    a.has p → p.x < u := fun e => (h.all p w z).mp (.inl e)

theorem Rest.partition (h : Rest n u a b c) {i j : Cut} (s : Side n u a i) (d : Split b c j)
    (p : Cell) (w : Unit p) (z : (hex n).has p) :
    (b.has p ↔ (p.x < u ∧ ¬i.test p) ∧ j.test p) ∧
    (c.has p ↔ (p.x < u ∧ ¬i.test p) ∧ ¬j.test p) := by
  have y := h.all p w z
  have t := s p w z
  have x := d.1 p
  have v := d.2 p
  have ab := apart.mp h.ab p w
  have ca := apart.mp h.ca p w
  tauto

end Hive.Quad

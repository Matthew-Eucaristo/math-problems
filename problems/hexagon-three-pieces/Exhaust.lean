import LowerSide

namespace Hive.Quad
open Axis

variable {n u v w t : ℤ} {a b c : Box} {i j k : Cut}

theorem Rest.noSide (h : Rest n u a b c) (m : mark n i.mark) (s : Side n u a i) : False := by
  obtain ⟨x,d,v⟩ := i
  change mark n v at m
  cases x <;> cases d
  · have vu : v < u := by
      obtain ⟨p,w,z⟩ := occupied h.gb.good.1
      have r := inside_hex h.gb.good.2 z
      have l := h.cycle.under _ w r z
      have e := apart.mp h.ab p w
      rw [s p w r] at e
      simp only [Cut.test,Axis.coord,Bool.false_eq_true,if_false] at e
      by_contra! g
      exact e ⟨l,by omega⟩ z
    apply h.pro.notCap h.ga m
    intro p w z
    rw [s p w z]
    simp [Cut.test,Axis.coord]
    omega
  · exact h.notCenter m s
  · exact h.notLow m s
  · apply h.pro.notHigh h.ga m
    exact fun p w z => (s p w z).trans and_comm
  · apply h.mirror.notLow m
    intro p w z
    rw [motion_mirror.action]
    exact s _ (motion_mirror.unit _ w) (motion_mirror.region _ _ z)
  · apply h.pro.notHigh h.ga.mirror m
    intro p w z
    rw [motion_mirror.action]
    exact (s _ (motion_mirror.unit _ w) (motion_mirror.region _ _ z)).trans and_comm

theorem Rest.extra (h : Rest n u a b c) (m : mark n i.mark) (s : ∀ p, a.has p → i.test p) :
    ∃ p, Unit p ∧ (hex n).has p ∧ p.x < u ∧ i.test p ∧ ¬a.has p := by
  by_contra! e
  exact h.noSide m fun p t z =>
    ⟨fun q => ⟨h.under p t z q,s p q⟩,fun q => e p t z q.1 q.2⟩

theorem Rest.cross (h : Rest n u a b c) (x : Split a b i) (y : Split b c j) (z : Split c a k)
    (l : mark n i.mark) (r : mark n k.mark) : Cross i j k := by
  obtain ⟨p,hp,ep,pp,ip,na⟩ := h.extra l x.1
  obtain ⟨q,hq,eq,qq,kq,na'⟩ := h.extra (i := k.rev) r fun t ha => (test_rev k t).mpr (z.2 t ha)
  rw [test_rev] at kq
  have cp : c.has p := ((h.all p hp ep).mpr pp).resolve_left na |>.resolve_left
    (fun hb => x.2 p hb ip)
  have bq : b.has q := ((h.all q hq eq).mpr qq).resolve_left na' |>.resolve_right
    (fun hc => kq (z.1 q hc))
  exact ⟨⟨p,hp,ip,y.2 p cp,z.1 p cp⟩,⟨q,hq,x.2 q bq,y.1 q bq,kq⟩⟩

theorem Rest.xyz (h : Rest n u a b c) (mv : mark n v) (mw : mark n w) (mt : mark n t)
    (x : Split a b ⟨X,true,v⟩) (y : Split b c ⟨Y,true,w⟩) (z : Split c a ⟨Z,true,t⟩) :
    False := by
  have hn := h.pro.five
  have pu := h.pro.lo
  have vu : v < u := by
    obtain ⟨p,i,j⟩ := occupied h.ga.good.1
    have l := h.under _ i (inside_hex h.ga.good.2 j) j
    have r : v ≤ p.x := x.1 p j
    omega
  have own (p : Cell) (i : Unit p) (g : (hex n).has p) :
      (a.has p ↔ p.x < u ∧ v ≤ p.x ∧ p.z < t) ∧
      (b.has p ↔ w ≤ p.y ∧ p.x < v) ∧ (c.has p ↔ p.x < u ∧ t ≤ p.z ∧ p.y < w) := by
    have ax := x.1 p
    have bx := x.2 p
    have by' := y.1 p
    have cy := y.2 p
    have cz := z.1 p
    have az := z.2 p
    simp [Cut.test,Axis.coord] at ax bx by' cy cz az
    have cov := h.all p i g
    grind
  have total : v+w+t=0 := by
    have hu := h.pro.hi
    simp only [mark,mid] at mv mw mt
    rcases lt_trichotomy (v+w+t) 0 with l|e|g
    · obtain ⟨p,i,e⟩ := fill_ranges v u w n t n vu (by omega) (by omega) l (by omega)
      have j : (hex n).has p := by simp only [hex,Box.has]; omega
      have cov := h.all p i j
      rw [(own p i j).1,(own p i j).2.1,(own p i j).2.2] at cov
      omega
    · exact e
    · obtain ⟨p,i,e⟩ := fill_ranges (-n) v (-n) w (-n) t (by omega)
        (by omega) (by omega) (by omega) g
      have j : (hex n).has p := by simp only [hex,Box.has]; omega
      have cov := h.all p i j
      rw [(own p i j).1,(own p i j).2.1,(own p i j).2.2] at cov
      omega
  exact no_junction h.pro mv mw mt total h.ga.area h.gb.area h.gc.area h.sum
    (slab h.pro h.ga.good mt mv vu fun p i g => (own p i g).1)
    (wedge_size h.pro h.gb.good mw mv fun p i g => (own p i g).2.1)

theorem Rest.posX (h : Rest n u a b c) (m : mark n v) (x : Split a b ⟨X,true,v⟩) : False := by
  obtain ⟨⟨d,i,w⟩,y,l⟩ := chooseSplit h.gb h.gc h.bc
  obtain ⟨⟨e,j,t⟩,z,r⟩ := chooseSplit h.gc h.ga h.ca
  have a' := h.cross x y z m r
  have b' := h.cycle.cross y z x l m
  have c' := h.cycle.cycle.cross z x y r l
  have s : i = true ∧ j = true := a'.signs b' c' rfl
  obtain ⟨rfl,rfl⟩ := s
  have dx : X ≠ d := a'.distinct b'
  have dy : d ≠ e := b'.distinct c'
  have dz : e ≠ X := c'.distinct a'
  have pr : d = Y ∧ e = Z ∨ d = Z ∧ e = Y := by cases d <;> cases e <;> simp_all
  rcases pr with ⟨rfl,rfl⟩|⟨rfl,rfl⟩
  · exact h.xyz m l r x y z
  · apply h.mirror.xyz (v:=v) (w:=w) (t:=t) m l r
    · constructor
      · exact fun p w => x.1 p.mirror ((motion_mirror.action _ _).mp w)
      · exact fun p w => x.2 p.mirror ((motion_mirror.action _ _).mp w)
    · constructor
      · exact fun p w => y.1 p.mirror ((motion_mirror.action _ _).mp w)
      · exact fun p w => y.2 p.mirror ((motion_mirror.action _ _).mp w)
    · constructor
      · exact fun p w => z.1 p.mirror ((motion_mirror.action _ _).mp w)
      · exact fun p w => z.2 p.mirror ((motion_mirror.action _ _).mp w)

theorem Rest.ifX (h : Rest n u a b c) (m : mark n i.mark) (x : Split a b i) (eq : i.axis = X) :
    False := by
  obtain ⟨d,s,v⟩ := i
  change d = X at eq
  subst d
  cases s
  · apply h.cycle.swap.posX (v:=v) m
    constructor
    · intro p w
      have r := x.2 p w
      simp [Cut.test,Axis.coord] at r ⊢
      exact r
    · intro p w
      have r := x.1 p w
      simp [Cut.test,Axis.coord] at r ⊢
      exact r
  · exact h.posX m x

theorem Rest.impossible (h : Rest n u a b c) : False := by
  obtain ⟨i,x,m⟩ := chooseSplit h.ga h.gb h.ab
  obtain ⟨j,y,l⟩ := chooseSplit h.gb h.gc h.bc
  obtain ⟨k,z,r⟩ := chooseSplit h.gc h.ga h.ca
  have a' := h.cross x y z m r
  have b' := h.cycle.cross y z x l m
  have c' := h.cycle.cycle.cross z x y r l
  have dx := a'.distinct b'
  have dy := b'.distinct c'
  have dz := c'.distinct a'
  have axes : i.axis = X ∨ j.axis = X ∨ k.axis = X := by
    cases hi : i.axis <;> cases hj : j.axis <;> cases hk : k.axis <;> simp_all
  rcases axes with t|t|t
  · exact h.ifX m x t
  · exact h.cycle.ifX l y t
  · exact h.cycle.cycle.ifX r z t

#print axioms Rest.impossible

end Hive.Quad

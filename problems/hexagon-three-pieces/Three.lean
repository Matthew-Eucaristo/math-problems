import Cuts

namespace Hive
open Axis

variable {a b c : Box} {n : ℕ} {u v w : ℤ}

theorem inside_coord (i : Axis) (h : InHex n t) :
    -(n : ℤ) ≤ i.coord t ∧ i.coord t < n := by
  have := h.2
  cases i <;> simp only [Axis.coord,hex,Box.has] at * <;> omega

theorem interior (i : Axis) (ha : Good n a) (hb : Good n b) (s : Split a b ⟨i,true,u⟩) :
    -(n : ℤ) < u ∧ u < n := by
  obtain ⟨p,up,hp⟩ := occupied ha.1
  obtain ⟨q,uq,hq⟩ := occupied hb.1
  have t := inside_coord i (n := n) (t := p) ⟨up,inside_hex ha.2 hp⟩
  have t' := inside_coord i (n := n) (t := q) ⟨uq,inside_hex hb.2 hq⟩
  have i' := s.1 p hp
  have j' := s.2 q hq
  simp [Cut.test] at i' j'
  omega

theorem Bad.xyz (h : Bad n a b c)
    (x : Split a b ⟨X,true,u⟩) (y : Split b c ⟨Y,true,v⟩) (z : Split c a ⟨Z,true,w⟩) :
    False := by
  have rx := interior X h.ha h.hb x
  have ry := interior Y h.hb h.hc y
  have rz := interior Z h.hc h.ha z
  have own (p : Cell) (ut : Unit p) (ht : (hex n).has p) :
      (a.has p ↔ u ≤ p.x ∧ p.z < w) ∧
      (b.has p ↔ v ≤ p.y ∧ p.x < u) ∧
      (c.has p ↔ w ≤ p.z ∧ p.y < v) := by
    have ax := x.1 p
    have bx := x.2 p
    have by' := y.1 p
    have cy := y.2 p
    have cz := z.1 p
    have az := z.2 p
    simp [Cut.test,Axis.coord] at ax bx by' cy cz az
    have cov := h.cover p ut ht
    grind
  have total : u+v+w=0 := by
    rcases lt_trichotomy (u+v+w) 0 with l|e|g
    · obtain ⟨t,ut,e⟩ := fill_ranges u n v n w n rx.2 ry.2 rz.2 l (by omega)
      have ht : (hex n).has t := by simp only [hex,Box.has]; omega
      have cov := h.cover t ut ht
      rw [(own t ut ht).1,(own t ut ht).2.1,(own t ut ht).2.2] at cov
      omega
    · exact e
    · obtain ⟨t,ut,e⟩ := fill_ranges (-(n : ℤ)) u (-(n : ℤ)) v (-(n : ℤ)) w
        rx.1 ry.1 rz.1 (by omega) g
      have ht : (hex n).has t := by simp only [hex,Box.has]; omega
      have cov := h.cover t ut ht
      rw [(own t ut ht).1,(own t ut ht).2.1,(own t ut ht).2.2] at cov
      omega
  apply h.no_fan total (fun t ut ht => (own t ut ht).1)
  · intro t ut ht
    rw [motion_spin.action]
    exact (own _ (motion_spin.unit _ ut) (motion_spin.region _ _ ht)).2.1
  · intro t ut ht
    rw [motion_spin.action,motion_spin.action]
    exact (own _ (motion_spin.unit _ (motion_spin.unit _ ut))
      (motion_spin.region _ _ (motion_spin.region _ _ ht))).2.2

theorem Bad.first_x (h : Bad n a b c) (e : b.xh ≤ a.xl) : False := by
  have x : Split a b ⟨X,true,a.xl⟩ := by
    constructor <;> intro p hp <;> simp [Cut.test,Axis.coord,Box.has] at hp ⊢ <;> omega
  obtain ⟨⟨d,i,v⟩,y⟩ := split_exists h.hb.1 h.hc.1 h.bc
  obtain ⟨⟨r,j,w⟩,z⟩ := split_exists h.hc.1 h.ha.1 h.ca
  have hi := h.signs x y z rfl
  change i = true ∧ j = true at hi
  obtain ⟨rfl,rfl⟩ := hi
  have dx : X ≠ d := h.distinct x y z
  have dy : d ≠ r := h.cycle.distinct y z x
  have dz : r ≠ X := h.cycle.cycle.distinct z x y
  have pr : d = Y ∧ r = Z ∨ d = Z ∧ r = Y := by cases d <;> cases r <;> simp_all
  rcases pr with ⟨rfl,rfl⟩|⟨rfl,rfl⟩
  · exact h.xyz x y z
  · apply (h.move motion_mirror).xyz (u:=a.xl) (v:=v) (w:=w)
    · constructor
      · exact fun t ht => x.1 t.mirror ((motion_mirror.action _ _).mp ht)
      · exact fun t ht => x.2 t.mirror ((motion_mirror.action _ _).mp ht)
    · constructor
      · exact fun t ht => y.1 t.mirror ((motion_mirror.action _ _).mp ht)
      · exact fun t ht => y.2 t.mirror ((motion_mirror.action _ _).mp ht)
    · constructor
      · exact fun t ht => z.1 t.mirror ((motion_mirror.action _ _).mp ht)
      · exact fun t ht => z.2 t.mirror ((motion_mirror.action _ _).mp ht)

theorem minimal (h : Admissible n a b c) (hn : 2 ≤ n) :
    (Hexagon.formula n : ℤ) ≤ defect a b c := by
  by_contra! small
  have bad : Bad n a b c := ⟨h,hn,small⟩
  have reverse := bad.cycle.swap
  rcases separated h.ha.1 h.hb.1 h.ab with e|e|e|e|e|e
  · exact reverse.first_x e
  · exact bad.first_x e
  · exact (reverse.move motion_spin).first_x e
  · exact (bad.move motion_spin).first_x e
  · exact ((reverse.move motion_spin).move motion_spin).first_x e
  · exact ((bad.move motion_spin).move motion_spin).first_x e

theorem conjecture_6_3 (n : ℕ) (hn : 2 ≤ n) :
    IsLeast {d : ℤ | ∃ a b c, Admissible n a b c ∧ defect a b c = d}
      (Hexagon.formula n : ℤ) := by
  refine ⟨attained n hn,?_⟩
  rintro d ⟨a,b,c,h,rfl⟩
  exact minimal h hn


theorem minimum_II (n y : ℕ) (lo : n < y) (hi : y < 2*n) :
    let t := 2*(n : ℤ)-y
    IsLeast {d : ℤ | ∃ a b c w, Tiling n a b c ∧ CrossCut n a b c t w ∧
      -(n : ℤ) < w ∧ t+w < n ∧ defect a b c = d}
      (Hexagon.tCost n y (Hexagon.err n y) : ℤ) := by
  have h := Hexagon.best_cut (y-n) (by omega)
  obtain ⟨ad,cut,cost⟩ := rounded_cut lo hi
  constructor
  · exact ⟨_,_,_,_,ad.toTiling,cut,by omega,by omega,cost⟩
  · rintro d ⟨a,b,c,w,t,cross,_,bound,rfl⟩
    exact cross_bound (by omega) (by omega) bound (by omega) t cross

#print axioms minimum_II
#print axioms conjecture_6_3
end Hive

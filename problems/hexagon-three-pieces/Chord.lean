import Attain

namespace Hive
open Finset Hexagon

variable {a b c : Box} {n : ℕ} {u v w : ℤ}

theorem Bad.short_cap (h : Bad n a b c) (cut : CapX n a u) :
    0 < u ∧ u < (n : ℤ) ∧ a = cap n u := by
  have hi : u < (n : ℤ) := by
    obtain ⟨p,up,hp⟩ := occupied h.ha.1
    have he := inside_hex h.ha.2 hp
    have := (cut p up he).mp hp
    simp only [hex,Box.has] at he
    omega
  have lo : 0 < u := by
    by_contra! e
    have sub : (cap n 0).cells ⊆ a.cells := by
      intro t ht
      obtain ⟨ut,pt⟩ := mem_cells.mp ht
      have et := inside_hex (cap_good (le_refl 0) h.pos).2 pt
      have := (cap_has ut et).mp pt
      exact mem_cells.mpr ⟨ut,(cut t ut et).mpr (by omega)⟩
    have le : (cap n 0).area ≤ a.area := by
      unfold Box.area
      exact_mod_cast card_le_card sub
    have big : 3*(n : ℤ)*n ≤ a.area := by
      rw [cap_area (le_refl 0) h.pos] at le
      linarith
    have dev : (n : ℤ)*n ≤ |a.area-2*(n : ℤ)*n| :=
      le_trans (by linarith : (n : ℤ)*n ≤ a.area-2*(n : ℤ)*n) (le_abs_self _)
    have near := h.near
    have size : ((n*n : ℕ) : ℤ) = (n : ℤ)*n := by push_cast; rfl
    apply h.noBound
    apply Bound.large
    omega
  refine ⟨lo,hi,identify h.ha (cap_good lo.le hi) ?_⟩
  exact fun t ut ht => (cut t ut ht).trans (cap_has ut ht).symm

theorem Bad.two_caps (h : Bad n a b c) (cut : CapX n a u)
    (p : 0 < v) (q : v < (n : ℤ)) (sh : c.sig = (cap n v).sig)
    (ar : c.area = (cap n v).area) : False := by
  obtain ⟨lo,hi,eq⟩ := h.short_cap cut
  have ne : u ≠ v := by
    intro e
    rw [← e,← eq] at sh
    exact h.nca ((congruence _ _).mpr sh)
  let y := (2*(n : ℤ)-u).toNat
  let z := (2*(n : ℤ)-v).toNat
  have ey : (y : ℤ) = 2*n-u := by unfold y; omega
  have ez : (z : ℤ) = 2*n-v := by unfold z; omega
  have ha : a.area = (y : ℤ)*y - (n : ℤ)*n := by rw [eq,cap_area lo.le hi,ey]
  have hc : c.area = (z : ℤ)*z - (n : ℤ)*n := by rw [ar,cap_area p.le q,ez]
  by_cases e : y < z
  · exact caps_bound h e ha hc
  · exact caps_bound h.cycle.cycle.swap (by omega : z < y) hc ha

theorem Bad.second_x (h : Bad n a b c) (cut : CapX n a u) (sep : c.xh ≤ b.xl) : False := by
  obtain ⟨t,ut,ht⟩ := occupied h.hb.1
  have e := inside_hex h.hb.2 ht
  have ub : ¬u ≤ t.x := fun le => apart.mp h.ab t ut ((cut t ut e).mpr le) ht
  have first : b.xl < u := by unfold Box.has at ht; omega
  have side (s : Cell) (hs : Unit s) (he : (hex n).has s) : c.has s ↔ s.x < b.xl := by
    constructor
    · unfold Box.has; omega
    · intro low
      rcases h.cover _ hs he with left|middle|right
      · have := (cut _ hs he).mp left; omega
      · unfold Box.has at middle; omega
      · exact right
  have rotated : CapX n c.negate (-b.xl) := by
    intro s us es
    rw [motion_negate.action,side _ (motion_negate.unit _ us) (motion_negate.region _ _ es)]
    simp only [Cell.negate]
    omega
  obtain ⟨p,q,sh⟩ := (h.cycle.cycle.move motion_negate).short_cap rotated
  apply h.two_caps cut p q
  · rw [← sh,sig_negate]
  · rw [← sh,motion_negate.size c h.hc.1]

theorem Bad.second_y (h : Bad n a b c) (cut : CapX n a u) (sep : c.yh ≤ b.yl) : False := by
  obtain ⟨lo,hi,_⟩ := h.short_cap cut
  have cross : CrossCut n a b c u b.yl := by
    refine ⟨cut,?_,?_⟩
    · intro t ut ht
      constructor
      · intro hb
        have no : ¬u ≤ t.x := fun e => apart.mp h.ab _ ut ((cut _ ut ht).mpr e) hb
        unfold Box.has at hb
        omega
      · intro hp
        rcases h.cover _ ut ht with ha|hb|hc
        · have := (cut _ ut ht).mp ha; omega
        · exact hb
        · unfold Box.has at hc; omega
    · intro t ut ht
      constructor
      · intro hc
        have no : ¬u ≤ t.x := fun e => apart.mp h.ca _ ut hc ((cut _ ut ht).mpr e)
        unfold Box.has at hc
        omega
      · intro hp
        rcases h.cover _ ut ht with ha|hb|hc
        · have := (cut _ ut ht).mp ha; omega
        · unfold Box.has at hb; omega
        · exact hc
  by_cases inside : u+b.yl < (n : ℤ)
  · let y := (2*(n : ℤ)-u).toNat
    have eq : (y : ℤ) = 2*n-u := by unfold y; omega
    have := cross_bound lo hi inside eq h.toTiling cross
    exact h.noBound (Bound.tee y (by omega))
  · have rotated : CapX n b.spin b.yl := by
      intro s us es
      rw [motion_spin.action,cross.2.1 _ (motion_spin.unit _ us) (motion_spin.region _ _ es)]
      simp only [Cell.spin]
      simp only [Unit,hex,Box.has] at us es
      omega
    obtain ⟨p,q,sh⟩ := (h.cycle.move motion_spin).short_cap rotated
    apply h.swap.two_caps cut p q
    · rw [← sh,sig_spin]
    · rw [← sh,motion_spin.size b h.hb.1]

theorem Bad.no_cap (h : Bad n a b c) (cut : CapX n a u) : False := by
  have reflected : CapX n a.mirror u := by
    intro s us es
    rw [motion_mirror.action,cut _ (motion_mirror.unit _ us) (motion_mirror.region _ _ es)]
    rfl
  rcases separated h.hb.1 h.hc.1 h.bc with e|e|e|e|e|e
  · exact h.swap.second_x cut e
  · exact h.second_x cut e
  · exact h.swap.second_y cut e
  · exact h.second_y cut e
  · exact (h.swap.move motion_mirror).second_y reflected e
  · exact (h.move motion_mirror).second_y reflected e

#print axioms Bad.no_cap
end Hive

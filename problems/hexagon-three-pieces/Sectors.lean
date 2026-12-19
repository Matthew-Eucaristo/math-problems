import Chord

namespace Hive
open Finset

def Sector (n : ℤ) (a : Box) (u w : ℤ) :=
  ∀ t, Unit t → (hex n).has t → (a.has t ↔ u ≤ t.x ∧ t.z < w)

variable {n : ℕ} {a b c : Box} {u v w : ℤ}

def inner (n : ℤ) : Box := ⟨1,n,1-n,n-1,-n,-1⟩
def outer (n : ℤ) : Box := ⟨-1,n,-n,n,-n,1⟩

theorem inner_area (n : ℤ) (h : 2 ≤ n) :
    (inner n).area = 2*n*n - 4*n + 2 := by
  rw [area_formula _ (by simp only [Box.tight,inner]; omega)]
  simp only [Box.lower,Box.upper,Box.dx,Box.dy,Box.dz,inner]
  ring

theorem outer_area (n : ℤ) (h : 2 ≤ n) :
    (outer n).area = 2*n*n + 4*n := by
  rw [area_formula _ (by simp only [Box.tight,outer]; omega)]
  simp only [Box.lower,Box.upper,Box.dx,Box.dy,Box.dz,outer]
  ring

theorem Bad.sector (h : Bad n a b c) (s : Sector n a u w) :
    ¬(0 < u ∧ w < 0) ∧ ¬(u < 0 ∧ 0 < w) := by
  have hn : 2 ≤ (n : ℤ) := by have := h.hn; omega
  have hd := h.close
  have near := h.near
  rw [abs_eq_max_neg] at near
  constructor
  · intro pair
    have sub : a.cells ⊆ (inner n).cells := by
      intro t ht
      obtain ⟨ut,pt⟩ := mem_cells.mp ht
      have e := inside_hex h.ha.2 pt
      have z := (s t ut e).mp pt
      refine mem_cells.mpr ⟨ut,?_⟩
      simp only [Unit,Box.has,hex,inner] at ut e ⊢
      omega
    have le : a.area ≤ (inner n).area := by unfold Box.area; exact_mod_cast card_le_card sub
    rw [inner_area n hn] at le
    omega
  · intro pair
    have sub : (outer n).cells ⊆ a.cells := by
      intro t ht
      obtain ⟨ut,pt⟩ := mem_cells.mp ht
      have e := inside_hex (by simp only [Box.inside,outer]; omega :
        (outer n).inside (n : ℤ)) pt
      refine mem_cells.mpr ⟨ut,(s t ut e).mpr ?_⟩
      simp only [Box.has,outer] at pt
      omega
    have le : (outer n).area ≤ a.area := by unfold Box.area; exact_mod_cast card_le_card sub
    rw [outer_area n hn] at le
    omega

theorem Bad.no_fan (h : Bad n a b c) (total : u+v+w=0)
    (sa : Sector n a u w) (sb : Sector n b.spin v u) (sc : Sector n c.spin.spin w v) :
    False := by
  have A := h.sector sa
  have B := (h.cycle.move motion_spin).sector sb
  have C := ((h.cycle.cycle.move motion_spin).move motion_spin).sector sc
  have hu : u = 0 := by omega
  have hv : v = 0 := by omega
  have hw : w = 0 := by omega
  have eq : a = b.spin := by
    apply identify h.ha (motion_spin.good _ _ h.hb)
    intro t ut ht
    rw [sa _ ut ht,sb _ ut ht,hu,hv,hw]
  apply h.nab
  rw [congruence,eq,sig_spin]

#print axioms Bad.no_fan
end Hive

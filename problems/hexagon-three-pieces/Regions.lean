import Remainder

namespace Hive.Quad
open Finset

variable {n u v t w : ℤ} {a b c : Box}

theorem portion (ga : Good n a)
    (incl : ∀ p, Unit p → (hex n).has p → a.has p → b.has p) : a.area ≤ b.area := by
  have e : a.cells ⊆ b.cells := by
    intro p hp
    obtain ⟨i,j⟩ := mem_cells.mp hp
    exact mem_cells.mpr ⟨i,incl p i (inside_hex ga.2 j) j⟩
  unfold Box.area
  exact_mod_cast card_le_card e

theorem pieces (ga : Good n a) (gb : Good n b) (gc : Good n c)
    (part : ∀ p, Unit p → (hex n).has p →
      (a.has p ↔ b.has p ∨ c.has p) ∧ ¬(b.has p ∧ c.has p)) :
    a.area = b.area+c.area := by
  have e : a.cells = b.cells ∪ c.cells := by
    ext p
    simp only [mem_union,mem_cells]
    constructor
    · rintro ⟨i,j⟩
      rcases (part p i (inside_hex ga.2 j)).1.mp j with t|t
      · exact Or.inl ⟨i,t⟩
      · exact Or.inr ⟨i,t⟩
    · rintro (⟨i,j⟩|⟨i,j⟩)
      · exact ⟨i,(part p i (inside_hex gb.2 j)).1.mpr (.inl j)⟩
      · exact ⟨i,(part p i (inside_hex gc.2 j)).1.mpr (.inr j)⟩
  have d : Disjoint b.cells c.cells := apart.mpr fun p i j t =>
    (part p i (inside_hex gb.2 j)).2 ⟨j,t⟩
  unfold Box.area
  rw [e,card_union_of_disjoint d,Nat.cast_add]

theorem slab (h : Profile n u) (g : Good n a) (pv : mark n v) (pt : mark n t) (lo : t < u)
    (mem : ∀ p, Unit p → (hex n).has p → (a.has p ↔ p.x < u ∧ t ≤ p.x ∧ p.z < v)) :
    a.area = phi n t (-v) - phi n u (-v) := by
  have e := pieces (angle_good (by have := h.five; omega) pt (mark_neg pv)) g
    (angle_good (by have := h.five; omega) h.central (mark_neg pv)) (by
      intro p i j
      rw [angle_has _ _ _ _ i j,angle_has _ _ _ _ i j,mem p i j,neg_neg]
      omega)
  rw [angle_area (by have := h.five; omega) pt (mark_neg pv),
      angle_area (by have := h.five; omega) h.central (mark_neg pv)] at e
  omega

def corner (n v t : ℤ) : Box := ⟨-n,-v-t,v,n,t,n⟩

theorem corner_good (l : -n < v+t) (r : v ≤ 0) (s : t ≤ 0) :
    Good n (corner n v t) := by
  simp only [Good,Box.tight,Box.inside,corner]
  omega

theorem corner_has (v t : ℤ) {p : Cell} (i : Unit p) (j : (hex n).has p) :
    (corner n v t).has p ↔ v ≤ p.y ∧ t ≤ p.z := by
  simp only [Unit,hex,Box.has,corner] at *
  omega

theorem corner_area (l : -n < v+t) (r : v ≤ 0) (s : t ≤ 0) :
    (corner n v t).area = n*n - 2*n*v - 2*(n-v)*t := by
  rw [area_formula _ (corner_good l r s).1]
  simp only [corner,Box.lower,Box.upper,Box.dx,Box.dy,Box.dz]
  ring

def wedge (n v t : ℤ) := (angle n v (-t)).spin.spin

theorem wedge_good (hn : 2 ≤ n) (l : mark n v) (r : mark n t) : Good n (wedge n v t) :=
  motion_spin.good _ _ (motion_spin.good _ _ (angle_good hn l (mark_neg r)))

theorem wedge_has (v t : ℤ) {p : Cell} (i : Unit p) (j : (hex n).has p) :
    (wedge n v t).has p ↔ v ≤ p.y ∧ p.x < t := by
  simp only [wedge,angle,Box.spin,Box.has,Unit,hex] at *
  omega

theorem wedge_area (hn : 2 ≤ n) (l : mark n v) (r : mark n t) :
    (wedge n v t).area = phi n v (-t) := by
  have g := angle_good hn l (mark_neg r)
  rw [wedge,motion_spin.size _ (tight_spin _ g.1),motion_spin.size _ g.1,angle_area hn l (mark_neg r)]

theorem wedge_size (h : Profile n u) (g : Good n a) (l : mark n v) (r : mark n t)
    (mem : ∀ p, Unit p → (hex n).has p → (a.has p ↔ v ≤ p.y ∧ p.x < t)) :
    a.area = phi n v (-t) := by
  have hn : 2 ≤ n := by have := h.five; omega
  have e := identify g (wedge_good hn l r)
    (fun p i j => (mem p i j).trans (wedge_has v t i j).symm)
  rw [e,wedge_area hn l r]

theorem Profile.notHigh (h : Profile n u) (g : Fits n u a) (l : mark n v)
    (mem : ∀ p, Unit p → (hex n).has p → (a.has p ↔ v ≤ p.y ∧ p.x < u)) : False :=
  high h g.area l (wedge_size h g.good l h.central mem)

theorem zeroMark (hn : 2 ≤ n) : mark n 0 := by unfold mark mid; omega

theorem Profile.notCap (h : Profile n u) (g : Fits n u a) (m : mark n v)
    (mem : ∀ p, Unit p → (hex n).has p → (a.has p ↔ p.x < v)) : False := by
  have hn := h.five
  have hu := h.hi
  have r := h.lo
  obtain ⟨i,j⟩ := g.area.narrow
  have small : v < 0 := by
    by_contra! bad
    have t := cap_good (le_refl 0) (show 0 < n by omega)
    have s := portion (b := a) (motion_negate.good _ _ t) (by
      intro p w z
      rw [cap_neg_has w z,mem p w z]
      omega)
    rw [motion_negate.size _ t.1,cap_area (le_refl 0) (show 0 < n by omega)] at s
    nlinarith
  have vl : -v < n := by unfold mark mid at m; omega
  have vg := cap_good (show 0 ≤ -v by omega) vl
  have eq := identify g.good (motion_negate.good _ _ vg) (fun p i j => by
    rw [mem p i j,cap_neg_has i j,neg_neg])
  have ar := congrArg Box.area eq
  rw [motion_negate.size _ vg.1,cap_area (by omega) vl] at ar
  have c := h.residual
  have t : -3 ≤ discr n u ∧ discr n u ≤ 3 := by omega
  unfold discr at t
  have same : -v = u := by
    rcases lt_trichotomy (-v) u with l|l|l
    · linarith [mul_nonneg (show 0 ≤ u+v-1 by omega) (show 0 ≤ 4*n-u+v by omega)]
    · exact l
    · linarith [mul_nonneg (show 0 ≤ -v-u-1 by omega) (show 0 ≤ 4*n-u+v by omega)]
  apply g.diff
  rw [eq,sig_negate,same]

end Hive.Quad

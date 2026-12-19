import Geometry
import Defect

namespace Hive
open Finset

def spread (x y z : ℤ) := max x (max y z) - min x (min y z)
def defect (a b c : Box) := spread a.area b.area c.area

structure Tiling (n : ℤ) (a b c : Box) : Prop where
  ha : Good n a
  hb : Good n b
  hc : Good n c
  ab : Disjoint a.cells b.cells
  bc : Disjoint b.cells c.cells
  ca : Disjoint c.cells a.cells
  cover : ∀ p, Unit p → (hex n).has p → a.has p ∨ b.has p ∨ c.has p

structure Admissible (n : ℤ) (a b c : Box) : Prop extends Tiling n a b c where
  nab : ¬ Congruent a b
  nbc : ¬ Congruent b c
  nca : ¬ Congruent c a

structure Bad (n : ℕ) (a b c : Box) : Prop extends Admissible n a b c where
  hn : 2 ≤ n
  small : defect a b c < (Hexagon.formula n : ℤ)

variable {n : ℤ} {a b c : Box}

theorem apart {a b : Box} :
    Disjoint a.cells b.cells ↔ ∀ p, Unit p → a.has p → b.has p → False := by
  simp only [disjoint_left,mem_cells]
  constructor
  · exact fun h p hp ha hb => h ⟨hp,ha⟩ ⟨hp,hb⟩
  · exact fun h p ha hb => h p ha.1 ha.2 hb.2

theorem Tiling.total (h : Tiling n a b c) (hn : 0 < n) :
    a.area+b.area+c.area = 6*n*n := by
  have big : a.cells ∪ b.cells ∪ c.cells = (hex n).cells := by
    ext p
    simp only [mem_union,mem_cells]
    constructor
    · rintro ((⟨u,hp⟩|⟨u,hp⟩)|⟨u,hp⟩)
      · exact ⟨u,inside_hex h.ha.2 hp⟩
      · exact ⟨u,inside_hex h.hb.2 hp⟩
      · exact ⟨u,inside_hex h.hc.2 hp⟩
    · rintro ⟨u,hp⟩
      rcases h.cover p u hp with ha|hb|hc <;> tauto
  have sum := congrArg (fun s : Finset Cell => (s.card : ℤ)) big
  have d := disjoint_union_left.mpr ⟨h.ca.symm,h.bc⟩
  rw [← hex_area n hn]
  unfold Box.area
  simpa only [card_union_of_disjoint d,card_union_of_disjoint h.ab,Nat.cast_add] using sum

def Cell.spin (p : Cell) : Cell := ⟨p.y,p.z,p.x⟩
def Cell.mirror (p : Cell) : Cell := ⟨p.x,p.z,p.y⟩
def Cell.negate (p : Cell) : Cell := ⟨-1-p.x,-1-p.y,-1-p.z⟩

structure Motion (f : Box → Box) (g : Cell → Cell) : Prop where
  good : ∀ n a, Good n a → Good n (f a)
  unit : ∀ p, Unit p → Unit (g p)
  region : ∀ n p, (hex n).has p → (hex n).has (g p)
  action : ∀ a p, (f a).has p ↔ a.has (g p)
  size : ∀ a, a.tight → (f a).area = a.area
  shape : ∀ a, (f a).sig = a.sig

theorem tight_spin (a : Box) (ha : a.tight) : a.spin.tight := by
  simp only [Box.tight,Box.spin] at *
  omega

theorem motion_spin : Motion Box.spin (fun p => p.spin.spin) where
  good n a ha := ⟨tight_spin _ ha.1,by
    have := ha.2
    simp only [Box.inside,Box.spin] at this ⊢
    omega⟩
  unit p hp := by simp only [Unit,Cell.spin] at *; omega
  region n p hp := by simp only [hex,Box.has,Cell.spin] at *; omega
  action a p := by simp only [Box.has,Box.spin,Cell.spin]; omega
  size a h := by
    rw [area_formula _ (tight_spin _ h),area_formula _ h]
    simp only [Box.lower,Box.upper,Box.dx,Box.dy,Box.dz,Box.spin]
    ring
  shape := sig_spin

theorem tight_mirror (a : Box) (ha : a.tight) : a.mirror.tight := by
  simp only [Box.tight,Box.mirror] at *
  omega

theorem motion_mirror : Motion Box.mirror Cell.mirror where
  good n a ha := ⟨tight_mirror _ ha.1,by
    have := ha.2
    simp only [Box.inside,Box.mirror] at this ⊢
    omega⟩
  unit p hp := by simp only [Unit,Cell.mirror] at *; omega
  region n p hp := by simp only [hex,Box.has,Cell.mirror] at *; omega
  action a p := by simp only [Box.has,Box.mirror,Cell.mirror]; omega
  size a h := by
    rw [area_formula _ (tight_mirror _ h),area_formula _ h]
    simp only [Box.lower,Box.upper,Box.dx,Box.dy,Box.dz,Box.mirror]
    ring
  shape := sig_mirror

theorem tight_negate (a : Box) (ha : a.tight) : a.negate.tight := by
  simp only [Box.tight,Box.negate] at *
  omega

theorem motion_negate : Motion Box.negate Cell.negate where
  good n a ha := ⟨tight_negate _ ha.1,by
    have := ha.2
    simp only [Box.inside,Box.negate] at this ⊢
    omega⟩
  unit p hp := by simp only [Unit,Cell.negate] at *; omega
  region n p hp := by simp only [hex,Box.has,Cell.negate] at *; omega
  action a p := by simp only [Box.has,Box.negate,Cell.negate]; omega
  size a h := by
    rw [area_formula _ (tight_negate _ h),area_formula _ h]
    simp only [Box.lower,Box.upper,Box.dx,Box.dy,Box.dz,Box.negate]
    ring
  shape := sig_negate

theorem move_disjoint {f : Box → Box} {g : Cell → Cell} (m : Motion f g)
    (h : Disjoint a.cells b.cells) : Disjoint (f a).cells (f b).cells := by
  rw [apart] at *
  exact fun p u ha hb => h _ (m.unit p u) ((m.action a p).mp ha) ((m.action b p).mp hb)

theorem move_ne {f : Box → Box} {g : Cell → Cell} (m : Motion f g)
    (h : ¬Congruent a b) : ¬Congruent (f a) (f b) := by
  simpa only [congruence,m.shape] using h

theorem inverse_ne (h : ¬Congruent a b) : ¬Congruent b a := by
  simp only [congruence] at *
  exact Ne.symm h

variable {N : ℕ}

theorem Bad.move (h : Bad N a b c) {f : Box → Box} {g : Cell → Cell} (m : Motion f g) :
    Bad N (f a) (f b) (f c) where
  ha := m.good _ _ h.ha
  hb := m.good _ _ h.hb
  hc := m.good _ _ h.hc
  ab := move_disjoint m h.ab
  bc := move_disjoint m h.bc
  ca := move_disjoint m h.ca
  cover p u e := by
    simp only [m.action]
    exact h.cover _ (m.unit p u) (m.region _ p e)
  nab := move_ne m h.nab
  nbc := move_ne m h.nbc
  nca := move_ne m h.nca
  hn := h.hn
  small := by
    unfold defect
    rw [m.size a h.ha.1,m.size b h.hb.1,m.size c h.hc.1]
    exact h.small

theorem Bad.cycle (h : Bad N a b c) : Bad N b c a where
  ha := h.hb
  hb := h.hc
  hc := h.ha
  ab := h.bc
  bc := h.ca
  ca := h.ab
  cover p u e := by have := h.cover p u e; tauto
  nab := h.nbc
  nbc := h.nca
  nca := h.nab
  hn := h.hn
  small := by
    have := h.small
    unfold defect spread at *
    omega

theorem Bad.swap (h : Bad N a b c) : Bad N a c b where
  ha := h.ha
  hb := h.hc
  hc := h.hb
  ab := h.ca.symm
  bc := h.bc.symm
  ca := h.ab.symm
  cover p u e := by have := h.cover p u e; tauto
  nab := inverse_ne h.nca
  nbc := inverse_ne h.nbc
  nca := inverse_ne h.nab
  hn := h.hn
  small := by
    have := h.small
    unfold defect spread at *
    omega

theorem Bad.pos (h : Bad N a b c) : 0 < (N : ℤ) := by have := h.hn; omega
theorem Bad.sum (h : Bad N a b c) : a.area+b.area+c.area = 6*(N : ℤ)*N :=
  h.toTiling.total h.pos

theorem Bad.noBound (h : Bad N a b c) (bound : Hexagon.Bound N (defect a b c).toNat) :
    False := by
  have := (Hexagon.all_sizes N h.hn).2 _ bound
  have := h.small
  have nn : 0 ≤ defect a b c := by unfold defect spread; omega
  omega

theorem upper (N : ℕ) (hn : 2 ≤ N) : Hexagon.formula N < 4*N := by
  by_cases hn4 : N < 4
  · have e : N = 2 ∨ N = 3 := by omega
    rcases e with rfl|rfl <;> decide +kernel
  let x := Nat.sqrt (3*N*N)
  obtain ⟨hl,hh,hx,hx'⟩ := Hexagon.brackets N (by omega)
  change x*x < _ at hl
  change _ < (x+1)*(x+1) at hh
  change 3*N ≤ 2*x at hx
  change x+1 < 2*N at hx'
  have e : (x+1)*(x+1) = x*x+2*x+1 := by ring
  have eq : Hexagon.err N x + Hexagon.err N (x+1) = 2*x+1 := by
    unfold Hexagon.err
    omega
  have ub := Hexagon.two_neighbor_bound N x _ _ hx eq (by omega)
  unfold Hexagon.formula
  rw [if_neg hn4]
  exact lt_of_le_of_lt ub (by omega)

theorem Bad.close (h : Bad N a b c) : defect a b c < 4*(N : ℤ) := by
  have := upper N h.hn
  have := h.small
  omega

theorem Bad.near (h : Bad N a b c) :
    3*|a.area - 2*(N : ℤ)*N| ≤ 2*defect a b c := by
  have hs := h.sum
  have eq : 6*(N : ℤ)*N = 3*(2*(N : ℤ)*N) := by ring
  rw [eq] at hs
  rw [abs_eq_max_neg]
  unfold defect spread
  omega

end Hive

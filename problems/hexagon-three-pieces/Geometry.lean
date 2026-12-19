import Cells

namespace Hive
open Finset

theorem fill_ranges (xl xh yl yh zl zh : ℤ) (x : xl < xh) (y : yl < yh) (z : zl < zh)
    (lo : xl + yl + zl < 0) (hi : 0 < xh + yh + zh) :
    ∃ p : Cell, Unit p ∧ xl ≤ p.x ∧ p.x < xh ∧ yl ≤ p.y ∧ p.y < yh ∧ zl ≤ p.z ∧ p.z < zh := by
  let s := max (-2) (xl+yl+zl)
  let a := max xl (s+2-yh-zh)
  let b := max yl (s+1-a-zh)
  refine ⟨⟨a,b,s-a-b⟩,?_⟩
  simp only [Unit]
  unfold b a s
  omega

theorem occupied {a : Box} (h : a.tight) : ∃ p : Cell, Unit p ∧ a.has p := by
  unfold Box.tight at h
  exact fill_ranges a.xl a.xh a.yl a.yh a.zl a.zh (by omega) (by omega) (by omega)
    (by omega) (by omega)

def Box.contained (b a : Box) :=
  a.xl ≤ b.xl ∧ b.xh ≤ a.xh ∧ a.yl ≤ b.yl ∧ b.yh ≤ a.yh ∧ a.zl ≤ b.zl ∧ b.zh ≤ a.zh

theorem contained_of_subset {a b : Box} (h : b.tight)
    (sub : ∀ p, Unit p → b.has p → a.has p) : b.contained a := by
  unfold Box.tight at h
  have inside (xl xh yl yh zl zh : ℤ)
      (x : b.xl ≤ xl ∧ xl < xh ∧ xh ≤ b.xh)
      (y : b.yl ≤ yl ∧ yl < yh ∧ yh ≤ b.yh)
      (z : b.zl ≤ zl ∧ zl < zh ∧ zh ≤ b.zh)
      (l : xl+yl+zl < 0) (r : 0 < xh+yh+zh) :
      a.xl < xh ∧ xl < a.xh ∧ a.yl < yh ∧ yl < a.yh ∧ a.zl < zh ∧ zl < a.zh := by
    obtain ⟨p,hp,hp'⟩ := fill_ranges xl xh yl yh zl zh x.2.1 y.2.1 z.2.1 l r
    have := sub p hp (by unfold Box.has; omega)
    unfold Box.has at this
    omega
  have xl := inside b.xl (b.xl+1) b.yl b.yh b.zl b.zh
    (by omega) (by omega) (by omega) (by omega) (by omega)
  have xh := inside (b.xh-1) b.xh b.yl b.yh b.zl b.zh
    (by omega) (by omega) (by omega) (by omega) (by omega)
  have yl := inside b.xl b.xh b.yl (b.yl+1) b.zl b.zh
    (by omega) (by omega) (by omega) (by omega) (by omega)
  have yh := inside b.xl b.xh (b.yh-1) b.yh b.zl b.zh
    (by omega) (by omega) (by omega) (by omega) (by omega)
  have zl := inside b.xl b.xh b.yl b.yh b.zl (b.zl+1)
    (by omega) (by omega) (by omega) (by omega) (by omega)
  have zh := inside b.xl b.xh b.yl b.yh (b.zh-1) b.zh
    (by omega) (by omega) (by omega) (by omega) (by omega)
  unfold Box.contained
  omega

theorem box_unique {a b : Box} (ha : a.tight) (hb : b.tight)
    (eq : ∀ p, Unit p → (a.has p ↔ b.has p)) : a = b := by
  have sub := contained_of_subset ha fun p u => (eq p u).mp
  have rev := contained_of_subset hb fun p u => (eq p u).mpr
  unfold Box.contained at sub rev
  ext <;> omega

theorem inside_hex {n : ℤ} {a : Box} {p : Cell} (h : a.inside n) (p' : a.has p) :
    (hex n).has p := by
  unfold Box.inside at h
  unfold Box.has at p' ⊢
  simp only [hex]
  omega

theorem identify {n : ℤ} {a b : Box} (ha : Good n a) (hb : Good n b)
    (h : ∀ p, Unit p → (hex n).has p → (a.has p ↔ b.has p)) : a = b :=
  box_unique ha.1 hb.1 fun p u =>
    ⟨fun e => (h p u (inside_hex ha.2 e)).mp e,fun e => (h p u (inside_hex hb.2 e)).mpr e⟩

theorem separated {a b : Box} (ha : a.tight) (hb : b.tight) (h : Disjoint a.cells b.cells) :
    a.xh ≤ b.xl ∨ b.xh ≤ a.xl ∨ a.yh ≤ b.yl ∨ b.yh ≤ a.yl ∨ a.zh ≤ b.zl ∨ b.zh ≤ a.zl := by
  by_contra! overlap
  unfold Box.tight at ha hb
  obtain ⟨p,hp,hp'⟩ := fill_ranges (max a.xl b.xl) (min a.xh b.xh)
    (max a.yl b.yl) (min a.yh b.yh) (max a.zl b.zl) (min a.zh b.zh)
    (by omega) (by omega) (by omega) (by omega) (by omega)
  exact disjoint_left.mp h (mem_cells.mpr ⟨hp,by unfold Box.has; omega⟩)
    (mem_cells.mpr ⟨hp,by unfold Box.has; omega⟩)

def Box.spin (a : Box) : Box := ⟨a.yl,a.yh,a.zl,a.zh,a.xl,a.xh⟩
def Box.mirror (a : Box) : Box := ⟨a.xl,a.xh,a.zl,a.zh,a.yl,a.yh⟩
def Box.negate (a : Box) : Box := ⟨-a.xh,-a.xl,-a.yh,-a.yl,-a.zh,-a.zl⟩

def Box.shift (a : Box) (x y : ℤ) : Box :=
  ⟨a.xl+x,a.xh+x,a.yl+y,a.yh+y,a.zl-x-y,a.zh-x-y⟩

def Box.permutations (a : Box) :=
  [a,a.spin,a.spin.spin,a.mirror,a.spin.mirror,a.spin.spin.mirror]

def Congruent (a b : Box) :=
  ∃ c ∈ a.permutations, ∃ x y : ℤ, c.shift x y = b ∨ c.negate.shift x y = b

def Box.short (a : Box) := min a.dx (min a.dy a.dz)
def Box.long (a : Box) := max a.dx (max a.dy a.dz)
def Box.sig (a : Box) := (a.short,a.long,a.lower+a.upper,min a.lower a.upper)

theorem sig_spin (a : Box) : a.spin.sig = a.sig := by
  simp only [Box.sig,Box.short,Box.long,Box.dx,Box.dy,Box.dz,Box.lower,Box.upper,
    Box.spin,Prod.mk.injEq]
  omega

theorem sig_mirror (a : Box) : a.mirror.sig = a.sig := by
  simp only [Box.sig,Box.short,Box.long,Box.dx,Box.dy,Box.dz,Box.lower,Box.upper,
    Box.mirror,Prod.mk.injEq]
  omega

theorem sig_negate (a : Box) : a.negate.sig = a.sig := by
  simp only [Box.sig,Box.short,Box.long,Box.dx,Box.dy,Box.dz,Box.lower,Box.upper,
    Box.negate,Prod.mk.injEq]
  omega

theorem sig_shift (a : Box) (x y : ℤ) : (a.shift x y).sig = a.sig := by
  simp only [Box.sig,Box.short,Box.long,Box.dx,Box.dy,Box.dz,Box.lower,Box.upper,
    Box.shift,Prod.mk.injEq]
  omega

theorem sig_permute {a c : Box} (h : c ∈ a.permutations) : c.sig = a.sig := by
  simp [Box.permutations] at h
  rcases h with rfl|rfl|rfl|rfl|rfl|rfl <;> simp only [sig_mirror,sig_spin]

set_option maxHeartbeats 1200000 in
theorem directions (x y z r s t : ℤ)
    (l : min x (min y z) = min r (min s t))
    (h : max x (max y z) = max r (max s t)) (sum : x+y+z=r+s+t) :
    (x=r ∧ y=s ∧ z=t) ∨ (y=r ∧ z=s ∧ x=t) ∨ (z=r ∧ x=s ∧ y=t) ∨
    (x=r ∧ z=s ∧ y=t) ∨ (y=r ∧ x=s ∧ z=t) ∨ (z=r ∧ y=s ∧ x=t) := by
  let a := min x (min y z)
  let c := max x (max y z)
  let b := x+y+z-a-c
  have ord (i j k : ℤ) (ha : a = min i (min j k)) (hc : c = max i (max j k))
      (hb : b = i+j+k-a-c) :
      (i=a ∧ j=b ∧ k=c) ∨ (i=a ∧ j=c ∧ k=b) ∨ (i=b ∧ j=a ∧ k=c) ∨
      (i=b ∧ j=c ∧ k=a) ∨ (i=c ∧ j=a ∧ k=b) ∨ (i=c ∧ j=b ∧ k=a) := by
    rcases le_total i j with ij|ji
    · rcases le_total j k with jk|kj
      · exact .inl (by omega)
      rcases le_total i k with ik|ki
      · exact .inr (.inl (by omega))
      · exact .inr (.inr (.inr (.inl (by omega))))
    · rcases le_total i k with ik|ki
      · exact .inr (.inr (.inl (by omega)))
      rcases le_total j k with jk|kj
      · exact .inr (.inr (.inr (.inr (.inl (by omega)))))
      · exact .inr (.inr (.inr (.inr (.inr (by omega)))))
  have one := ord x y z rfl rfl rfl
  have two := ord r s t l h (by unfold b; rw [sum])
  clear l h sum
  rcases one with w|w|w|w|w|w <;> rcases two with u|u|u|u|u|u <;>
    obtain ⟨w₁,w₂,w₃⟩ := w <;> obtain ⟨u₁,u₂,u₃⟩ := u <;>
    simp [w₁,w₂,w₃,u₁,u₂,u₃]

theorem match_axes (a b : Box) (h : a.sig = b.sig) :
    ∃ c ∈ a.permutations, c.dx = b.dx ∧ c.dy = b.dy ∧ c.dz = b.dz := by
  simp only [Box.sig,Prod.mk.injEq] at h
  have sum : a.dx+a.dy+a.dz = b.dx+b.dy+b.dz := by
    simp only [Box.dx,Box.dy,Box.dz,Box.lower,Box.upper] at *
    omega
  rcases directions a.dx a.dy a.dz b.dx b.dy b.dz h.1 h.2.1 sum with e|e|e|e|e|e
  · exact ⟨a,by simp [Box.permutations],e⟩
  · exact ⟨a.spin,by simp [Box.permutations],e⟩
  · exact ⟨a.spin.spin,by simp [Box.permutations],e⟩
  · exact ⟨a.mirror,by simp [Box.permutations],e⟩
  · exact ⟨a.spin.mirror,by simp [Box.permutations],e⟩
  · exact ⟨a.spin.spin.mirror,by simp [Box.permutations],e⟩

theorem congruence (a b : Box) : Congruent a b ↔ a.sig = b.sig := by
  constructor
  · rintro ⟨c,hc,x,y,rfl|rfl⟩ <;> simp only [sig_shift,sig_negate,sig_permute hc]
  · intro h
    obtain ⟨c,hc,hx,hy,hz⟩ := match_axes a b h
    have h' := (sig_permute hc).trans h
    simp only [Box.sig,Prod.mk.injEq] at h'
    have choice : c.lower = b.lower ∨ c.upper = b.lower := by omega
    simp only [Box.dx,Box.dy,Box.dz,Box.lower,Box.upper] at hx hy hz choice
    rcases choice with e | e
    · refine ⟨c,hc,b.xl-c.xl,b.yl-c.yl,.inl ?_⟩
      ext <;> simp only [Box.shift] <;> omega
    · refine ⟨c,hc,b.xl+c.xh,b.yl+c.yh,.inr ?_⟩
      ext <;> simp only [Box.shift,Box.negate] <;> omega

#print axioms separated
#print axioms congruence
end Hive

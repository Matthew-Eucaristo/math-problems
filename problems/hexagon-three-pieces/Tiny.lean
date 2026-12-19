import Exhaust

namespace Hive.Quad
open Finset

abbrev classes (v : ℤ) (s : ℤ × ℤ × ℤ × ℤ) :=
  (v = 1 → s = (1,1,3,1)) ∧
  (v = 5 → s = (1,3,7,3)) ∧
  (v = 6 → s = (1,4,8,4) ∨ s = (2,2,6,3))

set_option maxHeartbeats 3000000 in
theorem tiny_table : ∀ x y z : Fin 5, ∀ l : Fin 7,
    let a : ℤ := x.val
    let b : ℤ := y.val
    let c : ℤ := z.val
    let k : ℤ := l.val
    0 < a → 0 < b → 0 < c → a ≤ k → b ≤ k → c ≤ k → 2*k ≤ a+b+c →
    classes (2*k*(a+b+c-k)-a^2-b^2-c^2) (min a (min b c),max a (max b c),a+b+c,k) := by
  unfold classes
  decide +kernel

variable {a b c : Box} {s : Finset Box} {n : ℤ}

theorem tiny (g : Good n a) (hn : n ≤ 2) : classes a.area a.sig := by
  have i := g.1
  have j := g.2
  have x : 0 < a.dx ∧ a.dx ≤ 4 := by unfold Box.tight at i; unfold Box.inside at j; unfold Box.dx; omega
  have y : 0 < a.dy ∧ a.dy ≤ 4 := by unfold Box.tight at i; unfold Box.inside at j; unfold Box.dy; omega
  have z : 0 < a.dz ∧ a.dz ≤ 4 := by unfold Box.tight at i; unfold Box.inside at j; unfold Box.dz; omega
  let l := min a.lower a.upper
  have e : a.dx+a.dy+a.dz = a.lower+a.upper := by
    unfold Box.dx Box.dy Box.dz Box.lower Box.upper
    ring
  have m : a.dx ≤ l ∧ a.dy ≤ l ∧ a.dz ≤ l ∧ 2*l ≤ a.dx+a.dy+a.dz := by
    simp only [Box.tight,l,Box.dx,Box.dy,Box.dz,Box.lower,Box.upper] at i ⊢
    omega
  have t := tiny_table ⟨a.dx.toNat,by omega⟩ ⟨a.dy.toNat,by omega⟩
    ⟨a.dz.toNat,by omega⟩ ⟨l.toNat,by omega⟩
  dsimp only at t
  rw [Int.toNat_of_nonneg x.1.le,Int.toNat_of_nonneg y.1.le,Int.toNat_of_nonneg z.1.le,
    Int.toNat_of_nonneg (show 0 ≤ l by omega)] at t
  have v := t x.1 y.1 z.1 m.1 m.2.1 m.2.2.1 m.2.2.2
  have mul : 2*l*(a.lower+a.upper-l) = 2*a.lower*a.upper := by
    unfold l
    rcases le_total a.lower a.upper with p|p
    · rw [min_eq_left p]; ring
    · rw [min_eq_right p]; ring
  rw [e,mul,← area_formula _ g.1] at v
  exact v

theorem positive (g : Good n a) : 0 < a.area := by
  obtain ⟨p,u,h⟩ := occupied g.1
  have l : 0 < a.cells.card := card_pos.mpr ⟨p,mem_cells.mpr ⟨u,h⟩⟩
  unfold Box.area
  omega

theorem side_one (h : Layout 1 s) : False := by
  obtain ⟨a,b,c,d,i,j,k,l,m,t,eq⟩ := card_eq_four.mp h.count
  have v := h.total (by decide) i j k l m t eq
  have pair (a b : Box) (ha : a ∈ s) (hb : b ∈ s) (ne : a ≠ b) :
      a.area ≠ 1 ∨ b.area ≠ 1 := by
    by_contra! bad
    exact h.shape _ ha _ hb ne (((tiny (h.good _ ha) (by decide)).1 bad.1).trans
      ((tiny (h.good _ hb) (by decide)).1 bad.2).symm)
  have ma : a ∈ s := by simp [eq]
  have pa := positive (h.good _ ma)
  have mb : b ∈ s := by simp [eq]
  have pb := positive (h.good _ mb)
  have mc : c ∈ s := by simp [eq]
  have pc := positive (h.good _ mc)
  have md : d ∈ s := by simp [eq]
  have pd := positive (h.good _ md)
  have ab := pair _ _ ma mb i
  have ac := pair _ _ ma mc j
  have ad := pair _ _ ma md k
  have bc := pair _ _ mb mc l
  have bd := pair _ _ mb md m
  have cd := pair _ _ mc md t
  omega

theorem wide_two (g : Good 2 a) (big : 5 < a.area) : Wide 2 a := by
  have pair (b : Box) (f : Good 2 b) (e : b.area = a.area) :
      b.xl ≤ mid 2 ∧ -mid 2 ≤ b.xh := by
    have l := lower f (by omega)
    have t := lower (motion_negate.good _ _ f) (by rw [motion_negate.size _ f.1]; omega)
    simp only [Box.negate] at t
    exact ⟨l,by omega⟩
  have p := motion_spin.good _ _ g
  have e := motion_spin.size _ g.1
  exact ⟨(pair a g rfl).1,(pair a g rfl).2,(pair a.spin p e).1,(pair a.spin p e).2,
    pair a.spin.spin (motion_spin.good _ _ p) ((motion_spin.size _ p.1).trans e)⟩

end Hive.Quad

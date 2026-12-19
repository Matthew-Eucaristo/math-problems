import Tiny

namespace Hive.Quad
open Finset

variable {s : Finset Box} {a b : Box}

theorem Layout.has_hex (h : Layout 2 s) (r : Range s 2) :
    ∃ a ∈ s, a.sig = (2,2,6,3) := by
  by_contra! bad
  obtain ⟨a,b,c,d,i,j,k,l,m,t,eq⟩ := card_eq_four.mp h.count
  have v := h.total (by decide) i j k l m t eq
  have sizes (b : Box) (hb : b ∈ s) : 5 ≤ b.area ∧ b.area ≤ 7 := by
    have := h.estimate (by decide) r hb
    rw [abs_le] at this
    omega
  have pair (a b : Box) (ha : a ∈ s) (hb : b ∈ s) (ne : a ≠ b) :
      ¬(a.area = 5 ∧ b.area = 5) ∧ ¬(a.area = 6 ∧ b.area = 6) := by
    have ta := tiny (h.good _ ha) (by decide)
    have tb := tiny (h.good _ hb) (by decide)
    have f := h.shape _ ha _ hb ne
    exact ⟨fun z => f ((ta.2.1 z.1).trans (tb.2.1 z.2).symm),
      fun z => f (((ta.2.2 z.1).resolve_right (bad a ha)).trans
        ((tb.2.2 z.2).resolve_right (bad b hb)).symm)⟩
  have ma : a ∈ s := by simp [eq]
  have pa := sizes _ ma
  have mb : b ∈ s := by simp [eq]
  have pb := sizes _ mb
  have mc : c ∈ s := by simp [eq]
  have pc := sizes _ mc
  have md : d ∈ s := by simp [eq]
  have pd := sizes _ md
  have ab := pair _ _ ma mb i
  have ac := pair _ _ ma mc j
  have ad := pair _ _ ma md k
  have bc := pair _ _ mb mc l
  have bd := pair _ _ mb md m
  have cd := pair _ _ mc md t
  omega

theorem Layout.ends (h : Layout 2 s) (r : Range s 2) (ma : a ∈ s)
    (p q : Cell) (up : Unit p ∧ (hex 2).has p ∧ ¬a.has p)
    (uq : Unit q ∧ (hex 2).has q ∧ ¬a.has q)
    (e : ∀ b : Box, b.has p ∨ b.has q →
      (a.xh ≤ b.xl ∨ b.xh ≤ a.xl ∨ a.yh ≤ b.yl ∨ b.yh ≤ a.yl ∨ a.zh ≤ b.zl ∨ b.zh ≤ a.zl) →
        ¬Wide 2 b ∧ ¬(b.has p ∧ b.has q)) : False := by
  obtain ⟨b,mb,l⟩ := h.cover p up.1 up.2.1
  obtain ⟨c,mc,t⟩ := h.cover q uq.1 uq.2.1
  have bound (d : Box) (md : d ∈ s) (own : d.has p ∨ d.has q) :
      d.sig = (1,3,7,3) ∧ ¬(d.has p ∧ d.has q) := by
    have ne : a ≠ d := by
      rintro rfl
      exact own.elim up.2.2 uq.2.2
    have g := h.good _ md
    have sep := separated (h.good _ ma).1 g.1 (h.disj _ ma _ md ne)
    have v := e d own sep
    have notBig : ¬5 < d.area := fun big => v.1 (wide_two g big)
    have est := h.estimate (by decide) r md
    rw [abs_le] at est
    exact ⟨(tiny g (by decide)).2.1 (by omega),v.2⟩
  obtain ⟨sb,nb⟩ := bound b mb (Or.inl l)
  have sc := (bound c mc (Or.inr t)).1
  have bc : b ≠ c := by rintro rfl; exact nb ⟨l,t⟩
  exact h.shape _ mb _ mc bc (sb.trans sc.symm)

theorem side_two (h : Layout 2 s) (r : Range s 2) : False := by
  obtain ⟨a,ma,sig⟩ := h.has_hex r
  have e := (h.good _ ma).2
  simp only [Box.inside,Box.sig,Box.short,Box.long,Box.lower,Box.upper,Box.dx,Box.dy,
    Box.dz,Prod.mk.injEq] at e sig
  have x : a.xh = a.xl+2 := by omega
  have y : a.yh = a.yl+2 := by omega
  have z : a.zh = a.zl+2 := by omega
  have sum : a.xl+a.yl+a.zl = -3 := by omega
  have axis : a.xl = -1 ∨ a.yl = -1 ∨ a.zl = -1 := by omega
  clear sig
  rcases axis with b|b|b
  · apply h.ends r ma ⟨a.xh,a.yl,a.zl⟩ ⟨a.xl-1,a.yl+1,a.zl+1⟩
    · simp only [Unit,hex,Box.has]; omega
    · simp only [Unit,hex,Box.has]; omega
    · intro d m sep
      simp only [Box.has,Wide,mid] at m ⊢
      omega
  · apply h.ends r ma ⟨a.xl,a.yh,a.zl⟩ ⟨a.xl+1,a.yl-1,a.zl+1⟩
    · simp only [Unit,hex,Box.has]; omega
    · simp only [Unit,hex,Box.has]; omega
    · intro d m sep
      simp only [Box.has,Wide,mid] at m ⊢
      omega
  · apply h.ends r ma ⟨a.xl,a.yl,a.zh⟩ ⟨a.xl+1,a.yl+1,a.zl-1⟩
    · simp only [Unit,hex,Box.has]; omega
    · simp only [Unit,hex,Box.has]; omega
    · intro d m sep
      simp only [Box.has,Wide,mid] at m ⊢
      omega

#print axioms side_one
#print axioms side_two

end Hive.Quad

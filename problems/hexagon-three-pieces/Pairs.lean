import Sides

namespace Hive.Quad

variable {n : ℤ} {s : Finset Box} {a b c d : Box}

theorem adjacent : Adjacent := by
  intro n s a b c d r g
  have h := g.env
  have hn := h.side
  obtain ⟨x,y⟩ := Adjacent.seams g r
  have z := h.seamZ g.md g.ma g.ad.symm r.pf r.pa
  have w := h.seamY g.mb g.mc g.bc r.pd r.pe
  have p := r.primary
  have q := r.next
  have zero (i : c.xh ≤ a.xl) (j : a.xl ≤ d.xl) : False := by
    have l := g.axisX (le_refl _) x.le i j
    have v := p.swap
    rw [l] at v
    rw [x,l,neg_zero] at q
    exact h.axis g.ma g.mb g.ab v q
  have m := p.left
  have k := p.right
  have t := q.left
  simp only [mark,mid] at m k t
  rcases lt_trichotomy 0 (a.xl+b.yl+a.zh) with pos|eq|neg
  · have u := g.cover ⟨a.xl-1,-a.xl-a.zh,a.zh-1⟩ (by simp only [Unit]; omega)
      (by simp only [hex,Box.has]; omega)
    have i : a.zh > c.zl ∧ a.xl ≤ c.xh := by
      simp only [Box.has] at u
      omega
    have e := h.sep g.ma g.mc g.ac
    have l := r.pa
    have j := r.pe
    have v := h.wide g.ma
    have o := h.wide g.mc
    simp only [Box.has,Wide,mid,s₀,s₄] at l j v o
    apply zero <;> omega
  · have cmp := h.compare g.ma g.mb g.ab p q.swap
    omega
  · have u := g.cover ⟨a.xl,b.yl,-1-a.xl-b.yl⟩ (by simp only [Unit]; omega)
      (by simp only [hex,Box.has]; omega)
    have i : d.yl ≤ b.yl ∧ d.xl ≤ a.xl ∧ b.yl < d.yh := by
      simp only [Box.has] at u
      omega
    have e := h.sep g.mb g.md g.bd
    have l := r.pd
    have j := r.pf
    have v := h.wide g.mb
    have o := h.wide g.md
    simp only [Box.has,Wide,mid,s₃,s₅] at l j v o
    apply zero <;> omega

theorem Opposite.seams (r : Belt n s a a c b b d) (g : Group4 n s a b c d) :
    c.xh ≤ a.xl ∧ b.xh ≤ d.xl ∧ a.zh ≤ d.zl ∧ c.zh ≤ b.zl ∧
    (b.xh ≤ a.xl ∨ a.zh ≤ b.zl) := by
  have h := g.env
  have hn := h.side
  have l := h.wide g.ma
  have m := h.wide g.mb
  have o := h.wide g.mc
  have p := h.wide g.md
  have u := r.pa
  have v := r.pb
  have w := r.pc
  have x := r.pd
  have y := r.pe
  have z := r.pf
  simp only [s₀,s₁,s₂,s₃,s₄,s₅,Box.has,Wide,mid] at u v w x y z l m o p
  refine ⟨h.seamX g.ma g.mc g.ac r.pb r.pc,?_,h.seamZ g.md g.ma g.ad.symm r.pf r.pa,?_,?_⟩
  · have := h.sep g.mb g.md g.bd
    omega
  · have := h.sep g.mb g.mc g.bc
    omega
  · have := h.sep g.ma g.mb g.ab
    omega

theorem opposite : Opposite := by
  intro n s a b c d r g
  have h := g.env
  obtain ⟨l,m,o,p,q⟩ := Opposite.seams r g
  have u := r.primary
  have v := r.across
  have hn := h.side
  have i := u.left
  have j := u.right
  have k := v.left
  have t := v.right
  simp only [mark,mid] at i j k t
  by_cases ex : b.xh = a.xl
  · have z := g.axisX (le_refl _) ex.le l (by omega)
    have w := u.swap
    rw [z] at w
    rw [ex,z,neg_zero] at v
    exact h.axis g.ma g.mb g.ab w v
  by_cases ez : a.zh = b.zl
  · have z := g.axisZ (le_refl _) ez.le (by omega) o
    have w := v.swap
    rw [← ez,z] at w
    rw [z,neg_zero] at u
    exact h.axis g.ma g.mb g.ab u w
  have x : b.xh < a.xl := by
    by_contra! e
    have y := g.cover ⟨a.xl,-1-a.xl-a.zh,a.zh⟩ (by simp only [Unit]; omega)
      (by simp only [hex,Box.has]; omega)
    simp only [Box.has] at y
    omega
  have z : a.zh < b.zl := by
    by_contra! e
    have y := g.cover ⟨b.xh,-1-b.xh-b.zl,b.zl⟩ (by simp only [Unit]; omega)
      (by simp only [hex,Box.has]; omega)
    simp only [Box.has] at y
    omega
  have corner (A C : ℤ) (am : -mid n ≤ A ∧ A ≤ mid n) (cm : -mid n ≤ -C ∧ -C ≤ mid n)
      (lo : A = a.xl ∧ C = a.zh ∨ A = b.xh ∧ C = b.zl) :
      c.has ⟨A-1,-A-C,C-1⟩ ∧ d.has ⟨A,-1-A-C,C⟩ := by
    simp only [mid] at am cm
    have s₁ := g.cover ⟨A-1,-A-C,C-1⟩ (by simp only [Unit]; omega)
      (by simp only [hex,Box.has]; omega)
    have s₂ := g.cover ⟨A,-1-A-C,C⟩ (by simp only [Unit]; omega)
      (by simp only [hex,Box.has]; omega)
    simp only [Box.has] at s₁ s₂ ⊢
    rcases lo with h|h <;> omega
  obtain ⟨ca,da⟩ := corner a.xl a.zh i j (Or.inl ⟨rfl,rfl⟩)
  obtain ⟨cb,db⟩ := corner b.xh b.zl (by unfold mid; omega) (by unfold mid; omega) (Or.inr ⟨rfl,rfl⟩)
  have sep := h.sep g.mc g.md g.cd
  have cmp := h.compare g.ma g.mb g.ab u v
  simp only [Box.has] at ca da cb db
  omega

end Hive.Quad

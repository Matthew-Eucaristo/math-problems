import Pairs

namespace Hive.Quad
open Finset

variable {n : ℤ} {s : Finset Box} {a b c d : Box}

def twice (b : Box) := rot (rot b)

theorem twice_eq (b : Box) : twice b = b.spin := by
  ext <;> simp [twice,rot,Box.spin,Box.negate]

structure Hub (n : ℤ) (s : Finset Box) (a b c d : Box) : Prop where
  rim : Belt n s a a b b c c
  list : s = {a,b,c,d}

theorem Hub.step (u : Hub n s a b c d) :
    Hub n ((s.image rot).image rot) (twice b) (twice c) (twice a) (twice d) := by
  refine ⟨u.rim.step.step,?_⟩
  ext e
  simp only [u.list,image_insert,image_singleton,mem_insert,mem_singleton,twice]
  tauto

theorem Hub.strip (u : Hub n s a b c d) (x : b.xh < a.xl) :
    b.xh ≤ d.xl ∧ d.xh ≤ a.xl ∧ mid n < d.yh ∧ d.zl < -mid n := by
  have r := u.rim
  have h := r.env
  have hn := h.side
  obtain ⟨e,he,i,j,_,_,m,k⟩ := h.strip r.ma r.mc r.pb r.pc x
  have t := (h.good e he).1
  rw [u.list] at he
  simp only [mem_insert,mem_singleton] at he
  rcases he with eq|eq|eq|eq
  · subst e; unfold Box.tight at t; omega
  · subst e; unfold Box.tight at t; omega
  · subst e
    have p := r.pe
    have q := r.pf
    have a' := h.wide r.ma
    simp only [s₄,s₅,Box.has,Wide,mid] at p q a'
    omega
  · subst e; exact ⟨i,j,m,k⟩

theorem Hub.gap (u : Hub n s a b c d) (x : b.xh < a.xl) : False := by
  have r := u.rim
  have h := r.env
  have hn := h.side
  have md : d ∈ s := by simp [u.list]
  obtain ⟨l,f,y,z⟩ := u.strip x
  have i := h.seamY r.mc r.me r.ce r.pd r.pe
  have j := h.seamZ r.mf r.ma r.ae.symm r.pf r.pa
  have e : c.yh = b.yl := by
    refine i.eq_or_lt.resolve_right fun gap => ?_
    have st := u.step.strip
    simp only [twice_eq,Box.spin] at st
    have := st gap
    have v := (h.wide r.mc).2.2.1
    omega
  have k : a.zh = c.zl := by
    refine j.eq_or_lt.resolve_right fun gap => ?_
    have st := u.step.step.strip
    simp only [twice_eq,Box.spin] at st
    have := st gap
    have v := (h.wide r.ma).2.2.2.2.2
    omega
  have g := r.primary
  have q := r.next
  have w := r.last
  have A := g.left
  have C := w.left
  have B := q.left
  have D := q.right
  simp only [mark,mid] at A B C D
  have all (p : Cell) (t : Unit p) (m : (hex n).has p) : a.has p ∨ b.has p ∨ c.has p ∨ d.has p := by
    simpa [u.list] using h.cover p t m
  have pos : 0 < a.xl+b.yl+c.zl := by
    have n₁ := all ⟨a.xl,-1-a.xl-c.zl,c.zl⟩ (by simp only [Unit]; omega)
      (by simp only [hex,Box.has]; omega)
    have cmp := h.compare r.me r.ma r.ae.symm w g.swap
    simp only [Box.has] at n₁
    omega
  have neg : b.xh+b.yl+c.zl < 0 := by
    have n₂ := all ⟨b.xh-1,b.yl-1,-b.xh-b.yl⟩ (by simp only [Unit]; omega)
      (by simp only [hex,Box.has]; omega)
    have cmp := h.compare r.mc r.me r.ce q w.swap
    simp only [Box.has] at n₂
    omega
  have n₃ := all ⟨-b.yl-c.zl,b.yl-1,c.zl-1⟩ (by simp only [Unit]; omega)
    (by simp only [hex,Box.has]; omega)
  have n₄ := all ⟨-b.yl-c.zl-1,b.yl,c.zl⟩ (by simp only [Unit]; omega)
    (by simp only [hex,Box.has]; omega)
  have p := r.pe
  have v := r.pf
  have cd : c ≠ d := by
    intro eq
    rw [eq] at v
    have a' := h.wide r.ma
    simp only [s₅,Box.has,Wide,mid] at v a'
    omega
  have sep := h.sep r.me md cd
  simp only [s₄,s₅,Box.has,mid] at p v n₃ n₄ y z
  omega

theorem triple : Triple := by
  intro n s a b c d r g
  have u : Hub n s a b c d := ⟨r,g.list⟩
  have h := g.env
  have x := h.seamX g.ma g.mb g.ab r.pb r.pc
  have y := h.seamY g.mb g.mc g.bc r.pd r.pe
  have z := h.seamZ g.mc g.ma g.ac.symm r.pf r.pa
  have i := u.gap
  have j := u.step.gap
  have k := u.step.step.gap
  simp only [twice_eq,Box.spin] at j k
  have ex := x.eq_or_lt.resolve_right i
  have ey := y.eq_or_lt.resolve_right j
  have ez := z.eq_or_lt.resolve_right k
  have ab := h.compare g.ma g.mb g.ab r.primary r.next
  have bc := h.compare g.mb g.mc g.bc r.next r.last
  have ca := h.compare g.mc g.ma g.ac.symm r.last r.primary
  omega

theorem cap_forced (h : Near n s) : IsCap n s := by
  by_contra failed
  exact Bare.eliminate ⟨h,failed⟩ triple adjacent opposite

#print axioms cap_forced

end Hive.Quad

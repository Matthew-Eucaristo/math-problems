import Rim

namespace Hive.Quad
open Finset

structure Group4 (n : ℤ) (s : Finset Box) (a b c d : Box) : Prop where
  env : Bare n s
  ma : a ∈ s
  mb : b ∈ s
  mc : c ∈ s
  md : d ∈ s
  ab : a ≠ b
  ac : a ≠ c
  ad : a ≠ d
  bc : b ≠ c
  bd : b ≠ d
  cd : c ≠ d

structure Belt (n : ℤ) (s : Finset Box) (a b c d e f : Box) : Prop where
  env : Bare n s
  ma : a ∈ s
  mb : b ∈ s
  mc : c ∈ s
  md : d ∈ s
  me : e ∈ s
  mf : f ∈ s
  pa : a.has (s₀ n)
  pb : b.has (s₁ n)
  pc : c.has (s₂ n)
  pd : d.has (s₃ n)
  pe : e.has (s₄ n)
  pf : f.has (s₅ n)

variable {n : ℤ} {s : Finset Box} {a b c d e f : Box}

theorem Group4.list (g : Group4 n s a b c d) : s = {a,b,c,d} := by
  have ss : ({a,b,c,d} : Finset Box) ⊆ s := by simp [insert_subset_iff,g.ma,g.mb,g.mc,g.md]
  exact (eq_of_subset_of_card_le ss (by
    simp [g.env.count,g.ab,g.ac,g.ad,g.bc,g.bd,g.cd])).symm

theorem Group4.cover (g : Group4 n s a b c d) (p : Cell) (u : Unit p) (h : (hex n).has p) :
    a.has p ∨ b.has p ∨ c.has p ∨ d.has p := by
  have t := g.env.cover p u h
  simpa [g.list] using t

theorem Group4.sum (g : Group4 n s a b c d) :
    a.area+b.area+c.area+d.area = 6*n*n :=
  g.env.total (by have := g.env.side; omega) g.ab g.ac g.ad g.bc g.bd g.cd g.list

theorem Bare.belt (h : Bare n s) : ∃ a b c d e f, Belt n s a b c d e f := by
  obtain ⟨h₀,h₁,h₂,h₃,h₄,_⟩ := back_slots n
  have t₀ := s₀_ok h.side
  have step (p : Cell) (u : Unit p ∧ (hex n).has p) :
      Unit (back p) ∧ (hex n).has (back p) := ⟨rotate.unit p u.1,rotate.region n p u.2⟩
  have t₁ := step _ t₀
  rw [h₀] at t₁
  have t₂ := step _ t₁
  rw [h₁] at t₂
  have t₃ := step _ t₂
  rw [h₂] at t₃
  have t₄ := step _ t₃
  rw [h₃] at t₄
  have t₅ := step _ t₄
  rw [h₄] at t₅
  obtain ⟨a,ma,pa⟩ := h.cover _ t₀.1 t₀.2
  obtain ⟨b,mb,pb⟩ := h.cover _ t₁.1 t₁.2
  obtain ⟨c,mc,pc⟩ := h.cover _ t₂.1 t₂.2
  obtain ⟨d,md,pd⟩ := h.cover _ t₃.1 t₃.2
  obtain ⟨e,me,pe⟩ := h.cover _ t₄.1 t₄.2
  obtain ⟨f,mf,pf⟩ := h.cover _ t₅.1 t₅.2
  exact ⟨a,b,c,d,e,f,h,ma,mb,mc,md,me,mf,pa,pb,pc,pd,pe,pf⟩

theorem Belt.step (r : Belt n s a b c d e f) :
    Belt n (s.image rot) (rot b) (rot c) (rot d) (rot e) (rot f) (rot a) := by
  obtain ⟨h₀,h₁,h₂,h₃,h₄,h₅⟩ := back_slots n
  refine ⟨r.env.move rotate,mem_image_of_mem rot r.mb,
    mem_image_of_mem rot r.mc,
    mem_image_of_mem rot r.md,
    mem_image_of_mem rot r.me,
    mem_image_of_mem rot r.mf,
    mem_image_of_mem rot r.ma,?_,?_,?_,?_,?_,?_⟩
  · rw [rotate.action,h₀]; exact r.pb
  · rw [rotate.action,h₁]; exact r.pc
  · rw [rotate.action,h₂]; exact r.pd
  · rw [rotate.action,h₃]; exact r.pe
  · rw [rotate.action,h₄]; exact r.pf
  · rw [rotate.action,h₅]; exact r.pa

theorem Belt.ac (r : Belt n s a b c d e f) : a ≠ c :=
  fun e => (r.env.far r.ma r.pa).1 (e.symm ▸ r.pc)

theorem Belt.ad (r : Belt n s a b c d e f) : a ≠ d :=
  fun e => (r.env.far r.ma r.pa).2 (e.symm ▸ r.pd)

theorem Belt.ae (r : Belt n s a b c d e f) : a ≠ e :=
  fun t => r.step.step.step.step.ac (congrArg (fun x => rot (rot (rot (rot x)))) t.symm)

theorem Belt.bd (r : Belt n s a b c d e f) : b ≠ d :=
  fun t => r.step.ac (congrArg rot t)

theorem Belt.be (r : Belt n s a b c d e f) : b ≠ e :=
  fun t => r.step.ad (congrArg rot t)

theorem Belt.bf (r : Belt n s a b c d e f) : b ≠ f :=
  fun t => r.step.ae (congrArg rot t)

theorem Belt.ce (r : Belt n s a b c d e f) : c ≠ e :=
  fun t => r.step.bd (congrArg rot t)

theorem Belt.cf (r : Belt n s a b c d e f) : c ≠ f :=
  fun t => r.step.be (congrArg rot t)

theorem Belt.df (r : Belt n s a b c d e f) : d ≠ f :=
  fun t => r.step.ce (congrArg rot t)

theorem Group4.fifth (g : Group4 n s a b c d) (m : e ∈ s)
    (a' : a ≠ e) (b' : b ≠ e) (c' : c ≠ e) (d' : d ≠ e) : False := by
  simp [g.list,Ne.symm a',Ne.symm b',Ne.symm c',Ne.symm d'] at m

def Triple := ∀ {n : ℤ} {s : Finset Box} {a b c d : Box},
  Belt n s a a b b c c → Group4 n s a b c d → False

def Adjacent := ∀ {n : ℤ} {s : Finset Box} {a b c d : Box},
  Belt n s a a b b c d → Group4 n s a b c d → False

def Opposite := ∀ {n : ℤ} {s : Finset Box} {a b c d : Box},
  Belt n s a a c b b d → Group4 n s a b c d → False

theorem Bare.eliminate (h : Bare n s) (tri : Triple) (adj : Adjacent) (opp : Opposite) : False := by
  have consecutive {s : Finset Box} {a b c d : Box} (r : Belt n s a a b b c d) : False := by
    by_cases cd : c = d
    · subst d
      have small : ({a,b,c} : Finset Box).card < s.card := by
        simp [r.env.count,r.ac,r.ae,r.ce]
      obtain ⟨d,md,dm⟩ := exists_mem_notMem_of_card_lt_card small
      simp only [mem_insert,mem_singleton,not_or] at dm
      exact tri r ⟨r.env,r.ma,r.mc,r.me,md,r.ac,r.ae,Ne.symm dm.1,r.ce,Ne.symm dm.2.1,Ne.symm dm.2.2⟩
    exact adj r ⟨r.env,r.ma,r.mc,r.me,r.mf,r.ac,r.ae,r.bf,r.ce,r.cf,cd⟩
  have single {s : Finset Box} {a c d e f : Box} (r : Belt n s a a c d e f) : False := by
    have cd : c ≠ d := by rintro rfl; exact consecutive r
    have ef : e ≠ f := by rintro rfl; exact consecutive r.step.step.step.step
    by_cases de : d = e
    · subst e
      exact opp r ⟨r.env,r.ma,r.md,r.mc,r.mf,r.ad,r.ac,r.bf,cd.symm,r.df,r.cf⟩
    exact Group4.fifth ⟨r.env,r.ma,r.mc,r.md,r.me,r.ac,r.ad,r.ae,cd,r.ce,de⟩
      r.mf r.bf r.cf r.df ef
  obtain ⟨a,b,c,d,e,f,r⟩ := h.belt
  have ab : a ≠ b := by rintro rfl; exact single r
  have bc : b ≠ c := by rintro rfl; exact single r.step
  have cd : c ≠ d := by rintro rfl; exact single r.step.step
  have de : d ≠ e := by rintro rfl; exact single r.step.step.step
  exact Group4.fifth ⟨h,r.ma,r.mb,r.mc,r.md,ab,r.ac,r.ad,bc,r.bd,cd⟩ r.me r.ae r.be r.ce de

end Hive.Quad

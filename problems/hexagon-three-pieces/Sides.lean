import Angles

namespace Hive.Quad
open Finset

variable {n t : ℤ} {s : Finset Box} {a b c d e f : Box} {p : Cell}

theorem Group4.lower (g : Group4 n s a b c d) (he : e ∈ s) :
    6*n*n < 4*e.area + 4*n := by
  have v := g.sum
  have l := g.env.close a g.ma e he
  have m := g.env.close b g.mb e he
  have r := g.env.close c g.mc e he
  have q := g.env.close d g.md e he
  omega

theorem Group4.half (g : Group4 n s a b c d) (he : e ∈ s) (hf : f ∈ s) (ne : e ≠ f)
    {u : Box → Box} {v : Cell → Cell} (m : Motion u v)
    (l : 1 ≤ (u e).xl) (r : 1 ≤ (u f).xl) : False := by
  have h := g.env
  have hn := h.side
  have inc (b : Box) (hb : b ∈ s) (t : 1 ≤ (u b).xl) :
      (u b).cells ⊆ (cap n 1).cells := by
    intro p hp
    obtain ⟨w,y⟩ := mem_cells.mp hp
    exact mem_cells.mpr ⟨w,(cap_has w (inside_hex (m.good _ _ (h.good b hb)).2 y)).mpr (t.trans y.1)⟩
  have sub := union_subset (inc e he l) (inc f hf r)
  have dj := move_disjoint m (h.disj _ he _ hf ne)
  have le : (u e).area+(u f).area ≤ (cap n 1).area := by
    unfold Box.area
    have i := card_le_card sub
    rw [card_union_of_disjoint dj] at i
    exact_mod_cast i
  rw [m.size _ (h.good e he).1,m.size _ (h.good f hf).1,cap_area (by decide) (by omega)] at le
  nlinarith [g.lower he,g.lower hf]

theorem Group4.axisX (g : Group4 n s a b c d)
    (p : t ≤ a.xl) (q : b.xh ≤ t) (r : c.xh ≤ t) (l : t ≤ d.xl) : t = 0 := by
  rcases lt_trichotomy t 0 with x|x|x
  · exact False.elim (g.half g.mb g.mc g.bc motion_negate
      (by simp only [Box.negate]; omega) (by simp only [Box.negate]; omega))
  · exact x
  · exact False.elim (g.half g.ma g.md g.ad still
      (by simp only [id]; omega) (by simp only [id]; omega))

theorem Group4.axisZ (g : Group4 n s a b c d)
    (p : a.zh ≤ t) (q : t ≤ b.zl) (r : c.zh ≤ t) (l : t ≤ d.zl) : t = 0 := by
  rcases lt_trichotomy t 0 with x|x|x
  · exact False.elim (g.half g.ma g.mc g.ac rotate
      (by simp only [rot,Box.spin,Box.negate]; omega) (by simp only [rot,Box.spin,Box.negate]; omega))
  · exact x
  · have m : Motion (fun b => b.spin.spin) Cell.spin := by
      constructor
      · exact fun n a h => motion_spin.good _ _ (motion_spin.good n a h)
      · exact fun p u => motion_spin.unit _ (motion_spin.unit p u)
      · exact fun n p h => motion_spin.region _ _ (motion_spin.region n p h)
      · intro a p
        rw [motion_spin.action,motion_spin.action]
        rfl
      · intro a h
        rw [motion_spin.size _ (tight_spin _ h),motion_spin.size _ h]
      · intro a
        rw [sig_spin,sig_spin]
    exact False.elim (g.half g.mb g.md g.bd m
      (by simp only [Box.spin]; omega) (by simp only [Box.spin]; omega))

theorem Near.seamX (h : Near n s) (ha : a ∈ s) (hb : b ∈ s) (ne : a ≠ b)
    (p : a.has (s₁ n)) (q : b.has (s₂ n)) : b.xh ≤ a.xl := by
  have e := h.sep ha hb ne
  have l := h.wide ha
  have r := h.wide hb
  have hn := h.side
  simp only [Box.has,s₁,s₂,Wide,mid] at l r p q
  omega

theorem Near.seamY (h : Near n s) (ha : a ∈ s) (hb : b ∈ s) (ne : a ≠ b)
    (p : a.has (s₃ n)) (q : b.has (s₄ n)) : b.yh ≤ a.yl := by
  have e := h.sep ha hb ne
  have l := h.wide ha
  have r := h.wide hb
  have hn := h.side
  simp only [Box.has,s₃,s₄,Wide,mid] at l r p q
  omega

theorem Near.seamZ (h : Near n s) (ha : a ∈ s) (hb : b ∈ s) (ne : a ≠ b)
    (p : a.has (s₅ n)) (q : b.has (s₀ n)) : b.zh ≤ a.zl := by
  have e := h.sep ha hb ne
  have l := h.wide ha
  have r := h.wide hb
  have hn := h.side
  simp only [Box.has,s₅,s₀,Wide,mid] at l r p q
  omega

theorem Near.strip (h : Near n s) (ha : a ∈ s) (hb : b ∈ s)
    (p : a.has (s₁ n)) (q : b.has (s₂ n)) (gap : b.xh < a.xl) :
    ∃ c ∈ s, b.xh ≤ c.xl ∧ c.xh ≤ a.xl ∧ c.xl ≤ mid n ∧ -mid n ≤ c.xh ∧
        mid n < c.yh ∧ c.zl < -mid n := by
  have hn := h.side
  have l := h.wide ha
  have r := h.wide hb
  let m := mid n
  let t : Cell := ⟨b.xh,m + max 0 (-b.xh), -1-m-max 0 b.xh⟩
  have u : Unit t := by simp only [t,Unit]; omega
  have z : (hex n).has t := by
    simp only [t,m,hex,Box.has,Wide,mid] at l r ⊢
    omega
  obtain ⟨c,hc,j⟩ := h.cover t u z
  have ac : a ≠ c := by
    intro eq
    rw [← eq] at j
    have e := j.1
    exact gap.not_ge e
  have bc : b ≠ c := by
    intro eq
    rw [← eq] at j
    exact (lt_irrefl b.xh) j.2.1
  have sa := h.sep ha hc ac
  have sb := h.sep hb hc bc
  have w := h.wide hc
  refine ⟨c,hc,?_⟩
  simp only [t,m,s₁,s₂,Box.has,Wide,mid] at p q j l r w ⊢
  omega

theorem Adjacent.seams (g : Group4 n s a b c d) (r : Belt n s a a b b c d) :
    b.xh = a.xl ∧ c.xh ≤ d.xl := by
  have h := g.env
  have x := h.seamX g.ma g.mb g.ab r.pb r.pc
  have l := h.wide g.mc
  have m := h.wide g.md
  have y := h.sep g.mc g.md g.cd
  have p := r.pe
  have q := r.pf
  have hn := h.side
  simp only [Wide,Box.has,s₄,s₅,mid] at p q l m
  refine ⟨x.eq_or_lt.resolve_right ?_,by omega⟩
  intro gap
  obtain ⟨e,he,t,v,_,_,i,j⟩ := h.strip g.ma g.mb r.pb r.pc gap
  have et := (h.good e he).1
  have ee : e = c ∨ e = d := by
    rw [g.list] at he
    simp only [mem_insert,mem_singleton] at he
    rcases he with h|h|h|h
    · subst e; unfold Box.tight at et; omega
    · subst e; unfold Box.tight at et; omega
    · exact Or.inl h
    · exact Or.inr h
  rcases ee with eq|eq
  · subst e
    have u := rotate.unit _ (s₀_ok hn).1
    have z := rotate.region _ _ (s₀_ok hn).2
    have ip := rotate.unit _ u
    have iz := rotate.region _ _ z
    rw [(back_slots n).1,(back_slots n).2.1] at ip iz
    apply apart.mp (h.disj _ g.mb _ g.mc g.bc) _ ip r.pc
    apply h.fill g.mc ip iz
    simp only [Effective,s₂,mid] at i j ⊢
    omega
  · subst e
    have u := rotate.unit _ (s₀_ok hn).1
    have z := rotate.region _ _ (s₀_ok hn).2
    rw [(back_slots n).1] at u z
    apply apart.mp (h.disj _ g.ma _ g.md g.ad) _ u r.pb
    apply h.fill g.md u z
    simp only [Effective,s₁,mid] at i j ⊢
    omega

end Hive.Quad

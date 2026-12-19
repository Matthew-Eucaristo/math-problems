import Three

namespace Hive.Quad
open Finset

def mid (n : ℤ) := (n-1)/2
def mark (n a : ℤ) := -mid n ≤ a ∧ a ≤ mid n

def s₀ (n : ℤ) : Cell := ⟨n-1,-1-mid n,-1-mid n⟩
def s₁ (n : ℤ) : Cell := ⟨mid n,mid n,-n⟩
def s₂ (n : ℤ) : Cell := ⟨-1-mid n,n-1,-1-mid n⟩
def s₃ (n : ℤ) : Cell := ⟨-n,mid n,mid n⟩
def s₄ (n : ℤ) : Cell := ⟨-1-mid n,-1-mid n,n-1⟩
def s₅ (n : ℤ) : Cell := ⟨mid n,-n,mid n⟩

def rot (a : Box) := a.spin.spin.negate
def back (p : Cell) := p.negate.spin

theorem rotate : Motion rot back where
  good n a ha := motion_negate.good _ _ (motion_spin.good _ _ (motion_spin.good n a ha))
  unit p hp := motion_spin.unit _ (motion_spin.unit _ (motion_negate.unit _ hp))
  region n p hp := motion_spin.region _ _ (motion_spin.region _ _ (motion_negate.region n p hp))
  action a p := by
    rw [rot,motion_negate.action,motion_spin.action,motion_spin.action]
    rfl
  size a ha := by
    rw [rot,motion_negate.size _ (tight_spin _ (tight_spin _ ha)),
      motion_spin.size _ (tight_spin _ ha),motion_spin.size _ ha]
  shape a := by rw [rot,sig_negate,sig_spin,sig_spin]

structure Layout (n : ℤ) (s : Finset Box) : Prop where
  count : s.card = 4
  good : ∀ a ∈ s, Good n a
  cover : ∀ p, Unit p → (hex n).has p → ∃ a ∈ s, a.has p
  disj : ∀ a ∈ s, ∀ b ∈ s, a ≠ b → Disjoint a.cells b.cells
  shape : ∀ a ∈ s, ∀ b ∈ s, a ≠ b → a.sig ≠ b.sig

structure Near (n : ℤ) (s : Finset Box) : Prop extends Layout n s where
  side : 2 ≤ n
  close : ∀ a ∈ s, ∀ b ∈ s, a.area - b.area < n
  size : ∀ a ∈ s, 5*n*n < 4*a.area ∧ a.area < 3*n*n

theorem still : Motion id id where
  good _ _ h := h
  unit _ h := h
  region _ _ h := h
  action _ _ := Iff.rfl
  size _ _ := rfl
  shape _ := rfl

def IsCap (n : ℤ) (s : Finset Box) :=
  ∃ a ∈ s, ∃ (f : Box → Box) (g : Cell → Cell), Motion f g ∧
    ∃ u : ℤ, 0 < u ∧ u < n ∧ f a = cap n u

theorem compose {f r : Box → Box} {g t : Cell → Cell} (m : Motion f g) (v : Motion r t) :
    Motion (r ∘ f) (g ∘ t) where
  good n a h := v.good _ _ (m.good n a h)
  unit p h := m.unit _ (v.unit p h)
  region n p h := m.region _ _ (v.region n p h)
  action a p := (v.action _ _).trans (m.action _ _)
  size a h := (v.size _ (m.good (max (max a.xh (max a.yh a.zh)) (-min a.xl (min a.yl a.zl)))
    a ⟨h,by unfold Box.inside; omega⟩).1).trans (m.size a h)
  shape a := (v.shape _).trans (m.shape _)

structure Bare (n : ℤ) (s : Finset Box) : Prop extends Near n s where
  noCap : ¬IsCap n s

variable {n : ℤ} {s : Finset Box} {a b c d : Box} {p : Cell} {x y z : ℤ}

theorem Layout.total (h : Layout n s) (hn : 0 < n) (nab : a ≠ b) (nac : a ≠ c) (nad : a ≠ d)
    (nbc : b ≠ c) (nbd : b ≠ d) (ncd : c ≠ d) (eq : s = {a,b,c,d}) :
    a.area+b.area+c.area+d.area = 6*n*n := by
  have ma : a ∈ s := by simp [eq]
  have mb : b ∈ s := by simp [eq]
  have mc : c ∈ s := by simp [eq]
  have md : d ∈ s := by simp [eq]
  have cover (p : Cell) (u : Unit p) (e : (hex n).has p) :
      a.has p ∨ b.has p ∨ c.has p ∨ d.has p := by simpa [eq] using h.cover p u e
  have ut : a.cells ∪ b.cells ∪ c.cells ∪ d.cells = (hex n).cells := by
    ext p
    simp only [mem_union,mem_cells]
    constructor
    · rintro (((⟨u,hp⟩|⟨u,hp⟩)|⟨u,hp⟩)|⟨u,hp⟩)
      · exact ⟨u,inside_hex (h.good _ ma).2 hp⟩
      · exact ⟨u,inside_hex (h.good _ mb).2 hp⟩
      · exact ⟨u,inside_hex (h.good _ mc).2 hp⟩
      · exact ⟨u,inside_hex (h.good _ md).2 hp⟩
    · rintro ⟨u,hp⟩
      rcases cover p u hp with ta|tb|tc|td <;> tauto
  have ab := h.disj a ma b mb nab
  have abc := disjoint_union_left.mpr ⟨h.disj a ma c mc nac,h.disj b mb c mc nbc⟩
  have abcd := disjoint_union_left.mpr ⟨disjoint_union_left.mpr
    ⟨h.disj a ma d md nad,h.disj b mb d md nbd⟩,h.disj c mc d md ncd⟩
  have t := congrArg (fun r : Finset Cell => (r.card : ℤ)) ut
  rw [← hex_area n hn]
  unfold Box.area
  simpa only [card_union_of_disjoint abcd,card_union_of_disjoint abc,card_union_of_disjoint ab,
    Nat.cast_add] using t

theorem Near.move (h : Near n s) {f : Box → Box} {g : Cell → Cell} (m : Motion f g) :
    Near n (s.image f) where
  side := h.side
  count := by
    rw [card_image_of_injOn,h.count]
    intro a ha b hb eq
    by_contra ne
    exact h.shape a ha b hb ne (by rw [← m.shape a,← m.shape b,eq])
  good := by
    simp only [forall_mem_image]
    exact fun a ha => m.good n a (h.good a ha)
  cover p u hp := by
    obtain ⟨a,ha,t⟩ := h.cover (g p) (m.unit p u) (m.region n p hp)
    exact ⟨_,mem_image_of_mem f ha,(m.action a p).mpr t⟩
  disj := by
    simp only [forall_mem_image]
    exact fun a ha b hb ne => move_disjoint m (h.disj a ha b hb (ne ∘ congrArg f))
  shape := by
    simp only [forall_mem_image,m.shape]
    exact fun a ha b hb ne => h.shape a ha b hb (ne ∘ congrArg f)
  close := by
    simp only [forall_mem_image]
    intro a ha b hb
    rw [m.size _ (h.good _ ha).1,m.size _ (h.good _ hb).1]
    exact h.close a ha b hb
  size := by
    simp only [forall_mem_image]
    intro a ha
    rw [m.size _ (h.good _ ha).1]
    exact h.size a ha

theorem Bare.move (h : Bare n s) {f : Box → Box} {g : Cell → Cell} (m : Motion f g) :
    Bare n (s.image f) where
  toNear := h.toNear.move m
  noCap := by
    rintro ⟨a,ha,r,t,m',u,lo,hi,eq⟩
    obtain ⟨b,hb,rfl⟩ := mem_image.mp ha
    exact h.noCap ⟨b,hb,_,_,compose m m',u,lo,hi,eq⟩

theorem lower (ha : Good n a) (big : 5*n*n < 4*a.area) :
    a.xl ≤ mid n := by
  by_contra! h
  have g := ha.1
  have r := ha.2
  unfold Box.tight at g
  unfold Box.inside at r
  unfold mid at h
  have hi : a.xl < n := by omega
  have lo : 0 ≤ a.xl := by omega
  have sub : a.cells ⊆ (cap n a.xl).cells := by
    intro p hp
    obtain ⟨u,t⟩ := mem_cells.mp hp
    exact mem_cells.mpr ⟨u,(cap_has u (inside_hex ha.2 t)).mpr t.1⟩
  have le : a.area ≤ (cap n a.xl).area := by unfold Box.area; exact_mod_cast card_le_card sub
  rw [cap_area lo hi] at le
  nlinarith [mul_nonneg (show 0 ≤ 2*a.xl-n by omega) (show 0 ≤ 7*n-2*a.xl by omega)]

def Wide (n : ℤ) (a : Box) :=
  a.xl ≤ mid n ∧ -mid n ≤ a.xh ∧ a.yl ≤ mid n ∧ -mid n ≤ a.yh ∧
  a.zl ≤ mid n ∧ -mid n ≤ a.zh

theorem Near.wide (h : Near n s) (ha : a ∈ s) : Wide n a := by
  have pair (b : Box) (hb : Good n b) (e : b.area = a.area) : b.xl ≤ mid n ∧ -mid n ≤ b.xh := by
    have p := (h.size a ha).1
    rw [← e] at p
    have q := lower (motion_negate.good n b hb) (by rwa [motion_negate.size _ hb.1])
    simp only [Box.negate] at q
    exact ⟨lower hb p,by omega⟩
  have g := h.good a ha
  have e := motion_spin.size a g.1
  have r := motion_spin.good n a g
  exact ⟨(pair a g rfl).1,(pair a g rfl).2,(pair a.spin r e).1,(pair a.spin r e).2,
    pair a.spin.spin (motion_spin.good n a.spin r) ((motion_spin.size _ r.1).trans e)⟩

def Effective (n : ℤ) (a : Box) (p : Cell) :=
  (-mid n ≤ a.xl → a.xl ≤ p.x) ∧ (a.xh ≤ mid n → p.x < a.xh) ∧
  (-mid n ≤ a.yl → a.yl ≤ p.y) ∧ (a.yh ≤ mid n → p.y < a.yh) ∧
  (-mid n ≤ a.zl → a.zl ≤ p.z) ∧ (a.zh ≤ mid n → p.z < a.zh)

theorem Near.fill (h : Near n s) (ha : a ∈ s) (u : Unit p) (hp : (hex n).has p)
    (e : Effective n a p) : a.has p := by
  obtain ⟨b,hb,t⟩ := h.cover p u hp
  by_cases eq : a = b
  · exact eq.symm ▸ t
  have r := h.wide hb
  have d := separated (h.good a ha).1 (h.good b hb).1 (h.disj a ha b hb eq)
  unfold Wide at r
  unfold Box.has at t
  unfold Effective at e
  exfalso
  omega

theorem Near.sep (h : Near n s) (ha : a ∈ s) (hb : b ∈ s) (ne : a ≠ b) :
    a.xh ≤ b.xl ∨ b.xh ≤ a.xl ∨ a.yh ≤ b.yl ∨ b.yh ≤ a.yl ∨ a.zh ≤ b.zl ∨ b.zh ≤ a.zl :=
  separated (h.good a ha).1 (h.good b hb).1 (h.disj a ha b hb ne)

theorem Bare.noX (h : Bare n s) (ha : a ∈ s) (x : ℤ)
    (has : ∀ p, Unit p → (hex n).has p → (a.has p ↔ x ≤ p.x)) : False := by
  have g := h.good a ha
  have hn := h.side
  obtain ⟨p,u,t⟩ := occupied g.1
  have e := inside_hex g.2 t
  have ge := (has p u e).mp t
  have hi : x < n := by simp only [hex,Box.has] at e; omega
  by_cases lo : 0 < x
  · have eq := identify g (cap_good lo.le hi) (fun p u e => (has p u e).trans (cap_has u e).symm)
    exact h.noCap ⟨a,ha,_,_,still,x,lo,hi,eq⟩
  have sub : (cap n 0).cells ⊆ a.cells := by
    intro q hq
    obtain ⟨v,t⟩ := mem_cells.mp hq
    have f := inside_hex (cap_good (le_refl 0) (show 0 < n by omega)).2 t
    have r := (cap_has v f).mp t
    exact mem_cells.mpr ⟨v,(has q v f).mpr (by omega)⟩
  have le : (cap n 0).area ≤ a.area := by unfold Box.area; exact_mod_cast card_le_card sub
  rw [cap_area (le_refl 0) (show 0 < n by omega)] at le
  nlinarith [(h.size a ha).2]

theorem Bare.noZ (h : Bare n s) (ha : a ∈ s) (z : ℤ)
    (has : ∀ p, Unit p → (hex n).has p → (a.has p ↔ p.z < z)) : False := by
  apply (h.move rotate).noX (mem_image_of_mem rot ha) (-z)
  intro p u e
  rw [rotate.action,has _ (rotate.unit p u) (rotate.region n p e)]
  simp only [back,Cell.spin,Cell.negate]
  omega

theorem Bare.far (h : Bare n s) (ha : a ∈ s) (t : a.has (s₀ n)) :
    ¬a.has (s₂ n) ∧ ¬a.has (s₃ n) := by
  have hn := h.side
  suffices f : a.xl < -mid n → mid n < a.yh → False by
    constructor <;> intro e <;> apply f <;> simp only [Box.has,s₂,s₃,mid] at e ⊢ <;> omega
  intro l r
  apply h.noZ ha a.zh
  intro p u e
  refine ⟨fun d => d.2.2.2.2.2,fun d => h.fill ha u e ?_⟩
  simp only [Effective,Box.has,s₀,mid] at t l r ⊢
  omega

theorem Bare.pair (h : Bare n s) (ha : a ∈ s) (t : a.has (s₀ n)) (v : a.has (s₁ n)) :
    mark n a.xl ∧ mark n a.zh ∧ Sector n a a.xl a.zh := by
  have hn := h.side
  have w := h.wide ha
  have f : ∀ p, Unit p → (hex n).has p →
      (-mid n ≤ a.xl → a.xl ≤ p.x) → (a.zh ≤ mid n → p.z < a.zh) → a.has p := by
    intro p u e l r
    apply h.fill ha u e
    simp only [s₀,s₁,Box.has,Effective,mid] at t v l r ⊢
    omega
  have l : -mid n ≤ a.xl := by
    by_contra d
    exact h.noZ ha a.zh fun p u e =>
      ⟨fun q => q.2.2.2.2.2, fun q => f p u e (fun b => False.elim (d b)) (fun _ => q)⟩
  have r : a.zh ≤ mid n := by
    by_contra d
    exact h.noX ha a.xl fun p u e =>
      ⟨fun q => q.1, fun q => f p u e (fun _ => q) (fun b => False.elim (d b))⟩
  refine ⟨⟨l,w.1⟩,⟨w.2.2.2.2.2,r⟩,?_⟩
  exact fun p u e => ⟨fun q => ⟨q.1,q.2.2.2.2.2⟩,fun q => f p u e (fun _ => q.1) (fun _ => q.2)⟩

theorem s₀_ok (hn : 2 ≤ n) : Unit (s₀ n) ∧ (hex n).has (s₀ n) := by
  simp only [Unit,s₀,mid,hex,Box.has]
  omega

theorem back_slots (n : ℤ) :
    back (s₀ n) = s₁ n ∧ back (s₁ n) = s₂ n ∧ back (s₂ n) = s₃ n ∧
    back (s₃ n) = s₄ n ∧ back (s₄ n) = s₅ n ∧ back (s₅ n) = s₀ n := by
  simp only [back,Cell.spin,Cell.negate,s₀,s₁,s₂,s₃,s₄,s₅,Cell.mk.injEq,and_true,true_and]
  omega

end Hive.Quad

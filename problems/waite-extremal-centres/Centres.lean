import Mathlib.SetTheory.Cardinal.NatCard
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Logic.Equiv.Basic
import Mathlib.Algebra.Group.End

namespace Centres
abbrev P := Equiv.Perm ℕ

def Size (p : P) (n : ℕ) := ∀ i, n ≤ i → p i = i

def Inside (p : P) (a b x : ℕ) := a < x ∧ x < b ∧ p b < p x ∧ p x < p a

theorem Inside.reverse {p : P} {a b x : ℕ} (h : Inside p a b x) :
    Inside p.symm (p b) (p a) (p x) := by
  unfold Inside at *
  simp only [Equiv.symm_apply_apply]
  exact ⟨h.2.2.1,h.2.2.2,h.1,h.2.1⟩

def Mark (p : P) (x : ℕ) := ∃ a b, Inside p a b x

def Avoid (p : P) :=
  ∀ ⦃a b x y⦄, Inside p a b x → Inside p a b y → x = y

def AtLeast (p : P) (k : ℕ) :=
  ∃ x : ℕ → ℕ, (∀ i, i < k → Mark p (x i)) ∧
    ∀ i j, i < j → j < k → x i < x j

variable {p : P} {a b i j n k : ℕ}

theorem Size.flip (h : Size p n) : Size p.symm n := by
  intro i hi
  exact p.injective (by rw [Equiv.apply_symm_apply, h i hi])

theorem Size.bound (h : Size p n) (hi : i < n) : p i < n := by
  by_contra! e
  have := p.injective (h (p i) e)
  omega

theorem Avoid.flip (h : Avoid p) : Avoid p.symm := by
  intro a b x y hx hy
  exact p.symm.injective (h hx.reverse hy.reverse)

theorem Mark.flip (h : Mark p i) : Mark p.symm (p i) := by
  obtain ⟨a,b,w⟩ := h
  exact ⟨_,_,w.reverse⟩

theorem Mark.space (h : Mark p i) (s : Size p n) : 1 ≤ i ∧ i + 2 ≤ n := by
  obtain ⟨a,b,ha,hb,hc,_⟩ := h
  by_cases e : b < n
  · omega
  rw [s b (by omega)] at hc
  by_cases u : i < n
  · have := s.bound u
    omega
  rw [s i (by omega)] at hc
  omega

theorem Avoid.rise (h : Avoid p) (u : Mark p i) (v : Mark p j) (ij : i < j) :
    p i < p j := by
  obtain ⟨a,b,ha,_,_,ua⟩ := u
  obtain ⟨c,d,_,hd,vd,_⟩ := v
  by_contra! e
  exact ij.ne (h (a := a) (b := d) ⟨ha, by omega, by omega, ua⟩
    ⟨by omega,hd,vd,by omega⟩)

theorem Avoid.space (h : Avoid p) (u : Mark p i) (v : Mark p j) (ij : i < j) :
    i + 2 ≤ j := by
  have hlt := h.rise u v ij
  obtain ⟨a,b,_,hb,ub,_⟩ := u
  obtain ⟨c,d,hc,_,_,vc⟩ := v
  by_contra! e
  have hi : i ≠ c := by rintro rfl; omega
  have hj : j ≠ b := by rintro rfl; omega
  exact ij.ne (h (a := c) (b := b) ⟨by omega,hb,ub,by omega⟩
    ⟨hc,by omega,by omega,vc⟩)

theorem AtLeast.flip (w : AtLeast p k) (h : Avoid p) : AtLeast p.symm k := by
  obtain ⟨x,m,t⟩ := w
  exact ⟨fun i => p (x i), fun i hi => (m i hi).flip,
    fun i j ij hj => h.rise (m i (by omega)) (m j hj) (t i j ij hj)⟩

theorem spacing (s : Size p n) (h : Avoid p) (x : ℕ → ℕ)
    (m : ∀ i, i < k → Mark p (x i))
    (t : ∀ i j, i < j → j < k → x i < x j) (hi : i < k) :
    2 * i + 1 ≤ x i ∧ x i + 2 * (k - i) ≤ n := by
  have next (j : ℕ) (hj : j + 1 < k) : x j + 2 ≤ x (j + 1) :=
    h.space (m j (by omega)) (m _ hj) (t _ _ (by omega) hj)
  constructor
  · induction i with
    | zero => exact ((m 0 hi).space s).1
    | succ i ih => have := ih (by omega); have := next i hi; omega
  · suffices ∀ d j, j + d + 1 = k → x j + 2 * (d + 1) ≤ n by
      have := this (k - (i+1)) i (by omega)
      omega
    intro d
    induction d with
    | zero =>
      intro j hj
      exact ((m j (by omega)).space s).2
    | succ d ih =>
      intro j hj
      have := ih (j+1) (by omega)
      have := next j (by omega)
      omega

theorem maximum (s : Size p n) (h : Avoid p) (w : AtLeast p k) (hk : 0 < k) :
    2 * k + 1 ≤ n := by
  obtain ⟨x,m,t⟩ := w
  have := spacing s h x m t hk
  omega

def Full (p : P) (k : ℕ) := Size p (2*k+1) ∧ Avoid p ∧ AtLeast p k

theorem Full.flip (h : Full p k) : Full p.symm k :=
  ⟨h.1.flip,h.2.1.flip,h.2.2.flip h.2.1⟩

theorem Full.forced (h : Full p k) (hi : i < k) :
    Mark p (2*i+1) ∧ p (2*i+1) = 2*i+1 := by
  obtain ⟨s,f,x,m,t⟩ := h
  have hx := spacing s f x m t hi
  have hy := spacing s.flip f.flip (fun j => p (x j)) (fun j hj => (m j hj).flip)
    (fun a b ab hb => f.rise (m a (by omega)) (m b hb) (t a b ab hb)) hi
  have ex : x i = 2*i+1 := by omega
  rw [← ex]
  exact ⟨m i hi, by omega⟩

def slot (i : ℕ) := if i = 0 then 0 else i + 2

theorem slot_lt : slot i < slot j ↔ i < j := by
  unfold slot
  split <;> split <;> omega

theorem slots (i : ℕ) : i = 1 ∨ i = 2 ∨ ∃ j, i = slot j := by
  by_cases e : i = 0
  · exact Or.inr (Or.inr ⟨0, e⟩)
  by_cases h : 3 ≤ i
  · refine Or.inr (Or.inr ⟨i-2, ?_⟩)
    unfold slot
    split <;> omega
  omega

def addTwo (p : P) (i : ℕ) : ℕ :=
  if i = 1 then 1 else if i = 2 then 0 else p (i - 2) + 2

theorem add_slot (p : P) (i : ℕ) : addTwo p (slot i) = p i + 2 := by
  unfold slot addTwo
  split
  · subst i; rfl
  · rw [if_neg (by omega), if_neg (by omega), Nat.add_sub_cancel]

theorem add_bijective (p : P) : Function.Bijective (addTwo p) := by
  constructor
  · intro i j eq
    rcases slots i with rfl|rfl|⟨a,rfl⟩ <;> rcases slots j with rfl|rfl|⟨b,rfl⟩ <;>
      simp only [add_slot, show addTwo p 1 = 1 from rfl, show addTwo p 2 = 0 from rfl] at eq
    all_goals try omega
    exact congrArg slot (p.injective (by omega))
  · intro i
    match i with
    | 0 => exact ⟨2, rfl⟩
    | 1 => exact ⟨1, rfl⟩
    | i + 2 => exact ⟨slot (p.symm i), by rw [add_slot, Equiv.apply_symm_apply]⟩

noncomputable def extendP (p : P) : P := Equiv.ofBijective (addTwo p) (add_bijective p)

@[simp] theorem ex_one (p : P) : extendP p 1 = 1 := rfl
@[simp] theorem ex_two (p : P) : extendP p 2 = 0 := rfl
@[simp] theorem ex_slot (p : P) (i : ℕ) : extendP p (slot i) = p i + 2 := add_slot p i
theorem ex_zero (p : P) : extendP p 0 = p 0 + 2 := ex_slot p 0

theorem extend_inj : Function.Injective extendP := by
  intro p q e
  ext i
  have h := congrArg (fun u : P => u (slot i)) e
  simpa using h

theorem remove (one : p 1 = 1) (two : p 2 = 0) : ∃ q, extendP q = p := by
  have hn (j : ℕ) : 2 ≤ p (slot j) := by
    have h : slot j ≠ 1 ∧ slot j ≠ 2 := by unfold slot; split <;> omega
    have n := p.injective.ne h.1
    have m := p.injective.ne h.2
    omega
  let f (i : ℕ) := p (slot i) - 2
  have hb : Function.Bijective f := by
    constructor
    · intro a b e
      have h := hn a
      have h' := hn b
      unfold f at e
      have : slot a = slot b := p.injective (by omega)
      unfold slot at this
      split at this <;> split at this <;> omega
    · intro i
      obtain ⟨j,hj⟩ := p.surjective (i+2)
      rcases slots j with rfl|rfl|⟨a,rfl⟩
      · omega
      · omega
      · exact ⟨a, by unfold f; omega⟩
  refine ⟨Equiv.ofBijective f hb, ?_⟩
  ext i
  rcases slots i with rfl|rfl|⟨j,rfl⟩
  · exact one.symm
  · exact two.symm
  · rw [ex_slot]
    exact Nat.sub_add_cancel (hn j)

theorem keep : Inside (extendP p) (slot a) (slot b) (slot i) ↔ Inside p a b i := by
  simp only [Inside, slot_lt, ex_slot, Nat.add_lt_add_iff_right]

theorem restore (w : Inside (extendP p) a b (slot i)) :
    ∃ c d, a = slot c ∧ b = slot d ∧ Inside p c d i := by
  have ⟨ha,hb,vu,vw⟩ := w
  rw [ex_slot] at vu vw
  rcases slots a with rfl|rfl|⟨c,rfl⟩
  · rw [ex_one] at vw; omega
  · rw [ex_two] at vw; omega
  have : slot i = 0 ∨ 3 ≤ slot i := by unfold slot; split <;> omega
  rcases slots b with rfl|rfl|⟨d,rfl⟩
  · omega
  · omega
  exact ⟨c,d,rfl,rfl,keep.mp w⟩

theorem fresh (w : Inside (extendP p) a b 1) : b = 2 := by
  have h := w.2.2.1
  rw [ex_one] at h
  exact (extendP p).injective (by rw [ex_two]; omega)

theorem only (w : Inside (extendP p) a 2 i) : i = 1 := by
  have ⟨ha,hb,_⟩ := w
  omega

theorem ex_avoid : Avoid (extendP p) ↔ Avoid p := by
  constructor
  · intro h a b x y u v
    have e := h (keep.mpr u) (keep.mpr v)
    unfold slot at e
    split at e <;> split at e <;> omega
  · intro h a b x y u v
    have n (t : ℕ) (w : Inside (extendP p) a b t) : t ≠ 2 := by
      rintro rfl
      have := w.2.2.1
      rw [ex_two] at this
      omega
    rcases slots x with rfl|e|⟨i,rfl⟩
    · rw [fresh u] at v
      exact (only v).symm
    · exact (n x u e).elim
    rcases slots y with rfl|e|⟨j,rfl⟩
    · rw [fresh v] at u
      exact only u
    · exact (n y v e).elim
    obtain ⟨c,d,rfl,rfl,w⟩ := restore u
    exact congrArg slot (h w (keep.mp v))

theorem ex_mark : Mark (extendP p) (slot i) ↔ Mark p i := by
  constructor
  · rintro ⟨a,b,h⟩
    obtain ⟨c,d,_,_,w⟩ := restore h
    exact ⟨c,d,w⟩
  · rintro ⟨a,b,h⟩
    exact ⟨_,_,keep.mpr h⟩

theorem ex_size : Size (extendP p) (2*(k+1)+1) ↔ Size p (2*k+1) := by
  constructor
  · intro h i hi
    have t := h (slot i) (by unfold slot; split <;> omega)
    rw [ex_slot] at t
    unfold slot at t
    split at t <;> omega
  · intro h i hi
    have e : i = slot (i-2) := by unfold slot; split <;> omega
    conv_lhs => rw [e]
    rw [ex_slot, h (i-2) (by omega)]
    omega

theorem plenty (m : ∀ i, i < k → Mark p (2*i+1)) : AtLeast p k :=
  ⟨fun i => 2*i+1,m,by intros; dsimp; omega⟩

theorem ex_full : Full (extendP p) (k+1) ↔ Full p k := by
  constructor
  · intro h
    refine ⟨ex_size.mp h.1,ex_avoid.mp h.2.1,plenty ?_⟩
    intro i hi
    apply ex_mark.mp
    rw [show slot (2*i+1) = 2*(i+1)+1 by unfold slot; split <;> omega]
    exact (h.forced (by omega)).1
  · intro h
    refine ⟨ex_size.mpr h.1,ex_avoid.mpr h.2.1,plenty ?_⟩
    intro i hi
    cases i with
    | zero =>
      change Mark _ 1
      exact ⟨0,2, by unfold Inside; rw [ex_two, ex_one, ex_zero]; omega⟩
    | succ i =>
      rw [show 2*(i+1)+1 = slot (2*i+1) by unfold slot; split <;> omega]
      exact ex_mark.mpr (h.forced (by omega)).1

theorem Full.first (h : Full p (k+1)) : 1 < p 0 ∧ p 1 = 1 ∧ ∃ b, 1 < b ∧ p b = 0 := by
  have H : Mark p 1 ∧ p 1 = 1 := h.forced (i := 0) (by omega)
  obtain ⟨⟨a,b,ha,hb,lo,hi⟩,e⟩ := H
  have : a = 0 := by omega
  subst a
  exact ⟨by omega,e,b,hb,by omega⟩

theorem Full.fork (h : Full p (k+2)) : p 2 = 0 ↔ p 0 ≠ 2 := by
  have ⟨h0,h1,b,hb,hb0⟩ := h.first
  have H : Mark p 3 ∧ p 3 = 3 := h.forced (i := 1) (by omega)
  obtain ⟨⟨c,d,hc,_,_,ht⟩,h3⟩ := H
  constructor
  · intro h2 e
    have hh : c = 0 ∨ c = 1 ∨ c = 2 := by omega
    rcases hh with rfl|rfl|rfl <;> omega
  · intro ne
    have e : p 0 ≠ p 3 := p.injective.ne (by decide)
    have eb : b ≠ 3 := by rintro rfl; omega
    by_cases s : b = 2
    · subst b; exact hb0
    have bad : 1 = 3 := @h.2.1 0 b 1 3 (by unfold Inside; omega)
      (by unfold Inside; omega)
    omega

theorem Full.from_zero (h : Full p (k+1)) (hz : p 2 = 0) :
    ∃ q, Full q k ∧ extendP q = p := by
  obtain ⟨q,rfl⟩ := remove h.first.2.1 hz
  exact ⟨q,ex_full.mp h,rfl⟩

def Peak (k : ℕ) := { p : P // Full p k }

noncomputable def choose (k : ℕ) (c : Bool × Peak (k+1)) : Peak (k+2) :=
  match c with
  | (false,q) => ⟨extendP q.val, ex_full.mpr q.property⟩
  | (true,q) => ⟨(extendP q.val).symm, (ex_full.mpr q.property).flip⟩

theorem different (u v : Peak (k+1)) :
    choose k (false,u) ≠ choose k (true,v) := by
  intro h
  have e : extendP u.val = (extendP v.val).symm := congrArg Subtype.val h
  have t : extendP u.val 0 = 2 := by
    rw [e]
    exact (extendP v.val).injective (by rw [Equiv.apply_symm_apply,ex_two])
  exact (ex_full.mpr u.property).fork.mp (ex_two _) t

theorem fork_bijective (k : ℕ) : Function.Bijective (choose k) := by
  constructor
  · rintro ⟨b,u⟩ ⟨c,v⟩ h
    cases b <;> cases c
    · have e : extendP u.val = extendP v.val := congrArg Subtype.val h
      rw [show u = v from Subtype.ext (extend_inj e)]
    · exact (different u v h).elim
    · exact (different v u h.symm).elim
    · have e : (extendP u.val).symm = (extendP v.val).symm := congrArg Subtype.val h
      have ee := congrArg Equiv.symm e
      rw [show u = v from Subtype.ext (extend_inj ee)]
  · rintro ⟨p,h⟩
    by_cases e : p 0 = 2
    · obtain ⟨q,hq,eq⟩ := h.flip.from_zero (p.injective (by rw [Equiv.apply_symm_apply,e]))
      exact ⟨(true,⟨q,hq⟩),Subtype.ext (congrArg Equiv.symm eq)⟩
    · obtain ⟨q,hq,eq⟩ := h.from_zero (h.fork.mpr e)
      exact ⟨(false,⟨q,hq⟩),Subtype.ext eq⟩

theorem unit : Full (Equiv.refl ℕ) 0 := by
  refine ⟨fun _ _ => rfl, ?_, plenty (by intros; omega)⟩
  intro a b x y u _
  have h : b < x := u.2.2.1
  exact (h.asymm u.2.1).elim

theorem base : Nat.card (Peak 1) = 1 := by
  apply Nat.card_eq_one_iff_unique.mpr
  have h (q : Peak 1) : q.val = extendP (Equiv.refl ℕ) := by
    obtain ⟨_,_,b,hb,eb⟩ := q.property.first
    have : b = 2 := by
      by_contra! e
      have := q.property.1 b (by omega)
      omega
    subst b
    obtain ⟨p,hp,e⟩ := q.property.from_zero eb
    rw [← e]
    congr 1
    ext i
    change p i = i
    by_cases hi : i = 0
    · have := hp.1.bound (i := i) (by omega)
      omega
    exact hp.1 i (by omega)
  exact ⟨⟨fun a b => Subtype.ext ((h a).trans (h b).symm)⟩,⟨⟨_,ex_full.mpr unit⟩⟩⟩

theorem count (k : ℕ) : Nat.card (Peak (k+1)) = 2^k := by
  induction k with
  | zero => exact base
  | succ k ih =>
    rw [← Nat.card_congr (Equiv.ofBijective _ (fork_bijective k)), Nat.card_prod, ih,
      Nat.card_eq_fintype_card, Fintype.card_bool, pow_succ, Nat.mul_comm]

theorem attained (hn : 2*k + 1 ≤ n) : ∃ p, Size p n ∧ Avoid p ∧ AtLeast p k := by
  have ex : ∀ j, ∃ p, Full p j := by
    intro j
    induction j with
    | zero => exact ⟨_,unit⟩
    | succ j ih =>
      obtain ⟨p,h⟩ := ih
      exact ⟨_,ex_full.mpr h⟩
  obtain ⟨p,h⟩ := ex k
  exact ⟨p,fun i hi => h.1 i (by omega),h.2⟩

#print axioms maximum
#print axioms attained
#print axioms count

end Centres

import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Set.Finite.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Conversion
open Finset Fintype
open scoped Classical
noncomputable section

abbrev Agents (m k : ℕ) := Fin m ⊕ Fin k
abbrev Items (G : Type) (k : ℕ) := G ⊕ Fin k

variable {A G I : Type} [Fintype G] [Fintype A] [Fintype I] {m k B : ℕ}

def weight (w : G → ℕ) (B : ℕ) : Items G k → ℕ := Sum.elim w (fun _ => B)

def pile (v : I → ℕ) (o : I → A) (a : A) :=
  ∑ i, if o i = a then v i else 0

def Packing (m : ℕ) (w : G → ℕ) (B : ℕ) :=
  ∃ o : G → Fin m, ∀ a, pile w o a = B

structure Plan (I A : Type) where
  convert : Finset I
  owner : I → A
  share : I → A → ℝ
  split : Bool
  bonus : A → ℝ

def Legal (p : Plan I A) : Prop :=
  (∀ i ∈ p.convert, (∀ a, 0 ≤ p.share i a) ∧ ∑ a, p.share i a = 1) ∧
  (∀ a, 0 ≤ p.bonus a) ∧
  (if p.split then ∑ a, p.bonus a = 1/2
    else (∑ a, p.bonus a = 1) ∧ ∀ a, p.bonus a = 0 ∨ p.bonus a = 1)

def pay (v : I → ℕ) (p : Plan I A) (i : I) (a : A) : ℝ :=
  if i ∈ p.convert then 2 * (v i : ℝ) * p.share i a
  else if p.owner i = a then 4 * (v i : ℝ) else 0

def score (v : I → ℕ) (p : Plan I A) (a : A) : ℝ :=
  (∑ i, pay v p i a) + p.bonus a

def Fair (v : I → ℕ) (p : Plan I A) :=
  Legal p ∧ ∀ a b, score v p b ≤ score v p a

def cost (p : Plan I A) := p.convert.card + if p.split then 1 else 0

def loss2 (v : I → ℕ) (p : Plan I A) : ℕ :=
  4 * (∑ i ∈ p.convert, v i) + if p.split then 1 else 0

variable {w : G → ℕ} {v : I → ℕ} {p : Plan I A}

theorem total_weight (k : ℕ) (hw : ∑ g, w g = m*B) :
    ∑ i : Items G k, weight w B i = Fintype.card (Agents m k) * B := by
  simp [weight,hw,Nat.add_mul]

theorem pile_total (v : I → ℕ) (o : I → A) : ∑ a, pile v o a = ∑ i, v i := by
  unfold pile
  rw [sum_comm]
  simp

omit [Fintype A] in
theorem no_collision (pos : ∀ i, 0 < v i) {o : I → A} (hp : ∀ a, pile v o a = B)
    {i j : I} (hi : v i = B) (e : o i = o j) : i = j := by
  by_contra ne
  let f (x : I) := if o x = o j then v x else 0
  have a : ∑ x ∈ ({i,j} : Finset I), f x ≤ pile v o (o j) :=
    sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun _ _ _ => Nat.zero_le _)
  rw [sum_pair ne,hp] at a
  simp [f,e,hi] at a
  have := pos j
  omega

theorem unpad (pos : ∀ i, 0 < w i) (pb : 0 < B)
    (o : Items G k → Agents m k) (hp : ∀ a, pile (weight w B) o a = B) :
    Packing m w B := by
  let d (i : Fin k) := o (.inr i)
  have pv : ∀ i : Items G k, 0 < weight w B i := by
    rintro (i|i)
    · exact pos i
    · exact pb
  have hd : Function.Injective d := by
    intro i j he
    exact Sum.inr.inj (no_collision pv hp (i := .inr i) (j := .inr j) rfl he)
  let C := {a : Agents m k // a ∉ Set.range d}
  have hc : Fintype.card C = Fintype.card (Fin m) := by
    rw [show Fintype.card C = _ from
      Fintype.card_subtype_compl (fun a => a ∈ Set.range d)]
    change Fintype.card (Agents m k) - Fintype.card (Set.range d) = _
    rw [Set.card_range_of_injective hd]
    simp
  let e : C ≃ Fin m := Fintype.equivOfCardEq hc
  have leaves (g : G) : o (.inl g) ∉ Set.range d := by
    rintro ⟨i,hi⟩
    have := no_collision pv hp (i := .inr i) (j := .inl g) rfl hi
    contradiction
  let r (g : G) : C := ⟨o (.inl g),leaves g⟩
  refine ⟨fun i => e (r i), ?_⟩
  intro a
  obtain ⟨b,rfl⟩ := e.surjective a
  have h := hp b.val
  rw [pile,Fintype.sum_sum_type] at h
  have miss (i : Fin k) : o (.inr i) ≠ b.val := fun he => b.property ⟨i,he⟩
  simp only [miss,if_false,sum_const_zero,add_zero] at h
  rw [pile]
  refine Eq.trans ?_ h
  apply Finset.sum_congr rfl
  intro i _
  rw [e.injective.eq_iff,Subtype.ext_iff]
  rfl

omit [Fintype I] in
theorem bonus_limit (h : Legal p) : ∑ a, p.bonus a ≤ 1 := by
  have t := h.2.2
  split at t
  · rw [t]; norm_num
  · exact t.1.le

theorem total_pay (h : Legal p) (v : I → ℕ) :
    ∑ a, score v p a = 4 * (∑ i, (v i : ℝ)) -
      2 * (∑ i ∈ p.convert, (v i : ℝ)) + ∑ a, p.bonus a := by
  simp only [score,sum_add_distrib]
  congr 1
  have q (i : I) : (∑ a, pay v p i a) =
      4 * (v i : ℝ) - 2 * (if i ∈ p.convert then (v i : ℝ) else 0) := by
    by_cases t : i ∈ p.convert
    · simp only [pay,if_pos t,← mul_sum,(h.1 i t).2]
      ring
    · simp [pay,t]
  rw [sum_comm]
  simp_rw [q]
  rw [sum_sub_distrib,← mul_sum,← mul_sum,← sum_filter,filter_mem_eq_inter,univ_inter]

omit [Fintype A] in
theorem indiv (e : p.convert = ∅) (a : A) :
    score v p a = 4 * (pile v p.owner a : ℝ) + p.bonus a := by
  simp only [score,pile,pay,e,notMem_empty,if_false,Nat.cast_sum,Nat.cast_ite,Nat.cast_zero,
    mul_sum,mul_ite,mul_zero]

theorem rigid (pos : ∀ i, 0 < v i) (tot : ∑ i, v i = Fintype.card A * B)
    (h : Fair v p) {i : I} (top : v i = B) (un : i ∉ p.convert) :
    p.convert = ∅ ∧ ∀ a, pile v p.owner a = B := by
  have floor (a : A) : 4 * (B : ℝ) ≤ score v p a := by
    have nn (j : I) : 0 ≤ pay v p j (p.owner i) := by
      unfold pay
      split
      · rename_i t
        exact mul_nonneg (by positivity) ((h.1.1 _ t).1 _)
      split <;> positivity
    have u := single_le_sum (f := fun j => pay v p j (p.owner i))
      (fun j _ => nn j) (mem_univ i)
    have lo : 4 * (B : ℝ) = pay v p i (p.owner i) := by simp [pay,un,top]
    exact lo.le.trans (u.trans ((le_add_of_nonneg_right (h.1.2.1 _)).trans (h.2 a _)))
  have lim := bonus_limit h.1
  have ev : p.convert = ∅ := by
    by_contra ne
    obtain ⟨j,hj⟩ := nonempty_iff_ne_empty.mpr ne
    have g₁ : (1 : ℝ) ≤ v j := by exact_mod_cast pos j
    have g₂ := single_le_sum (f := fun i => (v i : ℝ)) (fun i _ => by positivity) hj
    have ge := sum_le_sum (fun a (_ : a ∈ (univ : Finset A)) => floor a)
    rw [total_pay h.1, ← Nat.cast_sum, tot, Nat.cast_mul, sum_const,card_univ,nsmul_eq_mul] at ge
    linarith
  have le (a : A) : B ≤ pile v p.owner a := by
    have bound := (single_le_sum (f := p.bonus) (fun j _ => h.1.2.1 j) (mem_univ a)).trans lim
    have f := floor a
    rw [indiv ev] at f
    by_contra! bad
    have d : (pile v p.owner a : ℝ) + 1 ≤ B := by exact_mod_cast bad
    linarith
  refine ⟨ev, fun a => Eq.symm ((sum_eq_sum_iff_of_le
    (fun j (_ : j ∈ (univ : Finset A)) => le j)).mp ?_ a (mem_univ a))⟩
  rw [pile_total,tot,sum_const,card_univ,smul_eq_mul]

theorem mandatory (hN : 1 < Fintype.card A) (h : Fair v p)
    (ev : p.convert = ∅) (hp : ∀ a, pile v p.owner a = B) : p.split = true := by
  have bt := h.1.2.2
  split at bt
  · assumption
  obtain ⟨hb,hv⟩ := bt
  have one : ∃ a, p.bonus a = 1 := by
    by_contra! e
    have z := sum_eq_zero (s := (univ : Finset A)) (f := p.bonus)
      (fun a _ => (hv a).resolve_right (e a))
    linarith
  obtain ⟨a,ha⟩ := one
  obtain ⟨b,hn⟩ := Fintype.exists_ne_of_one_lt_card hN a
  have l := h.2 b a
  rw [indiv ev,indiv ev,hp,hp,ha] at l
  have u := sum_le_sum_of_subset_of_nonneg (f := p.bonus)
    (subset_univ ({b,a} : Finset A)) (fun j _ _ => h.1.2.1 j)
  rw [sum_pair hn,ha,hb] at u
  linarith

theorem padded (hp : Packing m w B) (k : ℕ) :
    ∃ o : Items G k → Agents m k, ∀ a, pile (weight w B) o a = B := by
  obtain ⟨o,h⟩ := hp
  refine ⟨Sum.map o id,?_⟩
  rintro (a|b)
  · simp [pile,weight]
    refine Eq.trans ?_ (h a)
    unfold pile
    apply Finset.sum_congr rfl
    intro i _
    by_cases u : o i = a <;> simp [u]
  · simp [pile,weight]

theorem one_split (hp : Packing m w B) (hk : 2 ≤ k) :
    ∃ p : Plan (Items G k) (Agents m k),
      Fair (weight w B) p ∧ cost p = 1 ∧ loss2 (weight w B) p = 1 := by
  obtain ⟨o,h⟩ := padded hp k
  have n : 0 < Fintype.card (Agents m k) := by simp; omega
  have nn : 0 < (Fintype.card (Agents m k) : ℝ) := by exact_mod_cast n
  let p : Plan (Items G k) (Agents m k) :=
    ⟨∅,o,fun _ _ => 0,true,fun _ => 1/2/(Fintype.card (Agents m k) : ℝ)⟩
  have le : Legal p := by
    refine ⟨by simp [p],fun _ => by dsimp [p]; positivity,?_⟩
    simp only [p,if_true,sum_const,card_univ,nsmul_eq_mul]
    field_simp
  have hf (a b : Agents m k) : score (weight w B) p b ≤ score (weight w B) p a := by
    have ev : p.convert = ∅ := rfl
    rw [indiv ev,indiv ev]
    change 4 * (pile (weight w B) o b : ℝ) + _ ≤ 4 * (pile (weight w B) o a : ℝ) + _
    rw [h,h]
  exact ⟨p,⟨le,hf⟩,rfl,by simp [loss2,p]⟩

theorem gap (pos : ∀ g, 0 < w g) (pb : 0 < B) (hw : ∑ g, w g = m*B) (hk : 2 ≤ k)
    (q : Plan (Items G k) (Agents m k)) (hq : Fair (weight w B) q) :
    (Packing m w B ∧ cost q = 1 ∧ loss2 (weight w B) q = 1) ∨
    (k ≤ cost q ∧ 4*k*B ≤ loss2 (weight w B) q) := by
  by_cases all : ∀ j, (Sum.inr j : Items G k) ∈ q.convert
  · right
    let T := (univ : Finset (Fin k)).image (Sum.inr : Fin k → Items G k)
    have hs : T ⊆ q.convert := by
      intro z hz
      obtain ⟨j,_,rfl⟩ := mem_image.mp hz
      exact all j
    have hT : T.card = k := by
      unfold T
      rw [card_image_of_injective _ Sum.inr_injective,card_univ,Fintype.card_fin]
    have he : ∑ i ∈ T, weight w B i = k * B := by
      unfold T
      rw [sum_image (fun _ _ _ _ e => Sum.inr.inj e)]
      simp [weight]
    have ub : k*B ≤ ∑ i ∈ q.convert, weight w B i :=
      he.symm.le.trans (sum_le_sum_of_subset_of_nonneg hs (fun _ _ _ => Nat.zero_le _))
    have cu := card_le_card hs
    unfold cost loss2
    rw [Nat.mul_assoc]
    omega
  push Not at all
  obtain ⟨j,hj⟩ := all
  have pv : ∀ i : Items G k, 0 < weight w B i := by
    rintro (i|i)
    · exact pos i
    · exact pb
  obtain ⟨ev,hh⟩ := rigid pv (total_weight k hw) hq rfl hj
  have big : 1 < Fintype.card (Agents m k) := by simp; omega
  have hs := mandatory big hq ev hh
  exact Or.inl ⟨unpad pos pb q.owner hh,by simp [cost,ev,hs],by simp [loss2,ev,hs]⟩

theorem feasible (v : I → ℕ) (n : 0 < Fintype.card A) :
    ∃ p : Plan I A, Fair v p := by
  let N : ℝ := Fintype.card A
  have nn : 0 < N := by unfold N; exact_mod_cast n
  let p : Plan I A :=
    ⟨univ,fun _ => Classical.choice (Fintype.card_pos_iff.mp n),fun _ _ => 1/N,
      true,fun _ => 1/2/N⟩
  refine ⟨p,⟨?_,fun _ => by dsimp [p]; positivity,?_⟩,?_⟩
  · intro i _
    refine ⟨fun _ => by dsimp [p]; positivity,?_⟩
    simp only [p,sum_const,card_univ,nsmul_eq_mul]
    change N * (1/N) = 1
    field_simp
  · simp only [p,if_true,sum_const,card_univ,nsmul_eq_mul]
    change N * (1/2/N) = 1/2
    field_simp
  · intro a b
    simp only [score,p,pay,mem_univ,if_true,le_refl]

theorem decision (pos : ∀ g, 0 < w g) (pb : 0 < B) (hw : ∑ g, w g = m*B) (hk : 2 ≤ k) :
    Packing m w B ↔ ∃ q : Plan (Items G k) (Agents m k),
      Fair (weight w B) q ∧ cost q < k := by
  constructor
  · intro h
    obtain ⟨q,hq,e,_⟩ := one_split h hk
    exact ⟨q,hq,by omega⟩
  · rintro ⟨q,hq,e⟩
    exact ((gap pos pb hw hk q hq).resolve_right (fun h => e.not_ge h.1)).1

#print axioms feasible
#print axioms decision
#print axioms one_split
#print axioms gap

end
end Conversion

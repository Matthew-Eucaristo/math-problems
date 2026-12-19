import Mathlib.Combinatorics.SimpleGraph.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.SetTheory.Cardinal.Finite

open Finset

namespace Servers

variable {V : Type} (G : SimpleGraph V)

def two (D : Finset V) (x : V) : Prop :=
  ∃ u ∈ D, ∃ v ∈ D, G.Adj x u ∧ G.Adj x v ∧ u ≠ v

def served (D : Finset V) (f : V → Bool) (x : V) : Prop :=
  ∃ u ∈ D, ∃ v ∈ D, G.Adj x u ∧ G.Adj x v ∧ f u ≠ f v

def dominates (W D : Finset V) : Prop :=
  ∀ x ∈ W, x ∉ D → two G D x

def partition (W D : Finset V) : Prop :=
  ∃ f : V → Bool, (∃ u ∈ D, ∃ v ∈ D, f u ≠ f v) ∧
    ∀ x ∈ W, x ∉ D → served G D f x

def good (W : Finset V) : Prop :=
  ∀ D ⊆ W, dominates G W D → partition G W D

def edge (R S : Finset V) (a b : V) : Prop :=
  a ≠ b ∧ ∃ x ∈ R, G.Adj x a ∧ G.Adj x b ∧
    ∀ z ∈ S, G.Adj x z → z = a ∨ z = b

def proper (E : V → V → Prop) (U : Finset V) (f : V → Bool) : Prop :=
  ∀ a ∈ U, ∀ b ∈ U, E a b → f a ≠ f b

def agrees (E : V → V → Prop) (U : Finset V) : Prop :=
  ∀ f g : V → Bool, proper E U f → proper E U g →
    ∀ a ∈ U, ∀ b ∈ U, (f a = g a ↔ f b = g b)

theorem symmetric (R S : Finset V) {a b} (h : edge G R S a b) :
    edge G R S b a := by
  obtain ⟨h, x, hx, ha, hb, hrest⟩ := h
  exact ⟨Ne.symm h, x, hx, hb, ha, fun z hz he => (hrest z hz he).symm⟩

theorem flip {a b c d : Bool} (h : a ≠ b) (h' : c ≠ d) : (a = c ↔ b = d) := by
  cases a <;> cases b <;> cases c <;> cases d <;> simp_all

variable [DecidableEq V]

theorem extend {E : V → V → Prop} {U : Finset V} {u v : V}
    (h : agrees E U) (hu : u ∈ U) (e : E u v) : agrees E (insert v U) := by
  intro f g hf hg
  have sf : proper E U f :=
    fun a ha b hb => hf a (mem_insert_of_mem ha) b (mem_insert_of_mem hb)
  have sg : proper E U g :=
    fun a ha b hb => hg a (mem_insert_of_mem ha) b (mem_insert_of_mem hb)
  have aux : ∀ a ∈ insert v U, (f u = g u ↔ f a = g a) := by
    intro a ha
    rcases mem_insert.mp ha with rfl | ha
    · exact flip (hf u (mem_insert_of_mem hu) a (mem_insert_self ..) e)
        (hg u (mem_insert_of_mem hu) a (mem_insert_self ..) e)
    · exact h f g sf sg u hu a ha
  exact fun a ha b hb => (aux a ha).symm.trans (aux b hb)

theorem pivot (R S : Finset V) (hn : S.Nonempty) :
    ∃ v ∈ S, ∃ U ⊆ S.erase v, agrees (edge G R S) U ∧
      ∀ t ∈ S, edge G R S v t → t ∈ U := by
  classical
  by_cases h : ∃ a ∈ S, ∃ b ∈ S, edge G R S a b
  · obtain ⟨a, ha, b, hb, hab⟩ := h
    let F := S.powerset.filter fun U =>
      agrees (edge G R S) U ∧ ∃ v ∈ S, v ∉ U ∧ ∃ u ∈ U, edge G R S u v
    have hn' : F.Nonempty := by
      refine ⟨{a}, mem_filter.mpr ⟨mem_powerset.mpr (singleton_subset_iff.mpr ha), ?_,
        b, hb, ?_, a, mem_singleton_self _, hab⟩⟩
      · intro f g _ _ c hc d hd
        rw [mem_singleton.mp hc, mem_singleton.mp hd]
      · exact fun hba => hab.1 (mem_singleton.mp hba).symm
    obtain ⟨U, hU, hmax⟩ := exists_max_image F card hn'
    obtain ⟨hsub, hsync, v, hv, hnv, u, hu, huv⟩ := mem_filter.mp hU
    have hs := mem_powerset.mp hsub
    refine ⟨v, hv, U, ?_, hsync, ?_⟩
    · intro t ht
      exact mem_erase.mpr ⟨fun e => hnv (e ▸ ht), hs ht⟩
    · intro t ht hvt
      by_contra hnt
      have h' : insert v U ∈ F := mem_filter.mpr ⟨mem_powerset.mpr
        (insert_subset hv hs), extend hsync hu huv, t, ht,
        fun e => (mem_insert.mp e).elim (Ne.symm hvt.1) hnt, v, mem_insert_self .., hvt⟩
      have hle := hmax _ h'
      rw [card_insert_of_notMem hnv] at hle
      omega
  · obtain ⟨v,hv⟩ := hn
    refine ⟨v,hv,∅,empty_subset _, ?_,fun t ht e => (h ⟨v,hv,t,ht,e⟩).elim⟩
    intro f g _ _ a ha
    simp at ha

omit [DecidableEq V] in
theorem only_pair (R S T : Finset V) (f : V → Bool) {a b}
    (e : edge G R S a b) (ha : a ∈ T) (hb : b ∈ T) (hs : T ⊆ S)
    (h : ∀ x ∈ R, two G T x → served G T f x) : f a ≠ f b := by
  obtain ⟨hne,x,hx,hxa,hxb,rest⟩ := e
  obtain ⟨p,hp,q,hq,hxp,hxq,hpq⟩ := h x hx ⟨a,ha,b,hb,hxa,hxb,hne⟩
  intro heq
  rcases rest p (hs hp) hxp with rfl | rfl <;>
    rcases rest q (hs hq) hxq with hq' | hq' <;> simp_all

def test (R S : Finset V) : Prop := ∃ f, proper (edge G R S) S f

theorem balanced (R S : Finset V) (h : ∀ T ⊆ S, test G R T) :
    ∃ f, ∀ x ∈ R, two G S x → served G S f x := by
  classical
  induction S using strongInductionOn with
  | _ S ih =>
    by_cases hn : S.Nonempty
    case neg =>
      refine ⟨fun _ => false,fun x _ ht => ?_⟩
      exact (hn ⟨ht.choose,ht.choose_spec.1⟩).elim
    obtain ⟨v,hv,U,hU,hsync,near⟩ := pivot G R S hn
    have sub := erase_subset v S
    obtain ⟨f,hf⟩ := ih _ (erase_ssubset hv) (fun T ht => h T (Subset.trans ht sub))
    obtain ⟨b,hb⟩ := h S (Subset.refl _)
    have hfU : proper (edge G R S) U f :=
      fun _ hp _ hq e => only_pair G R S _ f e (hU hp) (hU hq) sub hf
    have hbU : proper (edge G R S) U b :=
      fun a ha c hc => hb a (sub (hU ha)) c (sub (hU hc))
    have can : ∃ t : Bool, ∀ p ∈ S, edge G R S v p → t ≠ f p := by
      by_cases hn' : ∃ p ∈ S, edge G R S v p
      · obtain ⟨p,hp,ep⟩ := hn'
        refine ⟨!(f p), fun q hq eq => ?_⟩
        have same := hsync f b hfU hbU p (near p hp ep) q (near q hq eq)
        have e₁ := hb v hv p hp ep
        have e₂ := hb v hv q hq eq
        revert same e₁ e₂
        generalize f p = a, f q = c, b p = i, b q = j, b v = k
        decide +revert
      · exact ⟨false, fun p hp ep => (hn' ⟨p,hp,ep⟩).elim⟩
    obtain ⟨t,ht⟩ := can
    let g := fun w => if w = v then t else f w
    have old : ∀ p ∈ S.erase v, g p = f p :=
      fun p hp => if_neg (mem_erase.mp hp).1
    refine ⟨g,fun x hx htwo => ?_⟩
    by_cases hr : two G (S.erase v) x
    · obtain ⟨a,ha,c,hc,hxa,hxc,hne⟩ := hf x hx hr
      exact ⟨a,sub ha,c,sub hc,hxa,hxc,by rwa [old a ha,old c hc]⟩
    · have pair : ∃ p ∈ S.erase v, G.Adj x v ∧ G.Adj x p := by
        obtain ⟨a,ha,c,hc,hxa,hxc,hne⟩ := htwo
        by_cases e : a = v
        · subst a
          exact ⟨c,mem_erase.mpr ⟨hne.symm,hc⟩,hxa,hxc⟩
        by_cases e' : c = v
        · subst c
          exact ⟨a,mem_erase.mpr ⟨e,ha⟩,hxc,hxa⟩
        exact (hr ⟨a,mem_erase.mpr ⟨e,ha⟩,c,mem_erase.mpr ⟨e',hc⟩,hxa,hxc,hne⟩).elim
      obtain ⟨p,hp,hxv,hxp⟩ := pair
      have e : edge G R S v p := by
        refine ⟨(mem_erase.mp hp).1.symm,x,hx,hxv,hxp,fun z hz hxz => ?_⟩
        by_cases he : z = v
        · exact Or.inl he
        right
        by_contra hzp
        exact hr ⟨z,mem_erase.mpr ⟨he,hz⟩,p,hp,hxz,hxp,hzp⟩
      exact ⟨v,hv,p,sub hp,hxv,hxp,by
        rw [old p hp,show g v = t from if_pos rfl]
        exact ht p (sub hp) e⟩

theorem partition_iff (W D : Finset V) (hn : 1 < W.card) :
    partition G W D ↔ ∃ f, ∀ x ∈ W, x ∉ D → served G D f x := by
  constructor
  · rintro ⟨f,_,h⟩
    exact ⟨f,h⟩
  · rintro ⟨f,h⟩
    by_cases hall : W ⊆ D
    · obtain ⟨a,ha,b,hb,hab⟩ := one_lt_card.mp hn
      refine ⟨fun x => decide (x = b), ⟨a,hall ha,b,hall hb,?_⟩,
        fun x hx ho => (ho (hall hx)).elim⟩
      simp [hab]
    · obtain ⟨x,hx,ho⟩ := not_subset.mp hall
      obtain ⟨a,ha,b,hb,_,_,hne⟩ := h x hx ho
      exact ⟨f,⟨a,ha,b,hb,hne⟩,h⟩

theorem hereditary (W : Finset V) :
    (∀ A ⊆ W, 1 < A.card → good G A) ↔
      ∀ S ⊆ W, test G (W \ S) S := by
  classical
  constructor
  · intro h S hs
    let R := (W \ S).filter (two G S)
    by_cases hsz : 1 < S.card
    · have hr : S ⊆ S ∪ R := subset_union_left
      have hsub : S ∪ R ⊆ W :=
        union_subset hs (Subset.trans (filter_subset ..) sdiff_subset)
      have hdom : dominates G (S ∪ R) S := by
        intro x hx ho
        exact (mem_filter.mp ((mem_union.mp hx).resolve_left ho)).2
      obtain ⟨f,_,hf⟩ := h _ hsub (lt_of_lt_of_le hsz (card_le_card hr)) S hr hdom
      refine ⟨f,fun a ha b hb e => ?_⟩
      obtain ⟨hne,x,hx,hxa,hxb,rest⟩ := e
      have hx' : x ∈ R := mem_filter.mpr ⟨hx,a,ha,b,hb,hxa,hxb,hne⟩
      refine only_pair G R S S f ⟨hne,x,hx',hxa,hxb,rest⟩ ha hb (Subset.refl _) ?_
      exact fun z hz _ => hf z (mem_union_right _ hz) (mem_sdiff.mp (mem_filter.mp hz).1).2
    · exact ⟨fun _ => false, fun a ha b hb e =>
        (e.1 (card_le_one.mp (le_of_not_gt hsz) a ha b hb)).elim⟩
  · intro h A hA hn D hD hdom
    apply (partition_iff G A D hn).mpr
    have allTests : ∀ S ⊆ D, test G (A \ D) S := by
      intro S hs
      obtain ⟨f,hf⟩ := h S (Subset.trans hs (Subset.trans hD hA))
      refine ⟨f, fun a ha b hb e => hf a ha b hb ?_⟩
      obtain ⟨hne,x,hx,rest⟩ := e
      obtain ⟨h₁,h₂⟩ := mem_sdiff.mp hx
      exact ⟨hne,x,mem_sdiff.mpr ⟨hA h₁,fun ht => h₂ (hs ht)⟩,rest⟩
    obtain ⟨f,hf⟩ := balanced G _ D allTests
    exact ⟨f,fun x hx ho => hf x (mem_sdiff.mpr ⟨hx,ho⟩) (hdom x hx ho)⟩

#print axioms hereditary

def merge (D : Finset V) (x : V) (E : V → V → Prop) (a b : V) : Prop :=
  E a b ∨ (a ∈ D ∧ b ∈ D ∧ G.Adj x a ∧ G.Adj x b)

noncomputable def count (D : Finset V) : (V → V → Prop) → List V → ℕ
  | E, [] => 2 ^ Nat.card (Quot E)
  | E, x :: xs => count D E xs - count D (merge G D x E) xs

def constantOn (E : V → V → Prop) (f : V → Bool) : Prop :=
  ∀ i j, E i j → f i = f j

def liftEquiv (E : V → V → Prop) :
    {f : V → Bool // constantOn E f} ≃ (Quot E → Bool) where
  toFun f := Quot.lift f.1 (fun {i j} hij => f.2 i j hij)
  invFun g := ⟨fun i => g (Quot.mk E i), fun i j h => congrArg g (Quot.sound h)⟩
  left_inv _ := rfl
  right_inv g := by
    funext q
    exact Quot.inductionOn q fun _ => rfl

omit [DecidableEq V] in
theorem merge_rule (D : Finset V) (x : V) (E : V → V → Prop) (f : V → Bool) :
    constantOn (merge G D x E) f ↔ constantOn E f ∧ ¬served G D f x := by
  constructor
  · intro h
    refine ⟨fun i j he => h i j (.inl he), ?_⟩
    rintro ⟨a,ha,b,hb,hxa,hxb,hne⟩
    exact hne (h a b (.inr ⟨ha,hb,hxa,hxb⟩))
  · rintro ⟨h,hn⟩ i j (e | ⟨hi,hj,hxi,hxj⟩)
    · exact h i j e
    · by_contra ne
      exact hn ⟨i,hi,j,hj,hxi,hxj,ne⟩

variable [Fintype V]

open scoped Classical in
noncomputable def solutions (D : Finset V) (E : V → V → Prop) (xs : List V) :=
  univ.filter fun f : V → Bool => constantOn E f ∧ ∀ x ∈ xs, served G D f x

theorem evaluate (D : Finset V) (E : V → V → Prop) (xs : List V) :
    count G D E xs = (solutions G D E xs).card := by
  classical
  induction xs generalizing E with
  | nil =>
    have h := Nat.card_congr (liftEquiv E)
    rw [Nat.card_fun,Nat.card_eq_fintype_card (α := Bool), Fintype.card_bool,
      Nat.card_eq_fintype_card, Fintype.card_subtype] at h
    rw [count, ← h]
    simp [solutions]
  | cons x xs ih =>
    have h := card_filter_add_card_filter_not (s := solutions G D E xs)
      (fun f => served G D f x)
    have h₁ : (solutions G D E xs).filter (fun f => served G D f x) =
        solutions G D E (x :: xs) := by
      ext f
      simp [solutions,and_comm,and_left_comm]
    have h₂ : (solutions G D E xs).filter (fun f => ¬served G D f x) =
        solutions G D (merge G D x E) xs := by
      ext f
      simp [solutions,merge_rule,and_assoc,and_comm,and_left_comm]
    rw [h₁,h₂] at h
    rw [count,ih,ih]
    omega

theorem criterion (W : Finset V) (hn : 1 < W.card) :
    good G W ↔ ∀ D ⊆ W, dominates G W D →
      0 < count G D (fun _ _ => False) (W \ D).toList := by
  classical
  unfold good
  refine forall_congr' fun D => forall_congr' fun _ => forall_congr' fun _ => ?_
  rw [partition_iff G W D hn,evaluate,card_pos]
  simp only [solutions,Finset.Nonempty,mem_filter,mem_univ,true_and,constantOn,
    false_implies,implies_true,mem_toList,mem_sdiff,and_imp]

#print axioms criterion
end Servers

import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Range
import Mathlib.Data.Finset.Image
import Mathlib.Data.Finset.Powerset
import Mathlib.Order.Interval.Finset.Nat

open Finset
namespace Symmetry
open scoped Classical
noncomputable section

abbrev NSet := ℕ → Prop

structure Numerical (S : NSet) (F : ℕ) : Prop where
  zero : S 0
  gap : ¬S F
  tail : ∀ n, F < n → S n

structure SG (S : NSet) (F : ℕ) : Prop extends Numerical S F where
  add : ∀ a b, S a → S b → S (a+b)

structure Symmetric (S : NSet) (F : ℕ) : Prop extends Numerical S F where
  mirror : ∀ i, i ≤ F → (S i ↔ ¬ S (F-i))

def PF (S : NSet) (i : ℕ) :=
  ¬ S i ∧ ∀ x, 0 < x → S x → S (i+x)

def gaps (S : NSet) (F : ℕ) := (range (F+1)).filter (fun x => ¬S x)
def pseudo (S : NSet) (F : ℕ) := (range (F+1)).filter (PF S)

def Almost (S : NSet) (F : ℕ) :=
  SG S F ∧ 2*(gaps S F).card = F + (pseudo S F).card

def kept (S : NSet) (n : ℕ) := (range n).filter (fun x => ¬PF S x)
def rank (S : NSet) (n : ℕ) := (kept S n).card

def Phi (S : NSet) (F : ℕ) (T : NSet) (f : ℕ) :=
  rank S F = f ∧ ∀ y, T y ↔ f < y ∨ ∃ x, x < F ∧ S x ∧ rank S x = y

def Image (T : NSet) (f : ℕ) :=
  ∃ F S, Almost S F ∧ Phi S F T f

variable {S T : NSet} {F f x y : ℕ}

theorem retained (h : S x) : ¬ PF S x := fun q => q.1 h

theorem keep : x ∈ kept S y ↔ x < y ∧ ¬PF S x := by simp [kept]

theorem monotone (S : NSet) (h : x ≤ y) : rank S x ≤ rank S y := by
  apply card_le_card
  intro i hi
  exact keep.mpr ⟨lt_of_lt_of_le (keep.mp hi).1 h,(keep.mp hi).2⟩

theorem hits (h : y < rank S F) : ∃ j, j < F ∧ ¬PF S j ∧ rank S j = y := by
  induction F with
  | zero => simp [rank,kept] at h
  | succ F ih =>
    by_cases p : PF S F
    · exact (ih (by simpa [rank,kept,range_add_one,filter_insert,p] using h)).imp
        fun j hj => ⟨Nat.lt_succ_of_lt hj.1,hj.2⟩
    have e : rank S (F+1) = rank S F + 1 := by
      simp [rank,kept,range_add_one,filter_insert,p]
    by_cases lt : y < rank S F
    · obtain ⟨j,hj,hp,eq⟩ := ih lt
      exact ⟨j,by omega,hp,eq⟩
    exact ⟨F,by omega,p,by omega⟩

theorem distance (g : SG S F) (sx : S x) (pos : 0 < x) :
    F - x ≤ rank S F := by
  let D := Icc 1 (F-x)
  let m := fun i => if S i ∨ PF S i then i+x else i
  have mem {i} (hi : i ∈ D) : 1 ≤ i ∧ i ≤ F-x := mem_Icc.mp hi
  have toS {i} (h : S i ∨ PF S i) : S (i+x) :=
    h.elim (fun t => g.add i x t sx) (fun t => t.2 x pos sx)
  have sub : D.image m ⊆ kept S F := by
    intro y hy
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hy
    have := mem hi
    apply keep.mpr
    unfold m
    split
    · rename_i h
      have e := toS h
      have ne : i+x ≠ F := by rintro rfl; exact g.gap e
      exact ⟨by omega,retained e⟩
    · rename_i h
      exact ⟨by omega,fun p => h (Or.inr p)⟩
  have inj : Set.InjOn m D := by
    intro i _ j _ he
    unfold m at he
    split at he <;> split at he
    · omega
    · rename_i h q
      exact (q (Or.inl (he ▸ toS h))).elim
    · rename_i q h
      exact (q (Or.inl (he.symm ▸ toS h))).elim
    · exact he
  have a := card_le_card sub
  rw [card_image_of_injOn inj,show D = Icc 1 (F-x) from rfl,Nat.card_Icc] at a
  simpa [rank] using a

theorem no_small_pf (t : Symmetric T f) (h : x < f) : ¬PF T x := by
  intro p
  have z : T (f-x) := by
    by_contra q
    exact p.1 ((t.mirror x h.le).mpr q)
  exact t.gap (by simpa [Nat.add_sub_of_le h.le] using p.2 (f-x) (by omega) z)

theorem count_gaps (t : Symmetric T f) : 2 * (gaps T f).card = f + 1 := by
  let D := (range (f+1)).filter T
  have e : D.card = (gaps T f).card := by
    apply card_bij' (fun i _ => f-i) (fun i _ => f-i)
    · intro i hi
      obtain ⟨ll,ti⟩ := mem_filter.mp hi
      have ii := mem_range.mp ll
      exact mem_filter.mpr ⟨mem_range.mpr (by omega),(t.mirror i (by omega)).mp ti⟩
    · intro i hi
      obtain ⟨ll,ti⟩ := mem_filter.mp hi
      have ii := mem_range.mp ll
      exact mem_filter.mpr ⟨mem_range.mpr (by omega),(t.mirror _ (by omega)).mpr
        (by rwa [Nat.sub_sub_self (by omega)])⟩
    · intro i hi
      have := mem_range.mp (mem_filter.mp hi).1
      omega
    · intro i hi
      have := mem_range.mp (mem_filter.mp hi).1
      omega
  have h : D.card + (gaps T f).card = f + 1 :=
    (card_filter_add_card_filter_not (s := range (f+1)) T).trans (card_range _)
  omega

theorem fixed (t : Symmetric T f) (u : SG T f) : Almost T f ∧ Phi T f T f := by
  have eq (i : ℕ) (hi : i ≤ f) : rank T i = i := by
    have e : kept T i = range i := by
      ext j
      rw [keep,mem_range]
      exact ⟨And.left,fun h => ⟨h,no_small_pf t (by omega)⟩⟩
    rw [rank,e,card_range]
  have p : pseudo T f = {f} := by
    ext i
    rw [pseudo,mem_filter,mem_range,mem_singleton]
    constructor
    · rintro ⟨li,pf⟩
      by_contra ne
      exact no_small_pf t (by omega : i < f) pf
    · rintro rfl
      exact ⟨by omega,t.gap,fun n hn _ => t.tail _ (by omega)⟩
  refine ⟨⟨u,by rw [p,card_singleton,count_gaps t]⟩,eq _ le_rfl,?_⟩
  intro y
  constructor
  · intro hy
    by_cases e : f < y
    · exact Or.inl e
    have : y ≠ f := by rintro rfl; exact t.gap hy
    exact Or.inr ⟨y,by omega,hy,eq y (by omega)⟩
  · rintro (e|⟨x,hx,tx,rfl⟩)
    · exact t.tail _ e
    · rwa [eq _ hx.le]

theorem high (g : SG S F) (p : Phi S F T f) (big : 2*f < F) (sx : S x)
    (pos : 0 < x) : 2*f < 2*x ∧ F < 2*x := by
  have d := distance g sx pos
  rw [p.1] at d
  omega

theorem closes (t : Symmetric T f) (g : SG S F) (p : Phi S F T f) (big : 2*f < F) :
    SG T f := by
  have upper (y : ℕ) (hy : T y) (pos : 0 < y) : f < y+y := by
    by_contra! bad
    obtain e | ⟨x,xf,sx,r⟩ := (p.2 y).mp hy
    · omega
    have xp : 0 < x := by
      by_contra! hn
      have hh : x = 0 := by omega
      simp [hh,rank,kept] at r
      omega
    have miss := (t.mirror y (by omega)).mp hy
    obtain ⟨j,jf,kj,rj⟩ := hits (S := S) (F := F) (y := f-y) (by rw [p.1]; omega)
    have jl : x ≤ j := by
      by_contra! hn
      have more : rank S j < rank S x := by
        apply card_lt_card
        refine ⟨?_,fun he => ?_⟩
        · intro i hi
          obtain ⟨li,np⟩ := keep.mp hi
          exact keep.mpr ⟨by omega,np⟩
        · exact (lt_irrefl j) (keep.mp (he (keep.mpr ⟨hn,kj⟩))).1
      omega
    have gap : ¬ S j := fun sj => miss ((p.2 _).mpr (Or.inr ⟨j,jf,sj,rj⟩))
    refine kj ⟨gap,fun z hz sz => g.tail _ ?_⟩
    have := high g p big sx xp
    have := high g p big sz hz
    omega
  refine ⟨t.toNumerical,?_⟩
  intro a b ha hb
  by_cases h1 : a = 0
  · simpa [h1] using hb
  by_cases h2 : b = 0
  · simpa [h2] using ha
  have := upper a ha (by omega)
  have := upper b hb (by omega)
  exact t.tail _ (by omega)

theorem criterion (t : Symmetric T f) :
    Image T f ↔ ∃ F ≤ 2*f, ∃ S, Almost S F ∧ Phi S F T f := by
  constructor
  · rintro ⟨F,S,h,p⟩
    by_cases le : F ≤ 2*f
    · exact ⟨F,le,S,h,p⟩
    exact ⟨f,by omega,T,fixed t (closes t h.1 p (by omega))⟩
  · rintro ⟨F,_,S,h,p⟩
    exact ⟨F,S,h,p⟩


def fromWord (F : ℕ) (A : Finset ℕ) : NSet := fun x => x ∈ A ∨ F < x

theorem finite_test (t : Symmetric T f) :
    Image T f ↔ ∃ F ∈ Icc 1 (2*f), ∃ A ∈ (range F).powerset,
      Almost (fromWord F A) F ∧ Phi (fromWord F A) F T f := by
  rw [criterion t]
  constructor
  · rintro ⟨F,le,S,h,p⟩
    have hn : F ≠ 0 := by rintro rfl; exact h.1.gap h.1.zero
    let A := (range F).filter S
    have e : fromWord F A = S := by
      funext i
      apply propext
      simp only [fromWord,A,mem_filter,mem_range]
      constructor
      · rintro (⟨_,hi⟩|hi)
        · exact hi
        · exact h.1.tail _ hi
      · intro hi
        have ne : i ≠ F := by rintro rfl; exact h.1.gap hi
        exact (lt_or_gt_of_ne ne).imp_left fun l => ⟨l,hi⟩
    exact ⟨F,mem_Icc.mpr ⟨by omega,le⟩,A,mem_powerset.mpr (filter_subset _ _),by rwa [e],
      by rwa [e]⟩
  · rintro ⟨F,hF,A,_,a,p⟩
    exact ⟨F,(mem_Icc.mp hF).2,_,a,p⟩

theorem rank_bound (g : SG S F) (sx : S x) (xp : 0 < x) (xf : x < F) :
    2 ≤ rank S x := by
  by_contra! le
  have special : ∀ i, 0 < i → i < x → PF S i := by
    intro i hi lt
    by_contra np
    have c : 1 < (kept S x).card := one_lt_card.mpr
      ⟨0,keep.mpr ⟨xp,retained g.zero⟩,i,keep.mpr ⟨lt,np⟩,hi.ne⟩
    unfold rank at le
    omega
  have all (n : ℕ) : x ≤ n → S n := by
    induction n using Nat.strong_induction_on with
    | h n ih =>
      intro le
      by_cases eq : n = x
      · rwa [eq]
      rw [show n = n - x + x from (Nat.sub_add_cancel le).symm]
      by_cases small : n - x < x
      · exact (special _ (by omega) small).2 x xp sx
      exact g.add _ _ (ih (n-x) (by omega) (by omega)) sx
  exact g.gap (all F xf.le)

theorem misses_one (t : Symmetric T f) (im : Image T f) : ¬T 1 := by
  obtain ⟨F,S,h,p⟩ := im
  intro hy
  obtain e|⟨x,xf,sx,r⟩ := (p.2 1).mp hy
  · have n : f ≠ 0 := by rintro rfl; exact t.gap t.zero
    omega
  have xp : 0 < x := by
    by_contra! e
    simp [show x = 0 by omega,rank,kept] at r
  have := rank_bound h.1 sx xp xf
  omega

theorem obstruction (f : ℕ) (hf : 3 ≤ f) (odd : f % 2 = 1) :
    ∃ T, Symmetric T f ∧ ¬ Image T f := by
  let T : NSet := fun x => 2*x < f ∨ f < x
  have t : Symmetric T f := by
    refine ⟨⟨?_,?_,?_⟩,?_⟩ <;> unfold T <;> intros <;> omega
  exact ⟨T,t,fun h => misses_one t h (by unfold T; omega)⟩

#print axioms distance
#print axioms criterion
#print axioms finite_test
#print axioms misses_one
#print axioms obstruction

end
end Symmetry

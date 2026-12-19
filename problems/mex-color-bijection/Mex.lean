import Mathlib.Combinatorics.Enumerative.Partition.Basic
import Mathlib.Data.Finset.Sort
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.Logic.Equiv.Option
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
noncomputable section

namespace Marked
variable {n d : ℕ}

def mex (p : n.Partition) := Nat.find (show ∃ j : ℕ, j+1 ∉ p.parts from
  ⟨n, fun h => by have := Nat.Partition.le_of_mem_parts h; omega⟩) + 1

lemma mex_pos (p : n.Partition) : 0 < mex p := by unfold mex; omega

lemma mex_bound (p : n.Partition) : mex p ≤ n+1 :=
  Nat.add_le_add_right (Nat.find_min' _ (fun h => by
    have := Nat.Partition.le_of_mem_parts h
    omega)) 1

def stair (d : ℕ) : Multiset ℕ := (Icc 1 d).val

lemma has (p : n.Partition) : d < mex p ↔ stair d ≤ p.parts := by
  have h : ∃ j : ℕ, j+1 ∉ p.parts :=
    ⟨n, fun h => by have := Nat.Partition.le_of_mem_parts h; omega⟩
  have step (m : ℕ) : m ∈ stair d ↔ 1 ≤ m ∧ m ≤ d := by simp [stair]
  change d < Nat.find h + 1 ↔ _
  constructor
  · intro hd
    apply Multiset.le_iff_subset (show (stair d).Nodup from (Icc 1 d).nodup) |>.mpr
    intro m hm
    have hm' := (step m).mp hm
    by_contra he
    have := Nat.find_min' h (m:=m-1) (by simpa [Nat.sub_add_cancel hm'.1] using he)
    omega
  · intro hd
    by_contra he
    exact Nat.find_spec h (Multiset.subset_of_le hd ((step _).mpr (by omega)))

def tri (d : ℕ) := ∑ x ∈ range (d+1), x

lemma stair_sum (d : ℕ) : (stair d).sum = tri d := by
  have he : Icc 1 d = (range (d+1)).erase 0 := by
    ext j
    simp
    omega
  rw [stair, sum_val, he, tri]
  simpa using add_sum_erase (range (d+1)) id (by simp : 0 ∈ range (d+1))

abbrev Above (n d : ℕ) := {p : n.Partition // d < mex p}
abbrev Pad (n d : ℕ) :=
  {l : Multiset ℕ // l.card = n+d+1 ∧ l.sum + tri d = n}


def trim (x : Multiset ℕ) := x.filter (· ≠ 0)

lemma trim_sum (x : Multiset ℕ) : (trim x).sum = x.sum :=
  (Nat.Partition.ofSums _ x rfl).parts_sum

lemma short (x : Multiset ℕ) (h : 0 ∉ x) : x.card ≤ x.sum := by
  induction x using Multiset.induction_on with
  | empty => simp
  | @cons a x ih =>
    simp only [Multiset.card_cons, Multiset.sum_cons]
    simp only [Multiset.mem_cons, not_or] at h
    specialize ih h.2
    omega

def pad (L : ℕ) (x : Multiset ℕ) := x + Multiset.replicate (L-x.card) 0

lemma trim_pad (L : ℕ) (x : Multiset ℕ) (h : 0 ∉ x) : trim (pad L x) = x := by
  ext m
  by_cases e : m = 0
  · simp [trim, e, h]
  · simp [trim, pad, e, Multiset.count_replicate, Ne.symm e]

lemma pad_trim (x : Multiset ℕ) : pad x.card (trim x) = x := by
  have t := Multiset.filter_add_not (· ≠ 0) x
  have e : trim x + Multiset.replicate (x.count 0) 0 = x := by
    rw [← Multiset.filter_eq]
    simpa [trim, eq_comm] using t
  have c := congrArg Multiset.card e
  simp only [Multiset.card_add, Multiset.card_replicate] at c
  rw [pad,show x.card - (trim x).card = x.count 0 by omega,e]

def strip (x : Above n d) : Pad n d := by
  let y := x.val.parts - stair d
  have sub : y + stair d = x.val.parts := Multiset.sub_add_cancel (has x.val |>.mp x.property)
  have wt : y.sum + tri d = n := by
    rw [← stair_sum, ← Multiset.sum_add, sub, x.val.parts_sum]
  have pos : 0 ∉ y := fun h => by
    have e : 0 ∈ x.val.parts := sub ▸ Multiset.mem_add.mpr (.inl h)
    exact (Nat.lt_irrefl _) (x.val.parts_pos e)
  have c := short y pos
  exact ⟨pad (n+d+1) y, by simp [pad]; omega, by simpa [pad] using wt⟩

def restore (x : Pad n d) : Above n d := by
  let p : n.Partition := ⟨trim x.val + stair d, by
    intro i h
    rcases Multiset.mem_add.mp h with h|h
    · exact Nat.pos_of_ne_zero (Multiset.mem_filter.mp h).2
    · exact (mem_Icc.mp (show i ∈ Icc 1 d from h)).1,
    by rw [Multiset.sum_add, trim_sum, stair_sum, x.property.2]⟩
  exact ⟨p, (has p).mpr (Multiset.le_add_left _ _)⟩

def removal (n d : ℕ) : Above n d ≃ Pad n d where
  toFun := strip
  invFun := restore
  left_inv x := by
    apply Subtype.ext
    apply Nat.Partition.ext
    change trim (pad _ (x.val.parts - stair d)) + stair d = _
    rw [trim_pad, Multiset.sub_add_cancel ((has _).mp x.property)]
    exact fun h => (Nat.lt_irrefl _) (x.val.parts_pos (Multiset.subset_of_le (Multiset.sub_le_self _ _) h))
  right_inv x := by
    apply Subtype.ext
    change pad (n+d+1) (trim x.val + stair d - stair d) = x.val
    rw [Multiset.add_sub_cancel_right]
    simpa only [x.property.1] using pad_trim x.val


def rise : ℕ → List ℕ → List ℕ
  | _, [] => []
  | k, a::l => (a+k)::rise (k+1) l

lemma rise_inj {k : ℕ} {x y : List ℕ} (h : rise k x = rise k y) : x = y := by
  induction x generalizing k y with
  | nil => cases y <;> simp_all [rise]
  | cons a x ih =>
    cases y with
    | nil => simp [rise] at h
    | cons b y =>
      simp only [rise, List.cons.injEq, Nat.add_right_cancel_iff] at h
      rw [h.1, ih h.2]

lemma riselt {x : List ℕ} (k : ℕ) (h : x.Pairwise (· ≤ ·)) :
    (rise k x).Pairwise (· < ·) := by
  induction x generalizing k with
  | nil => simp [rise]
  | cons a x ih =>
    obtain ⟨ha, hx⟩ := List.pairwise_cons.mp h
    rw [rise, List.pairwise_cons]
    refine ⟨?_,ih (k+1) hx⟩
    have bounds : ∀ l : List ℕ, ∀ i : ℕ, (∀ b ∈ l, a ≤ b) → ∀ t ∈ rise i l, a+i ≤ t := by
      intro l
      induction l with
      | nil => simp [rise]
      | cons b l ii =>
        intro i hb t ht
        rcases List.mem_cons.mp ht with rfl | ht
        · exact Nat.add_le_add_right (hb b (by simp)) i
        · have := ii (i+1) (fun z hz => hb z (by simp [hz])) t ht
          omega
    exact fun t ht => bounds x (k+1) ha t ht

lemma lower {y : List ℕ} (h : y.Pairwise (· < ·)) (k a : ℕ)
    (ha : ∀ t ∈ y, a+k ≤ t) :
    ∃ x : List ℕ, x.Pairwise (· ≤ ·) ∧ (∀ t ∈ x, a ≤ t) ∧ rise k x = y := by
  induction y generalizing k a with
  | nil => exact ⟨[],by simp,by simp,rfl⟩
  | cons b y ih =>
    obtain ⟨hb,hy⟩ := List.pairwise_cons.mp h
    have h₀ := ha b (by simp)
    obtain ⟨x,hx,hb',eq⟩ := ih hy (k+1) (b-k) (fun t ht => by have := hb t ht; omega)
    refine ⟨(b-k)::x, List.pairwise_cons.mpr ⟨hb', hx⟩, ?_, ?_⟩
    · intro t ht
      rcases List.mem_cons.mp ht with rfl | ht
      · omega
      · have := hb' t ht
        omega
    · rw [rise,eq,Nat.sub_add_cancel (by omega)]

lemma rise_data (k : ℕ) (x : List ℕ) :
    (rise k x).length = x.length ∧
    (rise k x).sum + (∑ i ∈ range k, i) = x.sum + ∑ i ∈ range (k+x.length), i := by
  induction x generalizing k with
  | nil => simp [rise]
  | cons a x ih =>
    obtain ⟨hl,hs⟩ := ih (k+1)
    rw [sum_range_succ] at hs
    simp only [rise, List.length_cons, hl, List.sum_cons]
    rw [show k + (x.length+1) = k+1+x.length by omega]
    exact ⟨trivial, by omega⟩

def beads (x : Multiset ℕ) : Finset ℕ := (rise 0 x.sort).toFinset

lemma shape (x : Multiset ℕ) :
    (beads x).card = x.card ∧ (beads x).sum id = x.sum + ∑ i ∈ range x.card, i := by
  have h := rise_data 0 x.sort
  have a := (riselt 0 (Multiset.pairwise_sort x (· ≤ ·))).nodup
  have u : x.sort.sum = x.sum := by rw [← Multiset.sum_coe,Multiset.sort_eq]
  rw [beads,List.toFinset_card_of_nodup a, ← sum_val,List.toFinset_val, a.dedup,Multiset.sum_coe]
  simpa [u] using h

def beadEquiv : Multiset ℕ ≃ Finset ℕ := Equiv.ofBijective beads (by
  constructor
  · intro x y e
    have h := (List.sortedLT_iff_pairwise.mpr (riselt 0 (Multiset.pairwise_sort x (· ≤ ·)))).eq_of_mem_iff
      (List.sortedLT_iff_pairwise.mpr (riselt 0 (Multiset.pairwise_sort y (· ≤ ·)))) (fun a => by
        change a ∈ rise 0 x.sort ↔ a ∈ rise 0 y.sort
        simpa [beads] using (show a ∈ beads x ↔ a ∈ beads y by rw [e]))
    simpa using congrArg (fun l : List ℕ => (l : Multiset ℕ)) (rise_inj h)
  · intro s
    obtain ⟨x,hx,_,eq⟩ := lower s.sortedLT_sort.pairwise 0 0 (by simp)
    refine ⟨(x:Multiset ℕ), ?_⟩
    rw [beads,Multiset.coe_sort,List.mergeSort_eq_self _ hx,eq]
    ext a
    simp)

abbrev Sites (n d : ℕ) := {s : Finset ℕ //
  s.card = n+d+1 ∧ s.sum id = tri n + n*d + n}

lemma tri_add (n d : ℕ) : tri (n+d) = tri n + n*d + tri d := by
  have h (k : ℕ) : tri k * 2 = (k+1)*k := by simp [tri,sum_range_id_mul_two]
  nlinarith [h (n+d), h n, h d]

def toSites (n d : ℕ) : Pad n d ≃ Sites n d :=
  Equiv.subtypeEquiv beadEquiv fun x => by
    change _ ↔ (beads x).card = _ ∧ (beads x).sum id = _
    rw [(shape x).1, (shape x).2]
    by_cases h : x.card = n+d+1
    · rw [h]
      change _ ↔ _ ∧ x.sum + tri (n+d) = _
      rw [tri_add]
      omega
    · simp [h]

@[ext] structure Diagram (n : ℕ) where
  a : Finset ℕ
  b : Finset ℕ
  pos : 0 ∉ a
  small : ∀ j ∈ b, j ≤ n

def holes (x : Diagram n) := x.b.image (n - ·)
def plus (x : Diagram n) := x.a.image (n + ·)
def pack (x : Diagram n) := ((range (n+1)) \ holes x) ∪ plus x

lemma packed_low (x : Diagram n) (j : ℕ) (hj : j ≤ n) :
    j ∈ pack x ↔ n-j ∉ x.b := by
  have h : j ∈ holes x ↔ n-j ∈ x.b := by
    constructor
    · intro e
      obtain ⟨i,hi,rfl⟩ := mem_image.mp e
      rwa [Nat.sub_sub_self (x.small i hi)]
    · exact fun hi => mem_image.mpr ⟨_,hi,Nat.sub_sub_self hj⟩
  have g : j ∉ plus x := by
    intro e
    obtain ⟨i,hi,rfl⟩ := mem_image.mp e
    exact x.pos ((show i = 0 by omega) ▸ hi)
  simp [pack,h,g,hj]

lemma packed_high (x : Diagram n) (j : ℕ) (hj : n < j) :
    j ∈ pack x ↔ j-n ∈ x.a := by
  have h : j ∈ plus x ↔ j-n ∈ x.a := by
    constructor
    · intro e
      obtain ⟨i,hi,rfl⟩ := mem_image.mp e
      simpa using hi
    · exact fun hi => mem_image.mpr ⟨_,hi,Nat.add_sub_of_le hj.le⟩
  simp [pack,h,not_le.mpr hj]

def diagram (n : ℕ) (s : Finset ℕ) : Diagram n where
  a := (s.filter (n < ·)).image (· - n)
  b := (range (n+1)).filter (fun i => n-i ∉ s)
  pos := by
    intro h
    obtain ⟨i,hi,e⟩ := mem_image.mp h
    have := (mem_filter.mp hi).2
    omega
  small j hj := Nat.lt_succ_iff.mp (mem_range.mp (mem_filter.mp hj).1)

lemma read_a {j : ℕ} {s : Finset ℕ} :
    j ∈ (diagram n s).a ↔ 0 < j ∧ n+j ∈ s := by
  constructor
  · intro h
    obtain ⟨i,hi,rfl⟩ := mem_image.mp h
    obtain ⟨u,v⟩ := mem_filter.mp hi
    exact ⟨by omega, by rwa [Nat.add_sub_of_le v.le]⟩
  · rintro ⟨u,v⟩
    exact mem_image.mpr ⟨_,mem_filter.mpr ⟨v,by omega⟩, by omega⟩

def diagramEquiv (n : ℕ) : Diagram n ≃ Finset ℕ where
  toFun := pack
  invFun := diagram n
  left_inv x := by
    apply Diagram.ext
    · ext j
      rw [read_a]
      by_cases h : 0 < j
      · rw [packed_high x _ (by omega)]
        simp [h]
      · simp [show j = 0 by omega, x.pos]
    · ext j
      change j ∈ (range (n+1)).filter _ ↔ _
      rw [mem_filter, mem_range, Nat.lt_succ_iff]
      by_cases h : j ≤ n
      · rw [packed_low x _ (by omega), Nat.sub_sub_self h]
        simp [h]
      · simp [h, show j ∉ x.b from fun e => h (x.small j e)]
  right_inv s := by
    ext j
    by_cases h : j ≤ n
    · rw [packed_low _ _ h]
      simp [diagram,Nat.sub_sub_self h]
    · rw [packed_high _ _ (by omega),read_a,Nat.add_sub_of_le (by omega)]
      simp [Nat.sub_pos_of_lt (lt_of_not_ge h)]

lemma counts (x : Diagram n) :
    (pack x).card + x.b.card = n+1+x.a.card ∧
    (pack x).sum id + x.b.card*n = tri n + x.a.card*n + (x.a.sum id + x.b.sum id) := by
  have h : holes x ⊆ range (n+1) := by
    intro j hj
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hj
    simp
  have lo : Set.InjOn (n - ·) (x.b : Set ℕ) :=
    fun i hi j hj e => by have := x.small i hi; have := x.small j hj; change n-i = n-j at e; omega
  have up : Set.InjOn (n + ·) (x.a : Set ℕ) := fun _ _ _ _ e => Nat.add_left_cancel e
  have dis : Disjoint (range (n+1) \ holes x) (plus x) := by
    rw [disjoint_left]
    intro j hj he
    obtain ⟨i,hi,rfl⟩ := mem_image.mp he
    have := mem_range.mp (mem_sdiff.mp hj).1
    exact x.pos ((show i = 0 by omega) ▸ hi)
  have u : (plus x).sum id = x.a.card*n + x.a.sum id := by
    rw [plus, sum_image up]
    change (∑ i ∈ x.a, (n+i)) = _
    rw [sum_add_distrib]
    simp
  have l : (holes x).sum id + x.b.sum id = x.b.card*n := by
    rw [holes, sum_image lo, ← sum_add_distrib]
    trans ∑ _ ∈ x.b, n
    · exact sum_congr rfl fun i hi => Nat.sub_add_cancel (x.small i hi)
    simp
  have total := sum_sdiff h (f:=id)
  have count := card_sdiff_add_card_eq_card h
  have ch : (holes x).card = x.b.card := card_image_of_injOn lo
  have cp : (plus x).card = x.a.card := card_image_of_injOn up
  rw [pack,card_union_of_disjoint dis,sum_union dis]
  rw [card_range] at count
  change _ + _ = tri n at total
  unfold id at total u l ⊢
  omega

abbrev Packed (n d : ℕ) := {x : Diagram n // x.a.card = x.b.card + d ∧
    x.a.sum id + x.b.sum id = n}

def transport (n d : ℕ) : Packed n d ≃ Sites n d :=
  Equiv.subtypeEquiv (diagramEquiv n) fun x => by
    obtain ⟨c,s⟩ := counts x
    change _ ↔ (pack x).card = _ ∧ (pack x).sum id = _
    by_cases h : x.a.card = x.b.card + d
    · rw [h, add_mul, mul_comm d n] at s
      omega
    · omega

@[ext] structure Two (n : ℕ) where
  a : Finset ℕ
  b : Finset ℕ
  posa : 0 ∉ a
  posb : 0 ∉ b
  wt : a.sum id + b.sum id = n

abbrev Gap (n d : ℕ) := {x : Two n // x.a.card = x.b.card + d}

lemma bound_part {j : ℕ} (x : Two n) (hj : j ∈ x.b) : j ≤ n :=
  (show j ≤ x.b.sum id by rw [← sum_val]; exact Multiset.le_sum_of_mem hj).trans
    (by have := x.wt; omega)

def ordinary (x : Gap n d) : Packed n d :=
  ⟨⟨x.val.a, x.val.b, x.val.posa, fun _ => bound_part x.val⟩,x.property,x.val.wt⟩

def flagged (x : Gap n (d+1)) : Packed n d :=
  ⟨⟨x.val.a, insert 0 x.val.b, x.val.posa, fun j hj => by
    rcases mem_insert.mp hj with rfl|h
    · omega
    · exact bound_part x.val h⟩, by
      simp only [card_insert_of_notMem x.val.posb]
      have := x.property
      omega, by simpa [sum_insert x.val.posb] using x.val.wt⟩

def openFlag (x : Packed n d) : Gap n d ⊕ Gap n (d+1) :=
  if h : 0 ∈ x.val.b then
    .inr ⟨⟨x.val.a, x.val.b.erase 0, x.val.pos, notMem_erase _ _, by
      have a := add_sum_erase _ id h
      rw [show id (0:ℕ) = 0 from rfl,zero_add] at a
      rw [a]
      exact x.property.2⟩, by
      change x.val.a.card = (x.val.b.erase 0).card + (d+1)
      have a := card_erase_add_one h
      have := x.property.1
      omega⟩
  else .inl ⟨⟨x.val.a,x.val.b,x.val.pos,h,x.property.2⟩,x.property.1⟩

def splitZero (n d : ℕ) : Packed n d ≃ Gap n d ⊕ Gap n (d+1) where
  toFun := openFlag
  invFun := Sum.elim ordinary flagged
  left_inv x := by
    unfold openFlag
    split
    · rename_i h
      apply Subtype.ext
      apply Diagram.ext
      · rfl
      · exact insert_erase h
    · rfl
  right_inv x := by
    cases x with
    | inl x =>
      change openFlag (ordinary x) = _
      rw [openFlag, dif_neg (show 0 ∉ (ordinary x).val.b from x.val.posb)]
      rfl
    | inr x =>
      change openFlag (flagged x) = _
      rw [openFlag, dif_pos (show 0 ∈ (flagged x).val.b by simp [flagged])]
      apply congrArg Sum.inr
      apply Subtype.ext
      apply Two.ext
      · rfl
      · exact erase_insert x.val.posb

def route (n d : ℕ) : Above n d ≃ Gap n d ⊕ Gap n (d+1) :=
  (removal n d).trans ((toSites n d).trans ((transport n d).symm.trans (splitZero n d)))


abbrev Lane (n d : ℕ) :=
  {p : n.Partition // d < mex p ∧ mex p % 2 = (d+1) % 2}

def lanes (n d : ℕ) : Above n d ≃ Lane n d ⊕ Lane n (d+1) := by
  let h (p : n.Partition) := mex p % 2 = (d+1)%2
  let e := Equiv.sumCompl (fun p : Above n d => h p.val)
  refine e.symm.trans (Equiv.sumCongr ?_ ?_)
  · exact Equiv.subtypeSubtypeEquivSubtypeInter _ h
  · refine (Equiv.subtypeSubtypeEquivSubtypeInter _ (fun p => ¬ h p)).trans
      (Equiv.subtypeEquivRight ?_)
    intro p
    unfold h
    omega

def grow (A : Type) (k : ℕ) : A ⊕ Fin (k+1) ≃ Option (A ⊕ Fin k) :=
  (Equiv.sumCongr (Equiv.refl A) ((finSuccEquiv k).trans (Equiv.optionEquivSumPUnit (Fin k)))).trans
    ((Equiv.sumAssoc A (Fin k) Unit).symm.trans (Equiv.optionEquivSumPUnit _).symm)

def bypass {A B : Type} : (m : ℕ) → (A ⊕ Fin m ≃ B ⊕ Fin m) → (A ≃ B)
  | 0, e => (Equiv.sumEmpty A _).symm.trans (e.trans (Equiv.sumEmpty B _))
  | k+1, e => bypass k (Equiv.removeNone ((grow A k).symm.trans (e.trans (grow B k))))

def cancel {A B C : Type} [Finite C] (e : A ⊕ C ≃ B ⊕ C) : A ≃ B := by
  letI := Fintype.ofFinite C
  let l := Fintype.equivFin C
  exact bypass _ ((Equiv.sumCongr (Equiv.refl A) l.symm).trans
    (e.trans (Equiv.sumCongr (Equiv.refl B) l)))

def refined (n d : ℕ) : Lane n d ≃ Gap n d := by
  by_cases h : n < d
  · have dead (x : Above n d) : False := by have := mex_bound x.val; have := x.property; omega
    letI : IsEmpty (Lane n d) := ⟨fun x => dead ⟨x.val,x.property.1⟩⟩
    letI : IsEmpty (Gap n d) := ⟨fun x => dead ((route n d).symm (.inl x))⟩
    exact Equiv.equivOfIsEmpty _ _
  · have tail := refined n (d+1)
    exact cancel (((lanes n d).symm.trans (route n d)).trans
      (Equiv.sumCongr (Equiv.refl _) tail.symm))
termination_by n+1-d
decreasing_by omega

def charge (x : Two n) : ℤ := (x.a.card:ℤ) - x.b.card

def exchange (n : ℕ) : Two n ≃ Two n where
  toFun x := ⟨x.b,x.a,x.posb,x.posa,by rw [add_comm,x.wt]⟩
  invFun x := ⟨x.b,x.a,x.posb,x.posa,by rw [add_comm,x.wt]⟩
  left_inv _ := rfl
  right_inv _ := rfl

def signed (n : ℕ) (z : ℤ) : Lane n z.natAbs ≃ {x : Two n // charge x = z} := by
  refine (refined n z.natAbs).trans ?_
  by_cases h : 0 ≤ z
  · exact Equiv.subtypeEquivRight (fun x => by unfold charge; omega)
  · refine Equiv.subtypeEquiv (exchange n) (fun x => ?_)
    change _ ↔ (x.b.card:ℤ) - x.a.card = z
    omega

abbrev Mark (n : ℕ) := (p : n.Partition) × Fin (mex p)
def index (x : Mark n) : ℤ := 2 * (x.2.val:ℤ) + 1 - mex x.1

def marks (n : ℕ) (z : ℤ) : {x : Mark n // index x = z} ≃ Lane n z.natAbs where
  toFun x := ⟨x.val.1, by
    have a := x.val.2.isLt
    have e := x.property
    unfold index at e
    omega⟩
  invFun y :=
    ⟨⟨y.val,⟨(z + mex y.val - 1).toNat / 2, by
      obtain ⟨u,v⟩ := y.property
      omega⟩⟩,by
        obtain ⟨u,v⟩ := y.property
        change 2 * (↑((z + mex y.val - 1).toNat / 2) : ℤ) + 1 - mex y.val = z
        omega⟩
  left_inv x := by
    rcases x with ⟨⟨p,j⟩,e⟩
    apply Subtype.ext
    apply congrArg (Sigma.mk (β:=fun p : n.Partition => Fin (mex p)) p)
    apply Fin.ext
    change 2 * (j.val:ℤ) + 1 - mex p = z at e
    change (z + mex p - 1).toNat / 2 = j.val
    omega
  right_inv _ := rfl

def correspondence (n : ℕ) : Mark n ≃ Two n :=
  (Equiv.sigmaFiberEquiv (@index n)).symm.trans
    ((Equiv.sigmaCongrRight fun z => (marks n z).trans (signed n z)).trans
      (Equiv.sigmaFiberEquiv charge))

theorem preserve (x : Mark n) : charge (correspondence n x) = index x :=
  ((signed n (index x)) (marks n (index x) ⟨x,rfl⟩)).property

def parity (x : Two n) := (x.a.card + x.b.card) % 2

def leading (x : Two n) : Prop :=
  ∃ k ∈ x.a \ x.b, ∀ j ∈ x.b \ x.a, k < j

def canonical (x : Two n) := ¬ leading (exchange n x)

theorem canonical_iff (x : Two n) : canonical x ↔ x.a = x.b ∨ leading x := by
  constructor
  · intro h
    by_cases eq : x.a = x.b
    · exact .inl eq
    have some : ((x.a \ x.b) ∪ (x.b \ x.a)).Nonempty := by
      by_contra hi
      apply eq
      ext i
      constructor
      · exact fun hi' => Classical.byContradiction fun hn => hi ⟨i,mem_union_left _ (mem_sdiff.mpr ⟨hi',hn⟩)⟩
      · exact fun hi' => Classical.byContradiction fun hn => hi ⟨i,mem_union_right _ (mem_sdiff.mpr ⟨hi',hn⟩)⟩
    let k := ((x.a \ x.b) ∪ (x.b \ x.a)).min' some
    have small {i} (hi : i ∈ (x.a \ x.b) ∪ (x.b \ x.a)) : k ≤ i := min'_le _ _ hi
    rcases mem_union.mp (show k ∈ (x.a \ x.b) ∪ (x.b \ x.a) from min'_mem _ some) with hk | hk
    · refine .inr ⟨k,hk,fun j hj => lt_of_le_of_ne (small (mem_union_right _ hj)) ?_⟩
      exact fun e => (mem_sdiff.mp hk).2 (e.symm ▸ (mem_sdiff.mp hj).1)
    · exact False.elim (h ⟨k,hk,fun j hj => lt_of_le_of_ne (small (mem_union_left _ hj))
        (fun e => (mem_sdiff.mp hk).2 (e.symm ▸ (mem_sdiff.mp hj).1))⟩)
  · rintro (eq|⟨k,hk,hl⟩) ⟨j,hj,h⟩
    · change j ∈ x.b \ x.a at hj
      simp [eq] at hj
    · exact (lt_asymm (hl j hj)) (h k hk)

abbrev First (n i : ℕ) := {x : Mark n // mex x.1 % 2 = i}
abbrev U (n : ℕ) := {x : Two n // canonical x}
abbrev Unequal (n : ℕ) := {x : Two n // leading x}
abbrev C (n i : ℕ) := {x : Two n // parity x = i ∧ canonical x}
abbrev V (n i : ℕ) := {x : Two n // parity x = i ∧ leading x}

def halves (n i : ℕ) :
    First n ((i+1)%2) ≃ C n (i%2) ⊕ V n (i%2) := by
  classical
  let P (x : Two n) := parity x = i%2
  have e : First n ((i+1)%2) ≃ {x : Two n // P x} := by
    refine Equiv.subtypeEquiv (correspondence n) fun x => ?_
    have a := preserve x
    unfold charge index at a
    unfold P parity
    omega
  refine e.trans ((Equiv.sumCompl (fun x : Subtype P => canonical x.val)).symm.trans
    (Equiv.sumCongr (Equiv.subtypeSubtypeEquivSubtypeInter _ _) ?_))
  refine (Equiv.subtypeSubtypeEquivSubtypeInter P (fun x => ¬canonical x)).trans
    (Equiv.subtypeEquiv (exchange n) fun x => ?_)
  simp [P,canonical,parity,exchange,add_comm]

def separate (n : ℕ) (P : Two n → Prop) :
    {x : Two n // P x} ≃
    {x : Two n // parity x = 0 ∧ P x} ⊕ {x : Two n // parity x = 1 ∧ P x} := by
  let h (x : Two n) := parity x = 0
  refine (Equiv.sumCompl (fun x : Subtype P => h x.val)).symm.trans
    (Equiv.sumCongr ?_ ?_)
  · exact (Equiv.subtypeSubtypeEquivSubtypeInter P h).trans
      (Equiv.subtypeEquivRight fun _ => and_comm)
  · refine (Equiv.subtypeSubtypeEquivSubtypeInter P (fun x => ¬h x)).trans
      (Equiv.subtypeEquivRight fun x => ?_)
    rw [and_comm]
    apply and_congr_left'
    unfold h parity
    omega

def oddSingle (n : ℕ) : C n 1 ≃ V n 1 :=
  Equiv.subtypeEquivRight fun x => by
    rw [canonical_iff]
    have h : parity x = 1 → x.a ≠ x.b := by
      intro e eq
      unfold parity at e
      rw [eq] at e
      omega
    exact ⟨fun ⟨u,v⟩ => ⟨u,v.resolve_left (h u)⟩, fun ⟨u,v⟩ => ⟨u,.inr v⟩⟩

def shuffle (A B C' : Type) : (A ⊕ B) ⊕ C' ≃ (A ⊕ C') ⊕ B :=
  (Equiv.sumAssoc _ _ _).trans ((Equiv.sumCongr (Equiv.refl _) (Equiv.sumComm _ _)).trans
    (Equiv.sumAssoc _ _ _).symm)

def oddMex (n : ℕ) : First n 1 ⊕ V n 1 ≃ U n ⊕ V n 0 :=
  (Equiv.sumCongr (halves n 0) (oddSingle n).symm).trans
    ((shuffle (C n 0) (V n 0) (C n 1)).trans
      (Equiv.sumCongr (separate n canonical).symm (Equiv.refl _)))

def evenMex (n : ℕ) : First n 0 ⊕ V n 0 ≃ Unequal n ⊕ V n 1 :=
  (Equiv.sumCongr ((halves n 1).trans
    (Equiv.sumCongr (oddSingle n) (Equiv.refl _))) (Equiv.refl _)).trans
      ((shuffle (V n 1) (V n 1) (V n 0)).trans
        (Equiv.sumCongr ((Equiv.sumComm _ _).trans (separate n leading).symm) (Equiv.refl _)))

theorem singles (x : Two n) :
    parity x = ((x.a \ x.b).card + (x.b \ x.a).card) % 2 := by
  have a := card_sdiff_add_card_inter x.a x.b
  have b := card_sdiff_add_card_inter x.b x.a
  rw [inter_comm] at b
  unfold parity
  omega

instance (n : ℕ) : Finite (Two n) := Finite.of_injective _ (correspondence n).symm.injective

theorem theorem7 (n : ℕ) :
    (Nat.card (First n 1) : ℤ) - Nat.card (U n) = (Nat.card (V n 0) : ℤ) - Nat.card (V n 1) ∧
    (Nat.card (First n 0) : ℤ) - Nat.card (Unequal n) = (Nat.card (V n 1) : ℤ) - Nat.card (V n 0) := by
  have a := Nat.card_congr (oddMex n)
  have b := Nat.card_congr (evenMex n)
  rw [Nat.card_sum,Nat.card_sum] at a b
  omega

#print axioms Marked.preserve
#print axioms Marked.canonical_iff
#print axioms Marked.singles
#print axioms Marked.oddMex
#print axioms Marked.evenMex
#print axioms Marked.theorem7
end Marked

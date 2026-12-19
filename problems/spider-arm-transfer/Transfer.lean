import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Image
import Mathlib.Data.Finset.Union
import Mathlib.Data.Finset.Interval
import Mathlib.Data.Finset.Card
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Data.List.Perm.Basic
import Mathlib.Data.Finset.Sort

namespace Spider
open Finset

abbrev Leg := List (ℕ × ℕ)
abbrev Body := List Leg

def edge : Leg → ℕ
  | [] => 0
  | (e,_) :: _ => e

def weight : Leg → ℕ
  | [] => 0
  | (e,v) :: xs => e + v + edge xs

def word : Leg → List ℕ
  | [] => []
  | (e,v) :: xs => e :: v :: word xs

def strip : Body → List ℕ
  | [] => []
  | xs :: rest => word xs ++ strip rest

def spokes : Body → ℕ
  | [] => 0
  | xs :: rest => edge xs + spokes rest

def valid (W : Finset ℕ) : Leg → Prop
  | [] => True
  | (e,v) :: xs =>
    let w := e + v + edge xs
    w ∈ W ∧ w ≠ weight xs ∧ valid W xs

def fitting (W : Finset ℕ) (H : ℕ) : Body → Prop
  | [] => True
  | xs :: rest => valid W xs ∧ weight xs ≠ H ∧ fitting W H rest

def labels (s : List ℕ) : Finset ℕ := Icc 1 (2 * s.sum + 1)

def admits (s : List ℕ) (W : Finset ℕ) : Prop :=
  ∃ (h : ℕ) (b : Body), b.map List.length = s ∧
    (h :: strip b).Perm (labels s).toList ∧
    h + spokes b ∈ W ∧ fitting W (h + spokes b) b

structure Tip where
  used : Finset ℕ
  e : ℕ
  w : ℕ
  deriving DecidableEq

structure Pack where
  used : Finset ℕ
  sum : ℕ
  deriving DecidableEq

def tip (xs : Leg) : Tip := ⟨(word xs).toFinset, edge xs, weight xs⟩
def pack (b : Body) : Pack := ⟨(strip b).toFinset, spokes b⟩

def extend (U W : Finset ℕ) (t : Tip) : Finset Tip :=
  U.biUnion fun e =>
    (W.filter fun w => w ≠ t.w ∧ e + t.e ≤ w ∧ w - (e + t.e) ∈ U).image
      fun w => ⟨insert e (insert (w - (e + t.e)) t.used), e, w⟩

def table (U W : Finset ℕ) : ℕ → Finset Tip
  | 0 => {⟨∅,0,0⟩}
  | n+1 => (table U W n).biUnion (extend U W)

def combine (t : Tip) (p : Pack) : Pack := ⟨t.used ∪ p.used, t.e + p.sum⟩

def powers (U W : Finset ℕ) (H : ℕ) : List ℕ → Finset Pack
  | [] => {⟨∅,0⟩}
  | n :: rest =>
    ((table U W n).filter fun t => t.w ≠ H).biUnion fun t =>
      (powers U W H rest).image (combine t)

def test (s : List ℕ) (W : Finset ℕ) : Prop :=
  ∃ H ∈ W, ∃ p ∈ powers (labels s) W H s,
    p.sum ≤ H ∧ insert (H - p.sum) p.used = labels s

variable {U W : Finset ℕ} {n H : ℕ} {t : Tip} {p : Pack} {s : List ℕ}

theorem leg_spec : t ∈ table U W n ↔
    ∃ xs : Leg, xs.length = n ∧ (word xs).toFinset ⊆ U ∧ valid W xs ∧ tip xs = t := by
  induction n generalizing t with
  | zero =>
    simp [table, valid, tip, word, edge, weight, eq_comm]
  | succ n ih =>
    rw [table, mem_biUnion]
    constructor
    · rintro ⟨u,hu,ht⟩
      obtain ⟨xs,hx,hs,hv,rfl⟩ := ih.mp hu
      rw [extend, mem_biUnion] at ht
      obtain ⟨e,he,h⟩ := ht
      rw [mem_image] at h
      obtain ⟨w,hw,rfl⟩ := h
      obtain ⟨hw,hne,hge,hc⟩ := mem_filter.mp hw
      simp only [tip] at hne hge hc ⊢
      let v := w - (e + edge xs)
      have hw' : e + v + edge xs = w := by unfold v; omega
      refine ⟨(e,v)::xs,by simp [hx],?_,?_,?_⟩
      · simp only [word,List.toFinset_cons]
        exact insert_subset he (insert_subset hc hs)
      · simp only [valid,hw']
        exact ⟨hw,hne,hv⟩
      · rw [word,List.toFinset_cons,List.toFinset_cons,weight,hw']
        rfl
    · rintro ⟨xs,hx,hs,hv,rfl⟩
      match xs with
      | [] => simp at hx
      | (e,v) :: xs =>
        simp only [List.length_cons, Nat.succ.injEq] at hx
        simp only [word,List.toFinset_cons,insert_subset_iff] at hs
        simp only [valid] at hv
        refine ⟨tip xs,ih.mpr ⟨xs,hx,hs.2.2,hv.2.2,rfl⟩,?_⟩
        rw [extend,mem_biUnion]
        refine ⟨e,hs.1,mem_image.mpr ⟨e+v+edge xs,?_,?_⟩⟩
        · rw [mem_filter]
          simp only [tip]
          exact ⟨hv.1,hv.2.1,by omega,by rw [show e+v+edge xs-(e+edge xs)=v by omega]; exact hs.2.1⟩
        · simp only [tip,word,List.toFinset_cons,show e+v+edge xs-(e+edge xs)=v by omega]
          rfl

theorem pack_spec : p ∈ powers U W H s ↔
    ∃ b : Body, b.map List.length = s ∧ (strip b).toFinset ⊆ U ∧
      fitting W H b ∧ pack b = p := by
  induction s generalizing p with
  | nil => simp [powers,pack,strip,spokes,fitting,eq_comm]
  | cons n s ih =>
    rw [powers,mem_biUnion]
    constructor
    · rintro ⟨u,hu,hp⟩
      obtain ⟨ht,hne⟩ := mem_filter.mp hu
      obtain ⟨xs,hx,hs,hv,rfl⟩ := leg_spec.mp ht
      obtain ⟨q,hq,rfl⟩ := mem_image.mp hp
      obtain ⟨b,hb,hsub,hf,rfl⟩ := ih.mp hq
      exact ⟨xs::b, by simp [hx,hb], by simpa [strip] using union_subset hs hsub,
        ⟨hv,hne,hf⟩, by simp [pack,strip,spokes,combine,tip]⟩
    · rintro ⟨b,hb,hs,hf,rfl⟩
      match b with
      | [] => simp at hb
      | xs::b =>
        simp only [List.map_cons,List.cons.injEq] at hb
        simp only [strip,List.toFinset_append,union_subset_iff] at hs
        simp only [fitting] at hf
        exact ⟨tip xs,mem_filter.mpr
          ⟨leg_spec.mpr ⟨xs,hb.1,hs.1,hf.1,rfl⟩,hf.2.1⟩,mem_image.mpr
          ⟨pack b,ih.mpr ⟨b,hb.2,hs.2,hf.2.2,rfl⟩,by simp [pack,strip,spokes,combine,tip]⟩⟩

theorem size_word (xs : Leg) : (word xs).length = 2 * xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih => cases x; simp [word,ih,Nat.mul_add]

theorem size_strip (b : Body) : (strip b).length = 2 * (b.map List.length).sum := by
  induction b with
  | nil => rfl
  | cons xs b ih => simp [strip,ih,size_word,Nat.mul_add]

theorem perm_iff {b : Body} {h : ℕ} (hb : b.map List.length = s) :
    (h::strip b).Perm (labels s).toList ↔ insert h (strip b).toFinset = labels s := by
  constructor
  · intro e
    ext i
    simpa using (e.mem_iff (a := i))
  · intro e
    have he : (h :: strip b).toFinset = labels s := by simpa using e
    have nd : (h :: strip b).Nodup := by
      change Multiset.Nodup (↑(h :: strip b) : Multiset ℕ)
      apply Multiset.toFinset_card_eq_card_iff_nodup.mp
      change (h :: strip b).toFinset.card = (h :: strip b).length
      rw [he,List.length_cons,size_strip,hb,labels,Nat.card_Icc]
      omega
    apply (List.perm_ext_iff_of_nodup nd (nodup_toList _)).mpr
    intro i
    rw [← List.mem_toFinset,he,mem_toList]

theorem transfer : test s W ↔ admits s W := by
  constructor
  · rintro ⟨h,hh,u,hu,hle,e⟩
    obtain ⟨b,hb,_,hf,rfl⟩ := pack_spec.mp hu
    have eq : h - spokes b + spokes b = h := Nat.sub_add_cancel hle
    exact ⟨h - spokes b,b,hb,(perm_iff hb).mpr e,eq.symm ▸ hh,by rw [eq]; exact hf⟩
  · rintro ⟨h,b,hb,he,hh,hf⟩
    have e := (perm_iff hb).mp he
    have sub : (strip b).toFinset ⊆ labels s := e ▸ subset_insert _ _
    exact ⟨_,hh,pack b,pack_spec.mpr ⟨b,hb,sub,hf,rfl⟩,
      Nat.le_add_left _ _,by simpa [pack] using e⟩


theorem edge_le (xs : Leg) : edge xs ≤ (word xs).sum := by
  match xs with
  | [] => exact Nat.le_refl _
  | (e,v)::xs => exact Nat.le_add_right _ _

theorem spoke_le (b : Body) : spokes b ≤ (strip b).sum := by
  induction b with
  | nil => exact Nat.le_refl _
  | cons xs b ih =>
    rw [spokes,strip,List.sum_append]
    exact Nat.add_le_add (edge_le xs) ih

def cap (s : List ℕ) := ((labels s).sort (· ≤ ·)).sum

theorem valid_trim {xs : Leg} {M : ℕ} (h : valid W xs) (le : (word xs).sum ≤ M) :
    valid (W ∩ range (M+1)) xs := by
  induction xs with
  | nil => trivial
  | cons a xs ih =>
    obtain ⟨e,v⟩ := a
    simp only [word,List.sum_cons] at le
    have := edge_le xs
    exact ⟨mem_inter.mpr ⟨h.1,mem_range.mpr (by omega)⟩,h.2.1,ih h.2.2 (by omega)⟩

theorem fit_trim {b : Body} {M : ℕ} (h : fitting W H b) (le : (strip b).sum ≤ M) :
    fitting (W ∩ range (M+1)) H b := by
  induction b with
  | nil => trivial
  | cons xs b ih =>
    rw [strip,List.sum_append] at le
    exact ⟨valid_trim h.1 (by omega),h.2.1,ih h.2.2 (by omega)⟩

theorem trim (h : admits s W) : admits s (W ∩ range (cap s + 1)) := by
  obtain ⟨c,b,hb,he,hw,hf⟩ := h
  have e : c + (strip b).sum = cap s := he.sum_eq.trans
    ((labels s).sort_perm_toList (· ≤ ·)).sum_eq.symm
  have := spoke_le b
  exact ⟨c,b,hb,he,mem_inter.mpr ⟨hw,mem_range.mpr (by omega)⟩,fit_trim hf (by omega)⟩

instance (s : List ℕ) (W : Finset ℕ) : Decidable (test s W) := by
  unfold test
  infer_instance

def costs (s : List ℕ) : Finset ℕ :=
  (((range (cap s + 1)).powerset).filter (test s)).image Finset.card

def Exact (s : List ℕ) (n : ℕ) : Prop :=
  (∃ W, admits s W ∧ W.card = n) ∧ ∀ W, admits s W → n ≤ W.card

theorem exact_value : Exact s n ↔ n ∈ costs s ∧ ∀ i ∈ costs s, n ≤ i := by
  constructor
  · rintro ⟨⟨W,h,rfl⟩,hm⟩
    constructor
    · refine mem_image.mpr ⟨W ∩ range (cap s + 1),
        mem_filter.mpr ⟨mem_powerset.mpr inter_subset_right,transfer.mpr (trim h)⟩,?_⟩
      exact Nat.le_antisymm (card_le_card inter_subset_left) (hm _ (trim h))
    · intro i hi
      obtain ⟨W',h',rfl⟩ := mem_image.mp hi
      exact hm _ (transfer.mp (mem_filter.mp h').2)
  · rintro ⟨h,hm⟩
    obtain ⟨W,hW,rfl⟩ := mem_image.mp h
    refine ⟨⟨W,transfer.mp (mem_filter.mp hW).2,rfl⟩,?_⟩
    intro R hr
    exact (hm _ (mem_image.mpr ⟨R ∩ range (cap s + 1),
      mem_filter.mpr ⟨mem_powerset.mpr inter_subset_right, transfer.mpr (trim hr)⟩,
      rfl⟩)).trans (card_le_card inter_subset_left)

theorem two {a : ℕ} (ha : 0 < a) :
    Exact (a::s) 2 ↔ ∃ W ∈ (range (cap (a::s) + 1)).powersetCard 2, test (a::s) W := by
  have lower (R : Finset ℕ) (h : admits (a::s) R) : 2 ≤ R.card := by
    obtain ⟨c,b,hb,_,hh,hf⟩ := h
    match b with
    | [] => simp at hb
    | xs::b =>
      have hx : xs.length = a := (List.cons.inj hb).1
      have hw : weight xs ∈ R := by
        match xs with
        | [] => simp at hx; omega
        | (_,_)::_ => exact hf.1.1
      exact one_lt_card.mpr ⟨_,hw,_,hh,hf.2.1⟩
  constructor
  · intro h
    obtain ⟨W,hW,e⟩ := mem_image.mp (exact_value.mp h).1
    obtain ⟨hp,ht⟩ := mem_filter.mp hW
    exact ⟨W,mem_powersetCard.mpr ⟨mem_powerset.mp hp,e⟩,ht⟩
  · rintro ⟨W,hW,ht⟩
    exact ⟨⟨W,transfer.mp ht,(mem_powersetCard.mp hW).2⟩,lower⟩


def row (M d : ℕ) : ℕ → Leg
  | 0 => []
  | a+1 => (M+(d+a+1),d+a+1) :: row M d a

def build (M : ℕ) : List ℕ → Body
  | [] => []
  | a::rest => row M rest.sum a :: build M rest

theorem row_length (M d a : ℕ) : (row M d a).length = a := by
  induction a with
  | zero => rfl
  | succ a ih => simp [row,ih]

theorem shape (M : ℕ) (s : List ℕ) : (build M s).map List.length = s := by
  induction s with
  | nil => rfl
  | cons a s ih => simp [build,row_length,ih]

theorem row_set (M d a i : ℕ) :
    i ∈ word (row M d a) ↔ (d < i ∧ i ≤ d+a) ∨ (M+d < i ∧ i ≤ M+(d+a)) := by
  induction a with
  | zero => simp [row,word]
  | succ a ih =>
    rw [row,word,List.mem_cons,List.mem_cons,ih]
    omega

theorem build_set (M i : ℕ) (s : List ℕ) :
    i ∈ strip (build M s) ↔ (0 < i ∧ i ≤ s.sum) ∨ (M < i ∧ i ≤ M + s.sum) := by
  induction s with
  | nil => simp [build,strip]; omega
  | cons a s ih =>
    rw [build,strip,List.mem_append,row_set,ih,List.sum_cons]
    omega

theorem first_bound (M d a : ℕ) : edge (row M d a) ≤ M+(d+a) := by
  cases a with
  | zero => exact Nat.zero_le _
  | succ a => rw [row,edge]; omega

theorem row_bound (M d a : ℕ) :
    weight (row M d a) ≤ edge (row M d a) + (d+a) + (M+(d+a)) := by
  cases a with
  | zero => exact Nat.zero_le _
  | succ a =>
    rw [row,edge,weight]
    have := first_bound M d a
    omega

theorem row_valid (M d a : ℕ) (less : weight (row M d a) < H) :
    valid (range (H+1)) (row M d a) := by
  induction a with
  | zero => trivial
  | succ a ih =>
    have lt : weight (row M d a) < weight (row M d (a+1)) := by
      have := row_bound M d a
      rw [row,weight]
      omega
    rw [row] at less lt ⊢
    rw [weight] at less lt
    exact ⟨mem_range.mpr (by omega),lt.ne',ih (by omega)⟩

theorem first_large {M : ℕ} (pos : ∀ a ∈ s, 0 < a) (ne : 1 ≤ s.length) :
    M ≤ spokes (build M s) := by
  match s with
  | [] => simp at ne
  | (a::rest) =>
    have h := pos a (by simp)
    cases a with
    | zero => omega
    | succ a => rw [build,spokes,row,edge]; omega

theorem fit_build (M : ℕ) (pos : ∀ a ∈ s, 0 < a) (bound : s.sum ≤ M)
    (extra : 2*M+1 + spokes (build M s) ≤ H)
    (reserve : 2 ≤ s.length ∨ 2*M+1 + spokes (build M s) + M ≤ H) :
    fitting (range (H+1)) H (build M s) := by
  induction s with
  | nil => trivial
  | cons a s ih =>
    have ha := pos a (by simp)
    have hp : ∀ i ∈ s, 0 < i := fun i hi => pos i (by simp [hi])
    rw [build,spokes] at extra reserve
    rw [List.sum_cons] at bound
    have htop : weight (row M s.sum a) < H := by
      have hw := row_bound M s.sum a
      rcases reserve with len|e
      · rw [List.length_cons] at len
        have := first_large (M := M) hp (by omega)
        omega
      · omega
    have hroot : M ≤ edge (row M s.sum a) := by
      cases a with
      | zero => omega
      | succ a => rw [row,edge]; omega
    exact ⟨row_valid _ _ _ htop,htop.ne,ih hp (by omega) (by omega) (Or.inr (by omega))⟩

theorem exists_cost (pos : ∀ a ∈ s, 0 < a) (len : 2 ≤ s.length) :
    (costs s).Nonempty := by
  let M := s.sum
  let b := build M s
  let c := 2*M+1
  let W := range (c + spokes b + 1)
  have good : admits s W := by
    refine ⟨c,b,shape _ _,(perm_iff (shape _ _)).mpr ?_,mem_range.mpr (Nat.lt_succ_self _),
      fit_build M pos le_rfl le_rfl (Or.inl len)⟩
    ext i
    simp only [mem_insert, List.mem_toFinset, build_set, labels, mem_Icc, c, M]
    omega
  exact ⟨_,mem_image.mpr ⟨W ∩ range (cap s + 1),
    mem_filter.mpr ⟨mem_powerset.mpr inter_subset_right,transfer.mpr (trim good)⟩,rfl⟩⟩

theorem minimum (pos : ∀ a ∈ s, 0 < a) (len : 2 ≤ s.length) :
    Exact s ((costs s).min' (exists_cost pos len)) :=
  exact_value.mpr ⟨min'_mem _ _,fun _ hi => min'_le _ _ hi⟩


def four (k i : ℕ) : Leg :=
  [(k+2+i,3*k+2+i), (8*k-2*i,2*k+2+i), (1+i,8*k+1-2*i), (4*k+2+i,6*k+1-i)]

def arms (k : ℕ) := (List.range k).map (four k)

theorem arms_shape (k : ℕ) :
    (arms k).map List.length = List.replicate k 4 := by
  simp [arms,List.map_map,Function.comp_def,four]

theorem arms_set {i k : ℕ} :
    i ∈ insert (k+1) (strip (arms k)).toFinset ↔ 1 ≤ i ∧ i ≤ 8*k+1 := by
  have all (r : List ℕ) :
      i ∈ strip (r.map (four k)) ↔ ∃ j ∈ r, i ∈ word (four k j) := by
    induction r with
    | nil => simp [strip]
    | cons j r ih => simp [strip,ih]
  rw [mem_insert,List.mem_toFinset,arms,all]
  simp only [List.mem_range,four,word,List.mem_cons,List.not_mem_nil,or_false]
  constructor
  · rintro (rfl|⟨j,hj,h⟩) <;> omega
  · intro h
    by_cases e : i = k+1
    · exact Or.inl e
    right
    by_cases h1 : i ≤ k
    · exact ⟨i-1,by omega,by omega⟩
    by_cases h2 : i ≤ 2*k+1
    · exact ⟨i-(k+2),by omega,by omega⟩
    by_cases h3 : i ≤ 3*k+1
    · exact ⟨i-(2*k+2),by omega,by omega⟩
    by_cases h4 : i ≤ 4*k+1
    · exact ⟨i-(3*k+2),by omega,by omega⟩
    by_cases h5 : i ≤ 5*k+1
    · exact ⟨i-(4*k+2),by omega,by omega⟩
    by_cases h6 : i ≤ 6*k+1
    · exact ⟨6*k+1-i,by omega,by omega⟩
    exact ⟨(8*k+1-i)/2,by omega,by omega⟩

theorem arms_sum (k : ℕ) :
    2*(k+1+spokes (arms k)) = 3*k^2 + 5*k + 2 := by
  have ad (l r : Body) : spokes (l++r) = spokes l + spokes r := by
    induction l with
    | nil => simp [spokes]
    | cons a l ih => simp [spokes,ih,Nat.add_assoc]
  have h (m : ℕ) : 2*spokes ((List.range m).map (four k)) = 2*m*k + m^2 + 3*m := by
    induction m with
    | zero => simp [spokes]
    | succ m ih =>
      rw [List.range_succ,List.map_append,ad]
      change 2*(_+(k+2+m+0)) = _
      rw [Nat.mul_add,ih]
      ring
  unfold arms
  rw [Nat.mul_add,h]
  ring

theorem small_palette (k : ℕ) :
    ∃ W, admits (List.replicate k 4) W ∧ W.card ≤ 3 := by
  let h := k+1+spokes (arms k)
  let W : Finset ℕ := {h,10*k+3,12*k+4}
  have ne : 12*k+4 ≠ h := by
    intro e
    have s := arms_sum k
    change 2 * h = _ at s
    rw [← e] at s
    by_cases hk : 7 ≤ k
    · nlinarith
    · interval_cases k <;> norm_num at s
  have all (r : List ℕ) (le : ∀ i ∈ r, i < k) :
      fitting W h (r.map (four k)) := by
    induction r with
    | nil => trivial
    | cons i r ih =>
      have hi := le i (by simp)
      have rest := ih (fun j hj => le j (by simp [hj]))
      rw [List.map_cons,fitting]
      refine ⟨?_,?_,rest⟩
      · simp only [four,valid,weight,edge,W,mem_insert,mem_singleton,and_true]
        repeat' apply And.intro
        all_goals omega
      · simp only [four,weight,edge]
        omega
  refine ⟨W,⟨k+1,arms k,arms_shape k,(perm_iff (arms_shape k)).mpr ?_,
    mem_insert_self _ _,all _ (by simp)⟩,?_⟩
  · ext i
    rw [arms_set,labels,mem_Icc,List.sum_replicate,Nat.nsmul_eq_mul]
    omega
  · exact (card_insert_le _ _).trans (Nat.succ_le_succ (card_le_two))

theorem sum_lower (l : List ℕ) (nd : l.Nodup) (pos : ∀ i ∈ l, 0 < i) :
    l.length * (l.length + 1) ≤ 2*l.sum := by
  suffices aux : ∀ r : List ℕ, r.Pairwise (· < ·) → ∀ a : ℕ,
      (∀ x ∈ r, a < x) → r.length * (r.length + 1) + 2*r.length*a ≤ 2*r.sum by
    let s := l.toFinset
    have p := s.sort_perm_toList (· ≤ ·)
    have q : (s.sort (· ≤ ·)).Perm l := p.trans (List.toFinset_toList nd)
    have t := aux (s.sort (· ≤ ·)) (s.sortedLT_sort.pairwise) 0 (fun i hi => pos i (q.mem_iff.mp hi))
    simpa [q.length_eq,q.sum_eq] using t
  intro r
  induction r with
  | nil => simp
  | cons x r ih =>
    intro hp a h
    obtain ⟨hx,hr⟩ := List.pairwise_cons.mp hp
    have u := ih hr x hx
    have v := h x (by simp)
    rw [List.length_cons,List.sum_cons]
    nlinarith [Nat.mul_le_mul_left r.length v]

theorem sub_edges (b : Body) (pos : ∀ xs ∈ b, xs ≠ []) :
    (b.map edge).Sublist (strip b) := by
  induction b with
  | nil => exact List.Sublist.refl _
  | cons xs b ih =>
    have he := pos xs (by simp)
    have ht := ih (fun x hx => pos x (by simp [hx]))
    match xs with
    | [] => exact (he rfl).elim
    | (e,v)::xs =>
      exact (ht.trans (List.sublist_append_right (v::word xs) (strip b))).cons_cons e

theorem hub_lower {k c : ℕ} {b : Body} (hb : b.map List.length = List.replicate k 4)
    (he : (c :: strip b).Perm (labels (List.replicate k 4)).toList) :
    (k+1)*(k+2) ≤ 2*(c + spokes b) := by
  have hd (xs : Leg) (h : xs ∈ b) : xs ≠ [] := by
    have hh := List.mem_map_of_mem (f := List.length) h
    rw [hb,List.mem_replicate] at hh
    rintro rfl
    simp at hh
  have sub := (sub_edges b hd).cons_cons c
  have nd := (he.nodup_iff.mpr (nodup_toList _)).sublist sub
  have pos (i : ℕ) (h : i ∈ c :: b.map edge) : 0 < i := by
    have hm := he.mem_iff.mp (sub.subset h)
    exact (mem_Icc.mp (mem_toList.mp hm)).1
  have dl : b.length = k := by simpa using congrArg List.length hb
  have e : (b.map edge).sum = spokes b := by
    clear hd he sub pos nd hb dl
    induction b with
    | nil => rfl
    | cons xs b ih => simp [spokes,ih]
  simpa [dl,e] using sum_lower _ nd pos

theorem alternating {x y z w h : ℕ} (card : W.card ≤ 2)
    (a : h ∈ W) (b : x ∈ W) (c : y ∈ W) (d : z ∈ W) (e : w ∈ W)
    (i : x ≠ h) (j : x ≠ y) (l : y ≠ z) (m : z ≠ w) : w = h := by
  have sub : ({x,h} : Finset ℕ) ⊆ W := by exact insert_subset b (singleton_subset_iff.mpr a)
  have eq : ({x,h} : Finset ℕ) = W :=
    eq_of_subset_of_card_le sub (by simpa [i] using card)
  rw [← eq] at c d e
  simp only [mem_insert,mem_singleton] at c d e
  omega

theorem large (k : ℕ) (hk : 30 ≤ k) : Exact (List.replicate k 4) 3 := by
  have lower (R : Finset ℕ) (ad : admits (List.replicate k 4) R) : 3 ≤ R.card := by
    by_contra! low
    obtain ⟨c,b,hb,he,hh,hf⟩ := ad
    have s := hub_lower hb he
    have huge : 2*(16*k+2) < (k+1)*(k+2) := by nlinarith
    have bound (v : ℕ) (hv : v ∈ strip b) : v ≤ 8*k+1 := by
      have h := (mem_Icc.mp (mem_toList.mp
        (he.mem_iff.mp (List.mem_cons_of_mem c hv)))).2
      rw [List.sum_replicate,Nat.nsmul_eq_mul] at h
      omega
    obtain ⟨x,r,rfl⟩ := List.exists_cons_of_ne_nil (show b ≠ [] by
      rintro rfl
      have := congrArg List.length hb
      simp at this
      omega)
    have hlen : x.length = 4 := by
      have hw := List.mem_map_of_mem (f := List.length) (List.mem_cons_self (l := r) (a := x))
      rw [hb,List.mem_replicate] at hw
      exact hw.2
    obtain ⟨p,q,t,⟨e,v⟩,rfl⟩ := List.length_eq_four.mp hlen
    have eq : e + v = c + spokes ((p::q::t::(e,v)::[]) :: r) := by
      have ha := hf.1
      obtain ⟨p1,p2⟩ := p
      obtain ⟨q1,q2⟩ := q
      obtain ⟨t1,t2⟩ := t
      let f := ha.2.2
      let g := f.2.2
      let z := g.2.2
      exact alternating (Nat.le_of_lt_succ low) hh ha.1 f.1 g.1 z.1
        hf.2.1 ha.2.1 f.2.1 g.2.1
    obtain ⟨p1,p2⟩ := p
    obtain ⟨q1,q2⟩ := q
    obtain ⟨t1,t2⟩ := t
    have be := bound e (by simp [strip,word])
    have bv := bound v (by simp [strip,word])
    omega
  obtain ⟨W,had,le⟩ := small_palette k
  exact ⟨⟨W,had,le.antisymm (lower W had)⟩,lower⟩

#print axioms transfer
#print axioms exact_value
#print axioms two
#print axioms minimum
#print axioms small_palette
#print axioms large

end Spider

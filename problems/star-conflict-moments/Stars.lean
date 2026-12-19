import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

noncomputable section
open Finset Filter Topology
namespace Stars

def F (n : ℕ) : ℕ → ℝ
  | 0 => 1
  | k+1 => F n k * n / ((n : ℝ) - k)

def diff (f : ℕ → ℝ) : ℕ → ℕ → ℝ
  | 0, k => f k
  | j+1, k => diff f j (k+1) - diff f j k

variable {n k j : ℕ}

lemma denom (h : k < n) : 0 < (n : ℝ) - k := sub_pos.mpr (by exact_mod_cast h)

lemma F_step (h : k < n) :
    ((n : ℝ) - k) * F n (k+1) = (n : ℝ) * F n k := by
  rw [F, mul_div_cancel₀ _ (denom h).ne', mul_comm]

lemma F_nonneg (h : k ≤ n) : 0 ≤ F n k := by
  induction k with
  | zero => simp [F]
  | succ k ih =>
    rw [F]
    exact div_nonneg (mul_nonneg (ih (by omega)) (by positivity)) (denom h).le

lemma first (h : k < n) :
    ((n : ℝ) - k) * diff (F n) 1 k = k * F n k := by
  rw [diff, diff, diff, mul_sub, F_step h]
  ring

lemma higher (h : k + j + 2 ≤ n) :
    ((n : ℝ) - k) * diff (F n) (j+2) k =
      k * diff (F n) (j+1) k + (j+1 : ℝ) * diff (F n) j (k+2) := by
  induction j generalizing k with
  | zero =>
    have a := first (n:=n) (k:=k+1) (by omega)
    have b := first (n:=n) (k:=k) (by omega)
    simp only [diff, Nat.cast_add, Nat.cast_one, Nat.cast_zero] at *
    linear_combination a - b
  | succ j ih =>
    have a := ih (k:=k+1) (by omega)
    have b := ih (k:=k) (by omega)
    simp only [Nat.cast_succ] at *
    rw [show j+1+2 = j+2+1 by omega, diff]
    simp only [diff] at a b ⊢
    linear_combination a - b

lemma absmono (h : k + j ≤ n) : 0 ≤ diff (F n) j k := by
  induction j using Nat.twoStepInduction generalizing k with
  | zero => exact F_nonneg (by omega)
  | one =>
    apply nonneg_of_mul_nonneg_right _ (denom (show k < n by omega))
    rw [first (by omega)]
    exact mul_nonneg (by positivity) (F_nonneg (by omega))
  | more j ih ih' =>
    apply nonneg_of_mul_nonneg_right _ (denom (show k < n by omega))
    rw [higher h]
    exact add_nonneg (mul_nonneg (by positivity) (ih' (by omega)))
      (mul_nonneg (by positivity) (ih (by omega)))

def T (n : ℕ) : List ℕ → ℕ → ℝ
  | [], k => F n k
  | d::ds, k => ((d : ℝ) * T n ds (k+1) - T n ds k) / (d-1 : ℝ)

lemma T_diff (d : ℕ) (ds : List ℕ) (j k : ℕ) :
    diff (T n (d::ds)) j k = ((d : ℝ) * diff (T n ds) j (k+1) -
      diff (T n ds) j k) / (d-1 : ℝ) := by
  induction j generalizing k with
  | zero => simp [diff, T]
  | succ j ih =>
    rw [diff, ih, ih, diff, diff]
    ring

lemma T_mono {ds : List ℕ} (hd : ∀ d ∈ ds, 2 ≤ d) (h : k + j + ds.length ≤ n) :
    0 ≤ diff (T n ds) j k := by
  induction ds generalizing k j with
  | nil =>
    rw [show T n [] = F n by funext a; rfl]
    exact absmono (by simpa using h)
  | cons d ds ih =>
    have hd' : ∀ x ∈ ds, 2 ≤ x := fun x hx => hd x (by simp [hx])
    have e : (2:ℝ) ≤ d := by exact_mod_cast hd d (by simp)
    simp only [List.length_cons] at h
    have u := ih hd' (k:=k+1) (j:=j) (by omega)
    have v := ih hd' (k:=k) (j:=j+1) (by omega)
    rw [diff] at v
    rw [T_diff]
    exact div_nonneg (by nlinarith) (by linarith)

lemma transfer {ds : List ℕ} (hd : ∀ d ∈ ds, 2 ≤ d) (h : k + 2 * ds.length ≤ n) :
    F n (k+ds.length) ≤ T n ds k ∧ T n ds k ≤ F n (k+2*ds.length) := by
  induction ds generalizing k with
  | nil => simp [T]
  | cons d ds ih =>
    have hd' : ∀ x ∈ ds, 2 ≤ x := fun x hx => hd x (by simp [hx])
    have e : (2:ℝ) ≤ d := by exact_mod_cast hd d (by simp)
    simp only [List.length_cons] at h ⊢
    have u := T_mono hd' (n:=n) (k:=k) (j:=1) (by omega)
    have v := T_mono hd' (n:=n) (k:=k) (j:=2) (by omega)
    simp only [diff] at u v
    rw [T, show k+(ds.length+1) = k+1+ds.length by omega,
        show k+2*(ds.length+1) = k+2+2*ds.length by omega]
    constructor
    · apply le_trans (ih hd' (k:=k+1) (by omega)).1
      rw [le_div_iff₀ (by linarith : 0 < (d:ℝ)-1)]
      linarith
    · apply le_trans _ (ih hd' (k:=k+2) (by omega)).2
      rw [div_le_iff₀ (by linarith : 0 < (d:ℝ)-1)]
      nlinarith [mul_nonneg (sub_nonneg.mpr e) (show 0 ≤ T n ds (k+2) - T n ds (k+1) by linarith)]

variable (C : Fin n → Finset (Fin n))
def Board (s : Finset (Fin n)) : Prop :=
  (∀ i ∈ s, 2 ≤ (C i).card) ∧ (s : Set (Fin n)).PairwiseDisjoint C

lemma subboard {s t : Finset (Fin n)} (h : Board C s) (hs : t ⊆ s) : Board C t :=
  ⟨fun i hi => h.1 i (hs hi), fun _ hi _ hj ne => h.2 (hs hi) (hs hj) ne⟩

def hit (i x : Fin n) : ℝ := if x ∈ C i then (n:ℝ) / (C i).card else 0

def W (s : Finset (Fin n)) (p : Equiv.Perm (Fin n)) : ℝ := ∏ i ∈ s, hit C i (p i)

lemma swap_sum {s : Finset (Fin n)} {i : Fin n} (h : Board C (insert i s)) (hi : i ∉ s)
    (p : Equiv.Perm (Fin n)) :
    ∑ j ∈ sᶜ, W C (insert i s) (p * Equiv.swap i j) = n * W C s p := by
  have step (j : Fin n) (hj : j ∈ sᶜ) :
      W C (insert i s) (p * Equiv.swap i j) = hit C i (p j) * W C s p := by
    simp only [W, prod_insert hi, Equiv.Perm.mul_apply, Equiv.swap_apply_left]
    congr 1
    refine prod_congr rfl fun l hl => ?_
    rw [Equiv.swap_apply_of_ne_of_ne (show l ≠ i from ne_of_mem_of_not_mem hl hi)
      (ne_of_mem_of_not_mem hl (mem_compl.mp hj))]
  rw [sum_congr rfl step]
  by_cases z : W C s p = 0
  · simp [z]
  have small (j : Fin n) (_ : j ∈ univ) (hj : j ∉ sᶜ) : hit C i (p j) = 0 := by
    have hj' : j ∈ s := by simpa using hj
    have hmem : p j ∈ C j := by
      by_contra hn
      exact z (prod_eq_zero hj' (by simp [hit, hn]))
    have hd := h.2 (show i ∈ insert i s by simp) (mem_insert_of_mem hj') (ne_of_mem_of_not_mem hj' hi).symm
    exact if_neg (fun e => disjoint_left.mp hd e hmem)
  rw [← sum_mul, sum_subset (subset_univ sᶜ) small, Equiv.sum_comp p (hit C i)]
  have pos : (0:ℝ) < (C i).card := by exact_mod_cast (show 0 < (C i).card from by
    have := h.1 i (by simp)
    omega)
  simp only [hit, ← sum_filter, filter_mem_eq_inter, univ_inter, sum_const, nsmul_eq_mul]
  rw [mul_div_cancel₀ _ pos.ne']

lemma forcing {s : Finset (Fin n)} (h : Board C s) :
    ∑ p, W C s p = Fintype.card (Equiv.Perm (Fin n)) * F n s.card := by
  induction s using Finset.induction_on with
  | empty => simp [W, F]
  | @insert i s hi ih =>
    have small := subboard C h (subset_insert i s)
    have lt : s.card < n := by
      have q := card_le_univ (insert i s)
      rw [Fintype.card_fin, card_insert_of_notMem hi] at q
      omega
    have a : (n - (s.card:ℝ)) * ∑ p, W C (insert i s) p =
        n * ∑ p, W C s p := by
      calc
        _ = ∑ _j ∈ sᶜ, ∑ p, W C (insert i s) p := by
          rw [sum_const, nsmul_eq_mul, card_compl, Fintype.card_fin, Nat.cast_sub lt.le]
        _ = ∑ j ∈ sᶜ, ∑ p, W C (insert i s) (p * Equiv.swap i j) := by
          refine sum_congr rfl fun j _ => ?_
          exact (Equiv.sum_comp (Equiv.mulRight (Equiv.swap i j)) (W C (insert i s))).symm
        _ = _ := by
          rw [sum_comm, mul_sum]
          exact sum_congr rfl fun p _ => swap_sum C h hi p
    apply mul_left_cancel₀ (denom lt).ne'
    rw [a, ih small, card_insert_of_notMem hi, mul_left_comm ((n:ℝ) - s.card) (Fintype.card _ : ℝ), F_step lt]
    ring

def row (i x : Fin n) : ℝ :=
  ((C i).card * hit C i x - 1) / ((C i).card - 1 : ℝ)

def aux (s t : Finset (Fin n)) : ℝ :=
  ∑ p : Equiv.Perm (Fin n), W C t p * ∏ i ∈ s, row C i (p i)

lemma aux_step {s t : Finset (Fin n)} {i : Fin n} (hi : i ∉ s) (hi' : i ∉ t) :
    aux C (insert i s) t =
      ((C i).card * aux C s (insert i t) - aux C s t) / ((C i).card - 1 : ℝ) := by
  simp only [aux, W, prod_insert hi, prod_insert hi', row, mul_sum, ← sum_sub_distrib,
    div_eq_mul_inv, sum_mul]
  refine sum_congr rfl fun p _ => ?_
  ring

lemma representation {s : Finset (Fin n)} (h : Board C s) :
    ∃ ds : List ℕ, ds.length = s.card ∧ (∀ d ∈ ds, 2 ≤ d) ∧
    ∀ t, Disjoint s t → Board C (s ∪ t) →
      aux C s t = Fintype.card (Equiv.Perm (Fin n)) * T n ds t.card := by
  induction s using Finset.induction_on with
  | empty =>
    refine ⟨[], by simp, by simp, fun t _ ht => ?_⟩
    simpa [aux, T] using forcing C (s:=t) (by simpa using ht)
  | @insert i s hi ih =>
    obtain ⟨ds, hl, hd, eq⟩ := ih (subboard C h (subset_insert i s))
    refine ⟨(C i).card::ds, by simp [hl, hi], ?_, fun t sep ht => ?_⟩
    · simp only [List.forall_mem_cons]
      exact ⟨h.1 i (by simp), hd⟩
    rw [disjoint_insert_left] at sep
    rw [aux_step C hi sep.1, eq (insert i t) (disjoint_insert_right.mpr ⟨hi,sep.2⟩)
      (by simpa [insert_union, union_insert] using ht), eq t sep.2
      (subboard C ht (union_subset_union (subset_insert i s) (Subset.refl _))),
      card_insert_of_notMem sep.1, T]
    ring

def moment (s : Finset (Fin n)) : ℝ :=
  (∑ p : Equiv.Perm (Fin n), ∏ i ∈ s, ∏ x ∈ C i,
    ((if p i = x then (1:ℝ) else 0) - 1/n)) / Fintype.card (Equiv.Perm (Fin n))

def leading (s : Finset (Fin n)) : ℝ :=
  ∏ i ∈ s, ((-1:ℝ)/n) ^ (C i).card * (1 - (C i).card : ℝ)

lemma factor (i x : Fin n) (hd : 2 ≤ (C i).card) :
    (∏ y ∈ C i, ((if x = y then (1:ℝ) else 0) - 1/n)) =
      ((-1:ℝ)/n) ^ (C i).card * (1 - (C i).card : ℝ) * row C i x := by
  have hn : (n : ℝ) ≠ 0 := by exact_mod_cast (Fin.pos x).ne'
  have e : (2:ℝ) ≤ (C i).card := by exact_mod_cast hd
  have u : ((C i).card:ℝ) ≠ 0 := by linarith
  have v : ((C i).card:ℝ) - 1 ≠ 0 := by linarith
  have c (y : Fin n) : (if x = y then (1:ℝ) else 0) - 1/n =
      ((-1:ℝ)/n) * (if x = y then 1 - (n:ℝ) else 1) := by
    split <;> field_simp <;> ring
  simp only [c, prod_mul_distrib, prod_const, prod_ite_eq, row, hit]
  split <;> field_simp <;> ring

lemma room {s : Finset (Fin n)} (h : Board C s) : 2*s.card ≤ n := by
  calc
    _ = ∑ _i ∈ s, 2 := by simp [mul_comm]
    _ ≤ ∑ i ∈ s, (C i).card := sum_le_sum h.1
    _ = (s.biUnion C).card := (card_biUnion h.2).symm
    _ ≤ n := by simpa using card_le_univ (s.biUnion C)

theorem sandwich {s : Finset (Fin n)} (hn : 0 < n) (h : Board C s) :
    F n s.card ≤ moment C s / leading C s ∧ moment C s / leading C s ≤ F n (2*s.card) := by
  have size := room C h
  obtain ⟨ds, hl, hd, eq⟩ := representation C h
  specialize eq ∅ (by simp) (by simpa using h)
  simp only [aux, W, prod_empty, one_mul, card_empty] at eq
  have v : leading C s ≠ 0 := by
    apply prod_ne_zero_iff.mpr
    intro i hi
    have e : (2:ℝ) ≤ (C i).card := by exact_mod_cast h.1 i hi
    exact mul_ne_zero (pow_ne_zero _ (by positivity : (-1:ℝ)/n ≠ 0)) (by linarith)
  have pos : (Fintype.card (Equiv.Perm (Fin n)) : ℝ) ≠ 0 := by positivity
  have norm : moment C s / leading C s = T n ds 0 := by
    rw [moment]
    have item (p : Equiv.Perm (Fin n)) :
        (∏ i ∈ s, ∏ x ∈ C i, ((if p i = x then (1:ℝ) else 0) - 1/n)) =
          leading C s * ∏ i ∈ s, row C i (p i) := by
      rw [leading, ← prod_mul_distrib]
      exact prod_congr rfl fun i hi => factor C i (p i) (h.1 i hi)
    simp only [item, ← mul_sum, eq]
    field_simp
  rw [norm]
  simpa [hl] using transfer hd (n:=n) (k:=0) (by omega)

def pairs (k : ℕ) : ℝ := k * ((k:ℝ)-1)/2

lemma compare (h : k ≤ n) :
    1 ≤ F n k ∧ pairs k ≤ n * (F n k - 1) ∧ ((n:ℝ)-pairs k) * F n k ≤ n := by
  induction k with
  | zero => simp [F,pairs]
  | succ k ih =>
    obtain ⟨u,v,w⟩ := ih (by omega)
    have d := absmono (n:=n) (k:=k) (j:=1) h
    simp only [diff] at d
    have e := F_step (n:=n) (k:=k) h
    have t : 1 ≤ F n (k+1) := by linarith
    have p : pairs (k+1) = pairs k + k := by simp only [pairs, Nat.cast_succ]; ring
    have r : 0 ≤ pairs k := by
      cases k <;> simp [pairs]
      positivity
    rw [p]
    refine ⟨t, ?_, ?_⟩
    · nlinarith [mul_nonneg (show (0:ℝ) ≤ k by positivity) (sub_nonneg.mpr t)]
    · nlinarith [mul_nonneg r d]

theorem error {s : Finset (Fin n)} (hn : 0 < n) (h : Board C s) :
    let R := moment C s / leading C s
    1 ≤ R ∧ pairs s.card ≤ n * (R - 1) ∧ ((n:ℝ)-pairs (2*s.card)) * R ≤ n := by
  obtain ⟨u,v⟩ := sandwich C hn h
  have size := room C h
  obtain ⟨a,b,_⟩ := compare (n:=n) (k:=s.card) (by omega)
  refine ⟨a.trans u, b.trans (mul_le_mul_of_nonneg_left (sub_le_sub_right u 1) (by positivity)), ?_⟩
  by_cases g : 0 ≤ (n:ℝ)-pairs (2*s.card)
  · exact (mul_le_mul_of_nonneg_left v g).trans (compare size).2.2
  · exact le_trans (mul_nonpos_of_nonpos_of_nonneg (le_of_not_ge g) (by linarith : 0 ≤ moment C s / leading C s)) (by positivity)

theorem threshold (cols : (m : ℕ) → Fin m → Finset (Fin m))
    (S : (m : ℕ) → Finset (Fin m)) (ok : ∀ m, Board (cols m) (S m)) :
    Tendsto (fun m => moment (cols m) (S m) / leading (cols m) (S m)) atTop (𝓝 1) ↔
    Tendsto (fun m => ((S m).card:ℝ)^2 / m) atTop (𝓝 0) := by
  let R (m : ℕ) := moment (cols m) (S m) / leading (cols m) (S m)
  let q (m : ℕ) := ((S m).card:ℝ)^2 / m
  change Tendsto R atTop (𝓝 1) ↔ Tendsto q atTop (𝓝 0)
  constructor
  · intro hr
    have bound : Tendsto (fun m : ℕ => 4 * (R m - 1) + 1 / (m:ℝ)) atTop (𝓝 0) := by
      simpa using (((hr.sub_const 1).const_mul 4).add
        (tendsto_one_div_atTop_nhds_zero_nat (𝕜:=ℝ)))
    apply squeeze_zero' (Eventually.of_forall (fun m => by dsimp [q]; positivity)) _ bound
    filter_upwards [eventually_gt_atTop 0] with m hm
    have e : pairs (S m).card ≤ m * (R m - 1) := (error _ hm (ok m)).2.1
    have p : 0 < (m:ℝ) := by exact_mod_cast hm
    dsimp only [q]
    rw [div_le_iff₀ p, add_mul, div_mul_cancel₀ _ p.ne']
    unfold pairs at e
    nlinarith [sq_nonneg (((S m).card:ℝ)-1)]
  · intro hq
    have low : ∀ᶠ m in atTop, 1 ≤ R m := by
      filter_upwards [eventually_gt_atTop 0] with m hm
      exact (error _ hm (ok m)).1
    have d : Tendsto (fun m => 1 - 2 * q m) atTop (𝓝 1) := by
      simpa using (hq.const_mul 2).const_sub 1
    have bound : Tendsto (fun m => 1 / (1 - 2 * q m)) atTop (𝓝 1) := by
      simpa [Pi.div_def] using (tendsto_const_nhds (x:=(1:ℝ))).div d one_ne_zero
    apply tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds bound low
    filter_upwards [eventually_gt_atTop 0, d.eventually (lt_mem_nhds (by norm_num : (0:ℝ) < 1)), low]
      with m hm hd hr
    have e : ((m:ℝ)-pairs (2*(S m).card)) * R m ≤ m := (error _ hm (ok m)).2.2
    have p : 0 < (m:ℝ) := by exact_mod_cast hm
    rw [le_div_iff₀ (show 0 < 1 - 2*q m from hd)]
    dsimp only [q]
    field_simp
    simp only [pairs, Nat.cast_mul, Nat.cast_ofNat] at e
    nlinarith [mul_nonneg (show 0 ≤ ((S m).card:ℝ) by positivity) (show 0 ≤ R m by linarith)]

#print axioms Stars.sandwich
#print axioms Stars.error
#print axioms Stars.threshold

end Stars

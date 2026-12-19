import Mathlib.Analysis.Subadditive
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Data.Int.Interval
import Mathlib.Order.ConditionallyCompleteLattice.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

noncomputable section
open Finset Filter Topology

namespace Shifts

def bit (A : Set ℤ) (x : ℤ) : ℕ := by
  classical
  exact if x ∈ A then 1 else 0

def run (A : Set ℤ) (n : ℕ) (x : ℤ) := ∑ i ∈ range n, bit A (x-i)
def best (A : Set ℤ) (n : ℕ) := sSup (Set.range (run A n))
def peak (A : Set ℤ) (n : ℕ) : ℝ := best A n

variable (A : Set ℤ) (n : ℕ)

lemma cap (x : ℤ) : run A n x ≤ n := calc
  _ ≤ ∑ _ ∈ range n, 1 := sum_le_sum (fun i _ => by unfold bit; split <;> simp)
  _ = _ := by simp

lemma top (x : ℤ) : run A n x ≤ best A n :=
  le_csSup ⟨n,by rintro _ ⟨z,rfl⟩; exact cap A n z⟩ (Set.mem_range_self x)

lemma attained : ∃ x : ℤ, run A n x = best A n :=
  (Set.range_nonempty (run A n)).csSup_mem
    ((Set.finite_Iic n).subset (by rintro _ ⟨z,rfl⟩; exact cap A n z))

lemma subadd : Subadditive (peak A) := by
  intro m k
  obtain ⟨x,h⟩ := attained A (m+k)
  have e : run A (m+k) x = run A m x + run A k (x-m) := by
    rw [run, sum_range_add, run, run]
    congr 1
    refine sum_congr rfl fun i _ => ?_
    rw [Nat.cast_add, sub_add_eq_sub_sub]
  unfold peak
  rw [← h,e,Nat.cast_add]
  exact_mod_cast Nat.add_le_add (top A m x) (top A k (x-m))

def density := (subadd A).lim

theorem limit : Tendsto (fun n : ℕ => peak A n / n) atTop (𝓝 (density A)) := by
  apply (subadd A).tendsto_lim
  refine ⟨0, ?_⟩
  rintro _ ⟨i,rfl⟩
  dsimp [peak]
  positivity

def depth (H : Finset ℤ) (x : ℤ) : ℕ := ∑ h ∈ H, bit A (x-h)

def score (H F : Finset ℤ) (w : ℤ → ℝ) (t : ℕ) : ℝ :=
  ∑ f ∈ F, w f * (depth A H (f-t) : ℝ)

def Menu (H : Finset ℤ) (M : ℝ) : Prop :=
  ∃ R : ℕ, ∀ (F : Finset ℤ) (w : ℤ → ℝ), (∀ f ∈ F, 0 ≤ w f) →
    ∃ t ∈ range R, score A H F w t ≤ M * ∑ f ∈ F, w f

def thick (x : ℤ) (n r : ℕ) := Icc (x-n-r+1) (x+r)

lemma thick_size (x : ℤ) (r : ℕ) : (thick x n r).card = n + 2*r := by
  rw [thick,Int.card_Icc]
  omega

lemma window (x : ℤ) {r : ℕ} {h : ℤ} {t : ℕ} (e : h.natAbs + t ≤ r) :
    run A n x ≤ ∑ f ∈ thick x n r, bit A (f-t-h) := by
  let g (i : ℕ) := x-i+t+h
  have sub : (range n).image g ⊆ thick x n r := by
    intro y hy
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hy
    rw [mem_range] at hi
    rw [thick,mem_Icc]
    unfold g
    omega
  calc
    _ = ∑ f ∈ (range n).image g, bit A (f-t-h) := by
      rw [sum_image (show Set.InjOn g (range n : Finset ℕ) from by
        intro i _ j _ h
        unfold g at h
        omega)]
      refine sum_congr rfl fun i _ => ?_
      rw [show g i - t - h = x - i by unfold g; omega]
    _ ≤ _ := sum_le_sum_of_subset sub


variable {A : Set ℤ} {H : Finset ℤ} {M : ℝ}

theorem lower (h : Menu A H M) : (H.card:ℝ) * density A ≤ M := by
  obtain ⟨R,ok⟩ := h
  let r := H.sup Int.natAbs + R
  have b (n : ℕ) : (H.card:ℝ) * peak A n ≤ M * ((n:ℝ)+2*r) := by
    obtain ⟨x,hx⟩ := attained A n
    obtain ⟨t,ht,hh⟩ := ok (thick x n r) (fun _ => 1) (by simp)
    simp only [score, one_mul, sum_const, nsmul_eq_mul, mul_one, thick_size, Nat.cast_add,
      Nat.cast_mul, Nat.cast_ofNat] at hh
    apply le_trans _ hh
    have a : H.card * best A n ≤ ∑ f ∈ thick x n r, depth A H (f-t) := by
      unfold depth
      rw [sum_comm, ← hx, ← smul_eq_mul, ← sum_const]
      refine sum_le_sum fun i hi => window A n x ?_
      exact Nat.add_le_add (le_sup (f:=Int.natAbs) hi) (mem_range.mp ht).le
    unfold peak
    exact_mod_cast a
  have l : Tendsto (fun n : ℕ => (H.card:ℝ) * (peak A n / n)) atTop
      (𝓝 (H.card * density A)) := (limit A).const_mul _
  have u : Tendsto (fun n : ℕ => M * (1 + 2*(r:ℝ)*(1/(n:ℝ)))) atTop (𝓝 M) := by
    simpa using (((tendsto_one_div_atTop_nhds_zero_nat (𝕜:=ℝ)).const_mul
      (2*(r:ℝ))).const_add 1).const_mul M
  apply le_of_tendsto_of_tendsto l u
  filter_upwards [eventually_gt_atTop 0] with n hn
  have pos : (0:ℝ) < n := by exact_mod_cast hn
  field_simp
  exact b n

lemma depth_sum (A : Set ℤ) (H : Finset ℤ) (x : ℤ) (R : ℕ) :
    (∑ t ∈ range R, (depth A H (x-t) : ℝ)) ≤ H.card * peak A R := by
  have a : (∑ t ∈ range R, depth A H (x-t)) ≤ H.card * best A R := by
    unfold depth
    rw [sum_comm, ← smul_eq_mul, ← sum_const]
    refine sum_le_sum fun h _ => le_trans ?_ (top A R (x-h))
    exact le_of_eq (sum_congr rfl fun t _ => by rw [show x - (t:ℤ) - h = x - h - t by omega])
  unfold peak
  exact_mod_cast a

theorem upper (h : (H.card:ℝ) * density A < M) : Menu A H M := by
  have l := ((limit A).const_mul (H.card:ℝ)).eventually (gt_mem_nhds h)
  obtain ⟨R,e,hR⟩ := (l.and (eventually_gt_atTop 0)).exists
  have hR' : (0:ℝ) < R := by exact_mod_cast hR
  have d : (H.card:ℝ)* peak A R ≤ (R:ℝ) * M := by
    change (H.card:ℝ) * (peak A R / R) < M at e
    rw [← mul_div_assoc, div_lt_iff₀ hR',mul_comm M] at e
    exact e.le
  refine ⟨R, fun F w hw => ?_⟩
  apply exists_le_of_sum_le (nonempty_range_iff.mpr hR.ne')
  unfold score
  rw [sum_comm, sum_const,card_range,nsmul_eq_mul,← mul_assoc,mul_sum]
  refine sum_le_sum fun f hf => ?_
  rw [← mul_sum,mul_comm _ (w f)]
  exact mul_le_mul_of_nonneg_left ((depth_sum A H f R).trans d) (hw f hf)

lemma packed {m : ℕ} (h : ∀ x, depth A H x ≤ m) :
    (H.card:ℝ) * density A ≤ m := by
  apply lower
  refine ⟨1, fun F w hw => ⟨0,by simp,?_⟩⟩
  rw [score,mul_sum]
  refine sum_le_sum fun f hf => ?_
  rw [mul_comm _ (w f)]
  exact mul_le_mul_of_nonneg_left (by exact_mod_cast h (f-↑(0:ℕ))) (hw f hf)

def diff (A : Set ℤ) := {x : ℤ | ∃ a ∈ A, ∃ b ∈ A, x = a-b}

def touches (A : Set ℤ) (s f : ℤ) : Prop :=
  ∃ a ∈ A, ∃ b ∈ A, a+s = b+f

lemma edge (A : Set ℤ) (h f : ℤ) (t : ℕ) :
    (f-t-h) ∈ diff A ↔ touches A (h+t) f := by
  constructor
  · rintro ⟨a,ha,b,hb,e⟩
    exact ⟨a,ha,b,hb,by omega⟩
  · rintro ⟨a,ha,b,hb,e⟩
    exact ⟨a,ha,b,hb,by omega⟩

open Classical in
def crossings (A : Set ℤ) (H F : Finset ℤ) (w : ℤ → ℝ) (t : ℕ) : ℝ :=
  ∑ f ∈ F, w f * ((H.filter fun h => touches A (h+t) f).card : ℝ)

lemma exact_score (A : Set ℤ) (H F : Finset ℤ) (w : ℤ → ℝ) (t : ℕ) :
    crossings A H F w t = score (diff A) H F w t := by
  classical
  rw [crossings,score]
  refine sum_congr rfl fun f _ => ?_
  simp [depth, bit, edge]

def property (A : Set ℤ) (K : ℝ) : Prop :=
  ∀ (H : Finset ℤ) (z : ℤ), z ∉ H → ∀ m : ℕ, 0 < m →
    (∀ x, depth A (insert z H) x ≤ m) →
    ∃ R : ℕ, ∀ (F : Finset ℤ) (w : ℤ → ℝ), (∀ f ∈ F, 0 ≤ w f) →
      ∃ t ∈ range R, crossings A H F w t ≤ K*m * ∑ f ∈ F, w f

def initial (n : ℕ) : Finset ℤ := (range n).image Nat.cast

lemma init_size (n : ℕ) : (initial n).card = n := by
  rw [initial,card_image_of_injective _ Nat.cast_injective,card_range]

lemma init_bound (A : Set ℤ) (n : ℕ) (x : ℤ) :
    depth A (insert (n:ℤ) (initial n)) x ≤ best A n + 1 := by
  have e : (n:ℤ) ∉ initial n := by simp [initial]
  have a : depth A (initial n) x = run A n x := by
    rw [depth,initial,sum_image (Nat.cast_injective.injOn)]
    rfl
  rw [depth,sum_insert e,← depth,a, add_comm]
  exact Nat.add_le_add (top A n x) (by unfold bit; split <;> simp)

theorem question_1_3 (A : Set ℤ) {K : ℝ} (k : 1 ≤ K) :
    density (diff A) ≤ K * density A ↔ property A K := by
  simp only [property, exact_score]
  constructor
  · intro h H z hz m hm bound
    have a := packed bound
    rw [card_insert_of_notMem hz, Nat.cast_add,Nat.cast_one] at a
    apply upper
    have strict : H.card * density A < m := by
      by_cases p : 0 < density A
      · nlinarith
      · have pos := mul_nonpos_of_nonneg_of_nonpos (show (0:ℝ) ≤ H.card by positivity)
          (le_of_not_gt p)
        exact lt_of_le_of_lt pos (by exact_mod_cast hm)
    calc
      _ ≤ H.card * (K * density A) := mul_le_mul_of_nonneg_left h (by positivity)
      _ = K * (H.card * density A) := by ring
      _ < K * m := mul_lt_mul_of_pos_left strict (by linarith)
  · intro h
    have t : Tendsto (fun n : ℕ => K * (peak A n / n + 1/(n:ℝ))) atTop (𝓝 (K*density A)) := by
      simpa using ((limit A).add (tendsto_one_div_atTop_nhds_zero_nat (𝕜:=ℝ))).const_mul K
    apply le_of_tendsto_of_tendsto tendsto_const_nhds t
    filter_upwards [eventually_gt_atTop 0] with n hn
    have p : (0:ℝ) < n := by exact_mod_cast hn
    have m : Menu (diff A) (initial n) (K * (↑(best A n + 1) : ℝ)) :=
      h (initial n) n (by simp [initial]) (best A n + 1) (by omega) (init_bound A n)
    have e := lower m
    rw [init_size,Nat.cast_add,Nat.cast_one] at e
    rw [← add_div, ← mul_div_assoc, le_div_iff₀ p, mul_comm]
    exact e

open Classical in
def closedCount (B : Set ℤ) (l : ℤ) (k : ℕ) :=
  ((Icc l (l+k)).filter (· ∈ B)).card

theorem endpoints (B : Set ℤ) (l : ℤ) (k : ℕ) :
    closedCount B l k = run B (k+1) (l+k) := by
  classical
  let f (i : ℕ) := l+k-i
  have e : (range (k+1)).image f = Icc l (l+k) := by
    ext j
    rw [mem_image,mem_Icc]
    constructor
    · rintro ⟨i,hi,rfl⟩
      rw [mem_range] at hi
      unfold f
      omega
    · intro h
      exact ⟨(l+k-j).toNat, mem_range.mpr (by omega), by unfold f; omega⟩
  have inj : Set.InjOn f (range (k+1) : Finset ℕ) := by
    intro i _ j _ h
    unfold f at h
    omega
  have eq : ∑ x ∈ Icc l (l+k), bit B x = run B (k+1) (l+k) := by
    rw [← e, sum_image inj]
    rfl
  rw [← eq]
  simp [closedCount, bit]

theorem closed_limit (B : Set ℤ) :
    Tendsto (fun m : ℕ => (↑(sSup (Set.range (fun l => closedCount B l m))) : ℝ) / m)
      atTop (𝓝 (density B)) := by
  have eq (m : ℕ) : Set.range (fun l => closedCount B l m) = Set.range (run B (m+1)) := by
    ext x
    constructor
    · rintro ⟨l,rfl⟩
      exact ⟨l+m,(endpoints B l m).symm⟩
    · rintro ⟨l,rfl⟩
      exact ⟨l-m,by simp only [endpoints,sub_add_cancel]⟩
  have u := (limit B).comp (tendsto_add_atTop_nat 1)
  have t : Tendsto (fun m : ℕ => 1 + 1/(m:ℝ)) atTop (𝓝 1) := by
    simpa using (tendsto_one_div_atTop_nhds_zero_nat (𝕜:=ℝ)).const_add 1
  have d := u.mul t
  rw [mul_one] at d
  apply d.congr'
  filter_upwards [eventually_gt_atTop 0] with m hm
  rw [eq]
  have hp : (0:ℝ) < m := by exact_mod_cast hm
  change peak B (m+1) / (↑(m+1) : ℝ) * (1 + 1/(m:ℝ)) = peak B (m+1) / m
  rw [Nat.cast_add,Nat.cast_one]
  field_simp

#print axioms Shifts.closed_limit
#print axioms Shifts.question_1_3
#print axioms Shifts.limit
#print axioms Shifts.lower
#print axioms Shifts.upper
end Shifts

import Mathlib.Data.List.Nodup
import Mathlib.Data.List.Range
import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Tactic.Linarith

namespace CRY

def vectors : ℕ → ℕ → List (List ℕ)
  | 0, n => [[n]]
  | k+1, n => (List.range (n+1)).flatMap fun j =>
      (vectors k (n-j)).map (j :: ·)

theorem mem_vectors (k n : ℕ) (r : List ℕ) :
    r ∈ vectors k n ↔ r.length = k+1 ∧ r.sum = n := by
  induction k generalizing n r with
  | zero =>
    rcases r with _ | ⟨i, _ | ⟨j,rs⟩⟩ <;> simp [vectors]
  | succ k ih =>
    cases r with
    | nil => simp [vectors]
    | cons j r =>
      simp [vectors,ih]
      omega

def legal : List ℕ → List (List ℕ) → Prop
  | [], rows => rows = []
  | _ :: _, [] => False
  | d :: ds, r :: rows =>
      r.length = ds.length + 1 ∧ r.sum = d ∧ legal (List.zipWith (· + ·) ds r) rows
termination_by structural _ rows => rows

def matrices : ℕ → List ℕ → List (List (List ℕ))
  | _, [] => [[]]
  | 0, _ :: _ => []
  | n+1, d :: ds =>
      (vectors ds.length d).flatMap fun r =>
        (matrices n (List.zipWith (· + ·) ds r)).map (r :: ·)

def count (d : List ℕ) : ℕ := (matrices d.length d).length

theorem source_balance (ds r : List ℕ) (h : r.length = ds.length + 1) :
    (List.zipWith (· + ·) ds r).sum + r.getLastD 0 = ds.sum + r.sum := by
  induction ds generalizing r with
  | nil =>
    rcases r with _ | ⟨i, _ | ⟨j,rs⟩⟩ <;> simp_all
  | cons d ds ih =>
    cases r with
    | nil => simp at h
    | cons v r =>
      have hr : r.length = ds.length + 1 := by simpa using h
      have hb := ih r hr
      cases r with
      | nil => simp at hr
      | cons t ts =>
        simp [List.getLastD] at hb ⊢
        omega

theorem conserves {ds : List ℕ} {rows : List (List ℕ)} (h : legal ds rows) :
    (rows.map fun r => r.getLastD 0).sum = ds.sum := by
  induction rows generalizing ds with
  | nil =>
    cases ds <;> simp_all [legal]
  | cons r rows ih =>
    cases ds with
    | nil => simp [legal] at h
    | cons d ds =>
      rw [legal] at h
      have hb := source_balance ds r h.1
      simp only [List.map_cons,List.sum_cons,ih h.2.2]
      omega

theorem branching {α : Type} (as : List α) (f : α → List (List α)) (ha : as.Nodup)
    (hf : ∀ a ∈ as, (f a).Nodup) :
    (as.flatMap fun a => (f a).map (a :: ·)).Nodup := by
  rw [List.nodup_flatMap]
  refine ⟨fun a h => (hf a h).map (fun _ _ e => (List.cons.inj e).2),?_⟩
  apply List.Pairwise.imp _ ha
  intro x y hxy
  apply List.disjoint_iff_ne.mpr
  intro s hs t ht he
  obtain ⟨_,_,rfl⟩ := List.mem_map.mp hs
  obtain ⟨_,_,rfl⟩ := List.mem_map.mp ht
  exact hxy (List.cons.inj he).1

theorem unique_vectors (k n : ℕ) : (vectors k n).Nodup := by
  induction k generalizing n with
  | zero => simp [vectors]
  | succ k ih =>
    rw [vectors]
    exact branching _ (fun j => vectors k (n-j)) List.nodup_range fun _ _ => ih _

theorem unique (n : ℕ) (d : List ℕ) : (matrices n d).Nodup := by
  induction n generalizing d with
  | zero => cases d <;> simp [matrices]
  | succ n ih =>
    cases d with
    | nil => simp [matrices]
    | cons d ds =>
      rw [matrices]
      exact branching _ (fun r => matrices n (List.zipWith (· + ·) ds r))
        (unique_vectors ..) fun _ _ => ih _

theorem exhaustive (ds : List ℕ) (rows : List (List ℕ)) :
    rows ∈ matrices ds.length ds ↔ legal ds rows := by
  induction rows generalizing ds with
  | nil => cases ds <;> simp [matrices,legal]
  | cons r rows ih =>
    cases ds with
    | nil => simp [matrices,legal]
    | cons d ds =>
      have h : ∀ r ∈ vectors ds.length d, (List.zipWith (· + ·) ds r).length = ds.length := by
        intro v hv
        simp [(mem_vectors ..).mp hv |>.1]
      simp only [List.length_cons,matrices,List.mem_flatMap,List.mem_map,
        List.cons.injEq,exists_eq_right_right,legal]
      constructor
      · rintro ⟨hr',hs⟩
        have len := h r hr'
        have h₂ := ih (List.zipWith (· + ·) ds r)
        rw [len] at h₂
        have hh := (mem_vectors ..).mp hr'
        exact ⟨hh.1,hh.2,h₂.mp hs⟩
      · rintro ⟨hl,hs,ht⟩
        have hr := (mem_vectors ..).mpr ⟨hl,hs⟩
        have hm := (ih _).mpr ht
        rw [h _ hr] at hm
        exact ⟨hr,hm⟩

theorem recurrence (d : ℕ) (ds : List ℕ) :
    count (d :: ds) = ((vectors ds.length d).map fun r =>
      count (List.zipWith (· + ·) ds r)).sum := by
  simp only [count,List.length_cons,matrices,List.length_flatMap,List.length_map]
  congr 1
  apply List.map_congr_left
  intro r hr
  simp [((mem_vectors ..).mp hr).1]

theorem one (x : ℕ) : count [x] = 1 := by simp [count,matrices,vectors]

theorem two (x y : ℕ) : count [x,y] = x+1 := by
  rw [recurrence]
  have ones (l : List ℕ) : (l.flatMap fun _ => [(1 : ℕ)]).sum = l.length := by
    induction l <;> simp_all [Nat.add_comm]
  simp [vectors,List.map_flatMap,one,ones]

def partialRows : ℕ → List ℕ → List (List (List ℕ))
  | _, [] => [[]]
  | 0, _ :: _ => []
  | n+1, d :: ds =>
      (vectors (ds.length+2) d).flatMap fun r =>
        (partialRows n (List.zipWith (· + ·) ds r)).map (r :: ·)

def slope (ds : List ℕ) := (partialRows ds.length ds).length

theorem unique_partial (n : ℕ) (ds : List ℕ) : (partialRows n ds).Nodup := by
  induction n generalizing ds with
  | zero => cases ds <;> simp [partialRows]
  | succ n ih =>
    cases ds with
    | nil => simp [partialRows]
    | cons d ds =>
      rw [partialRows]
      exact branching _ (fun r => partialRows n (List.zipWith (· + ·) ds r))
        (unique_vectors ..) fun _ _ => ih _

theorem slope_step (d : ℕ) (ds : List ℕ) :
    slope (d :: ds) = ((vectors (ds.length+2) d).map fun r =>
      slope (List.zipWith (· + ·) ds r)).sum := by
  simp only [slope,List.length_cons,partialRows,List.length_flatMap,List.length_map]
  congr 1
  apply List.map_congr_left
  intro r hr
  simp [((mem_vectors ..).mp hr).1,min_eq_left (show ds.length ≤ ds.length+2+1 by omega)]

def affine (b : ℕ) (f : ℕ → ℕ → ℕ) : Prop :=
  ∃ a, ∀ x y, f x y = a+x*b

theorem affine_sum {α : Type} (l : List α) (b : α → ℕ) (f : α → ℕ → ℕ → ℕ)
    (h : ∀ t ∈ l, affine (b t) (f t)) :
    affine (l.map b).sum fun x y => (l.map fun t => f t x y).sum := by
  induction l with
  | nil => exact ⟨0,by simp⟩
  | cons v vs ih =>
    obtain ⟨a,hab⟩ := h v (by simp)
    obtain ⟨c,hcd⟩ := ih fun t ht => h t (by simp [ht])
    refine ⟨a+c,fun x y => ?_⟩
    dsimp only at hcd ⊢
    simp only [List.map_cons,List.sum_cons,hab,hcd,Nat.mul_add]
    omega

theorem last_two (ds r : List ℕ) (hr : r.length = ds.length+3) :
    ∃ m n : ℕ, ∀ x y,
      List.zipWith (· + ·) (ds ++ [x,y]) r = List.zipWith (· + ·) ds r ++ [x+m,y+n] := by
  induction ds generalizing r with
  | nil =>
    rcases r with _ | ⟨a, _ | ⟨b,rs⟩⟩
    · simp at hr
    · simp at hr
    · exact ⟨a,b,fun _ _ => rfl⟩
  | cons d ds ih =>
    cases r with
    | nil => simp at hr
    | cons z r =>
      obtain ⟨m,n,he⟩ := ih r (by simpa using hr)
      exact ⟨m,n,by simp [he]⟩

theorem affine_count (ds : List ℕ) :
    affine (slope ds) fun x y => count (ds ++ [x,y]) := by
  suffices ∀ n, ∀ vs : List ℕ, vs.length = n →
      affine (slope vs) fun x y => count (vs ++ [x,y]) from this _ _ rfl
  intro n
  induction n with
  | zero =>
    intro vs hv
    have : vs = [] := by simpa using hv
    subst vs
    exact ⟨1,by simp [two,Nat.add_comm,slope,partialRows]⟩
  | succ n ih =>
    rintro (_ | ⟨d,vs⟩) hl
    · simp at hl
    have he : vs.length = n := by simpa using hl
    simp only [slope_step,List.cons_append,recurrence,List.length_append,List.length_cons,
      List.length_nil]
    refine affine_sum _ (fun r => slope (List.zipWith (· + ·) vs r)) (fun r x y => count (List.zipWith (· + ·) (vs ++ [x,y]) r)) ?_
    intro r hr
    obtain ⟨m,l,heq⟩ := last_two vs r ((mem_vectors ..).mp hr).1
    have hu : (List.zipWith (· + ·) vs r).length = n := by
      simp [((mem_vectors ..).mp hr).1,he,min_eq_left (show n ≤ n+2+1 by omega)]
    obtain ⟨a,hab⟩ := ih _ hu
    refine ⟨a+m*slope (List.zipWith (· + ·) vs r),fun x y => ?_⟩
    dsimp only at hab ⊢
    rw [heq,hab,Nat.add_mul]
    omega

def demand (w : List ℕ) (i : ℕ) : ℕ :=
  ((w.takeWhile fun j => j != i).filter fun j => decide (i < j)).length

def high (n : ℕ) (w : List ℕ) : List ℕ :=
  (List.range n).reverse.map fun i => demand w (i+3)

def cry (n : ℕ) (w : List ℕ) := count (high n w ++ [demand w 2, demand w 1])

def above (k : ℕ) (w : List ℕ) := w.filter (fun i => decide (k < i))

theorem ignore (k i : ℕ) (h : k < i) (w : List ℕ) :
    demand (above k w) i = demand w i := by
  induction w with
  | nil => rfl
  | cons j w ih =>
    by_cases hj : j = i
    · subst j
      simp [above,demand,h]
    · by_cases ht : k < j
      · by_cases e : i < j <;> simp [above,demand,ht,hj,e] at ih ⊢ <;> exact ih
      · have e : ¬i < j := by omega
        simpa [above,demand,ht,hj,e] using ih

theorem progression (n : ℕ) (core : List ℕ) :
    ∃ a b, ∀ w, above 2 w = core → cry n w = a + demand w 2 * b := by
  obtain ⟨a,h⟩ := affine_count (high n core)
  refine ⟨a,slope (high n core),fun w hw => ?_⟩
  have he : high n w = high n core := by
    subst core
    apply List.map_congr_left
    intro i _
    exact (ignore 2 _ (by omega) w).symm
  rw [cry,he]
  exact h _ _

theorem one_invariant (n : ℕ) (w : List ℕ) :
    cry n (above 1 w) = cry n w := by
  obtain ⟨a,b,h⟩ := progression n (above 2 w)
  have e : above 2 (above 1 w) = above 2 w := by
    simp only [above,List.filter_filter]
    congr 1
    funext i
    simp
    omega
  rw [h _ e,h _ rfl,ignore 1 2 (by decide)]

#print axioms affine_count
#print axioms unique_partial
#print axioms progression
#print axioms one_invariant

def rightCount (w : List ℕ) (i : ℕ) :=
  (above i (w.dropWhile fun j => j != i)).length

theorem inversion_split {n i : ℕ} {w : List ℕ}
    (hw : w.Perm (List.range' 1 n)) :
    demand w i + rightCount w i = n - i := by
  have h (m : ℕ) : (above i (List.range' 1 m)).length = m - i := by
    induction m with
    | zero => simp [above]
    | succ m ih =>
      unfold above at *
      rw [List.range'_concat,List.filter_append,List.length_append,ih]
      by_cases he : i < 1+m <;> simp [he] <;> omega
  have he := (hw.filter (fun j => decide (i < j))).length_eq
  rw [← h n]
  unfold rightCount demand above
  rw [← he,← List.length_append,← List.filter_append,List.takeWhile_append_dropWhile]

theorem subtract_staircase {n i : ℕ} {w : List ℕ} (hw : w.Perm (List.range' 1 n)) :
    n - i - rightCount w i = demand w i := by
  have := inversion_split (i := i) hw
  omega

#print axioms subtract_staircase

theorem size_six :
    [2,3,4,6,5,1].Perm [1,2,3,4,5,6] ∧ [3,2,4,6,5,1].Perm [1,2,3,4,5,6] ∧
    above 2 [2,3,4,6,5,1] = [3,4,6,5] ∧ above 2 [3,2,4,6,5,1] = [3,4,6,5] ∧
    demand [2,3,4,6,5,1] 2 = 0 ∧ demand [3,2,4,6,5,1] 2 = 1 ∧
    cry 4 [2,3,4,6,5,1] = 16 ∧ cry 4 [3,2,4,6,5,1] = 28 := by
  decide +kernel

theorem nontriangular :
    (∀ w, above 2 w = [3,4,6,5] → cry 4 w = 16 + demand w 2 * 12) ∧
    ¬ ∃ i : ℕ, i*(i+1) = 2*12 := by
  obtain ⟨a,b,h⟩ := progression 4 [3,4,6,5]
  obtain ⟨_,_,e₁,e₂,d₁,d₂,c₁,c₂⟩ := size_six
  have h₁ := h _ e₁
  have h₂ := h _ e₂
  rw [d₁,c₁,zero_mul] at h₁
  rw [d₂,c₂,one_mul] at h₂
  have ha : a = 16 := by omega
  have hb : b = 12 := by omega
  subst a b
  refine ⟨h,?_⟩
  rintro ⟨i,hi⟩
  by_cases le : i ≤ 4
  · nlinarith
  · nlinarith

#print axioms exhaustive
#print axioms conserves
#print axioms unique
#print axioms nontriangular
end CRY

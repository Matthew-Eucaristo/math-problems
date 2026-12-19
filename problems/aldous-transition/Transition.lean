import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.List.Range
import Mathlib.Tactic.Ring

namespace Transition

def score : List ℤ → List Bool → ℤ
  | w :: ws, b :: bs => (if b then w else 0) + score ws bs
  | _, _ => 0

def index : List Bool → ℕ
  | [] => 0
  | b :: bs => (if b then 2 ^ bs.length else 0) + index bs

def peak : List ℤ → ℤ
  | [] => 0
  | w :: ws => max w 0 + peak ws

def scan : List ℤ → ℤ → List Bool
  | [], _ => []
  | w :: ws, credit =>
    let left := credit - max w 0
    if left ≥ 0 then false :: scan ws left
    else true :: scan ws (left + w)

theorem smaller (bs : List Bool) : index bs < 2 ^ bs.length := by
  induction bs with
  | nil => decide
  | cons b bs ih =>
    cases b <;> simp only [List.length_cons,index,pow_succ,if_true,Bool.false_eq_true,
      if_false] <;> omega

theorem upper {ws : List ℤ} {bs : List Bool} (h : bs.length = ws.length) :
    score ws bs ≤ peak ws := by
  induction ws generalizing bs with
  | nil => simp [score,peak]
  | cons w ws ih =>
    cases bs with
    | nil => simp at h
    | cons b bs =>
      have h' := ih (bs := bs) (by simpa using h)
      cases b <;> simp [score,peak] <;> omega

theorem greedy (ws : List ℤ) (a : ℤ) (ok : 0 ≤ a + peak ws) :
    let bs := scan ws (a + peak ws)
    bs.length = ws.length ∧ 0 ≤ a + score ws bs ∧
      ∀ cs, cs.length = ws.length → index cs < index bs → a + score ws cs < 0 := by
  induction ws generalizing a with
  | nil =>
    simp [peak] at ok
    simp [scan,score,index,ok]
  | cons w ws ih =>
    rw [peak] at ok
    simp only [scan,peak,add_sub_assoc]
    have eq : a + (max w 0 + (peak ws - max w 0)) = a + peak ws := by omega
    rw [eq]
    split
    next h =>
      obtain ⟨hl,hy,he⟩ := ih a h
      refine ⟨by simp [hl],by simpa [score] using hy,?_⟩
      rintro (_|⟨c,cs⟩) hc
      · simp at hc
      have heq : cs.length = ws.length := by simpa using hc
      cases c
      · simpa [index,score] using he cs heq
      · have lt := smaller (scan ws (a + peak ws))
        rw [hl] at lt
        simp only [index,if_true,Bool.false_eq_true,if_false,heq,zero_add]
        omega
    next h =>
      rw [show a + peak ws + w = a + w + peak ws by omega]
      obtain ⟨hl,hy,he⟩ := ih (a + w) (by omega)
      refine ⟨by simp [hl],by simpa [score,add_assoc] using hy,?_⟩
      rintro (_|⟨c,cs⟩) hc
      · simp at hc
      have heq : cs.length = ws.length := by simpa using hc
      cases c
      · have hu := upper (ws := ws) heq
        simp only [score,Bool.false_eq_true,if_false]
        omega
      · simp only [index,if_true,heq,hl,Nat.add_lt_add_iff_left,score]
        intro lt
        rw [← add_assoc]
        exact he cs heq lt

def separated : List ℤ → Prop
  | [] => True
  | w :: ws => peak ws < w ∧ separated ws

theorem growing (ws : List ℤ) (h : separated ws) (a b : List Bool)
    (ha : a.length = ws.length) (hb : b.length = ws.length) (lt : index a < index b) :
    score ws a < score ws b := by
  induction ws generalizing a b with
  | nil =>
    simp only [List.length_nil,List.length_eq_zero_iff] at ha hb
    subst a b
    omega
  | cons w ws ih =>
    obtain ⟨u,s⟩ := (show peak ws < w ∧ separated ws from h)
    cases a with
    | nil => simp at ha
    | cons i a =>
      cases b with
      | nil => simp at hb
      | cons j b =>
        have la : a.length = ws.length := by simpa using ha
        have lb : b.length = ws.length := by simpa using hb
        have aux : ∀ (xs : List ℤ), separated xs → ∀ ys, 0 ≤ score xs ys := by
          intro xs
          induction xs with
          | nil => simp [score]
          | cons x xs ih' =>
            rw [separated]
            rintro ⟨h₁,h₂⟩ (_|⟨y,ys⟩)
            · simp [score]
            have h₃ := ih' h₂ ys
            have np : 0 ≤ peak xs := by
              clear * - xs
              induction xs with
              | nil => simp [peak]
              | cons x xs h =>
                rw [peak]
                omega
            cases y <;> simp [score] <;> omega
        have sm := smaller a
        have sn := smaller b
        rw [la] at sm
        rw [lb] at sn
        have hi := ih s a b la lb
        have h₁ := upper (ws := ws) la
        have h₂ := aux ws s b
        cases i <;> cases j <;> simp [score,index,la,lb] at lt ⊢ <;> omega

theorem inject {a b : List Bool} (h : a.length = b.length) (e : index a = index b) :
    a = b := by
  induction a generalizing b with
  | nil => simpa using h.symm
  | cons i a ih =>
    cases b with
    | nil => simp at h
    | cons j b =>
      have he : a.length = b.length := by simpa using h
      have sa := smaller a
      have sb := smaller b
      rw [he] at sa
      cases i <;> cases j <;> simp [index,he] at e ⊢
      · exact ih he e
      · omega
      · omega
      · exact ih he e

def D : ℕ → ℤ
  | 0 => 1
  | k+1 => (k+1 : ℤ) * D k + (-1 : ℤ)^(k+1)

def standard (n c : ℕ) : ℤ :=
  let k := n - c
  let N : ℤ := n
  let C : ℤ := c
  N * (N-5) * (C-1) * (n.choose k : ℤ) * D k

def third (n c : ℕ) : ℤ :=
  let k := n - c
  let K : ℤ := k
  let C : ℤ := c
  (n.choose k : ℤ) * (C * (C-1) * (C-5) * D k +
    3 * (C-1) * K * (K-1) * D (k-2) + 2 * K * (K-1) * (K-2) * D (k-3))

def coordinates (n t : ℕ) := List.range' (t+1) (n-2-t)

def total (f : ℕ → ℤ) (t : ℕ) (cols : List ℕ) (bits : List Bool) :=
  f 1 + f t + score (cols.map f) bits

def diff (n t : ℕ) (bs : List Bool) :=
  total (standard n) t (coordinates n t) bs - total (third n) t (coordinates n t) bs

def gap (n c : ℕ) := standard n c - third n c

def base (n t : ℕ) := gap n 1 + gap n t

def weights (n t : ℕ) := (coordinates n t).map (gap n)

theorem additive (n t : ℕ) (bs : List Bool) :
    diff n t bs = base n t + score (weights n t) bs := by
  have h (cs : List ℕ) (xs : List Bool) :
      score (cs.map (standard n)) xs - score (cs.map (third n)) xs =
        score (cs.map (gap n)) xs := by
    induction cs generalizing xs with
    | nil => simp [score]
    | cons c cs ih =>
      cases xs with
      | nil => simp [score]
      | cons x xs =>
        have := ih xs
        cases x <;> simp [score, gap] at this ⊢ <;> omega
  have := h (coordinates n t) bs
  unfold diff total base weights gap at *
  omega

def boundary (n t : ℕ) : Option (List Bool) :=
  let ws := weights n t
  let credit := base n t + peak ws
  if credit < 0 then none else some (scan ws credit)

def valid (n t : ℕ) (bs : List Bool) := bs.length = n-2-t

theorem first_nonnegative (n t : ℕ) :
    match boundary n t with
    | none => ∀ cs, valid n t cs → diff n t cs < 0
    | some bs => valid n t bs ∧ 0 ≤ diff n t bs ∧
        ∀ cs, valid n t cs → index cs < index bs → diff n t cs < 0 := by
  have len : (weights n t).length = n-2-t := by simp [weights,coordinates]
  by_cases h : base n t + peak (weights n t) < 0
  · simp only [boundary,if_pos h]
    intro cs hv
    have := upper (ws := weights n t) (show cs.length = _ from hv.trans len.symm)
    rw [additive]
    omega
  · simp only [boundary,if_neg h]
    obtain ⟨hl,hg,hr⟩ := greedy _ _ (le_of_not_gt h)
    exact ⟨hl.trans len,by rwa [additive],
      fun cs hv hi => by
        rw [additive]
        exact hr cs (hv.trans len.symm) hi⟩

theorem transition (n t : ℕ) (bs : List Bool) (h : boundary n t = some bs)
    (s : separated (weights n t)) :
    valid n t bs ∧ 0 ≤ diff n t bs ∧
      (∀ cs, valid n t cs → index cs < index bs → diff n t cs < 0) ∧
      (∀ cs, valid n t cs → index bs < index cs → 0 < diff n t cs) ∧
      (∀ cs, valid n t cs → (diff n t cs = 0 ↔ cs = bs ∧ diff n t bs = 0)) := by
  have H := first_nonnegative n t
  rw [h] at H
  obtain ⟨hl,hp,hb⟩ := H
  have after (cs) (hv : valid n t cs) (lt : index bs < index cs) : 0 < diff n t cs := by
    have len : (weights n t).length = n-2-t := by simp [weights,coordinates]
    have := growing _ s bs cs (hl.trans len.symm) (hv.trans len.symm) lt
    rw [additive] at hp ⊢
    omega
  refine ⟨hl,hp,hb,after,fun cs hv => ⟨fun hz => ?_,?_⟩⟩
  · rcases lt_trichotomy (index cs) (index bs) with lt|e|gt
    · exact (ne_of_lt (hb cs hv lt) hz).elim
    · have eq := inject (hv.trans hl.symm) e
      exact ⟨eq,eq ▸ hz⟩
    · exact (ne_of_gt (after cs hv gt) hz).elim
  · rintro ⟨rfl,hz⟩
    exact hz

#print axioms first_nonnegative
#print axioms transition

theorem examples :
    boundary 7 4 = some [false] ∧ diff 7 4 [false] = 0 ∧
    boundary 19 6 = some (true :: List.replicate 10 false) ∧
    0 < diff 19 6 (true :: List.replicate 10 false) ∧
    boundary 41 7 = some (true :: true :: List.replicate 30 false) ∧
    0 < diff 41 7 (true :: true :: List.replicate 30 false) := by
  decide +kernel

#print axioms examples

end Transition

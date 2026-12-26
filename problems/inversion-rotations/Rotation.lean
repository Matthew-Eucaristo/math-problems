import Std

namespace Rotation

-- S records the prefix heights at 0,...,n. A cut at i starts with
-- block i+1. Both the ordinary and wrapped prefixes must be positive.
def Good (S : Nat → Int) (n i : Nat) : Prop :=
  i < n ∧
  (∀ j, i < j → j ≤ n → S i < S j) ∧
  (∀ j, j ≤ i → S i < S n + S j)

theorem lastVisit (S : Nat → Int) (L : Int) (a n : Nat)
    (step : ∀ k, k < n → S (k+1) ≤ S k + 1)
    (ha : a ≤ n) (low : S a ≤ L) (high : L < S n) :
    ∃ i, a ≤ i ∧ i < n ∧ S i = L ∧ ∀ j, i < j → j ≤ n → L < S j := by
  induction n with
  | zero =>
    have : a = 0 := by omega
    subst a
    omega
  | succ n ih =>
    have an : a ≤ n := by
      apply Classical.byContradiction
      intro h
      have : a = n+1 := by omega
      subst a
      omega
    by_cases hl : S n ≤ L
    · have edge := step n (by omega)
      refine ⟨n, an, by omega, by omega, ?_⟩
      intro j hj hn
      have : j = n+1 := by omega
      rw [this]
      exact high
    · obtain ⟨i, ai, hin, eq, after⟩ :=
        ih (fun k hk => step k (by omega)) an (by omega)
      refine ⟨i, ai, by omega, eq, ?_⟩
      intro j hj hn
      by_cases h : j ≤ n
      · exact after j hj h
      · have : j = n+1 := by omega
        rw [this]
        exact high

-- For each of q = S n positive levels, there is one good indexed cut.
theorem ofLevel (S : Nat → Int) (n a : Nat)
    (start : S 0 = 0) (step : ∀ k, k < n → S (k+1) ≤ S k + 1)
    (ha : a ≤ n) (least : ∀ j, j ≤ n → S a ≤ S j)
    (u : Int) (hu : 0 ≤ u) (hq : u < S n) :
    ∃ i, Good S n i ∧ S i = S a + u := by
  have h := least 0 (by omega)
  obtain ⟨i, _, hin, eq, after⟩ :=
    lastVisit S (S a + u) a n step ha (by omega) (by omega)
  refine ⟨i, ⟨hin, ?_, ?_⟩, eq⟩
  · intro j hj hn
    rw [eq]
    exact after j hj hn
  · intro j hj
    have := least j (by omega)
    omega

theorem toLevel (S : Nat → Int) (n a i : Nat)
    (ha : a ≤ n) (least : ∀ j, j ≤ n → S a ≤ S j)
    (good : Good S n i) :
    0 ≤ S i - S a ∧ S i - S a < S n := by
  obtain ⟨hin, after, wrap⟩ := good
  have h := least i (by omega)
  have : a ≤ i := by
    apply Classical.byContradiction
    intro hn
    have := after a (by omega) ha
    omega
  have := wrap a this
  omega

theorem unique (S : Nat → Int) (n i j : Nat)
    (gi : Good S n i) (gj : Good S n j) (same : S i = S j) : i = j := by
  obtain ⟨hi, ai, _⟩ := gi
  obtain ⟨hj, aj, _⟩ := gj
  by_cases lt : i < j
  · have := ai j lt (by omega)
    omega
  by_cases gt : j < i
  · have := aj i gt (by omega)
    omega
  omega

#print axioms lastVisit
#print axioms ofLevel
#print axioms toLevel
#print axioms unique
end Rotation

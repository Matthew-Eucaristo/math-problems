import Std

namespace Gaps

def legal (m l k c : Nat) := c ≤ k ∧ ¬(m ≤ c ∧ l ≤ k - c)

def height (m l k : Nat) := min k (m + l - 1)

def pack (m l k c : Nat) := if c < m then c else c - (k + 1 - (m + l))

def unpack (m l k c : Nat) := if c < m then c else c + (k + 1 - (m + l))

structure Profile (r : Nat) (allowed : Nat → Prop) where
  before : Fin r → Nat
  valid : ∀ i, allowed (before i)
  ordered : ∀ i j, i ≤ j → before i ≤ before j

abbrev Insertions (m l k r : Nat) := Profile r (legal m l k)
abbrev Roots (t r : Nat) := Profile r (· ≤ t)

variable {m l k r : Nat}

def compress (u : Insertions m l k r) : Roots (height m l k) r where
  before i := pack m l k (u.before i)
  valid i := by
    have h := u.valid i
    unfold legal at h
    unfold pack height
    split <;> omega
  ordered i j hij := by
    have h := u.ordered i j hij
    have h₁ := u.valid i
    have h₂ := u.valid j
    unfold legal at h₁ h₂
    unfold pack
    split <;> split <;> omega

def expand (pos : 0 < m + l) (v : Roots (height m l k) r) : Insertions m l k r where
  before i := unpack m l k (v.before i)
  valid i := by
    have h : v.before i ≤ min k (m+l-1) := v.valid i
    unfold legal unpack
    split <;> omega
  ordered i j hij := by
    have h := v.ordered i j hij
    unfold unpack
    split <;> split <;> omega

theorem pointing (pos : 0 < m+l) :
    (∀ u : Insertions m l k r, expand pos (compress u) = u) ∧
    (∀ v : Roots (height m l k) r, compress (expand (k := k) pos v) = v) := by
  constructor
  · rintro ⟨f,h,_⟩
    simp only [compress, expand, Profile.mk.injEq]
    funext i
    have hi := h i
    unfold legal at hi
    unfold unpack pack
    split
    · rfl
    · split <;> omega
  · rintro ⟨f,h,_⟩
    simp only [compress, expand, Profile.mk.injEq]
    funext i
    unfold unpack pack
    split
    · rfl
    · split <;> omega

#print axioms pointing
end Gaps

namespace Gaps
def multiplicity {t r : Nat} (v : Roots t r) (i : Fin (r+1)) :=
  (if h : i.val < r then v.before ⟨i.val,h⟩ else t) -
  (if h : 0 < i.val then v.before ⟨i.val-1, by omega⟩ else 0)

def prefixSum {r : Nat} (f : Fin (r+1) → Nat) : (n : Nat) → n ≤ r+1 → Nat
  | 0, _ => 0
  | n+1, h => prefixSum f n (by omega) + f ⟨n,by omega⟩

variable {r t : Nat}

theorem recover (v : Roots t r) (n : Nat) (h : n ≤ r+1) :
    prefixSum (multiplicity v) n h =
      if 0 < n then (if q : n-1 < r then v.before ⟨n-1,q⟩ else t) else 0 := by
  induction n with
  | zero => simp [prefixSum]
  | succ n ih =>
    rw [prefixSum, ih]
    simp only [multiplicity, Nat.zero_lt_succ, ↓reduceIte, Nat.add_sub_cancel]
    by_cases p : 0 < n
    · have q : n-1 < r := by omega
      simp only [p, q, ↓reduceDIte, ↓reduceIte]
      by_cases u : n < r
      · simp only [u, ↓reduceDIte]
        have := v.ordered ⟨n-1,q⟩ ⟨n,u⟩ (by show n-1 ≤ n; omega)
        omega
      · simp only [u, ↓reduceDIte]
        have : v.before ⟨n-1,q⟩ ≤ t := v.valid _
        omega
    · simp [p]

theorem increasing (f : Fin (r+1) → Nat) {i j : Nat} (h : i ≤ j) (hj : j ≤ r+1) :
    prefixSum f i (by omega) ≤ prefixSum f j hj := by
  induction j with
  | zero =>
    have : i = 0 := by omega
    subst i
    exact Nat.le_refl _
  | succ j ih =>
    by_cases e : i = j+1
    · subst i; exact Nat.le_refl _
    · rw [prefixSum]
      have := ih (by omega) (by omega)
      omega

def fromRoots (f : Fin (r+1) → Nat) (h : prefixSum f (r+1) (by omega) = t) : Roots t r where
  before i := prefixSum f i.val.succ (by omega)
  valid i := by
    have := increasing f (i := i.val.succ) (j := r+1) (by omega) (by omega)
    omega
  ordered i j hij := increasing f (Nat.succ_le_succ hij) (by omega)

theorem roots_bijection :
    (∀ v : Roots t r, prefixSum (multiplicity v) (r+1) (by omega) = t ∧
      ∀ h, fromRoots (multiplicity v) h = (v : Roots t r)) ∧
    (∀ f : Fin (r+1) → Nat, ∀ h : prefixSum f (r+1) (by omega) = t,
      multiplicity (fromRoots f h) = f) := by
  constructor
  · rintro ⟨g,hg,ho⟩
    constructor
    · simp [recover]
    · intro h
      simp only [fromRoots, Profile.mk.injEq]
      funext i
      rw [recover]
      simp [i.isLt]
  · intro f h
    funext i
    have e : (if p : i.val < r then (fromRoots f h).before ⟨i.val,p⟩ else t) =
        prefixSum f (i.val+1) (by omega) := by
      split
      · rfl
      · have : i.val = r := by omega
        simp [this, h]
    unfold multiplicity
    rw [e, prefixSum]
    by_cases p : 0 < i.val
    · simp [p, fromRoots, Nat.sub_add_cancel p]
    · have : i = 0 := Fin.ext (by change i.val = 0; omega)
      subst i
      simp [prefixSum]

#print axioms roots_bijection
end Gaps

namespace Gaps

abbrev MultisetOnGaps (r k : Nat) :=
  {f : Fin (r+1) → Nat // prefixSum f (r+1) (by omega) = k}

def toGaps {r k : Nat} (v : Roots k r) : MultisetOnGaps r k :=
  ⟨multiplicity v, (roots_bijection.1 v).1⟩

def profile {r k : Nat} (f : MultisetOnGaps r k) : Roots k r :=
  fromRoots f.val f.property

theorem to_profile {r k : Nat} (v : Roots k r) : profile (toGaps v) = v :=
  (roots_bijection.1 v).2 _

theorem to_multiset {r k : Nat} (f : MultisetOnGaps r k) : toGaps (profile f) = f :=
  Subtype.ext (roots_bijection.2 f.val f.property)

variable {r k m l : Nat}

def creates (m l : Nat) (f : MultisetOnGaps r k) :=
  ∃ i : Fin r, m ≤ prefixSum f.val (i.val+1) (by omega) ∧
    prefixSum f.val (i.val+1) (by omega) + l ≤ k

abbrev Safe (m l k r : Nat) := {f : MultisetOnGaps r k // ¬creates m l f}

def safeProfile (f : Safe m l k r) : Insertions m l k r where
  before := (profile f.val).before
  ordered := (profile f.val).ordered
  valid i := by
    have h : (profile f.val).before i ≤ k := (profile f.val).valid i
    refine ⟨h, ?_⟩
    intro w
    apply f.property
    refine ⟨i,w.1,?_⟩
    change (profile f.val).before i + l ≤ k
    omega

def forget (u : Insertions m l k r) : Roots k r where
  before := u.before
  ordered := u.ordered
  valid i := (u.valid i).1

def restore (u : Insertions m l k r) : Safe m l k r := by
  refine ⟨toGaps (forget u),?_⟩
  rintro ⟨i,h,g⟩
  change m ≤ (profile (toGaps (forget u))).before i at h
  change (profile (toGaps (forget u))).before i + l ≤ k at g
  rw [to_profile] at h g
  apply (u.valid i).2
  exact ⟨h, by change u.before i + l ≤ k at g; omega⟩

theorem gap_rule (m l k r : Nat) (pos : 0 < m+l) :
    ∃ (f : Safe m l k r → MultisetOnGaps r (height m l k))
      (g : MultisetOnGaps r (height m l k) → Safe m l k r),
      (∀ x, g (f x) = x) ∧ (∀ y, f (g y) = y) := by
  have undoSafe (u : Insertions m l k r) : safeProfile (restore u) = u := by
    have h : (safeProfile (restore u)).before = u.before :=
      congrArg (fun v : Roots k r => v.before) (to_profile (forget u))
    cases u
    exact Profile.mk.injEq _ _ _ _ _ _ |>.mpr h
  have undoRestore (v : Safe m l k r) : restore (safeProfile v) = v :=
    Subtype.ext (to_multiset v.val)
  refine ⟨fun x => toGaps (compress (safeProfile x)),
    fun y => restore (expand pos (profile y)), ?_, ?_⟩
  · intro x
    dsimp only
    rw [to_profile, (pointing pos).1, undoRestore]
  · intro y
    dsimp only
    rw [undoSafe, (pointing pos).2, to_multiset]

#print axioms gap_rule
end Gaps

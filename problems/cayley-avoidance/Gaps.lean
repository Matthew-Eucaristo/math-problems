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

namespace Gaps
abbrev Word := List Nat

def reduce : Word → Word
  | [] => []
  | 0::w => reduce w
  | (x+1)::w => x :: reduce w

def cuts : Word → Nat → Nat
  | [], _ => 0
  | 0::w, i => cuts w i + 1
  | (_+1)::_, 0 => 0
  | (_+1)::w, i+1 => cuts w i

def occurs (m l : Nat) (w : Word) :=
  ∃ a b : Word, ∃ x y : Nat, w = a ++ y::b ∧ x < y ∧ m ≤ a.count x ∧ l ≤ b.count x

theorem mono (w : Word) (i j : Nat) (h : i ≤ j) : cuts w i ≤ cuts w j := by
  induction w generalizing i j with
  | nil => simp [cuts]
  | cons x w ih =>
    cases x with
    | zero => simp [cuts,ih i j h]
    | succ x =>
      cases i <;> cases j <;> simp [cuts] <;> first | omega | exact ih _ _ (by omega)

theorem last_cut (w : Word) : cuts w (reduce w).length = w.count 0 := by
  induction w with
  | nil => simp [cuts]
  | cons a w ih => cases a <;> simp [reduce,cuts,ih]

theorem reduce_append (a b : Word) : reduce (a ++ b) = reduce a ++ reduce b := by
  induction a with
  | nil => rfl
  | cons x a ih => cases x <;> simp [reduce,ih]

theorem reduce_count (x : Nat) (w : Word) : (reduce w).count x = w.count (x+1) := by
  induction w with
  | nil => rfl
  | cons y w ih => cases y <;> simp [reduce,List.count_cons,ih]

theorem lift_split (w a b : Word) (y : Nat) (h : reduce w = a ++ y::b) :
    ∃ u v, w = u ++ (y+1)::v ∧ reduce u = a ∧ reduce v = b := by
  induction w generalizing a with
  | nil => simp [reduce] at h
  | cons t w ih =>
    cases t with
    | zero =>
      obtain ⟨u,v,e,f,g⟩ := ih a h
      exact ⟨0::u,v,by simp [e],f,g⟩
    | succ t =>
      cases a with
      | nil =>
        simp [reduce] at h
        exact ⟨[],w,by simp [h.1],rfl,h.2⟩
      | cons z a =>
        simp [reduce] at h
        obtain ⟨u,v,e,f,g⟩ := ih a h.2
        exact ⟨(t+1)::u,v,by simp [e],by simp [reduce,h.1,f],g⟩

theorem at_pivot (a b : Word) (y : Nat) :
    cuts (a ++ (y+1)::b) (reduce a).length = a.count 0 := by
  induction a with
  | nil => rfl
  | cons x a ih => cases x <;> simp [reduce,cuts,ih]

theorem pivot (w : Word) {i : Nat} (h : i < (reduce w).length) :
    ∃ u v : Word, ∃ y, w = u ++ (y+1)::v ∧ (reduce u).length = i := by
  induction w generalizing i with
  | nil => simp [reduce] at h
  | cons x w ih =>
    cases x with
    | zero =>
      obtain ⟨u,v,y,e,f⟩ := ih h
      exact ⟨0::u,v,y,by simp [e],f⟩
    | succ x =>
      cases i with
      | zero => exact ⟨[],w,x,rfl,rfl⟩
      | succ i =>
        simp [reduce] at h
        obtain ⟨u,v,y,e,f⟩ := ih h
        exact ⟨(x+1)::u,v,y,by simp [e],by simp [reduce,f]⟩

theorem avoidance (m l : Nat) (w : Word) :
    ¬occurs m l w ↔ ¬occurs m l (reduce w) ∧
      ∀ i, i < (reduce w).length → legal m l (w.count 0) (cuts w i) := by
  constructor
  · intro h
    constructor
    · rintro ⟨a,b,x,y,e,lt,left,right⟩
      obtain ⟨u,v,eq,eu,ev⟩ := lift_split _ _ _ _ e
      apply h
      exact ⟨u,v,x+1,y+1,eq,by omega,by rw [← reduce_count,eu]; exact left,
        by rw [← reduce_count,ev]; exact right⟩
    · intro i hi
      obtain ⟨u,v,y,rfl,rfl⟩ := pivot w hi
      rw [at_pivot,List.count_append,List.count_cons]
      simp only [Nat.succ_ne_zero,beq_iff_eq,ite_false,Nat.add_zero]
      refine ⟨by omega,?_⟩
      rintro ⟨a,b⟩
      exact h ⟨u,v,0,y+1,rfl,by omega,a,by omega⟩
  · rintro ⟨h,hc⟩ ⟨a,b,x,y,rfl,lt,left,right⟩
    cases y with
    | zero => omega
    | succ y =>
      cases x with
      | zero =>
        have c := hc (reduce a).length (by simp [reduce_append,reduce])
        rw [at_pivot,List.count_append] at c
        simp at c
        unfold legal at c
        omega
      | succ x =>
        exact h ⟨reduce a,reduce b,x,y,by simp [reduce_append,reduce],by omega,
          by rw [reduce_count]; exact left,by rw [reduce_count]; exact right⟩

theorem leading (w : Word) (k i : Nat) :
    reduce (List.replicate k 0 ++ w) = reduce w ∧
    cuts (List.replicate k 0 ++ w) i = cuts w i + k := by
  induction k with
  | zero => simp
  | succ k ih => simp [List.replicate_succ,reduce,cuts,ih.1,ih.2,Nat.add_assoc]

theorem exists_word (v : Word) (f : Nat → Nat) (h : ∀ i j, i ≤ j → j ≤ v.length → f i ≤ f j) :
    ∃ w, reduce w = v ∧ ∀ i, i ≤ v.length → cuts w i = f i := by
  induction v generalizing f with
  | nil =>
    refine ⟨List.replicate (f 0) 0 ++ [], (leading _ _ 0).1,?_⟩
    intro i hi
    have : i = 0 := by simpa using hi
    rw [this,(leading _ _ _).2,cuts,Nat.zero_add]
  | cons a v ih =>
    obtain ⟨u,hu,cu⟩ := ih (fun i => f (i+1) - f 0)
      (fun i j ij jv => Nat.sub_le_sub_right (h _ _ (by omega) (by simp; omega)) _)
    refine ⟨List.replicate (f 0) 0 ++ (a+1)::u,?_,?_⟩
    · rw [(leading _ _ 0).1,reduce,hu]
    intro i hi
    rw [(leading _ _ _).2]
    cases i with
    | zero => simp [cuts]
    | succ i =>
      rw [cuts,cu i (by simp at hi; omega)]
      exact Nat.sub_add_cancel (h _ _ (by omega) hi)

theorem unique_word (u v : Word) (eq : reduce u = reduce v)
    (h : ∀ i, i ≤ (reduce u).length → cuts u i = cuts v i) : u = v := by
  induction u generalizing v with
  | nil =>
    have c := h 0 (by omega)
    cases v with
    | nil => rfl
    | cons a v => cases a <;> simp [cuts,reduce] at c eq
  | cons a u ih =>
    have c := h 0 (by omega)
    cases v with
    | nil => cases a <;> simp [cuts,reduce] at c eq
    | cons b v =>
      cases a <;> cases b <;> simp [cuts,reduce] at c eq
      · exact congrArg (0::·) (ih v eq (fun i hi => Nat.add_right_cancel (h i hi)))
      · exact congr (congrArg List.cons (congrArg Nat.succ eq.1))
          (ih v eq.2 (fun i hi => h (i+1) (by simp [reduce,hi])))

variable {m l k : Nat} {v : Word}

abbrev Fiber (m l k : Nat) (v : Word) :=
  {w : Word // reduce w = v ∧ w.count 0 = k ∧ ¬occurs m l w}

def readCuts (w : Fiber m l k v) : Insertions m l k v.length where
  before i := cuts w.val i.val
  valid i := by
    obtain ⟨e,c,a⟩ := w.property
    have ok := ((avoidance _ _ _).mp a).2 i.val (by rw [e]; exact i.isLt)
    rw [c] at ok
    exact ok
  ordered i j h := mono _ _ _ h

theorem read_unique (w u : Fiber m l k v) (e : readCuts w = readCuts u) : w = u := by
  apply Subtype.ext
  apply unique_word _ _ (w.property.1.trans u.property.1.symm)
  intro i hi
  rw [w.property.1] at hi
  by_cases h : i < v.length
  · exact congrArg (fun r => r.before ⟨i,h⟩) e
  · have eq : i = v.length := by omega
    have a := last_cut w.val
    have b := last_cut u.val
    rw [w.property.1,w.property.2.1] at a
    rw [u.property.1,u.property.2.1] at b
    rw [eq,a,b]

theorem read_full (hv : ¬occurs m l v) (p : Insertions m l k v.length) :
    ∃ w : Fiber m l k v, readCuts w = p := by
  let f := fun i => if hi : i < v.length then p.before ⟨i,hi⟩ else k
  have inc : ∀ i j, i ≤ j → j ≤ v.length → f i ≤ f j := by
    intro i j ij _
    unfold f
    split <;> split
    · exact p.ordered _ _ ij
    · exact (p.valid _).1
    · omega
    · omega
  obtain ⟨w,hw,c⟩ := exists_word v f inc
  have hk : w.count 0 = k := by
    rw [← last_cut,hw,c _ (by omega)]
    simp [f]
  have ha : ¬occurs m l w := by
    rw [avoidance,hw,hk]
    refine ⟨hv,?_⟩
    intro i hi
    rw [c i (by omega)]
    simpa [f,hi] using p.valid ⟨i,hi⟩
  refine ⟨⟨w,hw,hk,ha⟩,?_⟩
  have eq : (readCuts (m := m) (l := l) (k := k) (v := v) ⟨w,hw,hk,ha⟩).before = p.before := by
    funext i
    change cuts w i.val = _
    rw [c i.val (by omega)]
    simp [f,i.isLt]
  cases p
  exact Profile.mk.injEq _ _ _ _ _ _ |>.mpr eq

theorem word_pointing (m l k : Nat) (pos : 0 < m+l) (v : Word) (hv : ¬occurs m l v) :
    ∃ (f : Fiber m l k v → MultisetOnGaps v.length (height m l k))
      (g : MultisetOnGaps v.length (height m l k) → Fiber m l k v),
      (∀ w, g (f w) = w) ∧ (∀ y, f (g y) = y) := by
  let write := fun p : Insertions m l k v.length => Classical.choose (read_full hv p)
  have undo (p : Insertions m l k v.length) : readCuts (write p) = p :=
    Classical.choose_spec (read_full hv p)
  refine ⟨fun w => toGaps (compress (readCuts w)),
    fun y => write (expand pos (profile y)),?_,?_⟩
  · intro w
    apply read_unique
    dsimp only
    rw [undo,to_profile,(pointing pos).1]
  · intro y
    dsimp only
    rw [undo,(pointing pos).2,to_multiset]

theorem alphabet (k : Nat) (w : Word) (hw : 0 < w.count 0) :
    (∀ x, x ∈ w ↔ x < k+1) ↔ (∀ x, x ∈ reduce w ↔ x < k) := by
  have mem (x : Nat) : x ∈ reduce w ↔ x+1 ∈ w := by
    rw [← List.count_pos_iff,reduce_count,List.count_pos_iff]
  constructor
  · intro h x; rw [mem,h]; omega
  · intro h x
    cases x with
    | zero => simp [List.count_pos_iff.mp hw]
    | succ x => rw [← mem,h]; omega

theorem size (w : Word) : (reduce w).length + w.count 0 = w.length := by
  induction w with
  | nil => rfl
  | cons a w ih => cases a <;> simp [reduce] <;> omega

theorem words_exact {a : Nat} (w : Fiber m l k v) (hk : 0 < k)
    (hv : ∀ x, x ∈ v ↔ x < a) :
    w.val.length = v.length + k ∧ (∀ x, x ∈ w.val ↔ x < a+1) ∧ ¬occurs m l w.val := by
  obtain ⟨e,c,h⟩ := w.property
  have n := size w.val
  rw [e,c] at n
  exact ⟨n.symm,(alphabet _ _ (by rw [c]; exact hk)).mpr (by rw [e]; exact hv),h⟩

#print axioms words_exact
#print axioms word_pointing
#print axioms alphabet
end Gaps

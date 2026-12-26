import Std

/-!
The shortest-path obstruction for Question 8.3 of arXiv:2612.39302.
Vertices are numbered by naturals. The relation is adjacency after deleting
the middle vertex of the induced three-vertex path. The alternating difference
and the block reduction from the paper are used in the accompanying note.
-/
namespace Excedance

abbrev Adj := Nat → Nat → Prop

/-- A walk specified by its two endpoints and the list between them. -/
def Walk (G : Adj) (c : Nat) : Nat → List Nat → Prop
  | x, [] => G x c
  | x, y :: ys => G x y ∧ Walk G c y ys

def Shortest (G : Adj) (c x : Nat) (p : List Nat) : Prop :=
  Walk G c x p ∧ ∀ q, Walk G c x q → p.length ≤ q.length

private theorem minimum (P : Nat → Prop) (w : Nat) (hw : P w) :
    ∃ m, P m ∧ ∀ k, P k → m ≤ k := by
  induction w using Nat.strongRecOn with
  | ind n ih =>
    by_cases h : ∃ k, k < n ∧ P k
    · obtain ⟨k, hk, hp⟩ := h
      exact ih k hk hp
    · exact ⟨n, hw, fun k hk => Nat.le_of_not_lt (fun hlt => h ⟨k, hlt, hk⟩)⟩

theorem shortest_exists {G : Adj} {c x} {p} (h : Walk G c x p) :
    ∃ q, Shortest G c x q := by
  obtain ⟨_, ⟨q, hq, rfl⟩, low⟩ := minimum
    (fun m => ∃ r : List Nat, Walk G c x r ∧ r.length = m) p.length ⟨p, h, rfl⟩
  exact ⟨q, hq, fun s hs => low s.length ⟨s, hs, rfl⟩⟩

private theorem suffix_shortest {G : Adj} {c x y p}
    (h : Shortest G c x (y :: p)) : Shortest G c y p := by
  have h' := h.1
  rw [Walk] at h'
  refine ⟨h'.2, fun q hq => ?_⟩
  have hh := h.2 (y :: q) (by rw [Walk]; exact ⟨h'.1, hq⟩)
  simpa using hh

open Classical in
/-- Positive walk distance to c. Unreachable vertices are immaterial. -/
noncomputable def level (G : Adj) (c x : Nat) :=
  if h : ∃ p, Shortest G c x p then (Classical.choose h).length + 1 else 0

theorem level_eq {G : Adj} {c x p} (h : Shortest G c x p) :
    level G c x = p.length + 1 := by
  have ex : ∃ q, Shortest G c x q := ⟨p, h⟩
  rw [level, dite_eq_left ex]
  have hh := Classical.choose_spec ex
  exact congrArg (· + 1) (Nat.le_antisymm (hh.2 _ h.1) (h.2 _ hh.1))

/-- Descending layers with increasing vertex labels breaking ties. -/
def before (L : Nat → Nat) (x y : Nat) : Prop :=
  L x > L y ∨ L x = L y ∧ x < y

theorem linear (L : Nat → Nat) :
    (∀ x, ¬ before L x x) ∧
    (∀ x y z, before L x y → before L y z → before L x z) ∧
    (∀ x y, x ≠ y → before L x y ∨ before L y x) := by
  unfold before
  exact ⟨by omega, by omega, by omega⟩

def exchange (b : Bool) (i : Nat) : Nat :=
  if b then (if i = 1 then 2 else if i = 2 then 1 else i) else i

noncomputable def layers (G : Adj) (c : Nat) (b : Bool) : Nat → Nat :=
  fun x => exchange b (level G c x)

/-- Counts ascents in a path interior in each of its two directions. -/
def counts (L : Nat → Nat) : List Nat → Nat × Nat
  | x :: y :: p =>
    let (s, r) := counts L (y :: p)
    (s + (if L x > L y ∨ L x = L y ∧ x < y then 1 else 0),
     r + (if L y > L x ∨ L y = L x ∧ y < x then 1 else 0))
  | _ => (0, 0)

private theorem counts_step (L : Nat → Nat) (x y : Nat) (p : List Nat)
    (s r) (h : counts L (y :: p) = (s, r)) (hne : L x ≠ L y) :
    counts L (x :: y :: p) = (s + (if L x > L y then 1 else 0),
                               r + (if L y > L x then 1 else 0)) := by
  simp [counts, h, hne, Ne.symm hne]

theorem ascent_formula {G : Adj} {c a x p}
    (h : Shortest G c a (x :: p)) (b : Bool) :
    counts (layers G c b) (x :: p) =
      if b ∧ 0 < p.length then (p.length - 1, 1) else (p.length, 0) := by
  induction p generalizing a x with
  | nil => simp [counts]
  | cons y p ih =>
    have hx := suffix_shortest h
    have hy := suffix_shortest hx
    have lx : layers G c b x = exchange b (p.length + 2) := by
      simp [layers, level_eq hx]
    have ly : layers G c b y = exchange b (p.length + 1) := by
      simp [layers, level_eq hy]
    have step := ih hx
    cases b
    · simp only [Bool.false_eq_true, false_and, ite_false] at step
      simp only [exchange, Bool.false_eq_true, ite_false] at lx ly
      rw [counts_step _ _ _ _ _ _ step (by omega)]
      simp [show layers G c false x > layers G c false y by omega,
        show ¬layers G c false y > layers G c false x by omega]
    · by_cases h0 : p.length = 0
      · simp [h0, exchange] at lx ly step
        rw [counts_step _ _ _ _ _ _ step (by omega)]
        simp [h0, lx, ly]
      · have hp : 0 < p.length := by omega
        simp [hp] at step
        have hlt : layers G c true x > layers G c true y := by
          rw [lx, ly]
          simp only [exchange, ite_true]
          repeat' first | omega | split
        rw [counts_step _ _ _ _ _ _ step (by omega)]
        simp [hlt, show ¬layers G c true y > layers G c true x by omega]
        omega

section Coefficients
variable {R : Type} [OfNat R 0] [OfNat R 1] [Add R] [Mul R]

def copies (x : R) : Nat → R
  | 0 => 0
  | n + 1 => x + copies x n

def power (t : R) : Nat → R
  | 0 => 1
  | n + 1 => power t n * t

/-- Only the following laws of a characteristic-zero integral domain are used. -/
structure Laws (R : Type) [OfNat R 0] [OfNat R 1] [Add R] [Mul R] : Prop where
  zero_add (u : R) : 0 + u = u
  add_zero (u : R) : u + 0 = u
  cancel (u v w : R) : u + v = u + w → v = w
  one_mul (u : R) : 1 * u = u
  zero_mul (u : R) : 0 * u = 0
  dist (u v w : R) : (u + v) * w = u * w + v * w
  cancelMul (u v w : R) : w ≠ 0 → u * w = v * w → u = v
  torsionFree (u : R) (n : Nat) : copies u (n + 1) = 0 → u = 0

/-- Each direction gains one ascent from leaving the front triple.
The opposite arc, entering that triple, is descending. -/
def pair (t : R) (L : Nat → Nat) (p : List Nat) : R :=
  power t ((counts L p).1 + 1) + power t ((counts L p).2 + 1)

def value (t : R) (b : Bool) (m : Nat) : R :=
  if b ∧ 1 < m then power t (m - 1) + power t 2 else power t m + power t 1

omit [OfNat R 0] in
private theorem pair_eq {G : Adj} {a c p} (hna : ¬ G a c) (h : Shortest G c a p)
    (t : R) (b : Bool) :
    pair t (layers G c b) p = value t b p.length := by
  cases p with
  | nil => exact (hna h.1).elim
  | cons x q =>
    rw [pair, ascent_formula h b, value]
    simp only [List.length_cons, Nat.succ_lt_succ_iff]
    split <;> rename_i hs
    · change power t (q.length - 1 + 1) + power t 2 = _
      rw [show q.length - 1 + 1 = q.length + 1 - 1 by omega]
    · rfl

/-- Even at a root of unity, both layer orders cannot vanish. -/
theorem nonvanishing (A : Laws R) {t : R} (ht : t ≠ 0) (ht2 : t * t ≠ 1)
    {m : Nat} (hm : 0 < m) : ∃ b, value t b m ≠ 0 := by
  have p1 : power t 1 = t := A.one_mul t
  have p2 : power t 2 = t * t := by rw [power, p1]
  by_cases h : value t false m = 0
  · simp [value, p1] at h
    by_cases small : m = 1
    · subst m
      rw [p1] at h
      exact (ht (A.torsionFree t 1 (by simpa [copies, A.add_zero] using h))).elim
    refine ⟨true, fun h' => ?_⟩
    have hm' : 1 < m := by omega
    simp [value, p2, hm'] at h'
    have hh := congrArg (· * t) h'
    have step : power t (m - 1) * t = power t m := by
      change power t (m - 1 + 1) = _
      rw [show m - 1 + 1 = m by omega]
    rw [A.dist, A.zero_mul, step] at hh
    exact ht2 (A.cancelMul _ _ t ht (by rw [A.one_mul]; exact A.cancel _ _ _ (hh.trans h.symm)))
  · exact ⟨false, h⟩

/-- A member of the sum in Lemma 4.1 grouped with the permutation obtained
by reversing just its distinguished cycle. The other cycles include each
fixed point as a singleton. -/
structure Pairing where
  interior : List Nat
  rest : List (List Nat)

def size : List (List Nat) → Nat
  | [] => 0
  | q :: qs => q.length + size qs

def closedAsc (L : Nat → Nat) : List Nat → Nat
  | [] => 0
  | x :: xs => (counts L (x :: (xs ++ [x]))).1

def extra (L : Nat → Nat) : List (List Nat) → Nat
  | [] => 0
  | q :: qs => closedAsc L q + extra L qs

private theorem outside (L : Nat → Nat) (qs : List (List Nat))
    (h : ∀ q ∈ qs, q ≠ []) :
    qs.length ≤ size qs ∧ (qs.length = size qs → extra L qs = 0) := by
  induction qs with
  | nil => simp [size, extra]
  | cons q qs ih =>
    obtain ⟨hle, heq⟩ := ih (fun s hs => h s (by simp [hs]))
    have hn := h q (by simp)
    cases q with
    | nil => contradiction
    | cons x xs =>
      simp only [List.length_cons, size]
      refine ⟨by omega, fun eq => ?_⟩
      have rem := heq (by omega)
      have hx : xs.length = 0 := by omega
      rw [List.length_eq_zero_iff.mp hx, extra, rem]
      simp [closedAsc, counts]

def Valid (G : Adj) (a c n : Nat) (s : Pairing) : Prop :=
  Walk G c a s.interior ∧
  s.interior.length + 3 + size s.rest = n ∧
  ∀ q ∈ s.rest, q ≠ []

def contribution (t : R) (L : Nat → Nat) (s : Pairing) : R :=
  power t (extra L s.rest) * pair t L s.interior

/-- The coefficient of x^k on the sum side of Lemma 4.1 at y = 1,
before multiplication by the common factor (t - 1)^2. -/
def coeff (t : R) (L : Nat → Nat) (k : Nat) : List Pairing → R
  | [] => 0
  | s :: ss =>
    if 1 + s.rest.length = k then contribution t L s + coeff t L k ss
    else coeff t L k ss

def number (k : Nat) : List Pairing → Nat
  | [] => 0
  | s :: ss =>
    if 1 + s.rest.length = k then number k ss + 1 else number k ss

private theorem number_pos {ss : List Pairing} {k : Nat}
    (h : ∃ s ∈ ss, 1 + s.rest.length = k) : 0 < number k ss := by
  induction ss with
  | nil => simp at h
  | cons s ss ih =>
    rw [number]
    split
    · omega
    · rename_i hn
      obtain ⟨w, hw, hk⟩ := h
      rcases List.mem_cons.mp hw with rfl | h'
      · contradiction
      exact ih ⟨w, h', hk⟩

theorem degree_bound {G : Adj} {a c n p} (h : Shortest G c a p)
    {s : Pairing} (hs : Valid G a c n s) :
    1 + s.rest.length + p.length + 2 ≤ n := by
  have hm := h.2 _ hs.1
  have ho := (outside id _ hs.2.2).1
  have hn := hs.2.1
  omega

private theorem leading_term (A : Laws R) (t : R) {G : Adj} {a c n p}
    (hna : ¬G a c) (h : Shortest G c a p)
    {s : Pairing} (hs : Valid G a c n s)
    (hk : 1 + s.rest.length + p.length + 2 = n) (b : Bool) :
    contribution t (layers G c b) s = value t b p.length := by
  have hm := h.2 _ hs.1
  obtain ⟨ho, he⟩ := outside (layers G c b) _ hs.2.2
  have hn := hs.2.1
  have same : s.interior.length = p.length := by omega
  have sh : Shortest G c a s.interior := ⟨hs.1, fun q hq => same ▸ h.2 q hq⟩
  rw [contribution, he (by omega), power, A.one_mul, pair_eq hna sh, same]

theorem leading_formula (A : Laws R) (t : R) {G : Adj} {a c n p k}
    (hna : ¬G a c) (h : Shortest G c a p) (hk : k + p.length + 2 = n)
    {ss : List Pairing} (good : ∀ s ∈ ss, Valid G a c n s) (b : Bool) :
    coeff t (layers G c b) k ss = copies (value t b p.length) (number k ss) := by
  induction ss with
  | nil => rfl
  | cons s ss ih =>
    have recurs := ih (fun w hw => good w (by simp [hw]))
    have valid := good s (by simp)
    rw [coeff, number, recurs]
    split
    · rename_i heq
      rw [copies, leading_term A t hna h valid (by omega)]
    · rfl

/-- Every nonempty family containing a shortest cycle with only fixed
points outside it gives a nonzero alternating difference in one of two
explicit layer orders. No completeness or uniqueness of the list is needed. -/
theorem obstruction (A : Laws R) {t : R} (ht : t ≠ 0) (ht2 : t * t ≠ 1)
    {G : Adj} {a c n : Nat} (hna : ¬G a c) {ss : List Pairing}
    (good : ∀ s ∈ ss, Valid G a c n s)
    (attains : ∃ s ∈ ss, Shortest G c a s.interior ∧ size s.rest = s.rest.length) :
    ∃ k b, (∀ s ∈ ss, 1 + s.rest.length ≤ k) ∧
      coeff t (layers G c b) k ss ≠ 0 := by
  obtain ⟨s, hs, short, fixed⟩ := attains
  have nn := (good s hs).2.1
  have pos : 0 < s.interior.length := by
    have w := short.1
    cases h : s.interior with
    | nil => rw [h] at w; exact (hna w).elim
    | cons => simp
  obtain ⟨b, hb⟩ := nonvanishing A ht ht2 pos
  let k := 1 + s.rest.length
  have hk : k + s.interior.length + 2 = n := by unfold k; omega
  refine ⟨k, b, fun q hq => ?_, ?_⟩
  · have bound := degree_bound short (good q hq)
    omega
  · rw [leading_formula A t hna short hk good b]
    have hp : 0 < number k ss := number_pos ⟨s, hs, rfl⟩
    cases he : number k ss with
    | zero => omega
    | succ m => exact fun eq => hb (A.torsionFree _ m eq)
end Coefficients
end Excedance

#print axioms Excedance.linear
#print axioms Excedance.shortest_exists
#print axioms Excedance.obstruction

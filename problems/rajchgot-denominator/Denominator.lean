import Std

/-!
Dugan–Park–Selover, Conjecture 5.11. Integer coefficient streams indexed from 0.
A forward difference with parameter a is multiplication by (1-aX) followed
by dropping the constant coefficient. Thus eventual vanishing after the
indicated differences is exactly the polynomial numerator condition.
-/
namespace Rajchgot

abbrev StreamZ := Nat → Int

def diff (a : Int) (f : StreamZ) : StreamZ := fun n => f (n+1) - a * f n

def power (a : Int) : Nat → StreamZ → StreamZ
  | 0, f => f
  | m+1, f => diff a (power a m f)

def finite (f : StreamZ) : Prop := ∃ N, ∀ n, N ≤ n → f n = 0

theorem finite_diff (a : Int) {f : StreamZ} (h : finite f) : finite (diff a f) := by
  obtain ⟨N,hN⟩ := h
  refine ⟨N, fun n hn => ?_⟩
  simp [diff, hN n hn, hN (n+1) (by omega)]

theorem finite_power (a : Int) (k : Nat) {f : StreamZ} (h : finite f) :
    finite (power a k f) := by
  induction k with
  | zero => exact h
  | succ _ ih => exact finite_diff a ih

theorem power_more (a : Int) {k m : Nat} {f : StreamZ} (hk : k ≤ m)
    (h : finite (power a k f)) : finite (power a m f) := by
  induction hk with
  | refl => exact h
  | step _ ih => exact finite_diff a ih

theorem power_add (a : Int) (m : Nat) (f g : StreamZ) :
    power a m (fun n => f n + g n) = fun n => power a m f n + power a m g n := by
  induction m with
  | zero => rfl
  | succ m ih =>
    funext n
    simp only [power, ih, diff, Int.mul_add]
    omega

theorem power_shift (a : Int) (m : Nat) (f : StreamZ) :
    power a m (fun n => f (n+1)) = fun n => power a m f (n+1) := by
  induction m with
  | zero => rfl
  | succ m ih => funext n; simp only [power, ih, diff]

theorem power_right (a : Int) (m : Nat) (f : StreamZ) :
    power a (m+1) f = power a m (diff a f) := by
  induction m with
  | zero => rfl
  | succ m ih => exact congrArg (diff a) ih

def Two (k : Nat) (f : StreamZ) : Prop := finite (power 2 k f)

theorem two_add {k : Nat} {f g : StreamZ} (hf : Two k f) (hg : Two k g) :
    Two k (fun n => f n + g n) := by
  unfold Two
  rw [power_add]
  obtain ⟨A,ha⟩ := hf
  obtain ⟨B,hb⟩ := hg
  exact ⟨A+B, fun n _ => by simp [ha n (by omega), hb n (by omega)]⟩

theorem two_zero (k : Nat) : Two k (fun _ => 0) :=
  finite_power 2 k ⟨0, fun _ _ => rfl⟩

theorem two_shift {k : Nat} {f : StreamZ} :
    Two k (fun n => f (n+1)) ↔ Two k f := by
  unfold Two
  rw [power_shift]
  constructor
  · rintro ⟨N,h⟩
    refine ⟨N+1, fun n hn => ?_⟩
    cases n with
    | zero => omega
    | succ n => exact h n (by omega)
  · rintro ⟨N,h⟩
    exact ⟨N, fun n _ => h (n+1) (by omega)⟩

/-- Sum over the positive lower costs 1,...,d. -/
def total (u : Nat → Int) : Nat → Int
  | 0 => 0
  | d+1 => total u d + u (d+1)

/-- Suffix insertion count. d is the current last rank minus one, i is
the remaining I budget, and the target J increment is zero. Every maximum
resets the cap to at least i once the current length is at least i. -/
def tailCount : Nat → Nat → Nat → Int
  | i, _, 0 => if i = 0 then 1 else 0
  | i, d, n+1 => tailCount i 0 n + tailCount i i n +
      total (fun c => tailCount (i-c) c n) (min d i)
termination_by _ _ n => n

def paid (i d : Nat) : StreamZ :=
  fun n => total (fun c => tailCount (i-c) c n) (min d i)

theorem delta (i d : Nat) :
    (fun n => diff 2 (tailCount i d) (n+1)) =
    fun n => paid i 0 n + paid i i n + paid i d (n+1) - 2 * paid i d n := by
  funext n
  simp only [diff, paid, tailCount]
  omega

theorem tail_rational (i d : Nat) : Two (i+1) (tailCount i d) := by
  induction i using Nat.strongRecOn generalizing d with
  | ind i ih =>
    have hp : ∀ v, Two i (paid i v) := by
      intro v
      unfold paid
      generalize h : min v i = m
      have hm : m ≤ i := by omega
      clear h
      induction m with
      | zero => exact two_zero i
      | succ m hrec =>
        simp only [total]
        exact two_add (hrec (by omega))
          (power_more 2 (k := i - (m+1) + 1) (by omega) (ih (i-(m+1)) (by omega) (m+1)))
    rw [Two,power_right,← Two,← two_shift,delta]
    have h := two_add (two_add (hp 0) (hp i)) (two_shift.mpr (hp d))
    have neg : ∀ {f : StreamZ}, Two i f → Two i (fun n => -f n) := by
      intro f hf
      have hneg : ∀ m, power 2 m (fun n => -f n) = fun n => -(power 2 m f n) := by
        intro m
        induction m with
        | zero => rfl
        | succ m ih' =>
          funext n
          simp only [power,ih',diff]
          omega
      unfold Two
      rw [hneg]
      obtain ⟨N,hN⟩ := hf
      exact ⟨N, fun n hn => by simp [hN n hn]⟩
    have e (a b : Int) : a - 2*b = a + -(b+b) := by omega
    simp only [e]
    exact two_add h (neg (two_add (hp d) (hp d)))


/-- The exact nonempty-word recursion before any cutoff. Starting with a
permutation of length m, with last entry d+1, append n letters by their
ranks. An append of rank m+1 is a maximum. Every other zero-J append has
rank c+1 with 0 ≤ c ≤ d and costs c in I, by (14) in the source. -/
def insertions : Nat → Nat → Nat → Nat → Int
  | i, _, _, 0 => if i = 0 then 1 else 0
  | i, m, d, n+1 => insertions i (m+1) 0 n + insertions i (m+1) m n +
      total (fun c => insertions (i-c) (m+1) c n) (min d i)
termination_by _ _ _ n => n

theorem total_congr {u v : Nat → Int} {d : Nat}
    (h : ∀ c, 1 ≤ c → c ≤ d → u c = v c) : total u d = total v d := by
  induction d with
  | zero => rfl
  | succ d ih =>
    rw [total, total, ih (fun c hc hd => h c hc (by omega)), h (d+1) (by omega) (by omega)]

theorem tail_cap {i d : Nat} (h : i ≤ d) : tailCount i d = tailCount i i := by
  funext n
  cases n <;> simp [tailCount, Nat.min_eq_right h]

theorem stable {i m : Nat} (h : i ≤ m) (d n : Nat) :
    insertions i m d n = tailCount i d n := by
  induction n generalizing i m d with
  | zero => simp [insertions,tailCount]
  | succ n ih =>
    rw [insertions, tailCount, ih (by omega), ih (by omega), tail_cap h]
    apply congrArg (fun x => tailCount i 0 n + tailCount i i n + x)
    exact total_congr (fun c _ _ => ih (by omega) c)

theorem two_total {k d : Nat} {u : Nat → StreamZ}
    (h : ∀ c, 1 ≤ c → c ≤ d → Two k (u c)) :
    Two k (fun n => total (fun c => u c n) d) := by
  induction d with
  | zero => exact two_zero _
  | succ d ih =>
    exact two_add (ih (fun c hc hd => h c hc (by omega))) (h (d+1) (by omega) (by omega))

theorem insertions_rational (i m d : Nat) : Two (i+1) (insertions i m d) := by
  by_cases h : i ≤ m
  · rw [show insertions i m d = tailCount i d from funext (stable h d)]
    exact tail_rational i d
  · rw [← two_shift]
    simp only [insertions]
    refine two_add (two_add (insertions_rational i (m+1) 0)
      (insertions_rational i (m+1) m)) ?_
    refine two_total (u := fun c => insertions (i-c) (m+1) c) ?_
    intro c _ _
    exact power_more 2 (k := i-c+1) (by omega) (insertions_rational (i-c) (m+1) c)
termination_by i-m
decreasing_by all_goals omega

/-- Start with the one-letter permutation. The index n here is the number
of subsequent insertions, so V_{i,0} is x times this stream's series. -/
theorem zero_second_defect (i : Nat) : finite (power 2 (i+1) (insertions i 1 0)) :=
  insertions_rational i 1 0

/-- One run with an arbitrary number of additional minima. -/
def stretch (f : StreamZ) : StreamZ
  | 0 => f 0
  | n+1 => stretch f n + f (n+1)

def runs : Nat → StreamZ → StreamZ
  | 0, f => f
  | h+1, f => stretch (runs h f)

theorem pop (f : StreamZ) :
    diff 1 (stretch f) = fun n => f (n+1) := by
  funext n
  simp [diff, stretch]; omega

def Numerator (k j : Nat) (f : StreamZ) : Prop := Two k (power 1 j f)

theorem numerator_shift {k j : Nat} {f : StreamZ} :
    Numerator k j (fun n => f (n+1)) ↔ Numerator k j f := by
  unfold Numerator
  rw [power_shift, two_shift]

theorem numerator_add {k j : Nat} {f g : StreamZ}
    (hf : Numerator k j f) (hg : Numerator k j g) :
    Numerator k j (fun n => f n + g n) := by
  unfold Numerator
  rw [power_add]
  exact two_add hf hg

theorem numerator_finite {k j : Nat} {f : StreamZ} (h : finite f) :
    Numerator k j f := finite_power 2 k (finite_power 1 j h)

theorem two_diff_one {k : Nat} {f : StreamZ} (hf : Two k f) : Two k (diff 1 f) := by
  have commute : ∀ m, power 2 m (diff 1 f) = diff 1 (power 2 m f) := by
    intro m
    induction m with
    | zero => rfl
    | succ m ih =>
      funext n
      simp only [power, ih, diff]
      omega
  unfold Two
  rw [commute]
  exact finite_diff 1 hf

theorem runs_numerator {k j h : Nat} {f : StreamZ} (hh : h ≤ j) (hf : Two k f) :
    Numerator k j (runs h f) := by
  induction j generalizing h with
  | zero =>
    have : h = 0 := by omega
    subst h
    exact hf
  | succ j ih =>
    cases h with
    | zero => exact two_diff_one (ih (Nat.zero_le j))
    | succ h =>
      rw [Numerator,power_right,runs,pop,← Numerator,numerator_shift]
      exact ih (by omega)

def delay (b : Nat) (f : StreamZ) : StreamZ :=
  fun n => if b ≤ n then f (n-b) else 0

theorem delay_numerator {k j : Nat} {f : StreamZ} (b : Nat) (hf : Numerator k j f) :
    Numerator k j (delay b f) := by
  induction b with
  | zero => unfold delay; simpa using hf
  | succ b ih =>
    rw [← numerator_shift]
    unfold delay at ih ⊢
    simpa using ih

/-- A compressed prefix and the two inputs needed to count all its tails. -/
structure Branch where
  base : Nat
  longRuns : Nat
  remaining : Nat
  cap : Nat

def Branch.count (b : Branch) : StreamZ :=
  delay b.base (runs b.longRuns (tailCount b.remaining b.cap))

def enumerate : List Branch → StreamZ
  | [] => fun _ => 0
  | b :: bs => fun n => b.count n + enumerate bs n

theorem enumerate_numerator {i j : Nat} {bs : List Branch}
    (h : ∀ b ∈ bs, b.remaining ≤ i ∧ b.longRuns ≤ j) :
    Numerator (i+1) j (enumerate bs) := by
  induction bs with
  | nil => exact numerator_finite ⟨0,fun _ _ => rfl⟩
  | cons b bs ih =>
    obtain ⟨hi,hj⟩ := h b (by simp)
    refine numerator_add ?_ (ih (fun c hc => h c (by simp [hc])))
    exact delay_numerator b.base (runs_numerator hj
      (power_more 2 (k := b.remaining+1) (by omega) (tail_rational b.remaining b.cap)))

/-- The algebraic step of Conjecture 5.11. The finite prefix decomposition
is proved on paper in the accompanying README. The correction accounts for
lengths smaller than the cutoff. -/
theorem denominator {i j : Nat} {bs : List Branch} {F short : StreamZ}
    (h : ∀ b ∈ bs, b.remaining ≤ i ∧ b.longRuns ≤ j)
    (hs : finite short)
    (cover : ∀ n, F n = short n + enumerate bs n) :
    finite (power 2 (i+1) (power 1 j F)) := by
  rw [show F = fun n => short n + enumerate bs n from funext cover]
  exact numerator_add (numerator_finite hs) (enumerate_numerator h)

#print axioms zero_second_defect
#print axioms denominator

end Rajchgot

import Std

/-! Uniform finite harmonic estimate for the kth-largest cycle. -/
namespace CycleGrowth

def total (f : Nat → Rat) : Nat → Rat
  | 0 => 0
  | n+1 => total f n + f n

def H : Nat → Rat
  | 0 => 0
  | n+1 => H n + 1 / (↑(n+1) : Rat)

theorem inverse_id {m : Nat} (hm : 0 < m) :
    (m : Rat) * (1 / (m : Rat)) = 1 := by
  have pos := Rat.natCast_pos.mpr hm
  rw [Rat.mul_comm, Rat.div_mul_cancel (by grind)]

theorem harmonic_step (m : Nat) : H m ≤ H (m+1) := by
  have pos : 0 < (↑(m+1) : Rat) := Rat.natCast_pos.mpr (by omega)
  have nonneg : 0 ≤ 1 / (↑(m+1) : Rat) := by
    apply Rat.le_of_mul_le_mul_left _ pos
    rw [inverse_id (by omega)]
    grind
  rw [H]
  grind

theorem harmonic_mono {m n : Nat} (h : m ≤ n) : H m ≤ H n := by
  induction h with
  | refl => exact Rat.le_refl
  | step _ ih => exact Rat.le_trans ih (harmonic_step _)

theorem harmonic_pos (n : Nat) : 0 ≤ H n := harmonic_mono (Nat.zero_le n)

theorem harmonic_majorant {N : Nat} {C : Rat} {f : Nat → Rat}
    (first : f 0 ≤ 1)
    (bound : ∀ i, 0 < i → i ≤ N → (i : Rat) * f i ≤ C)
    (n : Nat) (hn : n ≤ N) : total f (n+1) ≤ 1 + C * H n := by
  induction n with
  | zero => simp [total, H]; grind
  | succ n ih =>
    have old := ih (by omega)
    have price : f (n+1) ≤ C * (1 / (↑(n+1) : Rat)) := by
      apply Rat.le_of_mul_le_mul_left _ (Rat.natCast_pos.mpr (by omega : 0 < n+1))
      rw [← Rat.mul_assoc, Rat.mul_comm _ C, Rat.mul_assoc, inverse_id (by omega)]
      have := bound (n+1) (by omega) hn
      grind
    rw [total, H, Rat.mul_add]
    grind

/-- Hypotheses for F h n = probability of at most h cycles longer than r.
They are consequences of conditioning on the cycle of 1 and evaluating
the all-short exponential generating function at 1. -/
structure TailData (F : Nat → Nat → Rat) (r : Rat) : Prop where
  positive : 1 ≤ r
  empty : ∀ h, F h 0 ≤ 1
  short : ∀ n, total (F 0) n ≤ 4*r
  recur : ∀ h n : Nat, 0 < n → (n : Rat) * F (h+1) n ≤ r + total (F h) n

def bound (r : Rat) (N h : Nat) : Rat := 5*r * (2 + H N)^h

theorem large (r : Rat) (N h : Nat) (hr : 1 ≤ r) : r ≤ bound r N h := by
  have hN := harmonic_pos N
  induction h with
  | zero => simp [bound]; grind
  | succ h ih =>
    have pos : 0 ≤ bound r N h := by grind
    have g := Rat.mul_le_mul_of_nonneg_left (by grind : 1 ≤ 2+H N) pos
    unfold bound at *
    rw [Rat.pow_succ, ← Rat.mul_assoc]
    grind

theorem tail {F : Nat → Nat → Rat} {r : Rat} (p : TailData F r)
    (N h n : Nat) (hn : 0 < n) (cap : n ≤ N) :
    (n : Rat) * F (h+1) n ≤ bound r N h := by
  induction h generalizing n with
  | zero =>
    have step := p.recur 0 n hn
    have base := p.short n
    simp [bound]
    grind
  | succ h ih =>
    have step := p.recur (h+1) n hn
    have sum := harmonic_majorant (p.empty (h+1)) ih (n-1) (by omega)
    rw [Nat.sub_add_cancel hn] at sum
    have lower := large r N h p.positive
    have pos := p.positive
    have scale := Rat.mul_le_mul_of_nonneg_left
      (harmonic_mono (by omega : n-1 ≤ N)) (by grind : 0 ≤ bound r N h)
    have eq : bound r N (h+1) = bound r N h * (2 + H N) := by
      unfold bound; rw [Rat.pow_succ, ← Rat.mul_assoc]
    rw [eq, Rat.mul_add]
    grind

#print axioms harmonic_majorant
#print axioms tail
end CycleGrowth

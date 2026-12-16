import Mathlib

/-!
# Non-degenerate periodic integer continued fractions of `√m`: the algebraic core

Notation of arXiv:2612.09467.  `M c = !![c, 1; 1, 0]`, `W [c₁, …, cₙ] = M c₁ * ⋯ * M cₙ`.

`IsExp m bs as` is the *algebraic* form of
"`[b₁, …, b_N, \overline{a₁, …, a_ℓ}]` is a PICF expansion of `+√m`":
with `B = W bs`, `A = W as` there are integers `u, v` with `v ≠ 0`, `0 < u * v` and
`B * A = !![u, m * v; v, u] * B`, i.e. `B A B⁻¹ = !![u, m v; v, u]`.
The equivalence of this algebraic statement with convergence of the continued fraction to `√m`
(for `m` a positive non-square integer) is the Brock–Elkies–Jordan criterion quoted as
Propositions 2.1 and 2.2 in the paper; it is *not* formalized here.
-/

namespace PICF

open Matrix

/-- `M(c)` of the paper. -/
def M (c : ℤ) : Matrix (Fin 2) (Fin 2) ℤ := !![c, 1; 1, 0]

/-- `M(c₁, …, cₙ) = M(c₁) ⋯ M(cₙ)`. -/
def W (cs : List ℤ) : Matrix (Fin 2) (Fin 2) ℤ := (cs.map M).prod

/-- The matrix `!![u, m v; v, u]`. -/
def E (m u v : ℤ) : Matrix (Fin 2) (Fin 2) ℤ := !![u, m * v; v, u]

/-- Algebraic form of "`[bs, \overline{as}]` is a PICF expansion of `+√m`". -/
def IsExp (m : ℤ) (bs as : List ℤ) : Prop :=
  ∃ u v : ℤ, v ≠ 0 ∧ 0 < u * v ∧ W bs * W as = E m u v * W bs

/-- All partial quotients of the period are non-zero. -/
def NonDeg (as : List ℤ) : Prop := ∀ x ∈ as, x ≠ 0

@[simp] theorem W_nil : W [] = 1 := by simp [W]
@[simp] theorem W_cons (c : ℤ) (cs : List ℤ) : W (c :: cs) = M c * W cs := by simp [W]
@[simp] theorem W_append (xs ys : List ℤ) : W (xs ++ ys) = W xs * W ys := by simp [W]
theorem W_singleton (c : ℤ) : W [c] = M c := by simp

/-! ## Matrix identities -/

/-- Removing a zero partial quotient: `M(a) M(0) M(c) = M(a + c)`. -/
theorem M_zero_M (a c : ℤ) : M a * M 0 * M c = M (a + c) := by
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [M, Matrix.mul_apply, Fin.sum_univ_two, add_comm]

/-- First lengthening move. -/
theorem move₁ (x y : ℤ) : M (x - 1) * M 2 * M (-1) * M (y + 2) = -(M x * M y) := by
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [M, Matrix.mul_apply, Fin.sum_univ_two] <;> ring

/-- Mirror image of the first move. -/
theorem move₁' (x y : ℤ) : M (x + 1) * M (-2) * M 1 * M (y - 2) = -(M x * M y) := by
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [M, Matrix.mul_apply, Fin.sum_univ_two] <;> ring

/-- Second lengthening move. -/
theorem move₂ (x y : ℤ) : M (x + 2) * M (-1) * M 2 * M (y - 1) = -(M x * M y) := by
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [M, Matrix.mul_apply, Fin.sum_univ_two] <;> ring

/-- Mirror image of the second move. -/
theorem move₂' (x y : ℤ) : M (x - 2) * M 1 * M (-2) * M (y + 1) = -(M x * M y) := by
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [M, Matrix.mul_apply, Fin.sum_univ_two] <;> ring

theorem E_neg (m u v : ℤ) : E m (-u) (-v) = -E m u v := by
  ext i j; fin_cases i <;> fin_cases j <;> simp [E]

theorem E_cube (m u v : ℤ) :
    E m u v * E m u v * E m u v =
      E m (u ^ 3 + 3 * m * u * v ^ 2) (3 * u ^ 2 * v + m * v ^ 3) := by
  ext i j; fin_cases i <;> fin_cases j <;>
    simp [E, Matrix.mul_apply, Fin.sum_univ_two] <;> ring

theorem det_M (c : ℤ) : (M c).det = -1 := by simp [M, Matrix.det_fin_two]

theorem det_W (cs : List ℤ) : (W cs).det = (-1) ^ cs.length := by
  induction cs with
  | nil => simp
  | cons c cs ih => simp [Matrix.det_mul, det_M, ih, pow_succ, mul_comm]

theorem det_E (m u v : ℤ) : (E m u v).det = u ^ 2 - m * v ^ 2 := by
  simp [E, Matrix.det_fin_two]; ring

/-- The Pell equation satisfied by `(u, v)`. -/
theorem pell_of_eq {m u v : ℤ} {bs as : List ℤ} (h : W bs * W as = E m u v * W bs) :
    u ^ 2 - m * v ^ 2 = (-1) ^ as.length := by
  have h1 := congrArg Matrix.det h
  rw [Matrix.det_mul, Matrix.det_mul, det_W, det_W, det_E] at h1
  have h2 : ((-1 : ℤ) ^ bs.length) ≠ 0 := pow_ne_zero _ (by norm_num)
  have h3 : (-1 : ℤ) ^ bs.length * (-1) ^ as.length
      = (-1) ^ bs.length * (u ^ 2 - m * v ^ 2) := by rw [h1]; ring
  exact (mul_left_cancel₀ h2 h3).symm

/-- The trace identity `2u = tr A`. -/
theorem trace_of_eq {m u v : ℤ} {bs as : List ℤ} (h : W bs * W as = E m u v * W bs) :
    (W as).trace = 2 * u := by
  have hB : IsUnit (W bs).det := by
    rw [det_W]; exact (isUnit_neg_one (α := ℤ)).pow _
  have hinv : (W bs)⁻¹ * W bs = 1 := Matrix.nonsing_inv_mul _ hB
  have h1 : W as = (W bs)⁻¹ * (E m u v * W bs) := by
    rw [← h, ← Matrix.mul_assoc, hinv, Matrix.one_mul]
  rw [h1, Matrix.trace_mul_comm, Matrix.mul_assoc, Matrix.mul_nonsing_inv _ hB, Matrix.mul_one]
  simp [E, Matrix.trace_fin_two]; ring

/-! ## Lemma B: a non-degenerate period can be lengthened by two -/

theorem nonDeg_cons {x : ℤ} {l : List ℤ} : NonDeg (x :: l) ↔ x ≠ 0 ∧ NonDeg l := by
  simp [NonDeg]

/-- **Lemma B.** `M*_{1,n} ⊆ M*_{1,n+2}`: explicitly, by one of four local rewritings of the first
two partial quotients of the period (or by tripling a period of length one). -/
theorem lengthen_by_two {m : ℤ} (hm : 0 < m) {b : ℤ} {as : List ℤ} (hne : as ≠ [])
    (hnd : NonDeg as) (h : IsExp m [b] as) :
    ∃ as' : List ℤ, as'.length = as.length + 2 ∧ NonDeg as' ∧ IsExp m [b] as' := by
  obtain ⟨u, v, hv, huv, heq⟩ := h
  match as, hne, hnd, heq with
  | [a], _, hnd, heq =>
    -- tripling the period
    refine ⟨[a, a, a], rfl, ?_, u ^ 3 + 3 * m * u * v ^ 2, 3 * u ^ 2 * v + m * v ^ 3, ?_, ?_, ?_⟩
    · have ha : a ≠ 0 := hnd a (by simp)
      intro x hx; simp at hx; rw [hx]; exact ha
    · have : 3 * u ^ 2 * v + m * v ^ 3 = v * (3 * u ^ 2 + m * v ^ 2) := by ring
      rw [this]
      have hv2 : 0 < v ^ 2 := by positivity
      have : 0 < 3 * u ^ 2 + m * v ^ 2 := by positivity
      exact mul_ne_zero hv this.ne'
    · have hv2 : 0 < v ^ 2 := by positivity
      have hu2 : 0 ≤ u ^ 2 := by positivity
      have e : (u ^ 3 + 3 * m * u * v ^ 2) * (3 * u ^ 2 * v + m * v ^ 3)
          = (u * v) * ((u ^ 2 + 3 * m * v ^ 2) * (3 * u ^ 2 + m * v ^ 2)) := by ring
      rw [e]
      have p1 : 0 < u ^ 2 + 3 * m * v ^ 2 := by positivity
      have p2 : 0 < 3 * u ^ 2 + m * v ^ 2 := by positivity
      positivity
    · simp only [W_cons, W_nil, Matrix.mul_one] at heq ⊢
      rw [← E_cube]
      have e2 : M b * M a * M a = E m u v * E m u v * M b := by
        rw [heq, Matrix.mul_assoc, heq, ← Matrix.mul_assoc]
      calc M b * (M a * (M a * M a)) = M b * M a * M a * M a := by simp only [Matrix.mul_assoc]
        _ = E m u v * E m u v * (M b * M a) := by rw [e2, Matrix.mul_assoc]
        _ = E m u v * E m u v * E m u v * M b := by rw [heq, ← Matrix.mul_assoc]
  | x :: y :: rest, _, hnd, heq =>
    obtain ⟨hx, hnd'⟩ := nonDeg_cons.1 hnd
    obtain ⟨hy, hrest⟩ := nonDeg_cons.1 hnd'
    -- every candidate has product `-(M x * M y) * W rest`
    have key : ∀ p q r s : ℤ, M p * M q * M r * M s = -(M x * M y) →
        p ≠ 0 → q ≠ 0 → r ≠ 0 → s ≠ 0 →
        ∃ as' : List ℤ, as'.length = (x :: y :: rest).length + 2 ∧ NonDeg as' ∧
          IsExp m [b] as' := by
      intro p q r s hid hp hq hr hs
      refine ⟨p :: q :: r :: s :: rest, by simp, ?_, -u, -v, neg_ne_zero.2 hv, by simpa using huv, ?_⟩
      · intro z hz
        simp only [List.mem_cons] at hz
        rcases hz with rfl | rfl | rfl | rfl | hz
        · exact hp
        · exact hq
        · exact hr
        · exact hs
        · exact hrest z hz
      · simp only [W_cons, W_nil, Matrix.mul_one] at heq ⊢
        have e1 : M p * (M q * (M r * (M s * W rest))) = (M p * M q * M r * M s) * W rest := by
          simp [Matrix.mul_assoc]
        rw [e1, hid, E_neg, Matrix.neg_mul, Matrix.mul_neg, Matrix.neg_mul, ← heq]
        simp [Matrix.mul_assoc]
    by_cases c1 : x ≠ 1 ∧ y ≠ -2
    · exact key _ _ _ _ (move₁ x y) (sub_ne_zero.2 c1.1) (by norm_num) (by norm_num)
        (by intro h0; exact c1.2 (by linarith))
    by_cases c2 : x ≠ -1 ∧ y ≠ 2
    · exact key _ _ _ _ (move₁' x y) (by intro h0; exact c2.1 (by linarith)) (by norm_num)
        (by norm_num) (sub_ne_zero.2 c2.2)
    -- remaining cases: (x, y) = (1, 2) or (-1, -2)
    by_cases c3 : x ≠ -2 ∧ y ≠ 1
    · exact key _ _ _ _ (move₂ x y) (by intro h0; exact c3.1 (by linarith)) (by norm_num)
        (by norm_num) (sub_ne_zero.2 c3.2)
    by_cases c4 : x ≠ 2 ∧ y ≠ -1
    · exact key _ _ _ _ (move₂' x y) (sub_ne_zero.2 c4.1) (by norm_num) (by norm_num)
        (by intro h0; exact c4.2 (by linarith))
    exfalso
    simp only [not_and_or, not_not] at c1 c2 c3 c4
    omega

/-! ## Lemma A: a zero in the period shortens the period by two -/

/-- A period of length one or two that is an expansion of `√m` has no zero partial quotient. -/
theorem nonDeg_of_short {m : ℤ} (hm : 0 < m) {b : ℤ} {as : List ℤ} (hlen : as.length ≤ 2)
    (h : IsExp m [b] as) : NonDeg as := by
  obtain ⟨u, v, hv, huv, heq⟩ := h
  have hp := pell_of_eq heq
  have ht := trace_of_eq heq
  have hv2 : 0 < v ^ 2 := by positivity
  have hmv : 0 < m * v ^ 2 := by positivity
  match as, hlen, hp, ht with
  | [], _, hp, ht =>
    intro x hx; simp at hx
  | [a], _, hp, ht =>
    intro x hx
    simp only [List.mem_singleton] at hx
    subst hx
    intro h0
    subst h0
    have : u = 0 := by
      simp [M, Matrix.trace_fin_two] at ht; omega
    rw [this] at huv; simp at huv
  | [a, c], _, hp, ht =>
    have hac : a * c = 2 * u - 2 := by
      simp [M, Matrix.trace_fin_two] at ht; linarith
    simp only [List.length_cons, List.length_nil] at hp
    have hp' : u ^ 2 - m * v ^ 2 = 1 := by rw [hp]; norm_num
    have hu1 : u ≠ 1 := by
      intro h1; rw [h1] at hp'; nlinarith
    intro x hx
    simp only [List.mem_cons, List.not_mem_nil, or_false] at hx
    intro h0
    apply hu1
    rcases hx with rfl | rfl
    · rw [h0] at hac; linarith
    · rw [h0] at hac; linarith
  | _ :: _ :: _ :: _, hlen, _, _ => simp at hlen

/-- A list with a zero, whose first and last entries are non-zero, contains `x, 0, y`. -/
theorem exists_mid_zero {l : List ℤ} (h0 : (0 : ℤ) ∈ l) (hhead : ∀ t, l ≠ 0 :: t)
    (hlast : ∀ t, l ≠ t ++ [0]) : ∃ p x y s, l = p ++ x :: 0 :: y :: s := by
  obtain ⟨p, s, rfl⟩ := List.append_of_mem h0
  rcases List.eq_nil_or_concat p with rfl | ⟨p', x, rfl⟩
  · exact absurd rfl (hhead s)
  · cases s with
    | nil => exact absurd (by simp) (hlast (p' ++ [x]))
    | cons y s => exact ⟨p', x, y, s, by simp⟩

/-- **Lemma A.** If the period of a `(1, n)`-type expansion (`n ≥ 3`) contains a zero, then `√m` has a
`(1, n-2)`-type or a `(2, n-2)`-type expansion. -/
theorem shorten {m : ℤ} {b : ℤ} {as : List ℤ} (hlen : 3 ≤ as.length) (h0 : (0 : ℤ) ∈ as)
    (h : IsExp m [b] as) :
    (∃ b' as', as'.length + 2 = as.length ∧ IsExp m [b'] as') ∨
    (∃ b₁ b₂ as', as'.length + 2 = as.length ∧ IsExp m [b₁, b₂] as') := by
  obtain ⟨u, v, hv, huv, heq⟩ := h
  by_cases hlast : ∃ t, as = t ++ [0]
  · -- zero at the end: `[b; \overline{a₁, mid, z, 0}] = [b, a₁; \overline{mid, z + a₁}]`
    right
    obtain ⟨t, rfl⟩ := hlast
    match t, hlen with
    | [], hlen => simp at hlen
    | a₁ :: t', hlen =>
      rcases List.eq_nil_or_concat t' with rfl | ⟨mid, z, rfl⟩
      · simp at hlen
      · refine ⟨b, a₁, mid ++ [z + a₁], by simp, u, v, hv, huv, ?_⟩
        simp only [W_cons, W_nil, W_append, Matrix.mul_one, List.cons_append, List.concat_eq_append] at heq ⊢
        rw [← M_zero_M z a₁]
        calc M b * M a₁ * (W mid * (M z * M 0 * M a₁))
            = (M b * (M a₁ * (W mid * M z * M 0))) * M a₁ := by simp [Matrix.mul_assoc]
          _ = E m u v * M b * M a₁ := by rw [heq]
          _ = E m u v * (M b * M a₁) := by rw [Matrix.mul_assoc]
  · left
    by_cases hhead : ∃ t, as = 0 :: t
    · -- zero at the start: `[b; \overline{0, a₂, mid, z}] = [b + a₂; \overline{mid, z + a₂}]`
      obtain ⟨t, rfl⟩ := hhead
      match t, hlen with
      | [], hlen => simp at hlen
      | a₂ :: t', hlen =>
        rcases List.eq_nil_or_concat t' with rfl | ⟨mid, z, rfl⟩
        · simp at hlen
        · refine ⟨b + a₂, mid ++ [z + a₂], by simp, u, v, hv, huv, ?_⟩
          simp only [W_cons, W_nil, W_append, Matrix.mul_one, List.concat_eq_append] at heq ⊢
          rw [← M_zero_M z a₂, ← M_zero_M b a₂]
          calc M b * M 0 * M a₂ * (W mid * (M z * M 0 * M a₂))
              = (M b * (M 0 * (M a₂ * (W mid * M z)))) * (M 0 * M a₂) := by
                simp [Matrix.mul_assoc]
            _ = E m u v * M b * (M 0 * M a₂) := by rw [heq]
            _ = E m u v * (M b * M 0 * M a₂) := by simp [Matrix.mul_assoc]
    · -- zero in the middle: `[…, x, 0, y, …] = […, x + y, …]`
      obtain ⟨p, x, y, s, rfl⟩ := exists_mid_zero h0
        (fun t ht => hhead ⟨t, ht⟩) (fun t ht => hlast ⟨t, ht⟩)
      refine ⟨b, p ++ (x + y) :: s, by simp; omega, u, v, hv, huv, ?_⟩
      simp only [W_cons, W_nil, W_append, Matrix.mul_one] at heq ⊢
      rw [← M_zero_M x y, ← heq]
      simp [Matrix.mul_assoc]

/-! ## Main theorem (conditional on Theorem 1 of the paper) -/

/-- The instance of Theorem 1 of arXiv:2612.09467 that is used: a `(2, ℓ)`-type expansion of `√m`
can be replaced by a `(1, ℓ)`-type expansion (zeros allowed). -/
def PaperTheorem1 (m : ℤ) : Prop :=
  ∀ (b₁ b₂ : ℤ) (as : List ℤ), as ≠ [] → IsExp m [b₁, b₂] as →
    ∃ (b : ℤ) (as' : List ℤ), as'.length = as.length ∧ IsExp m [b] as'

/-- **Main theorem.** Assume Theorem 1 of the paper for `m`.  If `√m` has a `(1, ℓ)`-type expansion,
then it has a non-degenerate `(1, ℓ)`-type expansion. -/
theorem exists_nonDeg {m : ℤ} (hm : 0 < m) (hT1 : PaperTheorem1 m) :
    ∀ (n : ℕ) (b : ℤ) (as : List ℤ), as.length = n → 1 ≤ n → IsExp m [b] as →
      ∃ (b' : ℤ) (as' : List ℤ), as'.length = n ∧ NonDeg as' ∧ IsExp m [b'] as' := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro b as hlen hn h
    by_cases hnd : NonDeg as
    · exact ⟨b, as, hlen, hnd, h⟩
    · have hn3 : 3 ≤ as.length := by
        by_contra hlt
        exact hnd (nonDeg_of_short hm (by omega) h)
      have h0 : (0 : ℤ) ∈ as := by
        simp only [NonDeg, not_forall] at hnd
        obtain ⟨x, hx, hx0⟩ := hnd
        simp only [ne_eq, not_not] at hx0
        exact hx0 ▸ hx
      -- a `(1, n-2)`-type expansion
      have hshort : ∃ b' as', as'.length + 2 = as.length ∧ IsExp m [b'] as' := by
        rcases shorten hn3 h0 h with h1 | ⟨b₁, b₂, as', hl, h2⟩
        · exact h1
        · have hne : as' ≠ [] := by
            intro hnil; rw [hnil] at hl; simp at hl; omega
          obtain ⟨b', as'', hl', h3⟩ := hT1 b₁ b₂ as' hne h2
          exact ⟨b', as'', by omega, h3⟩
      obtain ⟨b', as', hl, h'⟩ := hshort
      obtain ⟨b'', as'', hl'', hnd'', h''⟩ :=
        ih as'.length (by omega) b' as' rfl (by omega) h'
      have hne : as'' ≠ [] := by
        intro hnil; rw [hnil] at hl''; simp at hl''; omega
      obtain ⟨as₃, hl₃, hnd₃, h₃⟩ := lengthen_by_two hm hne hnd'' h''
      exact ⟨b'', as₃, by omega, hnd₃, h₃⟩

end PICF

#print axioms PICF.lengthen_by_two
#print axioms PICF.shorten
#print axioms PICF.exists_nonDeg

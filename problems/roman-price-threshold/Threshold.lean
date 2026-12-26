import Std

/-! Exact robust optimality for a finite family of allowed purchases.
The family can be arbitrary, including the successful edge sets of
Definition 2 of arXiv:2612.33352 (see README for the graph reductions).
-/
namespace RomanPrice

variable {E R : Type}
abbrev Bundle (E : Type) := E → Bool

def diff (B F : Bundle E) : Bundle E := fun e => B e && !F e
def both (B F : Bundle E) : Bundle E := fun e => B e && F e

def card (B : Bundle E) : List E → Nat
  | [] => 0
  | e :: es => if B e then card B es + 1 else card B es

theorem split_card (B F : Bundle E) (es : List E) :
    card B es = card (diff B F) es + card (both B F) es := by
  induction es with
  | nil => rfl
  | cons e es ih =>
    cases hb : B e <;> cases hf : F e <;>
      simp only [card, hb, hf, diff, both] at * <;> simp_all <;> omega

section Prices

variable [OfNat R 0] [Add R] [LE R] [Std.IsLinearOrder R]

structure Laws (R : Type) [OfNat R 0] [Add R] [LE R] : Prop where
  zero_add (x : R) : 0 + x = x
  assoc (x y z : R) : (x + y) + z = x + (y + z)
  commute (x y : R) : x + y = y + x
  cancel (x y z : R) : x + z ≤ y + z ↔ x ≤ y

def cost (c : E → R) (B : Bundle E) : List E → R
  | [] => 0
  | e :: es => if B e then c e + cost c B es else cost c B es

def copies (p : R) : Nat → R
  | 0 => 0
  | n + 1 => p + copies p n

omit [Std.IsLinearOrder R] in
private theorem split_cost (A : Laws R) (c : E → R) (B F : Bundle E) (es : List E) :
    cost c B es = cost c (diff B F) es + cost c (both B F) es := by
  induction es with
  | nil => exact (A.zero_add _).symm
  | cons e es ih =>
    have switch (x y z : R) : x + (y + z) = y + (x + z) := by
      rw [← A.assoc, A.commute x y, A.assoc]
    cases hb : B e <;> cases hf : F e <;>
      simp [cost, diff, both, hb, hf] at * <;> rw [ih]
    · rw [A.assoc]
    · rw [switch]

omit [Std.IsLinearOrder R] in
theorem compare_cost (A : Laws R) (c : E → R) (B F : Bundle E) (es : List E) :
    cost c B es ≤ cost c F es ↔ cost c (diff B F) es ≤ cost c (diff F B) es := by
  have symm : both F B = both B F := by
    funext e
    exact Bool.and_comm _ _
  rw [split_cost A c B F, split_cost A c F B, symm, A.cancel]

private theorem plus (A : Laws R) {a b c d : R} (h : a ≤ b) (g : c ≤ d) :
    a + c ≤ b + d := by
  apply Std.le_trans ((A.cancel _ _ c).mpr h)
  rw [A.commute b c, A.commute b d]
  exact (A.cancel _ _ b).mpr g

private theorem interval (A : Laws R) {lo hi : R} {c : E → R}
    (h : ∀ e, lo ≤ c e ∧ c e ≤ hi) (B : Bundle E) (es : List E) :
    copies lo (card B es) ≤ cost c B es ∧ cost c B es ≤ copies hi (card B es) := by
  induction es with
  | nil => exact ⟨Std.le_refl _, Std.le_refl _⟩
  | cons e es ih =>
    cases he : B e
    · simpa [cost, card, he] using ih
    · simp only [cost, card, he, ite_true, copies]
      exact ⟨plus A (h e).1 ih.1, plus A (h e).2 ih.2⟩

def prefer (lo hi : R) (F : Bundle E) (e : E) := if F e then lo else hi

omit [LE R] [Std.IsLinearOrder R] in
private theorem extreme (lo hi : R) (B F : Bundle E) (es : List E) :
    cost (prefer lo hi F) (diff B F) es = copies hi (card (diff B F) es) ∧
    cost (prefer lo hi F) (diff F B) es = copies lo (card (diff F B) es) := by
  induction es with
  | nil => exact ⟨rfl, rfl⟩
  | cons e es ih =>
    cases hb : B e <;> cases hf : F e <;>
      simp [prefer, diff, cost, card, hb, hf, copies] at * <;> simp [ih]

private theorem cheapest (c : E → R) (es : List E) (fs : List (Bundle E)) (h : fs ≠ []) :
    ∃ F ∈ fs, ∀ D ∈ fs, cost c F es ≤ cost c D es := by
  induction fs with
  | nil => contradiction
  | cons F fs ih =>
    by_cases empty : fs = []
    · subst fs
      exact ⟨F, by simp, by simp [Std.le_refl]⟩
    obtain ⟨B, hb, least⟩ := ih empty
    rcases Std.le_total (a := cost c F es) (b := cost c B es) with le | le
    · refine ⟨F, by simp, fun D hd => ?_⟩
      rcases List.mem_cons.mp hd with rfl | hd
      · exact Std.le_refl _
      exact Std.le_trans le (least D hd)
    · refine ⟨B, by simp [hb], fun D hd => ?_⟩
      rcases List.mem_cons.mp hd with rfl | hd
      · exact le
      exact least D hd

/-- Every assignment in the interval admits some cheapest bundle of size r. -/
def safe (es : List E) (fs : List (Bundle E)) (r : Nat) (lo hi : R) :=
  ∀ c : E → R, (∀ e, lo ≤ c e ∧ c e ≤ hi) →
    ∃ B ∈ fs, card B es = r ∧ ∀ F ∈ fs, cost c B es ≤ cost c F es

/-- The optimum over continuous prices is decided by finite set differences. -/
theorem threshold (A : Laws R) (es : List E) (fs : List (Bundle E)) (hfs : fs ≠ [])
    (r : Nat) (lo hi : R) (h : lo ≤ hi) :
    safe es fs r lo hi ↔
      ∀ F ∈ fs, ∃ B ∈ fs, card B es = r ∧
        copies hi (card (diff B F) es) ≤ copies lo (card (diff F B) es) := by
  constructor
  · intro ok F hf
    have bounded (e : E) : lo ≤ prefer lo hi F e ∧ prefer lo hi F e ≤ hi := by
      rw [prefer]
      split
      · exact ⟨Std.le_refl _, h⟩
      · exact ⟨h, Std.le_refl _⟩
    obtain ⟨B, hb, hr, cheapestB⟩ := ok _ bounded
    refine ⟨B, hb, hr, ?_⟩
    have cmp := (compare_cost A _ _ _ _).mp (cheapestB F hf)
    rw [(extreme lo hi B F es).1, (extreme lo hi B F es).2] at cmp
    exact cmp
  · intro test c hc
    obtain ⟨F, hf, least⟩ := cheapest c es fs hfs
    obtain ⟨B, hb, hr, cmp⟩ := test F hf
    have below : cost c B es ≤ cost c F es := by
      rw [compare_cost A]
      exact Std.le_trans (interval A hc _ _).2 (Std.le_trans cmp (interval A hc _ _).1)
    exact ⟨B, hb, hr, fun D hd => Std.le_trans below (least D hd)⟩

end Prices

private theorem natLaws : Laws Nat := by
  exact ⟨Nat.zero_add, Nat.add_assoc, Nat.add_comm,
    fun _ _ _ => ⟨Nat.le_of_add_le_add_right, fun h => Nat.add_le_add_right h _⟩⟩

private theorem copies_mul (x n : Nat) : copies x n = x * n := by
  induction n with
  | zero => simp [copies]
  | succ n ih => rw [copies, ih, Nat.mul_succ, Nat.add_comm]

theorem ratio_test (es : List E) (fs : List (Bundle E)) (hfs : fs ≠ [])
    (r lo hi : Nat) (h : lo ≤ hi) :
    safe es fs r lo hi ↔
      ∀ F ∈ fs, ∃ B ∈ fs, card B es = r ∧
        hi * card (diff B F) es ≤ lo * card (diff F B) es := by
  rw [threshold natLaws es fs hfs r lo hi h]
  simp only [copies_mul]

theorem differences (B F : Bundle E) (es : List E) :
    card (diff F B) es + card (both B F) es = card F es := by
  have symm : both F B = both B F := by
    funext e
    exact Bool.and_comm _ _
  rw [← symm]
  exact (split_card F B es).symm

/-- The first possible gap above the lower bound is at least 1/r². -/
private theorem strict_margin {r d e : Nat} (hr : 0 < r) (hd : d ≤ r)
    (ht : d < e) (hne : d = r → e ≠ r + 1) :
    (r * r + r + 1) * d ≤ r * r * e := by
  rw [Nat.add_assoc, Nat.add_mul]
  by_cases h : d = r
  · have hle : d + 2 ≤ e := by specialize hne h; omega
    apply Nat.le_trans _ (Nat.mul_le_mul_left _ hle)
    rw [Nat.mul_add, Nat.mul_two, Nat.add_mul, Nat.one_mul, h]
    have he : r ≤ r * r := by simpa using Nat.mul_le_mul_left r hr
    omega
  · have hle : d + 1 ≤ r := by omega
    apply Nat.le_trans _ (Nat.mul_le_mul_left _ ht)
    rw [Nat.mul_succ, Nat.add_mul, Nat.one_mul]
    have he := Nat.mul_le_mul_left r hle
    rw [Nat.mul_succ] at he
    omega

/-- Sharpness means that every rational price ratio strictly above
(r+1)/r fails. The witness must miss *all* minimum-cardinality bundles. -/
theorem sharp (es : List E) (fs : List (Bundle E)) (r : Nat) (hr : 0 < r)
    (existsMin : ∃ B ∈ fs, card B es = r)
    (minimum : ∀ F ∈ fs, r ≤ card F es) :
    (∀ lo hi : Nat, 0 < lo → lo ≤ hi → (r + 1) * lo < r * hi → ¬safe es fs r lo hi) ↔
    ∃ F ∈ fs, card F es = r + 1 ∧
      ∀ B ∈ fs, card B es = r → card (both B F) es = 0 := by
  obtain ⟨base, member, hbase⟩ := existsMin
  have hfs : fs ≠ [] := by intro he; simp [he] at member
  constructor
  · intro fails
    apply Classical.byContradiction
    intro noWitness
    have hp : 0 < r * r := Nat.mul_pos hr hr
    have above : (r + 1) * (r * r) < r * (r * r + r + 1) := by
      rw [Nat.add_mul, Nat.one_mul, Nat.mul_add, Nat.mul_add, Nat.mul_one]
      omega
    apply fails (r * r) (r * r + r + 1) hp (by omega) above
    rw [ratio_test es fs hfs _ _ _ (by omega)]
    intro F hf
    have lb := minimum F hf
    by_cases eq : card F es = r
    · refine ⟨F, hf, eq, ?_⟩
      have dd : diff F F = fun _ => false := by funext e; simp [diff]
      have empty : ∀ l : List E, card (fun _ => false) l = 0 := by
        intro l
        induction l <;> simp_all only [card, Bool.false_eq_true, ite_false]
      simp [dd, empty es]
    have choose : ∃ B ∈ fs, card B es = r ∧
        (card F es = r + 1 → card (both B F) es ≠ 0) := by
      by_cases succ : card F es = r + 1
      · apply Classical.byContradiction
        intro none
        apply noWitness
        refine ⟨F, hf, succ, fun B hb bmin => ?_⟩
        exact Classical.byContradiction (fun hh => none ⟨B, hb, bmin, fun _ => hh⟩)
      · exact ⟨base, member, hbase, fun h => (succ h).elim⟩
    obtain ⟨B, hb, bmin, overlap⟩ := choose
    refine ⟨B, hb, bmin, ?_⟩
    have hbsize := split_card B F es
    have hfsize := differences B F es
    apply strict_margin hr (by omega) (by omega)
    intro disjoint large
    exact overlap (by omega) (by omega)
  · rintro ⟨F, hf, succ, disjoint⟩ lo hi _ h above safePrice
    obtain ⟨B, hb, bmin, cmp⟩ := (ratio_test es fs hfs r lo hi h).mp safePrice F hf
    have hbsize := split_card B F es
    have hfsize := differences B F es
    have empty := disjoint B hb bmin
    rw [show card (diff B F) es = r by omega,
        show card (diff F B) es = r + 1 by omega, Nat.mul_comm hi, Nat.mul_comm lo] at cmp
    omega

/-- Inclusion on the listed universe of permitted edges. -/
def contained (B F : Bundle E) (es : List E) :=
  ∀ e ∈ es, B e = true → F e = true

theorem contained_iff (B F : Bundle E) (es : List E) :
    contained B F es ↔ card (diff B F) es = 0 := by
  induction es with
  | nil => simp [contained, card]
  | cons e es ih =>
    have step : contained B F (e :: es) ↔
        (B e = true → F e = true) ∧ contained B F es := by
      constructor
      · intro h
        exact ⟨h e (by simp), fun x hx => h x (by simp [hx])⟩
      · rintro ⟨he, h⟩ x hx
        rcases List.mem_cons.mp hx with rfl | hx
        · exact he
        exact h x hx
    rw [step, ih, card]
    cases hb : B e <;> cases hf : F e <;> simp [diff, hb, hf]

/-- No strictly smaller feasible subbundle. -/
def minimal (es : List E) (fs : List (Bundle E)) (F : Bundle E) :=
  ∀ B ∈ fs, contained B F es → card F es ≤ card B es

private theorem shrink (es : List E) (fs : List (Bundle E)) (F : Bundle E) (hf : F ∈ fs) :
    ∃ D ∈ fs, contained D F es ∧ minimal es fs D := by
  induction hn : card F es using Nat.strongRecOn generalizing F with
  | ind n ih =>
    by_cases h : ∃ B ∈ fs, contained B F es ∧ card B es < n
    · obtain ⟨B, hb, sub, strict⟩ := h
      obtain ⟨D, hd, lower, hm⟩ := ih _ strict B hb rfl
      exact ⟨D, hd, fun e he hb => sub e he (lower e he hb), hm⟩
    · refine ⟨F, hf, fun _ _ => id, fun B hb sub => ?_⟩
      exact Nat.le_of_not_lt (fun lt => h ⟨B, hb, sub, by omega⟩)

/-- Infinite tolerance for price variation is equivalent to zero spread.
Rational ratios suffice. In fact one integer ratio per bundle gives the
necessity direction. -/
theorem zero_spread (es : List E) (fs : List (Bundle E)) (hfs : fs ≠ [])
    (r : Nat) (minimum : ∀ F ∈ fs, r ≤ card F es) :
    (∀ lo hi : Nat, 0 < lo → lo ≤ hi → safe es fs r lo hi) ↔
      ∀ F ∈ fs, minimal es fs F → card F es = r := by
  constructor
  · intro robust F hf hm
    have test := robust 1 (card F es + 1) (by decide) (by omega)
    obtain ⟨B, hb, bsize, cmp⟩ :=
      (ratio_test es fs hfs r _ _ (by omega)).mp test F hf
    have sub : contained B F es := by
      rw [contained_iff]
      apply Classical.byContradiction
      intro h
      have lb : 1 ≤ card (diff B F) es := by omega
      have hd := Nat.mul_le_mul_left (card F es + 1) lb
      have hsize := differences B F es
      rw [Nat.mul_one] at hd
      rw [Nat.one_mul] at cmp
      omega
    exact Nat.le_antisymm (bsize ▸ hm B hb sub) (minimum F hf)
  · intro zero lo hi _ h
    rw [ratio_test es fs hfs r lo hi h]
    intro F hf
    obtain ⟨D, hd, below, hm⟩ := shrink es fs F hf
    refine ⟨D, hd, zero D hd hm, ?_⟩
    rw [(contained_iff _ _ _).mp below, Nat.mul_zero]
    exact Nat.zero_le _

end RomanPrice

#print axioms RomanPrice.threshold
#print axioms RomanPrice.sharp
#print axioms RomanPrice.zero_spread

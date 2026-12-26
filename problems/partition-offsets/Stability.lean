import Std

/-! The two families of Conjecture 6.1 in arXiv:2612.35794.
The starting coordinates are those of Lemmas 2.1 and 3.1. A band (x,y)
on a diagonal of length n occupies its first x and last y slots. -/
namespace Offset

abbrev Band := Nat × Nat
abbrev Shape := List Band

def mass : Shape → Nat
  | [] => 0
  | (x,y) :: rest => x + y + mass rest

def diff (x y : Nat) := x - y + (y - x)

def apart (p q : Band) := diff p.1 q.1 + diff p.2 q.2

/-- Length of symmetric difference. Two cross-intersections each cancel twice. -/
def delta (n : Nat) (p q : Band) :=
  apart p q - 2 * ((p.1 + q.2 - n) + (q.1 + p.2 - n))

def measure (f : Nat → Band → Band → Nat) : Nat → Shape → Shape → Nat
  | _, [], v => mass v
  | _, u, [] => mass u
  | n, p::u, q::v => f n p q + measure f (n+1) u v

def flat := measure (fun _ => apart) 0
def actual (a : Nat) := measure delta (a+1)

private theorem apart_diag (n : Nat) (u v : Shape) :
    measure (fun _ => apart) n u v = flat u v := by
  unfold flat
  suffices ∀ m, measure (fun _ => apart) n u v = measure (fun _ => apart) m u v from this 0
  induction u generalizing n v with
  | nil => simp [measure]
  | cons _ _ ih =>
    cases v with
    | nil => simp [measure]
    | cons => intro m; simp only [measure, ih (n := n+1) _ (m+1)]

private theorem zero_mass (u v : Shape) (hu : mass u = 0) (hv : mass v = 0)
    (f : Nat → Band → Band → Nat) (hf : ∀ n, f n (0,0) (0,0) = 0) (n : Nat) :
    measure f n u v = 0 := by
  induction u generalizing v n with
  | nil => exact hv
  | cons p u ih =>
    cases v with
    | nil => exact hu
    | cons q v =>
      rcases p with ⟨x,y⟩
      rcases q with ⟨z,w⟩
      simp only [mass] at hu hv
      have hx : x = 0 := by omega
      have hy : y = 0 := by omega
      have hz : z = 0 := by omega
      have hw : w = 0 := by omega
      subst x y z w
      rw [measure, hf, ih v (by omega) (by omega), Nat.zero_add]

private theorem short_band (n : Nat) (p q : Band)
    (hp : p.1+p.2 < n) (hq : q.1+q.2 < n) (hd : delta n p q ≤ 2) :
    delta n p q = apart p q ∨
    (delta n p q = 2 ∧ p.1+p.2+1 = n ∧ q.1+q.2+1 = n ∧ 2 < apart p q) := by
  unfold delta apart diff at *
  omega

private theorem flat_le (n : Nat) (u v : Shape) :
    measure delta n u v ≤ flat u v := by
  rw [← apart_diag n]
  induction u generalizing n v with
  | nil => simp [measure]
  | cons p u ih =>
    cases v with
    | nil => simp [measure]
    | cons q v =>
      simp only [measure]
      exact Nat.add_le_add (Nat.sub_le _ _) (ih (n+1) v)

theorem stable_layer (u v : Shape) (a : Nat)
    (hu : mass u < a) (hv : mass v < a) :
    actual a u v ≤ 2 → actual a u v = flat u v := by
  induction u generalizing a v with
  | nil => simp [actual, flat, measure]
  | cons p u ih =>
    cases v with
    | nil => simp [actual, flat, measure]
    | cons q v =>
      rcases p with ⟨x,y⟩
      rcases q with ⟨z,w⟩
      simp only [mass] at hu hv
      unfold actual
      rw [measure, ← apart_diag (a+1), measure]
      intro h
      have step := short_band (a+1) (x,y) (z,w) (by dsimp; omega) (by dsimp; omega) (by omega)
      simp only at step
      have tail := ih v (a+1) (by omega) (by omega) (by unfold actual; omega)
      unfold actual at tail
      rw [apart_diag (a+1+1), tail, step.resolve_right (by omega)]

/-- Each diagram occupies the first extra diagonal, omitting a single slot.
The two gaps have at least one intervening slot. -/
def separated (a : Nat) : Shape → Shape → Prop
  | (x,y)::u, (z,w)::v => x+y = a ∧ z+w = a ∧ mass u = 0 ∧ mass v = 0 ∧ 2 ≤ diff x z
  | _, _ => False

theorem exceptional (u v : Shape) (a : Nat)
    (hu : mass u ≤ a) (hv : mass v ≤ a) :
    separated a u v ↔ actual a u v ≤ 2 ∧ actual a u v ≠ flat u v := by
  cases u with
  | nil => simp [separated, actual, flat, measure]
  | cons p u =>
    cases v with
    | nil => simp [separated, actual, flat, measure]
    | cons q v =>
      rcases p with ⟨x,y⟩
      rcases q with ⟨z,w⟩
      simp only [mass] at hu hv
      simp only [separated, actual, flat, measure]
      constructor
      · rintro ⟨_, _, h, k, _⟩
        rw [zero_mass _ _ h k delta (by intro; simp [delta, apart, diff]),
          zero_mass _ _ h k (fun _ => apart) (by intro; simp [apart, diff])]
        simp only [delta, apart, diff] at *
        omega
      · rintro ⟨h,k⟩
        have tail := stable_layer u v (a+1) (by omega) (by omega) (by unfold actual; omega)
        unfold actual flat at tail
        rw [tail, apart_diag 1] at k
        unfold flat at k
        have step := short_band (a+1) (x,y) (z,w) (by dsimp; omega) (by dsimp; omega) (by omega)
        have big := step.resolve_left (by omega)
        simp only [apart, diff] at big ⊢
        omega

theorem separated_size (a : Nat) (u v : Shape) (h : separated a u v) :
    mass u = a ∧ mass v = a ∧ actual a u v = 2 ∧ flat u v > 2 := by
  cases u <;> cases v <;> simp only [separated] at h
  all_goals try contradiction
  rename_i p u q v
  rcases p with ⟨x,y⟩
  rcases q with ⟨z,w⟩
  obtain ⟨_,_,h,k,_⟩ := h
  simp only [actual, flat, measure, mass, h, k, Nat.add_zero]
  rw [zero_mass _ _ h k delta (by intro; simp [delta, apart, diff]),
    zero_mass _ _ h k (fun _ => apart) (by intro; simp [apart, diff])]
  simp only [delta, apart, diff] at *
  omega

abbrev Pair := Shape × Shape
def weight (P : Pair) := mass P.1 + mass P.2
def within (a b : Nat) (P Q : Pair) :=
  actual a P.1 Q.1 + actual b P.2 Q.2 = 2
def permanent (P Q : Pair) := flat P.1 Q.1 + flat P.2 Q.2 = 2

private theorem extra (u v : Shape) (a : Nat)
    (hu : mass u ≤ a) (hv : mass v ≤ a) (h : actual a u v ≤ 2) :
    actual a u v = flat u v ∨ separated a u v := by
  rw [exceptional u v a hu hv]
  omega

/-- Full classification of same-profile edges in the two-component graph. -/
theorem internal_edges (a b r : Nat) (P Q : Pair)
    (hp : weight P = r) (hq : weight Q = r) (ha : r ≤ a) (hb : r ≤ b) :
    within a b P Q ↔ permanent P Q ∨ separated a P.1 Q.1 ∨ separated b P.2 Q.2 := by
  unfold within permanent
  unfold weight at hp hq
  have le := flat_le (a+1) P.1 Q.1
  have le' := flat_le (b+1) P.2 Q.2
  change actual a P.1 Q.1 ≤ _ at le
  change actual b P.2 Q.2 ≤ _ at le'
  have left (h : actual a P.1 Q.1 ≤ 2) :=
    extra P.1 Q.1 a (by omega) (by omega) h
  have right (h : actual b P.2 Q.2 ≤ 2) :=
    extra P.2 Q.2 b (by omega) (by omega) h
  have empty (x : Nat) (u v : Shape) (hu : mass u = 0) (hv : mass v = 0) :
      actual x u v = 0 := zero_mass _ _ hu hv delta (by intro; simp [delta, apart, diff]) _
  by_cases l : separated a P.1 Q.1
  · have hl := separated_size _ _ _ l
    have := empty b P.2 Q.2 (by omega) (by omega)
    simp only [l, true_or, or_true, iff_true]; omega
  by_cases m : separated b P.2 Q.2
  · have hm := separated_size _ _ _ m
    have := empty a P.1 Q.1 (by omega) (by omega)
    simp only [m, or_true, iff_true]; omega
  grind only

theorem stable_internal (a b r : Nat) (P Q : Pair)
    (hp : weight P = r) (hq : weight Q = r) (ha : r < a) (hb : r < b) :
    within a b P Q ↔ permanent P Q := by
  rw [internal_edges a b r P Q hp hq (by omega) (by omega)]
  unfold weight at hp
  have noA : ¬ separated a P.1 Q.1 := fun h => by
    have := separated_size _ _ _ h
    omega
  have noB : ¬ separated b P.2 Q.2 := fun h => by
    have := separated_size _ _ _ h
    omega
  simp [noA, noB]

#print axioms internal_edges
#print axioms stable_internal
end Offset

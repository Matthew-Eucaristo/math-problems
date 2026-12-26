import Std

/-! Sharp bounds for gaps between losing heaps in the same residue class.
    The three positive subtractions are x < y < z. -/
namespace Subtraction

structure Game where
  x : Nat
  y : Nat
  z : Nat
  pos : 0 < x
  xy : x < y
  yz : y < z

namespace Game
variable (g : Game)

/-- Normal play with no pass. An option is legal only if the move fits. -/
def Losing (n : Nat) : Prop :=
  (g.x ≤ n → ¬ Losing (n - g.x)) ∧
  (g.y ≤ n → ¬ Losing (n - g.y)) ∧
  (g.z ≤ n → ¬ Losing (n - g.z))
termination_by n
decreasing_by all_goals have := g.pos; have := g.xy; have := g.yz; omega

def Hit (d n : Nat) := d ≤ n ∧ g.Losing (n - d)

private theorem win {n : Nat} (h : ¬ g.Losing n) :
    g.Hit g.x n ∨ g.Hit g.y n ∨ g.Hit g.z n := by
  apply Classical.byContradiction
  intro no
  rw [Losing] at h
  exact h ⟨fun a b => no (.inl ⟨a,b⟩), fun a b => no (.inr (.inl ⟨a,b⟩)),
    fun a b => no (.inr (.inr ⟨a,b⟩))⟩

private theorem misses {n : Nat} (h : g.Losing n) :
    ¬g.Hit g.x n ∧ ¬g.Hit g.y n ∧ ¬g.Hit g.z n := by
  rw [Losing] at h
  exact ⟨fun w => h.1 w.1 w.2, fun w => h.2.1 w.1 w.2, fun w => h.2.2 w.1 w.2⟩

private theorem against {n d : Nat} (h : g.Hit d n) : ¬ g.Hit d (n + g.x) := by
  intro h'
  have hd := h.1
  have h'' := h'.2
  rw [Losing] at h''
  have eq : n + g.x - d - g.x = n - d := by omega
  exact h''.1 (by omega) (eq.symm ▸ h.2)

/-- In every run of B consecutive sites in a residue class, some heap loses. -/
def Bound (B : Nat) := ∀ t, ∃ j, 0 < j ∧ j ≤ B ∧ g.Losing (t + j * g.x)

/-- Two successive losing positions within one residue class. -/
def Gap (t B : Nat) := g.Losing t ∧ g.Losing (t + B * g.x) ∧
    ∀ j, 0 < j → j < B → ¬ g.Losing (t + j * g.x)

private theorem attain {B t : Nat} (h : g.Bound B) (start : g.Losing t)
    (skip : ∀ j, 0 < j → j < B → ¬ g.Losing (t + j * g.x)) : g.Gap t B := by
  obtain ⟨j, hj, bj, l⟩ := h t
  have e : j = B := by
    apply Classical.byContradiction
    exact fun ne => skip j hj (by omega) l
  exact ⟨start, e ▸ l, skip⟩


private theorem nohit {n d : Nat} (h : ¬g.Losing n) : ¬g.Hit d (n + d) :=
  fun a => h (by simpa using a.2)

/-- If either larger move equals kx, two adjacent heaps near the end
    of a long winning run would both have to win by the other move. -/
theorem multiple {k : Nat} (mul : g.y = k * g.x ∨ g.z = k * g.x) :
    g.Bound (k + 2) := by
  intro t
  apply Classical.byContradiction
  intro no
  have run : ∀ j, 0 < j → j ≤ k + 2 → ¬ g.Losing (t + j * g.x) :=
    fun j hj bj h => no ⟨j, hj, bj, h⟩
  have hk : k > 0 := by
    have := g.xy
    have := g.yz
    by_cases h : k = 0
    · simp [h] at mul; omega
    · omega
  let a := t + k * g.x
  have l0 : ¬ g.Losing a := run k hk (by omega)
  have l1 : ¬ g.Losing (a + g.x) := by
    simpa [a, Nat.succ_mul, Nat.add_assoc] using run (k+1) (by omega) (by omega)
  have l2 : ¬ g.Losing (a + g.x + g.x) := by
    simpa [a, Nat.succ_mul, Nat.add_assoc] using run (k+2) (by omega) (by omega)
  have p1 := (g.win l1).resolve_left (g.nohit l0)
  have p2 := (g.win l2).resolve_left (g.nohit l1)
  have m1 : ¬ g.Hit (k * g.x) (a + g.x) := by
    rw [show a + g.x = t + 1 * g.x + k * g.x by dsimp [a]; omega]
    exact g.nohit (run 1 (by omega) (by omega))
  have m2 : ¬ g.Hit (k * g.x) (a + g.x + g.x) := by
    rw [show a + g.x + g.x = t + 2 * g.x + k * g.x by dsimp [a]; omega]
    exact g.nohit (run 2 (by omega) (by omega))
  rcases mul with e | e
  · rw [← e] at m1 m2
    exact g.against (p1.resolve_left m1) (p2.resolve_left m2)
  · rw [← e] at m1 m2
    exact g.against (p1.resolve_right m1) (p2.resolve_right m2)


/-- If the larger two moves differ by 2qx, no run of 2q+1 consecutive
    sites spaced by x can consist entirely of wins. -/
theorem even_separation {q : Nat} (sep : g.z = g.y + (2 * q) * g.x) :
    g.Bound (2 * q + 1) := by
  intro t
  apply Classical.byContradiction
  intro no
  have run : ∀ j, 0 < j → j ≤ 2*q + 1 → ¬ g.Losing (t + j * g.x) :=
    fun j hj bj h => no ⟨j, hj, bj, h⟩
  have hq : 0 < q := by
    have := g.yz
    by_cases h : q = 0
    · simp [h] at sep; omega
    · omega
  let p := fun j => t + j * g.x
  have step : ∀ j, p (j + 1) = p j + g.x := by
    intro j
    simp [p, Nat.succ_mul, Nat.add_assoc]
  have pair : ∀ j, 2 ≤ j → j ≤ 2*q+1 → g.Hit g.y (p j) ∨ g.Hit g.z (p j) := by
    intro j hj bj
    apply (g.win (run j (by omega) bj)).resolve_left
    change ¬g.Hit g.x (p j)
    rw [show p j = p (j-1) + g.x by rw [← step, Nat.sub_add_cancel (by omega)]]
    exact g.nohit (run (j-1) (by omega) (by omega))
  have two : ∀ r, 0 < r → r ≤ q →
      (g.Hit g.z (p (2*r)) ∧ g.Hit g.y (p (2*r+1))) ∨
      (g.Hit g.y (p (2*r)) ∧ g.Hit g.z (p (2*r+1))) := by
    intro r hr br
    have left := pair (2*r) (by omega) (by omega)
    have right := pair (2*r+1) (by omega) (by omega)
    rw [step] at right ⊢
    rcases left with h | h
    · exact Or.inr ⟨h, right.resolve_left (g.against h)⟩
    · exact Or.inl ⟨h, right.resolve_right (g.against h)⟩
  have propagate : ∀ r, 0 < r → r ≤ q →
      (g.Hit g.z (p (2*r)) → g.Hit g.z (p 2)) ∧
      (g.Hit g.y (p (2*r)) → g.Hit g.y (p 2)) := by
    intro r
    induction r with
    | zero => omega
    | succ r ih =>
      intro hr br
      by_cases h : r = 0
      · subst r; exact ⟨id,id⟩
      obtain ⟨iz, iy⟩ := ih (by omega) (by omega)
      rw [show 2 * (r+1) = 2*r+1+1 by omega, step]
      rcases two r (by omega) (by omega) with ⟨z, y⟩ | ⟨y, z⟩
      · exact ⟨fun _ => iz z, fun hy => False.elim (g.against y hy)⟩
      · exact ⟨fun hz => False.elim (g.against z hz), fun _ => iy y⟩
  have shift : ∀ n, g.Hit g.z (n + (2*q)*g.x) → g.Hit g.y n := by
    intro n hz
    have := hz.1
    refine ⟨by omega, ?_⟩
    rw [show n - g.y = n + (2*q)*g.x - g.z by omega]
    exact hz.2
  obtain ⟨iz, iy⟩ := propagate q hq (by omega)
  rcases two q hq (by omega) with ⟨z, _⟩ | ⟨y, z⟩
  · have hy := shift t z
    have nz := iz z
    rw [show p 2 = t + g.x + g.x by dsimp [p]; omega] at nz
    have wx : ¬ g.Losing (t+g.x) := by simpa using run 1 (by omega) (by omega)
    rcases g.win wx with hx | h' | h'
    · have l : g.Losing t := by simpa using hx.2
      exact (g.misses l).2.1 hy
    · exact g.against hy h'
    · exact g.against h' nz
  · have hy := iy y
    rw [show p 2 = t + g.x + g.x by dsimp [p]; omega] at hy
    rw [show p (2*q+1) = t + g.x + (2*q)*g.x by rw [step]; dsimp [p]; omega] at z
    exact g.against (shift (t + g.x) z) hy


/-- Before y is legal, the multiples of x alternate, starting with a loss. -/
private theorem early {k : Nat} (hy : g.y = k * g.x) (i : Nat) (hi : i < k) :
    g.Losing (i * g.x) ↔ i % 2 = 0 := by
  have px := g.pos
  have xy := g.xy
  have yz := g.yz
  induction i with
  | zero =>
    rw [Nat.zero_mul, Losing]
    simp [show ¬g.x ≤ 0 by omega, show ¬g.y ≤ 0 by omega, show ¬g.z ≤ 0 by omega]
  | succ i ih =>
    have hlt : (i+1) * g.x < g.y := by
      rw [hy]
      exact Nat.mul_lt_mul_of_pos_right hi px
    rw [Nat.succ_mul] at hlt ⊢
    rw [Losing]
    have prev := ih (by omega)
    have a : g.x ≤ i * g.x + g.x := by omega
    have b : ¬g.y ≤ i * g.x + g.x := by omega
    have c : ¬g.z ≤ i * g.x + g.x := by omega
    simp [a, b, c, prev]
    omega

/-- With moves x,kx,(k+1)x the bound k+2 is reached immediately
    after the last even multiple of x below kx. -/
theorem multiple_sharp {k : Nat} (hy : g.y = k * g.x)
    (hz : g.z = (k + 1) * g.x) :
    g.Gap ((2 * ((k - 1) / 2)) * g.x) (k + 2) := by
  have hk : k ≥ 2 := by
    have := g.xy
    by_cases h : k = 0 ∨ k = 1
    · rcases h with e | e <;> simp [e] at hy <;> omega
    · omega
  let a := 2 * ((k - 1) / 2)
  have ha : a < k ∧ a % 2 = 0 ∧ k ≤ a + 2 := by dsimp [a]; omega
  apply g.attain (g.multiple (Or.inl hy)) ((g.early hy a ha.1).mpr ha.2.1)
  intro j hj bj lose
  have miss := g.misses lose
  rw [← Nat.add_mul] at miss
  by_cases h : a+j < k
  · rw [← Nat.add_mul] at lose
    have := (g.early hy (a+j) h).mp lose
    omega
  by_cases par : (a+j-k) % 2 = 0
  · let i := a+j-k
    have hi : i < k := by dsimp [i]; omega
    have eq : (a+j)*g.x = i*g.x + g.y := by
      rw [hy, ← Nat.add_mul, show i+k = a+j by dsimp [i]; omega]
    apply miss.2.1
    rw [eq]
    exact ⟨by omega, by simpa using (g.early hy i hi).mpr par⟩
  · let i := a+j-(k+1)
    have hi : i < k := by dsimp [i]; omega
    have eq : (a+j)*g.x = i*g.x + g.z := by
      rw [hz, ← Nat.add_mul, show i+(k+1) = a+j by dsimp [i]; omega]
    apply miss.2.2
    rw [eq]
    exact ⟨by omega, by simpa using (g.early hy i hi).mpr (by dsimp [i]; omega)⟩


/-- For x,kx,2kx with k even, the second block reverses the parity rule. -/
private theorem odd_second {k : Nat} (hk : k % 2 = 0) (hy : g.y = k * g.x)
    (hz : g.z = (k+k)*g.x) (i : Nat) (lo : k ≤ i) (hi : i < k+k)
    (odd : i % 2 = 1) : g.Losing (i * g.x) := by
  rw [Losing]
  refine ⟨?_, ?_, ?_⟩
  · intro _ prev
    apply (g.misses prev).2.1
    have eq : i * g.x - g.x = (i - 1 - k) * g.x + g.y := by
      rw [hy, ← Nat.add_mul, show i - 1 - k + k = i - 1 by omega, Nat.sub_mul, Nat.one_mul]
    rw [eq]
    exact ⟨by omega, by simpa using (g.early hy (i-1-k) (by omega)).mpr (by omega)⟩
  · intro _ prev
    rw [hy, ← Nat.sub_mul] at prev
    have := (g.early hy (i-k) (by omega)).mp prev
    omega
  · intro allow
    rw [hz] at allow
    exact False.elim (Nat.not_le_of_lt (Nat.mul_lt_mul_of_pos_right hi g.pos) allow)

/-- With x,2qx,4qx the even-separation bound 2q+1 is attained. -/
theorem even_separation_sharp {q : Nat} (hy : g.y = (2*q)*g.x)
    (hz : g.z = (2*q+2*q)*g.x) : g.Gap ((2*q+2*q-1)*g.x) (2*q+1) := by
  let k := 2*q
  have hk : 0 < k ∧ k % 2 = 0 := by
    have := g.xy
    by_cases h : q = 0
    · simp [h] at hy; omega
    · dsimp [k]; omega
  change g.y = k*g.x at hy
  change g.z = (k+k)*g.x at hz
  have sep : g.z = g.y + (2*q)*g.x := by rw [hz, Nat.add_mul, hy]
  have start := g.odd_second hk.2 hy hz (k+k-1) (by omega) (by omega) (by omega)
  apply g.attain (g.even_separation sep) start
  intro j hj bj lose
  change j < k+1 at bj
  change g.Losing ((k+k-1)*g.x + j*g.x) at lose
  rw [← Nat.add_mul] at lose
  by_cases even : (j-1) % 2 = 0
  · apply (g.misses lose).2.2
    rw [show k+k-1+j = j-1+(k+k) by omega, Nat.add_mul, ← hz]
    exact ⟨by omega, by simpa using (g.early hy (j-1) (by omega)).mpr even⟩
  · apply (g.misses lose).2.1
    rw [show k+k-1+j = k+(j-1)+k by omega, Nat.add_mul, ← hy]
    exact ⟨by omega, by simpa using (g.odd_second hk.2 hy hz (k+(j-1))
      (by omega) (by omega) (by omega))⟩

end Game
end Subtraction

#print axioms Subtraction.Game.multiple
#print axioms Subtraction.Game.multiple_sharp
#print axioms Subtraction.Game.even_separation
#print axioms Subtraction.Game.even_separation_sharp

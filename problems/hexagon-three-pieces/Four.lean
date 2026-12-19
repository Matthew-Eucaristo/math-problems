import Std

namespace Four

def delta (n x : Nat) := (2*x*x - 5*n*n) + (5*n*n - 2*x*x)

theorem no_unit (n x : Nat) : delta n x ≠ 1 := by
  have sq (a : Nat) : a*a%5 = 0 ∨ a*a%5 = 1 ∨ a*a%5 = 4 := by
    rw [Nat.mul_mod]
    have h := Nat.mod_lt a (by decide : 0 < 5)
    have : a%5 = 0 ∨ a%5 = 1 ∨ a%5 = 2 ∨ a%5 = 3 ∨ a%5 = 4 := by omega
    rcases this with h|h|h|h|h <;> rw [h] <;> decide
  have := sq x
  unfold delta
  rw [Nat.mul_assoc, Nat.mul_assoc 5]
  omega

def NearChord (n d : Nat) :=
  n ≤ 2*d ∨ ∃ x, n < x ∧ x < 2*n ∧ 2*delta n x ≤ 3*d

theorem four_bound (n d e : Nat) (h : NearChord n d)
    (he : ∀ x, n < x → x < 2*n → e ≤ delta n x) :
    min ((n+1)/2) ((2*e+2)/3) ≤ d := by
  rcases h with h | ⟨x,p,q,r⟩
  · omega
  · have := he x p q
    omega

theorem no_one (n : Nat) (hn : 3 ≤ n) (odd : n%2 = 1) : ¬NearChord n 1 := by
  rintro (h | ⟨x,_,_,h⟩)
  · omega
  · have e := no_unit n x
    have h' : n*n%2 = 1 := by rw [Nat.mul_mod,odd]
    unfold delta at *
    rw [Nat.mul_assoc, Nat.mul_assoc 5] at h
    rw [Nat.mul_assoc, Nat.mul_assoc 5] at e
    omega

#print axioms four_bound
#print axioms no_one
end Four

namespace Four

theorem even_area (n a b c d : Nat) (even : n%2 = 0)
    (area : a+b+c+d = 6*n*n) (ab : a ≤ b) (bc : b ≤ c) (cd : c ≤ d) :
    d-a ≠ 1 := by
  have prod : n*n%2 = 0 := by rw [Nat.mul_mod, even]
  rw [Nat.mul_assoc] at area
  omega

theorem exclude_one (n a b c d : Nat) (hn : 2 ≤ n)
    (area : a+b+c+d = 6*n*n) (ab : a ≤ b) (bc : b ≤ c) (cd : c ≤ d)
    (geometry : n%2 = 1 → NearChord n (d-a)) : d-a ≠ 1 := by
  by_cases h : n%2 = 0
  · exact even_area _ _ _ _ _ h area ab bc cd
  intro eq
  have odd : n%2 = 1 := by omega
  have p := geometry odd
  rw [eq] at p
  exact no_one _ (by omega) odd p

#print axioms even_area
#print axioms exclude_one
end Four

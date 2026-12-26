import Std

namespace WildfireLayers

-- H = ceil(1/(2 rho)), A = ceil(H/3), K = ceil(2/(3 rho)).
theorem rounding (H A K C : Nat) (h : H ≥ 1) (a : H ≤ 3*A)
    (b : 3*A < H+3) (k : 4*H < 3*K+4) (u : C ≥ 1) (v : H+C ≥ K) :
    2*A ≤ H+1 ∧ (H ≥ 2 → 2*A < H+1) ∧ A ≤ C+1 ∧
    (2*A = H+1 → A ≤ C) := by omega

-- Sum with a singleton last layer. E is the number of extra vertices.
theorem singleton (P E B A C : Nat) (h : 2*A ≤ B) (c : 1 ≤ C) :
    P*B + 2*E*A + 1 ≤ (P+E)*B + C := by
  have q := Nat.mul_le_mul_left E h
  grind

theorem doubleEnd (P B K C : Nat) (c : K ≤ B+C) :
    P*B + K ≤ (P+1)*B + C := by grind

-- Last layer has at least two vertices and E >= 2.
theorem many (L E B A C : Nat) (e : 2 ≤ E) (h : 2*A ≤ B)
    (g : A ≤ C+1) (eq : 2*A = B → A ≤ C) :
    L*B + (2*E-1)*A ≤ (L+E-1)*B + C := by
  have h' : 2*A + A ≤ B + C := by omega
  have q := Nat.mul_le_mul_left (E-2) h
  have h1 : E-2+2 = E := by omega
  have h2 : 2*E-1 = 2*(E-2)+3 := by omega
  have h3 : L+E-1 = L+(E-2)+1 := by omega
  rw [h2,h3]
  grind

#print axioms rounding
#print axioms singleton
#print axioms doubleEnd
#print axioms many

end WildfireLayers

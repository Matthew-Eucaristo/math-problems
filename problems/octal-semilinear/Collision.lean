import Std

namespace OctalCollision

theorem cancel (a b c x y z t : Nat)
    (u : a ^^^ b ^^^ c = x ^^^ y ^^^ z)
    (v : x ^^^ b ^^^ c = t ^^^ y ^^^ z) : a = t := by
  have h : (a ^^^ b ^^^ c) ^^^ (x ^^^ b ^^^ c) = (x ^^^ y ^^^ z) ^^^ (t ^^^ y ^^^ z) := by rw [u,v]
  have l : (a ^^^ b ^^^ c) ^^^ (x ^^^ b ^^^ c) = (a ^^^ x) ^^^ (b ^^^ b) ^^^ (c ^^^ c) := by
    ac_rfl
  have r : (x ^^^ y ^^^ z) ^^^ (t ^^^ y ^^^ z) = (t ^^^ x) ^^^ (y ^^^ y) ^^^ (z ^^^ z) := by
    ac_rfl
  change (a ^^^ b ^^^ c) ^^^ (x ^^^ b ^^^ c) = (x ^^^ y ^^^ z) ^^^ (t ^^^ y ^^^ z) at h
  rw [l,r] at h
  simp at h
  have g := congrArg (fun n => n ^^^ x) h
  simpa [Nat.xor_assoc] using g

theorem collision (f : Nat → Nat) (inj : ∀ s t, f s = f t → s = t)
    (a e d b c y z : Nat) (different : a ≠ d)
    (u : f a ^^^ b ^^^ c = f e ^^^ y ^^^ z)
    (v : f e ^^^ b ^^^ c = f d ^^^ y ^^^ z) : False :=
  different (inj a d (cancel _ _ _ _ _ _ _ u v))

theorem room (z y : Int) :
    ∃ q : Int, 0 ≤ q ∧ 0 ≤ q+z ∧ 0 ≤ q+y ∧ 0 ≤ q+y+z := by
  exact ⟨max 0 (-z) + max 0 (-y), by omega⟩

#print axioms cancel
#print axioms collision
#print axioms room
end OctalCollision

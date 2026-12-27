import Std

namespace Seven
-- At each horizontal coordinate q the seven cells run from row 0 to 6.
inductive Plan where
  | cell (index : Nat)
  | move (source dest : Plan)
open Plan

structure Pile where
  root : Nat
  mass : Nat
  cells : Nat

def edge (a b : Nat) : Bool :=
  b == a + 7 || (b == a + 1 && a / 7 == b / 7 && a % 2 == 1)

def play : Plan → Option Pile
  | .cell n => some ⟨n, 1, 1 <<< n⟩
  | .move s t => do
    let x ← play s
    let y ← play t
    if (edge x.root y.root || edge y.root x.root) &&
        x.mass ≤ y.mass && x.cells &&& y.cells == 0 then
      some ⟨y.root, x.mass + y.mass, x.cells ||| y.cells⟩
    else none

def combine : List Plan → Option Nat
  | [] => some 0
  | p :: ps => do
    let x ← play p
    let y ← combine ps
    if x.cells &&& y == 0 then some (x.cells ||| y) else none

def seam : Nat := 2^4 + 2^5 + 2^6 + 2^11 + 2^12 + 2^13 + 2^19

def valid (m k : Nat) (plans : List Plan) : Bool :=
  m ≥ 2 && plans.length == k &&
  combine plans == some (((1 <<< (14*m)) - 1 - seam) ||| (seam <<< (14*m)))

set_option maxRecDepth 8000
set_option maxHeartbeats 4000000
def block2 : List Plan := [
  (move (move (move (cell 21) (cell 14)) (move (cell 0) (cell 7))) (move (move (cell 22) (cell 15)) (move (cell 1) (cell 8)))),
  (move (move (move (cell 23) (cell 16)) (move (cell 2) (cell 9))) (move (move (cell 24) (cell 17)) (move (cell 3) (cell 10)))),
  (move (move (cell 18) (cell 25)) (move (cell 39) (cell 32))),
  (move (move (move (cell 47) (cell 40)) (move (cell 26) (cell 33))) (move (move (cell 20) (cell 27)) (move (cell 41) (cell 34))))]

theorem check2 : valid 2 4 block2 = true := by decide +kernel

def block3 : List Plan := [
  (move (cell 14) (move (move (cell 1) (cell 8)) (move (cell 0) (cell 7)))),
  (move (move (move (cell 23) (cell 16)) (move (cell 2) (cell 9))) (move (move (cell 18) (cell 17)) (move (cell 3) (cell 10)))),
  (move (move (move (cell 28) (cell 21)) (move (cell 15) (cell 22))) (move (move (cell 35) (cell 36)) (move (cell 30) (cell 29)))),
  (move (cell 41) (move (move (cell 20) (cell 27)) (move (cell 33) (cell 34)))),
  (move (move (move (cell 37) (cell 38)) (move (cell 24) (cell 31))) (move (move (cell 26) (cell 25)) (move (cell 39) (cell 32)))),
  (move (move (move (cell 55) (cell 48)) (move (cell 40) (cell 47))) (move (move (cell 46) (cell 53)) (move (cell 61) (cell 54))))]

theorem check3 : valid 3 6 block3 = true := by decide +kernel

def block7 : List Plan := [
  (move (move (move (cell 21) (cell 14)) (move (cell 0) (cell 7))) (move (move (cell 22) (cell 15)) (move (cell 1) (cell 8)))),
  (move (move (move (cell 23) (cell 16)) (move (cell 2) (cell 9))) (move (move (cell 18) (cell 17)) (move (cell 3) (cell 10)))),
  (move (move (move (cell 25) (cell 26)) (move (cell 40) (cell 33))) (move (move (cell 20) (cell 27)) (move (cell 41) (cell 34)))),
  (move (move (move (cell 39) (cell 32)) (move (cell 24) (cell 31))) (move (move (cell 30) (cell 37)) (move (cell 45) (cell 38)))),
  (move (move (move (cell 49) (cell 42)) (move (cell 28) (cell 35))) (move (move (cell 44) (cell 43)) (move (cell 29) (cell 36)))),
  (move (move (move (cell 51) (cell 52)) (move (cell 66) (cell 59))) (move (move (cell 46) (cell 53)) (move (cell 67) (cell 60)))),
  (move (move (move (cell 47) (cell 54)) (move (cell 68) (cell 61))) (move (move (cell 48) (cell 55)) (move (cell 69) (cell 62)))),
  (move (move (move (cell 65) (cell 58)) (move (cell 50) (cell 57))) (move (move (cell 56) (cell 63)) (move (cell 71) (cell 64)))),
  (move (move (cell 91) (cell 84)) (move (cell 78) (move (cell 70) (cell 77)))),
  (move (move (move (cell 73) (cell 80)) (move (cell 72) (cell 79))) (move (move (cell 92) (cell 85)) (move (cell 93) (cell 86)))),
  (move (move (move (cell 75) (cell 82)) (move (cell 74) (cell 81))) (move (move (cell 94) (cell 87)) (move (cell 95) (cell 88)))),
  (move (cell 97) (move (move (cell 76) (cell 83)) (move (cell 89) (cell 90)))),
  (move (move (move (cell 111) (cell 104)) (move (cell 96) (cell 103))) (move (move (cell 102) (cell 109)) (move (cell 117) (cell 110))))]

theorem check7 : valid 7 13 block7 = true := by decide +kernel

def block8 : List Plan := [
  (move (move (move (cell 21) (cell 14)) (move (cell 0) (cell 7))) (move (move (cell 22) (cell 15)) (move (cell 1) (cell 8)))),
  (move (move (move (cell 23) (cell 16)) (move (cell 2) (cell 9))) (move (move (cell 18) (cell 17)) (move (cell 3) (cell 10)))),
  (move (move (move (cell 25) (cell 26)) (move (cell 40) (cell 33))) (move (move (cell 20) (cell 27)) (move (cell 41) (cell 34)))),
  (move (move (move (cell 39) (cell 32)) (move (cell 24) (cell 31))) (move (move (cell 30) (cell 37)) (move (cell 45) (cell 38)))),
  (move (move (move (cell 49) (cell 42)) (move (cell 28) (cell 35))) (move (move (cell 44) (cell 43)) (move (cell 29) (cell 36)))),
  (move (move (move (cell 51) (cell 52)) (move (cell 66) (cell 59))) (move (move (cell 46) (cell 53)) (move (cell 67) (cell 60)))),
  (move (move (move (cell 47) (cell 54)) (move (cell 68) (cell 61))) (move (move (cell 48) (cell 55)) (move (cell 69) (cell 62)))),
  (move (move (move (cell 65) (cell 58)) (move (cell 50) (cell 57))) (move (move (cell 56) (cell 63)) (move (cell 71) (cell 64)))),
  (move (cell 84) (move (cell 78) (move (cell 70) (cell 77)))),
  (move (move (move (cell 93) (cell 86)) (move (cell 72) (cell 79))) (move (move (cell 74) (cell 73)) (move (cell 87) (cell 80)))),
  (move (move (move (cell 76) (cell 75)) (move (cell 81) (cell 82))) (move (move (cell 83) (cell 90)) (move (cell 96) (cell 89)))),
  (move (move (move (cell 98) (cell 91)) (move (cell 85) (cell 92))) (move (move (cell 105) (cell 106)) (move (cell 100) (cell 99)))),
  (move (move (move (cell 107) (cell 108)) (move (cell 94) (cell 101))) (move (move (cell 88) (cell 95)) (move (cell 109) (cell 102)))),
  (move (cell 111) (move (cell 103) (move (cell 97) (cell 104)))),
  (move (move (move (cell 125) (cell 118)) (move (cell 110) (cell 117))) (move (move (cell 116) (cell 123)) (move (cell 131) (cell 124))))]

theorem check8 : valid 8 15 block8 = true := by decide +kernel

-- A word of certified blocks, with additive lengths and costs.
inductive Built : Nat → Nat → Prop where
  | block {m k : Nat} {ps : List Plan} (h : valid m k ps = true) : Built m k
  | join {a b c d : Nat} (x : Built a b) (y : Built c d) : Built (a+c) (b+d)

theorem allSizes (m : Nat) (hm : m ≥ 2) : Built m ((13*m + 6) / 7) := by
  have b₂ := Built.block check2
  have b₃ := Built.block check3
  have b₇ := Built.block check7
  have b₈ := Built.block check8
  induction m using Nat.strongRecOn with
  | ind m ih =>
    by_cases large : 9 ≤ m
    · have r := (ih (m-7) (by omega) (by omega)).join b₇
      rw [show m - 7 + 7 = m by omega,
          show (13*(m-7)+6)/7 + 13 = (13*m+6)/7 by omega] at r
      exact r
    have cases : m = 2 ∨ m = 3 ∨ m = 4 ∨ m = 5 ∨ m = 6 ∨ m = 7 ∨ m = 8 := by omega
    rcases cases with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact b₂
    · exact b₃
    · exact b₂.join b₂
    · exact b₂.join b₃
    · exact b₃.join b₃
    · exact b₇
    · exact b₈

-- Given the potential inequalities along a walk of whole columns.
inductive Walk : Int → Int → Nat → Nat → Prop where
  | nil (p : Int) : Walk p p 0 0
  | step {p q r : Int} {m k j : Nat} (prev : Walk p q m k)
      (cost : r - q ≤ 7 * (j : Int) - 13) : Walk p r (m+1) (k+j)

theorem telescope {p q : Int} {m k : Nat} (w : Walk p q m k) :
    q - p ≤ 7 * (k : Int) - 13 * (m : Int) := by
  induction w with
  | nil => omega
  | step _ _ ih => omega

theorem closed {p : Int} {m k : Nat} (w : Walk p p m k) :
    (13*m + 6) / 7 ≤ k := by
  have := telescope w
  omega

#print axioms check2
#print axioms check3
#print axioms check7
#print axioms check8
#print axioms allSizes
#print axioms telescope
#print axioms closed

end Seven

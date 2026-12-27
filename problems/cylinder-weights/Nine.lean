import Std

namespace Nine
-- At each horizontal coordinate q the nine cells run from row 0 to 8.
inductive Plan where
  | cell (index : Nat)
  | move (source dest : Plan)
open Plan

structure Pile where
  root : Nat
  mass : Nat
  cells : Nat

def edge (a b : Nat) : Bool :=
  b == a + 9 || (b == a + 1 && a / 9 == b / 9 && a % 2 == 1)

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

def seam : Nat := 3  -- indices 0 and 1

def valid (m k : Nat) (plans : List Plan) : Bool :=
  m ≥ 2 && plans.length == k &&
  combine plans == some (((1 <<< (18*m)) - 1 - seam) ||| (seam <<< (18*m)))

set_option maxRecDepth 8000
set_option maxHeartbeats 4000000
def block2 : List Plan := [
  (move (move (cell 29) (cell 20)) (move (move (cell 3) (cell 12)) (move (cell 2) (cell 11)))),
  (move (move (move (cell 5) (cell 14)) (move (cell 4) (cell 13))) (move (move (cell 30) (cell 21)) (move (cell 31) (cell 22)))),
  (move (move (move (cell 7) (cell 16)) (move (cell 6) (cell 15))) (move (move (cell 32) (cell 23)) (move (cell 33) (cell 24)))),
  (move (move (cell 34) (cell 25)) (move (move (cell 8) (cell 17)) (move (cell 35) (cell 26)))),
  (move (move (move (cell 9) (cell 18)) (move (cell 36) (cell 27))) (move (move (cell 10) (cell 19)) (move (cell 37) (cell 28))))]

theorem check2 : valid 2 5 block2 = true := by decide +kernel

def block3 : List Plan := [
  (move (move (move (cell 3) (cell 12)) (move (cell 2) (cell 11))) (move (move (cell 10) (cell 19)) (move (cell 29) (cell 20)))),
  (move (move (move (cell 21) (cell 22)) (move (cell 4) (cell 13))) (move (move (cell 6) (cell 5)) (move (cell 23) (cell 14)))),
  (move (move (move (cell 8) (cell 7)) (move (cell 15) (cell 16))) (move (move (cell 17) (cell 26)) (move (cell 34) (cell 25)))),
  (move (cell 36) (move (move (cell 9) (cell 18)) (move (cell 28) (cell 27)))),
  (move (move (cell 32) (cell 41)) (move (move (cell 24) (cell 33)) (move (cell 51) (cell 42)))),
  (move (move (move (cell 47) (cell 48)) (move (cell 30) (cell 39))) (move (move (cell 50) (cell 49)) (move (cell 31) (cell 40)))),
  (move (cell 53) (move (move (cell 52) (cell 43)) (move (cell 35) (cell 44)))),
  (move (move (cell 54) (cell 45)) (move (move (cell 38) (cell 37)) (move (cell 55) (cell 46))))]

theorem check3 : valid 3 8 block3 = true := by decide +kernel

def block5 : List Plan := [
  (move (move (move (cell 3) (cell 12)) (move (cell 2) (cell 11))) (move (move (cell 10) (cell 19)) (move (cell 29) (cell 20)))),
  (move (move (move (cell 21) (cell 22)) (move (cell 4) (cell 13))) (move (move (cell 6) (cell 5)) (move (cell 23) (cell 14)))),
  (move (move (move (cell 8) (cell 7)) (move (cell 15) (cell 16))) (move (move (cell 17) (cell 26)) (move (cell 34) (cell 25)))),
  (move (cell 36) (move (move (cell 9) (cell 18)) (move (cell 28) (cell 27)))),
  (move (move (move (cell 31) (cell 32)) (move (cell 50) (cell 41))) (move (move (cell 24) (cell 33)) (move (cell 51) (cell 42)))),
  (move (move (move (cell 49) (cell 40)) (move (cell 30) (cell 39))) (move (move (cell 38) (cell 47)) (move (cell 57) (cell 48)))),
  (move (cell 53) (move (move (cell 52) (cell 43)) (move (cell 35) (cell 44)))),
  (move (move (move (cell 54) (cell 45)) (move (cell 37) (cell 46))) (move (move (cell 65) (cell 56)) (move (cell 64) (cell 55)))),
  (move (move (move (cell 83) (cell 84)) (move (cell 66) (cell 75))) (move (move (cell 58) (cell 67)) (move (cell 85) (cell 76)))),
  (move (move (move (cell 59) (cell 68)) (move (cell 86) (cell 77))) (move (move (cell 60) (cell 69)) (move (cell 87) (cell 78)))),
  (move (move (move (cell 61) (cell 70)) (move (cell 88) (cell 79))) (move (move (cell 62) (cell 71)) (move (cell 89) (cell 80)))),
  (move (move (move (cell 63) (cell 72)) (move (cell 90) (cell 81))) (move (move (cell 74) (cell 73)) (move (cell 91) (cell 82))))]

theorem check5 : valid 5 12 block5 = true := by decide +kernel

def block8 : List Plan := [
  (move (move (move (cell 29) (cell 20)) (move (cell 2) (cell 11))) (move (move (cell 30) (cell 21)) (move (cell 3) (cell 12)))),
  (move (move (move (cell 31) (cell 22)) (move (cell 4) (cell 13))) (move (move (cell 6) (cell 5)) (move (cell 23) (cell 14)))),
  (move (move (move (cell 8) (cell 7)) (move (cell 15) (cell 16))) (move (move (cell 17) (cell 26)) (move (cell 34) (cell 25)))),
  (move (move (move (cell 9) (cell 18)) (move (cell 36) (cell 27))) (move (move (cell 10) (cell 19)) (move (cell 37) (cell 28)))),
  (move (move (move (cell 49) (cell 50)) (move (cell 32) (cell 41))) (move (move (cell 24) (cell 33)) (move (cell 51) (cell 42)))),
  (move (cell 53) (move (cell 43) (move (cell 35) (cell 44)))),
  (move (move (move (cell 65) (cell 56)) (move (cell 38) (cell 47))) (move (move (cell 40) (cell 39)) (move (cell 57) (cell 48)))),
  (move (move (move (cell 45) (cell 54)) (move (cell 72) (cell 63))) (move (move (cell 46) (cell 55)) (move (cell 73) (cell 64)))),
  (move (move (move (cell 71) (cell 62)) (move (cell 52) (cell 61))) (move (move (cell 60) (cell 69)) (move (cell 79) (cell 70)))),
  (move (move (move (cell 58) (cell 67)) (move (cell 59) (cell 68))) (move (move (cell 87) (cell 78)) (move (cell 86) (cell 77)))),
  (move (move (move (cell 85) (cell 76)) (move (cell 66) (cell 75))) (move (move (cell 74) (cell 83)) (move (cell 93) (cell 84)))),
  (move (move (move (cell 105) (cell 106)) (move (cell 88) (cell 97))) (move (move (cell 80) (cell 89)) (move (cell 107) (cell 98)))),
  (move (move (move (cell 81) (cell 90)) (move (cell 108) (cell 99))) (move (move (cell 82) (cell 91)) (move (cell 109) (cell 100)))),
  (move (cell 110) (move (cell 102) (move (cell 92) (cell 101)))),
  (move (move (move (cell 121) (cell 112)) (move (cell 94) (cell 103))) (move (move (cell 96) (cell 95)) (move (cell 113) (cell 104)))),
  (move (move (move (cell 128) (cell 119)) (move (cell 111) (cell 120))) (move (move (cell 137) (cell 138)) (move (cell 130) (cell 129)))),
  (move (move (move (cell 139) (cell 140)) (move (cell 122) (cell 131))) (move (move (cell 114) (cell 123)) (move (cell 141) (cell 132)))),
  (move (move (move (cell 115) (cell 124)) (move (cell 142) (cell 133))) (move (move (cell 116) (cell 125)) (move (cell 143) (cell 134)))),
  (move (move (move (cell 117) (cell 126)) (move (cell 144) (cell 135))) (move (move (cell 118) (cell 127)) (move (cell 145) (cell 136))))]

theorem check8 : valid 8 19 block8 = true := by decide +kernel

def block9 : List Plan := [
  (move (move (move (cell 3) (cell 12)) (move (cell 2) (cell 11))) (move (move (cell 10) (cell 19)) (move (cell 29) (cell 20)))),
  (move (move (move (cell 5) (cell 14)) (move (cell 4) (cell 13))) (move (move (cell 30) (cell 21)) (move (cell 31) (cell 22)))),
  (move (move (move (cell 7) (cell 16)) (move (cell 6) (cell 15))) (move (move (cell 32) (cell 23)) (move (cell 33) (cell 24)))),
  (move (cell 35) (move (move (cell 8) (cell 17)) (move (cell 25) (cell 26)))),
  (move (cell 36) (move (move (cell 9) (cell 18)) (move (cell 28) (cell 27)))),
  (move (move (move (cell 53) (cell 44)) (move (cell 34) (cell 43))) (move (move (cell 42) (cell 51)) (move (cell 61) (cell 52)))),
  (move (move (move (cell 54) (cell 45)) (move (cell 37) (cell 46))) (move (move (cell 65) (cell 56)) (move (cell 64) (cell 55)))),
  (move (move (move (cell 38) (cell 47)) (move (cell 39) (cell 48))) (move (move (cell 67) (cell 58)) (move (cell 66) (cell 57)))),
  (move (move (move (cell 40) (cell 49)) (move (cell 41) (cell 50))) (move (move (cell 69) (cell 60)) (move (cell 68) (cell 59)))),
  (move (move (move (cell 87) (cell 88)) (move (cell 70) (cell 79))) (move (move (cell 62) (cell 71)) (move (cell 89) (cell 80)))),
  (move (move (move (cell 63) (cell 72)) (move (cell 90) (cell 81))) (move (move (cell 100) (cell 91)) (move (cell 73) (cell 82)))),
  (move (move (move (cell 101) (cell 92)) (move (cell 74) (cell 83))) (move (move (cell 102) (cell 93)) (move (cell 75) (cell 84)))),
  (move (move (move (cell 103) (cell 94)) (move (cell 76) (cell 85))) (move (move (cell 78) (cell 77)) (move (cell 95) (cell 86)))),
  (move (move (move (cell 121) (cell 122)) (move (cell 104) (cell 113))) (move (move (cell 96) (cell 105)) (move (cell 123) (cell 114)))),
  (move (move (move (cell 97) (cell 106)) (move (cell 124) (cell 115))) (move (move (cell 98) (cell 107)) (move (cell 125) (cell 116)))),
  (move (move (move (cell 99) (cell 108)) (move (cell 126) (cell 117))) (move (move (cell 136) (cell 127)) (move (cell 109) (cell 118)))),
  (move (move (move (cell 137) (cell 128)) (move (cell 110) (cell 119))) (move (move (cell 112) (cell 111)) (move (cell 129) (cell 120)))),
  (move (move (move (cell 155) (cell 156)) (move (cell 138) (cell 147))) (move (move (cell 130) (cell 139)) (move (cell 157) (cell 148)))),
  (move (move (move (cell 131) (cell 140)) (move (cell 158) (cell 149))) (move (move (cell 132) (cell 141)) (move (cell 159) (cell 150)))),
  (move (move (move (cell 133) (cell 142)) (move (cell 160) (cell 151))) (move (move (cell 134) (cell 143)) (move (cell 161) (cell 152)))),
  (move (move (move (cell 135) (cell 144)) (move (cell 162) (cell 153))) (move (move (cell 146) (cell 145)) (move (cell 163) (cell 154))))]

theorem check9 : valid 9 21 block9 = true := by decide +kernel

def block12 : List Plan := [
  (move (move (move (cell 29) (cell 20)) (move (cell 2) (cell 11))) (move (move (cell 30) (cell 21)) (move (cell 3) (cell 12)))),
  (move (move (move (cell 31) (cell 22)) (move (cell 4) (cell 13))) (move (move (cell 6) (cell 5)) (move (cell 23) (cell 14)))),
  (move (move (move (cell 8) (cell 7)) (move (cell 15) (cell 16))) (move (move (cell 17) (cell 26)) (move (cell 34) (cell 25)))),
  (move (move (move (cell 9) (cell 18)) (move (cell 36) (cell 27))) (move (move (cell 10) (cell 19)) (move (cell 37) (cell 28)))),
  (move (move (move (cell 49) (cell 50)) (move (cell 32) (cell 41))) (move (move (cell 24) (cell 33)) (move (cell 51) (cell 42)))),
  (move (cell 53) (move (cell 43) (move (cell 35) (cell 44)))),
  (move (move (move (cell 65) (cell 56)) (move (cell 38) (cell 47))) (move (move (cell 40) (cell 39)) (move (cell 57) (cell 48)))),
  (move (move (move (cell 45) (cell 54)) (move (cell 72) (cell 63))) (move (move (cell 46) (cell 55)) (move (cell 73) (cell 64)))),
  (move (move (move (cell 71) (cell 62)) (move (cell 52) (cell 61))) (move (move (cell 60) (cell 69)) (move (cell 79) (cell 70)))),
  (move (move (move (cell 58) (cell 67)) (move (cell 59) (cell 68))) (move (move (cell 87) (cell 78)) (move (cell 86) (cell 77)))),
  (move (move (move (cell 85) (cell 76)) (move (cell 66) (cell 75))) (move (move (cell 74) (cell 83)) (move (cell 93) (cell 84)))),
  (move (move (move (cell 105) (cell 106)) (move (cell 88) (cell 97))) (move (move (cell 80) (cell 89)) (move (cell 107) (cell 98)))),
  (move (move (move (cell 81) (cell 82)) (move (cell 92) (cell 91))) (move (move (cell 90) (cell 99)) (move (cell 109) (cell 100)))),
  (move (move (move (cell 121) (cell 112)) (move (cell 94) (cell 103))) (move (move (cell 96) (cell 95)) (move (cell 113) (cell 104)))),
  (move (move (move (cell 101) (cell 110)) (move (cell 128) (cell 119))) (move (move (cell 102) (cell 111)) (move (cell 129) (cell 120)))),
  (move (cell 126) (move (cell 118) (move (cell 108) (cell 117)))),
  (move (move (move (cell 149) (cell 140)) (move (cell 122) (cell 131))) (move (move (cell 114) (cell 123)) (move (cell 141) (cell 132)))),
  (move (move (move (cell 115) (cell 124)) (move (cell 142) (cell 133))) (move (move (cell 116) (cell 125)) (move (cell 143) (cell 134)))),
  (move (move (move (cell 144) (cell 135)) (move (cell 127) (cell 136))) (move (move (cell 137) (cell 146)) (move (cell 154) (cell 145)))),
  (move (move (move (cell 155) (cell 156)) (move (cell 138) (cell 147))) (move (move (cell 130) (cell 139)) (move (cell 157) (cell 148)))),
  (move (move (move (cell 175) (cell 176)) (move (cell 158) (cell 167))) (move (move (cell 150) (cell 159)) (move (cell 177) (cell 168)))),
  (move (move (move (cell 151) (cell 160)) (move (cell 178) (cell 169))) (move (move (cell 152) (cell 161)) (move (cell 179) (cell 170)))),
  (move (move (move (cell 153) (cell 162)) (move (cell 180) (cell 171))) (move (move (cell 190) (cell 181)) (move (cell 163) (cell 172)))),
  (move (move (move (cell 191) (cell 182)) (move (cell 164) (cell 173))) (move (move (cell 166) (cell 165)) (move (cell 183) (cell 174)))),
  (move (move (move (cell 209) (cell 210)) (move (cell 192) (cell 201))) (move (move (cell 184) (cell 193)) (move (cell 211) (cell 202)))),
  (move (move (move (cell 185) (cell 194)) (move (cell 212) (cell 203))) (move (move (cell 186) (cell 195)) (move (cell 213) (cell 204)))),
  (move (move (move (cell 187) (cell 196)) (move (cell 214) (cell 205))) (move (move (cell 188) (cell 197)) (move (cell 215) (cell 206)))),
  (move (move (move (cell 189) (cell 198)) (move (cell 216) (cell 207))) (move (move (cell 200) (cell 199)) (move (cell 217) (cell 208))))]

theorem check12 : valid 12 28 block12 = true := by decide +kernel

-- A word of certified blocks, with additive lengths and costs.
inductive Built : Nat → Nat → Prop where
  | block {m k : Nat} {ps : List Plan} (h : valid m k ps = true) : Built m k
  | join {a b c d : Nat} (x : Built a b) (y : Built c d) : Built (a+c) (b+d)


def target (m : Nat) : Nat :=
  (7*m + 2)/3 + if m = 3 ∨ m = 6 ∨ m = 15 then 1 else 0

theorem allSizes (m : Nat) (hm : m ≥ 2) : Built m (target m) := by
  have p2 := Built.block check2
  have p3 := Built.block check3
  have p5 := Built.block check5
  have p8 := Built.block check8
  have p9 := Built.block check9
  have p12 := Built.block check12

  induction m using Nat.strongRecOn with
  | ind m ih =>
    by_cases special : m = 24
    · subst m
      exact p12.join p12
    by_cases large : 18 ≤ m
    · have r := (ih (m-9) (by omega) (by omega)).join p9
      have eq : target (m-9) + 21 = target m := by
        unfold target
        split <;> split <;> omega
      rw [show m - 9 + 9 = m by omega, eq] at r
      exact r
    have small : m = 2 ∨ m = 3 ∨ m = 4 ∨ m = 5 ∨ m = 6 ∨ m = 7 ∨ m = 8 ∨ m = 9 ∨ m = 10 ∨ m = 11 ∨ m = 12 ∨ m = 13 ∨ m = 14 ∨ m = 15 ∨ m = 16 ∨ m = 17 := by omega
    rcases small with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact p2
    · exact p3
    · exact (p2.join p2)
    · exact p5
    · exact ((p2.join p2).join p2)
    · exact (p2.join p5)
    · exact p8
    · exact p9
    · exact (p2.join p8)
    · exact (p9.join p2)
    · exact p12
    · exact ((p2.join p9).join p2)
    · exact (p9.join p5)
    · exact (((p9.join p2).join p2).join p2)
    · exact ((p2.join p9).join p5)
    · exact (p9.join p8)

-- Given the potential inequalities along a walk of whole columns.
inductive Walk : Int → Int → Nat → Nat → Prop where
  | nil (p : Int) : Walk p p 0 0
  | step {p q r : Int} {m k j : Nat} (prev : Walk p q m k)
      (cost : r - q ≤ 3 * (j : Int) - 7) : Walk p r (m+1) (k+j)

theorem telescope {p q : Int} {m k : Nat} (w : Walk p q m k) :
    q - p ≤ 3 * (k : Int) - 7 * (m : Int) := by
  induction w with
  | nil => omega
  | step _ _ ih => omega

theorem closed {p : Int} {m k : Nat} (w : Walk p p m k) :
    (7*m + 2) / 3 ≤ k := by
  have := telescope w
  omega


-- The final exclusions at lengths 3, 6 and 15 are computed separately.
theorem withExceptions {p : Int} {m k : Nat} (w : Walk p p m k)
    (gap : m = 3 ∨ m = 6 ∨ m = 15 → 3*k ≠ 7*m) : target m ≤ k := by
  have := telescope w
  unfold target
  split
  · specialize gap (by assumption)
    omega
  · omega

#print axioms check2
#print axioms check3
#print axioms check5
#print axioms check8
#print axioms check9
#print axioms check12
#print axioms allSizes
#print axioms telescope
#print axioms closed
#print axioms withExceptions

end Nine

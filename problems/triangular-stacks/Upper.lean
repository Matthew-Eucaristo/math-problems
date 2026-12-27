import Std

namespace Triangle

-- A move empties the first tree into the second. Each leaf gives
-- a zero-based row and a zero-based position in that row.
inductive Plan where
  | cell (r j : Nat)
  | move (fromTree intoTree : Plan)
open Plan

structure Pile where
  row : Nat
  col : Nat
  mass : Nat
  cells : Nat

def above (a b : Pile) : Bool :=
  a.row + 1 == b.row && a.col % 2 == 0 && a.col + 1 == b.col

def adjacent (a b : Pile) : Bool :=
  (a.row == b.row && (a.col + 1 == b.col || b.col + 1 == a.col)) ||
    above a b || above b a

def play (n : Nat) : Plan → Option Pile
  | .cell r j =>
    if r < n && j ≤ 2*r then some ⟨r, j, 1, 1 <<< (r*r+j)⟩ else none
  | .move a b => do
    let x ← play n a
    let y ← play n b
    if adjacent x y && x.mass ≤ y.mass && x.cells &&& y.cells == 0 then
      some { y with mass := x.mass + y.mass, cells := x.cells ||| y.cells }
    else none

def unionCells (n : Nat) : List Plan → Option Nat
  | [] => some 0
  | p :: ps => do
    let x ← play n p
    let rest ← unionCells n ps
    if x.cells &&& rest == 0 then some (x.cells ||| rest) else none

def covers (n k : Nat) (ps : List Plan) : Bool :=
  ps.length == k && unionCells n ps == some ((1 <<< (n*n)) - 1)

-- Numerical reductions for the lower bounds. The geometric
-- hypotheses and the enumeration of profiles are checked separately.
theorem budget17 {a b c ab ac bc rest : Nat}
    (ha : 3 ≤ a) (hab : a ≤ b) (hbc : b ≤ c)
    (u : a = 3 → b = 3 → 1 ≤ ab)
    (v : a = 3 → c = 3 → 1 ≤ ac)
    (w : b = 3 → c = 3 → 1 ≤ bc)
    (total : a + b + c + ab + ac + bc + rest ≤ 11) :
    (a = 3 ∧ b = 3 ∧ c = 4 ∧ ab = 1 ∧ ac + bc + rest = 0) ∨
    (a = 3 ∧ b = 4 ∧ c = 4 ∧ ab + ac + bc + rest = 0) := by omega

theorem budget22 {a b c shared : Nat}
    (ha : 3 ≤ a) (hb : 3 ≤ b) (hc : 4 ≤ c) (h : 1 ≤ shared)
    (total : a + b + c + shared ≤ 11) :
    a = 3 ∧ b = 3 ∧ c = 4 ∧ shared = 1 := by omega

theorem budgetTight {a b c other : Nat}
    (ha : 4 ≤ a) (hb : 4 ≤ b) (hc : 4 ≤ c)
    (total : a + b + c + other ≤ 12) :
    a = 4 ∧ b = 4 ∧ c = 4 ∧ other = 0 := by omega

-- Abstract soundness of the three-side filter. A profile supplies
-- both of its traces. Every pass may use a different trace type.
section
variable {P X Y : Type} (outgoing : P → X) (incoming : P → Y)
  (live : P → Prop) (fits : X → Y → Prop)

def survives (p : P) : Prop :=
  live p ∧ ∃ x y,
    (∃ q, live q ∧ fits (outgoing p) (incoming q) ∧ outgoing q = x) ∧
    fits x y ∧
    (∃ r, live r ∧ fits (outgoing r) (incoming p) ∧ incoming r = y)

theorem keepCycle (p q r : P) (hp : live p) (hq : live q) (hr : live r)
    (pq : fits (outgoing p) (incoming q)) (qr : fits (outgoing q) (incoming r))
    (rp : fits (outgoing r) (incoming p)) :
    survives outgoing incoming live fits p ∧
    survives outgoing incoming live fits q ∧
    survives outgoing incoming live fits r :=
  ⟨⟨hp, outgoing q, incoming r, ⟨q, hq, pq, rfl⟩, qr, ⟨r, hr, rp, rfl⟩⟩,
   ⟨hq, outgoing r, incoming p, ⟨r, hr, qr, rfl⟩, rp, ⟨p, hp, pq, rfl⟩⟩,
   ⟨hr, outgoing p, incoming q, ⟨p, hp, rp, rfl⟩, pq, ⟨q, hq, qr, rfl⟩⟩⟩
end

-- Each of the three disjoint tips costs at least four. When one
-- more unit is available, some side still joins two cheap tips
-- without a positive footprint from outside all three tips.
theorem cleanSide {a b c other : Nat} {ab bc ca : Prop}
    (ha : 4 ≤ a) (hb : 4 ≤ b) (hc : 4 ≤ c)
    (total : a+b+c+other ≤ 13)
    (zero : other = 0 → ¬ab ∧ ¬bc ∧ ¬ca)
    (unit : other = 1 → ¬(ab ∧ bc ∧ ca)) :
    (a = 4 ∧ b = 4 ∧ ¬ab) ∨ (b = 4 ∧ c = 4 ∧ ¬bc) ∨ (c = 4 ∧ a = 4 ∧ ¬ca) := by
  by_cases h : other = 0
  · obtain ⟨u,v,w⟩ := zero h
    by_cases x : a = 4
    · by_cases y : b = 4
      · exact Or.inl ⟨x,y,u⟩
      · exact Or.inr (Or.inr ⟨by omega,x,w⟩)
    · exact Or.inr (Or.inl ⟨by omega,by omega,v⟩)
  · have h1 := unit (by omega)
    by_cases u : ab
    · by_cases v : bc
      · exact Or.inr (Or.inr ⟨by omega,by omega,fun w => h1 ⟨u,v,w⟩⟩)
      · exact Or.inr (Or.inl ⟨by omega,by omega,v⟩)
    · exact Or.inl ⟨by omega,by omega,u⟩

set_option maxHeartbeats 8000000
set_option maxRecDepth 8192

-- Derived from Hocquard's five partitions, arXiv:2612.32412v3.

def witness17 : List Plan := [
  move (move (move (cell 7 5) (cell 6 4)) (move (cell 5 4) (cell 6 5))) (move (move (cell 5 6) (cell 6 7)) (move (cell 7 7) (cell 6 6))),
  move (move (move (cell 13 4) (cell 13 5)) (move (cell 13 7) (cell 13 6))) (move (move (cell 14 9) (cell 14 8)) (move (cell 14 6) (cell 14 7))),
  move (move (move (cell 12 19) (cell 12 20)) (move (cell 13 22) (cell 13 21))) (move (move (cell 14 22) (cell 14 21)) (move (cell 13 19) (cell 13 20))),
  move (move (move (cell 16 23) (cell 15 22)) (move (cell 14 20) (cell 15 21))) (move (move (cell 16 22) (cell 16 21)) (move (cell 15 19) (cell 15 20))),
  move (move (move (cell 5 9) (cell 5 8)) (move (cell 6 8) (cell 6 9))) (move (move (cell 5 10) (cell 6 11)) (move (cell 7 11) (cell 6 10))),
  move (move (move (cell 11 0) (cell 11 1)) (move (cell 11 3) (cell 11 2))) (move (move (cell 12 1) (cell 12 2)) (move (cell 12 4) (cell 12 3))),
  move (cell 5 2) (move (cell 5 0) (move (cell 4 0) (cell 5 1))),
  move (cell 16 10) (move (cell 16 8) (move (cell 15 8) (cell 16 9))),
  move (cell 12 24) (move (cell 12 22) (move (cell 11 22) (cell 12 23))),
  move (move (move (cell 14 5) (cell 14 4)) (move (cell 15 4) (cell 15 5))) (move (move (cell 16 6) (cell 16 7)) (move (cell 15 7) (cell 15 6))),
  move (move (move (cell 13 26) (cell 13 25)) (move (cell 13 23) (cell 13 24))) (move (move (cell 14 23) (cell 14 24)) (move (cell 14 26) (cell 14 25))),
  move (move (move (cell 5 5) (cell 4 4)) (move (cell 3 2) (cell 4 3))) (move (move (cell 3 0) (cell 4 1)) (move (cell 5 3) (cell 4 2))),
  move (move (move (cell 3 5) (cell 3 6)) (move (cell 4 8) (cell 4 7))) (move (move (cell 3 4) (cell 4 5)) (move (cell 5 7) (cell 4 6))),
  move (move (move (cell 14 1) (cell 13 0)) (move (cell 12 0) (cell 13 1))) (move (move (cell 14 2) (cell 14 3)) (move (cell 13 3) (cell 13 2))),
  move (move (move (cell 15 26) (cell 15 25)) (move (cell 15 23) (cell 15 24))) (move (move (cell 16 27) (cell 16 26)) (move (cell 16 24) (cell 16 25))),
  move (move (move (cell 14 27) (cell 14 28)) (move (cell 15 30) (cell 15 29))) (move (move (cell 16 28) (cell 16 29)) (move (cell 15 27) (cell 15 28))),
  move (move (move (cell 3 1) (cell 2 0)) (move (cell 1 0) (cell 2 1))) (move (move (cell 2 4) (cell 2 3)) (move (cell 3 3) (cell 2 2))),
  move (move (move (cell 14 0) (cell 15 1)) (move (cell 15 3) (cell 15 2))) (move (move (cell 16 5) (cell 16 4)) (move (cell 16 2) (cell 16 3))),
  move (cell 16 32) (move (cell 16 30) (cell 16 31)),
  move (cell 1 2) (move (cell 0 0) (cell 1 1)),
  move (cell 16 0) (move (cell 15 0) (cell 16 1)),
  move (move (cell 10 3) (cell 10 2)) (move (cell 10 0) (move (cell 9 0) (cell 10 1))),
  move (move (cell 8 15) (cell 7 14)) (move (move (cell 8 13) (cell 7 12)) (move (cell 6 12) (cell 7 13))),
  move (cell 16 20) (move (move (cell 15 17) (cell 15 18)) (move (cell 16 18) (cell 16 19))),
  move (move (move (cell 6 0) (cell 6 1)) (move (cell 6 3) (cell 6 2))) (move (move (cell 8 3) (cell 7 2)) (move (cell 7 4) (cell 7 3))),
  move (move (cell 9 1) (cell 8 0)) (move (move (cell 7 1) (cell 7 0)) (move (cell 8 2) (cell 8 1))),
  move (move (cell 9 6) (move (cell 8 4) (cell 9 5))) (move (move (cell 9 2) (cell 9 3)) (move (cell 10 5) (cell 9 4))),
  move (move (cell 8 8) (move (cell 7 6) (cell 8 7))) (move (move (cell 9 8) (cell 9 7)) (move (cell 8 5) (cell 8 6))),
  move (move (move (cell 7 9) (cell 7 10)) (move (cell 8 12) (cell 8 11))) (move (move (cell 7 8) (cell 8 9)) (move (cell 9 11) (cell 8 10))),
  move (move (move (cell 9 9) (cell 9 10)) (move (cell 10 10) (cell 10 11))) (move (move (cell 9 12) (cell 10 13)) (move (cell 11 13) (cell 10 12))),
  move (move (cell 15 12) (move (cell 14 10) (cell 15 11))) (move (move (cell 16 12) (cell 16 11)) (move (cell 15 9) (cell 15 10))),
  move (move (cell 16 17) (cell 16 16)) (move (move (cell 16 13) (cell 16 14)) (move (cell 15 14) (cell 16 15))),
  move (move (move (cell 15 13) (cell 14 12)) (move (cell 13 12) (cell 14 13))) (move (move (cell 15 16) (cell 15 15)) (move (cell 14 15) (cell 14 14))),
  move (move (cell 13 8) (move (cell 12 8) (cell 13 9))) (move (move (cell 12 10) (cell 13 11)) (move (cell 14 11) (cell 13 10))),
  move (move (move (cell 12 5) (cell 11 4)) (move (cell 10 4) (cell 11 5))) (move (move (cell 12 6) (cell 12 7)) (move (cell 11 7) (cell 11 6))),
  move (move (move (cell 10 6) (cell 10 7)) (move (cell 10 9) (cell 10 8))) (move (move (cell 12 9) (cell 11 8)) (move (cell 11 10) (cell 11 9))),
  move (move (move (cell 11 11) (cell 11 12)) (move (cell 12 14) (cell 12 13))) (move (move (cell 13 14) (cell 13 13)) (move (cell 12 11) (cell 12 12))),
  move (move (move (cell 13 18) (cell 13 17)) (move (cell 13 15) (cell 13 16))) (move (move (cell 14 19) (cell 14 18)) (move (cell 14 16) (cell 14 17))),
  move (move (move (cell 11 14) (cell 11 15)) (move (cell 11 17) (cell 11 16))) (move (move (cell 12 15) (cell 12 16)) (move (cell 12 18) (cell 12 17))),
  move (move (move (cell 8 14) (cell 9 15)) (move (cell 9 13) (cell 9 14))) (move (move (cell 10 17) (cell 10 16)) (move (cell 10 14) (cell 10 15))),
  move (move (cell 10 19) (cell 9 18)) (move (cell 9 16) (move (cell 8 16) (cell 9 17))),
  move (move (cell 11 18) (move (cell 10 18) (cell 11 19))) (move (move (cell 10 20) (cell 11 21)) (move (cell 12 21) (cell 11 20)))]

theorem checked17 : covers 17 42 witness17 = true := by decide +kernel

def witness22 : List Plan := [
  move (move (move (cell 17 14) (cell 18 15)) (move (cell 18 13) (cell 18 14))) (move (move (cell 19 17) (cell 19 16)) (move (cell 19 14) (cell 19 15))),
  move (move (move (cell 13 21) (cell 13 22)) (move (cell 14 24) (cell 14 23))) (move (move (cell 14 20) (cell 14 21)) (move (cell 15 23) (cell 14 22))),
  move (move (move (cell 11 5) (cell 10 4)) (move (cell 9 4) (cell 10 5))) (move (move (cell 11 8) (cell 11 7)) (move (cell 10 7) (cell 10 6))),
  move (move (move (cell 15 22) (cell 16 23)) (move (cell 16 21) (cell 16 22))) (move (move (cell 17 25) (cell 17 24)) (move (cell 17 22) (cell 17 23))),
  move (move (move (cell 9 9) (cell 9 10)) (move (cell 10 12) (cell 10 11))) (move (move (cell 10 8) (cell 10 9)) (move (cell 11 11) (cell 10 10))),
  move (move (move (cell 17 9) (cell 16 8)) (move (cell 15 8) (cell 16 9))) (move (move (cell 17 12) (cell 17 11)) (move (cell 16 11) (cell 16 10))),
  move (move (move (cell 12 23) (cell 12 24)) (move (cell 13 26) (cell 13 25))) (move (move (cell 12 22) (cell 13 23)) (move (cell 14 25) (cell 13 24))),
  move (move (move (cell 10 1) (cell 9 0)) (move (cell 8 0) (cell 9 1))) (move (move (cell 10 2) (cell 10 3)) (move (cell 9 3) (cell 9 2))),
  move (move (move (cell 20 18) (cell 20 17)) (move (cell 20 15) (cell 20 16))) (move (move (cell 21 19) (cell 21 18)) (move (cell 21 16) (cell 21 17))),
  move (move (move (cell 15 25) (cell 15 24)) (move (cell 16 24) (cell 16 25))) (move (move (cell 17 26) (cell 17 27)) (move (cell 16 27) (cell 16 26))),
  move (move (move (cell 8 8) (cell 8 7)) (move (cell 8 5) (cell 8 6))) (move (move (cell 9 5) (cell 9 6)) (move (cell 9 8) (cell 9 7))),
  move (move (move (cell 19 13) (cell 18 12)) (move (cell 17 10) (cell 18 11))) (move (move (cell 17 8) (cell 18 9)) (move (cell 19 11) (cell 18 10))),
  move (move (move (cell 14 5) (cell 14 4)) (move (cell 15 4) (cell 15 5))) (move (move (cell 16 6) (cell 16 7)) (move (cell 15 7) (cell 15 6))),
  move (move (move (cell 18 26) (cell 18 25)) (move (cell 18 23) (cell 18 24))) (move (move (cell 19 23) (cell 19 24)) (move (cell 19 26) (cell 19 25))),
  move (move (move (cell 10 15) (cell 9 14)) (move (cell 8 12) (cell 9 13))) (move (move (cell 8 10) (cell 9 11)) (move (cell 10 13) (cell 9 12))),
  move (move (move (cell 10 19) (cell 9 18)) (move (cell 8 16) (cell 9 17))) (move (move (cell 10 16) (cell 10 17)) (move (cell 9 15) (cell 9 16))),
  move (move (move (cell 12 1) (cell 12 0)) (move (cell 13 0) (cell 13 1))) (move (move (cell 13 4) (cell 13 3)) (move (cell 14 3) (cell 13 2))),
  move (move (move (cell 19 22) (cell 20 23)) (move (cell 20 25) (cell 20 24))) (move (move (cell 21 23) (cell 21 24)) (move (cell 21 26) (cell 21 25))),
  move (move (move (cell 21 15) (cell 20 14)) (move (cell 19 12) (cell 20 13))) (move (move (cell 21 14) (cell 21 13)) (move (cell 20 11) (cell 20 12))),
  move (move (move (cell 14 27) (cell 14 26)) (move (cell 15 26) (cell 15 27))) (move (move (cell 14 28) (cell 15 29)) (move (cell 16 29) (cell 15 28))),
  move (move (move (cell 7 0) (cell 7 1)) (move (cell 7 3) (cell 7 2))) (move (move (cell 8 1) (cell 8 2)) (move (cell 8 4) (cell 8 3))),
  move (move (move (cell 16 5) (cell 16 4)) (move (cell 17 4) (cell 17 5))) (move (move (cell 18 6) (cell 18 7)) (move (cell 17 7) (cell 17 6))),
  move (move (move (cell 18 30) (cell 18 29)) (move (cell 18 27) (cell 18 28))) (move (move (cell 19 27) (cell 19 28)) (move (cell 19 30) (cell 19 29))),
  move (move (move (cell 8 11) (cell 7 10)) (move (cell 6 8) (cell 7 9))) (move (move (cell 6 6) (cell 7 7)) (move (cell 8 9) (cell 7 8))),
  move (move (move (cell 8 15) (cell 7 14)) (move (cell 6 12) (cell 7 13))) (move (move (cell 8 14) (cell 8 13)) (move (cell 7 11) (cell 7 12))),
  move (move (move (cell 14 1) (cell 14 0)) (move (cell 15 0) (cell 15 1))) (move (move (cell 14 2) (cell 15 3)) (move (cell 16 3) (cell 15 2))),
  move (move (move (cell 20 26) (cell 20 27)) (move (cell 20 29) (cell 20 28))) (move (move (cell 21 27) (cell 21 28)) (move (cell 21 30) (cell 21 29))),
  move (move (cell 17 33) (cell 16 32)) (move (cell 16 30) (move (cell 15 30) (cell 16 31))),
  move (cell 6 2) (move (move (cell 5 1) (cell 5 0)) (move (cell 6 0) (cell 6 1))),
  move (cell 21 12) (move (move (cell 21 9) (cell 21 10)) (move (cell 20 10) (cell 21 11))),
  move (move (cell 19 10) (move (cell 18 8) (cell 19 9))) (move (move (cell 20 8) (cell 20 9)) (move (cell 19 7) (cell 19 8))),
  move (move (cell 17 28) (move (cell 16 28) (cell 17 29))) (move (move (cell 17 32) (cell 17 31)) (move (cell 18 31) (cell 17 30))),
  move (move (cell 7 6) (move (cell 7 4) (cell 7 5))) (move (move (cell 5 2) (cell 6 3)) (move (cell 6 5) (cell 6 4))),
  move (move (move (cell 4 6) (cell 4 5)) (move (cell 4 3) (cell 4 4))) (move (move (cell 6 7) (cell 5 6)) (move (cell 5 4) (cell 5 5))),
  move (move (move (cell 18 5) (cell 18 4)) (move (cell 19 6) (cell 19 5))) (move (move (cell 18 2) (cell 19 3)) (move (cell 20 5) (cell 19 4))),
  move (move (move (cell 19 31) (cell 19 32)) (move (cell 18 32) (cell 19 33))) (move (move (cell 20 34) (cell 20 35)) (move (cell 19 35) (cell 19 34))),
  move (move (move (cell 6 11) (cell 5 10)) (move (cell 4 8) (cell 5 9))) (move (move (cell 6 10) (cell 6 9)) (move (cell 5 7) (cell 5 8))),
  move (move (move (cell 16 1) (cell 16 0)) (move (cell 17 0) (cell 17 1))) (move (move (cell 16 2) (cell 17 3)) (move (cell 18 3) (cell 17 2))),
  move (move (move (cell 20 30) (cell 20 31)) (move (cell 20 33) (cell 20 32))) (move (move (cell 21 31) (cell 21 32)) (move (cell 21 34) (cell 21 33))),
  move (move (cell 5 3) (cell 4 2)) (move (cell 4 0) (move (cell 3 0) (cell 4 1))),
  move (cell 21 8) (move (move (cell 20 7) (cell 20 6)) (move (cell 21 6) (cell 21 7))),
  move (cell 18 36) (move (move (cell 18 33) (cell 18 34)) (move (cell 17 34) (cell 18 35))),
  move (move (move (cell 21 5) (cell 20 4)) (move (cell 19 2) (cell 20 3))) (move (move (cell 21 4) (cell 21 3)) (move (cell 20 1) (cell 20 2))),
  move (move (move (cell 19 37) (cell 19 36)) (move (cell 20 36) (cell 20 37))) (move (move (cell 19 38) (cell 20 39)) (move (cell 21 39) (cell 20 38))),
  move (move (move (cell 2 0) (cell 2 1)) (move (cell 2 3) (cell 2 2))) (move (move (cell 3 1) (cell 3 2)) (move (cell 3 4) (cell 3 3))),
  move (move (cell 21 38) (cell 21 37)) (move (cell 21 35) (cell 21 36)),
  move (move (cell 2 4) (cell 3 5)) (move (cell 4 7) (cell 3 6)),
  move (move (cell 18 1) (cell 18 0)) (move (cell 19 0) (cell 19 1)),
  move (cell 1 2) (move (cell 1 0) (move (cell 0 0) (cell 1 1))),
  move (cell 21 2) (move (cell 21 0) (move (cell 20 0) (cell 21 1))),
  move (cell 21 42) (move (cell 21 40) (move (cell 20 40) (cell 21 41))),
  move (move (cell 11 0) (move (cell 10 0) (cell 11 1))) (move (move (cell 12 2) (cell 12 3)) (move (cell 11 3) (cell 11 2))),
  move (move (cell 11 22) (move (cell 10 20) (cell 11 21))) (move (move (cell 10 18) (cell 11 19)) (move (cell 12 21) (cell 11 20))),
  move (move (cell 21 22) (move (cell 21 20) (cell 21 21))) (move (move (cell 20 22) (cell 20 21)) (move (cell 20 19) (cell 20 20))),
  move (move (move (cell 11 9) (cell 11 10)) (move (cell 12 10) (cell 12 11))) (move (move (cell 12 14) (cell 12 13)) (move (cell 13 13) (cell 12 12))),
  move (move (move (cell 11 17) (cell 11 16)) (move (cell 10 14) (cell 11 15))) (move (move (cell 11 12) (cell 11 13)) (move (cell 12 15) (cell 11 14))),
  move (move (cell 12 20) (move (cell 11 18) (cell 12 19))) (move (move (cell 13 20) (cell 13 19)) (move (cell 12 17) (cell 12 18))),
  move (move (move (cell 14 10) (cell 15 11)) (move (cell 15 13) (cell 15 12))) (move (move (cell 17 13) (cell 16 12)) (move (cell 16 14) (cell 16 13))),
  move (move (cell 14 6) (move (cell 13 6) (cell 14 7))) (move (move (cell 15 10) (cell 15 9)) (move (cell 14 9) (cell 14 8))),
  move (move (move (cell 13 5) (cell 12 4)) (move (cell 11 4) (cell 12 5))) (move (move (cell 11 6) (cell 12 7)) (move (cell 13 7) (cell 12 6))),
  move (move (move (cell 12 9) (cell 12 8)) (move (cell 13 8) (cell 13 9))) (move (move (cell 13 12) (cell 13 11)) (move (cell 14 11) (cell 13 10))),
  move (move (move (cell 15 21) (cell 15 20)) (move (cell 14 18) (cell 15 19))) (move (move (cell 14 16) (cell 15 17)) (move (cell 16 19) (cell 15 18))),
  move (move (move (cell 14 19) (cell 13 18)) (move (cell 12 16) (cell 13 17))) (move (move (cell 13 14) (cell 13 15)) (move (cell 14 17) (cell 13 16))),
  move (move (cell 15 16) (move (cell 15 14) (cell 15 15))) (move (move (cell 14 12) (cell 14 13)) (move (cell 14 15) (cell 14 14))),
  move (move (cell 18 22) (move (cell 18 20) (cell 18 21))) (move (move (cell 16 20) (cell 17 21)) (move (cell 17 19) (cell 17 20))),
  move (move (move (cell 18 16) (cell 18 17)) (move (cell 18 19) (cell 18 18))) (move (move (cell 19 21) (cell 19 20)) (move (cell 19 18) (cell 19 19))),
  move (move (move (cell 16 18) (cell 16 17)) (move (cell 16 15) (cell 16 16))) (move (move (cell 17 15) (cell 17 16)) (move (cell 17 18) (cell 17 17)))]

theorem checked22 : covers 22 67 witness22 = true := by decide +kernel

def witness23 : List Plan := [
  move (move (move (cell 11 1) (cell 10 0)) (move (cell 9 0) (cell 10 1))) (move (move (cell 9 2) (cell 10 3)) (move (cell 11 3) (cell 10 2))),
  move (move (move (cell 21 16) (cell 21 17)) (move (cell 21 19) (cell 21 18))) (move (move (cell 22 21) (cell 22 20)) (move (cell 22 18) (cell 22 19))),
  move (move (move (cell 12 23) (cell 12 24)) (move (cell 13 26) (cell 13 25))) (move (move (cell 14 26) (cell 14 25)) (move (cell 13 23) (cell 13 24))),
  move (move (move (cell 16 23) (cell 16 24)) (move (cell 15 24) (cell 16 25))) (move (move (cell 15 26) (cell 16 27)) (move (cell 17 27) (cell 16 26))),
  move (move (move (cell 9 4) (cell 9 5)) (move (cell 9 7) (cell 9 6))) (move (move (cell 11 9) (cell 10 8)) (move (cell 10 6) (cell 10 7))),
  move (move (move (cell 18 13) (cell 18 12)) (move (cell 19 14) (cell 19 13))) (move (move (cell 20 14) (cell 20 13)) (move (cell 19 11) (cell 19 12))),
  move (move (cell 18 26) (move (cell 18 24) (cell 18 25))) (move (move (cell 17 26) (cell 17 25)) (move (cell 17 23) (cell 17 24))),
  move (move (cell 10 12) (move (cell 9 10) (cell 10 11))) (move (move (cell 9 8) (cell 10 9)) (move (cell 11 11) (cell 10 10))),
  move (move (cell 17 8) (move (cell 16 8) (cell 17 9))) (move (move (cell 18 10) (cell 18 11)) (move (cell 17 11) (cell 17 10))),
  move (move (move (cell 13 5) (cell 13 4)) (move (cell 14 6) (cell 14 5))) (move (move (cell 14 2) (cell 14 3)) (move (cell 15 5) (cell 14 4))),
  move (move (move (cell 20 21) (cell 20 22)) (move (cell 19 22) (cell 20 23))) (move (move (cell 21 26) (cell 21 25)) (move (cell 20 25) (cell 20 24))),
  move (move (move (cell 9 16) (cell 10 17)) (move (cell 10 15) (cell 10 16))) (move (move (cell 12 19) (cell 11 18)) (move (cell 11 16) (cell 11 17))),
  move (cell 10 20) (move (move (cell 9 17) (cell 9 18)) (move (cell 10 18) (cell 10 19))),
  move (cell 13 2) (move (move (cell 14 1) (cell 13 0)) (move (cell 12 0) (cell 13 1))),
  move (move (cell 22 27) (cell 22 26)) (move (cell 22 24) (move (cell 21 24) (cell 22 25))),
  move (move (move (cell 17 5) (cell 16 4)) (move (cell 15 4) (cell 16 5))) (move (move (cell 15 6) (cell 16 7)) (move (cell 17 7) (cell 16 6))),
  move (move (move (cell 19 24) (cell 19 25)) (move (cell 19 27) (cell 19 26))) (move (move (cell 20 29) (cell 20 28)) (move (cell 20 26) (cell 20 27))),
  move (move (move (cell 8 11) (cell 8 12)) (move (cell 9 14) (cell 9 13))) (move (move (cell 10 14) (cell 10 13)) (move (cell 9 11) (cell 9 12))),
  move (move (move (cell 9 1) (cell 8 0)) (move (cell 7 0) (cell 8 1))) (move (move (cell 7 2) (cell 8 3)) (move (cell 9 3) (cell 8 2))),
  move (move (move (cell 21 12) (cell 21 13)) (move (cell 21 15) (cell 21 14))) (move (move (cell 22 17) (cell 22 16)) (move (cell 22 14) (cell 22 15))),
  move (move (move (cell 14 27) (cell 14 28)) (move (cell 15 30) (cell 15 29))) (move (move (cell 16 30) (cell 16 29)) (move (cell 15 27) (cell 15 28))),
  move (cell 8 6) (move (cell 8 4) (move (cell 7 4) (cell 8 5))),
  move (cell 20 12) (move (cell 20 10) (move (cell 19 10) (cell 20 11))),
  move (cell 17 30) (move (cell 17 28) (move (cell 16 28) (cell 17 29))),
  move (move (move (cell 18 30) (cell 18 29)) (move (cell 18 27) (cell 18 28))) (move (move (cell 20 31) (cell 19 30)) (move (cell 19 28) (cell 19 29))),
  move (move (move (cell 7 9) (cell 7 8)) (move (cell 8 10) (cell 8 9))) (move (move (cell 7 6) (cell 8 7)) (move (cell 9 9) (cell 8 8))),
  move (move (move (cell 18 5) (cell 18 6)) (move (cell 17 6) (cell 18 7))) (move (move (cell 19 8) (cell 19 9)) (move (cell 18 9) (cell 18 8))),
  move (move (move (cell 7 13) (cell 7 14)) (move (cell 8 16) (cell 8 15))) (move (move (cell 7 12) (cell 8 13)) (move (cell 9 15) (cell 8 14))),
  move (move (move (cell 16 1) (cell 15 0)) (move (cell 14 0) (cell 15 1))) (move (move (cell 16 2) (cell 16 3)) (move (cell 15 3) (cell 15 2))),
  move (move (move (cell 21 30) (cell 21 29)) (move (cell 21 27) (cell 21 28))) (move (move (cell 22 31) (cell 22 30)) (move (cell 22 28) (cell 22 29))),
  move (move (move (cell 7 1) (cell 6 0)) (move (cell 5 0) (cell 6 1))) (move (move (cell 5 2) (cell 6 3)) (move (cell 7 3) (cell 6 2))),
  move (move (move (cell 21 8) (cell 21 9)) (move (cell 21 11) (cell 21 10))) (move (move (cell 22 13) (cell 22 12)) (move (cell 22 10) (cell 22 11))),
  move (move (move (cell 16 31) (cell 16 32)) (move (cell 17 34) (cell 17 33))) (move (move (cell 18 34) (cell 18 33)) (move (cell 17 31) (cell 17 32))),
  move (move (move (cell 18 31) (cell 18 32)) (move (cell 19 34) (cell 19 33))) (move (move (cell 20 32) (cell 20 33)) (move (cell 19 31) (cell 19 32))),
  move (move (move (cell 7 5) (cell 6 4)) (move (cell 5 4) (cell 6 5))) (move (move (cell 6 8) (cell 6 7)) (move (cell 7 7) (cell 6 6))),
  move (move (move (cell 18 4) (cell 19 5)) (move (cell 19 7) (cell 19 6))) (move (move (cell 20 9) (cell 20 8)) (move (cell 20 6) (cell 20 7))),
  move (move (move (cell 5 9) (cell 5 10)) (move (cell 6 12) (cell 6 11))) (move (move (cell 7 10) (cell 7 11)) (move (cell 6 9) (cell 6 10))),
  move (move (move (cell 18 1) (cell 17 0)) (move (cell 16 0) (cell 17 1))) (move (move (cell 17 4) (cell 17 3)) (move (cell 18 3) (cell 17 2))),
  move (move (move (cell 20 30) (cell 21 31)) (move (cell 21 33) (cell 21 32))) (move (move (cell 22 35) (cell 22 34)) (move (cell 22 32) (cell 22 33))),
  move (move (move (cell 20 35) (cell 20 34)) (move (cell 21 34) (cell 21 35))) (move (move (cell 22 36) (cell 22 37)) (move (cell 21 37) (cell 21 36))),
  move (move (move (cell 4 8) (cell 4 7)) (move (cell 4 5) (cell 4 6))) (move (move (cell 5 5) (cell 5 6)) (move (cell 5 8) (cell 5 7))),
  move (move (move (cell 20 5) (cell 19 4)) (move (cell 18 2) (cell 19 3))) (move (move (cell 18 0) (cell 19 1)) (move (cell 20 3) (cell 19 2))),
  move (move (move (cell 18 35) (cell 18 36)) (move (cell 19 38) (cell 19 37))) (move (move (cell 20 36) (cell 20 37)) (move (cell 19 35) (cell 19 36))),
  move (move (move (cell 5 1) (cell 4 0)) (move (cell 3 0) (cell 4 1))) (move (move (cell 4 4) (cell 4 3)) (move (cell 5 3) (cell 4 2))),
  move (move (move (cell 20 4) (cell 21 5)) (move (cell 21 7) (cell 21 6))) (move (move (cell 22 9) (cell 22 8)) (move (cell 22 6) (cell 22 7))),
  move (cell 20 2) (move (cell 20 0) (move (cell 19 0) (cell 20 1))),
  move (cell 22 40) (move (cell 22 38) (move (cell 21 38) (cell 22 39))),
  move (cell 3 6) (move (cell 3 4) (move (cell 2 4) (cell 3 5))),
  move (move (move (cell 20 39) (cell 20 40)) (move (cell 21 42) (cell 21 41))) (move (move (cell 20 38) (cell 21 39)) (move (cell 22 41) (cell 21 40))),
  move (move (move (cell 3 1) (cell 2 0)) (move (cell 1 0) (cell 2 1))) (move (move (cell 3 2) (cell 3 3)) (move (cell 2 3) (cell 2 2))),
  move (move (move (cell 21 4) (cell 21 3)) (move (cell 21 1) (cell 21 2))) (move (move (cell 22 5) (cell 22 4)) (move (cell 22 2) (cell 22 3))),
  move (cell 22 44) (move (cell 22 42) (cell 22 43)),
  move (cell 1 2) (move (cell 0 0) (cell 1 1)),
  move (cell 22 0) (move (cell 21 0) (cell 22 1)),
  move (move (move (cell 16 11) (cell 15 10)) (move (cell 14 8) (cell 15 9))) (move (move (cell 16 10) (cell 16 9)) (move (cell 15 7) (cell 15 8))),
  move (move (move (cell 17 21) (cell 17 20)) (move (cell 18 20) (cell 18 21))) (move (move (cell 17 22) (cell 18 23)) (move (cell 19 23) (cell 18 22))),
  move (move (move (cell 11 12) (cell 11 13)) (move (cell 11 15) (cell 11 14))) (move (move (cell 12 13) (cell 12 14)) (move (cell 12 16) (cell 12 15))),
  move (move (move (cell 15 25) (cell 14 24)) (move (cell 13 22) (cell 14 23))) (move (move (cell 15 22) (cell 15 23)) (move (cell 14 21) (cell 14 22))),
  move (move (move (cell 10 5) (cell 10 4)) (move (cell 11 4) (cell 11 5))) (move (move (cell 11 8) (cell 11 7)) (move (cell 12 7) (cell 11 6))),
  move (move (move (cell 18 14) (cell 19 15)) (move (cell 19 17) (cell 19 16))) (move (move (cell 20 15) (cell 20 16)) (move (cell 20 18) (cell 20 17))),
  move (move (move (cell 11 22) (cell 11 21)) (move (cell 11 19) (cell 11 20))) (move (move (cell 13 21) (cell 12 20)) (move (cell 12 22) (cell 12 21))),
  move (move (move (cell 12 5) (cell 12 4)) (move (cell 11 2) (cell 12 3))) (move (move (cell 11 0) (cell 12 1)) (move (cell 13 3) (cell 12 2))),
  move (move (move (cell 20 19) (cell 20 20)) (move (cell 21 20) (cell 21 21))) (move (move (cell 22 22) (cell 22 23)) (move (cell 21 23) (cell 21 22))),
  move (move (move (cell 13 13) (cell 12 12)) (move (cell 11 10) (cell 12 11))) (move (move (cell 13 12) (cell 13 11)) (move (cell 12 9) (cell 12 10))),
  move (move (move (cell 16 13) (cell 16 12)) (move (cell 17 12) (cell 17 13))) (move (move (cell 16 14) (cell 17 15)) (move (cell 18 15) (cell 17 14))),
  move (move (move (cell 15 18) (cell 15 19)) (move (cell 15 21) (cell 15 20))) (move (move (cell 16 19) (cell 16 20)) (move (cell 16 22) (cell 16 21))),
  move (move (move (cell 14 7) (cell 13 6)) (move (cell 12 6) (cell 13 7))) (move (move (cell 12 8) (cell 13 9)) (move (cell 14 9) (cell 13 8))),
  move (move (move (cell 18 16) (cell 18 17)) (move (cell 18 19) (cell 18 18))) (move (move (cell 19 21) (cell 19 20)) (move (cell 19 18) (cell 19 19))),
  move (move (move (cell 12 17) (cell 12 18)) (move (cell 13 20) (cell 13 19))) (move (move (cell 14 20) (cell 14 19)) (move (cell 13 17) (cell 13 18))),
  move (move (move (cell 13 15) (cell 13 16)) (move (cell 14 18) (cell 14 17))) (move (move (cell 13 14) (cell 14 15)) (move (cell 15 17) (cell 14 16))),
  move (move (move (cell 15 11) (cell 14 10)) (move (cell 13 10) (cell 14 11))) (move (move (cell 15 12) (cell 15 13)) (move (cell 14 13) (cell 14 12))),
  move (move (move (cell 16 18) (cell 16 17)) (move (cell 16 15) (cell 16 16))) (move (move (cell 17 19) (cell 17 18)) (move (cell 17 16) (cell 17 17))),
  move (cell 15 16) (move (cell 15 14) (move (cell 14 14) (cell 15 15)))]

theorem checked23 : covers 23 73 witness23 = true := by decide +kernel

def witness24 : List Plan := [
  move (move (move (cell 14 23) (cell 14 24)) (move (cell 15 26) (cell 15 25))) (move (move (cell 14 22) (cell 15 23)) (move (cell 16 25) (cell 15 24))),
  move (move (move (cell 12 5) (cell 11 4)) (move (cell 10 4) (cell 11 5))) (move (move (cell 12 6) (cell 12 7)) (move (cell 11 7) (cell 11 6))),
  move (move (move (cell 20 18) (cell 20 17)) (move (cell 20 15) (cell 20 16))) (move (move (cell 21 19) (cell 21 18)) (move (cell 21 16) (cell 21 17))),
  move (move (move (cell 16 23) (cell 16 24)) (move (cell 17 24) (cell 17 25))) (move (move (cell 16 26) (cell 17 27)) (move (cell 18 27) (cell 17 26))),
  move (move (move (cell 10 6) (cell 10 7)) (move (cell 10 9) (cell 10 8))) (move (move (cell 12 9) (cell 11 8)) (move (cell 11 10) (cell 11 9))),
  move (move (move (cell 19 15) (cell 19 14)) (move (cell 18 12) (cell 19 13))) (move (move (cell 20 14) (cell 20 13)) (move (cell 19 11) (cell 19 12))),
  move (move (move (cell 21 27) (cell 20 26)) (move (cell 19 24) (cell 20 25))) (move (move (cell 21 26) (cell 21 25)) (move (cell 20 23) (cell 20 24))),
  move (move (move (cell 10 15) (cell 10 14)) (move (cell 11 14) (cell 11 15))) (move (move (cell 10 16) (cell 11 17)) (move (cell 12 17) (cell 11 16))),
  move (move (move (cell 15 4) (cell 15 5)) (move (cell 15 7) (cell 15 6))) (move (move (cell 16 5) (cell 16 6)) (move (cell 16 8) (cell 16 7))),
  move (move (cell 23 20) (move (cell 23 18) (cell 23 19))) (move (move (cell 22 20) (cell 22 19)) (move (cell 22 17) (cell 22 18))),
  move (move (cell 14 28) (move (cell 13 26) (cell 14 27))) (move (move (cell 13 24) (cell 14 25)) (move (cell 15 27) (cell 14 26))),
  move (move (cell 10 0) (move (cell 9 0) (cell 10 1))) (move (move (cell 11 2) (cell 11 3)) (move (cell 10 3) (cell 10 2))),
  move (move (move (cell 11 11) (cell 10 10)) (move (cell 9 10) (cell 10 11))) (move (move (cell 9 12) (cell 10 13)) (move (cell 11 13) (cell 10 12))),
  move (move (move (cell 17 6) (cell 17 7)) (move (cell 17 9) (cell 17 8))) (move (move (cell 18 11) (cell 18 10)) (move (cell 18 8) (cell 18 9))),
  move (move (move (cell 18 25) (cell 18 26)) (move (cell 19 28) (cell 19 27))) (move (move (cell 20 28) (cell 20 27)) (move (cell 19 25) (cell 19 26))),
  move (move (move (cell 11 21) (cell 10 20)) (move (cell 9 18) (cell 10 19))) (move (move (cell 11 18) (cell 11 19)) (move (cell 10 17) (cell 10 18))),
  move (move (move (cell 13 1) (cell 13 0)) (move (cell 14 0) (cell 14 1))) (move (move (cell 14 4) (cell 14 3)) (move (cell 15 3) (cell 14 2))),
  move (move (move (cell 21 24) (cell 22 25)) (move (cell 22 27) (cell 22 26))) (move (move (cell 23 25) (cell 23 26)) (move (cell 23 28) (cell 23 27))),
  move (move (move (cell 15 28) (cell 16 29)) (move (cell 16 27) (cell 16 28))) (move (move (cell 17 31) (cell 17 30)) (move (cell 17 28) (cell 17 29))),
  move (move (move (cell 8 3) (cell 8 4)) (move (cell 9 6) (cell 9 5))) (move (move (cell 9 2) (cell 9 3)) (move (cell 10 5) (cell 9 4))),
  move (move (move (cell 22 13) (cell 21 12)) (move (cell 20 12) (cell 21 13))) (move (move (cell 22 16) (cell 22 15)) (move (cell 21 15) (cell 21 14))),
  move (move (move (cell 15 1) (cell 15 2)) (move (cell 16 4) (cell 16 3))) (move (move (cell 15 0) (cell 16 1)) (move (cell 17 3) (cell 16 2))),
  move (move (move (cell 23 29) (cell 22 28)) (move (cell 21 28) (cell 22 29))) (move (move (cell 23 30) (cell 23 31)) (move (cell 22 31) (cell 22 30))),
  move (move (move (cell 8 16) (cell 8 15)) (move (cell 8 13) (cell 8 14))) (move (move (cell 9 17) (cell 9 16)) (move (cell 9 14) (cell 9 15))),
  move (move (cell 17 33) (cell 16 32)) (move (move (cell 15 29) (cell 15 30)) (move (cell 16 30) (cell 16 31))),
  move (move (cell 9 1) (cell 8 0)) (move (move (cell 7 1) (cell 7 0)) (move (cell 8 2) (cell 8 1))),
  move (move (cell 23 17) (cell 23 16)) (move (move (cell 23 13) (cell 23 14)) (move (cell 22 14) (cell 23 15))),
  move (move (move (cell 9 9) (cell 8 8)) (move (cell 7 6) (cell 8 7))) (move (move (cell 9 8) (cell 9 7)) (move (cell 8 5) (cell 8 6))),
  move (move (move (cell 19 9) (cell 19 8)) (move (cell 20 8) (cell 20 9))) (move (move (cell 19 10) (cell 20 11)) (move (cell 21 11) (cell 20 10))),
  move (move (move (cell 18 28) (cell 18 29)) (move (cell 18 31) (cell 18 30))) (move (move (cell 19 29) (cell 19 30)) (move (cell 19 32) (cell 19 31))),
  move (move (move (cell 17 5) (cell 17 4)) (move (cell 18 4) (cell 18 5))) (move (move (cell 19 6) (cell 19 7)) (move (cell 18 7) (cell 18 6))),
  move (move (move (cell 20 32) (cell 20 31)) (move (cell 20 29) (cell 20 30))) (move (move (cell 21 29) (cell 21 30)) (move (cell 21 32) (cell 21 31))),
  move (move (move (cell 9 13) (cell 8 12)) (move (cell 7 10) (cell 8 11))) (move (move (cell 7 8) (cell 8 9)) (move (cell 9 11) (cell 8 10))),
  move (move (move (cell 19 33) (cell 18 32)) (move (cell 17 32) (cell 18 33))) (move (move (cell 17 34) (cell 18 35)) (move (cell 19 35) (cell 18 34))),
  move (move (move (cell 6 0) (cell 6 1)) (move (cell 6 3) (cell 6 2))) (move (move (cell 7 5) (cell 7 4)) (move (cell 7 2) (cell 7 3))),
  move (move (move (cell 21 9) (cell 21 10)) (move (cell 22 12) (cell 22 11))) (move (move (cell 23 12) (cell 23 11)) (move (cell 22 9) (cell 22 10))),
  move (cell 17 2) (move (cell 17 0) (move (cell 16 0) (cell 17 1))),
  move (cell 23 34) (move (cell 23 32) (move (cell 22 32) (cell 23 33))),
  move (cell 7 14) (move (cell 7 12) (move (cell 6 12) (cell 7 13))),
  move (move (move (cell 21 37) (cell 20 36)) (move (cell 19 34) (cell 20 35))) (move (move (cell 21 36) (cell 21 35)) (move (cell 20 33) (cell 20 34))),
  move (move (move (cell 5 5) (cell 5 4)) (move (cell 6 4) (cell 6 5))) (move (move (cell 5 6) (cell 6 7)) (move (cell 7 7) (cell 6 6))),
  move (move (move (cell 20 4) (cell 20 5)) (move (cell 20 7) (cell 20 6))) (move (move (cell 21 5) (cell 21 6)) (move (cell 21 8) (cell 21 7))),
  move (move (move (cell 7 9) (cell 6 8)) (move (cell 5 8) (cell 6 9))) (move (move (cell 5 10) (cell 6 11)) (move (cell 7 11) (cell 6 10))),
  move (move (move (cell 18 0) (cell 18 1)) (move (cell 18 3) (cell 18 2))) (move (move (cell 19 5) (cell 19 4)) (move (cell 19 2) (cell 19 3))),
  move (move (move (cell 21 33) (cell 21 34)) (move (cell 22 36) (cell 22 35))) (move (move (cell 23 36) (cell 23 35)) (move (cell 22 33) (cell 22 34))),
  move (cell 5 2) (move (cell 5 0) (move (cell 4 0) (cell 5 1))),
  move (cell 23 10) (move (cell 23 8) (move (cell 22 8) (cell 23 9))),
  move (cell 19 38) (move (cell 19 36) (move (cell 18 36) (cell 19 37))),
  move (move (move (cell 3 1) (cell 3 2)) (move (cell 4 4) (cell 4 3))) (move (move (cell 3 0) (cell 4 1)) (move (cell 5 3) (cell 4 2))),
  move (move (move (cell 23 5) (cell 22 4)) (move (cell 21 4) (cell 22 5))) (move (move (cell 23 6) (cell 23 7)) (move (cell 22 7) (cell 22 6))),
  move (move (move (cell 20 40) (cell 20 39)) (move (cell 20 37) (cell 20 38))) (move (move (cell 21 41) (cell 21 40)) (move (cell 21 38) (cell 21 39))),
  move (move (move (cell 19 1) (cell 19 0)) (move (cell 20 0) (cell 20 1))) (move (move (cell 21 2) (cell 21 3)) (move (cell 20 3) (cell 20 2))),
  move (move (move (cell 22 40) (cell 22 39)) (move (cell 22 37) (cell 22 38))) (move (move (cell 23 37) (cell 23 38)) (move (cell 23 40) (cell 23 39))),
  move (move (move (cell 5 9) (cell 4 8)) (move (cell 3 6) (cell 4 7))) (move (move (cell 3 4) (cell 4 5)) (move (cell 5 7) (cell 4 6))),
  move (move (move (cell 21 42) (cell 22 43)) (move (cell 22 41) (cell 22 42))) (move (move (cell 23 41) (cell 23 42)) (move (cell 23 44) (cell 23 43))),
  move (move (move (cell 3 5) (cell 2 4)) (move (cell 1 2) (cell 2 3))) (move (move (cell 2 0) (cell 2 1)) (move (cell 3 3) (cell 2 2))),
  move (move (move (cell 21 1) (cell 21 0)) (move (cell 22 0) (cell 22 1))) (move (move (cell 23 4) (cell 23 3)) (move (cell 22 3) (cell 22 2))),
  move (cell 23 2) (move (cell 23 0) (cell 23 1)),
  move (cell 23 46) (move (cell 22 44) (cell 23 45)),
  move (cell 1 0) (move (cell 0 0) (cell 1 1)),
  move (move (move (cell 11 1) (cell 11 0)) (move (cell 12 0) (cell 12 1))) (move (move (cell 13 2) (cell 13 3)) (move (cell 12 3) (cell 12 2))),
  move (move (move (cell 22 24) (cell 22 23)) (move (cell 22 21) (cell 22 22))) (move (move (cell 23 21) (cell 23 22)) (move (cell 23 24) (cell 23 23))),
  move (move (move (cell 13 25) (cell 12 24)) (move (cell 11 22) (cell 12 23))) (move (move (cell 11 20) (cell 12 21)) (move (cell 13 23) (cell 12 22))),
  move (move (move (cell 14 5) (cell 13 4)) (move (cell 12 4) (cell 13 5))) (move (move (cell 14 6) (cell 14 7)) (move (cell 13 7) (cell 13 6))),
  move (move (move (cell 12 19) (cell 12 20)) (move (cell 13 22) (cell 13 21))) (move (move (cell 12 18) (cell 13 19)) (move (cell 14 21) (cell 13 20))),
  move (move (move (cell 20 22) (cell 20 21)) (move (cell 20 19) (cell 20 20))) (move (move (cell 21 23) (cell 21 22)) (move (cell 21 20) (cell 21 21))),
  move (move (move (cell 14 9) (cell 13 8)) (move (cell 12 8) (cell 13 9))) (move (move (cell 13 12) (cell 13 11)) (move (cell 14 11) (cell 13 10))),
  move (move (move (cell 12 15) (cell 12 14)) (move (cell 11 12) (cell 12 13))) (move (move (cell 12 10) (cell 12 11)) (move (cell 13 13) (cell 12 12))),
  move (move (cell 13 18) (move (cell 12 16) (cell 13 17))) (move (move (cell 14 18) (cell 14 17)) (move (cell 13 15) (cell 13 16))),
  move (move (move (cell 14 19) (cell 14 20)) (move (cell 15 22) (cell 15 21))) (move (move (cell 15 18) (cell 15 19)) (move (cell 16 21) (cell 15 20))),
  move (move (cell 18 24) (move (cell 18 22) (cell 18 23))) (move (move (cell 16 22) (cell 17 23)) (move (cell 17 21) (cell 17 22))),
  move (move (move (cell 18 18) (cell 18 19)) (move (cell 18 21) (cell 18 20))) (move (move (cell 19 23) (cell 19 22)) (move (cell 19 20) (cell 19 21))),
  move (move (move (cell 18 14) (cell 18 15)) (move (cell 18 17) (cell 18 16))) (move (move (cell 19 19) (cell 19 18)) (move (cell 19 16) (cell 19 17))),
  move (move (move (cell 16 20) (cell 16 19)) (move (cell 16 17) (cell 16 18))) (move (move (cell 17 17) (cell 17 18)) (move (cell 17 20) (cell 17 19))),
  move (move (move (cell 15 17) (cell 14 16)) (move (cell 13 14) (cell 14 15))) (move (move (cell 15 16) (cell 15 15)) (move (cell 14 13) (cell 14 14))),
  move (move (cell 17 16) (move (cell 17 14) (cell 17 15))) (move (move (cell 16 16) (cell 16 15)) (move (cell 16 13) (cell 16 14))),
  move (cell 15 14) (move (cell 15 12) (move (cell 14 12) (cell 15 13))),
  move (move (cell 15 8) (move (cell 14 8) (cell 15 9))) (move (move (cell 14 10) (cell 15 11)) (move (cell 16 11) (cell 15 10))),
  move (move (move (cell 16 9) (cell 16 10)) (move (cell 17 10) (cell 17 11))) (move (move (cell 16 12) (cell 17 13)) (move (cell 18 13) (cell 17 12)))]

theorem checked24 : covers 24 79 witness24 = true := by decide +kernel

def witness29 : List Plan := [
  move (move (move (cell 16 27) (cell 16 28)) (move (cell 15 28) (cell 16 29))) (move (move (cell 15 30) (cell 16 31)) (move (cell 17 31) (cell 16 30))),
  move (move (move (cell 13 0) (cell 13 1)) (move (cell 13 3) (cell 13 2))) (move (move (cell 15 5) (cell 14 4)) (move (cell 14 2) (cell 14 3))),
  move (move (move (cell 26 25) (cell 26 24)) (move (cell 27 26) (cell 27 25))) (move (move (cell 28 26) (cell 28 25)) (move (cell 27 23) (cell 27 24))),
  move (move (cell 25 24) (move (cell 24 22) (cell 25 23))) (move (move (cell 26 22) (cell 26 23)) (move (cell 25 21) (cell 25 22))),
  move (move (cell 17 26) (move (cell 16 26) (cell 17 27))) (move (move (cell 17 30) (cell 17 29)) (move (cell 18 29) (cell 17 28))),
  move (move (cell 15 8) (move (cell 15 6) (cell 15 7))) (move (move (cell 13 4) (cell 14 5)) (move (cell 14 7) (cell 14 6))),
  move (move (move (cell 20 29) (cell 19 28)) (move (cell 18 28) (cell 19 29))) (move (move (cell 18 30) (cell 19 31)) (move (cell 20 31) (cell 19 30))),
  move (move (move (cell 13 6) (cell 13 7)) (move (cell 13 9) (cell 13 8))) (move (move (cell 14 11) (cell 14 10)) (move (cell 14 8) (cell 14 9))),
  move (move (move (cell 23 17) (cell 23 18)) (move (cell 24 20) (cell 24 19))) (move (move (cell 25 20) (cell 25 19)) (move (cell 24 17) (cell 24 18))),
  move (move (move (cell 13 13) (cell 13 14)) (move (cell 14 16) (cell 14 15))) (move (move (cell 13 12) (cell 14 13)) (move (cell 15 15) (cell 14 14))),
  move (move (move (cell 22 13) (cell 21 12)) (move (cell 20 12) (cell 21 13))) (move (move (cell 22 14) (cell 22 15)) (move (cell 21 15) (cell 21 14))),
  move (move (move (cell 21 30) (cell 21 29)) (move (cell 21 27) (cell 21 28))) (move (move (cell 22 31) (cell 22 30)) (move (cell 22 28) (cell 22 29))),
  move (move (move (cell 18 9) (cell 18 8)) (move (cell 19 8) (cell 19 9))) (move (move (cell 20 10) (cell 20 11)) (move (cell 19 11) (cell 19 10))),
  move (move (move (cell 23 30) (cell 23 29)) (move (cell 23 27) (cell 23 28))) (move (move (cell 24 27) (cell 24 28)) (move (cell 24 30) (cell 24 29))),
  move (move (move (cell 15 21) (cell 14 20)) (move (cell 13 18) (cell 14 19))) (move (move (cell 13 16) (cell 14 17)) (move (cell 15 19) (cell 14 18))),
  move (move (move (cell 14 1) (cell 14 0)) (move (cell 15 0) (cell 15 1))) (move (move (cell 16 2) (cell 16 3)) (move (cell 15 3) (cell 15 2))),
  move (move (move (cell 27 30) (cell 27 29)) (move (cell 27 27) (cell 27 28))) (move (move (cell 28 27) (cell 28 28)) (move (cell 28 30) (cell 28 29))),
  move (move (move (cell 15 29) (cell 14 28)) (move (cell 13 26) (cell 14 27))) (move (move (cell 13 24) (cell 14 25)) (move (cell 15 27) (cell 14 26))),
  move (move (cell 18 4) (move (cell 17 4) (cell 18 5))) (move (move (cell 17 6) (cell 18 7)) (move (cell 19 7) (cell 18 6))),
  move (move (cell 26 32) (move (cell 26 30) (cell 26 31))) (move (move (cell 25 28) (cell 25 29)) (move (cell 25 31) (cell 25 30))),
  move (move (cell 13 22) (move (cell 12 20) (cell 13 21))) (move (move (cell 14 22) (cell 14 21)) (move (cell 13 19) (cell 13 20))),
  move (cell 12 2) (move (cell 12 0) (move (cell 11 0) (cell 12 1))),
  move (cell 28 24) (move (cell 28 22) (move (cell 27 22) (cell 28 23))),
  move (cell 17 34) (move (cell 17 32) (move (cell 16 32) (cell 17 33))),
  move (move (cell 19 34) (move (cell 19 32) (cell 19 33))) (move (move (cell 18 34) (cell 18 33)) (move (cell 18 31) (cell 18 32))),
  move (move (cell 12 6) (move (cell 11 4) (cell 12 5))) (move (move (cell 11 2) (cell 12 3)) (move (cell 13 5) (cell 12 4))),
  move (move (cell 26 18) (move (cell 25 18) (cell 26 19))) (move (move (cell 27 20) (cell 27 21)) (move (cell 26 21) (cell 26 20))),
  move (move (move (cell 11 9) (cell 11 10)) (move (cell 12 12) (cell 12 11))) (move (move (cell 13 10) (cell 13 11)) (move (cell 12 9) (cell 12 10))),
  move (move (move (cell 24 13) (cell 23 12)) (move (cell 22 12) (cell 23 13))) (move (move (cell 23 16) (cell 23 15)) (move (cell 24 15) (cell 23 14))),
  move (move (move (cell 20 30) (cell 21 31)) (move (cell 21 33) (cell 21 32))) (move (move (cell 22 35) (cell 22 34)) (move (cell 22 32) (cell 22 33))),
  move (move (move (cell 20 9) (cell 20 8)) (move (cell 21 8) (cell 21 9))) (move (move (cell 22 10) (cell 22 11)) (move (cell 21 11) (cell 21 10))),
  move (move (move (cell 23 34) (cell 23 33)) (move (cell 23 31) (cell 23 32))) (move (move (cell 24 31) (cell 24 32)) (move (cell 24 34) (cell 24 33))),
  move (move (move (cell 13 17) (cell 12 16)) (move (cell 11 14) (cell 12 15))) (move (move (cell 11 12) (cell 12 13)) (move (cell 13 15) (cell 12 14))),
  move (move (move (cell 16 1) (cell 16 0)) (move (cell 17 0) (cell 17 1))) (move (move (cell 18 2) (cell 18 3)) (move (cell 17 3) (cell 17 2))),
  move (move (move (cell 27 34) (cell 27 33)) (move (cell 27 31) (cell 27 32))) (move (move (cell 28 31) (cell 28 32)) (move (cell 28 34) (cell 28 33))),
  move (move (move (cell 13 25) (cell 12 24)) (move (cell 11 22) (cell 12 23))) (move (move (cell 11 20) (cell 12 21)) (move (cell 13 23) (cell 12 22))),
  move (move (move (cell 26 15) (cell 25 14)) (move (cell 24 14) (cell 25 15))) (move (move (cell 24 16) (cell 25 17)) (move (cell 26 17) (cell 25 16))),
  move (move (move (cell 20 32) (cell 20 33)) (move (cell 20 35) (cell 20 34))) (move (move (cell 21 37) (cell 21 36)) (move (cell 21 34) (cell 21 35))),
  move (move (move (cell 10 5) (cell 10 6)) (move (cell 11 8) (cell 11 7))) (move (move (cell 12 8) (cell 12 7)) (move (cell 11 5) (cell 11 6))),
  move (move (move (cell 12 19) (cell 11 18)) (move (cell 10 16) (cell 11 17))) (move (move (cell 12 18) (cell 12 17)) (move (cell 11 15) (cell 11 16))),
  move (move (move (cell 19 5) (cell 19 4)) (move (cell 20 4) (cell 20 5))) (move (move (cell 19 6) (cell 20 7)) (move (cell 21 7) (cell 20 6))),
  move (move (move (cell 25 32) (cell 25 33)) (move (cell 25 35) (cell 25 34))) (move (move (cell 26 33) (cell 26 34)) (move (cell 26 36) (cell 26 35))),
  move (move (move (cell 18 35) (cell 18 36)) (move (cell 19 38) (cell 19 37))) (move (move (cell 20 36) (cell 20 37)) (move (cell 19 35) (cell 19 36))),
  move (move (move (cell 11 1) (cell 10 0)) (move (cell 9 0) (cell 10 1))) (move (move (cell 10 4) (cell 10 3)) (move (cell 11 3) (cell 10 2))),
  move (move (move (cell 26 16) (cell 27 17)) (move (cell 27 19) (cell 27 18))) (move (move (cell 28 21) (cell 28 20)) (move (cell 28 18) (cell 28 19))),
  move (move (move (cell 22 36) (cell 23 37)) (move (cell 23 35) (cell 23 36))) (move (move (cell 24 35) (cell 24 36)) (move (cell 24 38) (cell 24 37))),
  move (move (move (cell 11 13) (cell 10 12)) (move (cell 9 10) (cell 10 11))) (move (move (cell 10 8) (cell 10 9)) (move (cell 11 11) (cell 10 10))),
  move (move (move (cell 22 9) (cell 22 8)) (move (cell 23 8) (cell 23 9))) (move (move (cell 24 12) (cell 24 11)) (move (cell 23 11) (cell 23 10))),
  move (move (move (cell 18 1) (cell 18 0)) (move (cell 19 0) (cell 19 1))) (move (move (cell 20 2) (cell 20 3)) (move (cell 19 3) (cell 19 2))),
  move (move (move (cell 27 38) (cell 27 37)) (move (cell 27 35) (cell 27 36))) (move (move (cell 28 35) (cell 28 36)) (move (cell 28 38) (cell 28 37))),
  move (move (move (cell 11 21) (cell 10 20)) (move (cell 9 18) (cell 10 19))) (move (move (cell 9 16) (cell 10 17)) (move (cell 11 19) (cell 10 18))),
  move (move (move (cell 23 41) (cell 22 40)) (move (cell 21 38) (cell 22 39))) (move (move (cell 23 38) (cell 23 39)) (move (cell 22 37) (cell 22 38))),
  move (move (move (cell 8 5) (cell 8 4)) (move (cell 9 4) (cell 9 5))) (move (move (cell 9 8) (cell 9 7)) (move (cell 10 7) (cell 9 6))),
  move (move (move (cell 24 10) (cell 25 11)) (move (cell 25 13) (cell 25 12))) (move (move (cell 26 11) (cell 26 12)) (move (cell 26 14) (cell 26 13))),
  move (move (move (cell 10 15) (cell 9 14)) (move (cell 8 12) (cell 9 13))) (move (move (cell 10 14) (cell 10 13)) (move (cell 9 11) (cell 9 12))),
  move (move (move (cell 21 5) (cell 21 4)) (move (cell 22 4) (cell 22 5))) (move (move (cell 21 6) (cell 22 7)) (move (cell 23 7) (cell 22 6))),
  move (move (move (cell 25 36) (cell 25 37)) (move (cell 25 39) (cell 25 38))) (move (move (cell 26 37) (cell 26 38)) (move (cell 26 40) (cell 26 39))),
  move (move (move (cell 20 39) (cell 20 40)) (move (cell 21 42) (cell 21 41))) (move (move (cell 20 38) (cell 21 39)) (move (cell 22 41) (cell 21 40))),
  move (move (move (cell 9 1) (cell 8 0)) (move (cell 7 0) (cell 8 1))) (move (move (cell 9 2) (cell 9 3)) (move (cell 8 3) (cell 8 2))),
  move (move (move (cell 27 16) (cell 27 15)) (move (cell 27 13) (cell 27 14))) (move (move (cell 28 17) (cell 28 16)) (move (cell 28 14) (cell 28 15))),
  move (move (move (cell 7 5) (cell 7 6)) (move (cell 8 6) (cell 8 7))) (move (move (cell 8 10) (cell 8 9)) (move (cell 9 9) (cell 8 8))),
  move (move (move (cell 23 6) (cell 24 7)) (move (cell 24 9) (cell 24 8))) (move (move (cell 26 9) (cell 25 8)) (move (cell 25 10) (cell 25 9))),
  move (move (move (cell 24 43) (cell 24 42)) (move (cell 23 40) (cell 24 41))) (move (move (cell 25 40) (cell 25 41)) (move (cell 24 39) (cell 24 40))),
  move (move (move (cell 20 1) (cell 20 0)) (move (cell 21 0) (cell 21 1))) (move (move (cell 22 2) (cell 22 3)) (move (cell 21 3) (cell 21 2))),
  move (move (move (cell 27 42) (cell 27 41)) (move (cell 27 39) (cell 27 40))) (move (move (cell 28 39) (cell 28 40)) (move (cell 28 42) (cell 28 41))),
  move (move (move (cell 9 17) (cell 8 16)) (move (cell 7 14) (cell 8 15))) (move (move (cell 7 12) (cell 8 13)) (move (cell 9 15) (cell 8 14))),
  move (move (move (cell 28 13) (cell 27 12)) (move (cell 26 10) (cell 27 11))) (move (move (cell 28 12) (cell 28 11)) (move (cell 27 9) (cell 27 10))),
  move (move (move (cell 22 43) (cell 22 42)) (move (cell 23 42) (cell 23 43))) (move (move (cell 22 44) (cell 23 45)) (move (cell 24 45) (cell 23 44))),
  move (move (move (cell 6 0) (cell 6 1)) (move (cell 6 3) (cell 6 2))) (move (move (cell 7 1) (cell 7 2)) (move (cell 7 4) (cell 7 3))),
  move (move (cell 8 11) (cell 7 10)) (move (cell 7 8) (move (cell 6 8) (cell 7 9))),
  move (cell 24 6) (move (move (cell 23 5) (cell 23 4)) (move (cell 24 4) (cell 24 5))),
  move (cell 26 44) (move (move (cell 26 41) (cell 26 42)) (move (cell 25 42) (cell 26 43))),
  move (move (move (cell 26 47) (cell 25 46)) (move (cell 24 44) (cell 25 45))) (move (move (cell 26 46) (cell 26 45)) (move (cell 25 43) (cell 25 44))),
  move (move (move (cell 5 5) (cell 5 4)) (move (cell 6 4) (cell 6 5))) (move (move (cell 5 6) (cell 6 7)) (move (cell 7 7) (cell 6 6))),
  move (move (move (cell 25 4) (cell 25 5)) (move (cell 25 7) (cell 25 6))) (move (move (cell 26 5) (cell 26 6)) (move (cell 26 8) (cell 26 7))),
  move (move (move (cell 22 1) (cell 22 0)) (move (cell 23 0) (cell 23 1))) (move (move (cell 24 2) (cell 24 3)) (move (cell 23 3) (cell 23 2))),
  move (move (move (cell 27 46) (cell 27 45)) (move (cell 27 43) (cell 27 44))) (move (move (cell 28 43) (cell 28 44)) (move (cell 28 46) (cell 28 45))),
  move (move (move (cell 7 13) (cell 6 12)) (move (cell 5 10) (cell 6 11))) (move (move (cell 5 8) (cell 6 9)) (move (cell 7 11) (cell 6 10))),
  move (cell 5 2) (move (cell 5 0) (move (cell 4 0) (cell 5 1))),
  move (cell 28 10) (move (cell 28 8) (move (cell 27 8) (cell 28 9))),
  move (cell 24 48) (move (cell 24 46) (move (cell 23 46) (cell 24 47))),
  move (move (move (cell 3 1) (cell 3 2)) (move (cell 4 4) (cell 4 3))) (move (move (cell 3 0) (cell 4 1)) (move (cell 5 3) (cell 4 2))),
  move (move (move (cell 28 5) (cell 27 4)) (move (cell 26 4) (cell 27 5))) (move (move (cell 28 6) (cell 28 7)) (move (cell 27 7) (cell 27 6))),
  move (move (move (cell 25 50) (cell 25 49)) (move (cell 25 47) (cell 25 48))) (move (move (cell 26 51) (cell 26 50)) (move (cell 26 48) (cell 26 49))),
  move (move (move (cell 24 1) (cell 24 0)) (move (cell 25 0) (cell 25 1))) (move (move (cell 26 2) (cell 26 3)) (move (cell 25 3) (cell 25 2))),
  move (move (move (cell 27 50) (cell 27 49)) (move (cell 27 47) (cell 27 48))) (move (move (cell 28 47) (cell 28 48)) (move (cell 28 50) (cell 28 49))),
  move (move (move (cell 5 9) (cell 4 8)) (move (cell 3 6) (cell 4 7))) (move (move (cell 3 4) (cell 4 5)) (move (cell 5 7) (cell 4 6))),
  move (move (move (cell 26 52) (cell 27 53)) (move (cell 27 51) (cell 27 52))) (move (move (cell 28 51) (cell 28 52)) (move (cell 28 54) (cell 28 53))),
  move (move (move (cell 3 5) (cell 2 4)) (move (cell 1 2) (cell 2 3))) (move (move (cell 2 0) (cell 2 1)) (move (cell 3 3) (cell 2 2))),
  move (move (move (cell 26 1) (cell 26 0)) (move (cell 27 0) (cell 27 1))) (move (move (cell 28 4) (cell 28 3)) (move (cell 27 3) (cell 27 2))),
  move (cell 28 2) (move (cell 28 0) (cell 28 1)),
  move (cell 28 56) (move (cell 27 54) (cell 28 55)),
  move (cell 1 0) (move (cell 0 0) (cell 1 1)),
  move (move (move (cell 17 5) (cell 16 4)) (move (cell 15 4) (cell 16 5))) (move (move (cell 17 8) (cell 17 7)) (move (cell 16 7) (cell 16 6))),
  move (move (move (cell 14 23) (cell 14 24)) (move (cell 15 26) (cell 15 25))) (move (move (cell 15 22) (cell 15 23)) (move (cell 16 25) (cell 15 24))),
  move (move (move (cell 24 26) (cell 25 27)) (move (cell 25 25) (cell 25 26))) (move (move (cell 26 29) (cell 26 28)) (move (cell 26 26) (cell 26 27))),
  move (move (move (cell 16 15) (cell 15 14)) (move (cell 14 12) (cell 15 13))) (move (move (cell 16 14) (cell 16 13)) (move (cell 15 11) (cell 15 12))),
  move (move (move (cell 15 9) (cell 15 10)) (move (cell 16 12) (cell 16 11))) (move (move (cell 16 8) (cell 16 9)) (move (cell 17 11) (cell 16 10))),
  move (move (move (cell 17 9) (cell 17 10)) (move (cell 18 10) (cell 18 11))) (move (move (cell 19 12) (cell 19 13)) (move (cell 18 13) (cell 18 12))),
  move (move (move (cell 17 12) (cell 17 13)) (move (cell 17 15) (cell 17 14))) (move (move (cell 19 15) (cell 18 14)) (move (cell 18 16) (cell 18 15))),
  move (move (move (cell 20 13) (cell 20 14)) (move (cell 19 14) (cell 20 15))) (move (move (cell 20 18) (cell 20 17)) (move (cell 21 17) (cell 20 16))),
  move (move (move (cell 20 21) (cell 19 20)) (move (cell 18 18) (cell 19 19))) (move (move (cell 19 16) (cell 19 17)) (move (cell 20 19) (cell 19 18))),
  move (move (move (cell 18 17) (cell 17 16)) (move (cell 16 16) (cell 17 17))) (move (move (cell 16 18) (cell 17 19)) (move (cell 18 19) (cell 17 18))),
  move (move (cell 15 18) (cell 15 17)) (move (cell 16 17) (cell 15 16)),
  move (move (cell 22 16) (move (cell 21 16) (cell 22 17))) (move (move (cell 21 18) (cell 22 19)) (move (cell 23 19) (cell 22 18))),
  move (move (move (cell 24 21) (cell 23 20)) (move (cell 22 20) (cell 23 21))) (move (move (cell 24 24) (cell 24 23)) (move (cell 23 23) (cell 23 22))),
  move (move (move (cell 22 26) (cell 22 25)) (move (cell 22 23) (cell 22 24))) (move (move (cell 24 25) (cell 23 24)) (move (cell 23 26) (cell 23 25))),
  move (move (move (cell 21 23) (cell 21 22)) (move (cell 20 20) (cell 21 21))) (move (move (cell 22 22) (cell 22 21)) (move (cell 21 19) (cell 21 20))),
  move (move (move (cell 20 22) (cell 20 23)) (move (cell 20 25) (cell 20 24))) (move (move (cell 22 27) (cell 21 26)) (move (cell 21 24) (cell 21 25))),
  move (move (cell 20 28) (move (cell 20 26) (cell 20 27))) (move (move (cell 19 24) (cell 19 25)) (move (cell 19 27) (cell 19 26))),
  move (move (move (cell 16 24) (cell 17 25)) (move (cell 17 23) (cell 17 24))) (move (move (cell 18 27) (cell 18 26)) (move (cell 18 24) (cell 18 25))),
  move (move (move (cell 16 23) (cell 16 22)) (move (cell 15 20) (cell 16 21))) (move (move (cell 17 22) (cell 17 21)) (move (cell 16 19) (cell 16 20))),
  move (move (move (cell 19 21) (cell 18 20)) (move (cell 17 20) (cell 18 21))) (move (move (cell 19 22) (cell 19 23)) (move (cell 18 23) (cell 18 22)))]

theorem checked29 : covers 29 113 witness29 = true := by decide +kernel

#print axioms budget17
#print axioms budget22
#print axioms checked17
#print axioms checked22
#print axioms budgetTight
#print axioms keepCycle
#print axioms checked23
#print axioms checked24
#print axioms cleanSide
#print axioms checked29

end Triangle

import Std

/-! The 4,750 lists in §8.13, forms D, E and G, of arXiv:2612.31624v2.
Only the first five endpoints can vary. Positions are one-based. -/
namespace Mismatch

structure Five where
  a : Nat
  b : Nat
  c : Nat
  d : Nat
  e : Nat
deriving DecidableEq, Repr

def target : Five := ⟨100,100,100,6,6⟩

def candidates : List Five :=
  (List.range' 6 95).flatMap fun t =>
    ⟨3,3,100,t,t⟩ :: ⟨100,4,4,t,t⟩ ::
      (List.range' t (101-t)).map fun v => ⟨100,v,v,t,t⟩

/-- A leading sentinel 1 followed by the 100 colors in order. -/
def second : Nat := 11310441010212000200000010000010001111010110010001110010101111111120211211222101012011001111201110023
def third (i : Nat) : Nat := match i with
  | 0 => 10020101301303000013011221332120102101023321232012011013000012220022121211201200002002213032211023112
  | 1 => 10020102010133133110311301201121213221200310200013100030220013203300222200122032213322221101032121202
  | 2 => 10020102032102021010001003221131202001210210210221111302131222010010300100001302210222102032000230222
  | _ => 10020103203210332313032011030312133000202123003031022112121102130110310201031203232011120130213002002

def color (w i : Nat) := (w / 10^(100-i)) % 10
def diff (x y : Nat) : Nat := if x = y then 0 else 1

def response (w : Nat) (s : Five) : Five :=
  let bit := fun i j => diff (color w i) (color w j)
  ⟨bit 1 s.a, bit 2 s.b, bit 3 s.c, bit 4 s.d, bit 5 s.e⟩

def discrepancy (s : Five) : Five :=
  ⟨diff s.a target.a, diff s.b target.b, diff s.c target.c,
    diff s.d target.d, diff s.e target.e⟩

def decode (r : Five) : Five :=
  if r.a = 0 then ⟨1,1,0,r.e,r.e⟩ else ⟨0,r.b,r.b,r.e,r.e⟩

def encode (r : Five) : Nat := 16*r.a + 8*r.b + 4*r.c + 2*r.d + r.e

def record (s : Five) : Nat :=
  let r := response second s
  let u := response (third (2*r.d + r.c)) s
  32 * encode r + encode u

/-- Split by the low ten bits, counting the records at each resulting leaf. -/
def largest : Nat → List Nat → Nat
  | 0, xs => xs.length
  | k+1, xs =>
    let sides := xs.partition (fun j => j.testBit k)
    max (largest k sides.1) (largest k sides.2)

set_option maxRecDepth 100000
set_option maxHeartbeats 8000000

theorem settles : candidates.length = 4750 ∧
    candidates.all (fun s => decide (decode (response second s) = discrepancy s)) = true := by
  decide +kernel

theorem optimum : largest 10 (candidates.map record) = 125 := by
  decide +kernel

end Mismatch

#print axioms Mismatch.settles
#print axioms Mismatch.optimum

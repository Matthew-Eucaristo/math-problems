import Std

namespace SmallRows

-- Base 2^19. A digit with index 13*n + 6 + j corresponds to a choice
-- of n items with total weight j. Here each of the three counts is ≤ 6.
def base : Nat := 524288
def pack (a b c : Nat) :=
  base^6 * (1+base^13)^a * (1+base^12)^b * (1+base^14)^c

def checkLine : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | d+1, left, rest =>
    let mid := rest % base
    let tail := rest / base
    decide (left * (tail % base) ≤ mid * mid) && checkLine d mid tail

def checkRows : Nat → Nat → Bool
  | 0, _ => true
  | n+1, x =>
    checkLine 13 0 (x % base^13) && checkRows n (x / base^13)

def slab (a : Nat) : Bool :=
  (List.range (a+1)).all fun b =>
    (List.range (a+1)).all fun c => checkRows (a+b+c+1) (pack a b c)

set_option maxHeartbeats 4000000
set_option maxRecDepth 8192

theorem small : (List.range 7).all slab = true := by decide +kernel

#print axioms small
end SmallRows

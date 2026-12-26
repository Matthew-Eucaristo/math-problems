import Std

namespace OrderCounts

-- k! times the entry polynomial. Shift forward to avoid truncated subtraction.
def p3 (n : Int) := n*(n-1)*(n-2)*(n^3-5*n-6)
def p4 (n : Int) := n*(n-1)*(n-2)*(n-3)*(n^4+2*n^3-5*n^2-22*n-30)
def p5 (n : Int) := n*(n-1)*(n-2)*(n-3)*(n^6+n^5-15*n^4-45*n^3-4*n^2+326*n+900)

set_option maxHeartbeats 3000000

theorem diff3 (n : Int) :
    p3 (n+7) - 7*p3 (n+6) + 21*p3 (n+5) - 35*p3 (n+4)
    + 35*p3 (n+3) - 21*p3 (n+2) + 7*p3 (n+1) - p3 n = 0 := by
  unfold p3
  grind

#print axioms diff3

theorem diff4 (n : Int) :
    p4 (n+9) - 9*p4 (n+8) + 36*p4 (n+7) - 84*p4 (n+6)
    + 126*p4 (n+5) - 126*p4 (n+4) + 84*p4 (n+3) - 36*p4 (n+2)
    + 9*p4 (n+1) - p4 n = 0 := by
  unfold p4
  grind

#print axioms diff4

theorem diff5 (n : Int) :
    p5 (n+11) - 11*p5 (n+10) + 55*p5 (n+9) - 165*p5 (n+8)
    + 330*p5 (n+7) - 462*p5 (n+6) + 462*p5 (n+5) - 330*p5 (n+4)
    + 165*p5 (n+3) - 55*p5 (n+2) + 11*p5 (n+1) - p5 n = 0 := by
  unfold p5
  grind

#print axioms diff5
end OrderCounts

import Std
namespace Cylinder
-- Any cell-weight certificate can be translated and summed over all columns.
-- The coefficients are the multiplicities of the ten or fourteen legal profiles.
theorem five (a b c d e f g h i j : Int) (cap : Int)
    (h0 : 1*h + 1*i + 2*j ≤ cap)
    (h1 : 2*g + 2*h + 2*i + 2*j ≤ cap)
    (h2 : 1*f + 2*g + 1*h + 2*i + 2*j ≤ cap)
    (h3 : 2*e + 2*f + 1*g + 2*h ≤ cap)
    (h4 : 2*e + 2*f + 1*g + 2*h + 1*i ≤ cap)
    (h5 : 1*b + 2*c + 1*d + 2*e + 2*f ≤ cap)
    (h6 : 2*a + 1*b + 1*c ≤ cap)
    (h7 : 2*a + 1*b + 2*c + 2*d ≤ cap)
    (h8 : 2*a + 2*b + 1*c + 2*d + 1*e ≤ cap)
    (h9 : 2*a + 3*b + 1*c ≤ cap)
    : 44 * (a + b + c + d + e + f + g + h + i + j) ≤ 60 * cap := by
  have h := Int.mul_le_mul_of_nonneg_left h0 (by decide : (0:Int) ≤ 4)
  have h := Int.add_le_add h (Int.mul_le_mul_of_nonneg_left h1 (by decide : (0:Int) ≤ 6))
  have h := Int.add_le_add h (Int.mul_le_mul_of_nonneg_left h2 (by decide : (0:Int) ≤ 12))
  have h := Int.add_le_add h (Int.mul_le_mul_of_nonneg_left h3 (by decide : (0:Int) ≤ 4))
  have h := Int.add_le_add h (Int.mul_le_mul_of_nonneg_left h4 (by decide : (0:Int) ≤ 4))
  have h := Int.add_le_add h (Int.mul_le_mul_of_nonneg_left h5 (by decide : (0:Int) ≤ 8))
  have h := Int.add_le_add h (Int.mul_le_mul_of_nonneg_left h6 (by decide : (0:Int) ≤ 3))
  have h := Int.add_le_add h (Int.mul_le_mul_of_nonneg_left h7 (by decide : (0:Int) ≤ 6))
  have h := Int.add_le_add h (Int.mul_le_mul_of_nonneg_left h8 (by decide : (0:Int) ≤ 12))
  have h := Int.add_le_add h (Int.mul_le_mul_of_nonneg_left h9 (by decide : (0:Int) ≤ 1))
  omega

theorem seven (a b c d e f g h i j k l m n : Int) (cap : Int)
    (h0 : 1*l + 3*m + 2*n ≤ cap)
    (h1 : 2*k + 2*l + 1*m + 2*n ≤ cap)
    (h2 : 2*k + 2*l + 2*m + 2*n ≤ cap)
    (h3 : 1*j + 2*k + 1*l + 2*m + 2*n ≤ cap)
    (h4 : 2*i + 2*j + 1*k + 2*l + 1*m ≤ cap)
    (h5 : 2*g + 2*h + 2*i + 2*j ≤ cap)
    (h6 : 1*f + 2*g + 1*h + 2*i + 2*j ≤ cap)
    (h7 : 2*e + 2*f + 1*g + 2*h + 1*i ≤ cap)
    (h8 : 2*e + 2*f + 2*g + 2*h ≤ cap)
    (h9 : 1*b + 2*c + 1*d + 2*e + 2*f ≤ cap)
    (h10 : 2*a + 1*b + 2*c + 2*d ≤ cap)
    (h11 : 2*a + 2*b + 1*c + 2*d + 1*e ≤ cap)
    (h12 : 2*a + 2*b + 2*c + 2*d ≤ cap)
    (h13 : 2*a + 3*b + 1*c ≤ cap)
    : 34 * (a + b + c + d + e + f + g + h + i + j + k + l + m + n) ≤ 62 * cap := by
  have h := Int.mul_le_mul_of_nonneg_left h0 (by decide : (0:Int) ≤ 2)
  have h := Int.add_le_add h (Int.mul_le_mul_of_nonneg_left h1 (by decide : (0:Int) ≤ 6))
  have h := Int.add_le_add h (Int.mul_le_mul_of_nonneg_left h2 (by decide : (0:Int) ≤ 3))
  have h := Int.add_le_add h (Int.mul_le_mul_of_nonneg_left h3 (by decide : (0:Int) ≤ 6))
  have h := Int.add_le_add h (Int.mul_le_mul_of_nonneg_left h4 (by decide : (0:Int) ≤ 4))
  have h := Int.add_le_add h (Int.mul_le_mul_of_nonneg_left h5 (by decide : (0:Int) ≤ 4))
  have h := Int.add_le_add h (Int.mul_le_mul_of_nonneg_left h6 (by decide : (0:Int) ≤ 6))
  have h := Int.add_le_add h (Int.mul_le_mul_of_nonneg_left h7 (by decide : (0:Int) ≤ 6))
  have h := Int.add_le_add h (Int.mul_le_mul_of_nonneg_left h8 (by decide : (0:Int) ≤ 4))
  have h := Int.add_le_add h (Int.mul_le_mul_of_nonneg_left h9 (by decide : (0:Int) ≤ 4))
  have h := Int.add_le_add h (Int.mul_le_mul_of_nonneg_left h10 (by decide : (0:Int) ≤ 6))
  have h := Int.add_le_add h (Int.mul_le_mul_of_nonneg_left h11 (by decide : (0:Int) ≤ 6))
  have h := Int.add_le_add h (Int.mul_le_mul_of_nonneg_left h12 (by decide : (0:Int) ≤ 3))
  have h := Int.add_le_add h (Int.mul_le_mul_of_nonneg_left h13 (by decide : (0:Int) ≤ 2))
  omega

#print axioms five
#print axioms seven
end Cylinder

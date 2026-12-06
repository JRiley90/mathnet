-- MATHNET Lean test: core Lean only, no Mathlib
-- Simple well-known elementary results

-- 1. Basic arithmetic
theorem two_plus_two : 2 + 2 = 4 := rfl

-- 2. A small number-theory fact: 3 divides 12
theorem three_dvd_twelve : 3 ∣ 12 := by decide

-- 3. Commutativity instance check
theorem add_comm_example (a b : Nat) : a + b = b + a := Nat.add_comm a b

-- 4. Sum of first n naturals (Gauss), small case
theorem sum_first_three : 1 + 2 + 3 = 6 := rfl

#check two_plus_two
#check three_dvd_twelve

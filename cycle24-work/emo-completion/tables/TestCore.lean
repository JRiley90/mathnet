theorem t1 (n : Nat) (h : n < 3) : n ≤ 2 := by omega
theorem t2 (h : ∃ x : Nat, x = 1) : True := by obtain ⟨x, hx⟩ := h; trivial
theorem t3 (b : Bool) : (if b then 1 else 2) = (if b then 1 else 2) := by split_ifs <;> rfl
theorem t4 (n : Nat) (h : n < 3) : n = 0 ∨ n = 1 ∨ n = 2 := by interval_cases n <;> simp
theorem t5 : (2:Nat) < 4 := by norm_num

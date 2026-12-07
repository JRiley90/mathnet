import Mathlib.Tactic
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Analysis.InnerProductSpace.Orthogonal
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Analysis.Real.Sqrt

example : (2 : ℝ) + 2 = 4 := by norm_num
example (x : ℝ) (hx : 0 ≤ x) : Real.sqrt x ≤ 2 ↔ x ≤ 4 := by
  rw [Real.sqrt_le_iff]; constructor
  · rintro ⟨-, h⟩; simpa using h
  · intro h; exact ⟨by norm_num, by simpa using h⟩
#check @real_inner_self_eq_norm_sq
#check @abs_real_inner_le_norm
#check @EuclideanSpace.inner_single_left
#check @Matrix.trace_one
#check @Submodule.mem_orthogonal
#check @Real.sqrt_mul
#check @Finset.exists_max_image

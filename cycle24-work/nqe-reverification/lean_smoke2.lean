import Mathlib.Tactic
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Analysis.InnerProductSpace.Orthogonal
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Analysis.Real.Sqrt

-- bridge test 1: real inner product on a complex IP space?
example (x y : EuclideanSpace ℂ (Fin 3)) : ⟪x, y⟫_ℝ = (⟪x, y⟫_ℂ).re := by
  exact?
#synth InnerProductSpace ℝ (EuclideanSpace ℂ (Fin 3))
#check @EuclideanSpace.inner_eq_star_dotProduct
#check @PiLp.single_apply
#check @EuclideanSpace.single_apply
#check @Complex.mul_conj
#check @Complex.normSq_apply
#check @inner_self_eq_zero
#check @Finset.exists_smaller_set
#check @Matrix.trace_smul
#check @Real.eq_sqrt
#check @List.finRange_add
#check @Finset.val_union

import Mathlib.GroupTheory.Coset.Card
import Mathlib.LinearAlgebra.Matrix.Charpoly.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
example {α : Type*} [Group α] (s : Subgroup α) : Nat.card s ∣ Nat.card α := by trace_state; exact Subgroup.card_subgroup_dvd_card s
example {R n : Type*} [CommRing R] [DecidableEq n] [Fintype n] (M : Matrix n n R) : Polynomial.aeval M M.charpoly = 0 := by trace_state; exact Matrix.aeval_self_charpoly M
example {K V V₂ : Type} [Ring K] [HasRankNullity.{0,0} K] [StrongRankCondition K] [AddCommGroup V] [Module K V] [AddCommGroup V₂] [Module K V₂] [Module.Finite K V] (f : V →ₗ[K] V₂) : Module.finrank K (LinearMap.range f) + Module.finrank K (LinearMap.ker f) = Module.finrank K V := by trace_state; exact LinearMap.finrank_range_add_finrank_ker f

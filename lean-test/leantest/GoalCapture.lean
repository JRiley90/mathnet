import Mathlib.NumberTheory.LegendreSymbol.QuadraticReciprocity
import Mathlib.NumberTheory.SumTwoSquares
import Mathlib.NumberTheory.SumFourSquares
import Mathlib.NumberTheory.FLT.Four
import Mathlib.Analysis.Calculus.Taylor
import Mathlib.Analysis.SpecialFunctions.Complex.LogBounds
import Mathlib.Topology.UniformSpace.HeineCantor
import Mathlib.Topology.MetricSpace.Contracting
example {p q : ℕ} [Fact (Nat.Prime p)] [Fact (Nat.Prime q)] (hp:p≠2)(hq:q≠2)(h:p≠q) : legendreSym q ↑p * legendreSym p ↑q = (-1)^(p/2*(q/2)) := by trace_state; exact legendreSym.quadratic_reciprocity hp hq h
example {n:ℕ} : (∃ x y, n=x^2+y^2) ↔ ∀ q ∈ n.primeFactors, q%4=3 → Even (padicValNat q n) := by trace_state; exact Nat.eq_sq_add_sq_iff
example (n:ℕ) : ∃ a b c d, a^2+b^2+c^2+d^2=n := by trace_state; exact Nat.sum_four_squares n
example : FermatLastTheoremFor 4 := by trace_state; exact fermatLastTheoremFour
example {f:ℝ→ℝ}{x x₀:ℝ}{n:ℕ}(h:x₀≠x)(h1:ContDiffOn ℝ (↑n) f (Set.uIcc x₀ x))(h2:DifferentiableOn ℝ (iteratedDerivWithin n f (Set.uIcc x₀ x)) (Set.uIoo x₀ x)) : ∃ x' ∈ Set.uIoo x₀ x, f x - taylorWithinEval f n (Set.uIcc x₀ x) x₀ x = iteratedDerivWithin (n+1) f (Set.uIcc x₀ x) x' * (x-x₀)^(n+1)/↑(n+1).factorial := by trace_state; exact taylor_mean_remainder_lagrange h h1 h2
example (t:ℝ) : Filter.Tendsto (fun (n:ℕ) => (1+t/↑n)^n) Filter.atTop (nhds (Real.exp t)) := by trace_state; exact Real.tendsto_one_add_div_pow_exp t
example {α β}[UniformSpace α][UniformSpace β]{s:Set α}{f:α→β}(hs:IsCompact s)(hf:ContinuousOn f s) : UniformContinuousOn f s := by trace_state; exact hs.uniformContinuousOn_of_continuous hf
example {α}[EMetricSpace α]{K:NNReal}{f:α→α}[CompleteSpace α](h:ContractingWith K f)(x:α)(hx:edist x (f x)≠⊤) : ∃ y, Function.IsFixedPt f y ∧ Filter.Tendsto (fun n=>f^[n] x) Filter.atTop (nhds y) ∧ ∀ n, edist (f^[n] x) y ≤ edist x (f x)*↑K^n/(1-↑K) := by trace_state; exact h.exists_fixedPoint x hx

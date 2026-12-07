import Mathlib.NumberTheory.Real.Irrational
import Mathlib.Analysis.Calculus.LocalExtr.Rolle
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Topology.Order.Basic
import Mathlib.Topology.Order.Compact

example {p : ℕ} (hp : Nat.Prime p) : Irrational (√p) := hp.irrational_sqrt
example {n : ℕ} (hn : ¬IsSquare n) : Irrational (√n) := irrational_sqrt_natCast_iff.mpr hn

example {f f' : ℝ → ℝ} {a b : ℝ} (hab : a < b) (hfc : ContinuousOn f (Set.Icc a b))
    (hfI : f a = f b) (hff' : ∀ x ∈ Set.Ioo a b, HasDerivAt f (f' x) x) :
    ∃ c ∈ Set.Ioo a b, f' c = 0 :=
  exists_hasDerivAt_eq_zero hab hfc hfI hff'
example {f : ℝ → ℝ} {a b : ℝ} (hab : a < b) (hfc : ContinuousOn f (Set.Icc a b))
    (hfI : f a = f b) : ∃ c ∈ Set.Ioo a b, deriv f c = 0 :=
  exists_deriv_eq_zero hab hfc hfI

example {f f' : ℝ → ℝ} {a b : ℝ} (hab : a < b) (hfc : ContinuousOn f (Set.Icc a b))
    (hff' : ∀ x ∈ Set.Ioo a b, HasDerivAt f (f' x) x) :
    ∃ c ∈ Set.Ioo a b, f' c = (f b - f a) / (b - a) :=
  exists_hasDerivAt_eq_slope f f' hab hfc hff'
example {f : ℝ → ℝ} {a b : ℝ} (hab : a < b) (hfc : ContinuousOn f (Set.Icc a b))
    (hfd : DifferentiableOn ℝ f (Set.Ioo a b)) :
    ∃ c ∈ Set.Ioo a b, deriv f c = (f b - f a) / (b - a) :=
  exists_deriv_eq_slope f hab hfc hfd

example {f g h : ℕ → ℝ} {L : ℝ} (hg : Filter.Tendsto g Filter.atTop (nhds L))
    (hh : Filter.Tendsto h Filter.atTop (nhds L)) (hgf : ∀ n, g n ≤ f n)
    (hfh : ∀ n, f n ≤ h n) :
    Filter.Tendsto f Filter.atTop (nhds L) :=
  tendsto_of_tendsto_of_tendsto_of_le_of_le hg hh hgf hfh
example {f g h : ℕ → ℝ} {L : ℝ} (hg : Filter.Tendsto g Filter.atTop (nhds L))
    (hh : Filter.Tendsto h Filter.atTop (nhds L)) (hgf : ∀ᶠ n in Filter.atTop, g n ≤ f n)
    (hfh : ∀ᶠ n in Filter.atTop, f n ≤ h n) :
    Filter.Tendsto f Filter.atTop (nhds L) :=
  tendsto_of_tendsto_of_tendsto_of_le_of_le' hg hh hgf hfh

example {f : ℝ → ℝ} {a b : ℝ} (hab : a ≤ b) (hf : ContinuousOn f (Set.Icc a b)) :
    (∃ x ∈ Set.Icc a b, IsMaxOn f (Set.Icc a b) x) ∧
    (∃ x ∈ Set.Icc a b, IsMinOn f (Set.Icc a b) x) :=
  ⟨isCompact_Icc.exists_isMaxOn (Set.nonempty_Icc.2 hab) hf,
   isCompact_Icc.exists_isMinOn (Set.nonempty_Icc.2 hab) hf⟩

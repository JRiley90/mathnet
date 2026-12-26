-- MATHNET Dimension 3 (strong path): Lean verification of classical theorems
-- (v42: 24 world theorems MN-THM-000064..000087 added 21 Dec 2026 —
-- Jensen/Hölder/Minkowski/Bessel/spectral/Hall/inclusion-exclusion/
-- Möbius/handshaking/Young/law of cosines/Gauss lemma/det-mul/
-- De Moivre/Bayes/Markov/Chebyshev/Liouville/Eisenstein/Vieta/
-- orbit-stabilizer/Burnside/Sylow I/Abel summation;
-- (Cycle 24 Increment 4: Prime Number Theorem + Dirichlet's theorem on
-- primes in arithmetic progressions added 8 Dec 2026;
-- Cycle 24 Increment 3: Batch A six — FTC, Euler product, Basel,
-- Σ1/p divergence, Chebyshev bounds, Bertrand;
-- Cycle 23: Irrationality of √p, Rolle's Theorem, Mean Value Theorem,
-- Squeeze Theorem and Extreme Value Theorem added 6 Dec 2026;
-- Cycle 22: Well-Ordering Principle, Division Algorithm, Completeness of
-- the Reals, Archimedean Property and Bolzano–Weierstrass;
-- Cycle 21, Wave 3: Wilson, Chinese Remainder, Euler totient, Rational Root,
-- Cauchy–Schwarz.)
-- Project: leantest, Mathlib v4.36.0 (rev fc4f59e577feb1a4956671bc04ac18aaaf8cd842)
-- Each `example` below is proved by `exact` applied to the exact Mathlib
-- declaration named in the comment, so the Lean kernel must resolve and
-- type-check that declaration for the file to compile.
-- Boundary (recorded 5 Dec 2026, Gemini cross-check): this run type-checks
-- locally against the Mathlib v4.36.0 pre-built .olean cache (exit 0). It
-- does NOT recompile Mathlib proofs from source. Axiom cleanliness is
-- checked below with `#print axioms` (expected: only the standard axioms
-- propext, Classical.choice, Quot.sound).

-- Narrow imports: only the modules that declare the theorems used
-- (plus their transitive dependencies). `import Mathlib` was tried first
-- but loading the whole library's oleans on this VM was too slow
-- (>14 min, still loading); the verification below is identical in
-- strength — the kernel still checks each `example` against the exact
-- Mathlib declaration named in its comment.
import Mathlib.Algebra.Order.Ring.Pow
import Mathlib.Geometry.Euclidean.BritishFlag
import Mathlib.LinearAlgebra.AffineSpace.Ceva
import Mathlib.NumberTheory.LegendreSymbol.Basic
import Mathlib.Geometry.Euclidean.Volume.Triangle
import Mathlib.Geometry.Euclidean.Sphere.Ptolemy
import Mathlib.Data.Nat.PrimeFin
import Mathlib.Data.Nat.Prime.Defs
import Mathlib.Data.Nat.Factors
import Mathlib.Data.Int.GCD
import Mathlib.FieldTheory.Finite.Basic
import Mathlib.NumberTheory.Real.Irrational
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Geometry.Euclidean.Angle.Unoriented.RightAngle
import Mathlib.Geometry.Euclidean.Triangle
import Mathlib.Algebra.Field.GeomSum
import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Logic.Function.Basic
import Mathlib.Analysis.PSeries
import Mathlib.Analysis.MeanInequalities
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.NumberTheory.Wilson
import Mathlib.Data.ZMod.Basic
import Mathlib.RingTheory.Polynomial.RationalRoot
import Mathlib.Data.Nat.Find
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Topology.MetricSpace.Sequences
import Mathlib.Analysis.Calculus.LocalExtr.Rolle
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Topology.Order.Basic
import Mathlib.Topology.Order.Compact
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.NumberTheory.EulerProduct.DirichletLSeries
import Mathlib.NumberTheory.ZetaValues
import Mathlib.NumberTheory.SumPrimeReciprocals
import Mathlib.NumberTheory.Chebyshev
import Mathlib.NumberTheory.Bertrand
import Mathlib.NumberTheory.LSeries.WeakPNT
import Mathlib.NumberTheory.LSeries.PrimesInAP
import Mathlib.NumberTheory.LegendreSymbol.QuadraticReciprocity
import Mathlib.NumberTheory.SumTwoSquares
import Mathlib.NumberTheory.SumFourSquares
import Mathlib.NumberTheory.FLT.Four
import Mathlib.Analysis.Calculus.Taylor
import Mathlib.Analysis.SpecialFunctions.Complex.LogBounds
import Mathlib.Topology.UniformSpace.HeineCantor
import Mathlib.Topology.MetricSpace.Contracting
-- Batch C imports
import Mathlib.GroupTheory.Coset.Card
import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.LinearAlgebra.Matrix.Charpoly.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.SetTheory.Cardinal.SchroederBernstein
import Mathlib.Geometry.Euclidean.Angle.Sphere
import Mathlib.Algebra.BigOperators.Module
import Mathlib.Analysis.Complex.Liouville
import Mathlib.Analysis.Complex.Trigonometric
import Mathlib.Analysis.Convex.Jensen
import Mathlib.Analysis.InnerProductSpace.Orthonormal
import Mathlib.Analysis.Matrix.Spectrum
import Mathlib.Combinatorics.Enumerative.InclusionExclusion
import Mathlib.Combinatorics.Hall.Basic
import Mathlib.Combinatorics.SimpleGraph.DegreeSum
import Mathlib.GroupTheory.GroupAction.Quotient
import Mathlib.GroupTheory.Sylow
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.NumberTheory.ArithmeticFunction.Moebius
import Mathlib.Probability.ConditionalProbability
import Mathlib.Probability.Moments.Variance
import Mathlib.RingTheory.Polynomial.Content
import Mathlib.RingTheory.Polynomial.Eisenstein.Criterion
import Mathlib.RingTheory.Polynomial.Vieta
-- v45 Core-12 imports (MN-THM-000088..000099)
import Mathlib.Computability.Halting
import Mathlib.FieldTheory.AbelRuffini
import Mathlib.FieldTheory.Galois.Basic
import Mathlib.Probability.CentralLimitTheorem
import Mathlib.Probability.StrongLaw
import Mathlib.Analysis.Normed.Module.HahnBanach
import Mathlib.Topology.ContinuousMap.StoneWeierstrass
import Mathlib.Topology.Compactness.Compact
import Mathlib.Analysis.Complex.CauchyIntegral
import Mathlib.Analysis.SpecialFunctions.Stirling
import Mathlib.Analysis.Real.Pi.Irrational
import Mathlib.MeasureTheory.Group.GeometryOfNumbers
import Mathlib.FieldTheory.Galois.Notation

open Finset

/-- 1. Infinitely many primes.
    Mathlib declaration: `Nat.infinite_setOfPred_prime`
    Source: Mathlib/Data/Nat/PrimeFin.lean, line 27 (verified 5 Dec 2026
    against rev fc4f59e; `Nat.infinite_setOf_prime` is a deprecated alias
    of it, line 30, since 2026-07-09.) -/
example : { p : ℕ | Nat.Prime p }.Infinite := Nat.infinite_setOfPred_prime

/-- 2. Irrationality of √2.
    Mathlib declaration: `irrational_sqrt_two`
    Source: Mathlib/NumberTheory/Real/Irrational.lean, line 139 (verified
    5 Dec 2026 against rev fc4f59e). -/
example : Irrational (Real.sqrt 2) := irrational_sqrt_two

/-- 3. Gauss sum, 1 + 2 + ... + n = n * (n + 1) / 2, direct form.
    Mathlib declaration: `Finset.sum_range_id`
    Source: Mathlib/Algebra/BigOperators/Intervals.lean, line 185 (verified
    5 Dec 2026 against rev fc4f59e). Applied at (n + 1) this is exactly
    ∑ i ∈ range (n+1), i = (n+1) * n / 2.
    (The doubled form `Finset.sum_range_id_mul_two`, same file line 175,
    states (∑ i ∈ range n, i) * 2 = n * (n - 1); it is NOT the /2 form.) -/
example (n : ℕ) : (∑ i ∈ Finset.range (n + 1), i) = (n + 1) * n / 2 :=
  Finset.sum_range_id (n + 1)

/-- 4a. Pythagoras, geometric iff form: for three points in a real
    Euclidean affine space, the squared distance from p₁ to p₃ equals the
    sum of the squared distances p₁–p₂ and p₃–p₂ exactly when the angle
    at p₂ is a right angle (π/2).
    Mathlib declaration:
    `EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two`
    Source: Mathlib/Geometry/Euclidean/Angle/Unoriented/RightAngle.lean,
    line 326 (verified 5 Dec 2026 against rev fc4f59e). -/
example {V P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [MetricSpace P] [NormedAddTorsor V P] (p₁ p₂ p₃ : P) :
    dist p₁ p₃ * dist p₁ p₃ = dist p₁ p₂ * dist p₁ p₂ + dist p₃ p₂ * dist p₃ p₂ ↔
      EuclideanGeometry.angle p₁ p₂ p₃ = Real.pi / 2 :=
  EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two p₁ p₂ p₃

/-- 4b. Pythagoras, vector inner-product form (one-way): for orthogonal
    vectors x y, ‖x + y‖² = ‖x‖² + ‖y‖².
    Mathlib declaration: `norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero`
    Source: Mathlib/Analysis/InnerProductSpace/Basic.lean, line 579
    (verified 5 Dec 2026 against rev fc4f59e; doc comment in Mathlib:
    "Pythagorean theorem, vector inner product form.")
    (Note: Mathlib states the hypothesis with the scoped notation `⟪x, y⟫`;
    that notation is scoped to Real/Complex inner-product spaces, so the
    hypothesis is written here as `inner 𝕜 x y = 0`, the same term.) -/
example {𝕜 E : Type*} [RCLike 𝕜] [SeminormedAddCommGroup E] [InnerProductSpace 𝕜 E]
    (x y : E) (h : inner 𝕜 x y = 0) :
    ‖x + y‖ * ‖x + y‖ = ‖x‖ * ‖x‖ + ‖y‖ * ‖y‖ :=
  norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero x y h

/-- 5. Fundamental theorem of arithmetic (unique prime factorisation):
    any list of primes multiplying to n is a permutation of n's own
    prime-factor list — so every whole number factors into primes in
    exactly one way, up to order.
    Mathlib declaration: `Nat.primeFactorsList_unique`
    Source: Mathlib/Data/Nat/Factors.lean, line 168 (verified
    6 Dec 2026 against rev fc4f59e; the doc comment above it reads
    "**Fundamental theorem of arithmetic**").
    (The statement is written with `List.Perm` spelled out: `~` is
    the same relation, but the explicit form leaves no notation
    to resolve.) -/
example {n : ℕ} {l : List ℕ} (h₁ : List.prod l = n)
    (h₂ : ∀ p ∈ l, Nat.Prime p) :
    List.Perm l (Nat.primeFactorsList n) :=
  Nat.primeFactorsList_unique h₁ h₂

/-- 6. Euclid's lemma (Elements VII.30): if a prime divides a product,
    it divides one of the factors — the key step in the uniqueness
    proof of the fundamental theorem of arithmetic.
    Mathlib declaration: `Nat.Prime.dvd_mul`
    Source: Mathlib/Data/Nat/Prime/Defs.lean, line 424 (verified
    6 Dec 2026 against rev fc4f59e; no doc comment directly above it —
    the theorem follows `Prime.coprime_iff_not_dvd` with a blank line).
    (The declaration is an iff; `.1` is the forward direction — the
    lemma as Euclid states it.) -/
example {p m n : ℕ} (pp : Nat.Prime p) (h : p ∣ m * n) :
    p ∣ m ∨ p ∣ n :=
  (Nat.Prime.dvd_mul pp).1 h

/-- 7. Bézout's identity: for any two integers, their greatest common
    divisor is an integer combination of them — there are integers x
    and y with a*x + b*y = gcd(a, b). The key step in the Bézout
    proof of Euclid's lemma (if p does not divide a, then gcd(p,a)=1,
    so Bézout gives xp + ya = 1, and multiplying by b shows p divides
    b); also the classical route to solving linear Diophantine
    equations.
    Mathlib declaration: `Int.gcd_eq_gcd_ab`
    Source: Mathlib/Data/Int/GCD.lean, line 172 (verified
    6 Dec 2026 against rev fc4f59e; the doc comment above it reads
    "**Bézout's lemma**"). The declaration is stated for all integers
    (∀ x y : ℤ); the Nat form is `Nat.gcd_eq_gcd_ab`, same file
    line 124. -/
example (x y : ℤ) : (Int.gcd x y : ℤ) = x * Int.gcdA x y + y * Int.gcdB x y :=
  Int.gcd_eq_gcd_ab x y

/-- 8. Fermat's little theorem: for a prime p and a nonzero a : ZMod p,
    a^(p - 1) = 1 — the residues 1..p-1 permuted by multiplication by a,
    so their product is (p-1)! on both sides and cancelling (p-1)!
    (coprime to p) leaves a^(p-1) = 1. The key step is that the
    residues are distinct mod p, which uses Euclid's lemma
    (MN-THM-000006): p ∣ a(x−y) with p ∤ a forces p ∣ (x−y).
    Mathlib declaration: `ZMod.pow_card_sub_one_eq_one`
    Source: Mathlib/FieldTheory/Finite/Basic.lean, line 579 (verified
    6 Dec 2026 against rev fc4f59e; the doc comment above it reads
    "**Fermat's Little Theorem**"). The companion `ZMod.pow_card`,
    same file line 556, is the corollary form x^p = x ("A variation
    on Fermat's little theorem") — NOT the declaration used; and
    `FiniteField.pow_card_sub_one_eq_one`, same file line 218, is the
    general finite-field version, not the ZMod statement. -/
example (p : ℕ) [Fact p.Prime] (a : ZMod p) (ha : a ≠ 0) : a ^ (p - 1) = 1 :=
  ZMod.pow_card_sub_one_eq_one ha

/- Sum of Angles of a Triangle (MN-THM-000009, Euclid I.32): the three
    interior angles of a triangle sum to a straight angle (π). The
    statement below is the Mathlib form with the non-degeneracy
    hypothesis p₂ ≠ p₁ (NOT p₂ ≠ p₃ — verified 6 Dec 2026 against
    rev fc4f59e; the binders are {p₁ p₂ : P} (p₃ : P) (h : p₂ ≠ p₁)).
    Mathlib declaration: `EuclideanGeometry.angle_add_angle_add_angle_eq_pi`
    Source: Mathlib/Geometry/Euclidean/Triangle.lean, line 315 (verified
    6 Dec 2026 against rev fc4f59e; doc comment: "The **sum of the angles
    of a triangle** (possibly degenerate, where two given vertices are
    distinct), angle-at-point."). No `Fact (finrank = 2)` is needed —
    that is only in the Orientation section of the file. -/
example {V : Type*} {P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [MetricSpace P] [NormedAddTorsor V P]
    (p₁ p₂ p₃ : P) (h : p₂ ≠ p₁) :
    EuclideanGeometry.angle p₁ p₂ p₃ + EuclideanGeometry.angle p₂ p₃ p₁
      + EuclideanGeometry.angle p₃ p₁ p₂ = Real.pi :=
  EuclideanGeometry.angle_add_angle_add_angle_eq_pi p₃ h

/- Sum of a Geometric Series (MN-THM-000010, Euclid IX.35): the finite
    partial sum 1 + x + x² + … + xⁿ⁻¹ equals (xⁿ − 1) / (x − 1) for
    x ≠ 1. The companion `geom_sum_mul` (Mathlib/Algebra/Ring/GeomSum.lean,
    line 233) is the multiplied-out form and a `lemma`, not a theorem —
    `geom_sum_eq` is the primary declaration because it states the
    classical closed form directly.
    Mathlib declaration: `geom_sum_eq`
    Source: Mathlib/Algebra/Field/GeomSum.lean, line 43 (verified
    6 Dec 2026 against rev fc4f59e; variables {K : Type*} [DivisionRing K]
    {x y : K}, statement `∑ i ∈ range n, x ^ i = (x ^ n - 1) / (x - 1)`
    with h : x ≠ 1). -/
example {K : Type*} [DivisionRing K] (x : K) (hx : x ≠ 1) (n : ℕ) :
    ∑ i ∈ Finset.range n, x ^ i = (x ^ n - 1) / (x - 1) :=
  geom_sum_eq hx n

/- Pigeonhole Principle, finite form (MN-THM-000011): if there are more
    pigeons than pigeonholes — a map f : α → β with Fintype.card β <
    Fintype.card α — then two distinct pigeons share a hole: ∃ x y,
    x ≠ y ∧ f x = f y.
    Mathlib declaration: `Fintype.exists_ne_map_eq_of_card_lt`
    Source: Mathlib/Data/Fintype/Pigeonhole.lean, line 47 (verified
    6 Dec 2026 against rev fc4f59e; doc comment: "The pigeonhole
    principle for finitely many pigeons and pigeonholes."). The
    declaration's variables are [Fintype α] [Fintype β] and the card
    comparison is `Fintype.card β < Fintype.card α` (holes < pigeons). -/
example {α β : Type*} [Fintype α] [Fintype β] (f : α → β)
    (h : Fintype.card β < Fintype.card α) :
    ∃ x y, x ≠ y ∧ f x = f y :=
  Fintype.exists_ne_map_eq_of_card_lt f h

/- Binomial Theorem (MN-THM-000012): (x + y) ^ n expands to the sum
    over m = 0..n of x ^ m * y ^ (n - m) * (n choose m).
    Mathlib declaration: `add_pow`
    Source: Mathlib/Data/Nat/Choose/Sum.lean, line 76 (verified
    6 Dec 2026 against rev fc4f59e; doc comment: "The **binomial
    theorem**"). The declaration is stated for [CommSemiring R] with
    the sum over `range (n + 1)` (Finset.range, via `open Finset` in
    that file) and the coefficient written `n.choose m` (Nat.choose,
    coerced into R). NOT `Commute.add_pow` (same file, line 34 — the
    commuting-elements form) and NOT `add_pow'` (line 68). -/
example {R : Type*} [CommSemiring R] (x y : R) (n : ℕ) :
    (x + y) ^ n = ∑ m ∈ Finset.range (n + 1), x ^ m * y ^ (n - m) * n.choose m :=
  add_pow x y n

/- Cantor's Theorem (MN-THM-000013): no function from a set α to its
    power set Set α is surjective — the diagonal set
    {x | x ∉ f x} is missed by every f.
    Mathlib declaration: `Function.cantor_surjective`
    Source: Mathlib/Logic/Function/Basic.lean, line 374 (verified
    6 Dec 2026 against rev fc4f59e; doc comment: "**Cantor's diagonal
    argument** implies that there are no surjective functions from α
    to Set α."). The declaration sits in `namespace Function`, so the
    full name is `Function.cantor_surjective` and its statement is
    ¬Surjective f for f : α → Set α. -/
example {α : Type*} (f : α → Set α) : ¬ Function.Surjective f :=
  Function.cantor_surjective f

/- Divergence of the Harmonic Series (MN-THM-000014): the harmonic
    series ∑ 1/n does not converge — its partial sums grow without
    bound even though the terms tend to 0.
    Mathlib declaration: `Real.not_summable_one_div_natCast`
    Source: Mathlib/Analysis/PSeries.lean, line 355 (verified
    6 Dec 2026 against rev fc4f59e; doc comment: "Harmonic series
    is not unconditionally summable."). The companion
    `Real.tendsto_sum_range_one_div_nat_succ_atTop`, same file
    line 359 (doc comment: "**Divergence of the Harmonic
    Series**"), states the partial sums tend to atTop; it is NOT
    the declaration used — `not_summable_one_div_natCast` is the
    primary declaration because it states non-summability
    directly, and the tendsto form is derived from it in
    Mathlib's own proof. -/
example : ¬ Summable (fun n => 1 / n : ℕ → ℝ) :=
  Real.not_summable_one_div_natCast

/- AM–GM Inequality (MN-THM-000015), classical two-variable form:
    for non-negative a b, √(a * b) ≤ (a + b) / 2. Proved here from
    the weighted two-variable declaration at weights 1/2, 1/2:
    a^(1/2) * b^(1/2) ≤ (1/2) * a + (1/2) * b, with
    `Real.sqrt_eq_rpow` (√x = x^(1/2), Mathlib/Analysis/
    SpecialFunctions/Pow/Real.lean, line 990) and `Real.mul_rpow`
    ((x * y) ^ z = x ^ z * y ^ z for 0 ≤ x, 0 ≤ y, same file
    line 476) converting √(a * b) to a^(1/2) * b^(1/2).
    Mathlib declaration: `Real.geom_mean_le_arith_mean2_weighted`
    Source: Mathlib/Analysis/MeanInequalities.lean, line 389
    (verified 6 Dec 2026 against rev fc4f59e; statement:
    p₁ ^ w₁ * p₂ ^ w₂ ≤ w₁ * p₁ + w₂ * p₂ given 0 ≤ w₁, 0 ≤ w₂,
    0 ≤ p₁, 0 ≤ p₂ and w₁ + w₂ = 1). NOT the NNReal version
    (same file, line 364) and NOT the ENNReal version (line 461). -/
example (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    Real.sqrt (a * b) ≤ (a + b) / 2 := by
  have h := Real.geom_mean_le_arith_mean2_weighted
    (w₁ := (1 : ℝ) / 2) (w₂ := (1 : ℝ) / 2) (p₁ := a) (p₂ := b)
    (by norm_num) (by norm_num) ha hb (by norm_num)
  calc Real.sqrt (a * b) = a ^ ((1 : ℝ) / 2) * b ^ ((1 : ℝ) / 2) := by
        rw [Real.sqrt_eq_rpow, Real.mul_rpow ha hb]
    _ ≤ (1 : ℝ) / 2 * a + (1 : ℝ) / 2 * b := h
    _ = (a + b) / 2 := by ring

/- Intermediate Value Theorem (MN-THM-000016), real form: a
    function continuous on [a, b] takes every value between f a
    and f b — Set.Icc (f a) (f b) ⊆ f '' Set.Icc a b.
    Mathlib declaration: `intermediate_value_Icc`
    Source: Mathlib/Topology/Order/IntermediateValue.lean,
    line 586 (verified 6 Dec 2026 against rev fc4f59e; doc
    comment: "**Intermediate Value Theorem** for continuous
    functions on closed intervals, case `f a ≤ t ≤ f b`").
    The declaration is general (α a conditionally complete linear
    order, δ a linear order with the order topology); the
    example below instantiates it at ℝ → ℝ. NOT
    `intermediate_value_Icc'` (same file, line 592 — the
    f a ≥ t ≥ f b case) and NOT `intermediate_value_uIcc`
    (the unordered case). -/
example {a b : ℝ} (hab : a ≤ b) {f : ℝ → ℝ}
    (hf : ContinuousOn f (Set.Icc a b)) :
    Set.Icc (f a) (f b) ⊆ f '' Set.Icc a b :=
  intermediate_value_Icc hab hf

/- Wilson's Theorem (MN-THM-000017): for n ≠ 1, n is prime if and
    only if (n − 1)! ≡ −1 (mod n) — here the congruence is written
    as equality in ZMod n, ((n − 1)! : ZMod n) = −1.
    Mathlib declaration: `Nat.prime_iff_fac_equiv_neg_one`
    Source: Mathlib/NumberTheory/Wilson.lean, line 127 (verified
    6 Dec 2026 against rev fc4f59e; doc comment: "**Wilson's
    Theorem**: For `n ≠ 1`, `(n-1)!` is congruent to `-1` modulo
    `n` iff n is prime."). The full biconditional is used, NOT
    `ZMod.wilsons_lemma` (same file, line 62 — the forward
    direction only, for a prime p with [Fact p.Prime]).
    Two notation notes: the factorial is written `Nat.factorial`
    here (the same term as Mathlib's `(n - 1)!`), and Mathlib's
    statement `Prime n` sits inside `namespace Nat`, so it is
    `Nat.Prime n` — the classical primality predicate, written
    out here. (A first version of this example wrote the
    root-namespace `Prime n` and failed to type-check, exit 1,
    6 Dec 2026; the declaration's actual type is
    `Nat.Prime n ↔ ↑(n - 1).factorial = -1`.) -/
example {n : ℕ} (h : n ≠ 1) :
    Nat.Prime n ↔ ((Nat.factorial (n - 1) : ZMod n) = -1) :=
  Nat.prime_iff_fac_equiv_neg_one h

/- Chinese Remainder Theorem (MN-THM-000018), coprime-pair ring
    form: for coprime m n, the rings ZMod (m * n) and
    ZMod m × ZMod n are isomorphic — so a system x ≡ a (mod m),
    x ≡ b (mod n) has a solution, unique modulo m * n.
    Mathlib declaration: `ZMod.chineseRemainder`
    Source: Mathlib/Data/ZMod/Basic.lean, line 888 (verified
    6 Dec 2026 against rev fc4f59e; doc comment: "The **Chinese
    remainder theorem**. For a pair of coprime natural numbers,
    `m` and `n`, the rings `ZMod (m * n)` and `ZMod m × ZMod n`
    are isomorphic."). The declaration is a `def` constructing
    the ring isomorphism (≃+*); the example type-checks against
    its stated type. NOT `Nat.chineseRemainderOfList`
    (Mathlib/Data/Nat/ChineseRemainder.lean — the list form) and
    NOT `Nat.chineseRemainder` (Mathlib/Data/Nat/ModEq.lean —
    the pair-existence subtype form). -/
example {m n : ℕ} (h : m.Coprime n) :
    ZMod (m * n) ≃+* ZMod m × ZMod n :=
  ZMod.chineseRemainder h

/- Euler's Totient Theorem (MN-THM-000019): if x is coprime to n
    then x ^ φ(n) ≡ 1 (mod n), where φ is Euler's totient.
    Mathlib declaration: `Nat.ModEq.pow_totient`
    Source: Mathlib/FieldTheory/Finite/Basic.lean, line 531
    (verified 6 Dec 2026 against rev fc4f59e; doc comment: "The
    **Fermat-Euler totient theorem**. `ZMod.pow_totient` is an
    alternative statement of the same theorem."). The totient is
    written `Nat.totient` here (the same term as Mathlib's
    `φ n` notation). Fermat's little theorem (MN-THM-000008) is
    the prime case φ(p) = p − 1. -/
example {x n : ℕ} (h : Nat.Coprime x n) :
    x ^ Nat.totient n ≡ 1 [MOD n] :=
  Nat.ModEq.pow_totient h

/- Rational Root Theorem (MN-THM-000020): if a rational number r
    is a root of a polynomial with integer coefficients, then in
    lowest terms r = p / q, the numerator p divides the constant
    coefficient and the denominator q divides the leading
    coefficient. Mathlib proves this in two parts over a UFD A
    with fraction field K; the example below is the classical
    instantiation A = ℤ, K = ℚ, stated as one conjunction.
    Mathlib declarations: `num_dvd_of_is_root` (part 1) and
    `den_dvd_of_is_root` (part 2)
    Source: Mathlib/RingTheory/Polynomial/RationalRoot.lean,
    lines 68 and 88 (verified 6 Dec 2026 against rev fc4f59e;
    doc comments: "**Rational root theorem** part 1: … the
    numerator of `r` divides the constant coefficient" and
    "Rational root theorem part 2: … the denominator of `r`
    divides the leading coefficient"). `IsFractionRing.num ℤ r`
    and `IsFractionRing.den ℤ r` are Mathlib's numerator and
    denominator of r in lowest terms (den is a non-zero-divisor
    subtype, coerced to ℤ in the statement). -/
example {p : Polynomial ℤ} {r : ℚ} (hr : Polynomial.aeval r p = 0) :
    IsFractionRing.num ℤ r ∣ p.coeff 0 ∧
      (IsFractionRing.den ℤ r : ℤ) ∣ p.leadingCoeff :=
  ⟨num_dvd_of_is_root hr, den_dvd_of_is_root hr⟩

/- Cauchy–Schwarz Inequality (MN-THM-000021), real inner-product
    form: for vectors x y in a real inner product space,
    |⟪x, y⟫| ≤ ‖x‖ * ‖y‖ — the inner product never exceeds the
    product of the lengths.
    Mathlib declaration: `abs_real_inner_le_norm`
    Source: Mathlib/Analysis/InnerProductSpace/Basic.lean,
    line 474 (verified 6 Dec 2026 against rev fc4f59e; doc
    comment: "Cauchy–Schwarz inequality with norm"; variables
    [SeminormedAddCommGroup F] [InnerProductSpace ℝ F]). The
    general inner-product form is the primary declaration; the
    finite-sum form `Finset.sum_mul_sq_le_sq_mul_sq`
    (Mathlib/Algebra/Order/BigOperators/Ring/Finset.lean) is the
    dot-product special case and is NOT the declaration used.
    (Mathlib writes the inner product ⟪x, y⟫_ℝ; the same term is
    written `inner ℝ x y` here, as in example 4b above.) -/
example {F : Type*} [SeminormedAddCommGroup F] [InnerProductSpace ℝ F]
    (x y : F) :
    |inner ℝ x y| ≤ ‖x‖ * ‖y‖ :=
  abs_real_inner_le_norm x y

/- Well-Ordering Principle (MN-THM-000022): every non-empty set of
    natural numbers has a least element — an element a of the set
    with a ≤ x for every x in the set.
    Mathlib declarations: `Nat.find_spec` and `Nat.find_min'`
    Source: Mathlib/Data/Nat/Find.lean, lines 70 and 78 (verified
    6 Dec 2026 against rev fc4f59e; `Nat.find` itself is the
    protected def at line 67, built from `Nat.findX` by
    well-founded recursion in the same file). Two declarations
    carry this theorem because the statement needs both halves:
    `Nat.find_spec` gives membership of the least element and
    `Nat.find_min'` gives minimality. The generic core principle
    `WellFounded.has_min` is NOT the declaration used — the
    `Nat.find` form is Mathlib's binding of well-ordering to ℕ.
    (`Nat.find` needs a DecidablePred instance for membership in
    s, supplied by `classical`, and an existence proof, which is
    exactly `s.Nonempty`.) -/
example {s : Set ℕ} (hs : s.Nonempty) :
    ∃ a ∈ s, ∀ x ∈ s, a ≤ x := by
  classical
  exact ⟨Nat.find hs, Nat.find_spec hs, fun x hx => Nat.find_min' hs hx⟩

/- Division Algorithm (MN-THM-000023): for naturals m n with
    0 < n there are unique q r with m = n * q + r and r < n —
    existence and uniqueness of quotient and remainder.
    Lean core declarations: `Nat.div_add_mod` and `Nat.mod_lt`
    Source: Lean core Init/Data/Nat/Div/Basic.lean, line 241
    (`Nat.div_add_mod : n * (m / n) + m % n = m`) and
    Init/Prelude.lean, line 2418 (`Nat.mod_lt`), verified
    6 Dec 2026 against the Lean 4.36.0 toolchain. There is no
    Mathlib declaration stating the ℕ division algorithm as
    existence-plus-uniqueness (and no EuclideanDomain ℕ instance
    to route through), so the example assembles it from the two
    core declarations, with uniqueness proved from the core
    auxiliaries `Nat.div_eq_of_lt_le`
    (Init/Data/Nat/Div/Basic.lean, line 365), `Nat.mul_add_mod`
    (Init/Data/Nat/Lemmas.lean, line 1597) and `Nat.mod_eq_of_lt`
    (Init/Data/Nat/Div/Basic.lean, line 186): any competing pair
    (q', r') has m / n = q' by `Nat.div_eq_of_lt_le`, and then
    m % n = (n * q' + r') % n = r' % n = r' by `Nat.mul_add_mod`
    and `Nat.mod_eq_of_lt`. -/
example (m n : ℕ) (hn : 0 < n) :
    ∃ q r : ℕ, m = n * q + r ∧ r < n ∧
      ∀ q' r' : ℕ, m = n * q' + r' → r' < n → q' = q ∧ r' = r := by
  refine ⟨m / n, m % n, (Nat.div_add_mod m n).symm, Nat.mod_lt m hn, ?_⟩
  intro q' r' h hr'
  have hq : m / n = q' := by
    apply Nat.div_eq_of_lt_le
    · rw [h, Nat.mul_comm q' n]; exact Nat.le_add_right _ _
    · rw [h, Nat.add_mul, Nat.one_mul, Nat.mul_comm q' n]
      exact Nat.add_lt_add_left hr' _
  have hr : m % n = r' := by
    conv_lhs => rw [h]
    rw [Nat.mul_add_mod, Nat.mod_eq_of_lt hr']
  exact ⟨hq.symm, hr.symm⟩

/- Completeness of the Reals, least-upper-bound form
    (MN-THM-000024): every non-empty set of reals that is bounded
    above has a least upper bound.
    Mathlib declaration: `Real.exists_isLUB`
    Source: Mathlib/Algebra/Order/Archimedean/Real/Basic.lean,
    line 54 (verified 6 Dec 2026 against rev fc4f59e; statement:
    ∃ x, IsLUB s x given s.Nonempty and BddAbove s). This is the
    completeness fact from which ℝ's conditionally complete
    linear order instance is built in the same file. NOT
    `IsCompact.exists_isLUB` (Mathlib/Topology/Order/Compact.lean
    — the compact-set form). -/
example {s : Set ℝ} (hs : s.Nonempty) (hb : BddAbove s) :
    ∃ x, IsLUB s x :=
  Real.exists_isLUB hs hb

/- Archimedean Property (MN-THM-000025): for every real x there
    is a natural number n with x < n — the naturals are unbounded
    in ℝ.
    Mathlib declaration: `exists_nat_gt`
    Source: Mathlib/Algebra/Order/Archimedean/Defs.lean, line 76
    (verified 6 Dec 2026 against rev fc4f59e; the declaration
    sits in the StrictOrderedSemiring section with variables
    [Semiring R] [PartialOrder R] [IsStrictOrderedRing R]
    [Archimedean R], and the example instantiates it at R = ℝ,
    whose Archimedean instance is `Real.instArchimedean`,
    Mathlib/Algebra/Order/Archimedean/Real/Basic.lean, line 30).
    The companion `exists_nat_ge` (same file, line 67, the
    x ≤ n form) is NOT the declaration used — the strict form
    is the classical statement. -/
example (x : ℝ) : ∃ n : ℕ, x < n :=
  exists_nat_gt x

/- Bolzano–Weierstrass Theorem (MN-THM-000026): every bounded
    sequence of reals has a convergent subsequence — a point a in
    the closure of the bounding set and a strictly monotone
    φ : ℕ → ℕ with x ∘ φ tending to a.
    Mathlib declaration: `tendsto_subseq_of_bounded`
    Source: Mathlib/Topology/MetricSpace/Sequences.lean, line 39
    (verified 6 Dec 2026 against rev fc4f59e; doc comment: "A
    version of **Bolzano-Weierstrass**: in a proper metric space
    (e.g. ℝ^n), every bounded sequence has a converging
    subsequence."). The declaration's variables are
    [PseudoMetricSpace X] [ProperSpace X]; the example
    instantiates X = ℝ. The companion
    `tendsto_subseq_of_frequently_bounded` (same file, line 30 —
    the frequently-in-a-bounded-set form, from which Mathlib
    derives the bounded form) is NOT the declaration used.
    (Mathlib states boundedness with `Bornology.IsBounded` open
    and the limit with 𝓝 notation; both are written out here —
    `Bornology.IsBounded` and `nhds` are the same terms.) -/
example {s : Set ℝ} (hs : Bornology.IsBounded s)
    {x : ℕ → ℝ} (hx : ∀ n, x n ∈ s) :
    ∃ a ∈ closure s, ∃ φ : ℕ → ℕ, StrictMono φ ∧
      Filter.Tendsto (x ∘ φ) Filter.atTop (nhds a) :=
  tendsto_subseq_of_bounded hs hx

/- Irrationality of √p for Prime p (MN-THM-000027, MN-FML-000031 primary): If p is a prime number, then √p is irrational: there are no integers a, b with b ≠ 0 and √p = a/b.
    Mathlib declaration: `Nat.Prime.irrational_sqrt`
    Source: Mathlib/NumberTheory/Real/Irrational.lean, line 135
    (verified 6 Dec 2026 against rev fc4f59e). Statement at line 135: theorem Nat.Prime.irrational_sqrt {p : ℕ} (hp : Nat.Prime p) : Irrational (√p) := irrational_sqrt_natCast_iff.mpr hp.not_isSquare. In the example, √p elaborates as Real.sqrt (p : ℝ) (the natural p cast to ℝ), matching the theorem's formal statement. Mathlib's proof is the IsSquare face of the parity fact: a prime is not a square (hp.not_isSquare), and a natural with irrational square root is ex -/
example {p : ℕ} (hp : Nat.Prime p) : Irrational (√p) := hp.irrational_sqrt

/- Irrationality of √p for Prime p (MN-THM-000027, MN-FML-000032 companion): If p is a prime number, then √p is irrational: there are no integers a, b with b ≠ 0 and √p = a/b.
    Mathlib declaration: `irrational_sqrt_natCast_iff`
    Source: Mathlib/NumberTheory/Real/Irrational.lean, line 127
    (verified 6 Dec 2026 against rev fc4f59e). Companion declaration in the same formalisation. Statement at line 127: theorem irrational_sqrt_natCast_iff : Irrational (√n) ↔ ¬IsSquare n. The example is the reverse direction: any non-square natural has irrational square root. The prime case (MN-FML-000031) follows because a prime is not a square; the iff is the exact boundary of the valuation-parity phenomenon (√n is rational precisely when every prime valuation  -/
example {n : ℕ} (hn : ¬IsSquare n) : Irrational (√n) := irrational_sqrt_natCast_iff.mpr hn

/- Rolle's Theorem (MN-THM-000028, MN-FML-000033 primary): If f is continuous on the closed interval [a, b], differentiable on the open interval (a, b), and f(a) = f(b), then there is a point c ∈ (a, b) with f′(c) = 0.
    Mathlib declaration: `exists_hasDerivAt_eq_zero`
    Source: Mathlib/Analysis/Calculus/LocalExtr/Rolle.lean, line 54
    (verified 6 Dec 2026 against rev fc4f59e). Statement at line 54: theorem exists_hasDerivAt_eq_zero (hab : a < b) (hfc : ContinuousOn f (Icc a b)) (hfI : f a = f b) (hff' : ∀ x ∈ Ioo a b, HasDerivAt f (f' x) x) : ∃ c ∈ Ioo a b, f' c = 0. This is the classical-matching primary formalisation: the HasDerivAt hypothesis is exactly differentiability on (a, b) with derivative f'. Mathlib proves it via exists_isLocalExtr_Ioo; that lemma's proof spends isCompact_Icc.e -/
example {f f' : ℝ → ℝ} {a b : ℝ} (hab : a < b) (hfc : ContinuousOn f (Set.Icc a b))
    (hfI : f a = f b) (hff' : ∀ x ∈ Set.Ioo a b, HasDerivAt f (f' x) x) :
    ∃ c ∈ Set.Ioo a b, f' c = 0 :=
  exists_hasDerivAt_eq_zero hab hfc hfI hff'

/- Rolle's Theorem (MN-THM-000028, MN-FML-000034 companion): If f is continuous on the closed interval [a, b], differentiable on the open interval (a, b), and f(a) = f(b), then there is a point c ∈ (a, b) with f′(c) = 0.
    Mathlib declaration: `exists_deriv_eq_zero`
    Source: Mathlib/Analysis/Calculus/LocalExtr/Rolle.lean, line 61
    (verified 6 Dec 2026 against rev fc4f59e). Companion declaration in the same formalisation. Statement at line 61: theorem exists_deriv_eq_zero (hab : a < b) (hfc : ContinuousOn f (Icc a b)) (hfI : f a = f b) : ∃ c ∈ Ioo a b, deriv f c = 0. HONESTY NOTE: this deriv version does NOT assume differentiability on (a, b). Mathlib's deriv is defined to be 0 at points where f is not differentiable (a junk value), so in the non-differentiable edge case the conclusion  -/
example {f : ℝ → ℝ} {a b : ℝ} (hab : a < b) (hfc : ContinuousOn f (Set.Icc a b))
    (hfI : f a = f b) : ∃ c ∈ Set.Ioo a b, deriv f c = 0 :=
  exists_deriv_eq_zero hab hfc hfI

/- Mean Value Theorem (MN-THM-000029, MN-FML-000035 primary): If f is continuous on the closed interval [a, b] and differentiable on the open interval (a, b), then there is a point c ∈ (a, b) with f′(c) = (f(b) − f(a))/(b − a): somewhere insi
    Mathlib declaration: `exists_hasDerivAt_eq_slope`
    Source: Mathlib/Analysis/Calculus/Deriv/MeanValue.lean, line 124
    (verified 6 Dec 2026 against rev fc4f59e). Statement at line 124: theorem exists_hasDerivAt_eq_slope (hab : a < b) (hfc : ContinuousOn f (Icc a b)) (hff' : ∀ x ∈ Ioo a b, HasDerivAt f (f' x) x) : ∃ c ∈ Ioo a b, f' c = (f b - f a) / (b - a), with f and f' explicit in the application. This HasDerivAt version matches the classical hypotheses exactly and is the primary formalisation. Mathlib derives it from Cauchy's ratio form, proved via exists_hasDerivAt_eq_zer -/
example {f f' : ℝ → ℝ} {a b : ℝ} (hab : a < b) (hfc : ContinuousOn f (Set.Icc a b))
    (hff' : ∀ x ∈ Set.Ioo a b, HasDerivAt f (f' x) x) :
    ∃ c ∈ Set.Ioo a b, f' c = (f b - f a) / (b - a) :=
  exists_hasDerivAt_eq_slope f f' hab hfc hff'

/- Mean Value Theorem (MN-THM-000029, MN-FML-000036 companion): If f is continuous on the closed interval [a, b] and differentiable on the open interval (a, b), then there is a point c ∈ (a, b) with f′(c) = (f(b) − f(a))/(b − a): somewhere insi
    Mathlib declaration: `exists_deriv_eq_slope`
    Source: Mathlib/Analysis/Calculus/Deriv/MeanValue.lean, line 154
    (verified 6 Dec 2026 against rev fc4f59e). Companion declaration in the same formalisation. Statement at line 154: theorem exists_deriv_eq_slope (hab : a < b) (hfc : ContinuousOn f (Icc a b)) (hfd : DifferentiableOn ℝ f (Ioo a b)) : ∃ c ∈ Ioo a b, deriv f c = (f b - f a) / (b - a). Unlike Rolle's deriv companion (MN-FML-000034), this deriv version still assumes DifferentiableOn on (a, b), so deriv f c is the genuine derivative at the conclusion point; it is c -/
example {f : ℝ → ℝ} {a b : ℝ} (hab : a < b) (hfc : ContinuousOn f (Set.Icc a b))
    (hfd : DifferentiableOn ℝ f (Set.Ioo a b)) :
    ∃ c ∈ Set.Ioo a b, deriv f c = (f b - f a) / (b - a) :=
  exists_deriv_eq_slope f hab hfc hfd

/- Squeeze Theorem (MN-THM-000030, MN-FML-000037 primary): If g ≤ f ≤ h (for all n, in the sequence form) and both g and h converge to the same limit L, then f converges to L. The same holds for function limits: g(x) ≤ f(x) ≤ h(x) near a w
    Mathlib declaration: `tendsto_of_tendsto_of_tendsto_of_le_of_le`
    Source: Mathlib/Topology/Order/Basic.lean, line 231
    (verified 6 Dec 2026 against rev fc4f59e). Statement at line 231: theorem tendsto_of_tendsto_of_tendsto_of_le_of_le (hg : Tendsto g b (𝓝 a)) (hh : Tendsto h b (𝓝 a)) (hgf : g ≤ f) (hfh : f ≤ h) : Tendsto f b (𝓝 a), alias Filter.Tendsto.squeeze (line 238). Argument order is hg hh hgf hfh, lower bound g ≤ f before upper bound f ≤ h. The recorded example is the sequence instance (b = atTop on ℕ): the everywhere inequalities ∀ n, g n ≤ f n elaborate against g ≤ f -/
example {f g h : ℕ → ℝ} {L : ℝ} (hg : Filter.Tendsto g Filter.atTop (nhds L))
    (hh : Filter.Tendsto h Filter.atTop (nhds L)) (hgf : ∀ n, g n ≤ f n)
    (hfh : ∀ n, f n ≤ h n) :
    Filter.Tendsto f Filter.atTop (nhds L) :=
  tendsto_of_tendsto_of_tendsto_of_le_of_le hg hh hgf hfh

/- Squeeze Theorem (MN-THM-000030, MN-FML-000038 companion): If g ≤ f ≤ h (for all n, in the sequence form) and both g and h converge to the same limit L, then f converges to L. The same holds for function limits: g(x) ≤ f(x) ≤ h(x) near a w
    Mathlib declaration: `tendsto_of_tendsto_of_tendsto_of_le_of_le'`
    Source: Mathlib/Topology/Order/Basic.lean, line 220
    (verified 6 Dec 2026 against rev fc4f59e). Companion declaration in the same formalisation. Statement at line 220: theorem tendsto_of_tendsto_of_tendsto_of_le_of_le' with eventually inequalities (∀ᶠ x in b, g x ≤ f x) and (∀ᶠ x in b, f x ≤ h x), alias Filter.Tendsto.squeeze' (line 226). The example is the sequence instance: the trapping inequalities need hold only eventually (for all large n), which is the form most applications use. The everywhere version (M -/
example {f g h : ℕ → ℝ} {L : ℝ} (hg : Filter.Tendsto g Filter.atTop (nhds L))
    (hh : Filter.Tendsto h Filter.atTop (nhds L)) (hgf : ∀ᶠ n in Filter.atTop, g n ≤ f n)
    (hfh : ∀ᶠ n in Filter.atTop, f n ≤ h n) :
    Filter.Tendsto f Filter.atTop (nhds L) :=
  tendsto_of_tendsto_of_tendsto_of_le_of_le' hg hh hgf hfh

/- Extreme Value Theorem (MN-THM-000031, MN-FML-000039 primary): If f is continuous on the closed and bounded interval [a, b], then f attains a maximum and a minimum on [a, b]: there are points c, d ∈ [a, b] with f(d) ≤ f(x) ≤ f(c) for all x ∈ [
    Mathlib declaration: `IsCompact.exists_isMaxOn`
    Source: Mathlib/Topology/Order/Compact.lean, line 273
    (verified 6 Dec 2026 against rev fc4f59e). Statement at line 273: theorem IsCompact.exists_isMaxOn (hs : IsCompact s) (ne_s : s.Nonempty) (hf : ContinuousOn f s) : ∃ x ∈ s, IsMaxOn f s x. The recorded example proves the full EVT conjunction (maximum ∧ minimum) for f on Set.Icc a b at once, via isCompact_Icc and Set.nonempty_Icc.2 hab; this record carries the conjunction so the derived Level 4 shows the whole statement, and MN-PRF-000057 points here. Mathlib's -/
example {f : ℝ → ℝ} {a b : ℝ} (hab : a ≤ b) (hf : ContinuousOn f (Set.Icc a b)) :
    (∃ x ∈ Set.Icc a b, IsMaxOn f (Set.Icc a b) x) ∧
    (∃ x ∈ Set.Icc a b, IsMinOn f (Set.Icc a b) x) :=
  ⟨isCompact_Icc.exists_isMaxOn (Set.nonempty_Icc.2 hab) hf,
   isCompact_Icc.exists_isMinOn (Set.nonempty_Icc.2 hab) hf⟩

/- Extreme Value Theorem (MN-THM-000031, MN-FML-000040 companion): If f is continuous on the closed and bounded interval [a, b], then f attains a maximum and a minimum on [a, b]: there are points c, d ∈ [a, b] with f(d) ≤ f(x) ≤ f(c) for all x ∈ [
    Mathlib declaration: `IsCompact.exists_isMinOn`
    Source: Mathlib/Topology/Order/Compact.lean, line 255
    (verified 6 Dec 2026 against rev fc4f59e). Companion declaration in the same formalisation. Statement at line 255: theorem IsCompact.exists_isMinOn (hs : IsCompact s) (ne_s : s.Nonempty) (hf : ContinuousOn f s) : ∃ x ∈ s, IsMinOn f s x. Same conjunction lean_source as MN-FML-000039 (Cycle 22 companion pattern): the example proves maximum and minimum together on Set.Icc a b. In Mathlib this minimum declaration is the primitive one — the maximum version is prov -/
example {f : ℝ → ℝ} {a b : ℝ} (hab : a ≤ b) (hf : ContinuousOn f (Set.Icc a b)) :
    (∃ x ∈ Set.Icc a b, IsMaxOn f (Set.Icc a b) x) ∧
    (∃ x ∈ Set.Icc a b, IsMinOn f (Set.Icc a b) x) :=
  ⟨isCompact_Icc.exists_isMaxOn (Set.nonempty_Icc.2 hab) hf,
   isCompact_Icc.exists_isMinOn (Set.nonempty_Icc.2 hab) hf⟩

/- Fundamental Theorem of Calculus (MN-THM-000035, MN-FML-000044 primary, Part 1): if f is continuous, the accumulated-area function u ↦ ∫ x in a..u, f x has derivative f b at b: differentiation undoes integration.
    Mathlib declaration: `Continuous.deriv_integral`
    Source: Mathlib/MeasureTheory/Integral/IntervalIntegral/FundThmCalculus.lean, line 664
    (verified 7 Dec 2026 against rev fc4f59e). Statement at line 664: theorem _root_.Continuous.deriv_integral (f : ℝ → E) (hf : Continuous f) (a b : ℝ) : deriv (fun u => ∫ x : ℝ in a..u, f x) b = f b. Mathlib states Part 1 for normed-space-valued f; the example records the real-valued case. -/
example (f : ℝ → ℝ) (hf : Continuous f) (a b : ℝ) :
    deriv (fun u => ∫ x : ℝ in a..u, f x) b = f b :=
  Continuous.deriv_integral f hf a b

/- Fundamental Theorem of Calculus (MN-THM-000035, MN-FML-000045 Part 2): if f is differentiable at every point of the closed interval between a and b and its derivative is integrable there, then ∫ y in a..b, deriv f y = f b - f a: integration undoes differentiation (Newton–Leibniz).
    Mathlib declaration: `intervalIntegral.integral_deriv_eq_sub`
    Source: Mathlib/MeasureTheory/Integral/IntervalIntegral/FundThmCalculus.lean, line 1176
    (verified 7 Dec 2026 against rev fc4f59e). Statement at line 1176: theorem integral_deriv_eq_sub (hderiv : ∀ x ∈ [[a, b]], DifferentiableAt ℝ f x) (hint : IntervalIntegrable (deriv f) volume a b) : ∫ y in a..b, deriv f y = f b - f a, in the intervalIntegral namespace. This is the Lebesgue form of FTC-2: differentiability everywhere on the interval plus Lebesgue integrability of the derivative; continuity of the derivative is NOT assumed. The example writes [[a, b]] out as Set.uIcc a b and volume as MeasureTheory.volume. -/
example (f : ℝ → ℝ) (a b : ℝ)
    (hderiv : ∀ x ∈ Set.uIcc a b, DifferentiableAt ℝ f x)
    (hint : IntervalIntegrable (deriv f) MeasureTheory.volume a b) :
    ∫ y in a..b, deriv f y = f b - f a :=
  intervalIntegral.integral_deriv_eq_sub hderiv hint

/- Euler Product for the Riemann Zeta Function (MN-THM-000036, MN-FML-000046 primary): for Re s > 1, ζ(s) equals the product over all primes p of (1 - p^(-s))⁻¹.
    Mathlib declaration: `riemannZeta_eulerProduct_hasProd`
    Source: Mathlib/NumberTheory/EulerProduct/DirichletLSeries.lean, line 91
    (verified 7 Dec 2026 against rev fc4f59e). Statement at line 91: theorem riemannZeta_eulerProduct_hasProd (hs : 1 < s.re) : HasProd (fun p : Primes ↦ (1 - (p : ℂ) ^ (-s))⁻¹) (riemannZeta s), with Primes = Nat.Primes. Companion forms in the same file: riemannZeta_eulerProduct_tprod (line 98, ∏′ form) and riemannZeta_eulerProduct (line 104, finite partial products tending to ζ(s)). -/
example (s : ℂ) (hs : 1 < s.re) :
    HasProd (fun p : Nat.Primes ↦ (1 - (p : ℂ) ^ (-s))⁻¹) (riemannZeta s) :=
  riemannZeta_eulerProduct_hasProd hs

/- Basel Problem (MN-THM-000037, MN-FML-000047 primary): the sum of the reciprocal squares 1 + 1/4 + 1/9 + … equals π²/6.
    Mathlib declaration: `hasSum_zeta_two`
    Source: Mathlib/NumberTheory/ZetaValues.lean, line 448
    (verified 7 Dec 2026 against rev fc4f59e). Statement at line 448: theorem hasSum_zeta_two : HasSum (fun n : ℕ => (1 : ℝ) / (n : ℝ) ^ 2) (π ^ 2 / 6). The sum runs over all naturals; the n = 0 term is 1/0² = 0 by Lean's division-by-zero convention, so the sum is Σ_{n≥1} 1/n². Mathlib's proof runs through Bernoulli polynomials and Fourier series (hasSum_zeta_nat), not Euler's sine-product argument. The example writes π out as Real.pi. -/
example : HasSum (fun n : ℕ => (1 : ℝ) / (n : ℝ) ^ 2) (Real.pi ^ 2 / 6) :=
  hasSum_zeta_two

/- Divergence of the Sum of Prime Reciprocals (MN-THM-000038, MN-FML-000048 primary): the sum of 1/p over all primes p diverges — its partial sums grow without bound.
    Mathlib declaration: `Nat.Primes.not_summable_one_div`
    Source: Mathlib/NumberTheory/SumPrimeReciprocals.lean, line 124
    (verified 7 Dec 2026 against rev fc4f59e). Statement at line 124: theorem Nat.Primes.not_summable_one_div : ¬ Summable (fun p : Nat.Primes ↦ (1 / p : ℝ)). For positive terms ¬Summable is exactly divergence. Mathlib's proof is Erdős's elementary smooth/rough-numbers counting proof (Proofs from THE BOOK, ch. 1, sixth proof), not Euler's Euler-product argument. -/
example : ¬ Summable (fun p : Nat.Primes ↦ (1 / p : ℝ)) :=
  Nat.Primes.not_summable_one_div

/- Chebyshev Bounds (MN-THM-000039, MN-FML-000049 primary): the Chebyshev functions θ(x) = Σ_{p≤x} log p and ψ(x) = Σ_{n≤x} Λ(n) are of exact order x, with explicit elementary constants: θ(x) ≤ (log 4)·x for x ≥ 0.
    Mathlib declaration: `Chebyshev.theta_le_log4_mul_x`
    Source: Mathlib/NumberTheory/Chebyshev.lean, line 190
    (verified 7 Dec 2026 against rev fc4f59e). Statement at line 190: theorem theta_le_log4_mul_x {x : ℝ} (hx : 0 ≤ x) : θ x ≤ log 4 * x, in the Chebyshev namespace (θ = Chebyshev.theta). The example proves the record's four recorded bounds in one conjunction (the Extreme Value Theorem conjunction pattern): θ upper (this declaration), the sharper ψ upper Chebyshev.psi_le (line 472), the packaged ψ upper Chebyshev.psi_le_const_mul_self (line 484), and the ψ lower bound Chebyshev.psi_ge (line 517). Mathlib's constants (log 2, log 4) are the elementary ones, weaker than Chebyshev's original 1852 constants 0.92129…/1.1056…; the bounds hold for all x in range with no threshold. -/
example (x : ℝ) (n : ℕ) (hx : 1 ≤ x) :
    Chebyshev.theta x ≤ Real.log 4 * x ∧
    Chebyshev.psi x ≤ Real.log 4 * x + 2 * Real.sqrt x * Real.log x ∧
    Chebyshev.psi x ≤ (Real.log 4 + 4) * x ∧
    (n : ℝ) * Real.log 2 - Real.log ((n : ℝ) + 1) ≤ Chebyshev.psi n :=
  ⟨Chebyshev.theta_le_log4_mul_x (le_trans zero_le_one hx),
   Chebyshev.psi_le hx,
   Chebyshev.psi_le_const_mul_self (le_trans zero_le_one hx),
   Chebyshev.psi_ge n⟩

/- Chebyshev Bounds (MN-THM-000039, MN-FML-000050 companion): the sharper ψ upper bound ψ(x) ≤ (log 4)·x + 2√x·log x for x ≥ 1.
    Mathlib declaration: `Chebyshev.psi_le`
    Source: Mathlib/NumberTheory/Chebyshev.lean, line 472
    (verified 7 Dec 2026 against rev fc4f59e). Companion declaration in the same formalisation. Statement at line 472: theorem psi_le {x : ℝ} (hx : 1 ≤ x) : ψ x ≤ log 4 * x + 2 * x.sqrt * x.log. Same conjunction lean_source as MN-FML-000049. -/
example (x : ℝ) (n : ℕ) (hx : 1 ≤ x) :
    Chebyshev.theta x ≤ Real.log 4 * x ∧
    Chebyshev.psi x ≤ Real.log 4 * x + 2 * Real.sqrt x * Real.log x ∧
    Chebyshev.psi x ≤ (Real.log 4 + 4) * x ∧
    (n : ℝ) * Real.log 2 - Real.log ((n : ℝ) + 1) ≤ Chebyshev.psi n :=
  ⟨Chebyshev.theta_le_log4_mul_x (le_trans zero_le_one hx),
   Chebyshev.psi_le hx,
   Chebyshev.psi_le_const_mul_self (le_trans zero_le_one hx),
   Chebyshev.psi_ge n⟩

/- Chebyshev Bounds (MN-THM-000039, MN-FML-000051 companion): the packaged ψ upper bound ψ(x) ≤ (log 4 + 4)·x for x ≥ 0.
    Mathlib declaration: `Chebyshev.psi_le_const_mul_self`
    Source: Mathlib/NumberTheory/Chebyshev.lean, line 484
    (verified 7 Dec 2026 against rev fc4f59e). Companion declaration in the same formalisation. Statement at line 484: theorem psi_le_const_mul_self {x : ℝ} (hx : 0 ≤ x) : ψ x ≤ (log 4 + 4) * x. Same conjunction lean_source as MN-FML-000049. -/
example (x : ℝ) (n : ℕ) (hx : 1 ≤ x) :
    Chebyshev.theta x ≤ Real.log 4 * x ∧
    Chebyshev.psi x ≤ Real.log 4 * x + 2 * Real.sqrt x * Real.log x ∧
    Chebyshev.psi x ≤ (Real.log 4 + 4) * x ∧
    (n : ℝ) * Real.log 2 - Real.log ((n : ℝ) + 1) ≤ Chebyshev.psi n :=
  ⟨Chebyshev.theta_le_log4_mul_x (le_trans zero_le_one hx),
   Chebyshev.psi_le hx,
   Chebyshev.psi_le_const_mul_self (le_trans zero_le_one hx),
   Chebyshev.psi_ge n⟩

/- Chebyshev Bounds (MN-THM-000039, MN-FML-000052 companion): the ψ lower bound n·log 2 − log(n+1) ≤ ψ(n) for every natural n.
    Mathlib declaration: `Chebyshev.psi_ge`
    Source: Mathlib/NumberTheory/Chebyshev.lean, line 517
    (verified 7 Dec 2026 against rev fc4f59e). Companion declaration in the same formalisation. Statement at line 517: theorem psi_ge (n : ℕ) : n * log 2 - log (n + 1) ≤ ψ n. Same conjunction lean_source as MN-FML-000049. -/
example (x : ℝ) (n : ℕ) (hx : 1 ≤ x) :
    Chebyshev.theta x ≤ Real.log 4 * x ∧
    Chebyshev.psi x ≤ Real.log 4 * x + 2 * Real.sqrt x * Real.log x ∧
    Chebyshev.psi x ≤ (Real.log 4 + 4) * x ∧
    (n : ℝ) * Real.log 2 - Real.log ((n : ℝ) + 1) ≤ Chebyshev.psi n :=
  ⟨Chebyshev.theta_le_log4_mul_x (le_trans zero_le_one hx),
   Chebyshev.psi_le hx,
   Chebyshev.psi_le_const_mul_self (le_trans zero_le_one hx),
   Chebyshev.psi_ge n⟩

/- Bertrand's Postulate (MN-THM-000040, MN-FML-000053 primary): for every positive natural n there is a prime p with n < p ≤ 2n.
    Mathlib declaration: `Nat.exists_prime_lt_and_le_two_mul`
    Source: Mathlib/NumberTheory/Bertrand.lean, line 225
    (verified 7 Dec 2026 against rev fc4f59e). Statement at line 225: theorem exists_prime_lt_and_le_two_mul (n : ℕ) (hn0 : n ≠ 0) : ∃ p, Nat.Prime p ∧ n < p ∧ p ≤ 2 * n. The p ≤ 2n form matches the classical n < p < 2n for n > 1 (2n is composite) and additionally covers n = 1 (p = 2). Mathlib's proof is Erdős's central-binomial route (bertrand_main_inequality, primorial_le_four_pow at line 187, small cases by explicit prime list). -/
example (n : ℕ) (hn0 : n ≠ 0) :
    ∃ p, Nat.Prime p ∧ n < p ∧ p ≤ 2 * n :=
  Nat.exists_prime_lt_and_le_two_mul n hn0

/- Prime Number Theorem, π form (MN-THM-000041, MN-FML-000054 primary):
    π(⌊x⌋₊) ~ x / log x as x → ∞.
    Mathlib declaration: `Nat.isEquivalent_primeCounting`
    Source: Mathlib/NumberTheory/LSeries/WeakPNT.lean, line 143
    (verified 8 Dec 2026 against rev fc4f59e). Statement at line 143:
    theorem isEquivalent_primeCounting :
        (fun x : ℝ ↦ (primeCounting ⌊x⌋₊ : ℝ)) ~[atTop] fun x ↦ x / Real.log x.
    Mathlib's proof derives the π-form from the θ-form by Abel summation
    (Chebyshev.isLittleO_primeCounting_mul_log_sub_theta); the θ-form comes
    from the ψ-form via ψ − θ = o(x) (Chebyshev.lean:656), and the ψ-form is
    the q = 1 case of the Wiener–Ikehara application in the same file, whose
    Tauberian side condition is Chebyshev.sum_range_vonMangoldt_le
    (Chebyshev.lean:500, from psi_le_const_mul_self :484). The file is named
    WeakPNT.lean but the statement is the full PNT — not a weak form. -/
example : Asymptotics.IsEquivalent Filter.atTop
    (fun x : ℝ ↦ (Nat.primeCounting ⌊x⌋₊ : ℝ))
    (fun x ↦ x / Real.log x) :=
  Nat.isEquivalent_primeCounting

/- Prime Number Theorem, θ form (MN-THM-000041, MN-FML-000055):
    θ x ~ x, where θ x = Σ p ≤ x, log p (Chebyshev.theta).
    Mathlib declaration: `Chebyshev.isEquivalent_theta_id`
    Source: Mathlib/NumberTheory/LSeries/WeakPNT.lean, line 102
    (verified 8 Dec 2026 against rev fc4f59e). The θ-form is the vehicle
    from which the π-form is derived; Chebyshev's elementary bounds alone
    give only θ ≍ x, not θ ~ x — the sharpening is the analytic input. -/
example : Asymptotics.IsEquivalent Filter.atTop Chebyshev.theta id :=
  Chebyshev.isEquivalent_theta_id

/- Prime Number Theorem, ψ form (MN-THM-000041, MN-FML-000056):
    ψ x ~ x, where ψ x = Σ n ≤ x, Λ n (Chebyshev.psi).
    Mathlib declaration: `Chebyshev.isEquivalent_psi_id`
    Source: Mathlib/NumberTheory/LSeries/WeakPNT.lean, line 90
    (verified 8 Dec 2026 against rev fc4f59e; the equivalent limit form
    Chebyshev.tendsto_psi_div_atTop, ψ x / x → 1, is at line 84).
    The ψ-form is the q = 1 case of the Wiener–Ikehara application
    (ArithmeticFunction.vonMangoldt.tendsto_sum_modEq_div_atTop). -/
example : Asymptotics.IsEquivalent Filter.atTop Chebyshev.psi id :=
  Chebyshev.isEquivalent_psi_id

/- Dirichlet's theorem on primes in arithmetic progressions
    (MN-THM-000042, MN-FML-000057 primary): for coprime a, q there is a
    prime p > n with p ≡ a [MOD q], for every n.
    Mathlib declaration: `Nat.forall_exists_prime_gt_and_modEq`
    Source: Mathlib/NumberTheory/LSeries/PrimesInAP.lean, line 463
    (verified 8 Dec 2026 against rev fc4f59e). Statement at line 463:
    theorem forall_exists_prime_gt_and_modEq (n : ℕ) {q a : ℕ} (hq : q ≠ 0)
        (h : a.Coprime q) : ∃ p > n, p.Prime ∧ p ≡ a [MOD q].
    The ∀n∃p>n form is equivalent to infinitude of the class; the
    infinitude form Nat.infinite_setOfPred_prime_and_modEq is at line 475.
    Mathlib's proof: Dirichlet characters + nonvanishing of Dirichlet
    L-functions on Re s ≥ 1 (not_summable_residueClass_prime_div). -/
example (n : ℕ) {q a : ℕ} (hq : q ≠ 0) (h : a.Coprime q) :
    ∃ p > n, p.Prime ∧ p ≡ a [MOD q] :=
  Nat.forall_exists_prime_gt_and_modEq n hq h

/- Prime Number Theorem in arithmetic progressions (MN-THM-000042,
    MN-FML-000058, the strengthening of Dirichlet's theorem):
    π(x; q, a) ~ x / (φ(q) · log x) for a coprime to q.
    Mathlib declaration: `Nat.isEquivalent_card_prime_modEq`
    Source: Mathlib/NumberTheory/LSeries/WeakPNT.lean, line 166
    (verified 8 Dec 2026 against rev fc4f59e). Proved from the same
    Wiener–Ikehara application as the ψ-form PNT (the q = 1 case),
    independently of the infinitude route in PrimesInAP.lean. -/
example {q a : ℕ} [NeZero q] (ha : a.Coprime q) :
    Asymptotics.IsEquivalent Filter.atTop
      (fun x : ℝ ↦ (#{p ∈ Finset.Ioc 0 ⌊x⌋₊ | p.Prime ∧ p ≡ a [MOD q]} : ℝ))
      (fun x ↦ x / ((Nat.totient q : ℝ) * Real.log x)) :=
  Nat.isEquivalent_card_prime_modEq ha


-- v33 Batch B ranks 4-11 (14 Dec 2026)
open Filter Set Function
open scoped Topology Interval Nat NNReal ENNReal
-- Rank 4. Law of quadratic reciprocity.
-- `legendreSym.quadratic_reciprocity`
-- Mathlib/NumberTheory/LegendreSymbol/QuadraticReciprocity.lean:107
-- Section variables (line 99): variable {p q : ℕ} [Fact p.Prime] [Fact q.Prime]
example {p q : ℕ} [Fact p.Prime] [Fact q.Prime]
    (hp : p ≠ 2) (hq : q ≠ 2) (hpq : p ≠ q) :
    legendreSym q p * legendreSym p q = (-1) ^ (p / 2 * (q / 2)) :=
  legendreSym.quadratic_reciprocity hp hq hpq

-- Rank 5a. Sum of two squares, full characterisation.
-- `Nat.eq_sq_add_sq_iff`
-- Mathlib/NumberTheory/SumTwoSquares.lean:212
example {n : ℕ} :
    (∃ x y, n = x ^ 2 + y ^ 2) ↔
      ∀ q ∈ n.primeFactors, q % 4 = 3 → Even (padicValNat q n) :=
  Nat.eq_sq_add_sq_iff

-- Rank 5b. Sum of two squares, prime form.
-- `Nat.Prime.sq_add_sq`
-- Mathlib/NumberTheory/SumTwoSquares.lean:36
example {p : ℕ} [Fact p.Prime] (hp : p % 4 ≠ 3) :
    ∃ a b : ℕ, a ^ 2 + b ^ 2 = p :=
  Nat.Prime.sq_add_sq hp

-- Rank 6. Lagrange's four-square theorem.
-- `Nat.sum_four_squares` (inside `namespace Nat`, lines 86-214)
-- Mathlib/NumberTheory/SumFourSquares.lean:202
example (n : ℕ) : ∃ a b c d : ℕ, a ^ 2 + b ^ 2 + c ^ 2 + d ^ 2 = n :=
  Nat.sum_four_squares n

-- Rank 7a. Fermat's Last Theorem for n = 4.
-- `fermatLastTheoremFour`
-- Mathlib/NumberTheory/FLT/Four.lean:266
-- `FermatLastTheoremFor n` unfolds (Mathlib/NumberTheory/FLT/Basic.lean:54)
-- to `FermatLastTheoremWith ℕ n`, i.e. (Basic.lean:50)
-- ∀ a b c : ℕ, a ≠ 0 → b ≠ 0 → c ≠ 0 → a ^ n + b ^ n ≠ c ^ n.
example : FermatLastTheoremFor 4 :=
  fermatLastTheoremFour

-- Rank 7b. Stronger descent form.
-- `not_fermat_42`
-- Mathlib/NumberTheory/FLT/Four.lean:256
example {a b c : ℤ} (ha : a ≠ 0) (hb : b ≠ 0) : a ^ 4 + b ^ 4 ≠ c ^ 2 :=
  not_fermat_42 ha hb

-- Rank 8a. Taylor's theorem, Lagrange remainder (iteratedDerivWithin form).
-- `taylor_mean_remainder_lagrange`
-- Mathlib/Analysis/Calculus/Taylor.lean:330
example {f : ℝ → ℝ} {x x₀ : ℝ} {n : ℕ} (hx : x₀ ≠ x)
    (hf : ContDiffOn ℝ n f (uIcc x₀ x))
    (hf' : DifferentiableOn ℝ (iteratedDerivWithin n f (uIcc x₀ x)) (uIoo x₀ x)) :
    ∃ x' ∈ uIoo x₀ x, f x - taylorWithinEval f n (uIcc x₀ x) x₀ x =
      iteratedDerivWithin (n + 1) f (uIcc x₀ x) x' * (x - x₀) ^ (n + 1) / (n + 1)! :=
  taylor_mean_remainder_lagrange hx hf hf'

-- Rank 8b. Taylor's theorem, Lagrange remainder (ContDiffOn (n+1) corollary).
-- `taylor_mean_remainder_lagrange_iteratedDeriv`
-- Mathlib/Analysis/Calculus/Taylor.lean:348
example {f : ℝ → ℝ} {x x₀ : ℝ} {n : ℕ} (hx : x₀ ≠ x)
    (hf : ContDiffOn ℝ (n + 1) f (uIcc x₀ x)) :
    ∃ x' ∈ uIoo x₀ x, f x - taylorWithinEval f n (uIcc x₀ x) x₀ x =
      iteratedDeriv (n + 1) f x' * (x - x₀) ^ (n + 1) / (n + 1)! :=
  taylor_mean_remainder_lagrange_iteratedDeriv hx hf

-- Rank 9. Exponential limit.
-- `Real.tendsto_one_add_div_pow_exp` (inside `namespace Real`, lines 384-448;
-- complex analogue `Complex.tendsto_one_add_div_pow_exp` at line 366)
-- Mathlib/Analysis/SpecialFunctions/Complex/LogBounds.lean:444
example (t : ℝ) :
    Tendsto (fun n : ℕ ↦ (1 + t / n) ^ n) atTop (𝓝 (Real.exp t)) :=
  Real.tendsto_one_add_div_pow_exp t

-- Rank 10. Heine-Cantor theorem (compact set form).
-- `IsCompact.uniformContinuousOn_of_continuous`
-- Mathlib/Topology/UniformSpace/HeineCantor.lean:50
-- Section variables (line 33):
-- variable {α β γ : Type*} [UniformSpace α] [UniformSpace β]
example {α β : Type*} [UniformSpace α] [UniformSpace β]
    {s : Set α} {f : α → β} (hs : IsCompact s)
    (hf : ContinuousOn f s) : UniformContinuousOn f s :=
  IsCompact.uniformContinuousOn_of_continuous hs hf

-- Rank 11a. Banach fixed-point theorem, existence (EMetricSpace form).
-- `ContractingWith.exists_fixedPoint`
-- Mathlib/Topology/MetricSpace/Contracting.lean:97
-- Section variables: {α : Type*} (line 39), then inside
-- `namespace ContractingWith` (line 45):
-- variable [EMetricSpace α] {K : ℝ≥0} {f : α → α} (line 47),
-- variable [CompleteSpace α] (line 88, the section containing line 97).
example {α : Type*} [EMetricSpace α] [CompleteSpace α]
    {K : ℝ≥0} {f : α → α} (hf : ContractingWith K f)
    (x : α) (hx : edist x (f x) ≠ ∞) :
    ∃ y, IsFixedPt f y ∧ Tendsto (fun n ↦ f^[n] x) atTop (𝓝 y) ∧
      ∀ n : ℕ, edist (f^[n] x) y ≤ edist x (f x) * (K : ℝ≥0∞) ^ n / (1 - K) :=
  ContractingWith.exists_fixedPoint hf x hx

-- Rank 11b. Uniqueness companion, EMetricSpace form.
-- `ContractingWith.eq_or_edist_eq_top_of_fixedPoints`
-- Mathlib/Topology/MetricSpace/Contracting.lean:76
-- (No CompleteSpace hypothesis; same variables as 11a minus line 88.)
example {α : Type*} [EMetricSpace α]
    {K : ℝ≥0} {f : α → α} (hf : ContractingWith K f)
    {x y : α} (hx : IsFixedPt f x) (hy : IsFixedPt f y) :
    x = y ∨ edist x y = ∞ :=
  ContractingWith.eq_or_edist_eq_top_of_fixedPoints hf hx hy

-- Rank 11c. Uniqueness companion, MetricSpace form (clean x = y).
-- `ContractingWith.fixedPoint_unique'`
-- Mathlib/Topology/MetricSpace/Contracting.lean:259
-- Section variables: variable [MetricSpace α] {K : ℝ≥0} {f : α → α}
-- (line 237), variable (hf : ContractingWith K f) + include hf (lines 243-244).
example {α : Type*} [MetricSpace α]
    {K : ℝ≥0} {f : α → α} (hf : ContractingWith K f)
    {x y : α} (hx : IsFixedPt f x) (hy : IsFixedPt f y) :
    x = y :=
  ContractingWith.fixedPoint_unique' hf hx hy

-- Axiom cleanliness audit (each must report only standard axioms, no sorryAx).
-- Batch C examples (Batch C 52-57)
-- Lagrange's Theorem (Group Theory) (Subgroup.card_subgroup_dvd_card, Mathlib/GroupTheory/Coset/Card.lean:72)
example {α : Type*} [Group α] (s : Subgroup α) :
    Nat.card s ∣ Nat.card α :=
  Subgroup.card_subgroup_dvd_card s

-- Fundamental Theorem of Algebra (Complex.exists_root, Mathlib/Analysis/Complex/Polynomial/Basic.lean:37)
example {f : Polynomial ℂ} (hf : 0 < f.degree) : ∃ z, f.IsRoot z :=
  Complex.exists_root hf

-- Cayley–Hamilton Theorem (Matrix.aeval_self_charpoly, Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean:222)
example {R : Type*} [CommRing R] {n : Type*} [DecidableEq n] [Fintype n]
    (M : Matrix n n R) : (Polynomial.aeval M) M.charpoly = 0 :=
  Matrix.aeval_self_charpoly M

-- Rank–Nullity Theorem (LinearMap.finrank_range_add_finrank_ker, Mathlib/LinearAlgebra/FiniteDimensional/Lemmas.lean:173)
universe u v w
example {K : Type u} {V : Type v} {V₂ : Type w} [Ring K] [HasRankNullity.{v, u} K] [StrongRankCondition K]
    [AddCommGroup V] [Module K V] [AddCommGroup V₂] [Module K V₂]
    [Module.Finite K V] (f : V →ₗ[K] V₂) :
    Module.finrank K f.range + Module.finrank K f.ker =
      Module.finrank K V :=
  LinearMap.finrank_range_add_finrank_ker f

-- Schröder–Bernstein Theorem (Function.Embedding.antisymm, Mathlib/SetTheory/Cardinal/SchroederBernstein.lean:97)
example {α β : Type*} (a : α ↪ β) (b : β ↪ α) : Nonempty (α ≃ β) :=
  Function.Embedding.antisymm a b

-- Thales' Theorem (EuclideanGeometry.Sphere.angle_eq_pi_div_two_iff_mem_sphere_of_isDiameter, Mathlib/Geometry/Euclidean/Angle/Sphere.lean:79)
example {V P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [MetricSpace P] [NormedAddTorsor V P] {p₁ p₂ p₃ : P}
    {s : EuclideanGeometry.Sphere P} (h : s.IsDiameter p₁ p₃) :
    EuclideanGeometry.angle p₁ p₂ p₃ = Real.pi / 2 ↔ p₂ ∈ s :=
  EuclideanGeometry.Sphere.angle_eq_pi_div_two_iff_mem_sphere_of_isDiameter h


#print axioms Nat.infinite_setOfPred_prime
#print axioms irrational_sqrt_two
#print axioms Finset.sum_range_id
#print axioms EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two
#print axioms norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero
#print axioms Nat.primeFactorsList_unique
#print axioms Nat.Prime.dvd_mul
#print axioms Int.gcd_eq_gcd_ab
#print axioms ZMod.pow_card_sub_one_eq_one
#print axioms EuclideanGeometry.angle_add_angle_add_angle_eq_pi
#print axioms geom_sum_eq
#print axioms Fintype.exists_ne_map_eq_of_card_lt
#print axioms add_pow
#print axioms Function.cantor_surjective
#print axioms Real.not_summable_one_div_natCast
#print axioms Real.geom_mean_le_arith_mean2_weighted
#print axioms intermediate_value_Icc
#print axioms Nat.prime_iff_fac_equiv_neg_one
#print axioms ZMod.chineseRemainder
#print axioms Nat.ModEq.pow_totient
#print axioms num_dvd_of_is_root
#print axioms den_dvd_of_is_root
#print axioms abs_real_inner_le_norm
#print axioms Nat.find_spec
#print axioms Nat.find_min'
#print axioms Nat.div_add_mod
#print axioms Nat.mod_lt
#print axioms Real.exists_isLUB
#print axioms exists_nat_gt
#print axioms tendsto_subseq_of_bounded
#print axioms Nat.Prime.irrational_sqrt
#print axioms irrational_sqrt_natCast_iff
#print axioms exists_hasDerivAt_eq_zero
#print axioms exists_deriv_eq_zero
#print axioms exists_hasDerivAt_eq_slope
#print axioms exists_deriv_eq_slope
#print axioms tendsto_of_tendsto_of_tendsto_of_le_of_le
#print axioms tendsto_of_tendsto_of_tendsto_of_le_of_le'
#print axioms IsCompact.exists_isMaxOn
#print axioms IsCompact.exists_isMinOn
#print axioms Continuous.deriv_integral
#print axioms intervalIntegral.integral_deriv_eq_sub
#print axioms riemannZeta_eulerProduct_hasProd
#print axioms hasSum_zeta_two
#print axioms Nat.Primes.not_summable_one_div
#print axioms Chebyshev.theta_le_log4_mul_x
#print axioms Chebyshev.psi_le
#print axioms Chebyshev.psi_le_const_mul_self
#print axioms Chebyshev.psi_ge
#print axioms Nat.exists_prime_lt_and_le_two_mul
#print axioms Nat.isEquivalent_primeCounting
#print axioms Chebyshev.isEquivalent_theta_id
#print axioms Chebyshev.isEquivalent_psi_id
#print axioms Nat.forall_exists_prime_gt_and_modEq
#print axioms Nat.isEquivalent_card_prime_modEq
#print axioms legendreSym.quadratic_reciprocity
#print axioms Nat.eq_sq_add_sq_iff
#print axioms Nat.Prime.sq_add_sq
#print axioms Nat.sum_four_squares
#print axioms fermatLastTheoremFour
#print axioms not_fermat_42
#print axioms taylor_mean_remainder_lagrange
#print axioms taylor_mean_remainder_lagrange_iteratedDeriv
#print axioms Real.tendsto_one_add_div_pow_exp
#print axioms IsCompact.uniformContinuousOn_of_continuous
#print axioms ContractingWith.exists_fixedPoint
#print axioms ContractingWith.eq_or_edist_eq_top_of_fixedPoints
#print axioms ContractingWith.fixedPoint_unique'
#print axioms Subgroup.card_subgroup_dvd_card
#print axioms Complex.exists_root
#print axioms Matrix.aeval_self_charpoly
#print axioms LinearMap.finrank_range_add_finrank_ker
#print axioms Function.Embedding.antisymm
#print axioms EuclideanGeometry.Sphere.angle_eq_pi_div_two_iff_mem_sphere_of_isDiameter

-- v37 emblem six
example {R : Type*} [Ring R] [LinearOrder R] [IsStrictOrderedRing R]
    {a : R} (H : -2 ≤ a) (n : ℕ) : 1 + n * a ≤ (1 + a) ^ n :=
  one_add_mul_le_pow H n

example {V P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [MetricSpace P] [NormedAddTorsor V P] {a b c d : P}
    (h : midpoint ℝ a c = midpoint ℝ b d)
    (ha : EuclideanGeometry.angle b a d = Real.pi / 2) (p : P) :
    dist p a ^ 2 + dist p c ^ 2 = dist p b ^ 2 + dist p d ^ 2 :=
  EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two h ha p

example {k V P : Type*} [Field k] [AddCommGroup V] [Module k V]
    [AddTorsor V P] {t : Affine.Triangle k P} {r : Fin 3 → k}
    (hr0 : ∀ i, r i ≠ 0) {p' : P}
    (hp' : ∀ i : Fin 3, p' ∈ line[k, t.points i,
      AffineMap.lineMap (t.points (i+1)) (t.points (i+2)) (r i)]) :
    ∏ i, r i / (1 - r i) = 1 :=
  Affine.Triangle.prod_div_one_sub_eq_one_of_mem_line_point_lineMap hr0 hp'

example {p : ℕ} [Fact p.Prime] {a : ZMod p} (ha : a ≠ 0) :
    IsSquare a ↔ a ^ (p / 2) = 1 :=
  ZMod.euler_criterion p ha

example {V P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [MetricSpace P] [NormedAddTorsor V P] (t : Affine.Triangle ℝ P)
    {i₁ i₂ i₃ : Fin 3} (h₁₂ : i₁ ≠ i₂) (h₁₃ : i₁ ≠ i₃) (h₂₃ : i₂ ≠ i₃) :
    letI a := dist (t.points i₁) (t.points i₂)
    letI b := dist (t.points i₁) (t.points i₃)
    letI c := dist (t.points i₂) (t.points i₃)
    letI s := (a + b + c) / 2
    t.volume = √(s * (s - a) * (s - b) * (s - c)) :=
  Affine.Triangle.volume_eq_sqrt_mul_sub_mul_sub_mul_sub t h₁₂ h₁₃ h₂₃

example {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    {P : Type*} [MetricSpace P] [NormedAddTorsor V P] {a b c d p : P}
    (h : EuclideanGeometry.Cospherical ({a, b, c, d} : Set P))
    (hapc : EuclideanGeometry.angle a p c = Real.pi)
    (hbpd : EuclideanGeometry.angle b p d = Real.pi) :
    dist a b * dist c d + dist b c * dist d a = dist a c * dist b d :=
  EuclideanGeometry.mul_dist_add_mul_dist_eq_mul_dist_of_cospherical h hapc hbpd
#print axioms one_add_mul_le_pow
#print axioms EuclideanGeometry.dist_sq_add_dist_sq_eq_dist_sq_add_dist_sq_of_angle_eq_pi_div_two
#print axioms Affine.Triangle.prod_div_one_sub_eq_one_of_mem_line_point_lineMap
#print axioms ZMod.euler_criterion
#print axioms Affine.Triangle.volume_eq_sqrt_mul_sub_mul_sub_mul_sub
#print axioms EuclideanGeometry.mul_dist_add_mul_dist_eq_mul_dist_of_cospherical

-- v42 world-24 (MN-THM-000064..000087): exact kernel types from
-- #check @decl against pinned Mathlib; proved by @decl itself.

-- jensen-inequality: ConvexOn.map_sum_le
example : ∀ {𝕜 : Type*} {E : Type*} {β : Type*} {ι : Type*} [inst : Field 𝕜] [inst_1 : LinearOrder 𝕜] [IsStrictOrderedRing 𝕜] [inst_3 : AddCommGroup E] [inst_4 : AddCommGroup β] [inst_5 : PartialOrder β] [IsOrderedAddMonoid β] [inst_7 : Module 𝕜 E] [inst_8 : Module 𝕜 β] [IsStrictOrderedModule 𝕜 β] {s : Set E} {f : E → β} {t : Finset ι} {w : ι → 𝕜} {p : ι → E}, ConvexOn 𝕜 s f → (∀ i ∈ t, 0 ≤ w i) → ∑ i ∈ t, w i = 1 → (∀ i ∈ t, p i ∈ s) → f (∑ i ∈ t, w i • p i) ≤ ∑ i ∈ t, w i • f (p i) :=
  @ConvexOn.map_sum_le

-- holder-inequality: Real.inner_le_Lp_mul_Lq
example : ∀ {ι : Type*} (s : Finset ι) (f g : ι → ℝ) {p q : ℝ}, p.HolderConjugate q → ∑ i ∈ s, f i * g i ≤ (∑ i ∈ s, |f i| ^ p) ^ (1 / p) * (∑ i ∈ s, |g i| ^ q) ^ (1 / q) :=
  @Real.inner_le_Lp_mul_Lq

-- minkowski-inequality: Real.Lp_add_le
example : ∀ {ι : Type*} (s : Finset ι) (f g : ι → ℝ) {p : ℝ}, 1 ≤ p → (∑ i ∈ s, |f i + g i| ^ p) ^ (1 / p) ≤ (∑ i ∈ s, |f i| ^ p) ^ (1 / p) + (∑ i ∈ s, |g i| ^ p) ^ (1 / p) :=
  @Real.Lp_add_le

-- bessel-inequality: Orthonormal.sum_inner_products_le
example : ∀ {𝕜 : Type*} {E : Type*} [inst : RCLike 𝕜] [inst_1 : SeminormedAddCommGroup E] [inst_2 : InnerProductSpace 𝕜 E] {ι : Type*} (x : E) {v : ι → E} {s : Finset ι}, Orthonormal 𝕜 v → ∑ i ∈ s, ‖inner 𝕜 (v i) x‖ ^ 2 ≤ ‖x‖ ^ 2 :=
  @Orthonormal.sum_inner_products_le

-- spectral-theorem-hermitian: Matrix.IsHermitian.spectral_theorem
example : ∀ {𝕜 : Type*} [inst : RCLike 𝕜] {n : Type*} [inst_1 : Fintype n] {A : Matrix n n 𝕜} [inst_2 : DecidableEq n] (hA : A.IsHermitian), A = ((Unitary.conjStarAlgAut 𝕜 (Matrix n n 𝕜)) hA.eigenvectorUnitary) (Matrix.diagonal (RCLike.ofReal ∘ hA.eigenvalues)) :=
  @Matrix.IsHermitian.spectral_theorem

-- halls-marriage-theorem: Finset.all_card_le_biUnion_card_iff_exists_injective
example : ∀ {ι : Type*} {α : Type*} [inst : DecidableEq α] (t : ι → Finset α), (∀ (s : Finset ι), s.card ≤ (s.biUnion t).card) ↔ ∃ f, Function.Injective f ∧ ∀ (x : ι), f x ∈ t x :=
  @Finset.all_card_le_biUnion_card_iff_exists_injective

-- inclusion-exclusion: Finset.inclusion_exclusion_card_biUnion
example {ι α : Type*} [DecidableEq α] (s : Finset ι)
    (S : ι → Finset α) :
    ((s.biUnion S).card : ℤ) =
      ∑ t : s.powerset.filter (·.Nonempty),
        (-1 : ℤ) ^ (t.1.card + 1) *
          ((t.1.inf' (Finset.mem_filter.1 t.2).2 S).card : ℤ) :=
  Finset.inclusion_exclusion_card_biUnion s S

-- mobius-inversion: ArithmeticFunction.sum_eq_iff_sum_mul_moebius_eq
example : ∀ {R : Type*} [inst : NonAssocRing R] {f g : ℕ → R}, (∀ n > 0, ∑ i ∈ n.divisors, f i = g n) ↔ ∀ n > 0, ∑ x ∈ n.divisorsAntidiagonal, ↑(ArithmeticFunction.moebius x.1) * g x.2 = f n :=
  @ArithmeticFunction.sum_eq_iff_sum_mul_moebius_eq

-- handshaking-lemma: SimpleGraph.sum_degrees_eq_twice_card_edges
example : ∀ {V : Type*} (G : SimpleGraph V) [inst : Fintype V] [inst_1 : DecidableRel G.Adj], ∑ v, G.degree v = 2 * G.edgeFinset.card :=
  @SimpleGraph.sum_degrees_eq_twice_card_edges

-- youngs-inequality-products: Real.young_inequality_of_nonneg
example : ∀ {a b p q : ℝ}, 0 ≤ a → 0 ≤ b → p.HolderConjugate q → a * b ≤ a ^ p / p + b ^ q / q :=
  @Real.young_inequality_of_nonneg

-- law-of-cosines: EuclideanGeometry.law_cos
example : ∀ {V : Type*} {P : Type*} [inst : NormedAddCommGroup V] [inst_1 : InnerProductSpace ℝ V] [inst_2 : MetricSpace P] [inst_3 : NormedAddTorsor V P] (p₁ p₂ p₃ : P), dist p₁ p₃ * dist p₁ p₃ = dist p₁ p₂ * dist p₁ p₂ + dist p₃ p₂ * dist p₃ p₂ - 2 * dist p₁ p₂ * dist p₃ p₂ * Real.cos (EuclideanGeometry.angle p₁ p₂ p₃) :=
  @EuclideanGeometry.law_cos

-- gauss-lemma-primitive-product: Polynomial.IsPrimitive.mul
example : ∀ {R : Type*} [inst : CommRing R] [NormalizedGCDMonoid R] {p q : Polynomial R}, p.IsPrimitive → q.IsPrimitive → (p * q).IsPrimitive :=
  @Polynomial.IsPrimitive.mul

-- determinant-multiplicativity: Matrix.det_mul
example : ∀ {n : Type*} [inst : DecidableEq n] [inst_1 : Fintype n] {R : Type*} [inst_2 : CommRing R] (M N : Matrix n n R), (M * N).det = M.det * N.det :=
  @Matrix.det_mul

-- de-moivre-theorem: Complex.cos_add_sin_mul_I_pow
example : ∀ (n : ℕ) (z : ℂ), (Complex.cos z + Complex.sin z * Complex.I) ^ n = Complex.cos (↑n * z) + Complex.sin (↑n * z) * Complex.I :=
  @Complex.cos_add_sin_mul_I_pow

-- bayes-theorem: ProbabilityTheory.cond_eq_inv_mul_cond_mul
open scoped ProbabilityTheory in
example {Ω : Type*} {m : MeasurableSpace Ω} {s t : Set Ω}
    (hms : MeasurableSet s) (hmt : MeasurableSet t)
    (μ : MeasureTheory.Measure Ω)
    [MeasureTheory.IsFiniteMeasure μ] :
    μ[t | s] = (μ s)⁻¹ * μ[s | t] * μ t :=
  ProbabilityTheory.cond_eq_inv_mul_cond_mul hms hmt μ

-- markov-inequality: MeasureTheory.mul_meas_ge_le_integral_of_nonneg
example : ∀ {α : Type*} {m : MeasurableSpace α} {μ : MeasureTheory.Measure α} {f : α → ℝ}, 0 ≤ᵐ[μ] f → MeasureTheory.Integrable f μ → ∀ (ε : ℝ), ε * μ.real {x | ε ≤ f x} ≤ ∫ (x : α), f x ∂μ :=
  @MeasureTheory.mul_meas_ge_le_integral_of_nonneg

-- chebyshev-inequality: ProbabilityTheory.meas_ge_le_variance_div_sq
example : ∀ {Ω : Type*} {mΩ : MeasurableSpace Ω} {μ : MeasureTheory.Measure Ω} [MeasureTheory.IsFiniteMeasure μ] {X : Ω → ℝ}, MeasureTheory.MemLp X 2 μ → ∀ {c : ℝ}, 0 < c → μ {ω | c ≤ |X ω - ∫ (x : Ω), X x ∂μ|} ≤ ENNReal.ofReal (ProbabilityTheory.variance X μ / c ^ 2) :=
  @ProbabilityTheory.meas_ge_le_variance_div_sq

-- liouville-theorem-complex: Differentiable.apply_eq_apply_of_bounded
example : ∀ {E : Type*} [inst : NormedAddCommGroup E] [inst_1 : NormedSpace ℂ E] {F : Type*} [inst_2 : NormedAddCommGroup F] [inst_3 : NormedSpace ℂ F] {f : E → F}, Differentiable ℂ f → Bornology.IsBounded (Set.range f) → ∀ (z w : E), f z = f w :=
  @Differentiable.apply_eq_apply_of_bounded

-- eisenstein-criterion: Polynomial.irreducible_of_eisenstein_criterion
example : ∀ {R : Type*} [inst : CommRing R] [IsDomain R] {f : Polynomial R} {P : Ideal R}, P.IsPrime → f.leadingCoeff ∉ P → (∀ (n : ℕ), ↑n < f.degree → f.coeff n ∈ P) → 0 < f.degree → f.coeff 0 ∉ P ^ 2 → f.IsPrimitive → Irreducible f :=
  @Polynomial.irreducible_of_eisenstein_criterion

-- vieta-formulas: Polynomial.coeff_eq_esymm_roots_of_card
example : ∀ {R : Type*} [inst : CommRing R] [inst_1 : IsDomain R] {p : Polynomial R}, p.roots.card = p.natDegree → ∀ {k : ℕ}, k ≤ p.natDegree → p.coeff k = p.leadingCoeff * (-1) ^ (p.natDegree - k) * p.roots.esymm (p.natDegree - k) :=
  @Polynomial.coeff_eq_esymm_roots_of_card

-- orbit-stabilizer: MulAction.card_orbit_mul_card_stabilizer_eq_card_group
example : ∀ (G : Type*) {X : Type*} [inst : Group G] [inst_1 : MulAction G X] (b : X) [inst_2 : Fintype G] [inst_3 : Fintype ↥(MulAction.orbit G b)] [inst_4 : Fintype ↥(MulAction.stabilizer G b)], Fintype.card ↥(MulAction.orbit G b) * Fintype.card ↥(MulAction.stabilizer G b) = Fintype.card G :=
  @MulAction.card_orbit_mul_card_stabilizer_eq_card_group

-- burnside-lemma: MulAction.sum_card_fixedBy_eq_card_orbits_mul_card_group
example (G X : Type*) [Group G] [MulAction G X] [Fintype G]
    [∀ g : G, Fintype (MulAction.fixedBy X g)]
    [Fintype (@Quotient X (MulAction.orbitRel G X))] :
    (∑ g : G, Fintype.card (MulAction.fixedBy X g)) =
      Fintype.card (@Quotient X (MulAction.orbitRel G X)) *
        Fintype.card G :=
  MulAction.sum_card_fixedBy_eq_card_orbits_mul_card_group G X

-- sylow-first-existence: Sylow.exists_subgroup_card_pow_prime
example {G : Type*} [Group G] [Finite G] (p : ℕ) {n : ℕ}
    [Fact (Nat.Prime p)] (hdvd : p ^ n ∣ Nat.card G) :
    ∃ K : Subgroup G, Nat.card K = p ^ n :=
  Sylow.exists_subgroup_card_pow_prime p hdvd

-- abel-summation: Finset.sum_range_by_parts
example : ∀ {R : Type*} {M : Type*} [inst : Ring R] [inst_1 : AddCommGroup M] [inst_2 : Module R M] (f : ℕ → R) (g : ℕ → M) (n : ℕ), ∑ i ∈ Finset.range n, f i • g i = f (n - 1) • ∑ i ∈ Finset.range n, g i - ∑ i ∈ Finset.range (n - 1), (f (i + 1) - f i) • ∑ i ∈ Finset.range (i + 1), g i :=
  @Finset.sum_range_by_parts

#print axioms ConvexOn.map_sum_le
#print axioms Real.inner_le_Lp_mul_Lq
#print axioms Real.Lp_add_le
#print axioms Orthonormal.sum_inner_products_le
#print axioms Matrix.IsHermitian.spectral_theorem
#print axioms Finset.all_card_le_biUnion_card_iff_exists_injective
#print axioms Finset.inclusion_exclusion_card_biUnion
#print axioms ArithmeticFunction.sum_eq_iff_sum_mul_moebius_eq
#print axioms SimpleGraph.sum_degrees_eq_twice_card_edges
#print axioms Real.young_inequality_of_nonneg
#print axioms EuclideanGeometry.law_cos
#print axioms Polynomial.IsPrimitive.mul
#print axioms Matrix.det_mul
#print axioms Complex.cos_add_sin_mul_I_pow
#print axioms ProbabilityTheory.cond_eq_inv_mul_cond_mul
#print axioms MeasureTheory.mul_meas_ge_le_integral_of_nonneg
#print axioms ProbabilityTheory.meas_ge_le_variance_div_sq
#print axioms Differentiable.apply_eq_apply_of_bounded
#print axioms Polynomial.irreducible_of_eisenstein_criterion
#print axioms Polynomial.coeff_eq_esymm_roots_of_card
#print axioms MulAction.card_orbit_mul_card_stabilizer_eq_card_group
#print axioms MulAction.sum_card_fixedBy_eq_card_orbits_mul_card_group
#print axioms Sylow.exists_subgroup_card_pow_prime
#print axioms Finset.sum_range_by_parts

-- v45 Core-12 (MN-THM-000088..000099): example types from the model
-- formal_proofs lean_source (#check types), proved by @decl itself.
-- Universes Type u_1/u_2 normalised to Type* (v42 precedent); binder
-- types the #check pretty-print dropped are restored explicitly
-- (Nat.Partrec.Code, (n : ℕ) casts, StrongDual 𝕜 E, ∃ x : ↥L) so the
-- stated types elaborate to the declarations' exact kernel types.

-- MN-THM-000088 halting-problem-undecidability: ComputablePred.halting_problem
example : ∀ (n : ℕ), ¬ComputablePred fun c : Nat.Partrec.Code => (c.eval n).Dom :=
  @ComputablePred.halting_problem

-- MN-THM-000089 abel-ruffini-criterion-one-direction: isSolvable_gal_of_irreducible
example : ∀ {F : Type*} {E : Type*} [inst : Field F] [inst_1 : Field E]
  [inst_2 : Algebra F E] {x : E},
  x ∈ solvableByRad F E → ∀ {q : Polynomial F}, Irreducible q → (Polynomial.aeval x) q = 0 → Group.IsSolvable q.Gal :=
  @isSolvable_gal_of_irreducible

-- MN-THM-000090 galois-correspondence: IsGalois.intermediateFieldEquivSubgroup
example : {F : Type*} →
  [inst : Field F] →
    {E : Type*} →
      [inst_1 : Field E] →
        [inst_2 : Algebra F E] →
          [FiniteDimensional F E] → [IsGalois F E] → IntermediateField F E ≃o (Subgroup Gal(E/F))ᵒᵈ :=
  @IsGalois.intermediateFieldEquivSubgroup

-- MN-THM-000091 central-limit-theorem-iid: ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum_sub
example : ∀ {Ω : Type*} {Ω' : Type*}
  {mΩ : MeasurableSpace Ω} {mΩ' : MeasurableSpace Ω'} {P : MeasureTheory.Measure Ω} {P' : MeasureTheory.Measure Ω'}
  {X : ℕ → Ω → ℝ} {Y : Ω' → ℝ} [inst : MeasureTheory.IsProbabilityMeasure P]
  [inst_1 : MeasureTheory.IsProbabilityMeasure P'],
  ProbabilityTheory.HasLaw Y (ProbabilityTheory.gaussianReal 0 (ProbabilityTheory.variance (X 0) P).toNNReal) P' →
    MeasureTheory.MemLp (X 0) 2 P →
      ProbabilityTheory.iIndepFun X P →
        (∀ (i : ℕ), ProbabilityTheory.IdentDistrib (X i) (X 0) P P) →
          MeasureTheory.TendstoInDistribution
            (fun (n : ℕ) ω => (√(n : ℝ))⁻¹ * (∑ k ∈ Finset.range n, X k ω - (n : ℝ) * ∫ (x : Ω), X 0 x ∂P)) Filter.atTop Y (fun x => P)
            P' :=
  @ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum_sub

-- MN-THM-000092 strong-law-of-large-numbers: ProbabilityTheory.strong_law_ae
example : ∀ {Ω : Type*} {mΩ : MeasurableSpace Ω} {μ : MeasureTheory.Measure Ω}
  {E : Type*} [inst : NormedAddCommGroup E] [inst_1 : NormedSpace ℝ E] [CompleteSpace E] [inst_3 : MeasurableSpace E]
  [BorelSpace E] (X : ℕ → Ω → E),
  MeasureTheory.Integrable (X 0) μ →
    Pairwise (Function.onFun (fun x1 x2 => ProbabilityTheory.IndepFun x1 x2 μ) X) →
      (∀ (i : ℕ), ProbabilityTheory.IdentDistrib (X i) (X 0) μ μ) →
        ∀ᵐ (ω : Ω) ∂μ,
          Filter.Tendsto (fun (n : ℕ) => ((n : ℝ))⁻¹ • ∑ i ∈ Finset.range n, X i ω) Filter.atTop (nhds (∫ (x : Ω), X 0 x ∂μ)) :=
  @ProbabilityTheory.strong_law_ae

-- MN-THM-000093 hahn-banach-normed-extension: exists_extension_norm_eq
example : ∀ {𝕜 : Type*} [inst : NontriviallyNormedField 𝕜] [IsRCLikeNormedField 𝕜] {E : Type*}
  [inst_2 : SeminormedAddCommGroup E] [inst_3 : NormedSpace 𝕜 E] (p : Subspace 𝕜 E) (f : StrongDual 𝕜 ↥p),
  ∃ g : StrongDual 𝕜 E, (∀ (x : ↥p), g ↑x = f x) ∧ ‖g‖ = ‖f‖ :=
  @exists_extension_norm_eq

-- MN-THM-000094 stone-weierstrass-real: ContinuousMap.subalgebra_topologicalClosure_eq_top_of_separatesPoints
example : ∀ {X : Type*} [inst : TopologicalSpace X]
  [inst_1 : CompactSpace X] (A : Subalgebra ℝ C(X, ℝ)), A.SeparatesPoints → A.topologicalClosure = ⊤ :=
  @ContinuousMap.subalgebra_topologicalClosure_eq_top_of_separatesPoints

-- MN-THM-000095 tychonoff-product-compactness: isCompact_univ_pi
example : ∀ {ι : Type*} {X : ι → Type*} [inst : (i : ι) → TopologicalSpace (X i)]
  {s : (i : ι) → Set (X i)}, (∀ (i : ι), IsCompact (s i)) → IsCompact (Set.univ.pi s) :=
  @isCompact_univ_pi

-- MN-THM-000096 holomorphic-implies-analytic: DifferentiableOn.analyticOnNhd
example : ∀ {E : Type*} [inst : NormedAddCommGroup E] [inst_1 : NormedSpace ℂ E]
  [CompleteSpace E] {s : Set ℂ} {f : ℂ → E}, DifferentiableOn ℂ f s → IsOpen s → AnalyticOnNhd ℂ f s :=
  @DifferentiableOn.analyticOnNhd

-- MN-THM-000097 stirling-formula: Stirling.factorial_isEquivalent_stirling
example : Asymptotics.IsEquivalent Filter.atTop (fun (n : ℕ) => (n.factorial : ℝ)) fun (n : ℕ) =>
  √(2 * (n : ℝ) * Real.pi) * ((n : ℝ) / Real.exp 1) ^ n :=
  @Stirling.factorial_isEquivalent_stirling

-- MN-THM-000098 irrationality-of-pi: irrational_pi
example : Irrational Real.pi :=
  @irrational_pi

-- MN-THM-000099 minkowski-convex-body: MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure
example : ∀ {E : Type*}
  [inst : MeasurableSpace E] {μ : MeasureTheory.Measure E} {F s : Set E} [inst_1 : NormedAddCommGroup E]
  [inst_2 : NormedSpace ℝ E] [BorelSpace E] [FiniteDimensional ℝ E] [μ.IsAddHaarMeasure] {L : AddSubgroup E}
  [Countable ↥L],
  MeasureTheory.IsAddFundamentalDomain (↥L) F μ →
    (∀ x ∈ s, -x ∈ s) → Convex ℝ s → μ F * 2 ^ Module.finrank ℝ E < μ s → ∃ x : ↥L, x ≠ 0 ∧ ↑x ∈ s :=
  @MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure

#print axioms ComputablePred.halting_problem
#print axioms isSolvable_gal_of_irreducible
#print axioms IsGalois.intermediateFieldEquivSubgroup
#print axioms ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum_sub
#print axioms ProbabilityTheory.strong_law_ae
#print axioms exists_extension_norm_eq
#print axioms ContinuousMap.subalgebra_topologicalClosure_eq_top_of_separatesPoints
#print axioms isCompact_univ_pi
#print axioms DifferentiableOn.analyticOnNhd
#print axioms Stirling.factorial_isEquivalent_stirling
#print axioms irrational_pi
#print axioms MeasureTheory.exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure

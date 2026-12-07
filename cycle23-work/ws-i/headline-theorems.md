# WS-I — Headline theorems (verbatim)

The five headline theorems proved by Alpöge's original Lean library
(20 Nov 2026) and by both Sernau editions (25 Nov 2026). Statements below
are verbatim from Sutherland's MIT verification pages (accessed 6 Dec
2026), which print them "exactly as they appear in the challenge file,
which imports only Mathlib". All mathematical notions in them
(`riemannZeta`, `DirichletCharacter`, `DirichletCharacter.LFunction`,
`IsPrimitive`) are Mathlib's.

## Original proof form (Sutherland, math.mit.edu/~drew/grh/)

**1. The Riemann Hypothesis** — Mathlib's own definition
(`Mathlib/NumberTheory/LSeries/RiemannZeta.lean`):

```lean
def RiemannHypothesis : Prop :=
  ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2

theorem riemannHypothesis : RiemannHypothesis
```

(The `s ≠ 1` condition is there because Mathlib assigns ζ a conventional
value at its pole.)

**2. The same statement written out** (Lean accepts the two as equal by
definition):

```lean
theorem riemannZeta_eq_zero_re :
  ∀ s : ℂ, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) → s ≠ 1 → s.re = 1 / 2
```

**3. No zeros to the right of the critical line, for every Dirichlet
L-function** (the one excluded case is the trivial character at s = 1,
where the L-function has its pole):

```lean
theorem LFunction_ne_zero_of_half_lt_re :
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    1 / 2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0
```

**4. Zeros in the critical strip lie on the critical line, for every
Dirichlet L-function:**

```lean
theorem LFunction_eq_zero_re :
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2
```

**5. The same for primitive characters** (the usual GRH-for-Dirichlet
form):

```lean
theorem LFunction_eq_zero_re_of_isPrimitive :
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N), χ.IsPrimitive →
    ∀ s : ℂ, 0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2
```

Scope (Sutherland, verbatim sense): "GRH" here means Dirichlet
L-functions — all moduli and all characters. Dedekind zeta functions,
Hecke L-functions and automorphic L-functions in general are not among
the statements that were checked.

## Sernau editions form (Sutherland, math.mit.edu/~drew/shortgrh/)

The five theorems are stated in `src/Statements.lean` (imports only
Mathlib; byte-identical in both editions; its four definitions textually
identical to the original proof's `Statements.lean`):

```lean
theorem riemannHypothesis : RiemannHypothesis

theorem riemannZeta_eq_zero_re : RiemannZetaZerosOnLine

theorem LFunction_ne_zero_of_half_lt_re : DirichletLNonvanishingRightOfHalf

theorem LFunction_eq_zero_re : DirichletLZerosOnLine

theorem LFunction_eq_zero_re_of_isPrimitive : PrimitiveDirichletLZerosOnLine

def RiemannZetaZerosOnLine : Prop :=
  ∀ s : ℂ, riemannZeta s = 0 → (¬∃ n : ℕ, s = -2 * ((n : ℂ) + 1)) → s ≠ 1 → s.re = 1 / 2

def DirichletLNonvanishingRightOfHalf : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    1 / 2 < s.re → (χ ≠ 1 ∨ s ≠ 1) → DirichletCharacter.LFunction χ s ≠ 0

def DirichletLZerosOnLine : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N) (s : ℂ),
    0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2

def PrimitiveDirichletLZerosOnLine : Prop :=
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N), χ.IsPrimitive →
    ∀ s : ℂ, 0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2
```

Sutherland also prints the five statements fully elaborated (`pp.all`,
no notation/coercion/implicit hidden); output identical in both editions.

## Checked arithmetic consequences (not headline theorems; Cycle 24 material)

From the original proof combined with the independent Robin1984
formalisation (Sutherland, original page):

```lean
theorem robin_inequality :
    ∀ n : ℕ, 5040 < n →
      ((ArithmeticFunction.sigma 1 n : ℕ) : ℝ) <
        Real.exp Real.eulerMascheroniConstant * (n : ℝ) * Real.log (Real.log (n : ℝ))

theorem lagarias_inequality :
    ∀ n : ℕ, 0 < n →
      ((ArithmeticFunction.sigma 1 n : ℕ) : ℝ) ≤
        (harmonic n : ℝ) + Real.exp (harmonic n : ℝ) * Real.log (harmonic n : ℝ)

theorem cyclotomic_corrected_ideal_robin :
    ∀ (modulus : ℕ) [NeZero modulus],
      Robin1984.GRH.CorrectedIdealRobin (CyclotomicField modulus ℚ)
```

From the compact Sernau edition combined with schoenfeld-rh-lean
(Sutherland, shorter page):

```lean
theorem schoenfeld_strict_bound_iff_riemannHypothesis :
    (∀ x : ℝ, 73.2 ≤ x → |Chebyshev.psi x - x| < Real.sqrt x * Real.log x ^ 2 / (8 * Real.pi)) ↔
      RiemannHypothesis

theorem schoenfeld_strict_bound :
    ∀ x : ℝ, 73.2 ≤ x → |Chebyshev.psi x - x| < Real.sqrt x * Real.log x ^ 2 / (8 * Real.pi)
```

## Axiom audit (all five headline theorems, every edition)

`#print axioms` gives `propext`, `Classical.choice`, `Quot.sound` only
(Sutherland, both pages; Sernau README). No `sorryAx`, no project
axioms. Original: 15 axioms in the environment, all in Lean core `Init`.

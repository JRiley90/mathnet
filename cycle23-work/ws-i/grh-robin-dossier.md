# WS-I — GRH-Dirichlet and Robin dossiers (Cycle 24 candidates)

Companion to rh-dossier.md. Neither theorem is proposed for Cycle 23
admission; this file records exactly what a Cycle 24 admission would
need and what already passes. Sources: S1–S6 in sources-opened.md
(accessed 6 Dec 2026); Mathlib grep in mathlib-statement-grep.txt.

---

## 1. GRH for Dirichlet L-functions

### 1.1 Statement

Headline theorems 3–5 (headline-theorems.md). The canonical form for a
MATHNET record is theorem 5 (primitive characters), with theorem 4
(all characters, zeros in the strip) and theorem 3 (nonvanishing for
Re s > 1/2) as companion statements:

```lean
theorem LFunction_eq_zero_re_of_isPrimitive :
  ∀ (N : ℕ) [NeZero N] (χ : DirichletCharacter ℂ N), χ.IsPrimitive →
    ∀ s : ℂ, 0 < s.re → s.re < 1 → DirichletCharacter.LFunction χ s = 0 → s.re = 1 / 2
```

Informal: for every primitive Dirichlet character χ, every zero of
L(χ, s) with 0 < Re s < 1 has Re s = 1/2. Proposed legacy id:
`grh-dirichlet`. Field "Number theory", discipline "number theory".

### 1.2 Verification coverage — same as RH, already complete

GRH-Dirichlet is not a separate verification event: theorems 3–5 were
checked in the same runs as RH, in every edition:

- Original (S3): all five theorems compiled, standard axioms only,
  kernel-replayed, export accepted by nanoda/con-leche/lean4lean/Lean
  default+paranoid kernels; con-leche/con-ron `--compare` confirm all
  five against the Mathlib-only challenge; Comparator "Your solution is
  okay!".
- Sernau readable + compact (S4): same coverage, `lake comparator
  --paranoid` passes for both editions.
- Joint statement (S2) certifies the RH statement and proof by name;
  its four criteria (vetted statement / compilation / comparator /
  kernel acceptance) were applied to the five-theorem challenge, and
  Sutherland's logs record all five individually. A GRH record's L3
  basis would cite S3+S4 as primary, S2 for the criteria framework.
- Arithmetic cross-check: `cyclotomic_corrected_ideal_robin` follows
  from theorem 4 through Robin1984's
  `dirichletGRH_iff_cyclotomicCorrectedIdealRobin`, whose hypothesis is
  word-for-word theorem 4's statement (S3) — an independent
  formalisation consuming GRH-Dirichlet as a hypothesis and producing a
  zeta-free statement about cyclotomic fields.

L4 (machine re-verification by independent parties/kernels) is present
on the same evidence as RH. L1/L2 would mirror RH's architecture record
(the proof proves `grh` first — no Dirichlet L-function vanishes for
Re s > 1/2 — and derives RH from it; GUIDE §1). L5: not_applicable on
the same grounds as RH (universal over all moduli, characters and
zeros; no exact finite instance procedure) — Cycle 24 must extend the
L5 allowlist with its own justification.

### 1.3 The blocker: no vetted Mathlib statement definition

Grep at MATHNET's pin fc4f59e (mathlib-statement-grep.txt §4–5): **no**
`GeneralizedRiemannHypothesis`/`GRH` statement definition exists in
Mathlib. The ingredients exist and are Mathlib's:

- `DirichletCharacter.LFunction` — `Mathlib/NumberTheory/LSeries/DirichletContinuation.lean:60`
- `DirichletCharacter.IsPrimitive` — `Mathlib/NumberTheory/DirichletCharacter/Basic.lean:291`

but the GRH proposition itself (`DirichletLZerosOnLine`,
`PrimitiveDirichletLZerosOnLine`) is defined in the proof's own
`Statements.lean`, which imports only Mathlib. The comparator evidence
is therefore one step weaker than RH's: for RH, the proved statement
*is* Mathlib's pre-existing vetted def; for GRH, the proved statement
is a short, human-readable def over Mathlib notions, matched by
comparator against a Mathlib-only challenge file, with `pp.all`
elaborations published (S4). That is strong, but MATHNET's T20
community-certification guard currently requires
`statement_declaration == mathlib_declaration` with a Mathlib file/line
— a shape GRH cannot satisfy today.

Cycle 24 remedies (either suffices; coordinator/Gemini to choose):

1. **Upstream first (preferred):** propose a `GeneralizedRiemannHypothesis`
   def for Mathlib (or wait for the community repo
   leanprover-community/riemann-hypothesis to upstream one), then admit
   GRH against the vetted def exactly as RH. No new verification needed:
   comparator can re-match the existing exports against the upstreamed
   statement.
2. **Guard extension:** extend T20 with a second certification shape —
   "comparator-checked external statement": statement def in a file
   importing only Mathlib, verbatim def recorded in the FML record,
   `pp.all` elaboration on record, comparator + con-leche/con-ron
   `--compare` passes, and every notion in the def grepped to a Mathlib
   declaration at the pin. The FML `mathlib_declaration` would name the
   external def with `declaration_home: "external_comparator_checked"`
   and file/line pointing at the challenge file. This is honest but
   weaker than (1); the record must say so.

Until one remedy lands, GRH-Dirichlet stays a **Cycle 24 candidate,
evidence-complete, statement-home-blocked**. Proposed edge when
admitted: `grh-dirichlet → riemann-hypothesis` relationship
`generalises` (GRH contains RH as the trivial-character case; in the
formal proof `grh` is proved first and RH derived — note must record
both directions of that relationship precisely: statement-level
generalisation, proof-level derivation RH-from-GRH).

Boundary (must appear on the GRH card): GRH for Dedekind zeta
functions (ERH), Hecke L-functions beyond Dirichlet, Selberg-class and
automorphic L-functions (grand RH) remain **unproven** (S3 scope
sentence; S6). Alpöge expects ERH "with more time" (S1) — expectation
is not proof and must not be recorded as such.

---

## 2. Robin's inequality

### 2.1 Statement

For all n > 5040: σ(n) < e^γ · n · log log n, where σ(n) is the sum of
divisors of n and γ is the Euler–Mascheroni constant. Lean form
(checked, S3):

```lean
theorem robin_inequality :
    ∀ n : ℕ, 5040 < n →
      ((ArithmeticFunction.sigma 1 n : ℕ) : ℝ) <
        Real.exp Real.eulerMascheroniConstant * (n : ℝ) * Real.log (Real.log (n : ℝ))
```

Proposed legacy id: `robin-inequality`. Field "Number theory".

### 2.2 Why it is now unconditional

Robin (1984) proved RH ⟺ Robin's inequality. The equivalence is
formalised in the independent Robin1984 project (kimihiro64/Robin1984),
itself put through Comparator/con-leche/con-ron/nanoda checks (S3).
Combined with Alpöge's `riemannHypothesis`, `robin_inequality` compiles
with standard axioms only and passes con-leche/con-ron `--compare`
against a Mathlib-only arithmetic challenge (S3). So Robin's inequality
is an unconditional theorem as of Nov 2026, with a complete formal
trail: RH (community-certified) + Robin equivalence (independently
formalised and comparator-checked).

### 2.3 Mathlib declaration grep

At fc4f59e (mathlib-statement-grep.txt §6): **no** Robin-inequality
declaration in Mathlib. Ingredients exist:

- `ArithmeticFunction.sigma` — `Mathlib/NumberTheory/ArithmeticFunction/Misc.lean:145`
  (`sigma_one_apply`: σ 1 n = ∑ d ∈ divisors n, d)
- `Real.eulerMascheroniConstant` — `Mathlib/NumberTheory/Harmonic/EulerMascheroni.lean`

So a Cycle 24 FML record cannot point at a Mathlib theorem
declaration; its `mathlib_declaration` problem mirrors GRH's. But
Robin's statement is short and built entirely from Mathlib notions,
and Sutherland publishes its full `pp.all` elaboration (21 named
constants; meaning depends on 2,050 Mathlib/core declarations, S3).
The same two remedies as §1.3 apply; remedy 2 (comparator-checked
external statement) fits Robin naturally because the arithmetic
challenge file already exists and was comparator-checked. A MATHNET
record could alternatively formalise Robin's statement as a MATHNET
`example` over Mathlib notions and cite the external proof — but
MATHNET cannot type-check the external proof locally, so the record
would still need the community-certification basis with the Robin1984
+ Alpöge combination as its certification evidence. Coordinator to
choose; dossier recommendation: admit Robin in Cycle 24 under the
extended T20 shape (remedy 2), with GRH following remedy 1 if an
upstream def appears, else remedy 2.

### 2.4 L5 exact-check feasibility — feasible, spec below

Unlike RH, Robin's inequality has exact finite instances: σ(n) is an
exact integer, and the transcendental side e^γ·n·log log n can be
bounded rigorously with rational interval arithmetic. A MATHNET L5
"pass" for Robin is honestly achievable:

- **σ(n) exact:** divisor enumeration (cross-checked by prime
  factorisation σ formula) in Python integers — exact.
- **γ bounds:** γ = lim (H_N − ln N). Rigorous rational bounds:
  H_N − ln(N+1) < γ < H_N − ln N + 1/(2N) style estimates reduce γ
  bounds to ln bounds. ln bounds: ln((1+y)/(1−y)) = 2(y + y³/3 + …)
  with rational y and a geometric tail bound — exact Fractions.
  Achievable width: γ to within 10⁻⁹ with modest N (γ ≈ 0.5772156649).
- **e^γ bounds:** exp via Taylor series with rational remainder bound
  (alternating/geometric tail) on the γ interval — exact Fractions;
  e^γ ≈ 1.78107241799, interval width < 10⁻⁸ easily.
- **log log n bounds:** same ln machinery applied twice; for n > 5040,
  log n > 8.5, log log n > 2.14, well away from singularities.
- **Decision rule:** instance n passes iff σ(n) < (lower bound of
  e^γ)·n·(lower bound of log log n) as exact Fractions. The margin:
  at n = 5040 the inequality *fails* (σ(5040) = 19344 >
  e^γ·5040·log log 5040 ≈ 19237.06 — computed by WS-I, exact σ,
  decimal RHS for orientation only), which is why the theorem starts
  at 5041. For n ∈ (5040, 20000] the worst-case margin must be
  measured by the check itself; interval widths ~10⁻⁸ relative are
  far below any plausible margin in that range (σ(n)/(n log log n)
  approaches e^γ only along colossally abundant n at astronomical
  scales; at n ≤ 20000 the ratio stays visibly below e^γ — the check
  script must report the minimum margin and fail closed if any
  instance is undecided at the computed interval width, widening
  precision rather than guessing).
- **Scope honesty:** L5 verifies instances n ∈ (5040, N] for a stated
  N (recommend N = 20000, runtime trivial); the universal statement
  rests on RH + Robin 1984, not on the instances. Note text must say
  "instance test — not a proof", matching existing L5 notes.
- **Wrong-variant self-test (house rule):** the comp script must
  include deliberately wrong variants that FAIL (e.g. threshold 5040
  included → must fail at n = 5040; constant e^γ replaced by 1.78 →
  must fail somewhere; σ replaced by d(n) divisor count → must fail).

Verdict: **L5 pass feasible for Robin** with exact Fraction interval
arithmetic; no floating-point anywhere in the decision path.

### 2.5 Edges and levels sketch (Cycle 24)

- Edge: `robin-inequality → riemann-hypothesis`, relationship
  `proves_using` (Robin's recorded proof: Robin 1984 equivalence +
  Alpöge RH; the equivalence direction RH ⇒ Robin is the proof step).
  Confidence `traced` (Robin1984 formalisation + S3 combined check).
  RH gains Robin as dependent (T13f symmetry).
- Also `robin-inequality → c-prime`? σ(n) is divisor sums, not prime
  definitions; the proof's content is RH + equivalence. Skip concept
  edge; `c-div` uses_definition is defensible (σ is defined via
  divisors) — coordinator judgement; dossier leans include
  `uses_definition c-div` (σ 1 n = ∑ d ∈ divisors n, d is the working
  definition, Misc.lean:171).
- Level 0: divisor sums and the 5040 boundary (σ(5040) = 19344 breaks
  the bound; σ(5041) = 5113 satisfies it easily — exact numbers,
  WS-I computed). Level 1: statement + equivalence with RH. Level 2:
  Robin 1984 equivalence architecture + RH citation (the equivalence
  proof itself is literature; MATHNET records its statement and the
  formal trail, not a re-proof).

### 2.6 Lagarias and Schoenfeld (recorded for completeness)

Lagarias's criterion (σ(n) ≤ H_n + e^{H_n} log H_n, all n ≥ 1) is
checked in the same combined run (S3) and could be a later candidate;
Schoenfeld's explicit ψ bound is checked via the compact edition (S4).
Neither is proposed now; both strengthen RH's Level 1 "checkable face"
in the Cycle 23 RH record (Schoenfeld form quoted there).

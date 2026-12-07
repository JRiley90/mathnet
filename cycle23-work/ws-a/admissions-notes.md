# MATHNET Cycle 23 — WS-A admissions notes

Date: 2026-12-06. Bundle: `cycle23-work/ws-a/admissions-bundle.json`.
Builder: `cycle23-work/ws-a/build_bundle23.py`. Validator:
`cycle23-work/ws-a/validate_bundle23.py` (output:
`cycle23-work/ws-a/validate-bundle23-output.txt`).

**Status in one line:** the bundle is structurally complete and
validator-PASS, but it is **pre-pipeline**. WS-B must run the Lean
pipeline + computational checks, fill observed axioms and mint
`MN-VRF-000032..41` before the coordinator stages. Nothing in this
bundle claims independent human review: every new record is
`human_review_status: unreviewed`.

## Bundle counts

| section | count |
|---|---:|
| theorems | 5 (`MN-THM-000027..31`) |
| proofs | 10 (`MN-PRF-000049..58`, main + independent per theorem) |
| formal_proofs | 10 (`MN-FML-000031..40`) |
| sources | 11 (`MN-SRC-000069..79` as a contiguous set) |
| contributors | 1 (`MN-CON-000027` Michel Rolle) |
| concepts | 1 (`c-limit`) |
| dependencies | 20 (`MN-DEP-000053..72`) |
| pathways_updated | 2 (`MN-PTH-000003`, `MN-PTH-000004`) |
| existing_theorem_updates | 6 |
| guided_paths (new) | 0 |
| guided_path_updates | 2 (`MN-GP-000003`, `MN-GP-000001`) |
| graph_positions | 5 (provisional) |
| vrf_mints | 0 (WS-B fills) |

Expected staged totals after WS-B + coordinator staging: theorems
31, proofs 58, formal proofs 40, verification runs 41,
dependencies 72, sources 79, contributors 27, concepts 8,
pathways 4, guided paths 3.

## Per-theorem admission checklist

Checklist key: **S** statement source-verified by ≥2 distinct
non-Mathlib parties (+ Mathlib formal source); **D** Mathlib
declaration matches the recorded statement at pinned rev
`fc4f59e`; **R** two genuinely distinct recorded routes;
**E** prerequisites/dependents symmetric with theorem→theorem
edges; **L** Levels 0–2 complete (3–4 generator-derived);
**A** author/date credited by name or plainly unknown;
**P** pipeline/axioms/comp-checks (WS-B, pending for all five).

| theorem | S | D | R | E | L | A | P | verdict |
|---|---|---|---|---|---|---|---|---|
| #27 √p `MN-THM-000027` | PASS (ChiliMath, Khan Academy, Mizar + Mathlib) | PASS (`Nat.Prime.irrational_sqrt`:135) | PASS (valuation parity vs descent) | PASS | PASS | unknown plainly | pending WS-B | **admit** |
| #28 Rolle `MN-THM-000028` | PASS (Wikipedia, OpenStax + Mathlib) | PASS with nuance (HasDerivAt primary :54; deriv companion :61) | PASS (EVT citation vs sequence re-derivation) | PASS | PASS | Rolle 1691 qualified; Cauchy 1823 noted | pending WS-B | **admit** |
| #29 MVT `MN-THM-000029` | PASS (OpenStax, Wikipedia + Mathlib) | PASS (HasDerivAt :124; deriv :154) | PASS (Rolle citation vs direct EVT) | PASS | PASS | Lagrange 1797; Cauchy 1823 noted | pending WS-B | **admit** |
| #30 Squeeze `MN-THM-000030` | PASS (Wikipedia, OpenStax + Mathlib) | PASS (filter form :231; eventually :220) | PASS (ε–N vs liminf/limsup) | PASS | PASS (level 4, see below) | unknown plainly | pending WS-B | **admit** |
| #31 EVT `MN-THM-000031` | PASS (Wikipedia, LibreTexts, UMass Boston + Mathlib) | PASS (max :273 / min :255 conjunction) | PASS (sequential vs compact-image) | PASS | PASS | Bolzano 1830s + Weierstrass | pending WS-B | **admit** |

Validator result: `STRUCTURAL RESULT: PASS` (1000 checks), one
warning for the pre-existing `MN-PTH-000003` ordering anomaly
(√2's FTA prerequisite sits later in that pathway — base state
since before Cycle 23, untouched). Staging readiness is
correctly reported BLOCKED until WS-B supplies VRF mints, the
pipeline SHA, observed axioms and comp-check results.

## #27 Irrationality of √p for prime p — `MN-THM-000027`

- Field `Number theory`, level 3, difficulty `intermediate`,
  legacy `sqrt-p`. Author: **unknown** plainly (standard
  consequence of unique factorisation; the √2 case is
  classical). Technique bucket: `Contradiction`.
- Prerequisites: `MN-THM-000002` (generalises), `MN-THM-000005`
  FTA, `MN-THM-000006` Euclid, `MN-THM-000022` Well-Ordering.
  Dependents: none.

### Sources (opened live 2026-12-06)

1. **ChiliMath** (`MN-SRC-000069`, party ChiliMath) —
   <https://www.chilimath.com/lessons/basic-math-proofs/proof-the-square-root-of-a-prime-number-is-irrational/>
   - Statement: “If p is a prime number, then √p is irrational.”
   - Prime definition: a positive integer greater than 1 with
     exactly two positive divisors, 1 and itself.
   - Proof core: from `a² = p·b²`, “the prime factorization of
     a² is a product of unique prime numbers with even powers”,
     while `p·b²` gives p an odd power `2k+1` (Case 1) or `1`
     (Case 2) — “a contradiction” in both cases; FTA named as
     central to the proof.
2. **Khan Academy** (`MN-SRC-000070`, party Khan Academy) —
   <https://en.khanacademy.org/math/algebra-home/alg-intro-to-algebra/alg-proofs-concerning-irrational-numbers/v/proof-that-square-root-of-prime-number-is-irrational>
   - Aim: “show that the square root of any prime number is
     irrational.”
   - Argument: irreducible `a/b`, `b²·p = a²`, “a squared is a
     multiple of p”, so p is in the prime factorisation of `a²`,
     hence p is a factor of a; the same argument makes p a
     factor of b — contradiction with co-prime.
3. **Mizar IRRAT_1** (`MN-SRC-000079`, party Mizar Mathematical
   Library; Freek Wiedijk) —
   <https://mizar.uwb.edu.pl/version/7.11.06_4.150.1103/mml/irrat_1.miz>
   (verified via live search fetch 2026-12-06).
   - Th1: “p is prime implies sqrt p is irrational.”
   - Minimal denominator: A5 chooses n with `n<=n1` for every
     competing denominator; `p divides m^2 … then p divides m`;
     closing `p*n1>1*n1 hence contradiction by A5`.

### Routes (genuinely distinct)

- Main `MN-PRF-000049`: valuation parity via FTA — count p in
  `a² = p·b²` (even vs odd). Spends FTA uniqueness; no
  lowest-terms assumption.
- Independent `MN-PRF-000050`: minimal-denominator descent —
  least denominator by well-ordering, Euclid twice (`p|a²⇒p|a`,
  then `p|b`), smaller denominator. Counts nothing; spends
  Euclid + well-ordering instead of FTA.

### Formalisation

- Primary `MN-FML-000031`: `Nat.Prime.irrational_sqrt`,
  `Mathlib/NumberTheory/Real/Irrational.lean:135`. `√p`
  elaborates as `Real.sqrt (p : ℝ)`. Mathlib proves it via
  `irrational_sqrt_natCast_iff.mpr hp.not_isSquare`.
- Companion `MN-FML-000032`: `irrational_sqrt_natCast_iff`
  (line 127), `Irrational (√n) ↔ ¬IsSquare n` — the exact
  boundary of the parity phenomenon.
- Planned VRFs: FML31→`MN-VRF-000032`, FML32→`MN-VRF-000033`.

## #28 Rolle's Theorem — `MN-THM-000028`

- Field `Analysis`, level 4, difficulty `intermediate`, legacy
  `rolle`. Author: Michel Rolle (`MN-CON-000027`, new), date
  “1691 (Rolle, polynomial case); general theorem first proved
  by Cauchy, 1823”. Technique bucket: `Direct / Constructive`.
- Prerequisites: `MN-THM-000024` Completeness, `MN-THM-000026`
  Bolzano–Weierstrass, `MN-THM-000031` EVT. Dependents:
  `MN-THM-000029` MVT.

### Sources (opened live 2026-12-06)

1. **Wikipedia** (`MN-SRC-000071`, party Wikipedia community) —
   <https://en.wikipedia.org/wiki/Rolle%27s_theorem>
   - Statement: “If a real function f is continuous on a proper
     closed interval [a, b], differentiable on the open interval
     (a, b), and f(a) = f(b), then there exists at least one c
     in the open interval (a, b) such that f′(c)=0.”
   - History: “Rolle's 1691 proof covered only the case of
     polynomial functions … The theorem was first proved by
     Cauchy in 1823 as a corollary of a proof of the mean value
     theorem.” Bhāskara II stated an early form in the 12th
     century without a modern formal proof.
   - Proof: “by the extreme value theorem attains both its
     maximum and its minimum”; interior extremum + Fermat gives
     derivative zero. Completeness is required (counterexample
     over ℚ: `f(x)=(x²−2)²` on `[0,2]∩ℚ`).
2. **OpenStax Calculus Volume 1 §4.4** (`MN-SRC-000072`, party
   OpenStax / Strang & Herman) —
   <https://openstax.org/books/calculus-volume-1/pages/4-4-the-mean-value-theorem>
   - Theorem 4.4: “Let f be a continuous function over the
     closed interval [a,b] and differentiable over the open
     interval (a,b) such that f(a)=f(b). There then exists at
     least one c∈(a,b) such that f′(c)=0.”
   - Proof Case 2: “by the extreme value theorem, it has an
     absolute maximum … the absolute maximum must occur at an
     interior point c∈(a,b). Because f has a maximum at an
     interior point c, and f is differentiable at c, by
     Fermat's theorem, f′(c)=0.” Differentiability warning:
     `f(x)=|x|−1` on `[−1,1]`.

### Routes

- Main `MN-PRF-000051`: EVT + Fermat (three cases; constant
  case discharged first). Author unknown for this modern
  organisation (Rolle 1691 polynomial-only; Cauchy 1823 via
  MVT).
- Independent `MN-PRF-000052`: supremum + maximising sequence —
  boundedness and attainment re-derived from
  Bolzano–Weierstrass + completeness, then Fermat. The
  independence is organisational (no EVT citation); the record
  says plainly that EVT's content is re-proved inline.

### Formalisation (the deriv nuance)

- Primary `MN-FML-000033`: `exists_hasDerivAt_eq_zero`,
  `Mathlib/Analysis/Calculus/LocalExtr/Rolle.lean:54` —
  `(hab : a < b) (hfc : ContinuousOn f (Icc a b)) (hfI : f a = f b)
  (hff' : ∀ x ∈ Ioo a b, HasDerivAt f (f' x) x) : ∃ c ∈ Ioo a b,
  f' c = 0`. This matches the classical hypotheses exactly.
  Mathlib proves it via `exists_isLocalExtr_Ioo`, whose proof
  spends `isCompact_Icc.exists_isMinOn/exists_isMaxOn` — the
  EVT step.
- Companion `MN-FML-000034`: `exists_deriv_eq_zero` (line 61).
  It does **not** assume differentiability: Mathlib's `deriv`
  is 0 where f is not differentiable (junk value), so in that
  edge case the conclusion can hold by convention. Recorded as
  companion only, with the nuance on the FML and in the
  Level 2 misconceptions.
- Planned VRFs: FML33→`MN-VRF-000034`, FML34→`MN-VRF-000035`.

## #29 Mean Value Theorem — `MN-THM-000029`

- Field `Analysis`, level 4, difficulty `intermediate`, legacy
  `mvt`. Author: Joseph-Louis Lagrange (`MN-CON-000018`,
  reused), date “1797 (Lagrange); modern form stated and proved
  by Cauchy, 1823”. Technique bucket: `Direct / Constructive`.
- Prerequisites: `MN-THM-000028` Rolle, `MN-THM-000031` EVT.
  Dependents: none.

### Sources (opened live 2026-12-06)

1. **OpenStax §4.4** (`MN-SRC-000072`, shared with Rolle) —
   Theorem 4.5 statement; “The proof follows from Rolle's
   theorem by introducing an appropriate function that
   satisfies the criteria of Rolle's theorem”; gap function:
   “Let g(x) denote the vertical difference between the point
   (x,f(x)) and the point (x,y) on that line … g(a)=0=g(b)”.
2. **Wikipedia** (`MN-SRC-000073`, party Wikipedia community) —
   <https://en.wikipedia.org/wiki/Mean_value_theorem>
   - Statement: continuous on `[a,b]`, differentiable on
     `(a,b)`, exists c with `f'(c)=(f(b)-f(a))/(b-a)`.
   - Proof: “Define g(x)=f(x)-rx … choose r so that g
     satisfies the conditions of Rolle's theorem …
     r=(f(b)-f(a))/(b-a). By Rolle's theorem … g'(c)=0 …
     f'(c)=r.”
   - History: Parameshvara (1380–1460) special case; Rolle
     1691 restricted form; “The mean value theorem in its
     modern form was stated and proved by Augustin Louis Cauchy
     in 1823.” Lagrange 1797 priority (*Théorie des fonctions
     analytiques*) is recorded on the theorem/proof notes.

### Routes

- Main `MN-PRF-000053`: reduction to Rolle via `g(x)=f(x)−r·x`,
  credited to Cauchy (`MN-CON-000015`), 1823.
- Independent `MN-PRF-000054`: direct EVT + Fermat on the
  secant gap `h(x)=f(x)−[f(a)+r(x−a)]`, never citing Rolle.
  Honestly labelled: Rolle's proof re-run on h with the
  citation removed — independence is “ingredients spent
  directly”, not new machinery.

### Formalisation

- Primary `MN-FML-000035`: `exists_hasDerivAt_eq_slope`,
  `Mathlib/Analysis/Calculus/Deriv/MeanValue.lean:124` —
  `∃ c ∈ Ioo a b, f' c = (f b - f a) / (b - a)`. Mathlib
  derives it from Cauchy's ratio form via Rolle
  (`exists_hasDerivAt_eq_zero'`).
- Companion `MN-FML-000036`: `exists_deriv_eq_slope` (line
  154). Unlike Rolle's deriv companion, it still assumes
  `DifferentiableOn ℝ f (Ioo a b)`, so `deriv f c` is genuine.
- Planned VRFs: FML35→`MN-VRF-000036`, FML36→`MN-VRF-000037`.

## #30 Squeeze Theorem — `MN-THM-000030`

- Field `Analysis`, level **4**, difficulty `introductory`,
  legacy `squeeze`. Author: **unknown** plainly (Archimedes/
  Eudoxus geometric ancestry; modern formulation attributed to
  Gauss; no traced first proof claimed). Technique bucket:
  `Direct / Constructive`.
- Prerequisites: `MN-THM-000024` Completeness (independent
  route only). Dependents: none.
- **Level decision:** level 4 despite the short proof — it
  sits in the Level 4 Real Analysis pathway, its Lean form is
  filter topology and its independent route is liminf/limsup,
  alongside IVT/BW at level 4. Difficulty `introductory`
  signals the proof's simplicity.

### Sources (opened live 2026-12-06)

1. **Wikipedia** (`MN-SRC-000074`, party Wikipedia community) —
   <https://en.wikipedia.org/wiki/Squeeze_theorem>
   - Statement: “g(x)≤f(x)≤h(x) and also suppose that
     lim g(x)=lim h(x)=L. Then lim f(x)=L.”
   - Sequence form: “If ∀n≥N … an ≤ bn ≤ cn, then (bn) also
     converges to ℓ.”
   - Liminf/limsup proof: “L=lim g ≤ lim inf f ≤ lim sup f ≤
     lim h=L, so all the inequalities are indeed equalities,
     and the thesis immediately follows.”
   - ε–δ proof: “We can choose δ:=min{δ1,δ2}. Then …
     −ε<g(x)−L≤f(x)−L≤h(x)−L<ε … which completes the proof.
     Q.E.D”; “The proof for sequences is very similar, using
     the ε-definition of the limit of a sequence.”
   - History: “first used geometrically by the mathematicians
     Archimedes and Eudoxus in an effort to compute π, and was
     formulated in modern terms by Carl Friedrich Gauss.”
     Statement reference: Sohrab, *Basic Real Analysis* (2003),
     p. 104.
2. **OpenStax §2.3** (`MN-SRC-000075`, party OpenStax / Strang
   & Herman) —
   <https://openstax.org/books/calculus-volume-1/pages/2-3-the-limit-laws>
   - Theorem 2.7: “If f(x)≤g(x)≤h(x) for all x≠a in an open
     interval containing a and lim f(x)=L=lim h(x) where L is a
     real number, then lim g(x)=L.” OpenStax states it without
     proof; proofs are sourced to `MN-SRC-000074`.

### Routes

- Main `MN-PRF-000055`: ε–N comparison (`N=max(N₁,N₂)`;
  function form `δ=min(δ₁,δ₂)`). Spends no completeness and no
  Archimedean property — N₁, N₂ come from the convergence
  hypotheses.
- Independent `MN-PRF-000056`: liminf/limsup squeeze — spends
  completeness for tail suprema/infima of the bounded f, never
  names an ε.

### Formalisation

- Primary `MN-FML-000037`:
  `tendsto_of_tendsto_of_tendsto_of_le_of_le`,
  `Mathlib/Topology/Order/Basic.lean:231` (alias
  `Filter.Tendsto.squeeze`, line 238). Signature order verified:
  `(hg) (hh) (hgf : g ≤ f) (hfh : f ≤ h)`. Recorded example is
  the sequence instance; `∀ n, g n ≤ f n` elaborates against
  `g ≤ f` by the Pi order (scratch-tested).
- Companion `MN-FML-000038`:
  `tendsto_of_tendsto_of_tendsto_of_le_of_le'` (line 220, alias
  `Filter.Tendsto.squeeze'` line 226) — eventually
  inequalities.
- Mathlib's statement is filter-general; the theorem record
  states sequence and function forms.
- Planned VRFs: FML37→`MN-VRF-000038`, FML38→`MN-VRF-000039`.

## #31 Extreme Value Theorem — `MN-THM-000031` (ADMIT)

**Decision: admit.** The Mathlib declarations match the
classical statement cleanly (max/min conjunction on `Icc a b`
via `isCompact_Icc`), both routes are source-verified, credit
is traced (Bolzano 1830s + Weierstrass), edges are honest, and
the Guided Path C extension adjacency (EVT→BW) is DEP-backed.
No checklist item is unclean.

- Field `Analysis`, level 4, difficulty `intermediate`, legacy
  `evt`. Authors: Bernard Bolzano (`MN-CON-000016`) + Karl
  Weierstrass (`MN-CON-000026`), date “1830s (Bolzano, Function
  Theory, unpublished until 1930); 1860 (Weierstrass)”.
  Technique bucket: `Direct / Constructive`.
- Prerequisites: `MN-THM-000024` Completeness, `MN-THM-000026`
  Bolzano–Weierstrass. Dependents: Rolle, MVT.

### Sources (opened live 2026-12-06)

1. **Wikipedia** (`MN-SRC-000076`, party Wikipedia community) —
   <https://en.wikipedia.org/wiki/Extreme_value_theorem>
   - Statement: “if a real-valued function f is continuous on
     the closed and bounded interval [a,b], then f must attain
     a maximum and a minimum, each at least once.”
   - History: “originally proven by Bernard Bolzano in the
     1830s in a work Function Theory but the work remained
     unpublished until 1930 … Both proofs involved what is
     known today as the Bolzano–Weierstrass theorem”; “In a
     formulation due to Karl Weierstrass, this theorem states
     that a continuous function from a non-empty compact space
     to a subset of the real numbers attains a maximum and a
     minimum.”
   - Proof: “by the Dedekind-completeness of the real numbers,
     the least upper bound (supremum) M of f exists … M − 1/n <
     f(dn) … The Bolzano–Weierstrass theorem tells us that
     there exists a subsequence {dnk}, which converges to some
     d … so M = f(d).”
   - Compact-image generalisation: “continuous functions can
     be shown to preserve compactness … f(K) is closed and
     bounded … f attains its supremum and infimum on any
     (nonempty) compact set K.”
2. **LibreTexts §4.1** (`MN-SRC-000077`, party LibreTexts /
   Hutchinson) —
   <https://math.libretexts.org/Courses/College_of_Southern_Nevada/Calculus_(Hutchinson)/04%3A_Applications_of_Derivatives/4.01%3A_Maxima_and_Minima>
   - Theorem 1 (EVT): continuous over closed bounded `[a,b]` ⇒
     a point with absolute maximum and a point with absolute
     minimum. Fermat's Theorem with one-sided quotient proof
     also verified here.
3. **UMass Boston MATH 140 proof PDF** (`MN-SRC-000078`, party
   University of Massachusetts Boston) —
   <https://www.math.umb.edu/~aleising/M140_2014_Fall/ExtremeValueTheorem_Proof.pdf>
   Direct page fetch failed in-session; verified via live
   search fetch 2026-12-06 (recorded honestly in
   `verified_live`): “If f(x) is a function defined and
   continuous on the closed interval [a,b], then f attains its
   maximum at some point c ∈ [a,b]”; outline “1.
   Bolzano-Weierstrass … 2. range bounded … 3. least upper
   bound exists … 4. attainment”.

### Routes

- Main `MN-PRF-000057` (Bolzano, 1830s): boundedness by BW
  contradiction → `M=sup f([a,b])` by completeness →
  maximising sequence `M−1/n<f(dₙ)≤M` → BW subsequence →
  continuity gives `f(d)=M`; minimum via `−f`.
- Independent `MN-PRF-000058` (Weierstrass, 1860): compact
  image — `[a,b]` compact (Heine–Borel), `f([a,b])` compact
  hence closed/bounded, supremum in the closure hence in the
  image. Spends completeness in the Heine–Borel step; the
  record says so. This is also Mathlib's route.

### Formalisation

- Primary `MN-FML-000039`: `IsCompact.exists_isMaxOn`,
  `Mathlib/Topology/Order/Compact.lean:273`.
- Companion `MN-FML-000040`: `IsCompact.exists_isMinOn`
  (line 255). Both FMLs share one conjunction `lean_source`
  (Cycle 22 companion pattern); `MN-PRF-000057` points at
  FML39. In Mathlib the minimum version is primitive
  (compact image + `exists_isLeast`); the maximum is derived
  by order duality.
- Planned VRFs: FML39→`MN-VRF-000040`, FML40→`MN-VRF-000041`.

## Declaration verification table (pinned Mathlib `fc4f59e`)

All lines re-grepped 2026-12-06 against
`lean-test/leantest/.lake/packages/mathlib`; the validator
re-checks each FML's file/line on every run.

| FML | declaration | file | line | role |
|---|---|---|---:|---|
| 000031 | `Nat.Prime.irrational_sqrt` | `Mathlib/NumberTheory/Real/Irrational.lean` | 135 | √p primary |
| 000032 | `irrational_sqrt_natCast_iff` | `Mathlib/NumberTheory/Real/Irrational.lean` | 127 | √p companion |
| 000033 | `exists_hasDerivAt_eq_zero` | `Mathlib/Analysis/Calculus/LocalExtr/Rolle.lean` | 54 | Rolle primary |
| 000034 | `exists_deriv_eq_zero` | `Mathlib/Analysis/Calculus/LocalExtr/Rolle.lean` | 61 | Rolle companion (deriv junk-value) |
| 000035 | `exists_hasDerivAt_eq_slope` | `Mathlib/Analysis/Calculus/Deriv/MeanValue.lean` | 124 | MVT primary |
| 000036 | `exists_deriv_eq_slope` | `Mathlib/Analysis/Calculus/Deriv/MeanValue.lean` | 154 | MVT companion |
| 000037 | `tendsto_of_tendsto_of_tendsto_of_le_of_le` | `Mathlib/Topology/Order/Basic.lean` | 231 | Squeeze primary |
| 000038 | `tendsto_of_tendsto_of_tendsto_of_le_of_le'` | `Mathlib/Topology/Order/Basic.lean` | 220 | Squeeze companion (eventually) |
| 000039 | `IsCompact.exists_isMaxOn` | `Mathlib/Topology/Order/Compact.lean` | 273 | EVT primary (max) |
| 000040 | `IsCompact.exists_isMinOn` | `Mathlib/Topology/Order/Compact.lean` | 255 | EVT companion (min) |

Lean scratch: all ten examples type-checked with `lake env
lean` (fully-qualified, no `open`) — file
`cycle23-work/ws-a/lean-examples-scratch.lean`. The validator
checks every bundle `lean_source` appears verbatim in that
scratch file. `VerifyClassics.lean` was not edited.

## Corrections to parent/Gemini candidate claims

1. **√p line:** brief said `Irrational.lean:137`; verified
   **135**. Line 139 is `irrational_sqrt_two`. (The target
   queue's rank-1 candidate line 137 is likewise superseded.)
2. **Rolle primary:** brief emphasised `exists_deriv_eq_zero`
   (line 61). The classical-matching primary is
   `exists_hasDerivAt_eq_zero` at **line 54**; the deriv
   version drops differentiability via the junk value and is
   companion only.
3. **MVT path:** correct path is
   `Mathlib/Analysis/Calculus/Deriv/MeanValue.lean`; primary
   line **124**, companion line **154**.
4. **Squeeze path:** correct file is
   `Mathlib/Topology/Order/Basic.lean` (not
   `Order/Filter/Tendsto.lean`); everywhere **231**, eventually
   **220**; argument order `hg hh hgf hfh` (`g ≤ f` before
   `f ≤ h`).
5. **EVT lines:** min **255**, max **273** in
   `Topology/Order/Compact.lean` — as briefed.
6. **Rolle credit:** “Michel Rolle (1691)” is incomplete
   without qualification — polynomial-only proof; general
   theorem first proved by Cauchy 1823; Bhāskara II early form
   12th century.
7. **MVT credit:** Lagrange 1797 priority, but the modern form
   was stated/proved by Cauchy 1823; Parameshvara special case
   earlier.
8. **EVT credit:** stronger than “Weierstrass (verify; Bolzano
   earlier partial)” — Bolzano originally proved EVT in the
   1830s (*Function Theory*, unpublished until 1930), with
   BW-involved proofs; Weierstrass gave the compact
   formulation. Both credited.
9. **Edges expanded beyond the brief's minimal list** for
   house route-ingredient honesty (see edge table):
   √p→Euclid, √p→Well-Ordering; Rolle→BW, Rolle→Completeness;
   MVT→EVT; Squeeze→Completeness; concept edges
   √p→c-prime/c-div/c-contra.

## Edge rationale (`MN-DEP-000053..72`)

Theorem→theorem edges drive prerequisites/dependents (T13f);
concept edges do not.

| DEP | edge | relationship | why |
|---|---|---|---|
| 053 | √p → FTA | proves_using | main route counts valuations; uniqueness makes counts comparable |
| 054 | √p → √2 | generalises | √2 is the case p=2; √2's proofs unchanged |
| 055 | √p → Euclid | proves_using | descent spends `p|a²⇒p|a` twice |
| 056 | √p → Well-Ordering | proves_using | least denominator exists |
| 057 | √p → c-prime | depends_on | primality is the hypothesis |
| 058 | √p → c-div | uses_definition | divisibility/valuation language throughout |
| 059 | √p → c-contra | proves_using | both routes are contradictions |
| 060 | Rolle → EVT | proves_using | main route attainment (OpenStax Case 2; Mathlib compactness) |
| 061 | Rolle → BW | proves_using | sequence route: boundedness + landing |
| 062 | Rolle → Completeness | proves_using | sequence route: sup/inf exist; Rolle fails over ℚ |
| 063 | Rolle → c-cont | depends_on | continuity hypothesis |
| 064 | MVT → Rolle | proves_using | main route is the Rolle reduction |
| 065 | MVT → EVT | proves_using | direct route spends EVT on the gap function |
| 066 | MVT → c-cont | depends_on | continuity hypothesis |
| 067 | Squeeze → Completeness | proves_using | liminf/limsup existence (independent route; main ε–N route spends none) |
| 068 | Squeeze → c-limit | depends_on | statement/proof are limit language |
| 069 | EVT → BW | proves_using | maximising sequence (Bolzano's shape) |
| 070 | EVT → Completeness | proves_using | sup exists; Heine–Borel rests on completeness |
| 071 | EVT → c-cont | depends_on | continuity hypothesis |
| 072 | BW → c-limit | depends_on | BW concludes subsequence convergence (existing theorem gains concept edge only) |

Existing-theorem dependents updates (T13f mirrors):
√2 `[]→[027]`; FTA append 027; Euclid append 027;
Well-Ordering append 027; Completeness append 028, 030, 031
(existing order preserved); BW `[]→[028, 031]`.

## Concept decision: add `c-limit`

**Add `c-limit` (“Limits & convergence”, sub `definitions`,
provisional x 600 y 80).** The Squeeze Theorem's statement and
main proof are entirely limit language (ε–N/ε–δ convergence).
Forcing `c-cont` (continuity & completeness) would be weak and
false; admitting Squeeze with no concept edge would break the
house pattern that ancestry names the definitions spent.
Edges: Squeeze→c-limit (DEP-000068) and
Bolzano–Weierstrass→c-limit (DEP-000072; BW's conclusion is
convergence of a subsequence). Rejected: IVT→c-limit (IVT's
statement is continuity; c-cont serves it), harmonic→c-limit
(recorded proof is block grouping; limit language secondary —
scope kept tight), Rolle/MVT→c-limit (derivative theorems;
c-cont + definitions serve them). Coordinator: stage23 must
merge `bundle["concepts"]` (Cycle 22 staging merged none).

## Pathways and guided paths

- `MN-PTH-000003` (Level 3): insert √p after FTA —
  `[002, 007, 006, 008, 005, 027, 003, 010, 012, 013, 014, 017,
  018, 019, 020]`. √p's prerequisites √2/Euclid/FTA are earlier
  in-path; Well-Ordering is in prerequisite pathway
  `MN-PTH-000002`.
- `MN-PTH-000004` (Level 4): `[024 Completeness, 025
  Archimedean, 030 Squeeze, 016 IVT, 026 BW, 031 EVT, 028
  Rolle, 029 MVT, 021 Cauchy–Schwarz]` — topological under the
  tt edges.
- `MN-GP-000003` “Building the Real Numbers”: append EVT
  (`MN-PRF-000057`) after BW; adjacency DEP-backed (EVT→BW);
  closing updated (EVT as the dividend Rolle/MVT spend).
- `MN-GP-000001` “The Road to the Irrationality of √2”: branch
  “The same summit by the high road” appends √p
  (`MN-PRF-000049`) after √2/`MN-PRF-000006`; adjacency
  DEP-backed (√p→√2 generalises); branch note/closing updated
  so the promised generalisation is now admitted. Marked
  recommended — coordinator may drop if Cycle 23 scope must
  stay GP-C only.

## Euclid VI.31 — still deferred

Re-confirmed 2026-12-06: grep of pinned Mathlib `Geometry/`
found similarity material (`EuclideanGeometry` similar-triangle
lemmas) but no VI.31 / similar-triangles Pythagoras
declaration. Target queue rank 2 stays deferred (coordinator
updates `model/target-queue.json`; WS-A only notes). The
rank-1 √p entry is admitted by this bundle and should be
removed by the coordinator at staging.

## WS-B handoff (exact)

1. **Imports to add to `VerifyClassics.lean`**
   (`Mathlib.NumberTheory.Real.Irrational` already imported):
   `Mathlib.Analysis.Calculus.LocalExtr.Rolle`,
   `Mathlib.Analysis.Calculus.Deriv.MeanValue`,
   `Mathlib.Topology.Order.Basic`,
   `Mathlib.Topology.Order.Compact`.
2. **Paste the ten `lean_source` texts verbatim** (Cycle 21/22
   precedent). They are the scratch-verified texts below and in
   `lean-examples-scratch.lean`:

```lean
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
```

3. **Run the pipeline; mint VRFs** FML31→`MN-VRF-000032`,
   32→33, 33→34, 34→35, 35→36, 36→37, 37→38, 38→39, 39→40,
   40→`MN-VRF-000041`; fill `bundle_notes.pipeline_run`
   (run file/SHA, result, checks, duration,
   `verifyclassics_sha256`, declarations, tight bounds)
   mirroring Cycle 22.
4. **Axioms:** every FML `axioms_used` is currently `[]` as a
   placeholder — explicitly **not** an observed zero-axiom
   claim (stated on each FML). Replace with observed axioms
   from the PASS run before staging.
5. **Computational checks** for `MN-THM-000027..31`; staging
   overwrites the `computational_checks` placeholders (status
   `pass`, PENDING summary) from the comp-checks run, as in
   Cycle 22.

## Coordinator handoff (stage23)

- Merge `concepts` (new `c-limit`); apply
  `guided_path_updates` by replace-by-id (full replacements,
  old revision histories carried); merge `graph_positions`;
  add `MN-THM-000027..31` to `MN-SRC-000008.supports_theorems`.
- Refuse staging until: `vrf_mints` has 10 records,
  `pipeline_run.verifyclassics_sha256` present, all
  `axioms_used` observed, comp-checks cover 27–31.
- Scope-note replacement: “Twenty-six classical theorems
  (Cycle 22: Path B & Path C admissions — Well-Ordering,
  Division Algorithm, Completeness, Archimedean Property,
  Bolzano–Weierstrass; six-layer evidence model, Proof Journey
  Levels 0-4, guided paths).” → “Thirty-one classical theorems
  (Cycle 23: Wave 4 analysis admissions — Irrationality of √p,
  Rolle, Mean Value, Squeeze, Extreme Value; six-layer
  evidence model, Proof Journey Levels 0-4, guided paths).”
  Keep the NQE 8.7 exclusion sentence verbatim.
- `model/evidence_layers.py` `TECHNIQUE_BUCKET`: `sqrt-p` →
  Contradiction; `rolle`, `mvt`, `squeeze`, `evt` → Direct /
  Constructive.
- `model/target-queue.json`: remove the admitted rank-1 √p
  entry; Euclid VI.31 stays rank 2 deferred.
- Re-pin T16 in `model/test_model.py`; add `_PILOT_L3` entries
  from `bundle_notes.pilot_l3_suggestions` (Rolle entry carries
  the deriv junk-value nuance and the EVT-compactness route);
  final graph layout (bundle positions provisional: √p
  (330,1150), Rolle (880,430), MVT (880,560), Squeeze
  (630,660), EVT (745,680); `c-limit` (600,80)).

## Open risks / honest gaps

- **Pre-pipeline by design:** proof evidence and FML logs
  reference planned VRFs; staging must stay blocked until WS-B
  mints confirm them. If the pipeline finds different axioms
  or a failure, the bundle's `verified` statuses must be
  revisited — they follow the Cycle 22 pre-mint convention.
- **UMass Boston PDF** (`MN-SRC-000078`): direct fetch failed;
  verified via live search fetch. EVT still has two fully
  opened sources (Wikipedia, LibreTexts) without it.
- **Mizar IRRAT_1** (`MN-SRC-000079`): verified via live search
  fetch. √p still has two fully opened sources (ChiliMath,
  Khan Academy) without it. Mizar is `MN-SRC-000079` because it
  was added after the initial 69–78 source plan; the bundle
  source list is ID-sorted and the id set 69–79 is contiguous.
- **Weierstrass 1860 date** is the weakest-dated credit: the
  opened Wikipedia lines verify the compact-formulation
  attribution; the year rests on search-captured history text.
  Bolzano 1830s is firmly sourced.
- **Rolle/MVT independent routes** share machinery with their
  main routes (attainment re-derived; Rolle re-run without
  citation). Both records state the relationship plainly
  rather than claiming stronger independence.
- **GP-000001 update** is recommended but optional scope;
  dropping it does not affect any checklist item.
- **Squeeze level 4** is a judgement call, justified above;
  difficulty `introductory` keeps the simplicity visible.

## Files produced

- `cycle23-work/ws-a/admissions-bundle.json`
- `cycle23-work/ws-a/admissions-notes.md` (this file)
- `cycle23-work/ws-a/validate_bundle23.py`
- `cycle23-work/ws-a/validate-bundle23-output.txt`
- `cycle23-work/ws-a/build_bundle23.py` (builder)
- `cycle23-work/ws-a/lean-examples-scratch.lean` (scratch
  type-check evidence)

No canonical model, `VerifyClassics.lean`, comp-check script,
prototype builder, graph/detail files, backlog, logs or target
queue were edited by WS-A.

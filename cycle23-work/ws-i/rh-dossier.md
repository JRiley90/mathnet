# WS-I — Riemann Hypothesis admission dossier (MATHNET Cycle 23)

**Verdict: ADMIT in Cycle 23, conditional on five mechanical staging
fixes (§9.3).** Every evidence item passes on primary sources opened
and read by WS-I on 6 Dec 2026. The five conditions are guard/generator
mechanics with exact remedies specified below; none needs new
evidence. If any condition is refused, the build fails closed (by
design) and admission slips to Cycle 24 with no evidence loss — the
exact blockers are listed in §9.3.

Proposed records: `proposed-records.json` (theorem MN-THM-000032,
proof MN-PRF-000059, formal proof MN-FML-000041, verification run
MN-VRF-000032, sources MN-SRC-000080…000085, contributors
MN-CON-000028…000031, ai_agent MN-AGT-000002, dependencies
MN-DEP-000073…000075). Companion files: `sources-opened.md`,
`mathlib-statement-grep.txt`, `headline-theorems.md`,
`grh-robin-dossier.md`.

Sources are cited as S1–S6 per sources-opened.md:
S1 Alpöge Remark · S2 Lean FRO + Mathlib Initiative joint statement ·
S3 Sutherland original-proof verification · S4 Sutherland
shorter-proof verification · S5 Sernau grh-lean (README/GUIDE/INDEX) ·
S6 Wikipedia (secondary map).

---

## 1. Source parties

### 1.1 Parties table (≥2 independent parties required; four primary parties on record)

| # | Party | Source (accessed 6 Dec 2026) | Independence | Exact claims verified (short quotes ≤25 words) |
|---|---|---|---|---|
| P1 | Levent Alpöge (Anthropic) | S1 https://alpo.ge/remark.pdf | Claimant. Not a verifier. | "I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis"; "Claude and I have also formalized the arguments without assumptions"; chain length √X was "Claude's suggested length of chain of theta lifts"; "I decided to only present Lean" |
| P2 | Lean FRO + Mathlib Initiative | S2 https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ (21 Nov 2026) | Independent of Anthropic; stewards of Lean/Mathlib. | "We have full confidence that Alpöge's proof of the Riemann Hypothesis is correct"; "We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct"; statement "carefully vetted by experts in Lean and number theory"; comparator tools "both confirming that the theorem proved in Alpöge's library is exactly Mathlib's statement" |
| P3 | Andrew Sutherland (MIT) | S3 https://math.mit.edu/~drew/grh/ · S4 https://math.mit.edu/~drew/shortgrh/ (both updated 27 Nov 2026, all checks finished) | Independent of Anthropic and of P2. Checks run with Claude Code (tooling only). | "The published Lean source compiles without errors, the five headline theorems depend only on the three standard axioms"; con-leche/con-ron `--compare` "each confirm all five theorems against the challenge"; "These checks show that Lean accepts proofs of the five stated theorems from the three standard axioms" |
| P4 | Luke Sernau + Anthropic colleagues + Claude | S5 https://github.com/lsernau/grh-lean @72fead10 (25 Nov 2026) | Same Anthropic circle as P1 — a distinct formalisation text, **not** independent authorship. | "A Lean 4 proof of the Riemann Hypothesis and of the Generalized Riemann Hypothesis for Dirichlet L-functions"; "The proof has passed machine checks only"; "No mathematician has read it through, and no paper comes with it" |
| P5 | Wikipedia community | S6 https://en.wikipedia.org/wiki/Alp%C3%B6ge%27s_proof_of_the_Riemann_hypothesis | Secondary synthesis. Map + reception only. | "As of 3 December 2026, a complete human-readable account of the proof has not been published in an academic journal"; grand/ERH/Selberg "remain unproven" |

Independence accounting for the T3 two-source rule: MATHNET
`status_sources` will carry P1, P2, P3 (×2 pages, one party), P4, P5
and MN-SRC-000008 (Mathlib community) — five distinct `source_party`
strings, of which P2 and P3 are fully independent of the claimant
circle. P1+P4 share Anthropic affiliation; the record's
`status_sources_note` states this plainly so the party count is never
read as five independent verifications. Verification independence
rests on P2+P3 (plus the unnamed dozens of compilers in S2 criterion 2
and the LUMI/Deicyde CI reproductions recorded in S3).

### 1.2 What was proved, exactly

Five headline theorems (headline-theorems.md, verbatim): Mathlib's
`RiemannHypothesis`; the same statement written out; Dirichlet
L-function nonvanishing for Re s > 1/2; Dirichlet zeros in the strip
lie on the line; the primitive-character form. RH is theorem 1.
GRH-Dirichlet is theorems 3–5 (Cycle 24 candidate, grh-robin-dossier.md).

### 1.3 Exclusions and boundaries

- **Excluded from evidence:** Zenodo "Twin Binder" (Oct 2026) and
  Alessandro Maria Masullo's draft (parent-task instruction). For the
  record, S6 reports Masullo's draft was found by a Lean checking
  project to contain gaps in a central formula and counterexamples to
  intermediate statements. Neither appears in any proposed record.
- **Unproven boundary (must appear on the RH card):** the extended RH
  for Dedekind zeta functions, GRH for the Selberg class, and the
  grand RH for automorphic L-functions remain unproven (S6; S3 scope
  sentence). Alpöge's remark expects ERH "with more time" (S1) — an
  expectation, not a result.
- **Clay prize:** separate process. CMI reaffirmed 4 Dec 2026 its
  two-year waiting rule (S6). MATHNET records mathematical status, not
  prize status; no record may imply the prize is awarded or decided.

---

## 2. Mathlib statement grep

Full output: `mathlib-statement-grep.txt` (read-only grep, 6 Dec 2026,
MATHNET pin fc4f59e).

- Exactly one hit for `RiemannHypothesis` in all of Mathlib:
  `Mathlib/NumberTheory/LSeries/RiemannZeta.lean:185`.
- Verbatim (lines 182–186):

```lean
/-- A formal statement of the **Riemann hypothesis** – constructing a term of this type is worth a
million dollars. -/
@[wikidata Q205966]
def RiemannHypothesis : Prop :=
  ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2
```

- Related declarations: `riemannZeta` (RiemannZeta.lean:121, `def
  riemannZeta := hurwitzZetaEven 0`), `completedRiemannZeta` (:68),
  `completedRiemannZeta₀` (:64), `riemannZeta_neg_two_mul_nat_add_one`
  (:173, the trivial zeros), `riemannZeta_one_sub` (:178, functional
  equation), `differentiableAt_riemannZeta` (:139).
- The `s ≠ 1` hypothesis exists because Mathlib's ζ takes a
  conventional value at its pole s = 1 (S3 explains this on the
  record). The excluded zeros `s = -2 * (n + 1)` are exactly the
  trivial zeros.

**How we know the proved statement == Mathlib's statement.** Three
independent legs, all opened:

1. **Same def, imported.** Headline theorem 1 is
   `theorem riemannHypothesis : RiemannHypothesis` where
   `RiemannHypothesis` is Mathlib's def (S3 prints the def from
   `Mathlib/NumberTheory/LSeries/RiemannZeta.lean`; S4: `Statements.lean`
   "states the theorems in Mathlib's terms" and imports only Mathlib).
2. **Comparator matching.** A community challenge file isolating the
   statement and importing only Mathlib was compared against the
   proof's theorem by two independent tools (`comparator` and
   `con-leche --compare`), "both confirming that the theorem proved in
   Alpöge's library is exactly Mathlib's statement" (S2 criterion 3).
   S3/S4 add con-ron `--compare` and full `lake comparator` runs
   ("Your solution is okay!") on both the original and both Sernau
   editions, plus published `pp.all` elaborations with no hidden
   notation/coercion/implicit (S4).
3. **Arithmetic cross-check bypassing ζ.** The proof combined with the
   independent Robin1984 formalisation yields `robin_inequality` and
   `lagarias_inequality` — statements with no mention of ζ zeros —
   comparator-checked against a Mathlib-only arithmetic challenge
   (S3). If Mathlib's ζ/RH defs were somehow vacuous or mis-stated in
   a way that made RH trivial, these purely arithmetic consequences
   (which are classically *equivalent* to RH) would not follow. This
   closes the "wrong definition" failure mode from the arithmetic
   side. Schoenfeld's ψ-bound equivalence (S4) closes it from the
   prime-counting side.

**Cross-version caveat (recorded, not hidden).** The original proof
used Mathlib 0df444a3 (v4.33.1), Sernau used 56a00585 (Lean v4.35.0),
MATHNET's pin is fc4f59e (v4.36.0). Sutherland compared the original
and Sernau challenge exports declaration by declaration: the top-level
definitions the statements are built from (`riemannZeta`,
`RiemannHypothesis`, `DirichletCharacter`,
`DirichletCharacter.LFunction`, `ZMod.LFunction`,
`HurwitzZeta.hurwitzZeta`, `mellin`, `Complex.Gamma`, `Real`,
`Complex`) are the same terms in both; 10,750 of 50,232 same-name
lower declarations differ in some respect, and "we have not checked
formally that the two versions are equivalent" (S4). WS-I's grep
confirms the statement *text* at fc4f59e is character-identical to
the certified text. The proposed FML record carries this caveat
verbatim in `mathlib_line_note`: certification targeted the
0df444a3/56a00585 statements whose top-level terms were verified
identical; full cross-version equivalence is unproven. Residual risk
is confined to lower-level Mathlib refactoring between Aug–Oct 2026
changing the *meaning* of `riemannZeta` while keeping its top-level
term identical — the Robin/Schoenfeld arithmetic cross-checks (leg 3)
bound this risk from outside the ζ definition entirely.

---

## 3. L3 basis analysis (Machine Formal Verification)

### 3.1 Which limb of Directive v2.0 applies

Directive v2.0: "VERIFIED requires successful compilation against the
recorded environment (Lean) or a separate reproducible process
(independent reproduction)." MATHNET cannot re-type-check 17.4M lines
(original) or ~300k lines (readable) locally — the readable edition's
full paranoid check needs 332 GB RAM (S4); MATHNET's local pipeline
replays one small file against a pre-built cache. **The second limb
applies: a separate reproducible process** — export-format compilation
plus multiple independent kernels (including formally verified
third-party kernels) plus comparator statement checking plus
standard-axioms-only audit, executed and published by parties
independent of the claimant (P2, P3), with reproduction instructions
anyone can re-run (S3/S4 "Check it yourself" sections). The FML
record therefore carries `verification_basis:
"community_certification"` and must pass guard T20 (complete
certification evidence or fail closed).

### 3.2 Precise boundary wording MATHNET must carry

In the FML record, the VRF log, the proof's L3 evidence note and the
theorem card (via generator), the wording is:

> "Community-certified formal proof. MATHNET did not type-check this
> proof locally. The Lean FRO and Mathlib Initiative certified the
> statement and proof on 21 Nov 2026; Andrew Sutherland (MIT)
> independently compiled all 175,187 modules, replayed every module
> through the Lean kernel, and obtained acceptance of the exported
> proof from Lean's default and paranoid kernels and from the
> independent kernels nanoda, con-leche, con-ron and lean4lean, with
> comparator statement matching against Mathlib's `RiemannHypothesis`
> and only the standard axioms `propext`, `Classical.choice`,
> `Quot.sound`. The shorter Sernau editions (readable ~300k lines,
> compact ~76k lines) passed the same checks on 25–26 Nov 2026."

The words "type-checked locally", "MATHNET verified" (unqualified),
or any local-replay phrasing must never appear for RH. The generator
already renders community-certified rows as "Community-certified (not
type-checked locally — see record)" in the Lean Centre queue; the
coordinator must confirm the theorem detail view carries the same
boundary (proposed badge/note text in §10).

### 3.3 What the community process did and did not do

**Did the elaborator re-run on the full source? Yes — many times.**
Compilation *is* elaboration: dozens of people compiled the codebase
reproducing the same raw export (S2); Sutherland compiled all 175,187
modules (S3), then repeated the build in a network-isolated sandbox
on a separate machine with read-only source, reproducing the export
byte for byte; `lake comparator` builds the project itself inside
its own sandbox (S4). So the full source was re-elaborated from
scratch by independent parties, not merely re-checked from a
supplied binary.

**What export checkers do:** nanoda, con-leche, con-ron, lean4lean and
`leanchecker --from-export` read the *export* — fully elaborated
proof terms in a low-level format — and check each term against the
kernel rules without re-elaborating source text. They do not re-run
tactics, unification heuristics or notation processing.

**Why that is sufficient for kernel soundness.** Lean's trust model
puts the elaborator *outside* the trusted base: whatever the
elaborator produces, the kernel re-checks the resulting proof term
declaration by declaration. An elaborator bug (or malicious tactic)
can produce a *wrong candidate term*, but it cannot make the kernel
accept a term that does not prove its stated type from the recorded
axioms. Export checking therefore tests exactly the trusted
component: given the elaborated statement and proof term, does the
term inhabit the type under the standard axioms? Multiple
independently written kernels (Lean's C++ kernel default+paranoid,
nanoda in Rust, con-leche/con-ron — the latter two with formal proofs,
relative to set theory, that they cannot accept a false proof, S2)
agreeing on the same export makes a shared kernel bug the only
remaining failure mode, and the formally verified checkers remove
even that for their runs. The residual risks are (a) the *statement*
not meaning RH — closed by §2 legs 1–3; (b) hidden axioms/`sorry` —
closed by `#print axioms` audits, environment axiom census (15, all
in `Init`), source scans (S4), and Mathlib `.olean` byte-identity
with the official cache (S3); (c) malicious source code interfering
with checking — closed by inert-export checking and sandboxed
rebuilds (S2 criterion 4, S3 caveats).

**Did not do:** nobody re-derived the mathematics, nobody read the
proof through (S5: "No mathematician has read it through"), no
journal peer review exists, and the cross-Mathlib-version formal
equivalence was not checked (§2 caveat). One module's `.olean` is
non-deterministic across parallel builds (bound-variable name in an
auto-generated equation lemma; S3 documents the race, its fix in
v4.36.0, and confirms the export is unaffected). None of these gaps
touches kernel soundness; all are recorded on the card.

---

## 4. L4 analysis (Independent Re-Verification)

L4 is **present** via the legacy-record route
(`independent_reverification.status = "present"` + named external
party + note), on evidence stronger than any attestation MATHNET
could currently obtain for its other theorems:

- **Independent party 1 — Andrew Sutherland (MIT):** full independent
  compilation, sandboxed rebuild reproducing the export byte for
  byte, per-module kernel replay, five-plus kernel acceptances,
  comparator runs, axiom audits — for the original (20–25 Nov) and
  both Sernau editions (25–26 Nov), all logs published (S3, S4).
- **Independent party 2 — Lean FRO + Mathlib Initiative:** separate
  organisations certifying statement + proof against four published
  criteria (S2), themselves relying on dozens of independent
  compilations.
- **Independent kernels:** Lean default, Lean paranoid, nanoda,
  con-leche, con-ron, lean4lean — independently written, two formally
  verified (S2, S3, S4). A bug in any one kernel cannot explain the
  unanimous acceptance.
- **Independent formalisation text:** Sernau's rewrite is a distinct
  codebase (some steps use different arguments, S4) proving the same
  five statements — weaker independence (same Anthropic circle), so
  the L4 note credits it as corroboration, not as the independence
  basis.

**Machine re-verification ≠ human comprehension.** The proposed
`independent_reverification.note` states verbatim:

> "Independent re-verification is machine re-verification: Andrew
> Sutherland (MIT) and the Lean FRO + Mathlib Initiative independently
> recompiled the proof and obtained acceptance from multiple
> independent kernels including formally verified checkers. No human
> has read the proof through and no complete human-readable proof
> exists yet (as of 3 Dec 2026); this layer records independent
> machine checking, not human understanding. MATHNET's collection is
> therefore still not 'human checked'."

RH would be MATHNET's **first L4 theorem** (collection L4 is 0/26
today, MN-BL-11). The status-bar "human checked" hold-back is
unaffected: L6 independent human reviews remain 0 for RH, and no
copy may describe RH (or the collection) as human-checked. L4's
presence must never be rendered as a human review.

---

## 5. L2 architecture (Structured Modern Proof)

### 5.1 The architecture, as sourced steps

Each step is sourced to opened primary material (S1 Remark, S5
GUIDE/INDEX) with S6 used only as corroborating synthesis. The
architecture describes the *formal proof* (Sernau readable edition,
which restructures Alpöge's argument; the original's
intermittent-interval route was simplified away — see step 3 note).

1. **Reduction to a one-sided prime-sum bound.** RH is equivalent to
   square-root control of the prime-counting error. The proof works
   with a smoothed remainder (Riesz remainder G(x); in Lean,
   `primeRemainder` over Λ(n)(1−χ_K(n)) sums) whose Mellin transform
   has poles at the nontrivial zeros. A one-sided bound
   R(x) = O(x^(−1/2+ε)) excludes any zero with Re s > 1/2, because
   such a zero would force large positive oscillations (Landau's
   1905 one-sided criterion). Lean: `New/Reduction/Zeros/PrimeError`,
   `.../Criterion` (`LFunction_ne_zero_of_primeRemainder_le`: "A
   one-sided bound gives a zero-free half-plane"). [S5 INDEX; S6]
2. **Stepanov transport: multiplicity becomes theta-lift chains.**
   Stepanov's function-field proof of the Weil bound uses a divisor
   with high multiplicity; over ℤ there is no differentiation of
   whole numbers, so multiplicity is manufactured by chaining theta
   lifts between definite unitary groups — each lift adds one layer
   of divisibility. Chain length m ∈ [√x, 2√x] balances gain against
   cost at square-root scale. [S1: "a descendant of Stepanov's",
   "Claude's suggested length of chain of theta lifts, was √X"; S5
   GUIDE §3 sizes table]
3. **Fixed twist and sign separation.** Fix an imaginary quadratic
   field K = ℚ(√−d) and a congruence modulus q₀ (multiple of 18480).
   Subtracting the χ_K-twisted prime sum from the untwisted sum leaves
   (mostly) odd powers of inert primes; ζ zeros and twisted-L zeros
   enter with opposite signs, so a one-sided bound cannot be cheated
   by cancellation. Averaging over Dirichlet characters mod q₀
   isolates one congruence class; a zero-density estimate (via
   Pólya–Vinogradov) chooses d so no twisted zero cancels the
   hypothetical off-line zero. This fixed-twist design is the
   shortened proof's simplification of Alpöge's original
   interval-by-interval argument. [S5 GUIDE §2–3, INDEX; S6]
4. **Theorem A — short forms (upper bound, part 1).** Projected
   Poincaré series, normalised to be integral, produce chains of m
   theta lifts whose squared norms are small: derivatives of CM
   theta functions are forced divisible by high powers of inert
   primes, and a seesaw identity makes the lifts computable. Lean:
   `D.span_short_integralRamified_eq_top`,
   `D.indexLe_normalizedPoincare` (`New/Reduction/ShortAndEnough`).
   [S5 GUIDE §1, INDEX "last step" table]
5. **Theorem B — enough forms (upper bound, part 2).** Translates of
   the short forms span almost all of the target space (a
   second-moment/"filling" computation with Bessel functions at the
   real places), turning Theorem A's per-form bound into an upper
   bound on the family's covolume (Gram determinant). Lean:
   `D.enough_forms`. [S5 GUIDE §1, INDEX]
6. **Theorem C — integral forms are long (lower bound).** The product
   formula for heights (Bost's slope inequality) gives a matching
   lower bound: covolume + 2·index ≥ about the main amount — the
   higher-dimensional analogue of "a non-zero integer has absolute
   value ≥ 1". Denominators are controlled prime by prime via
   Galois representations, Selmer groups and Euler systems; sizes
   are read untwisted, valuations twisted. Lean:
   `D.integral_forms_long` (`New/Determinant/Twist/LongForms`).
   [S5 GUIDE §1, INDEX; S1 timeline items 13, 17]
7. **Main inequality and conclusion.** Comparing the upper bound
   (A+B) with the lower bound (C) cancels the main amount h_main
   identically, leaving m·rem ≤ error; balancing linear divisibility
   gain against quadratic denominator cost at m ≈ √x yields the
   one-sided bound R_{q₀}(x) ≤ (64φ(q₀)+3)·x^(−1/2+6ε). Landau's
   criterion then gives the zero-free half-plane (`grh`), and RH
   follows. Lean: `star_inequality`,
   `eventually_primeRemainder_le_rpow`, `grh`. [S5 GUIDE §3, INDEX]

**Component libraries.** The readable edition splits into `Lib`
(495 files, 177,492 lines: known results missing from Mathlib,
proved in weaker sufficient forms — class field theory and Artin
reciprocity, ℓ-adic/Hodge cohomology, cyclotomic Sha odd classes,
Galois representations of eigenforms, p-adic Hodge theory and
crystalline comparison, Kisin modules, Shimura varieties,
Siegel–Weil and Rallis formulas, simple trace formula, Chowla–Selberg,
PNT for arithmetic progressions, Pólya–Vinogradov) and `New`+`Main`+
`Statements` (308 files, 122,410 lines: the new argument). [S5 GUIDE
§1, INDEX] The original proof's 17.4M lines contained the same
mathematics in far less factored form; Sernau's rewrite also cut
heavy inputs (a weak Vandiver form, resolution of singularities,
local Langlands elements — S6 reporting Sernau).

**Headline-theorem chain.** `Main.lean` derives the five headline
theorems from `grh` (no Dirichlet L-function vanishes for Re s > 1/2,
pole excepted) via two lemmas of `New/Main` (S5 GUIDE §1) — i.e. the
formal proof proves GRH-Dirichlet first and RH as its consequence.

### 5.2 Judgement: L2 present, as an architecture record

MATHNET's L2 mechanically requires ≥2 proof steps, documented
misconceptions, and a logical ancestry. The seven architecture steps above (eight proof entries
including the framing step) meet that bar with genuinely sourced structure: they are not a paraphrase
of press coverage but a compression of the formalisation's own
reading guide and results index (S5), cross-checked against the
author's own account (S1) and independent summaries (S6). Every step
names the Lean declarations/files that carry it, so the architecture
is *inspectable against the artifact* — a reader with the repo can
verify that Theorem A is where the record says it is and says what
the record says it says, even though no human has yet verified the
whole by reading.

**The strongest counter-argument (Gemini will make it):** "L2
'Structured Modern Proof' everywhere else in MATHNET means a
structured proof a human can follow end-to-end. RH's steps are a map
of 300,000 lines nobody has read through, summarised partly by AI
scans. Awarding L2 presents an unread artifact as if MATHNET hosts
its proof in structured form, and the auto-generated L2 note
('Structured proof in 7 steps…') would say exactly that. The honest
record is L2 absent until a human-readable proof exists — which
means NOT Established, however good the kernels are."

**Pre-emption in the record wording (all four required):**

1. The proof record's title and every step are labelled
   "**Architecture of the formal proof** — no complete
   human-readable proof exists". The proof `mistakes` field and the
   theorem `plain` text carry the same caveat prominently.
2. The generator's L2 note for RH must be overridden (coordinator
   fix F5, §9.3) to: "Structured architecture of the formal proof in
   8 sourced steps (framing + 7 architecture steps; Alpöge's Remark;
   Sernau GUIDE/INDEX). This is a
   map of the Lean formalisation, not a human-readable proof: no
   complete human-readable proof exists yet and no mathematician
   has read the formal proof through." R19 checks L2 status, not
   note text, so the override is guard-safe.
3. Level 2's provenance reads "authored from Alpöge's Remark +
   Sernau GUIDE/INDEX architecture (Cycle 23 WS-I) — architecture of
   the formal proof; no complete human-readable proof exists", and
   Level 2 steps repeat the label. Levels 0–1 never imply the proof
   can be followed in prose.
4. The Established gate consequence is stated on the card (§10
   badge/note): RH counts as Established via L1+L2+L3 where L2 is
   the architecture record and L3 is community certification — the
   inspectable trail is formal + certificatory, with the human
   account pending. If Gemini/coordinator judge that L2 must mean
   human-followable proof, the fallback is mechanical: set L2 absent
   → gate NOT_ESTABLISHED → RH held out of the Established count
   (record retained as PROVED-but-not-Established is **not** an
   available state — the generator refuses to render non-Established
   theorems as Established, so RH admission would slip to Cycle 24
   until a human-readable account or an L2-definition amendment
   lands). WS-I's judgement is that the labelled architecture record
   is honest L2: MATHNET's L2 has always meant "structured,
   misconception-documented, ancestry-traced presentation of the
   proof on record", and for RH the proof on record *is* the formal
   proof, whose structure S5 documents. What L2 must never do is
   imply human readability — the labelling above prevents that.

If the architecture account had been too thin (Remark alone: 4
pages, timeline fragments, author disclaiming mastery), L2 would
have been judged absent and admission blocked. It is GUIDE/INDEX —
the formalisation's own structured self-description, with named
theorems, sizes and literature relations — that carries L2 over the
bar. That dependence is recorded in the proof's `author_note`.

---

## 6. Headline theorems

See `headline-theorems.md` (verbatim statements, both editions,
axiom audit, checked arithmetic consequences). The five checked
theorems: `riemannHypothesis`, `riemannZeta_eq_zero_re`,
`LFunction_ne_zero_of_half_lt_re`, `LFunction_eq_zero_re`,
`LFunction_eq_zero_re_of_isPrimitive` — all with axioms
`propext`, `Classical.choice`, `Quot.sound` only.

---

## 7. GRH-Dirichlet and Robin (Cycle 24)

See `grh-robin-dossier.md`. Summary: GRH-Dirichlet is
evidence-complete (same five-theorem verification coverage) but
statement-home-blocked (no vetted Mathlib GRH def at fc4f59e;
remedies specified). Robin's inequality is now unconditional
(Robin 1984 equivalence, independently formalised, combined check
passed) with a feasible exact-Fraction L5 instance check specified;
proposed edge `robin-inequality → riemann-hypothesis`
(`proves_using`) for Cycle 24. Neither is in the Cycle 23 records.

---

## 8. Proposed records (summary; full JSON in proposed-records.json)

IDs continue after the WS-A Cycle 23 bundle (THM 000027–31, PRF
000049–58, FML 000031–40, SRC 000069–79, CON 000027, DEP 000053–72):

- **Theorem MN-THM-000032** `riemann-hypothesis`, field "Number
  theory", discipline "number theory", Level 4, difficulty
  "advanced" (new value — display-only field, no guard enumerates
  it; coordinator to confirm UI tolerance, fallback "intermediate"
  is dishonest and must not be used). Author: Alpöge
  (MN-CON-000028); Riemann (MN-CON-000029) as proposer in
  `author_note`; date "20 Nov 2026". `formal_statement` = Mathlib
  def verbatim (§2). Definitions: Riemann zeta function, nontrivial
  zero, critical line. `prerequisites: [MN-THM-000001]`,
  `dependents: []`. Badges `["ai", "repro"]` / labels
  `["AI-assisted proof", "Independently reproduced"]` (CSS variants
  `.badge.ai`, `.badge.repro` exist and are contrast-guarded).
  `independent_reverification` present (§4 wording).
  `computational_checks`: not_applicable draft text supplied for the
  comp-run entry (§9.3 F3; staging overwrites this field from the
  run, so the run entry is the operative record).
  Levels 0–2 authored (L0 primes' music/zeros; L1 statement + Robin
  checkable face + Schoenfeld form; L2 architecture). Level 4
  content (generator-derived) must show: Lean statement (Mathlib
  def), headline theorem snippet, certification record (parties,
  criteria, kernels, axioms, comparator), external proof URL, and
  the not-type-checked-locally boundary — the generator already
  surfaces `basis`/`certification`/`externalProofUrl` from the FML
  record; coordinator to confirm the Level 4 render uses them.
- **Proof MN-PRF-000059** (main): "Alpöge's formal proof (Lean,
  AI-assisted) — architecture of the formal proof". 7 architecture
  steps (§5.1). Mistakes: primes-exactly-predictable (false);
  computer-checked = human-understood (false); GRH for all
  L-functions proved (false — Dirichlet only); Clay prize awarded
  (false/separate); 250,000-page prose proof exists (false — joke,
  retracted). Evidence: established_proof_in_literature present
  (formal-proof literature Nov 2026, no journal version yet);
  peer_reviewed_publication absent; formal_lean_verification
  present (community-certification limb, §3.2 wording);
  independent_reproduction present (independent rebuilds +
  multi-kernel acceptance; not independent authorship);
  ai_contribution present. AI block: ai_discovery evidenced
  (MN-AGT-000002, ref Remark), ai_formalisation evidenced,
  ai_verification evidenced-as-tooling (Claude Code ran
  Sutherland's checks; kernels are the verifiers) — **T8 amendment
  required** (§9.3 F1).
- **Formal proof MN-FML-000041**: `mathlib_declaration:
  "RiemannHypothesis"`, file `Mathlib/NumberTheory/LSeries/RiemannZeta.lean`,
  line 185, `declaration_home: "mathlib"`,
  `verification_basis: "community_certification"`, certification
  object (parties ×2, certified_on 2026-11-21,
  statement_declaration RiemannHypothesis, kernels list,
  comparator_statement_check true, source_urls ×3, criteria,
  editions, export hashes), `axioms_used` standard three,
  `lean_source` = Mathlib def + `theorem riemannHypothesis :
  RiemannHypothesis` + comment that the proof is external
  (alpo.ge archive; Sernau repo) and not reproduced,
  `external_proof_url: https://github.com/lsernau/grh-lean`.
  Lean/Mathlib versions record external toolchains + MATHNET grep
  pin separately.
- **Verification run MN-VRF-000032**: build_result success,
  timestamp 2026-11-21, worker naming external parties, log
  containing the T20-required "did not type-check" boundary,
  duration null (multi-day external process; log gives the
  per-check durations).
- **Dependencies** (pruned to honest edges):
  - MN-DEP-000073: RH → primes (MN-THM-000001), `depends_on`,
    traced. Justification: RH is equivalent to optimal
    prime-counting error control (von Koch; Schoenfeld explicit
    form, equivalence machine-checked 26 Nov 2026, S4) and the
    formal proof's working object is a von Mangoldt prime-sum
    remainder (S5). Notes state explicitly that Euclid's IX.20 is
    not a lemma in the Lean proof; the edge records proven
    statement-level dependence, matching the Euler-generalises-
    Fermat precedent for statement-level edges.
  - MN-DEP-000074: RH → c-prime, `uses_definition`, traced
    (prime powers / von Mangoldt sums are the proof's arithmetic
    objects; ζ's Euler product).
  - MN-DEP-000075: RH → c-contra, `proves_using`, traced (fixed
    hypothetical off-line zero ρ₀; one-sided bound excludes it via
    Landau's criterion — proof by contradiction at the reduction
    step; S5 Criterion, S6).
  - **Rejected:** RH → completeness `proves_using` (ambient ℂ/ℝ
    foundation; no traced recorded step uses LUB — the same edge
    would apply to every analysis record and inflates the graph);
    RH → c-cont (ambient definitions); RH → harmonic (kinship via
    ζ's pole at 1, not dependency); RH → c-inner (Petersson norms
    are ambient infrastructure, not the recorded concept's use).
- **Contributors:** MN-CON-000028 Levent Alpöge (author);
  MN-CON-000029 Bernhard Riemann (proposer — new role value,
  coordinator to confirm; fallback `["author"]` with proposer
  clarified in affiliation would misstate authorship and is not
  recommended); MN-CON-000030 Luke Sernau (author — formalisation
  rewrite); MN-CON-000031 Andrew Sutherland (verifier — new role
  value; Directive F distinguishes verification from authorship).
- **AI agent MN-AGT-000002 Claude (Anthropic):** version recorded as
  internal/undisclosed (sources state "internal version of Claude";
  precise version not disclosed in opened sources — recorded as
  such, never invented). Capabilities: discovery evidenced
  (co-discovery per Alpöge, incl. √X chain-length suggestion and
  tens of toy-to-full transfers); formalisation evidenced
  (co-formalised "without assumptions"; Sernau rewrite produced
  with Claude); verification tooling only (Claude Code ran
  Sutherland's checks).

**L5 decision for RH: not_applicable.** RH quantifies universally
over all nontrivial zeros in ℂ. No exact finite procedure decides an
instance ("this zero lies exactly on the line") — numerical zero
verification is interval arithmetic over transcendental locations,
not MATHNET's exact-arithmetic L5 standard, and finitely many
verified zeros verify a different (finite) statement. Robin/
Schoenfeld finite checks instance *equivalent* theorems and belong
to those theorems' future records (Robin L5 is feasible — see
grh-robin-dossier.md §2.4), not to RH's L5. The T16/R19 allowlists
already include MN-THM-000032 with this justification; the
comp-run entry must carry note+detail (draft text in
proposed-records.json under `_ws_i_notes.comp_run_entry`).

**Expected evidence profile if admitted:** L1 present (20), L2
present-as-architecture (15), L3 present community-certified (25),
L4 present machine re-verification (20), L5 not_applicable, L6
present-open 0 reviews/0 challenges (5). Earned 85 → renormalised
strength round(85/90×100) = **94**, depth **5/6**, gate
**ESTABLISHED**. RH becomes MATHNET's first L4 theorem and its
highest-strength record — the card wording in §10 is therefore
load-bearing, not decorative.

---

## 9. Admission checklist verdicts

### 9.1 Evidence checklist

| Item | Verdict | Evidence |
|---|---|---|
| ≥2 sources opened and read by WS-I | **PASS** | 6 sources opened in full (S1–S6), 4 primary parties (§1.1); access date 6 Dec 2026 |
| ≥2 independent parties (T3) | **PASS** | P2 + P3 independent of claimant; 5 distinct source_party strings; Anthropic overlap disclosed |
| Declaration grepped at pin | **PASS** | `RiemannHypothesis` unique hit, RiemannZeta.lean:185, verbatim text (mathlib-statement-grep.txt) |
| Statement identity (proved == Mathlib's) | **PASS** | Import + comparator (2 tools) + Robin/Schoenfeld arithmetic cross-checks (§2); cross-version caveat recorded |
| L1 literature proof | **PASS** | Formal-proof literature (library + remark + certification + logs); peer-reviewed sub-badge honestly absent; no journal version as of 3 Dec 2026 stated on record |
| L2 structured proof | **PASS (architecture)** | 7 sourced architecture steps (+ framing) + mistakes + ancestry (§5); labelling + L2-note override required (F5) |
| L3 machine verification | **PASS** | Directive v2.0 second limb; T20-complete certification evidence (§3); boundary wording fixed |
| L4 independent re-verification | **PASS** | Sutherland + Lean FRO/Mathlib + multi-kernel incl. formally verified checkers (§4); machine-vs-human distinction on record |
| L5 computational checks | **PASS (not_applicable)** | Universal statement, no exact finite instance procedure (§8); allowlisted in T16/R19; comp-run entry required (F3) |
| L6 challenge log | **PASS** | Open, 0 challenges, 0 human reviews (staging sets day-1 log) |
| Established gate (L1+L2+L3, 0 challenges) | **PASS** | ESTABLISHED, strength 94, depth 5/6 |
| Levels 0–2 authored, accurate | **PASS** | In proposed-records.json; L2 mirrors proof steps; exact numbers computed (π values, σ(5040)=19344, σ(5041)=5113) |
| Attribution (Directive F) | **PASS** | Alpöge author, Riemann proposer, Sernau rewrite author, Sutherland verifier, Claude ai_agent; no MATHNET discovery claimed |
| R2/quarantine cleanliness | **PASS** | No NQE content; no Research Lab material; RH is world-proofs material with primary sources; Masullo/Twin Binder excluded |
| Honest limits stated | **PASS** | No human-readable proof; not human-understood; Clay separate; GRH scope = Dirichlet only; cross-version caveat |

### 9.2 Guard/staging checklist (coordinator-owned)

| Item | Verdict | Detail |
|---|---|---|
| T20 community-certification evidence | **PASS** | Proposed FML+VRF satisfy every T20 clause (≥2 parties, date, statement match, file/line, standard axioms, kernels, comparator true, ≥2 URLs, success run, "did not type-check" log, non-local worker) |
| T14 VerifyClassics binding | **PASS** | community_certification records exempt by design |
| T3/T9a/T9a2 source binding | **PASS** | All 6 new sources support MN-THM-000032 and are reciprocated in status_sources; MN-SRC-000008 binding added by staging |
| T13f prerequisites symmetry | **CONDITIONAL (F4)** | RH prerequisites [MN-THM-000001] match DEP-000073; primes.dependents must gain MN-THM-000032 via coordinator existing-update (staging currently applies bundle updates only) |
| T17 levels | **PASS** | Levels 0–2 complete, ≥2 steps each, provenance present; L2 provenance avoids "templated" |
| T8 AI-discovery guard | **BLOCKED → F1** | ai_discovery "evidenced" + human_review_status "unreviewed" fails T8 as written |
| T16 L5 pinning | **CONDITIONAL (F3)** | Comp run needs MN-THM-000032 not_applicable entry; run_comp_checks.py change requires T16 SHA re-pin |
| R19 derivation mirror | **CONDITIONAL (F2)** | R19 allowlist already includes 000032, but evidence_layers.py L5 dict does not — derivations would disagree |
| TECHNIQUE_BUCKET | **CONDITIONAL (F2)** | build does `TECHNIQUE_BUCKET[legacy_id]` — KeyError without "riemann-hypothesis" entry (propose "Contradiction": Landau criterion excludes a hypothetical off-line zero) |
| Stage counts/scope | **CONDITIONAL (F4)** | stage_model23 expected counts + scope_note "Thirty-one" exclude RH; must become 32 theorems with RH named |
| L2 display note | **CONDITIONAL (F5)** | Auto L2 note overclaims human-followable structure; override text supplied (§5.2) |

### 9.3 The five staging fixes (exact remedies)

- **F1 — T8 amendment (test_model.py).** Current T8 fails any proof
  with `ai_discovery == "evidenced"` unless
  `human_review_status == "reviewed"`. RH's AI co-discovery is
  evidenced by the human author's primary statement (S1) and the
  proof is externally certified, but no MATHNET human review exists
  and claiming "reviewed" would be false. Amend T8 to also pass when
  the proof's formalisation carries
  `verification_basis == "community_certification"` **and** the
  ai_discovery note attributes the discovery claim to a named
  primary source (evidence_ref resolves to a source whose party is
  the human author). Rationale: T8's purpose is to stop MATHNET
  asserting AI discoveries on its own authority; here MATHNET
  records an externally certified, author-attributed claim with
  human_review_status honestly "unreviewed". If F1 is refused, the
  only honest fallback is HOLD (setting ai_discovery "none" would
  falsify the record).
- **F2 — evidence_layers.py.** Add to `L5_NOT_APPLICABLE_ALLOWLIST`:
  `"MN-THM-000032": "Universal statement over all nontrivial zeros
  of ζ in ℂ: no exact finite instance procedure exists (zero
  locations are not exactly decidable); finite zero computations
  and Robin/Schoenfeld instance checks verify different (finite /
  equivalent-theorem) statements and are recorded under those
  theorems. Coverage is L1 + L2 (architecture) + L3 (community
  certification) + L4."` Add `TECHNIQUE_BUCKET["riemann-hypothesis"]
  = "Contradiction"` with comment "Landau one-sided criterion
  excludes a hypothetical off-line zero; architecture in
  MN-PRF-000059".
- **F3 — comp run.** Add MN-THM-000032 to run_comp_checks.py results
  as not_applicable with the note/detail drafted in
  proposed-records.json `_ws_i_notes.comp_run_entry`; re-run; re-pin
  `_COMP_SCRIPT_SHA256_PIN` in test_model.py T16. (Staging refuses
  theorems missing from the comp run, so this is on the critical
  path.)
- **F4 — stage_model23.py.** Extend `expected` counts by the RH
  merge (theorems +1, proofs +1, formal_proofs +1,
  verification_runs +1, sources +6, contributors +4, dependencies
  +3, ai_agents +1); scope_note count becomes "Thirty-two …"
  naming RH; add existing-update: MN-THM-000001 dependents gains
  MN-THM-000032 (T13f). Note: RH VRF MN-VRF-000032 is merged before
  bundle VRF mints, so mint numbering shifts by one — harmless
  (mints are max+1 dynamic), but WS-B's provisional MN-VRF-000032
  reference in fml-drafts must not be treated as fixed.
- **F5 — L2 note override (evidence_layers.derive_layers).** When
  the main formal proof's basis is community_certification, L2 note
  = "Structured architecture of the formal proof in {steps} sourced
  steps (Alpöge's Remark; Sernau GUIDE/INDEX). This is a map of the
  Lean formalisation, not a human-readable proof: no complete
  human-readable proof exists yet and no mathematician has read the
  formal proof through." Mirror in test_prototype R19 only if R19
  ever checks note text (currently status-only — verified).

**Final recommendation: ADMIT Cycle 23 with F1–F5.** All five are
small, mechanical, and fail-closed if skipped. If the coordinator
or Gemini rejects F1 or F5 on principle (AI-discovery recording /
L2 semantics), the correct outcome is HOLD for Cycle 24 pending an
L2/T8 policy decision by Jake — not a weakened record.

---

## 10. Risks and Gemini-challenge pre-emption

1. **Statement-mismatch risk.** *Challenge:* "MATHNET's pin is
   fc4f59e; the proof targeted older Mathlibs; lower declarations
   differ; you never proved the statements equivalent." *Answer on
   record:* statement text character-identical at fc4f59e (grep);
   top-level terms verified identical across versions by Sutherland;
   comparator matched against Mathlib-only challenges in both
   versions; Robin + Schoenfeld arithmetic consequences bypass the
   ζ definition entirely, so even a hypothetical lower-level
   meaning drift in ζ could not make the arithmetic theorems follow
   from a vacuous RH. Caveat carried verbatim in the FML record.
2. **Elaborator-vs-kernel distinction.** *Challenge:* "Export
   checkers never re-elaborated the source; an elaborator exploit
   could hide." *Answer:* elaboration *was* re-run independently
   (dozens of compilations; sandboxed byte-identical rebuild;
   comparator's own sandboxed builds), and kernel soundness does
   not depend on the elaborator in any case (§3.3). The trusted
   base is kernels + statement + axioms, each independently
   checked.
3. **AI-authorship credit.** *Challenge:* "Who proved RH — Alpöge
   or Claude? MATHNET must not over/under-credit." *Answer:* record
   follows the primary source exactly: Alpöge is the human author
   who "working with Claude, discovered a proof", guided the work
   to the right setting, and takes public responsibility; Claude
   co-discovered (√X chain length, tens of toy-to-full transfers,
   outpacing Alpöge near the finish) and co-formalised. Sernau's
   rewrite is credited as formalisation authorship. No MATHNET
   discovery is claimed; Claude is an ai_agent record, not a
   contributor. Credit apportionment for prizes is explicitly out
   of scope (Clay undecided, two-year rule).
4. **"Not yet understood" presentation / manifesto compatibility.**
   MATHNET hosts proven results with inspectable trails. RH's trail
   is inspectable but formal + certificatory: statement (Mathlib
   def, grep-able), headline theorems, certification criteria,
   kernel logs, exports with hashes, reproduction instructions —
   and a pending human account. Proposed card badge/note (in
   addition to ai/repro badges), to render wherever the Established
   status is shown for RH:

   > **Established by formal proof + community certification
   > (Nov 2026).** Machine-verified and independently
   > re-verified; not yet human-understood — no complete
   > human-readable proof exists yet. MATHNET did not type-check
   > this proof locally.

   Proposed status-bar compatibility: RH counts in "Established
   Proven Results" only via the gate (L1+L2+L3); the mean-strength
   rise (RH = 94) must not be described as increased human
   checking. The words "human checked" remain withheld for the
   collection and for RH.
5. **L1 "literature" challenge.** *Challenge:* "No journal paper =
   no literature proof." *Answer:* L1's peer-reviewed sub-badge is
   absent and the L1 note says "formal-proof literature Nov 2026;
   no journal version yet" in its first sentence. MATHNET's
   existing L1 records rest on encyclopedias/textbooks for
   classical results; RH's literature of record (primary library +
   certification statements + published check logs) is stronger
   evidence than those, differently shaped. The gate counts it;
   the card discloses its shape.
6. **Independent-reproduction inflation.** *Challenge:* "Sernau is
   Anthropic — not independent." *Answer:* the evidence note
   credits reproduction to independent *rebuilds and kernel
   acceptances* by P2/P3 (byte-identical exports from separate
   machines), and names Sernau only as a distinct formalisation
   text. Independent *authorship* of a second proof is explicitly
   not claimed.
7. **Scale/maintenance risk.** The external proof is a research
   artifact, "not maintained" (S5). MATHNET records hashes
   (export sha256s, repo commit 72fead10, archive sha256) so the
   certified artifact is pinned even if upstream moves. Community
   repo leanprover-community/riemann-hypothesis has adopted the
   readable edition (S6) — future upstreaming (e.g. a Mathlib GRH
   def) would strengthen, not weaken, this record.
8. **Difficulty/role vocab additions** ("advanced", "proposer",
   "verifier") are flagged for coordinator confirmation; none is
   guard-enumerated today (checked test_model/test_prototype), but
   UI filters must tolerate them.

### Honest limits of this dossier

- WS-I did not compile, kernel-check, or download the proof
  artifacts (17.4M-line archive / 61.6 GB export / Sernau repos):
  verification evidence is the published, hash-pinned logs of P2/P3
  read in full. That is the community-certification basis itself,
  stated as such.
- Architecture steps compress GUIDE/INDEX (themselves summaries of
  300k lines) — step-level claims are traceable to named Lean
  declarations, but WS-I did not audit those declarations' proofs.
- All sources were reachable; no source had to be substituted.
  The joint statement's blog timestamp (13:55) is taken from
  secondary reporting (S6-adjacent); the certification *date*
  21 Nov 2026 is on the primary page's face via its content and
  corroborated by S3/S6. VRF timestamp uses the date only.

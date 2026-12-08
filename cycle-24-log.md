# MATHNET Cycle 24 — build log

Cycle 24 runs as small shippable increments (Jake, 7 Dec
2026 ~12:11am): each finished piece goes live alone after
audit + checks. Increment 1 is Jake's ownership +
open-contributions directive (7 Dec 2026 ~10:46am):
MATHNET is Jake Riley's property — no stealing, copying,
duplicating or editing — while anyone may view it and
submit new proofs, admitted only if real and verified at
the full bar. Gemini built the increment in the shared
Doc ("CYCLE 24 — INCREMENT 1 BUILD", 7 Dec 2026 ~3:30pm
GMT); Muse integrated, verified, and packed it on disk.
Disk only — the parent handles Gemini's verdict turn,
upload, CI, live check, and deploy.

Evidence labels: VERIFIED (checked on disk/live),
DERIVED (computed from verified inputs), REPORTED
(source-stated, not independently re-run), PROPOSED,
BLOCKED, FAILED.

## 1. Increment 1 — copyright/licence footer + proof submission channel — VERIFIED (disk)

### 1.1 What changed (generator + CSS + test-guard only)

Model and chain untouched: `model/mathnet-model-v1.json`
SHA-256 `840b59db684db8fa4929c22f1bd140160efc80dcd5ddb3eb0e1af93b5bfb3ac1`
and `model/chain-anchor.json` SHA-256
`111cd7e4bba68cee7a78cfb3d75127039b5757707bd944b82d92bbedbeabba7a`
are byte-identical before and after (recomputed). No
regeneration, no `VerifyClassics.lean` edit. 34 theorems,
status bar unchanged (34 / 5.0 of 6 / 77).

- **Footer legal block** (`model/build_prototype.py` step
  12c): Gemini's `.footer-legal` HTML inserted inside
  `<footer>` immediately after the derived `Data model:`
  paragraph (before the latest-Lean-run line). The Data
  model paragraph itself is unaltered and unduplicated —
  R7 reports `'Data model:' paragraphs=1`. Copy verbatim
  from Gemini §1: © 2026 Jake Riley, all rights reserved;
  viewing/learning free for personal non-commercial study;
  copying/scraping/duplicating/modifying/redistributing/
  mirroring/commercial reuse without prior written
  permission prohibited; explicit disclaimer that MATHNET
  does not claim ownership of the underlying theorems
  (public mathematics); Lean 4 / Mathlib under their own
  licences.
- **Contribute submission box** (`#contribute-submit`):
  Gemini's block inserted at the top of `#view-contribute`,
  directly after the Contribution Standards prose and
  before the four template cards. It links the exact live
  form URL
  `https://docs.google.com/forms/d/e/1FAIpQLScKvrLTCSO4Kquv_W-2bvOw7Z4BHNOQ4mrLXteFJCG-DqnbpA/viewform`
  (`target="_blank" rel="noopener noreferrer"`) and states
  the four terms: full-bar verification (sources checked
  live, proof read for gaps, Lean 4 type-check where
  possible, standard axioms, zero `sorry`); proven results
  only; credited by name; submitting transfers no
  ownership of MATHNET and grants non-exclusive permission
  to verify/record/publish with attribution.
- **Stale copy removed:** the old "Submitting today"
  paragraph ("MATHNET's public submission channel opens
  with its public repository — until then…") is replaced
  with a pointer to the live form at the top of the
  section (templates remain as preparation aids), so the
  section never contradicts its own form button.
- **CSS** (`model/cycle20.css`, appended): Gemini's
  `.footer-legal` / `.contribute-submit-box` /
  `.contribute-form-btn` / `.contribute-terms` block
  verbatim, plus a contrast comment recording the computed
  ratios. `.contribute-form-btn` introduces no colour
  override (layout/weight only); it inherits `.btn`.
- **Guard R29** (`model/test_prototype.py`, after R28d):
  Gemini's guard verbatim — footer needles (copyright
  line, free-viewing clause, no-copying clause,
  public-mathematics disclaimer), Contribute needles
  (exact form href, full-bar / proven-only / credit /
  no-ownership-transfer clauses), and the zero-affirmative
  "human checked" scan over footer, Contribute, and the
  full page. The `</section>` regex matched the real
  markup (verified on v23 before integrating: contribute
  region 4,048 chars ending at the section's own closing
  tag), so no regex adaptation was needed.
- **R24 extension:** `.btn` text-on-background pair now
  computed in both themes (base + hover alphas, composited
  over panel and page bg). Computed ratios: dark base
  10.16:1, dark hover 8.86:1, light base 5.14:1, light
  hover 4.97:1 — all ≥ 4.5:1. `.footer-legal` /
  `.contribute-terms` pairs (ink-dim on bg/panel, ink
  strong) were already R24 pairs: 9.53–17.74:1.
- **Version bump:** `OUT` → `generated-prototype-v24.html`;
  `test_prototype.py` and `check_committed_html.py`
  defaults bumped in lockstep; `run_all_checks.py` label
  updated to R0–R29. No-arg CI stays green by construction
  (workflow is no-arg since Cycle 17).

### 1.2 Truth-bar verification of Gemini's copy — VERIFIED

Checked line by line before integrating:

- Form URL exact (character-for-character vs the live
  form created 7 Dec 2026, formId
  `1xdujCTp9jhdpKnlFYBKkv0gzzFntzzBSOnivEogecSw`).
- Licence disclaims theorem ownership ("does not claim
  ownership of the underlying mathematical theorems…
  public mathematics belonging to no one") — no
  overclaim; third-party libraries left under their own
  licences; no registration/trademark claim made.
- Zero affirmative "human checked" in either block; the
  page's five pre-existing mentions are all negated
  ("does not yet say…", "do not label…", "still not…")
  and R29's full-page scan passes on the shipped build.
- R2 quarantine clean (R2 PASS, all six patterns 0).
- Submission terms match the live form's own description
  (verified at the full bar, credited by name, MATHNET
  belongs to Jake Riley, submitting transfers no
  ownership).
- The "Lean 4 type-check… zero `sorry` placeholders"
  wording matches the pipeline's enforced rule
  (sorryAx forbidden; standard axioms only).

### 1.3 Build and verification — VERIFIED

- v24: `model/generated-prototype-v24.html`, 1,603,764
  bytes, SHA-256
  `534895f9032770ac1d4fa5aff98bcac9f0306a80e59c538b4ace650182e6994c`.
- Generator's internal suite: ALL CHECKS PASS incl. new
  R29, R7 (`Data model:` paragraphs=1), R2 (0 matches),
  R24 (all pairs ≥ 4.5), R11 node --check OK (no JS
  changed this increment; R11 still ran).
- PRE-FLIGHT OK 7/7 (`run_all_checks.py --base-model
  cycle23-work/base-model-cycle22.json --base-anchor
  cycle23-work/base-anchor-cycle22.json`; anchor history
  OK, chain 296→422 continuity holds — model unchanged).
- R29 break-proofs (`cycle24-work/breakproofs/break_r29.py`,
  real suite run against mutated copies): **4/4 caught**,
  each failing R29 alone — R29-1 disclaimer stripped →
  "footer missing public-mathematics disclaimer"; R29-2
  form URL one character mutated → "Contribute section
  missing exact submission form href"; R29-3 "All proofs
  are human checked." inserted → "affirmative 'human
  checked' claim found in view-contribute; … in
  full-page"; R29-4 ownership clause stripped →
  "Contribute section missing no-ownership-transfer
  clause".
- Footer/Contribute rendering verified by direct
  extraction from the shipped HTML (legal block directly
  after the Data model paragraph; submit box directly
  after the standards prose; stale channel sentence
  absent; form URL occurs exactly once).

### 1.4 Deviations from Gemini's text

1. **R24 `.btn` pair added** (Gemini §3.2 made the R24
   extension conditional on a colour override;
   `.contribute-form-btn` has none, but the parent brief
   required the `.btn` contrast to be checked under R24,
   so the pair is now guarded explicitly — a
   strengthening, not a weakening).
2. **One extra stale-copy fix in the same section:** the
   "Offer independent verification" card said "L4 is
   empty for every theorem", which Cycle 23 made false
   (L4 present for the three community-certified
   landmarks). Reworded to "L4 is still empty for every
   locally verified theorem — only the
   community-certified landmarks carry independent
   machine re-verification." Same stale-copy class as
   Gemini's named sentence; no guard pinned the old text.
3. **Footer placement:** the legal block sits between
   the Data model paragraph and the latest-Lean-run line
   (Gemini: "immediately below the Data model paragraph";
   the latest-run line follows it). R29 guards presence
   inside `<footer>`, not adjacency to the latest-run
   line.
4. No other deviation: footer HTML, Contribute HTML,
   CSS rules, and the R29 guard are Gemini's verbatim
   (CSS gained only the contrast comment; the generator
   gained step-12c comments and a count assertion).

### 1.5 Honest limits

- Copyright/licence text is a notice, not a technical
  barrier: a public page's code can still be saved by a
  determined visitor (stated plainly to Jake 7 Dec 2026).
  Protection rests on copyright, the private source repo,
  and the verified evidence pipeline as the moat.
- No rendered-page/browser check was run by this agent
  (no DOM on the VM); layout of the new blocks is
  CSS-reasoned and contrast-computed. The parent's live
  test after deploy is the rendering authority.
- The submission form accepts responses now, but nothing
  is admitted without the full verification pass; the
  form itself performs no verification.
- `human_review_status` remains "unreviewed" for every
  theorem; "human checked" stays withheld.

## 2. Increment 2 — RH deepening (MN-THM-000032) — VERIFIED (disk)

Gemini's Part 3 Increment 2 build (shared Doc, "INCREMENT 2
(BUILD): RH DEEPENING") supplied a full Level 3 text for
`_PILOT_L3["riemann-hypothesis"]` and three glossary additions
(χ, Λ(n), Re(s)). Every factual claim was checked against
primary sources before integration (7 Dec 2026): Sutherland's
verification pages (math.mit.edu/~drew/grh/ and /shortgrh/,
both last updated 27 Nov 2026), the Lean FRO + Mathlib
Initiative joint statement, the Robin1984 and
schoenfeld-rh-lean repositories opened live, Schoenfeld 1976's
bibliographic record, the pinned Mathlib checkout (fc4f59e),
and recomputed arithmetic. Disk only — the parent handles
Gemini's verdict turn, upload, CI, live check, and deploy.

### 2.1 Claim-by-claim verification of Gemini's build

- **Mathlib statement verbatim** (`def RiemannHypothesis` at
  RiemannZeta.lean:185; `s ≠ 1` excludes the pole where
  Mathlib assigns a conventional value; ¬∃ excludes trivial
  zeros) — **VERIFIED** (grep at fc4f59e; Sutherland states
  the conventional-value point in the same words).
- **175,187 modules compile; sandboxed rebuild reproduces
  the export byte for byte** — **VERIFIED** (Sutherland grh
  page: zero errors; sandbox = no network, read-only source,
  separate machine; export identical, 61,570,595,788 bytes).
  Nuance recorded: 175,186 of 175,187 compiled files identical
  (one module compiles non-deterministically); the export
  itself is byte-identical.
- **Sernau editions "~300k / ~76k lines"** — **CORRECTED** to
  code lines: readable 299,902 code lines (803 files),
  compact 76,149 (794 files); total lines are 477,124 /
  112,827 (Sutherland shortgrh page). Exports byte-identical
  across two machines — verified.
- **Comparators** — **CORRECTED**: three statement-matching
  tools ran (Comparator, `con-leche --compare`,
  `con-ron --compare`), not "two independent comparators".
  Gemini's "published pp.all elaborations" applies to the
  Robin/Lagarias elaborated statements (Sutherland's
  "elaborated statements" section); the five headline
  statements are published verbatim from the Mathlib-only
  challenge file. "Zero hidden notation or axioms" replaced
  by the sourced facts: `#print axioms` standard three only;
  no axioms declared outside Lean core (15 axioms in the
  environment, all in Init).
- **Multi-kernel acceptance** (Lean default + paranoid
  kernels; nanoda, con-leche, con-ron, lean4lean; con-leche/
  con-ron formally verified relative to set theory) —
  **VERIFIED** (Sutherland tables; Lean FRO joint statement:
  con-leche/con-ron "come with a formal proof, relative to
  set theory, that they cannot accept a false proof").
  Precision added: five modules needed a raised step limit
  in lean4lean on the original proof.
- **Zeta-free cross-check** — **CORRECTED attribution**:
  composing `riemannHypothesis` with Robin1984 (commit
  5ce18bf3) yields `robin_inequality` and
  `lagarias_inequality` (plus `cyclotomic_corrected_ideal_
  robin` from GRH-Dirichlet) — verified. Schoenfeld's bound
  did NOT come from that composition: the ψ-form equivalence
  was proved in schoenfeld-rh-lean (@0e52d7b1) and the bound
  derived from Sernau's compact edition, both passing
  `lake comparator --paranoid` (Sutherland shortgrh page).
  Sutherland's own caveat kept: the consequences still rely
  on Mathlib's arithmetic definitions (σ, γ, exp, log).
- **Robin boundary arithmetic** — **VERIFIED by
  recomputation**: σ(5040) = 19,344 > e^γ·5040·log log 5040
  = 19,237.06; σ(5041) = 5,113 = 1 + 71 + 5041, 5041 = 71²,
  bound at 5041 ≈ 19,241.09.
- **Schoenfeld π-form** (|π(x) − li(x)| < √x·log x/(8π),
  x ≥ 2657) — **VERIFIED as classical** (Schoenfeld 1976,
  Corollary 1; cited in Johnston, Ramanujan J. 2022) but
  **relabelled**: it was not separately Lean-checked in the
  Nov 2026 record. The Lean-checked Schoenfeld consequence
  is the ψ-form (Theorem 10, x ≥ 73.2). The shipped text
  presents the π-form as Schoenfeld's 1976 consequence of
  RH, now unconditional because RH is proved, and says
  plainly it was not separately Lean-checked. Gemini's
  bare "RH is equivalent to [π-form]" is carried by the
  ψ-form equivalence (Lean-proved iff) instead.
- **Honest boundary** (no complete human-readable proof as
  of 3 Dec 2026; no mathematician has read it through;
  Grand RH / ERH / Selberg GRH unproven; Clay separate) —
  **VERIFIED** (Wikipedia, Alpöge's proof article, crawled
  7 Dec 2026; Sutherland's scope note: Dedekind/Hecke/
  automorphic L-functions not among the checked statements).
- **Glossary additions** — **VERIFIED**: Λ(n) definition
  matches Mathlib's `ArithmeticFunction.vonMangoldt`
  (VonMangoldt.lean:65, notation Λ); χ matches
  `DirichletCharacter R n := MulChar (ZMod n) R`
  (DirichletCharacter/Basic.lean:39) in arithmetic-function
  form; Re(s)/s.re standard. All three examples occur
  verbatim in MN-THM-000032 model text (χ_K in
  MN-PRF-000059 step 2; Λ(n) in Level 1; `s.re = 1 / 2` in
  the formal statement) — R28c enforces this.

Nothing was dropped outright; two attributions corrected
(comparators/pp.all scope; Schoenfeld composition), one
precision fix (code lines), one relabel (π-form).

### 2.2 What changed

Model (staged from the Cycle 23 base; ONE regeneration,
chain 422 → 427, cumulative 84ce0d1677aa → c3b666388807;
model SHA-256 `2f033f319862…`):

- **+2 contributors**: MN-CON-000045 Lowell Schoenfeld;
  MN-CON-000046 kimihiro64 (Robin1984 author, GitHub handle
  — real name not stated in the repository, recorded as
  such).
- **+3 sources**: MN-SRC-000099 Schoenfeld 1976 (Math.
  Comp. 30, 337–360, doi:10.2307/2005976, peer-reviewed);
  MN-SRC-000100 Robin1984 (checked commit 5ce18bf3
  recorded; repo has since advanced); MN-SRC-000101
  schoenfeld-rh-lean (@0e52d7b1; AI-written, not
  human-reviewed line by line — recorded).
- **MN-THM-000032**: status_sources 7 → 10 (the three new
  sources; T9a2 reverse binding satisfied both ways);
  status_sources_note extended with the arithmetic-
  consequence cross-check; Level 1 step 2 rewritten for
  exact attribution (equivalence in schoenfeld-rh-lean,
  bound from the compact edition, π-form labelled
  not-separately-Lean-checked); Level 1 step 3 gains the
  Robin1984 Lean derivation sentence. Evidence dimensions
  unchanged: L3 community certification, L4 machine
  re-verification, L5 not_applicable; strength 94, depth
  5/6 — the deepening adds sourced detail, not new
  evidence layers, so no score change is justified.
- **MN-FML-000041** certification: new
  `arithmetic_consequences` field (robin + lagarias via
  Robin1984; cyclotomic ideal Robin from GRH-Dirichlet;
  Schoenfeld ψ bound via schoenfeld-rh-lean + compact
  edition, each with its check record); source_urls gains
  both repository URLs (3 → 5). T20 still satisfied.

Generator (`model/build_prototype.py`):

- `_PILOT_L3["riemann-hypothesis"]`: the verified Level 3
  text (formal specification; the four-part checking
  account; finite illustrations; honest boundary).
- `_PILOT_L3_META`: pilot step title/why overrides — RH's
  step is "How this proof was checked", not the false
  "How Mathlib actually proves it".
- **Community-certification branch in `_derive_levels`**
  (correctness fix, all three landmarks): pre-Increment-2
  derived L3/L4 text claimed "Type-checked locally against
  Mathlib v4.36.0 pre-built .olean cache" and a
  VerifyClassics example for RH/FLT/Poincaré — false,
  MATHNET never replayed those proofs. Community theorems
  now derive: statement-declaration step (Mathlib holds
  the statement, not the proof; comparator contract),
  axioms boundary "Not type-checked locally: MATHNET's
  pipeline did not replay this proof…", L4 axiom check
  from the external certification's `#print axioms` audit,
  L4 reproduction via the external repository's comparator
  configuration. Local theorems' derived text is
  byte-unchanged.
- OUT bumped to `generated-prototype-v25.html` (lockstep:
  build_prototype.py, test_prototype.py,
  check_committed_html.py; run_all_checks label R0–R30).

Glossary (`model/learn_guide.py`): χ, Λ(n), Re(s) entries
added (123 → 126). R28c's symbol set extended with χ and Λ
so coverage enforces them going forward.

Guard: **R30** (test_prototype.py) — every
community-certified theorem's L3/L4 must not contain
"Type-checked locally" or "VerifyClassics.lean", must carry
the not-replayed boundary and the statement-declaration
step; RH L3 must carry the verified fragments (175,187;
299,902; 76,149; con-ron --compare; robin_inequality;
lagarias_inequality; 73.2; 19,344; 19,237.06; 5,113;
"did not replay this proof locally"; the Grand RH/ERH/
Selberg boundary); zero affirmative "human checked" in
RH L3. Break-proofs `cycle24-work/breakproofs/
break_r30.py` (R30-1 local-type-check claim reintroduced;
R30-2 module count mutated; R30-3 affirmative human-checked
inserted; R30-4 VerifyClassics pointer restored) — results
in §2.3.

Status bar recomputed from the model: unchanged (34
Established · 5.0 of 6 · 77/100) — the increment changes
no theorem's evidence dimensions. Footer data-model counts
derive from the model (sources 98 → 101, contributors
44 → 46 where shown).

### 2.3 Checks

- Regeneration: chain verify OK (427 entries); record diff
  exactly the staged edits (changed MN-THM-000032,
  MN-FML-000041; added 5 records; removed none).
- Generator build: v25 shipped with the generated-HTML
  suite PASS on the shipped file (R30 PASS line in build
  output).
- PRE-FLIGHT OK 7/7 (`cycle24-work/preflight-inc2.log`:
  model suite ALL TESTS PASS; generated-HTML R0–R30 ALL
  CHECKS PASS; FRESH; QUERY OK; chain 427 verify; anchor
  history OK 422 → 427).
- R30 break-proofs **4/4 caught**, each failing R30 (R30-3
  also trips R29's full-page human-checked scan, as
  expected): R30-1 local-type-check claim → "L3/L4 claims
  a local type-check"; R30-2 module count mutated →
  "RH L3 missing verified fragment '175,187'"; R30-3
  affirmative human-checked → caught by R30 and R29;
  R30-4 VerifyClassics pointer → "L3/L4 points at
  VerifyClassics".

### 2.4 Deviations from Gemini's text

1. **Schoenfeld attribution split** (Gemini grouped the
   Schoenfeld bound under the Robin1984 composition): the
   shipped text separates the two compositions (Robin1984
   → robin/lagarias; schoenfeld-rh-lean + compact edition
   → ψ bound), per Sutherland's pages.
2. **π-form relabelled** from a Lean-checked consequence
   to Schoenfeld's 1976 classical corollary, now
   unconditional via the proved RH, explicitly not
   separately Lean-checked in the Nov 2026 record.
3. **Comparator wording corrected** (three tools; pp.all
   scope narrowed to the arithmetic consequences; axiom
   facts stated as sourced).
4. **Code-line counts** replace Gemini's rounded "~300k /
   ~76k lines" (299,902 / 76,149 code lines).
5. **Community L3/L4 honesty branch** (beyond Gemini's
   RH-only text): the derived-text fix applies to FLT and
   Poincaré too, since the false local-type-check claim
   was in their L3/L4 as well. Their pilot deepening texts
   remain Increments 3–4.
6. **Model sources added** (Gemini's build was generator-
   only): the new L3 citations are backed by MN-SRC
   records so every claim traces to a source record, per
   MATHNET's evidence rules.

### 2.5 Honest limits

- The checking account is REPORTED from the certifying
  parties' published records (Sutherland's logs, Lean FRO
  statement), not re-run by MATHNET: MATHNET did not
  replay the RH proof, and L4 remains machine
  re-verification by external parties, never human
  comprehension. `human_review_status` stays "unreviewed";
  "human checked" stays withheld.
- Robin1984's repository has advanced past the checked
  commit 5ce18bf3; the record's checks concern that
  commit. schoenfeld-rh-lean is AI-written and not
  human-reviewed line by line (its own provenance note);
  it is machine-checked evidence, not human review.
- The π-form bound's unconditional status follows from
  Schoenfeld's 1976 conditional theorem plus the proved
  RH; MATHNET records it as a mathematical consequence,
  not as a separately machine-checked theorem.
- No rendered-page/browser check was run by this agent
  (no DOM on the VM); the parent's live test after deploy
  is the rendering authority.

## 3. Increment 3 — Batch A six admissions (34 → 40) + Gemini app-review additions — VERIFIED (disk)

Batch A (prep: `cycle24-work/batch-a-prep.md`, all six READY)
admits the Fundamental Theorem of Calculus, Euler's product
formula, the Basel problem, divergence of Σ1/p, Chebyshev
bounds and Bertrand's postulate as MN-THM-000035…000040.
The increment also carries the app-review additions Muse
decided under Jake's delegation from Gemini's review turn
(shared Doc, "CYCLE 24 — GEMINI APP-REVIEW TURN"):
Proposals 1, 2, 4, 5, the citation-copy half of Proposal 3,
and the Flag 6 queue fix. Disk only — the parent handles
Gemini's verdict turn, upload, CI, live check, and deploy.
Staged 8 Dec 2026 (UTC); v26 built and PRE-FLIGHT passed
the same night.

### 3.1 Verification before integration

- **Declarations at the pin** (Mathlib fc4f59e, doc-gen4
  pages live-checked 7 Dec 2026 21:09 UTC): FTC-1
  `Continuous.deriv_integral` (FundThmCalculus.lean:664),
  FTC-2 `intervalIntegral.integral_deriv_eq_sub` (:1176),
  Euler `riemannZeta_eulerProduct_hasProd`
  (DirichletLSeries.lean:91), Basel `hasSum_zeta_two`
  (ZetaValues.lean:448), Σ1/p
  `Nat.Primes.not_summable_one_div`
  (SumPrimeReciprocals.lean:124), Chebyshev
  `theta_le_log4_mul_x` (:190), `psi_le` (:472),
  `psi_le_const_mul_self` (:484), `psi_ge` (:517),
  Bertrand `Nat.exists_prime_lt_and_le_two_mul`
  (Bertrand.lean:225). Mathlib routes traced by grep:
  Euler via `eulerProduct_completely_multiplicative_hasProd`;
  Basel via Bernoulli polynomials + Fourier; Σ1/p via
  Erdős counting; Bertrand via `primorial_le_four_pow`
  (Primorial.lean:142, used at Bertrand.lean:187) — the
  traced Bertrand→Chebyshev edge.
- **Lean pipeline**: VerifyClassics gained 6 imports, 10
  examples, 10 `#print axioms`. Direct type-check exit 0
  (6m12s), all 10 new declarations standard-three axioms
  only. Full pipeline PASS — 67 checks, 0 failures, run
  `run-20261208T031154778856Z.json` (SHA fa349bfa…,
  VerifyClassics duration 434.7s); 50 declarations
  axiom-audited. Ten VRFs minted from that PASS run
  (MN-VRF-000045…000054).
- **Computational checks**: six new checks + self-test
  variants; main run 37 pass, 3 not_applicable, 0 fail
  (script SHA 81a89ae5…). One self-test arithmetic fault
  was caught and fixed before the main run (Σ1/p dyadic
  bound: 8363/10⁵ < 1/10; replaced with dyadic sub-block
  counting, bound > 0.163).

### 3.2 What changed

**Admissions** (prep order; each: main + independent
proof, formalisation(s) on the main proof, 2 sources from
2 parties, Levels 0–4, L5 computational check):

| ID | Theorem | Formalisation | Strength/depth (derived) |
|---|---|---|---|
| MN-THM-000035 | Fundamental Theorem of Calculus | MN-FML-000044/45 (Parts 1+2) | 75 / 5 |
| MN-THM-000036 | Euler's Product Formula for ζ(s) | MN-FML-000046 | 75 / 5 |
| MN-THM-000037 | Basel Problem: ζ(2) = π²/6 | MN-FML-000047 | 75 / 5 |
| MN-THM-000038 | Divergence of Σ 1/p over the Primes | MN-FML-000048 | 75 / 5 |
| MN-THM-000039 | Chebyshev Bounds on θ(x) and ψ(x) | MN-FML-000049…52 | 75 / 5 |
| MN-THM-000040 | Bertrand's Postulate | MN-FML-000053 | 75 / 5 |

Counts: theorems 34→40, proofs 61→73, formal proofs
43→53, verification runs 44→54, dependencies 78→95 (17
new edges), sources 101→113, contributors 46→53
(Gregory, Barrow, Newton, Leibniz, Bertrand, Chebyshev,
Erdős; Euler already MN-CON-000003; Mengoli author-note
only). Derived scores: each new theorem 75/5; collection
mean strength 76, mean depth 5.0; status bar 40 · 5.0 ·
76. Pathways: MN-PTH-000004 gains FTC after MVT and
Basel at the end; MN-PTH-000003 gains Euler, Σ1/p,
Chebyshev, Bertrand before the landmarks. Candidate
queue 41→35 (Batch A ranks removed, renumbered) with
Flag 6 stale rank references rewritten to title/ID
references. Scope note updated to "Forty classical
theorems … Cycle 24 Increment 3", quarantine sentence
kept verbatim.

**Honesty notes carried in the records** (R31-guarded):
FTC credits Gregory's 1668 first published proof; Euler
product stated for Re s > 1; Basel states the n = 0
junk-value term in Mathlib's `hasSum_zeta_two`; Σ1/p
credits Erdős's counting route as Mathlib's (Euler's
log-of-product route is the historical main proof, with
the FTA edge); Chebyshev states plainly that Mathlib's
log 2 / log 4 constants are weaker than Chebyshev's 1852
constants 0.92129 / 1.1056 and that θ ≤ log 4·x is
Erdős's 1932 result; Bertrand states the n = 1, p = 2
boundary and depends_on Chebyshev via the traced
`primorial_le_four_pow`. Basel's main route (sine-product
coefficient comparison) states its Weierstrass-completion
gap; the independent route is Fourier–Bernoulli,
Mathlib's own.

**App-review additions**:

1. **Proposal 1** — Learn §1.3 L3 row and §1.5
   View-in-Lean row carry the community-certified limb;
   landmark names derived from model stats (no
   hardcoding); R28c extended to assert the limb in both
   rows and every community MN-THM id in the L4 status
   cell.
2. **Proposal 2** — Ask MATHNET synonyms for all 40
   theorems (Gemini's 18-theorem table + Batch A aliases
   + an "irrationality of √p" collision fix); `qLandmarks`
   and `qKnockout` wired into the catalogue/dispatch;
   R23 extended so the resolution test list is derived
   from the model and cannot go stale.
3. **Proposal 5** — `_PILOT_L3_META` pre-wired for FLT
   ("How this proof was checked") and Poincaré ("How
   these proofs were checked"); `<em>` stripped in
   `renderRouteCardHTML` (Pigeonhole route-card bug);
   mobile tab fade cue in cycle20.css; R30 extended to
   forbid the local-pipeline pilot title in community
   L3/L4 and to assert no literal `<em>` in the
   Pigeonhole route card.
4. **Proposal 4 (the MN-BL-19 answer)** — "Concept
   links" toggle (default checked, so R13/R16 verify
   full geometry at load) + edge hierarchy (concept
   edges alpha 0.30 vs theorem edges 0.62); R21
   extended with Node-pinned alphas and filtering.
5. **Citation copy** — "Copy citation" button on detail
   pages (MN id + title + strength/depth + `#proof=`
   deep link), format Node-pinned in R31. Proposal 3's
   four new widgets deferred to a later increment.
6. **Flag 6** — stale queue rank references rewritten
   (see Admissions above).
7. **Glossary** — six new entries (θ(x), ψ(x), π(x)
   prime-counting disambiguation, ∏′, HasSum, HasProd;
   126→132 entries) and the ∫ entry extended with the
   interval form; R28c example-occurrence holds.

**Geometry (MN-BL-19 band, 34→40 nodes)** — hard counts
before/after (`cycle24-work/layout-inc3.json`): desktop
992×2604 hard=0 → 1010×3640 hard=0; narrow 560×2796
hard=0 → 560×3316 hard=0; all six counts (a–f) zero on
both. The canonical full layout search was too slow to
re-run whole (~45 min at 34 theorems), so positions were
found with its own building blocks: growth candidates +
descent + targeted repair + seeded anneal, verified by
the same `verify_geometry` the cache acceptance uses.
Desktop's last crossing (fta→c-div over c-contra) was
closed by a targeted full-routing micro-move (c-contra
+8y) after coarse-scored repair stalled at 1. Narrow
went barycenter start → full-routing per-crossing repair
(25→5) → seg-gradient descent (5→3) → mixed-move anneal
(3→0). The shipped cache is accepted only because both
layouts recompute hard=0.

### 3.3 Checks

- Regeneration (exactly one): chain 427 → 501 entries,
  cumulative c3b666388807 → 406e9675c5e6, model SHA
  788a737691d1…; record diff exactly the staged edits
  (37 changed, 74 added, 0 removed); chain verify OK.
- Generator build: v26 shipped (1,764,975 bytes, SHA
  0a11d829…) with the generated-HTML suite ALL CHECKS
  PASS on the shipped file. The first build attempt
  failed five guards (R23, R26, R27, R28d, R30) — all
  five were integration faults in this increment's new
  code/tests, fixed and re-verified (see §3.4 items
  6–10); no guard was weakened.
- PRE-FLIGHT OK: all 7 checks passed
  (`cycle24-work/preflight-inc3.txt`). The first
  PRE-FLIGHT run failed 1/7 (pipeline unit suite: two
  Cycle-20-era assertions hardcoding 40 declarations);
  the tests were refreshed to derive counts from the
  current declaration set and PRE-FLIGHT re-run clean.
- Break-proofs **10/10 caught**
  (`cycle24-work/breakproofs/breakproofs-inc3.log`):
  R28c-1/2 (limb strip, id drop), R23-1/2 (synonym
  removal, caveat alteration), R21-1/2 (alpha drift,
  toggle default), R30-1/2 (`<em>` strip removal, pilot
  title), R31-1/2 (0.92129 strip, citation drift) — each
  failing its target guard.
- Lean pipeline PASS 67/67 and comp-checks 37/3/0 as in
  §3.1; model suite T1–T19 PASS inside PRE-FLIGHT.

### 3.4 Deviations and integration fixes

1. **Proposal 1 L3 names**: Gemini's copy abbreviated
   the landmarks ("RH, FLT, and 3D Poincaré"); the
   shipped row renders the derived full titles
   ("Riemann Hypothesis, Fermat's Last Theorem, and 3D
   Poincaré Conjecture") because the no-hardcoding rule
   derives names from stats. Meaning unchanged.
2. **Proposal 5 mobile fade**: `nav.tabs` is
   `position: sticky`, so the fade pseudo-element needs
   no `position: relative` override; Gemini's CSS was
   adapted accordingly.
3. **FTC formalisation labelling**: Part 2 is a second
   FML (MN-FML-000045) on the main proof; the generator
   labels the second formalisation "alternative". The
   FML note states it is Part 2 of the same theorem.
4. **JOURNEY_GUIDE Guided-Path hardcoding** (Flag 2,
   second half) was not fixed in this increment; it is
   outside Proposal 1's build scope and is recorded
   here as a deferred nit.
5. **Layout search method**: shipped positions come
   from candidate search + repair + anneal over the
   canonical building blocks, not from a whole
   `compute_layout` run (see §3.2). Acceptance is the
   same hard=0 recomputation either way.
6. **R23 fixture bug** (this increment's test code):
   the FML lookup was keyed by proof_id while
   `formalisation` holds an FML id, so qLandmarks saw
   no community proofs. Fixed to key by FML id.
7. **R27 refresh contract**: `setShowConcepts`
   originally added a sixth `cb.clusterChange()` call
   site; it now routes through `applyVisibility` (the
   single refresh path), preserving the contract
   without amending the guard.
8. **R26 narrow a_outside**: canonical `_narrow_once`
   placed prime-reciprocals' 353.5-wide label at x=175
   (box starts at −1.75). `_narrow_once` now nudges x
   so every label box stays inside the stage.
9. **R28d break-test fixture**: the Cycle 23 synthetic
   attestation stopped qualifying when VerifyClassics
   changed (the rule working as designed). The fixture
   now refreshes its axioms map and verify-file SHA
   from the current model, and its counts derive from
   the model (40/40 cases pass).
10. **R30 harness**: `renderRouteCardHTML` needs the
    page-global `escHTML`; the Node harness now defines
    it with the template's exact implementation.
11. **Build integration**: TECHNIQUE_BUCKET gained the
    six Batch A mappings (Chebyshev/Bertrand Counting /
    Combinatorial, the rest Direct / Constructive) and
    three narrow short labels were recorded
    (prime-reciprocals, chebyshev-bounds, euler-product)
    following the Cycle 23 Poincaré pattern; full
    titles stay on the records.

### 3.5 Honest limits

- All twelve new sources are `peer_reviewed: "no"`
  (Wikipedia, university course pages, two arXiv
  preprints recorded as preprints): L1 is met by ≥2
  distinct parties, and `peer_reviewed_publication`
  evidence is honestly "absent" for all six theorems.
- Chebyshev's admitted bounds are Mathlib's weaker
  log 2 / log 4 forms; Chebyshev's sharper 1852
  constants are stated in the record but are not what
  the formalisation proves. Basel's main route carries
  a stated Weierstrass-completion gap; the formalised
  route is the independent Fourier–Bernoulli one.
- L4 remains absent for all six new theorems (no
  independent re-verification attestation); strength
  75/100 reflects that. Nothing here is human-refereed.
- The narrow layout at 40 theorems is solver-found and
  verified hard=0, but the canonical `compute_layout`
  narrow path still cannot produce it unaided (its
  descent gate skips at >90 dependencies and its repair
  stalls); future admissions should expect the same
  solver-assisted route until the canonical search is
  strengthened.
- No rendered-page/browser check was run by this agent
  (no DOM on the VM); the parent's live test after
  deploy is the rendering authority. Increment 4
  (PNT + Dirichlet, 40→42) and Increment 5 (Jake's
  proved works into the Lab) remain queued per the
  Cycle 24 plan.

### 3.6 Gemini verdict fix pass (B1–B4, N1–N2) — VERIFIED (disk)

Gemini's audit of the Increment 3 pack returned PASS
WITH CHANGES: four blocking record fixes and two
non-blocking hardenings. All replacement text was
applied verbatim in `cycle24-work/stage_inc3.py`
(B1–B4), `model/test_prototype.py` (N1),
`model/graph_v2.js` and `model/detail_v20.js` (N2),
then re-staged from `base-model-cycle24inc2.json`
(+ the pre-Inc-3 target queue) with `--phase2`
against the existing PASS `latest.json`
(run-20261208T031154778856Z.json, SHA fa349bfa…).
No Lean re-run; no layout solver re-run —
`layout-cache.json` is byte-identical
(838b916e…): the B-fixes touch no layout-relevant
field, so the cache projection still matches and
geometry re-verifies hard=0 on both layouts
(`cycle24-work/restage_inc3_fixes.py`).

- **B1 (Chebyshev maths):** MN-PRF-000070 steps
  rewritten (Λ(m) counted ⌊x/m⌋ times;
  ψ(x) − ψ(x/6) ≤ S(x) ≤ ψ(x); S(x) = A·x + O(log x),
  A ≈ 0.921292…; upper constant (6/5)A ≈ 1.10555…);
  MN-PRF-000071 Step 2 replaced with the
  factorization_lcmUpto route; MN-THM-000039
  Level 1 Step 1 and Level 2 steps replaced.
- **B2 (Erdős steps):** MN-PRF-000069 Step 4 now
  argues by contradiction (tail < 1/2 and
  N > 4·4^{π(y)}); MN-PRF-000073 steps rewritten
  (primes in (2n/3, n] divide C zero times; single
  primorial bound 4^{2n/3}; inequality closes at
  n ≥ 468) with the matching mistakes text.
- **B3 (source URLs):** MN-SRC-000105/000109/
  000111/000113 now carry the deep document URLs
  from batch-a-prep.md (Hughes LMS PDF; Conrad
  infinitudeofprimes PDF; Nonagon Chebyshev
  memoir page; Montréal Appendix5A.pdf), with
  matching theorem/proof `source_url` arrays
  (the Hughes URL was also added to
  MN-THM-000036 and MN-PRF-000064, where it was
  missing). All four URLs verified live 8 Dec
  2026 (HTTP 200; three PDFs, one article page).
  MN-SRC-000113's party/title already read
  University of Montréal, matching the
  dms.umontreal.ca host.
- **B4 (author + statement):** MN-PRF-000067
  author is now `"unknown"` (schema verified
  against MN-PRF-000022 on disk); MN-THM-000035
  informal_statement now binds f = F′ in Part 2.
- **N1:** R23's Inc 3 harness now feeds qLandmarks/
  qKnockout the real parsed PROOFS/EDGES/CONCEPTS
  from the shipped HTML instead of a synthetic
  fixture (Gemini's snippet typo corrected;
  edges mapped via the suite's own
  `edge_endpoints`, since shipped EDGES are
  objects).
- **N2:** `setShowConcepts` clears selected/hover/
  knockout state pointing at hidden concept nodes;
  `citationText` is gate-aware
  ("MATHNET Under Challenge" when
  gate === "UNDER_CHALLENGE", unchanged otherwise,
  so the R31 exact-format pin still holds).
- **Guard hardening (parent-approved addition):**
  new T21 in `model/test_model.py` fails on
  bare-homepage source URLs (non-http(s) scheme or
  root/empty path) across sources, theorems and
  proofs; break-proven 2/2
  (`cycle24-work/breakproofs/break_t21.py`). T21
  catches the root-homepage class only — the
  wrong-person/staff-page and directory-index
  defects in B3 needed human audit and still do.

Rebuilt v26: 1,767,007 bytes, SHA-256
`8df1adfc89988e15d61a4e7b613b8892022994657e8bbded78e09195840d7194`
(supersedes the audited `0a11d829…` build, kept as
`cycle24-work/generated-prototype-v26-prefix.html`).
Counts unchanged: 40 theorems / 73 proofs / 53
formal proofs / 54 verification runs / 95
dependencies / 113 sources / 53 contributors;
chain 427 → 501, cumulative `cd13487717c0`
(changed from `406e9675c5e6` because B1–B4 changed
record content; revision-history entries record
the fix-pass reason). Model diff against the
pre-fix build is exactly the B1–B4 fields plus
regeneration revision-history text; graph
positions and the target queue are byte-identical.
PRE-FLIGHT OK 7/7
(`cycle24-work/preflight-inc3-fixpass.txt`);
break_r31.py 10/10 and break_t21.py 2/2 (see
`cycle24-work/breakproofs/`). Nothing uploaded or
deployed in this pass — upload, CI and the live
check remain the parent's step, per the verdict's
clearance.

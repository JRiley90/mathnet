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

## 4. Increment 4 — PNT + Dirichlet deep pair (40 → 42) + Banzai cut-out fix — VERIFIED (disk)

The deep pair (prep: `cycle24-work/batch-a-prep.md` §§1–2,
both READY) admits the Prime Number Theorem as
MN-THM-000041 and Dirichlet's theorem on primes in
arithmetic progressions as MN-THM-000042. The increment
also carries Jake's Banzai cut-out fix (8 Dec 2026,
3:53am: Banzai is always the transparent cut-out, never
in a white box or on a background plate, everywhere in
the app). Disk only — the parent handles Gemini's
verdict turn, upload, CI, live check, and deploy. Staged
8 Dec 2026; v27 built and PRE-FLIGHT passed the same
day.

### 4.1 Verification before integration

- **Declarations at the pin** (Mathlib fc4f59e, grep- and
  doc-gen4-verified live, HTTP 200): PNT π-form
  `Nat.isEquivalent_primeCounting`
  (LSeries/WeakPNT.lean:143), θ-form
  `Chebyshev.isEquivalent_theta_id` (:102), ψ-form
  `Chebyshev.isEquivalent_psi_id` (:90, limit form
  `tendsto_psi_div_atTop` :84); Dirichlet
  `Nat.forall_exists_prime_gt_and_modEq`
  (LSeries/PrimesInAP.lean:463), infinitude form
  `Nat.infinite_setOfPred_prime_and_modEq` (:475),
  PNT-in-AP `Nat.isEquivalent_card_prime_modEq`
  (WeakPNT.lean:166). Sources MN-SRC-000114…000117
  (Wikipedia PNT, MIT 18.785 Lecture 16 (2025),
  Wikipedia Dirichlet, MIT 18.785 Lecture 17 (2015))
  live-checked HTTP 200; deep URLs only (T21).
- **Edges traced in Mathlib source, not assumed.**
  PNT→Chebyshev `depends_on`: the Wiener–Ikehara side
  condition is `Chebyshev.sum_range_vonMangoldt_le`
  (Chebyshev.lean:500, from `psi_le_const_mul_self`
  :484), spent at WeakPNT.lean:66; ψ − θ = o(x)
  (Chebyshev.lean:656); π-form from θ-form by Abel
  summation. PNT→Euler Product and Dirichlet→Euler
  Product `depends_on`: L-function nonvanishing on
  Re s ≥ 1 (Nonvanishing.lean:301) applies
  `LSeries_eulerProduct_exp_log` to ζ, L(·, χ),
  L(·, χ²); MN-THM-000036 records the ζ case, and the
  edge notes say so. Dirichlet→Totient `depends_on`:
  the traced role is φ(q) as character count /
  |(ZMod q)ˣ| and the 1/φ(q) constants, not the
  totient congruence itself; the edge note says so.
  **No PNT→RH edge and no RH→PNT edge** (PNT needs
  only ζ ≠ 0 on Re s = 1; RH would sharpen the error
  term to ψ(x) = x + O(√x log²x) — stated in text
  only). **No Dirichlet→PNT edge** (traced:
  PrimesInAP's infinitude proof uses
  `not_summable_residueClass_prime_div`, not
  PNT-in-AP; PNT-in-AP is recorded as Dirichlet's
  strengthening formalisation, proved via
  Wiener–Ikehara independently).
- **Lean pipeline**: VerifyClassics gained 2 imports
  (`LSeries.WeakPNT`, `LSeries.PrimesInAP`), 5
  examples, 5 `#print axioms`. Direct type-check exit
  0 (5m22s), all five new declarations standard-three
  axioms only. Full pipeline PASS — 72 checks, 0
  failures, run `run-20261208T120426692481Z.json`
  (SHA 58d2deb5…, VerifyClassics duration 350.2s);
  55 declarations, explicit tight bounds for all 55.
- **Comp-checks (L5)**: numbers recomputed
  independently before coding (π(10⁶) = 78,498; PNT
  ratios r(10³) = 1.1605, r(10⁴) = 1.1320,
  r(10⁵) = 1.1043, r(10⁶) = 1.0845; mod-5 lanes at
  10⁵ = 2387/2412/2402/2390; control lane (4, 2) =
  {2} only; PNT-in-AP ratios at 10⁵ in (1.05, 1.12);
  counts (3, 1) = 4784 vs (3, 2) = 4807). Self-test
  caught every wrong variant. Main run: 39 pass,
  3 not_applicable, 0 fail (42 results).

### 4.2 What changed

- **Records** (staged by `cycle24-work/stage_inc4.py`
  from the v26 base, two phases, ONE regeneration):
  theorems 40 → 42, proofs 73 → 77 (MN-PRF-000074…077:
  Hadamard/de la Vallée Poussin 1896 main +
  Erdős–Selberg 1949 independent for PNT; Dirichlet
  1837 main + Selberg 1949 elementary independent for
  Dirichlet), formal proofs 53 → 58 (MN-FML-000054…058:
  PNT π/θ/ψ forms documenting the ψ → θ → π
  equivalence chain; Dirichlet ∀n∃p>n form + PNT-in-AP
  strengthening), verification runs 54 → 59
  (MN-VRF-000055…059 minted from the pipeline PASS
  run), dependencies 95 → 104 (MN-DEP-000096…104),
  sources 113 → 117 (MN-SRC-000114…117;
  MN-SRC-000008 supports += both theorems),
  contributors 53 → 57 (MN-CON-000054…057: Hadamard,
  de la Vallée Poussin, Selberg, Legendre; Dirichlet
  MN-CON-000010, Gauss MN-CON-000005, Erdős
  MN-CON-000053 already present). Chain 501 → 534,
  cumulative `cd13487717c0` → `a50fea571bf3`. Model
  SHA-256 `8f8297ec351a…`. Status bar recomputed:
  42 Established · depth 5.0 of 6 · strength 76/100
  (both new theorems 75/5 — L4 absent, honestly).
- **Honesty notes** (R32-guarded): PNT's π-form is
  derived from θ ~ x; Mathlib's PNT is the ψ/θ form
  via Wiener–Ikehara — the equivalence chain is stated
  plainly; Chebyshev's elementary bounds alone do not
  suffice (θ ≍ x is not θ ~ x); PNT needs nonvanishing
  on Re s = 1 only, RH's √x log²x error term is text
  only. Dirichlet holds only for gcd(a, q) = 1 (the
  (4, 2) lane holds only p = 2); L(1, χ) ≠ 0 is the
  heart; PNT-in-AP is labelled the strengthening, and
  infinitude alone does not assert equidistribution.
  Euler 1775 (a = 1 case) and Legendre's conjecture
  are in the author notes; Selberg's elementary routes
  carry no separate formalisation and say so.
- **Banzai cut-out**: `model/assets/banzai-cutout.png`
  (154×168 RGBA, 53,699 bytes, true alpha 0–255,
  LANCZOS-downscaled from
  `cycle24-work/diagrams/banzai-cutout.png` 923×1010,
  visually verified on a dark panel) embedded as the
  single PNG data URI; `.banzai-avatar` has no border
  and no border-radius, `background-size:contain`,
  centred bottom; all three usages (brand header,
  breakthrough `.ai-head`, `.banzai-row`) share the
  class. The retired white-box avatar (320×320 RGB
  webp) is preserved at
  `cycle24-work/retired-banzai-avatar-whitebox.webp`
  and R32 asserts its base64 head and any
  `data:image/webp` are absent from the shipped HTML.
- **Queue, pathways, scope, glossary**: candidate
  queue 35 → 33 (PNT + Dirichlet removed, renumbered;
  no other entry cited them by rank or title —
  verified, with a loud assert if that stops being
  true; the GRH-Dirichlet entry's glossary note
  updated). MN-PTH-000003 gains 000041, 000042 before
  MN-THM-000032. Scope note → "Forty-two classical
  theorems … Cycle 24 Increment 4", NQE 8.7 quarantine
  sentence verbatim. Glossary gains `L(s, χ)` and
  `~[atTop]` (also_covers ∼, ≍, IsEquivalent) with
  examples occurring verbatim in the new records
  (R28c). Query synonyms gain the PNT/Dirichlet alias
  sets; technique buckets: PNT → Counting /
  Combinatorial, Dirichlet → Modular / Algebraic.
- **Geometry at 42 (MN-BL-19)**: canonical
  `compute_layout` ran first (1525.4s): desktop
  hard = 6 (f = 6), narrow hard = 50 (e = 1, f = 49)
  — canonical cannot reach hard = 0 unaided at 42,
  disclosed. Solver-assist with the same gl
  primitives: desktop warm-started from the v26 layout
  (hard 2 → anneal → 0). Narrow: v26 narrow layout
  y-scaled ×2.0 with the two new nodes at
  neighbour-centroid y (descent hard 7); repair
  stalled at pairs = 4 (bertrand→chebyshev blocked by
  PNT, fta→c-prime by Dirichlet, sqrt-p→c-prime by
  c-div, wilson→c-prime by harmonic); a teleport phase
  reached pairs = 0 but moved c-prime/chebyshev far
  from their slots; the accepted solution (v5,
  full-route trial scoring — coarse scoring overstates
  crossings and rejects moves the emit routing
  accepts) reaches pairs = 0 with c-prime and
  chebyshev-bounds unmoved (PNT (40, −20), Dirichlet
  (−40, −40), c-div (−40, +280) from the pairs = 4
  state, harmonic teleported then beautified back to
  (377, 1698) near its (369, 1634) slot). Final:
  desktop hard = 0, narrow hard = 0, cache-hit
  equality asserted; before/after in
  `cycle24-work/layout-inc4.json`. Solver scripts:
  `solve_narrow_inc4.py`, `_v2`, `_v4`, `_v5`, `_v6`
  (v3 superseded by v5/v6; all SHA-pinned in the
  pack).

### 4.3 Checks

- Generator suite R0–R32 ALL PASS on v27 (R32 new:
  Inc 4 honesty fragments + Banzai cut-out; R23
  extended with Inc 4 alias queries; R28c covers the
  two new glossary entries).
- PRE-FLIGHT OK: all 7 checks passed (verbatim in
  `cycle24-work/preflight-inc4.txt`).
- Break-proofs 10/10 caught
  (`cycle24-work/breakproofs/break_r32.py`, log
  verbatim in the pack): R32-1…6 (Wiener–Ikehara,
  gcd(a, q) = 1, retired webp head, border-radius,
  strengthening, do not suffice), R23-1/2 (pnt /
  pnt in ap synonyms), R28c-1/2 (glossary examples).
- v27: `model/generated-prototype-v27.html`,
  1,865,994 bytes, SHA-256
  `c0dbbb6324cb9332796edaf2a4f8a6df3f87b22f94cbca6c4ad5b5e71bb8bfc8`.

### 4.4 Deviations and integration fixes

1. **Queue-suggested PNT→Completeness edge declined.**
   The candidate queue proposed PNT depends_on
   MN-THM-000024 (Completeness); too generic — the
   c-limit `uses_definition` edge covers asymptotic
   equivalence. Recorded here as the deviation.
2. **SHORT_LABEL for Dirichlet** (build fail:
   narrow label out of viewBox, full title 566 units
   wide in a 560 stage). `short["dirichlet-theorem"] =
   "Dirichlet's Theorem"` added in build_prototype.py,
   mirroring graph_layout's `_SHORT_TITLES`; full title
   stays on the record.
3. **place_edge_labels post-pass** (R26 synthetic46
   narrow e = 1: crt→bezout vs wilson→euclid-lemma
   label overlap). A label whose best candidate still
   violated (or whose stage clamp traded out-of-stage
   for overlap) is now re-searched against ALL placed
   labels with the extended candidate set; only
   viol == 0 re-placements are accepted, so the pass
   can only remove (d)/(e) violations. Synthetic46
   a-e = 0 on both layouts after the fix; the shipped
   layout cache is byte-unchanged (cache hit verified).
4. **R12 avatar count** updated from the retired webp
   data URI to the PNG cut-out (exactly 1 embed; R32
   separately asserts webp absent and PNG == asset).
5. **T16 pin re-pinned** to the Inc 4 comp-checks
   script SHA `9814cae76a3f…` (script changed to add
   the PNT/Dirichlet checks; run re-recorded).
6. **Pipeline unit test** fixture gains the five Inc 4
   declarations; tight-bounds count 50 → 55 with
   explicit standard-three bounds asserted for the
   five.
7. **R23 guard strengthened after break-proof
   failure**: removing the "prime number theorem" /
   "dirichlet" synonyms was NOT caught (title-token
   fallback resolves the derived title queries). The
   R23 fixture now also asserts alias queries that
   resolve only through synonyms ("pnt", "hadamard",
   "how many primes", "pnt in ap", "primes in ap");
   the revised break-proofs (remove "pnt" / "pnt in
   ap") are caught. Guard strengthened, not weakened.
8. **Layout run interruptions**: two stage runs were
   stopped by the runtime mid-repair (SIGTERM); the
   checkpoint/resume path (desktop checkpoint hard = 0
   preserved; canonical result not rerun on resume)
   carried the work through. A checkpoint-overwrite
   flaw (a later candidate's repair overwriting an
   earlier better checkpoint) was found and fixed with
   a global-best guard.

### 4.5 Honest limits

- L4 absent for both new theorems (no independent
  re-run of MATHNET's Lean check yet — backlog
  MN-BL-11); strength 75/5 each, status bar 76/100.
- The formalised PNT route is Mathlib's modern
  Wiener–Ikehara route; the 1896 Hadamard/de la
  Vallée Poussin proof is architecture-labelled in
  the main proof, not formalised step-for-step. The
  Erdős–Selberg (PNT) and Selberg (Dirichlet)
  elementary routes carry no separate formalisation;
  the statements are verified under the main proofs'
  formalisations.
- Canonical `compute_layout` still cannot produce
  hard = 0 unaided at 42 theorems (desktop f = 6,
  narrow hard = 50); the shipped layout is
  solver-assisted as disclosed in §4.2 (MN-BL-19
  remains the scalability constraint; the R26
  synthetic46 benchmark reports f = 26/55 honestly
  with a-e = 0).
- L5 comp-checks are finite-range instance tests of
  asymptotic/infinitude claims; they verify the
  finite shadows (ratio convergence direction, lane
  growth, equidistribution windows), not the limits.

### 4.6 Gemini verdict fix pass (B1–B3, N1) — VERIFIED (disk)

Gemini's Inc 4 audit (shared Doc, 8 Dec 2026 ~12:35pm GMT)
returned PASS WITH CHANGES: B1 (Dirichlet L(1, χ) ≠ 0 proof
split into complex-χ conjugate/3–4–1 vs real-quadratic
class-number/ζ·L cases — 3–4–1 alone cancels for real
quadratic χ since ζ³·|L(χ)|⁴·|L(χ²)| has pole order 4;
Selberg 1949 elementary proof corrected to the
Σ (log p)/p form, principal character x/φ(q) only after
orthogonality averaging), B2 (mod-5 lane wording: remainders
1/2/3/4 hold 2,387 / 2,412 / 2,402 / 2,390 primes to 10⁵ —
independently recomputed by sieve; 2,412 includes p = 2, so
"ending 7" is 2,411), B3 (text-only CI fallback
`model/assets/banzai-cutout.b64.txt`, SHA-256
a5423bd41ef477a1529c7106eab302207e653797efbd9ebf46d89153cdcaca79,
71,600 base64 chars at 76/line), N1 (R32 sweeps every
`.banzai-avatar` CSS rule). B1/B2 applied verbatim in
`cycle24-work/stage_inc4.py` (SHA-256
5a962d38b4ab940a6bb56d02d9330d672c582b45b73c2dfded37a8f7d84adfea);
N1 in `model/test_prototype.py` (SHA-256
3c15ca09a0c29a2b5967c8aa9255dca65322f6d9146a5c74f723ffff1de21023).
PNT numbers independently recomputed before staging
(π(10⁶) = 78,498; ratios 1.1605 / 1.1320 / 1.1043 / 1.0845;
θ(10⁵)/10⁵ = 0.9969).

Re-staged from `base-model-cycle24inc3.json` via
`cycle24-work/restage_inc4_fixes.py` (layout cache-reuse:
projection SHA unchanged, verify_geometry hard = 0 both
layouts — no layout solver re-run, no Lean re-run, per the
verdict), --phase2 against the existing PASS latest.json,
ONE regenerate_chain (501 → 534, cumulative
cd13487717c0 → 5e6f1597714a). v27 rebuilt:
`model/generated-prototype-v27.html`, 1,867,624 bytes,
SHA-256 df9bfb0583a3db22451a9bd88d82b0eec0c07da19bd05cf0d44d7772e5304167;
model SHA-256 867f91a80a65…; counts unchanged (42 theorems,
77 proofs, 58 formal, 59 runs, 104 deps, 117 sources,
57 contributors; status bar 42 · 5.0 of 6 · 76/100).

Checks: PRE-FLIGHT OK 7/7 (`preflight-inc4-fixpass.txt`);
break_r32.py 10/10 caught; B3 fallback verified — with
`banzai-cutout.png` removed, `check_committed_html.py`
exit 0 FRESH (fallback build byte-identical) and
`test_prototype.py` ALL CHECKS PASS via
`banzai-cutout.b64.txt`; PNG restored (SHA-256
acaadb843bc29fbd80f793f2d7589d063c887bc620327d1cab35e0ac5e6bd978).
Cleared for upload per the verdict.

### 4.7 Upload, CI, deploy, live check — INCREMENT 4 CLOSED

Uploaded 8 Dec 2026 (5 pushes, sweep since `8ae5a47d`;
model+anchor+prototype together in the final push; head
`68ba741d7e10c9b1d2621404e89c00f1c19dcb97`; sync record
56 entries). CI #77 GREEN — run 48066529010, 1m34s,
observed via device browser at
github.com/JRiley90/mathnet/actions (head 68ba741d).

Deployed v27 byte-for-byte via artifact edit
(slug mathnet-mathematical-intelligence-network);
deployed index.html verified 1,867,624 bytes, SHA-256
df9bfb0583a3db22451a9bd88d82b0eec0c07da19bd05cf0d44d7772e5304167,
cmp identical to disk; shared — public link serves v27.

Live check 6/6 PASS (artifact inspection, build
4c5eb229-e07c-4d8d-b8df-42e7c08fb6b9, 8 Dec 2026):
(1) status bar 42 Established · 5.0 of 6 · 76/100;
(2) MN-THM-000041 shows π(10⁶) = 78,498;
(3) MN-THM-000042 carries the corrected real-quadratic
wording (3–4–1 cancels there; class-number/ζ·L separate
argument) and Four-lanes counts 2,387/2,412/2,402/2,390
with p = 2 in the 2 mod 5 lane;
(4) Banzai transparent cut-out, no white box/plate —
header directly observed at desktop + 390px; all other
instances share the same transparent .banzai-avatar asset
(non-header views verified via shared asset/CSS, no
screenshot capture in the inspection bundle);
(5) Ask "pnt" and "hadamard" each return exactly
MN-THM-000041 (traced deterministically through the
shipped query engine; no interactive Ask capture);
(6) 390px layout pass, 0px overflow, no overlap
(tab strip scrolls horizontally by design).

Closure recorded in the shared Doc (export-verified,
shared-doc-export12.txt line 4859) and MEMORY.md.
NEXT: Theme Increment — Gemini's "Verified Matrix
Observatory" spec (shared Doc theme section; export
shared-doc-export11.txt lines 3208+), built guarded
(contrast, geometry hard=0 unchanged, 60fps,
reduced-motion, light mode, evidence colours keep
meanings), then Gemini audit → CI → deploy → live check
incl. 390px.

## 5. Theme Increment — "Verified Matrix Observatory" (Gemini spec) — BUILT (disk), audit Go due

Spec: Gemini, shared Doc export 11 lines 3208–3630 (8 Dec
2026 ~6:40am). Jake's direction (8 Dec 6:32am): "like the
Matrix but everything clear to see and professional".
Base: v27 live (42 theorems, SHA df9bfb05…; model
867f91a8…, chain 534, cumulative 5e6f1597714a). Disk
only — no upload/deploy; Gemini's audit Go gates the rest.

### 5.1 What was built (v28)

- Palettes: Obsidian Lattice dark + Archival Vellum light,
  spec hex verbatim as CSS tokens (cycle20.css top block
  replaces the Inc 3 stage tokens); legacy tokens mapped
  from recomputed contrast (--teal #2DD4BF/#0B6B5E,
  --cyan-dim #1B6B73/#5E97A1, --bg2 #050D0C/#EAF0EE);
  offline system font stacks; tabular numerals.
- Graph (paint-only, zero geometry change): Paint Step 0
  (stage bg, cached vignette, 16-column proof-symbol rain
  from the 24-symbol glossary set, seeded stateless
  columns 10–20px/s), world-anchored 40/200px grid tile,
  Atmosphere toggle (zero-spin rAF; stops on hidden tab,
  deferred layout, reduced-motion; redraw debt honoured),
  pre-baked 64px halo stamps (no shadow-blur), 6-layer
  evidence micro-arcs (r+4; L3 phosphor-lean, present
  cyan, challenged amber, n/a dashed grey) and dashed
  landmark orbital rings (r+8) from derived NODES
  layers/community data, concept inner diamonds,
  fibre-optic deduction pulses (prerequisite→dependent,
  in-chain only), 850ms scanline first-visit reveal
  (nodes below the scanline at 0.15 alpha), paint order
  preserved (Step 0 prepended).
- Surfaces: obsidian-glass cards with cyan evidence spine
  (amber when challenged), landmark gradient edge,
  statement math callouts, manifesto plaque (text
  verbatim), Lab amber quarantine stripe + spine, frosted
  status bar with live-dot telemetry, phosphor tab
  underlines, code-well inputs with ask chevron,
  :focus-visible cyan, copy feedback ("✓ Copied" +
  aria-live), 160ms view transitions, strength sweep,
  44px touch floor ≤640px, global reduced-motion guard.
- Personalisation (on-device only, model/prefs_v28.js):
  localStorage mathnet_prefs_v1 — theme mirror,
  atmosphere, concept links, remembered journey level,
  collapsed fields, visited theorems, wow dismissal,
  seen-reveal; sanitize/merge pure-tested; footer reset
  restores defaults live. Progress pills derive totals
  from PROOFS.length (never hardcoded). Evidence pips
  (evPipsHTML) on cards, inspector and detail; visited
  "✓ Explored" chips; wow quick-start strip (Riemann
  evidence tab, Bézout knockout, √2 journey level 0);
  graph/cards empty states with filter summaries and
  resets; refusal starter chips (all three verified
  answerable by R34 against the real catalogue).
- Build: OUT → generated-prototype-v28.html; NODES gains
  derived layers + community flags (same derivations as
  the Learn stats; model untouched); prefs embedded
  between graph and wiring; THEME-* patch block adds the
  wow strip, empty states, pills, card classes/pips and
  footer reset. Stage: cycle24-work/stage_theme.py
  (model SHA + layout projection + hard=0 asserts, then
  build). R27 init-order harness now runs with
  reduced-motion on (it asserts DOM state, not animation;
  keeps the rAF spin guard meaningful).

### 5.2 Guards

- R24 extended: merged :root/light token blocks (cascade
  order — the Observatory block overrides the template),
  .btn pairs via --cyan-soft/--cyan-hover composites,
  code pairs via --code-ink/--code-bg, badge/chip
  composites from the light cyan token, plus every new
  text surface (wow, pills, empty states, refusal,
  statements, telemetry) in both themes — all ≥ 4.5:1.
- New R34 Theme Integrity: spec token hex pins (both
  themes), zero external resources, reduced-motion in
  CSS + JS, halo-stamp draw + no ctx.shadowBlur, Banzai
  drop-shadow present, semantic colour invariants
  (challenged→amber, Lab amber spine), NODES layers/
  community vs PROOFS + model, wow/prefs/empty-state
  wiring, Node tests (CANVAS_THEME, 24 rain symbols,
  arc states, atmo stop matrix, pulse/reveal/rain
  bounds, prefs sanitize/merge, pip classes, refusal
  starters on real data), layout-cache SHA pinned
  byte-identical to Inc 4 (a8f55ddd…).
- Break-proofs: break_r34.py 13/13 caught (10 R34 + 2 R24
  + symbol-set drift; log break-r34.log).
- PRE-FLIGHT OK: all 7 checks passed
  (preflight-theme.txt; anchor history vs Inc 4 base:
  model_changed=False, chain 534→534).

### 5.3 Artefact + deviations

v28: model/generated-prototype-v28.html, 1,917,890 bytes,
SHA-256 3f7943b8b0baf39053d977cd54298530b9f701463aadce09bb954ab93f03f2d2.
Evidence pack Doc "MATHNET Cycle 24 Theme Increment —
Evidence Pack" (1Ya8D8V7NLrlOpz-yHqC9gJQJXJ4J5nBPOCi1KQfKSWs),
export-verified (tail + fragments). GO DUE appended to
the shared Doc (export 13 verified, no glue).

Deviations from spec (full reasoning in the pack):
canvas label fonts stay generic stacks (R13/R16 glyph
metrics); atmosphere default ON in light too; rain
opacities from Rank 2; inspector journey stays level 0;
pill silverFill #0A1518/#F8FAF9; .banzai-bubble-av does
not exist (real .banzai-avatar styled; spec border:none
not used — R32 white-box guard); pips 14px per (d)2;
challenged pips amber incl. L3; legacy token mappings
computed; header.top selector; R27 harness RM on.

NEXT: Gemini audit Go (cloud browser, best model) →
fix pass if PASS WITH CHANGES → upload sweep since head
68ba741d → CI observed green → deploy byte-for-byte →
live check (incl. 390px, atmosphere toggle, wow chips,
cut-out, light mode). Then Increment 5 (Jake's proved
works → Lab).

### 5.4 Fix pass (Gemini verdict PASS WITH CHANGES, 8 Dec 2026 ~1:58pm GMT)

Gemini caught two real browser-runtime bugs static guards missed:
- **B1 (showstopper):** the theme's `.banzai-avatar{background:transparent;…}`
  override used the CSS `background` shorthand, which resets
  `background-image` to none — Banzai would have been invisible
  everywhere. Fix: shorthand removed (filter only); R32 hardened to
  reject any `background:` shorthand in override rules; new break-proof
  R32-SH caught (`.banzai-avatar rule[4] uses background: shorthand`).
- **B2:** atmosphere rAF loop died permanently after the first tab
  switch (draw() never re-kicked it). Fix: `kickAtmo()` at end of
  `draw()`, guarded `kickAtmo`/`atmoTick` per verdict, `paintGrid(s, th)`
  drops the per-frame layout read. Zero-spin preserved.
- **N1:** R34 attribute-order-independent `<link href=http…>` check;
  wheel interrupts the reveal.

Rebuilt v28: 1,918,158 bytes, SHA-256
`25be0543b3abde1007eccdd64d2f90c5ad895ae8c0c327c21c4fe2d5bcb81ce7`.
PRE-FLIGHT OK 7/7 (`cycle24-work/preflight-theme-fixpass.txt`,
--base-model/--base-anchor cycle24inc4). Break-proofs 14/14 caught
(`cycle24-work/breakproofs/break-r34-fixpass.log`, incl. R32-SH).
Model/chain/layout untouched. Upload sweep since head 68ba741d next;
CI observation + deploy + live check are the parent's steps.

### 5.5 Deploy + live check — FAILED (8 Dec 2026 ~2:41–2:44pm GMT)

CI #80 observed GREEN (run 48083488639, head d0277420, 2m35s).
v28 deployed byte-for-byte (deployed index.html SHA-256
25be0543… = disk, 1,918,158 bytes) and shared. Live check
(artifact inspection 37fd134a) FAILED overall:

- Root cause (confirmed on disk): script-order regression.
  `renderCards()` is invoked at generated-prototype-v28.html:5877
  and calls `evPipsHTML(p)`, whose first operation is
  `LAYER_META.map(...)`; the `var LAYER_META = [...]` assignment
  sits at line 6025 (model/detail_v20.js:25), later in the same
  script block. On load LAYER_META is undefined → pageerror
  "Cannot read properties of undefined (reading 'map')" → the
  rest of the script block (tab wiring, theme toggle, LEVELS
  ladder, hash routing, Ask wiring) never executes.
- Item results: (1) Banzai cut-out PARTIAL — header PASS in
  light (cut-out + drop shadow, zero white box, desktop + 390px);
  dark + AI/SI cards not observable (toggle/tabs dead).
  (2) Rain/pulse resume FAIL — tab switching dead, sequence
  unperformable; atmosphere machinery itself correctly wired.
  (3) Themes PARTIAL — Archival Vellum light PASS (legible,
  0px mobile overflow); Obsidian Lattice dark NOT OBSERVED.
  (4) Wow strip FAIL/PARTIAL — renders; landmark evidence +
  beginner detail throw the same .map error; dismissal wired
  but not interaction-tested. (5) Micro-arcs + orbital rings
  PASS; 6-pip meters FAIL (cards never render). (6) Console
  FAIL — 2 pageerrors. Counter PASS: 42 · 5.0 of 6 · 76/100.
- Action taken: live artifact restored to v21 (v27 build,
  SHA df9bfb05…) and re-shared so the public link serves the
  working 42-theorem app; v28 remains a saved version.
- Fix required (disk, then upload → CI → redeploy → live
  check): move LAYER_META (+ LEVEL_NAMES) declaration above
  the EXPLORE CARDS section / before renderCards() runs (or
  defer renderCards()); harden evPipsHTML with an undefined
  fallback; add a load-time regression guard (no pageerror;
  rendered cards == PROOFS.length) with break-proof. Theme
  Increment is NOT closed; §5 closure pending the fix pass.

### 5.6 Live-check fix pass + deterministic boot (8 Dec 2026 ~2:46–3:20pm GMT)

Fix pass for the §5.5 failure, extended by Jake's 2:51pm
addendum ("make sure everything on it works properly and
in depth and it isn't slow or laggy") and Gemini's 100x
review Step 1 (cycle24-work/100x-review-gemini.md).

- Root-cause fix: the generator lifts the LAYER_META +
  LEVEL_NAMES block out of detail_v20.js (single source of
  truth) and emits it before the Explore cards section
  (C24-LAYER-META-EARLY); evPipsHTML hardened via
  layerMetaSafe() — an ordering slip now degrades to a
  label-only meter instead of aborting the script
  (evidenceTrailHTML hardened the same way).
- Deterministic boot (model/boot_v28.js): MATHNET_BOOT()
  runs on DOMContentLoaded in explicit order — data
  (parse + freeze records + required-node assertions) →
  hydrate (theme tokens + prefs + filter state) → indexes
  (adjacency + search; renderCards reads the search index)
  → mount (renderer + counter) → render (cards, Lab
  filter, path steppers) → route (hash). Every load-time
  execution (renderCards, labFilter, initPathSteppers,
  applyHash) moved out of script eval into boot steps;
  listener registration stays at eval (closures only).
  A failed assertion stops the boot and shows a visible
  #boot-banner naming the step — never a silent dead
  page. Boot log + MATHNET_BOOT_OK + data-boot="ok" are
  the machine-readable success state. Wiring's eval-time
  applyFilters() stays (R27 pre-init counter contract;
  order-safe by its clusterSummary null guard) and boot
  'mount' re-runs it authoritatively.
- New guard R35 (model/test_load_time.js + test_prototype
  .py): executes the shipped page headlessly (scripts
  verbatim, DOM from shipped markup, browser eval order)
  — 50 assertions: first-load counters/headings/controls
  before interaction; every tab/toggle/zoom/filter/search
  control responds with exact filed counts; every card
  opens its record; every chip/Learn/journey/Ask link
  lands on the record it names (200+ chip landings);
  Ask answers from records (FTA dependencies, pnt alias)
  and refuses honestly with working starters; deep links
  (#proof= slug + MN id, #view=, #lab=, #ai=, invalid
  fallback, hashchange); keyboard focus reaches controls;
  atmosphere zero-spin + resume; phone scroll-gesture
  safety (pointercancel clears pan state); boot order +
  banner failure path. Static half: :focus-visible
  outline, touch-action:pan-y + zoomed none, sticky tabs
  + scroll-margin, zero position:fixed, 390px tab scroll,
  paint order (Step 0 → nodes → edge labels with halo),
  anchor/router-link integrity, page-weight budget
  2,600,000B.
- Measured performance (harness, shipped bytes; budgets
  in R35): settle (parse+eval+DCL+reveal) 899ms of
  6000ms budget; graph first paint 642ms of 4000ms; tab
  switch max 19ms of 750ms; detail open max 180ms of
  1500ms; atmosphere frame avg 3.0ms of 16ms. Page
  weight 1,928,604B of 2,600,000B (headroom 671,396B);
  visuals wiring must lazy-load inside this budget
  (Gemini critical-path 1.5MB governs first paint).
- Rebuilt v28: 1,928,604 bytes, SHA-256 c637b6d3…;
  model/chain/layout untouched (867f91a8…, 534,
  5e6f1597714a; hard=0 both layouts). PRE-FLIGHT OK 7/7
  (preflight-theme-livefix.txt). Break-proofs:
  break_r35.py 17/17 CAUGHT (boot step removal/reorder,
  LAYER_META deletion, tab/theme/Ask/deep-link/filter/
  chip breaks, focus/touch/weight/perf/banner breaks;
  two first-run misses — focus/touch pins matched
  component rules instead of the global/stage rules, and
  the token pin matched its label not its condition —
  were repaired to exact-rule pins and re-proven; the
  weight mutation also exposed R32 regex backtracking
  on brace-free text, now scoped to style blocks) +
  break_r34.py regression 14/14 CAUGHT — logs in
  break-r35.log / break-r34-livefix.log.
- Upload sweep since head d0277420 follows; CI
  observation + redeploy + live check are the parent's
  steps. Theme Increment closes only on a passing live
  check (acceptance: zero console errors; 42 cards with
  pips; rain resumes after tab switch; dark toggle;
  Banzai cut-out both modes; wow actions + dismissal;
  counter 42 · 5.0 · 76 desktop + 390px).

### 5.7 Redeploy live check PARTIAL FAIL — rolled back to v27 (8 Dec 2026 ~6:02pm GMT)

Fixed v28 (1,928,604 bytes, SHA-256 c637b6d3…) redeployed byte-for-byte (artifact v23, cmp-verified) + shared after CI #82 GREEN (run 48123345286, head 95eb58fd). Independent inspection e33ceb60 + local R35 executed run (50/50 PASS, perf settle 1689ms / first paint 1109ms / tab max 171ms / frame avg 7.1ms).

Passed (observed): first-load counters 42 · 5.0 of 6 · 76/100; zero console/page errors; no boot banner; 42 Explore cards with 6-pip meters each opening its record; 8 tabs switch; Banzai cut-out + shadow, no white box (light, desktop+390px); 0px overflow at 390px; R35-executed theme flip/persist, atmosphere resume, wow actions + dismissal persistence, Ask + refusal, deep links, filters, keyboard focus.

Failed acceptance (verbatim):
1. Zoomed-state phone scroll trap: `.graph-stage.graph-zoomed{touch-action:none}` — after zoom/focus, touch starting on canvas pans graph instead of scrolling page. Fix: page-scroll escape (pan-y one-finger vertical or explicit Move-graph toggle); kickAtmo in showView('universe').
2. Hash router hijacks AI source anchors: unparseable hashes (e.g. `#ai-src-AI-001-primary`) route to Universe instead of scrolling to the source line. Fix: ignore hashes matching an existing element id; route only #proof=/#view=/#lab=/#ai=.
3. Sticky nav+status tall at 390px (status wraps to five lines inside sticky nav, covers top slice; scroll-margin may not clear). Fix: status out of sticky nav ≤640px or one-line collapse; raise scroll-margin-top.
4. Light-mode rain alpha 0.035 barely perceptible. Fix: ~0.06.
Not inspection-observed (R35/source-derived): dark-mode visuals, animation frames, scroll gestures, Tab traversal. Mirror-button 1px clip is by design (keyboard-only; canvas hit-test ≥44px).

Action: rolled back to v21 (v27 df9bfb05…), re-shared; public link serves working 42. Theme Increment NOT closed. Next: fix pass 2 (items 1–4 + R35 extensions: zoomed scroll test, #ai-src anchor test, sticky-height assertion, dark capture) → Gemini audit → CI → redeploy → recorded-interaction live check. Shared Doc entry export-verified (shared-doc-export18.txt).

### 5.8 Fix pass 2 — scroll trap, anchor router, sticky height, light rain (8 Dec 2026 ~6:20pm GMT)

Fix pass for the §5.7 partial fail (disk only; Gemini
audit Go follows, then CI/deploy/live check by parent).
Base: fixed v28 c637b6d3… (head 95eb58fd). Live app
still serves v27.

- (1) Zoomed-state scroll trap: `.graph-zoomed`
  touch-action:none deleted in both sources
  (cycle20.css + C18-CSS media block);
  `.graph-stage{touch-action:pan-y}` at every zoom
  level. `scrollIntent(dx,dy)` pure guard (|dy|>6,
  vertical-dominant) aborts touch pan/node-drag to the
  page scroll when Move mode is off; full pan + node
  drag behind the new Move-graph toggle (#graph-move,
  aria-pressed, `.graph-moving` owns touch capture);
  pinch zoom unaffected (pan-y does not claim pinch).
  `showView('universe')` explicitly scheduleDraw +
  kickAtmo (C24F2-SHOWVIEW-KICK).
- (2) Anchor-aware router (C24F2-ANCHOR-ROUTER):
  hashes naming an existing element id activate the
  owning view, scroll to the element, flash it, keep
  the hash — never reroute to Universe. Router hashes
  and the unknown-hash Universe fallback unchanged.
- (3) Sticky height: ≤640px status bar collapses to
  one horizontally scrollable line (was five wrapped
  lines inside the sticky nav); `[id]`
  scroll-margin-top 140px desktop / 104px phone. R35
  recomputes sticky chrome from the shipped CSS
  (tab 2.5rem + tabs padding 8px + status padding/
  font) and requires margins to clear it (~89px
  phone / ~113px desktop estimates).
- (4) Light rain: rainGlyph 0.035→0.06, rainHead
  0.07→0.10; R24 contrast passes; R35 pins the alpha
  in a visible band (0.055–0.09).
- R35 extensions (executed): zoomed-scroll-escape,
  pinch-zoom-still-works, move-graph-toggle,
  showview-kicks-atmosphere, anchor-hash-scrolls-not-
  reroutes, anchor-hashchange-scrolls,
  unknown-anchor-fallback, dark-mode-capture,
  light-mode-capture; static: trap-rule absence,
  Move toggle pins, sticky-height assertion, rain
  band. Break-proofs R35-19..25 reintroduce each
  defect class (trap rule, neutered scrollIntent,
  disabled anchor branch, wrapping status, 0.035
  rain, removed showView kick, dark --bg swap).
- RSI-10 (gate redesign): the R35 stub dispatched
  DOMContentLoaded twice (document pushed twice into
  the event path), double-wiring graph init so the
  Move toggle cancelled itself. Stub path fixed to
  real DOM semantics; graph init() made idempotent
  (initDone guard); scroll tests measure synchronous
  handler draws after draining camera animations.
  Full ledger: cycle24-work/rsi-ledger.md (RSI-01..11;
  Gemini self-audit requested in the GO DUE).
- Rebuilt v28: 1,933,577 bytes, SHA-256 5dc6c1da…;
  model/chain/layout untouched (867f91a8…, 534,
  5e6f1597714a; hard=0 both). PRE-FLIGHT OK 7/7
  (preflight-theme-fixpass2.txt). Break-proofs:
  break_r35.py 24/24 + R34 regression (logs
  break-r35-fixpass2.log / break-r34-fixpass2.log).
- Deviations: Move toggle over touch-action:none
  (page-scroll-first rule); status one-line collapse
  instead of leaving the sticky nav; rainHead raised
  with rainGlyph; anchor branch covers all element-id
  hashes, not only #ai-src-.

### 5.9 Fix pass 2 — Gemini verdict, upload, CI, redeploy, live check (8 Dec 2026 ~9:12pm GMT)

Gemini verdict on the fix-pass-2 pack (shared Doc,
export20): CLEARED FOR UPLOAD (YES). All four fixes
PASS (scroll escape incl. wow-landmark path; anchor
router; sticky maths independently recomputed — true
phone sticky ~93px vs 104px margin, desktop ~113px
vs 140px; light rain composited CR 1.09:1 trail /
1.16:1 head). All 5 reasoned deviations approved.
Non-blocking hardening items recorded for Step 2 in
the RSI ledger (mid-width 641–850px wrap → nowrap to
860px; phone margin 116px + R35 max(tab_min,44px) +
sticky ceiling ≤104px; RSI-04 full anchor sweep;
RSI-12 composited CR band [1.08,1.22]; R35-22
diagnostic ordering; Fix-2 notes: #view-detail guard,
decodeURIComponent wrap, file:// setHash check).

- RSI ledger updated: Gemini's self-audit (export20
  §2) appended in substance + RSI-12 (perceptual
  calibration) and RSI-13 (audit diff-blindness &
  spec-echo bias) adopted as GATE LIVE entries.
- Build re-verified before upload: v28 1,933,577
  bytes, SHA-256 5dc6c1da…; PRE-FLIGHT OK 7/7
  (preflight-theme-fixpass2.txt); model/chain/layout
  untouched (867f91a8…, 534, 5e6f1597714a).
- Upload/CI/deploy/live-check record follows in this
  section as each step lands. Theme Increment closes
  only on a full recorded-interaction live-check pass;
  any failure rolls back to v27 (df9bfb05…) and is
  recorded here + in the shared Doc with an RSI entry.
- Upload attempt (8 Dec ~9:45pm GMT): BLOCKED on
  approval. Both the head check (list_commits) and
  push-files sweep part 1 hit the Muse app's GitHub
  egress approval card, which expired unanswered
  (Jake napping) — "The action was not performed."
  Nothing was pushed; repo head remains 95eb58fd;
  live app still serves v27. The approval card may
  remain available for future work. Prepared and
  ready: push manifests
  ~/workspace/mathnet-fixpass2-push1.paths (model +
  anchor + prototype trio) and push2.paths (code +
  work sweep, 19 paths, 1,572,611B); rebuild from
  current sources is byte-identical (stage_theme.py,
  R35 PASS, perf settle 918ms / first paint 568ms /
  tab 21ms / detail 216ms / frame 3.05ms). Next: on
  Jake's approval tap, push part 1 then the trio →
  observe CI green → deploy → recorded-interaction
  live check. Theme Increment NOT closed.

### 5.9 addendum — fix pass 2 uploaded; CI observation pending signed-in browser (8 Dec 2026 ~10:36pm GMT)

Jake approved the GitHub upload taps. Pushes landed: `3a99b42b` (code+work sweep) then head `afff8837` (model+anchor+prototype trio, 10:30pm GMT; verified via list_commits read tool). v28 on disk re-verified: 1,933,577 bytes, SHA-256 `5dc6c1da2efa2017feefb3a59e851c1950865bf13b852882f5ef59b4d94e7dfc`. Local replication of the CI workflow steps on the shipped bytes: test_model ALL TESTS PASS; test_verify_pipeline 85 tests OK; test_prototype ALL CHECKS PASS (R35: weight 1,933,577B of 2,600,000B, perf settle 1169ms / firstPaint 875ms / tab 50ms / detail 183ms / frame 3.4ms); check_committed_html FRESH; R35 executed directly 59 pass / 0 fail (incl. zoomed-scroll-escape, anchor-hash-scrolls-not-reroutes, no-pageerrors-throughout). Anchor history OK per preflight-theme-fixpass2.txt. NOT yet done: observation of the actual GitHub Actions run for head afff8837 — the repo is private (unauthenticated fetch 404) and the GitHub MCP connector exposes no Actions/check-runs tool, so run observation needs the signed-in browser. Per the standing gate, NO deploy on unobserved CI: live app still serves v27 (artifact v21). Next: browser observes run for afff8837 → on green, deploy byte-for-byte (SHA 5dc6c1da…) → share → recorded-interaction live check → closure records.

### 5.10 Fix pass 2 redeployed; live check PARTIAL FAIL (rain perceptibility) — rolled back to v27 (8 Dec 2026 ~10:45pm GMT)

Upload (Jake approved 10:30pm): head afff8837. CI #84 GREEN (run 48177136297, 2m6s). v28 fix pass 2 deployed byte-for-byte (SHA 5dc6c1da…, builder cmp-verified) and shared. Live check (artifact inspection 22:36Z):

PASSED (directly evidenced): (1) first-load counters 42 · 5.0 of 6 · 76/100; (2) zero console/page errors, no boot banner; (3) 42 Explore cards + 6-pip meters (boot-gate asserted); (11a) 0px overflow at 390px; (7-light) Banzai transparent cut-out, no white box.

SOURCE-SUPPORTED, NOT EXERCISED IN CAPTURE (probe acts=0; R35 executed 59/59 locally covers these paths): (4) tabs; (5) rain resume; (8) wow actions + dismissal persistence; (9) Ask + refusal starters; (10) #ai-src anchor scroll; (12) zoomed scroll escape + Move toggle.

FAILED: (11c) light-mode rain NOT visibly perceptible in captures — alpha 0.06/0.10 on #EDF2F0 shows no discernible symbols, despite Gemini's composited-CR maths (1.09:1) and the R35 band [0.055, 0.09]. NOT VERIFIED: (6) dark mode never captured (light-only evidence); (7-dark) Banzai dark uncaptured.

ACTION: live artifact restored to v21 (v27, SHA df9bfb05…) and re-shared; public link serves working 42. Theme Increment NOT closed.

RSI: RSI-12 gate redesign required — luminance-ratio maths alone does not predict capture/phone perceptibility. New gate: capture-based perceptibility (pixel-sample rendered canvas for glyph presence/contrast at 390px light + dark) with sabotage proof; alpha band re-derived from capture evidence (inspection recommends glyph ~0.16–0.20, head ~0.30). Evidence-gap class (RSI-11 extension): live-check inspection must include a dark-mode capture and recorded interactions; R35 executed tests remain necessary but the live evidence bundle must show dark + interactions before closure.

NEXT: fix pass 3 (rain alpha + capture-based gate + break-proofs) → Gemini audit → CI → redeploy → live check incl. dark capture → close theme → Step 2 Performance.

### 5.9 addendum — publish history reconciled; live-check partial fail; fix-forward; fix pass 3 (8 Dec 2026 ~11:30pm GMT)

Publish history (reconciled against artifact state, superseding the §5.10 rollback note where they differ): fix pass 2 was built and Gemini-cleared for upload (8:40pm); upload waited on Jake's GitHub approval tap (card expired while he napped), landed ~10:30pm (head afff8837), CI #84 green. The built theme version (artifact v24) then sat unpublished in preview while artifact v21 (v27) remained the live/shared version — the publish step had stuck, and publish state had been reported without live-link verification. Jake spotted no change at 11:10pm ("Crack on with MATHNET it hasn't changed since I went to sleep wtf Banzai!"). The stuck publish was found and the theme version put live on the public link at 11:15pm (restore + share of v24); the public link then served v28 fix pass 2 (SHA 5dc6c1da…). §5.10's rollback-to-v27 record reflects the earlier 10:45pm action; the 11:15pm restore+share is the later state and the one the live check below ran against.

Live check (inspection f472510b) PARTIAL FAIL: counters 42·5.0·76 PASS; zero pageerrors, no boot banner PASS; 42 cards + meters PASS; 390px 0px overflow + one-line status bar PASS (nuance: status line horizontally scrollable, later counters start off-screen). FAIL: light-mode proof-symbol rain not discernibly visible in captures — CANVAS_THEME.light rainGlyph rgba(14,111,69,0.06), rainHead rgba(9,101,115,0.10) over stage #EDF2F0/#F5F9F7; the loop runs and resumes correctly but reads invisible. Evidence gaps: no dark-mode capture; no recorded interactions (probe acts=0) — tabs/dark toggle/anchors/zoom-scroll code-verified only.

Decision: FIX FORWARD, no rollback. v28 fix pass 2 stays live because v27 is worse on every other axis (no rain, wrapped status, zoomed scroll trap); the Theme Increment stays UNCLOSED until fix pass 3 passes the full live check. The deviation is put to Gemini for audit in the fix-pass-3 GO DUE.

Fix pass 3 (single change, disk only; Gemini audit → CI → deploy → live check by parent): light rainGlyph 0.06→0.20, rainHead 0.10→0.32 (glyph size stays 12px; dark unchanged; alphabet glossary-only; zero-spin contract unchanged). RSI-12 gate redesigned to capture-based perceptibility (rendered-pixel floors; old alphas fail, new pass; sabotage-proven), replacing the proxy-only CR band as the deciding gate. Dark-capture Banzai pixel assertion + executed recorded-interaction tests (tabs, dark toggle both ways, #ai-src anchor, zoomed scroll escape, visibility resume) added to R35. New v28: 1,934,094 bytes, SHA-256 b8cc260405372b0ec4180434006e3a30b87b11084d001bcd4ce45b972056189f; model/chain/layout byte-identical. Pack: cycle24-work/cycle-24-theme-fixpass3-evidence-pack.md (Doc 1dEvDY4bKWR54lRL4J9G8YMzYtcEo0L20my1tQxFXYBY).

Jake's ultimate-best directive (8 Dec 2026 11:21pm, verbatim): "The entire theme needs to suit the site professionally and be the best it can be for a site for proofs for everyone to see this is supposed to be the ultimate best app it can benif its kind build everything and add everything it needs, tell Gemini's you're opinions, ask hownit can make everything better and then add everything to the website". Applied as an expanded Gemini ask in the same GO DUE: Part A fix pass 3 audit + Part B 100× ultimate-best refresh — Muse's opinions stated (theme restraint/readability-first; best content built but not in: 88 visuals, 81 Facts, 25 Breakthroughs, Lab works, Weil, batches B–E, widgets, chaos interactive; performance/phone decide retention; trust surfaces to finish; sequence fix pass 3 → performance/phone → visuals/facts/breakthroughs → Lab works → Weil + batches/widgets), Gemini to challenge, re-rank, name what's missing, and write full specs/fixes + RSI self-audit in the shared Doc. Evidence bar never lowered; done-only rule stands.

Jake's theme-wide directive (9 Dec 2026 12:55am, verbatim): "I want the whole theme of MATHNET to be the best it can possibly be an not just the map matrix themed all of it but it has to be professional". Folded into the same GO DUE as Part C: a theme-wide Matrix-professional system for every surface (typography, tabs, cards/meters, panels/modals, controls, search, Beginner's Guide, Lab matte/dashed separation kept, Breakthroughs/Facts surfaces, boot/empty states, scrollbars/focus rings, dark + light first-class equals) — Muse's opinions (disciplined tokens, phosphor rationed by meaning, one token system, restrained motion, accessibility floors, 30-second trust test) put to Gemini for challenge, with full spec + sequencing + guard additions requested. Collision record: two fix-pass-3 agents ran concurrently (dispatches 10:42pm/11:18pm); the first stopped ~12:05am and preserved evidence (cycle24-work/fixpass3-collision/); this build is the single-writer build, all guards + R35/R34 break-proofs re-run cleanly against it (RSI-15 single-writer gate added). Dark-rain adjudication put to Gemini with capture numbers verbatim (shipped dark 19px/8.4 ghost-faint vs raised 270px/17.9; Muse recommends raising dark).

### 5.11 Fix pass 3 — Gemini Fix A1 applied (dark rain raised) + N1 hardening; cleared for upload, disk only (9 Dec 2026 ~4:11am GMT)

Gemini's verdict on the fix-pass-3 pack (shared Doc export22, Part A): PASS WITH CHANGES — one required change before upload: RAISE DARK RAIN. Fix-forward decision approved; light 0.20/0.32 confirmed calibrated; capture gate approved with dark-floor upgrade. Fix A1 applied verbatim by agent-C (single-writer registry: agent-C ACTIVE 02:25Z, agent-B closed COMPLETED; pre-edit backups in cycle24-work/fixpass3/fix-a1-backup/):

1. model/graph_v2.js CANVAS_THEME.dark: rainGlyph rgba(52,245,154,0.048)→0.11, rainHead rgba(56,232,240,0.095)→0.22; CANVAS_THEME comment updated (both light 0.20/0.32 and dark 0.11/0.22 calibrated from 390×480 capture evidence under RSI-12).
2. model/test_prototype.py R35 gate: honest floors light {perc30:600, meanD:18.0, head40:80, headThr:40}, dark {perc30:120, meanD:12.0, head40:35, headThr:40}; CR bands light glyph (1.20,1.60)/head (1.35,1.90), dark glyph (1.12,1.40)/head (1.30,1.85); 24-glyph bitmap completeness check added before the theme loop (all RAIN_SYMBOLS must have non-None bitmaps in rain_glyphs.py upfront).
3. cycle24-work/breakproofs/break_r35.py: R35-27 now mutates from 0.11/0.22 to near-zero 0.01/0.02; R35-27b added restoring old ghost-faint 0.048/0.095.
4. N1 hardening (Gemini-approved, folded in): (a) build_prototype.py emits <meta name="mathnet-build" content="v28-fp3-fb3502db6365"> — deterministic short SHA over all build inputs (C24-BUILD-MARKER), so the RSI-14 live-link checker can verify the served build from the public URL; (b) mechanical writer lock cycle24-work/writer_lock.py (fcntl.flock LOCK_EX|LOCK_NB on cycle24-work/.writer-lock, PID recorded, kernel releases on exit) enforced at entry of stage_theme.py, stage_inc2.py, stage_inc3.py, stage_inc4.py, stage_inc4-pre-fixpass.py — a second concurrent writer aborts with exit 2 before touching model/. Sabotage proof cycle24-work/fixpass3/lock-sabotage.py PASS: second-writer attempt aborted (exit 2, holder named), stage_theme.py entry while held aborted, post-release acquire clean (no dead-holder wedge).

Rebuild: two stage_theme.py runs byte-identical (CMP-IDENTICAL). New v28: 1,934,409 bytes, SHA-256 ded485852b4058ff553fb921d3ed301e2f29651a6dc6d84a7d0db3bf03ec2f39 (supersedes b8cc2604…; +315 bytes = build marker + comment). Weight 1,934,409 ≤ 2,600,000 budget. Invariants unchanged: model 867f91a80a65…, chain 534 entries cumulative 5e6f1597714a…, layout-cache a8f55ddd…, verify_geometry hard=0 both layouts.

Verification (all against the shipping build): PRE-FLIGHT OK 7/7 (run_all_checks exit 0); R35 load-time harness 60 pass / 0 fail; perf parseMs 265, evalMs 554, firstPaintMs 834, settleMs 1193, tabSwitchMaxMs 26, detailOpenMaxMs 109, frameAvgMs 3.82 (all inside budgets); break_r35.py 31/31 CAUGHT; break_r34.py 14/14 CAUGHT. Captures 390×480 (cycle24-work/fixpass3/fix-a1-captures.log): shipped dark perc30 270 (>120), meanD 17.93 (>12.0), head40 136 (>35), coverage 0.0153, CR glyph 1.191 / head 1.594 (inside bands); shipped light perc30 1630, meanD 33.72, head40 191, CR 1.330/1.628. R35-27b sabotage fails loudly on all five dark checks: perc30 19 < 120, meanD 8.4 < 12.0, head40 0 < 35, glyph CR 1.058 outside [1.12, 1.40], head CR 1.147 outside [1.30, 1.85]. R35-27 (near-zero) likewise caught (0 / 2.6 / 0). Pre-A1 dark render saved as stage-dark-prea1-alphas-390x480.png for the record.

State: Fix Pass 3 CLEARED FOR UPLOAD per Gemini's verdict conditions (Fix A1 + PRE-FLIGHT 7/7 + break_r35 31/31 + break_r34 14/14 all met). NOT uploaded/deployed by this agent — parent drives upload → CI observed green → deploy byte-for-byte → full RSI-11/14 live check (build-marker match on public URL, dark+light captures desktop+390px, recorded interactions, Galaxy S25 confirmation by Jake) → theme closure. Theme Increment remains UNCLOSED until that live check passes; v28 fix pass 2 (5dc6c1da…) remains live meanwhile (fix-forward stands).

### 5.12 Fix Pass 3 ship attempt (mathnet-loop, 9 Dec 2026 4:57am–8:30am GMT)

- RSI audit: Fix A1 disk state verified (rebuild CMP-IDENTICAL, SHA ded48585…, PRE-FLIGHT 7/7, break_r35 31/31, break_r34 14/14 re-run this iteration).
- Upload already landed 4:12am (commit 9098333d, side-chat push) before this loop run.
- CI OBSERVED RED: run #85 (48226707262) failed solely on R35 — `rain capture gate: rain_glyphs import failed: No module named 'rain_glyphs'`. Root cause: model/rain_glyphs.py (new Fix Pass 3 dependency) was omitted from the push manifest; confirmed absent remotely.
- Failure class: INCOMPLETE PUSH MANIFEST (local-only dependency). Gate: cycle24-work/check_push_manifest.py (RSI-16) — sabotage proof: manifest without rain_glyphs FAILS naming it; every future push runs this gate against manifest + committed tree before upload.
- Fix push (rain_glyphs.py) attempted three times from this detached run; each GitHub write approval timed out unanswered, and a duplicate side-chat push approval was also pending. Remote still lacks the file at 8:30am. Deploy correctly NOT performed (never deploy on unobserved/red CI).
- Live check (browser, 5:00–5:07am): public page functional on the previous build — counters 42·5.0·76, all 8 tabs switch, Ask/search pass, Banzai cut-out clean both modes, light rain perceptible (faint); dark rain barely perceptible at normal size; live mathnet-build meta could not be read through the share iframe (unverified, not absent). Live page is NOT functionally broken, so no rollback; fix-forward stands.
- State: Theme Increment UNCLOSED. Next: approve/land the rain_glyphs.py push → observe CI green → deploy ded48585… byte-for-byte → full live check incl. served-marker verification + dark capture → theme closure, then Step 2 (performance/phone + Part C theme system per Gemini sequencing).

### 5.13 Fix Pass 3 close-out re-verified; blocked on one pending approval — RSI-17 (mathnet-loop, 9 Dec 2026 10:22am GMT)

- RSI audit: previous iteration's failure class named APPROVAL BOTTLENECK / DUPLICATE PUSH ATTEMPTS — three detached push attempts timed out (5:07/6:11/8:30am) while a foreground approval for the identical push (rain_glyphs.py + test_load_time.js, requested 2026-12-09T06:12:35Z) sat pending. New mechanical gate RSI-17 (cycle24-work/check_pending_push.py): snapshot pending approvals before any push; a pending purpose covering JRiley90/mathnet push + any manifest path BLOCKS the push and surfaces the pending card. Proof: current snapshot BLOCKS naming both paths; empty-pending sabotage PASSes. Ledger: RSI-17.
- Writer gate: agent-E registered ACTIVE, writer-check PASS (single ACTIVE). Lock holder pid 3383 dead (flock released).
- Disk re-verified: stage_theme.py x2 byte-identical; v28 1,934,409 bytes, SHA-256 ded485852b4058ff553fb921d3ed301e2f29651a6dc6d84a7d0db3bf03ec2f39, marker v28-fp3-fb3502db6365; model 867f91a8..., chain 534 cumulative 5e6f1597714a..., layout hard=0 both. PRE-FLIGHT OK 7/7 with explicit base pair (run-all-correct-20261209-1022.log); R35 perf settle 1283ms / firstPaint 978ms / tab 27ms / detail 263ms / frame 4.62ms. Targeted Fix-A1 sabotage 7/7 CAUGHT (R35-26/27/27b/28/29/30/31; break-r35-targeted-20261209-1022.log); full 31/31+14/14 stand from the 4:11am proof on identical bytes.
- Remote verified live: head 9098333d; model/rain_glyphs.py absent remotely; model/test_load_time.js present but older blob (cdccf807 vs disk 51a71cb5). RSI-16 manifest gate re-proven with refreshed committed list (57 files): manifest PASS, sabotage omitting rain_glyphs FAILS naming it.
- Live state: artifact shared=true, no build running; public link serves v28 fix pass 2 (functional 42). Served marker still unverified through share iframe (RSI-14 residual). No deploy (CI red/unobserved for the fix), no rollback (live functional), no duplicate push (RSI-17).
- Read-only prep: Step 2 (v29) build checklist written (cycle24-work/fixpass3/step2-v29-build-checklist-20261209.md) — S2-1 indexes R36-1/2, S2-2 render budgets, S2-3 phone sheet/sticky hardening, S2-4 lineage/facets + anchor sweep, S2-5 six-layer ledger, S2-6 Part C tokens + 6-surface captures.
- Blocker: Jake's tap on the pending GitHub approval card (push rain_glyphs.py + test_load_time.js, pending since 6:12am). Then: CI green observed -> deploy ded48585... byte-for-byte -> full live check (marker match, dark+light captures, recorded interactions, 390px) -> theme closure -> Step 2 v29. Theme Increment UNCLOSED. Money £0.

### 5.14 Gemini verdict CONDITIONAL PASS; Fixes M1/M2/M3 applied + proven (9 Dec 2026 11:04am GMT)

Gemini turn driven in cloud browser (10:59-11:04am, replied "done"; verdict in shared Doc, export25 — inserted mid-Doc at line 2920, Gemini's own placement self-audit flags the repeat; content read in full). Verdict: CONDITIONAL PASS — proceed the moment Jake taps the pending 06:12:35Z card; do not cancel/re-queue. Items: disk/pre-flight PASS (reported), RSI-16 PASS WITH CHANGES (M1 before next upload), RSI-17 PASS WITH CHANGES (M2 before next upload), live/rollback PASS, RSI-14 marker WARNING (read meta inside iframe frame at live check; visible Build token in v29), truth bar PASS. Gemini self-audit (protocol D): its Fix A1 clearance audited only disk artefacts and never the upload manifest/approval path — repeated class (CI #22/#34/#44); new gates G11 (M1 verbatim output required for any future clearance) + G12 (M2 single-flight). Step 2 re-ranked: S2-0 Part C tokens first (v29a preferred, then v29b performance/phone/trust), S2-6-GATE last; checklist updated.

Fixes applied this run (agent-F, writer-check PASS; shipped build untouched, SHA ded48585... unchanged):
- M1: cycle24-work/check_push_manifest.py replaced with git-blob SHA parity + CI-reference gate. Self-test PASS 4/4. Live: complete remote tree (105 files, model+lean-test+cycle20/21/22-work listings) — pending manifest {rain_glyphs.py, test_load_time.js} PASS (no other stale blobs in scanned CI scope); sabotage omit-rain FAILS (CI_REF_ABSENT), omit-test_load_time FAILS (STALE remote=cdccf807 != disk=51a71cb5). First live run against an incomplete 59-file snapshot false-flagged 6 cycle*-work refs — all six verified present remotely; snapshot completeness is now part of the gate's operating rule (tree must cover every CI-referenced root).
- M2: cycle24-work/check_pending_push.py replaced with fail-closed repo-wide single-flight (fresh <=300s snapshot, exit 2 stale/malformed, exit 1 any active pending push for JRiley90/mathnet even without filenames). Self-test PASS 5/5. Live fresh snapshot (11:05:45Z): BLOCK naming approval 71b101ee... + both paths.
- M3: run_all_checks.py fail-fast no-git diagnostic (exit 2, explicit base-pair message; verified live). M1 immediately caught M3's own divergence (STALE run_all_checks.py remote=0b66941c != disk=b82b4d48); next-push manifest {rain_glyphs.py, test_load_time.js, run_all_checks.py} PASS — the post-approval push sweep must also carry the gate scripts + records.
- State: still blocked on Jake's tap on the pending card. On approval: CI green observed on landed SHA -> deploy ded48585... -> G10 live check (marker read inside iframe frame context; if platform blocks it, record the limit honestly, visible Build token lands in v29a) -> theme closure -> v29a Part C tokens. Money £0.

### 5.15 Loop 11:15am — RSI-18 start-mode gate + R36 token baseline; blocker unchanged (9 Dec 2026 11:15am GMT)

- RSI audit of the 11:04am iteration: M1/M2/M3 held, but the loop-start moment was ungated. New failure class GATE FALSE-ALARM AT REST: writer-check.py (RSI-15) requires exactly 1 ACTIVE writer, so between loops (0 ACTIVE, all COMPLETED) it FAILs with the same signal as a collision — this run hit it verbatim before registering. Cadence overlap (this run scheduled 10:57am, prior records landed 11:10am) made the start decision rest on a human reading PROGRESS.md.
- Gate (RSI-18): writer-check.py --start <agent> — PASS iff 0 ACTIVE or sole ACTIVE is the caller; FAIL if another writer is ACTIVE or two-plus are; fail-closed exit 2 (empty/duplicate/unknown registry). Dispatch mode unchanged. Self-test 10/10 PASS; live sabotage --start agent-X FAILs naming agent-G (rsi18-gates-20261209-1115.log). Backup writer-check.py.pre-rsi18.
- Step (b) prep: R36 token baseline measured. New cycle24-work/token_inventory.py (TOKEN vs STRAY colour literals across 9 sources; self-test 7/7; --strict = v29a ship gate). Baseline: TOKEN 114 (86 distinct), STRAY 93 (63 distinct) — cycle20.css 56, build_prototype.py 28, graph_v2.js 6, boot_v28.js 3 (token-inventory-20261209-1115.json). Strict FAILs today by design; v29a migration is a measured 93 literals. CANVAS_THEME counts as a token source; first scanner draft (137 strays) corrected before recording.
- State: pending approval 71b101ee… re-verified pending (fresh M2 snapshot BLOCKs; no duplicate push). Live artifact shared=true, no build running; served-marker read blocked at tool layer this run, not retried — G10 still owns it. Next-push manifest 7 paths (next-push-manifest-20261209-1115.txt); M1 result in rebuild-gates-20261209-1115.log.
- Gemini: pack Doc 1ORKr56TOxXRuifxArXMtHWTGkSHySHKgglvxdkmHD94 + GO DUE appended to shared Doc (export27). Verdict pending at log time; blocking fixes, if any, land next iteration before any upload.
- Theme Increment UNCLOSED. Money £0. Next: Jake tap -> CI green observed -> deploy ded48585… -> G10 live check -> closure -> v29a tokens (R36 strict).

### 5.16 Gemini re-audit PASS WITH CHANGES; RSI-18/R36 v3 fixes applied (9 Dec 2026 11:31am GMT)

- Gemini re-audit (export30, code-verified against pack v2; G13a completeness PASS): RSI-18 core lifecycle + flock closure verified, 3 edge bugs caught (start/reuse-completed PASS-vs-claim exit-2 contradiction; malformed WRITER lines silently dropped; missing trailing newline corrupts registry on claim). R36: key loopholes closed, real Lab violation caught in build_prototype.py:3158 (lab-banned-var:--cyan, v29a fix), 5 scanner bugs (var() fallback double-bypass, greedy named-colour shadowing + SVG/JS named misses + 36/148 named list, line-level is_custom + unanchored token block + multi-line Lab selector, 4 graph_v2.js rgba()-helper false positives, --html allowlist/print/fail-closed gaps) + unscanned base template (+28 compiled strays).
- Fixes applied + proven (rsi18c-gates-20261209-1115.log): writer-check v4 — line-based parse (malformed -> exit 2), start/reuse -> exit 2, claim newline-safe + os.replace atomic + lock_path for side-effect-free tests; self-test 18/18 PASS. token_inventory v3 — balanced var() scan, full 148 named colours, var-blanking before named scan, SVG/JS named assignments, anchored top-level token blocks with per-declaration classification, numeric-channel FUNC_COLOUR (helpers no longer false-positive), multi-line Lab selectors + --line-glow, @media print exemption, compiled sweep applies counted allowlist, any-missing-source fail-closed, base template added to sources; self-test 28/28 PASS.
- Baseline v3 (token-inventory-v3-20261209-1115.json): sources TOKEN 130, STRAY 132, allowlisted 3, unallowlisted 129 (cycle20.css 56, build_prototype.py 29, base template 42, graph_v2.js 2 real, boot 3 allowlisted). Compiled v28 sweep: TOKEN 130, STRAY 118, unallowlisted 115 — matches Gemini's corrected ~115 figure; compiled count is the v29a ship-gate target (source count includes template literals the builder strips). PRE-FLIGHT OK 7/7 this run (run-all-20261209-1115.log); build ded48585… untouched (rebuild x2 CMP-IDENTICAL; M1 PASS, M2 BLOCK on fresh snapshot).
- Gemini G13b self-audit: read-back did not run on the 11:15am turn (honest admission); root cause named OVERSIZED-DOC TOOL-TRUNCATION / MID-DOC SEAM DRIFT (~160KB Doc, verdicts stacking at the Cycle 24 Inc 1 seam). Structural remedy proposed for Jake's approval: archive Cycles 1-23 to a read-only Doc, keep the shared Doc lean (<40KB). Not actioned — Jake's call, recorded here + final report.
- State: Theme Increment UNCLOSED; blocker unchanged (Jake's tap on approval 71b101ee…). Sequence: tap -> CI green observed -> deploy ded48585… -> G10 live check -> closure -> 5-file sweep (writer-check/token_inventory v3 + gates, own tap, M1+M2) -> v29a (R36 source + compiled strict). Money £0.

### 5.17 Loop 11:57am — RSI-19 lock reconciliation + v29a prep; Gemini PASS WITH CHANGES, fixes applied (9 Dec 2026)

- RSI audit of the 11:15am iteration: its gates were proven one signal at a time. At this start the three single-writer signals disagreed — registry 0 ACTIVE, flock free, lock content "pid=19447 owner=stage_theme.py" (pid dead). New failure class LOCK-STATE DIVERGENCE (RSI-19); writer-check --claim also records the short-lived claim process's pid, so registry pid fields never prove liveness.
- Gate: cycle24-work/check_lock_state.py reconciles registry + flock probe + lock content + zombie-aware pid liveness. Live catch same iteration: gate reported STAGE-HELD and exposed orphaned background exec shells re-running stage_theme.py concurrently (BACKGROUNDED-EXEC ORPHANS); orphans killed, shipping build hash intact, clean rebuild CMP-IDENTICAL ded48585…, PRE-FLIGHT OK 7/7.
- Gemini verdict (export33, G13b read-back ran; verdict again at the mid-Doc seam): PASS WITH CHANGES. Blocking fixes applied + proven: (1) check_lock_state v2 — STAGE-HELD blocks by default (exit 1; exit 0 only with --allow-stage-held + in-tree ancestor), lock agent= mismatch DIVERGENT, atomic no-create probe, zombie-aware liveness, --as single-use/invalid validation at rest; self-test 22/22 PASS. Gemini gate G14 (cross-signal reconciliation) recorded. (2) v29a_dispositions — property-aware classification (background-not-border sabotage PASS), occurrence-count source/compiled reconciliation, token_inventory --html --json support added (self-test 28/28); all 36 ambiguous classes adjudicated and encoded: final dispositions TOKENISE 95, COMMENT-REWRITE 22, LAB-FIX 2, CANVAS 2, TEMPLATE-STRIP 8, AMBIGUOUS 0; self-test 8/8. COMMENT ruling: rewrite the 22 stale-palette comments in v29a, no scanner exemption. (3) token_contrast_guard v2 — alpha compositing over explicit @--backdrop surfaces (translucent without backdrop fails closed), all text floors 4.5, comment stripping + light cascade inheritance, 36 binding pairs (72 checks live PASS, minima light cyan-hover chip 5.43:1), 14 V29A pairs pending tokens; self-test 9/9. 20 Part C tokens required in v29a (9 confirmed + 11 companions).
- Gates: M1 PASS (11-path manifest incl. writer_lock agent= field, post-fix re-run), M2 BLOCK on fresh snapshot (approval 71b101ee… still pending; no duplicate push). Live artifact shared=true, serving fix pass 2; no deploy, no rollback. Build ded48585… untouched (model/ unmodified this iteration).
- Records: pack Doc 1uXGYsdKuemKOHPJlMLbaIiK4iOOvrfXvpmjQiTUP5RY; shared Doc exports 32-34; RSI-19 ledger entry.
- Theme Increment UNCLOSED. Money £0. Next: Jake tap -> CI green observed -> deploy ded48585… -> G10 live check -> closure -> 11-path sweep (M1+M2, own tap) -> v29a (R36 strict 0 both sweeps, contrast guard wired, dispositions + comment rewrites applied, break_r36 7/7, 6-surface captures).

### 5.18 Loop 12:57pm — RSI-20 G10 ship-path rehearsal + gate; blocker unchanged (9 Dec 2026)

- RSI audit of the 11:57am iteration: its Gemini fixes held (check_lock_state v2 22/22, dispositions AMBIGUOUS 0, contrast guard 72/72), but five consecutive iterations (10:22-11:57) had improved disk gates while G10 — the post-deploy closure check itself (served marker read, dark+light captures, recorded interactions, 390px overflow) — remained unproven. New failure class SHIP-PATH UNREHEARSED (RSI-20): the blocked step's verification route was never exercised against the live surface while waiting for the blocker to clear; had the marker-read route been platform-blocked, closure would have stalled after deploy (RSI-11/14 pattern).
- Gate: cycle24-work/g10_livecheck_gate.py — fail-closed verifier over a structured JSON live-check report (exit 2 malformed/unmeasured incl. overflow null and marker-unreadable-without-blocker; exit 1 criteria unmet named; exit 0 closure met or honest rehearsal). Self-test 14/14. V2 improvement caught live in this rehearsal: v1's shape error (overflow unmeasured) masked the rain failures; v2 names every measurable failure under exit 2 (sabotage case unmeasured-does-not-mask-rain).
- G10 rehearsal against live fix pass 2 (browser 13:02-13:07 UTC + artifact inspection 7047f585): counters verbatim PASS (42 / 5.0 of 6 / 76/100), no boot banner, 42 cards, all 8 tabs rendered, theme toggle both ways, Banzai transparent cut-out no white box both modes, Ask starter computed answer (MN-THM-000013), console_errors [], 390px overflow 0px. FAIL: rain not perceptible either mode (pixel-diff 0/73,892 changed both modes; hero dark 41/350,000) — the known fp2 failure Fix Pass 3 fixes on disk, now proven measurable live. Marker route PROVEN: inspection reads source+published heads directly (live fp2 head confirmed no mathnet-build meta); post-deploy the same read returns v28-fp3-fb3502db6365. Combined gate verdict EXIT 1 naming only the two rain failures (g10-gate-20261209-1257.log).
- Disk re-verified: rebuild x2 CMP-IDENTICAL ded48585…, 1,934,409 bytes; PRE-FLIGHT OK 7/7 (explicit base pair; R35 settle 1279ms / firstPaint 897ms / tab 32ms / detail 204ms / frame 3.42ms); chain 534, cumulative 5e6f1597714a…. Remote head verified live 9098333d. M1 PASS (11-path; sabotage FAILS naming rain_glyphs); M2 fresh snapshot 13:02:15Z BLOCKs on approval 71b101ee… (no duplicate push). Next-push manifest 12 paths (+ g10_livecheck_gate.py).
- Gemini: pack Doc 1Elm3V8cXjXCy4l2FE5brPQj6d6UFbZu-nCPVAkantPs (export-verified 22,720 chars) + GO DUE appended to shared Doc (export35). Gemini verdict PASS WITH CHANGES (export36): 6 blocking gate gaps (self-attested marker, NaN bypass, missing RSI-11 interactions, partial tab sweep, vibes-only rain boolean, uncorrelated routes) + G15 rehearsal gate. Fixes applied: g10 gate v3 verbatim (self-test 24/24); follow-up live measurements (13:23-13:28 UTC) closed the 3 caveats (Atmosphere [checked]; dark rain raw 2,080px animation runs, >30 49px sub-perceptual; light raw 0 pixel-static; rain-resume/anchor/wow/ai_card PASS; 12 acts); v3 rehearsal verdict EXIT 1 rain-only (dark 49<100, light 0). M1 PASS 12-path. Close-out appended to shared Doc (export37).
- Theme Increment UNCLOSED. Money £0. Next: Jake tap -> CI green observed -> deploy ded48585… -> G10 closure through the gate (mode=closure) -> theme closure -> 12-path sweep -> v29a.

### 5.19 Rain-resume fix — live re-check items 3/5/7a root-caused and fixed on disk (9 Dec 2026, agent-K)

- Live state: build v28-fp3-fb3502db6365 (ded48585…) deployed + shared 9 Dec ~1:57pm; CI #86 green. Two independent real-browser live checks: items 1,2,4,6 PASS both runs (dark rain perceptible, Banzai no white box, 8 tabs, Ask + refusal). Conflicts: item 3 rain resume (run 1: 0 changed pixels over 6s after Explore→Universe; run 2: columns present but 116 dim pixels over 2s, best shift 0px); item 5 wow persistence (run 1 PASS, run 2 strip visible after reload); item 7a desktop anchor first lines hidden behind sticky chrome.
- RSI audit (RSI-21): failure class SINGLE-POINT-OF-FAILURE RESUME + PROXY-GATE BLIND SPOT. The atmosphere loop's restart after a tab return depended on one synchronous kickAtmo() evaluated at view-switch time; the ResizeObserver/IntersectionObserver return paths only called scheduleDraw() despite comments claiming they re-kick, and atmoTick's trailing kick was skipped if draw() threw — any defer-evaluated kick or draw exception left the loop permanently dead. R35-31/R35-24 guarded kick presence, and the harness "atmosphere-resumes" check pre-restored the stage rect before the return click and asserted draw-call increase + a pending rAF — a proxy that a single static redraw satisfies. The same proxy pattern hid two more defects: R34 pinned rain speed to the imperceptible 10-20px/s band (measured old mean 14.6px/s), and the R35 sticky-height model assumed one tab row while the 8 shipped labels wrap to two rows at desktop widths (sticky ~160px > old 140px margin).
- Fixes (generator sources only): graph_v2.js — rain speed 30-54px/s (measured mean 41.0, min 30.0); atmoTick re-kicks in finally so a draw exception cannot kill the loop; ResizeObserver and IntersectionObserver return paths now call kickAtmo() directly. build_prototype.py C24F2-SHOWVIEW-KICK — showView('universe') adds a next-frame kick retry so resume is independent of kick-vs-layout timing; C18-CSS — dead SVG-era .node{touch-action:none} removed (canvas nodes ride stage pan-y + scrollIntent; on-node risk verified not real: zero .node elements ship, mirror buttons are pointer-events:none). cycle20.css — scroll-margins wrap-aware: desktop 176px, <=900px 248px, <=640px 104px (unchanged). prefs_v28.js — wow dismissal mirrored to dedicated key mathnet-wow-dismissed (theme-mirror pattern) so dismissal survives corrupt/older prefs JSON; reset clears it. Wow code path under persistent storage was already correct (harness dismiss→reload PASS pre-fix); run 2's failure is consistent with storage unavailable/ephemeral in that browser context (spec (e)6 runs on defaults there) — hardening covers the corrupt-prefs path; storage-less reload persistence remains impossible by design (zero cookies).
- Gates: harness +4 checks (64 PASS): rain-motion-resumes-after-tab-return (sustained draw growth across two 30-frame windows under kick-before-layout ordering with no observer delivery), rain-fall-speed-perceptible (mean >=24px/s, min >=20px/s via pure rainColumn), wow-dismiss-mirror-key, wow-dismissal-survives-corrupt-prefs. test_prototype R35: wrap-aware sticky recompute per band (tab/status row counts from shipped label text; margin >= sticky + 12px headroom), .node touch-action:none absence assertion. R34 rain-speed band updated to 30-54. Break-proofs: R35-32 resume chain broken, R35-33 speed reverted, R35-34 mirror write removed, R35-35 dismiss writes false, R35-36 desktop margin 140px — results in cycle24-work/breakproofs/break-r35-rain-resume.log.
- Build: v28 1,936,489 bytes, SHA-256 590b4034600b26ddd430beaa7c4f1064276bf52028e65f08b507a21511d24484; rebuild x2 CMP-IDENTICAL; PRE-FLIGHT OK 7/7 (cycle24-work/fixpass3/preflight-rain-resume.txt); perf settle 1041ms / firstPaint 739ms / tab 20ms / detail 175ms / frame 3.77ms (budgets 6000/4000/750/1500/16). Invariants unchanged: model 867f91a80a65…, chain 534, cumulative 5e6f1597714a…, layout hard=0 both. Capture gate unchanged and passing: dark perc30 270 / meanD 17.93 / head40 136; light 1630 / 33.72 / 191. Pack: cycle24-work/fixpass3/rain-resume-fix-pack.md.
- NOT uploaded/deployed/shared; shared Doc untouched. Next (parent): Gemini audit → upload → CI green observed → deploy → full live re-check (rain motion pixel-diff after tab return, fall speed, wow reload, desktop anchor clearance) → theme closure decision. Theme remains UNCLOSED until that re-check passes. Money £0.

### 5.20 Loop 4:57pm — RSI-22/23 gates; ship handed to agent-K-resumed after VM-restart collision (9 Dec 2026)

- RSI audit of agent-K's round: pack claimed full break-proof runs; evidence was split (R35 full log stops at R35-30; 31-36 targeted only; R35-25 rerun only; R34 in flight) and registry showed agent-K ACTIVE 188 min post-close-out. Class: EVIDENCE COMPLETENESS BY NARRATIVE + STALE-ACTIVE REGISTRY (RSI-22). Gate: check_breakproof_completeness.py (expected set from break script; union CAUGHT assertion; self-test 6/6). Live: R35 union PASS 36/36; sabotage full-log-alone FAILs naming R35-24/25/31-36 (fixpass3/rsi22-completeness-gate-20261209-1715.log). R34 HTML mutations completed 18:06 (R34-2,3,6,7,9 + R32-SH + R24-1,2 all CAUGHT, break-r34-parallel.log).
- Ship prep: remote head 6a3be268; M1 tree remote-tree-20261209-1657.json (274 files); M1 empty-manifest FAIL named exactly the 8 ship files + run_all_checks.py; manifest push-manifest-20261209-1732.txt; M2 PASS (fresh snapshot, 0 pending). Ship pack drafted (fixpass3/rain-resume-ship-pack-20261209-1715.md). Live artifact shared=true serving ded48585… (v28-fp3-fb3502db6365).
- VM restart 18:06 SIGTERM'd agent-L's source-mutation runner mid-R34-4 (graph_v2.js left mutated; agent-K-resumed restored byte-exact, blob 7748f61f) and relaunched a stage build (orphan .tmp cmp-identical to 590b4034…). Agent-L stage rebuild 18:18 FAILED perf-only under load (settle 12879ms vs 6000 budget; bytes identical; generator refused, output untouched) — clean perf re-measure owed. Two ACTIVE writers (agent-L + agent-K-resumed 18:33Z) = collision; agent-L STOPPED 18:35Z, handed ship to agent-K-resumed (sole ACTIVE, lock PASS), read-only monitoring. Class: KILLED-MID-RESTORE (RSI-23). Gate: check_source_integrity.py (blob-SHA manifest; IN-FLIGHT exit 3 only with live .mutation-active.json; self-test 5/5; sabotage FAILs closed on in-flight mutation without manifest). Runner rule: persist mutation manifest before mutating.
- State at iteration end: agent-K-resumed running R34 source mutations (4,5,8,10,11) on 590b4034…; then clean perf re-measure → Gemini audit (ship pack + outstanding Universe revamp spec verdict, GO DUE 17:24 still unanswered in Doc at 18:44 export43) → upload → CI observed → deploy → G10 closure → theme closure → Universe revamp build. Theme UNCLOSED. Money £0.
- §5.19 close-out (agent-K-resumed, 9 Dec 7:18pm): sabotage complete — R35 36/36 CAUGHT, R34 14/14 CAUGHT (logs in pack). Clean perf re-measure done: harness 64 PASS, firstPaint 2816ms, settle 3530ms, frame 9.85ms, tab 114ms, detail 298ms — all inside budgets. Build 590b4034600b26ddd430beaa7c4f1064276bf52028e65f08b507a21511d24484 (1,936,489B) on disk, sources byte-restored and verified. Disk fix complete; ship (Gemini audit → upload → CI → deploy → live re-check → theme closure) is the parent's next step. Theme UNCLOSED until live re-check passes.

### 5.21 Gemini 3-blocker fix — rain-resume audit FAIL closed on disk (9 Dec 2026, agent-N)

- Gemini audit verdict (gemini-audit-verdict-20261209.txt, ~8:25pm): FAIL — NOT CLEARED FOR UPLOAD; 3 blockers; zero model/chain/Lean/layout re-run needed. Agent-M handed over to agent-N (writer registry edited in place, RSI-24).
- Blocker 2 (item 7a anchor margins): cycle20.css scroll-margins 204px desktop / 272px <=900px / 116px <=640px; R35 sticky recompute moved to band left-edges 901/641/390px with +10% cross-OS label widths, max(tab_min,44px) phone floor, margin >= sticky + 16px (computed sticky ~182/251/93px). R35-36 sabotage (old 176/248/104) FAILS all three bands; R35-36b (140px) FAILS. The sabotage exposed a latent regex defect — the phone margin was parsed from the desktop rule, leaving the phone band unchecked; regex now anchored in the @media (max-width:640px) block.
- Blocker 3 (RSI-21 proxies + edge cases): graph_v2.js atmoTick sets atmoRaf=null before try, resets consecutive-error counter on clean draw, re-kicks in finally ONLY if atmoShouldRun(...) and errors <3; pageshow wired to kickAtmo (bfcache); draw() trailing kick verified present. R35 capture gate now asserts rendered head-glyph displacement deltaY >=40px over 2000ms from executed paintStep0 frames; R35-33 sabotage FAILS BOTH (deltaY 28px <40 AND pure speed mean=14.6/min=10.0px/s). Harness +6 checks (70 PASS): observer-return kick, pageshow kick, 1-error recovery, 3-error storm cap, older-schema {"theme":"dark"} mirror, resetPrefs clears mirror. prefs_v28.js: raw hasOwnProperty('wowDismissed') before sanitize; mirror write in its own try/catch; reset clears each key separately. .mutation-dirty sentinel (RSI-23 class): break_r34 runners write it before mutating, delete after SHA-verified restore; stage_theme.py + check_push_manifest.py refuse exit 2 while present (simulated-dirty proof PASS both).
- Blocker 1 (parity + slim-pack): clean post-incident rebuild x2 CMP-IDENTICAL proves disk graph_v2.js carries the fixed code (post SHA 1bf526c0...; check_committed_html FRESH). G11 PASS vs live remote HEAD 6a3be268 (verified fresh via list_commits); G12 PASS (fresh snapshot, 0 pending). Slim-pack addendum (diffs both layers + post SHAs + verbatim logs + G11/G12 + END OF PACK) appended to pack Doc 169CrADDacRIZPJbquhP1POxCORUX0gVpxj4OVFSp89c, export-verified (addendum at export line 62, END OF PACK at tail); disk copy fixpass3/slim-pack-addendum-20261209.md.
- Build: d49aae16d79801ea96d0260f79e089dca5103ab39098443315fbddc5abb070b3, 1,938,444B, marker v28-fp3-62cc181958b2; rebuild x2 CMP-IDENTICAL; PRE-FLIGHT OK 7/7 on final tree (one earlier attempt failed perf-only under contention: firstPaint 5192ms/settle 7608ms; clean re-run settle 1406ms/firstPaint 948ms/tab 68ms/detail 607ms/frame 7.27ms); harness 70 PASS; break-proofs R35 37/37 + R34 14/14 CAUGHT (R35 via 3-worker parallel runner after sequential run SIGTERM-killed by service restart at case 4; perf-only-flagged R35-11/12 re-run sequentially and confirmed: weight 2638451>2600000 deterministic, frame 23.6ms>16ms from injected 20ms busy-wait; RSI-22 completeness PASS 37/37 + 11/11 parsed). Invariants unchanged: model 867f91a8..., chain 534, cumulative 5e6f1597714a..., layout hard=0.
- NOT uploaded/deployed/shared; no GO DUE appended. Next (parent): Gemini fast PASS re-check -> upload (8-file manifest push-manifest-blocker-fix.txt) -> CI green observed -> deploy byte-for-byte -> G10 v3 live re-check items 3/5/7a -> theme closure decision. Theme UNCLOSED until live re-check passes. Money £0.

### 5.22 Theme Increment CLOSED — ship + G10 v3 PASS (10 Dec 2026, agent-O)

- Ship chain: Gemini fast PASS re-check CLEARED FOR UPLOAD 9 Dec 23:40Z (shared Doc export46 line 2926); push 8cff9084 23:51Z (all 8 manifest files verified byte-identical at HEAD; RSI-16/17 PASS); CI run #87 green observed by parent in logged-in browser (success, 2m33s, run 48434324400); deploy byte-for-byte 23:59:11Z (artifact v27, deployed index.html cmp-identical to disk build d49aae16...); share published ~00:00Z 10 Dec.
- G10 v3 live re-check PASS (10 Dec 00:01-00:09Z, real browser on the public link): boot clean, counters verbatim 42 ESTABLISHED / 5.0 OF 6 / 76/100; rain motion measured (1,416 changed px, +76px shift/3.36s; repeats +115/+110px); rain RESUMES after Explore->Universe (795/625/540 changed px across three ~3.1s pairs, downward shifts +95/+120/+107px) — the fault found 9 Dec 2:02pm is fixed; fall speed 23-38px/s, clearly perceptible; quick-start dismiss->reload stays dismissed; anchor clearance gap 49px below sticky header; dark+light PASS (rain visible both modes, Banzai cut-out 0 white px both modes); 0 page errors observed. Limitations recorded: build-marker meta unreadable through the share wrapper (byte-identity proof stands: cmp + SHA + artifact v27); raw console not exposed by the browser interface; light-mode motion evidenced by frame pairs after a viewport resize interrupted the numeric read; first two post-scroll captures showed 0 changed px before five clear-motion runs.
- Verdict: THEME INCREMENT CLOSED. Live build SHA-256 d49aae16d79801ea96d0260f79e089dca5103ab39098443315fbddc5abb070b3, 1,938,444B, marker v28-fp3-62cc181958b2, artifact v27, public link https://muse.ai/s/mathnet-mathematical-41fc90cd-txt6xuxfzxyxfuxen/pT3NlKKqIHmKV06PsCJkw8uKVk8EypqHzKNWMYhes8A. Closure recorded in shared Doc (export-verified line 9443), RSI-25, GOAL.md, memory 2026-12-10. Jake's phone confirmation remains his to give; never asked. Money £0.
- Next: Universe Revamp Direction A U1 (v29a navigation shell + §2.8 tokens + performance engine) per revamp-prep/u1-build-brief.md + Gemini Q1-Q12 rulings; guards R36/R37/R40 first with sabotage proofs; byte budget +15,000B, critical-path ceiling 2,150,000B.

### 5.23 Revamp U1 (v29a) built, evidence-complete, Gemini-ready (11 Dec 2026, agent-P)

- Build: model/generated-prototype-v29a.html, 1,949,857B (+11,413 vs v28 ceiling +15,000), SHA-256 4581d3203e99371eebb5f173ab35dad0b9a0d91de52741c9cb411d3dd0dc279b, marker v29a-8305f3e76959. Critical-path 1,533,290B (ceiling 2,150,000B). Model SHA 867f91a8 unchanged; chain 534; cumulative 5e6f1597714a; layout hard=0; counters 42 · 5.0/6 · 76/100 derived.
- Ships: navigation shell (phone 4-item bottom bar + More sheet; desktop rail + ticker; #view=map wired, Full Map button U2 per Q1), §2.8 tokens dark+light, performance engine (6 inert JSON islands, progressive chunked mounting, boot indexes with Python-recomputed parity), footer Build token, zero dead hashes. Rain engine + RSI-21 kicks preserved.
- Sabotage: 81/81 satisfied under current triple (test_prototype.py 1c1f141f…, HTML 4581d320…): R36 7/7, R37 9/9, R34 16/16 (R24-2a/2b CAUGHT, R24-2c HELD), R40 8/8 (IDX-S3), R35 41/41 (R35-10b HELD, R35-12 quiet re-proof). Gates PASS verbatim in pack §4: completeness, signatures, fragment-proxy, duplicate-selector, adoption, doom, queue-health-v2, triple-binding, carried-load, quiet-authority, claim-context, preflight-watchdog, citation (28 logs), perf-attribution (fail-closed 9/9), source integrity 25/25.
- PRE-FLIGHT: 11 terminated runs FAILED perf-only (all load-attributed, LOADMAX 12.84–48.20 on shipped-build runs); rerun11/rerun12 disposed contaminated (watchdog). No quiet-authority run obtainable 11 Dec (cell saturation load1 20–78). Quiet authority = §6 generator-suite medians at LOADMAX 2.36 (tab 81ms/120 spec; Q6 reduction met) + interleaved A/B (tab 153→107, search 6→6, detail 217→162). Freshness gate stands FAIL on the RERUN-UNTIL-GREEN BLOCK by design — Q2 ruling put to Gemini: ship on §6 evidence with quiet PRE-FLIGHT owed before U2 (Muse recommendation), or quiet run first; keep 120ms vs Q6 ratchet (Muse: keep).
- Failure classes 1–21 in pack §8; new gates RSI-33…39 + triple-binding, carried-load, quiet-authority, claim-context, preflight-watchdog, launch-time quiet refusal (live proof exit 2 at load1 78.59).
- Pack: cycle24-work/revamp-prep/u1-evidence-pack.md; Doc 1h5HUg_ehHAicWzgnK9SmODEDQZUBT1ZyXt23tE3DGsI (export-verified). GO DUE text pack §9 — parent appends + drives Gemini audit. Push manifest cycle24-work/revamp-prep/u1-push-manifest.json (114 files); G11/G12 self-tests green, live parity at ship. £0. Not uploaded/deployed — Gemini audit gates ship.

### 5.24 Revamp U1 fast-fix pass — Slim-Pack Addendum + Fix U1-2 (11 Dec 2026, agent-R)

- Gemini U1 audit (shared Doc export49 lines 2926–3069): GO-WITH-FIXES, NOT YET CLEARED FOR UPLOAD until one fast Slim-Pack Addendum lands. Q2(a): ship on §6 quiet-window authority (LOADMAX 2.36) + interleaved A/B provided logs pasted verbatim, U1-2a timing honesty confirmed, CI green observed before deploy, and local quiet-authority PRE-FLIGHT on the shipped build remains a HARD BLOCKING precondition before U2 ships. Q2(b): keep 120ms tabSwitchMaxMs hard spec, no ratchet. Q3: U2 video contract amended to Option A (data-videos: [] until hosting authorised + jake_approved===true + verbatim transcripts located; V5/V1/V2 included when eligible).
- Fix U1-2(a) FAILED as shipped → patched: tabSwitchMaxMs was click + pumpFrames(2) (partial-mount proxy). Harness now emits tabSwitchFirstChunkMs (:= tabSwitchMaxMs, spec 120ms kept) + tabSwitchFullMountMs (full streamed mount to MOUNTED==="ok" with MOUNT_EXPECT assert; spec ≤350ms); R40 spec dict updated; harness check tab-full-mount added.
- Fix U1-2(b) PARTIAL → patched: MOUNTING state machine held (no double-append, no orphan rAF, single MOUNT_EXPECT assert), but mid-stream filter/search interactions were dropped (listeners attach at finishMount). model/u1_shell.js: capture-phase change/input/click flush listeners call completeMount(name) synchronously; finishMount removes them before wiring. Harness proof midstream-reentry-flush; sabotage R40-6 (flush removed) + R40-7 (400ms/round stream delay) CAUGHT.
- Fix U1-2(c) PASSED as shipped: ticker Hide leaves native "Show telemetry" button (aria-expanded=false, ≥44px coarse-pointer); harness check ticker-restore-affordance added as standing proof.
- Rebuild (forced by (a)/(b)): stage run 3 ALL CHECKS PASS 11 Dec 10:16Z (stage-u1-fastfix3-20261211.log; R35 LOADMAX 4.07 settle 602/firstPaint 154/tab 94/detail 271/frame 6.7; R40 medians parse 20, eval 99, firstPaint 190, settle 552, tabSwitchMaxMs 102, tabSwitchFirstChunkMs 102, tabSwitchFullMountMs 102, search 8, detail 281, frame 5.07 at LOADMAX 5.42). New build: 1,950,735B (+12,291 vs v28; headroom 2,709; fast-fix delta +878), SHA-256 20cdaa829c0fe5a58173db4a66e67a9ed38b14afc6e50f18114eb5982e5bc538, marker v29a-0d7dc05b031f; rebuild ×2 cmp-identical; critical-path 1,534,168B. Model SHA 867f91a8… unchanged; chain 534; hard=0.
- Sabotage: 83/83 under new triple (test_prototype 545e0d08…, HTML 20cdaa82…): R36 7/7, R37 9/9, R34 16/16, R40 10/10 (incl. R40-6/7), R35 41/41 (queue-fastfix-20261211.log; two VM-restart resumes carried verdicts under identical triple). Gates: 22/22 exit=0 (gates-fastfix-20261211.log): completeness ×5, signatures, fragment-proxy, duplicate-selector, adoption, doom, queue-health-v2, triple-binding (EXPECTED r40 updated 8→10 for R40-6/7, self-test 6/6), carried-load, quiet-authority, claim-context, preflight-watchdog, citation (19 cited logs), perf-attribution (pinned invocation + fast-fix quiet logs), source-integrity re-pinned 25/25, freshness PASS (RERUN-UNTIL-GREEN BLOCK cleared mechanically by the quiet PRE-FLIGHT), dispatch PASS, pack-completeness PASS (77 cited files; addendum §6 SHA-bindings). Quiet-authority PRE-FLIGHT landed: preflight-u1-fastfix-20261211.log PRE-FLIGHT OK 7/7, LOADMAX 2.63/2.64 < cores=4, R40 medians tabSwitchFirstChunkMs 71 / tabSwitchFullMountMs 106 — Q2a precondition satisfied on final bytes (deploy byte-for-byte).
- RSI-42 watchdog adopted into run_all_checks.py; RSI-44 entry-point adoption (stage_theme.py self-arms; dispatch gate PASS); Gemini gates G20a/b/c adopted (ledger).
- Slim-Pack Addendum appended to pack Doc 1h5HUg_ehHAicWzgnK9SmODEDQZUBT1ZyXt23tE3DGsI (export-verified: addendum heading line 212, completeness PASS line 2706, END OF PACK line 2709; pack-doc-export-fastfix.txt): changed-file SHA table + 114-path manifest; focused diffs (mountView/flush, harness timing, ticker/router/search keys, R36/R37/R40/R40-IDX, watchdog); verbatim build-chunk3/ab-perf/rerun10 logs; G11 RSI-16 PASS vs live HEAD 8cff9084… (remote tree 1,016 files); G12 RSI-17 PASS (fresh snapshot 2026-12-11T10:43:05Z); SHA-256 bindings §6; --- END OF PACK --- tail.
- Next (parent): append fast GO DUE (pack §9) to shared Doc → Gemini fast re-check → upload → CI green observed → deploy byte-for-byte → 12-item live check → close U1 → U2. £0. Not uploaded/deployed yet.

### 5.25 U1 CI #98 failure + template-path fix (11 Dec 2026, agent-T)

- Ship state at entry: Gemini fast re-check CLEARED FOR UPLOAD; upload complete, HEAD 8081e3db (118 paths incl. Fix U1-3). CI run #98 FAILED at "Committed HTML freshness": model/build_prototype.py line 160 open(TEMPLATE) FileNotFoundError '/home/runner/work/your_files/...' — the generator's TEMPLATE resolves via the operator-VM your_files export path, absent on a clean runner. Earlier CI steps passed (Model suite, Pipeline unit suite, Generated-HTML suite).
- Failure class: CI-ENVIRONMENT PATH ASSUMPTION — recurrence of RSI-46's VM-ONLY CI INPUT in a second file. RSI-46 fixed token_inventory.py's template resolution but the class sweep did not cover build_prototype.py's own TEMPLATE, so the class repeated. A class fix that patches one instance without a mechanical sweep is not closed.
- Fix (build bytes untouched): .github/workflows/mathnet-ci.yml gains a "Materialise base template" step running cycle24-work/materialize_ci_template.py, which copies the repo-local template (cycle24-work/base-template/, SHA-256 27bc06eb... pinned in-script, fail-loud on divergence) to the legacy path before the freshness rebuild — CI rebuilds from exactly the template bytes committed in the repo. Repo-local TEMPLATE resolution inside build_prototype.py deferred to the U2 build: the RSI-14 marker hashes the generator source, so editing it now would move the marker (v29a-0d7dc05b031f) and change the Gemini-cleared HTML bytes (20cdaa82...). Verified: skip-suite rebuild x2 cmp-identical to committed HTML after restoring build_prototype.py byte-exact.
- New gate: cycle24-work/check_cleanroom_rebuild.py — simulates the runner layout (repo-only copy under work/mathnet/mathnet, template materialised as the workflow does), runs check_committed_html.py in the clean room; PASS requires RESULT: FRESH with rebuild SHA == committed SHA 20cdaa82.... Self-test: clean=PASS, sabotage (TEMPLATE pointed at nonexistent path)=FAIL — non-vacuous. The gate mechanically sweeps every VM-only input the freshness rebuild touches (it caught lean-test/Test.lean + VerifyClassics.lean reads during its own bring-up).
- Evidence: gate battery re-run 22/22 exit=0 + cleanroom self-test PASS + pack-completeness PASS 80 cited (addendum §7 CI-fix note with updated SHA bindings; cycle24-work/revamp-prep/gates-cifix-20261211.log). Source-integrity 25/25 (build_prototype.py unchanged), citation PASS 19, triple-binding PASS (HTML/test triple unchanged). RSI-47 recorded.
- Next (parent): push CI-fix files (workflow + 2 scripts + records) -> observe CI green on the new HEAD -> deploy byte-for-byte -> 12-item live check -> close U1. £0. Live still serves v28.

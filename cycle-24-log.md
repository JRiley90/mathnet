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

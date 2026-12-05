# MATHNET — Ranked Improvement Backlog (permanent)

Created Cycle 1, 5 Dec 2026. Ranked by mathematical value, reliability,
usefulness and implementation cost, per the Autonomous Evolution Directive
§10. Verification infrastructure outranks superficial expansion and
collection growth (Gemini Brief 002 challenge — pipeline/tests before a
5th theorem).

Frozen spec: `02-technical-specification.md` — none of these items amends
it. Proven, checkable world proofs only; every proof credited by name or
'unknown' plainly; five evidence dimensions never conflated; discovery
order ≠ dependency order; alternative proofs preserved. NQE 8.7 stays
QUARANTINED (pulled by Jake 5 Dec ~5:10pm, SymPy-only, awaiting human
review) — 0 NQE mentions in the collection.

Baseline at backlog creation: build v7 live, 74,724 bytes,
SHA-256 `69b97e71a51bb2ad64db25753668a2843848e8cd54afa282919a250abc8c0a10`;
model v1 valid (`test_model.py` ALL TESTS PASS, T1–T8); private repo
`JRiley90/mathnet` head `3df75fc3` (v7 confirmation, 5 Dec 2026 7:12pm);
VerifyClassics.lean SHA-256
`ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf`,
axioms [propext, Classical.choice, Quot.sound] only, no sorryAx.

Status values: `todo` / `in_progress` / `done` / `blocked` / `deferred` /
`rejected`.

---

## MN-BL-01 — Automated Lean verification pipeline (Gemini Brief 002, Step 2)
- **Status:** done (Cycle 1, 5 Dec 2026 ~8:14pm UTC — see `cycle-01-log.md`)
- **Outcome:** `lean-test/verify_pipeline.py` built; run 2 PASS, 11/11
  checks (VerifyClassics exit 0, 8.2s; all five axioms exactly
  [propext, Classical.choice, Quot.sound]; Test.lean exit 0). Run 1
  FAIL kept on record (axiom parser bug, fixed). Run records in
  `lean-test/runs/`.
- **Problem:** Dimension 3 ("Formally Verified") rests on hand-run Lean
  commands recorded in prose (`03-lean-test.md` §6). Nothing re-runs the
  check automatically, so a stale or overstated claim can sit unnoticed
  (audit §18.2/§18.3 already caught exactly this: stale callout, verdict
  overstating a cached-.olean run).
- **Proposed improvement:** a script (`lean-test/verify_pipeline.py`)
  that re-runs `lake env lean Leantest/VerifyClassics.lean` + the core
  `lean Test.lean` smoke test, checks the file SHA against the model,
  checks for `sorry`, parses the five `#print axioms` lines (must be
  exactly [propext, Classical.choice, Quot.sound]), and writes a
  timestamped run record JSON to `lean-test/runs/`. Exit 0 only on full
  pass. Boundary stated verbatim in every record: type-checked locally
  against Mathlib v4.36.0 pre-built .olean cache; upstream proofs not
  recompiled from source.
- **Expected benefit:** "Formally Verified" becomes re-checkable by one
  command; regressions (file drift, axiom change, Lean failure) fail
  loudly instead of silently.
- **Evidence:** audit §§17.5, 18.1–18.3; model `environment.verify_file_sha256`.
- **Effort:** low–medium (one script + one run). **Risk:** low — read-only
  except its own run log; no model/prototype change. **Dependencies:**
  Lean toolchain at `~/.elan/bin` (not on PATH by default), pre-built
  `.lake` cache present.
- **Test procedure:** run the script; require exit 0, all checks PASS,
  run-record JSON written with matching SHAs and axiom lists; re-run
  `test_model.py` (still ALL PASS).

## MN-BL-02 — Automated rendered-page test suite (Gemini Brief 002, Step 3a)
- **Status:** todo
- **Problem:** No automated test suite exists for the rendered page
  (audit §20.6/§22.4). Model data is tested (`test_model.py` T1–T8);
  the HTML that users actually see is checked only by generator
  assertions and live click-throughs. A generator regression (e.g. the
  §20.3 lowercase-`field` filter bug, caught by hand) could ship.
- **Proposed improvement:** a Node/Python suite run against
  `generated-prototype-v*.html` asserting: exactly 4 theorems with
  MN- IDs, 0 "NQE"/"Theorem 8.7"/"Jensen" strings, 8 edges resolve,
  evidence tables have 5 rows per proof, back-nav + scroll-restore code
  present, wrapping CSS present (`.term pre`, `td.note`), footer model
  counts match the model. Wire it into the generator run.
- **Expected benefit:** catches data→page regressions before any
  artifact rebuild, without a browser.
- **Evidence:** §20.3 defects caught by hand; §21/§22 defects found
  only by live click-through. **Effort:** medium. **Risk:** low.
  **Dependencies:** MN-BL-01 (same "test before ship" discipline).
- **Test procedure:** suite exits 0 on v7; deliberately break one
  assertion (e.g. delete an MN id) and confirm it exits non-zero.

## MN-BL-03 — Exact 390px live verification of build v7
- **Status:** blocked — needs parent browser task (subagent cannot run a
  live browser; browser could not resize to 390px before, only 886px
  screenshots)
- **Problem:** The v7 fix (Lean `<pre>` wrapping) and the v6 fixes
  (scroll restoration Q3/Q2, evidence-cell wrap Q5) are verified in code
  and generated output only. No live 390px detail-page screenshot
  exists; audit §22.2 says a browser task must re-run the acceptance
  steps live on v7.
- **Proposed improvement:** parent browser task on the live v7 artifact:
  Lean Verification Centre at 390px (Test.lean block fully readable,
  `theorem three_dvd_twelve : 3 ∣ 12 := by decide` in full), Journey
  Level 3 → detail → Back lands at Level 3, Graph Back, Pythagoras
  detail at 390px. Screenshot at each step.
- **Expected benefit:** closes the last unverified claim about the
  shipped build; without it, "390px" must never be claimed.
- **Evidence:** audit §§19.2, 21.1, 22.1–22.2. **Effort:** low (one
  browser run). **Risk:** low. **Dependencies:** live v7 artifact link.
- **Test procedure:** the browser handoff itself is the evidence —
  screenshots + verbatim Q1–Q6 results.

## MN-BL-04 — Strengthen the sum theorem's second source (thin, 2 parties)
- **Status:** todo
- **Problem:** MN-THM-000003 (sum 1..n) passes the Two-Source Rule with
  only 2 independent parties — Mathlib (MN-SRC-000008, a repo link, not
  a publication) + UT Austin course text (MN-SRC-000009). It is the
  thinnest PROVED label in the collection (primes 5, √2 4, Pythagoras 3).
- **Proposed improvement:** find and cite a second established,
  independent source for the sum result (e.g. a recognised textbook /
  Euclid-adjacent source), verify its URL live, add it as a source
  record and to the theorem's `status_sources`, re-run `test_model.py`.
- **Expected benefit:** the weakest PROVED label becomes robust; a
  single source going dead no longer drops the theorem below the bar.
- **Evidence:** `test_model.py` T3 output (sum: 2 parties); model README
  "Known gaps". **Effort:** low–medium (research + verification).
  **Risk:** low — additive, sourced only; no invented citations.
  **Dependencies:** web research; no spec change.
- **Test procedure:** `test_model.py` T3 shows sum ≥3 parties; new
  source URL resolves live to the cited text.

## MN-BL-05 — Independently re-verify Gemini-sourced history claims
- **Status:** todo
- **Problem:** The √2 credit (Aristotle, Prior Analytics I.23, c. 350 BCE;
  proof as a later interpolation in Elements Book X, Appendix 27) and
  the Pythagoras I.47+I.48 credit are Gemini-sourced and were NOT
  independently re-verified against a primary source (audit §18.6,
  model README). A wrong historical claim is a credibility risk.
- **Proposed improvement:** check each claim against a primary /
  recognised edition (Heath/Joyce Elements, Loeb Aristotle) and record
  the verification (or correct the record) in the model + audit.
- **Expected benefit:** removes the largest known unverified factual
  claim in the collection. **Effort:** medium. **Risk:** low.
  **Dependencies:** access to the cited editions (public web).
- **Test procedure:** cited passage found verbatim in the named edition;
  audit note updated with the check.

## MN-BL-06 — Per-source Mathlib doc URLs / DOI coverage
- **Status:** todo
- **Problem:** Mathlib is cited by file path + pinned rev + line
  (verified locally by grep), but public per-file mathlib4_docs URLs
  were not returned by search — open gap (model README). Generated v7
  contains 0 "doi" strings and 0 mathlib4_docs links; 12 sources, some
  with bare repo links.
- **Proposed improvement:** resolve and verify stable per-file
  documentation URLs for the six Mathlib declarations used, and add
  DOIs where a cited source actually has one; record any that cannot
  be resolved as an explicit gap, never invent one.
- **Expected benefit:** every Dimension-3 claim becomes click-checkable
  by a reader, not just grep-checkable on Jake's machine.
  **Effort:** low–medium. **Risk:** low. **Dependencies:** web search.
- **Test procedure:** each added URL returns the cited declaration/page
  live; `test_model.py` still passes.

## MN-BL-07 — Model the unmodelled dependencies (or flag them properly)
- **Status:** todo
- **Problem:** Two dependencies are flagged in the model but are NOT
  records: unique factorisation (used by MN-PRF-000006, √2) and Book VI
  similarity theory (used by MN-PRF-000012, Pythagoras). The ancestry
  timelines therefore have known holes. Concept nodes are also not spec
  §3.1 entities (frozen spec has no concept type).
- **Proposed improvement:** either add them as proper theorem records
  (only if they independently meet the admission bar, with sources) or
  make the gap explicit on the affected proof pages ("depends on unique
  factorisation — not yet a record in this collection"). Do NOT invent
  records or change the frozen spec to add a concept type.
- **Expected benefit:** ancestry timelines stop silently omitting known
  dependencies. **Effort:** medium. **Risk:** medium — adding records
  touches the model + generator + prototype; the flag-only variant is
  low risk and may be the right first step.
  **Dependencies:** MN-BL-04/05 (source discipline first).
- **Test procedure:** `test_model.py` passes; affected proof pages show
  the dependency or the explicit gap note — never neither.

## MN-BL-08 — Accessibility audit (Gemini Brief 002, Step 3b)
- **Status:** todo
- **Problem:** No accessibility check has been run. Generated v7 has 21
  `aria-` attributes and 0 `alt=` attributes (no images, so alt is
  N/A — but keyboard navigation, focus order, contrast and screen-reader
  labels for the SVG graph have never been checked).
- **Proposed improvement:** audit keyboard-only navigation (Explore →
  detail → Back), focus visibility, colour contrast of the
  black/charcoal theme, and SVG graph labelling; fix what fails, record
  what cannot be fixed at £0.
- **Expected benefit:** MATHNET usable by more readers; a "best app"
  claim cannot survive an inaccessible graph. **Effort:** medium.
  **Risk:** low. **Dependencies:** MN-BL-03 (browser run — combine
  with the 390px check where possible).
- **Test procedure:** keyboard-only pass through all views with no
  trapped focus; contrast ratios recorded; fixes re-tested.

## MN-BL-09 — Add a 5th theorem to the collection
- **Status:** deferred — Gemini Brief 002 challenge: pipeline/tests
  first (MN-BL-01/02), then growth
- **Problem:** 4 theorems is small next to ProofWiki's thousands; but
  small-and-fully-traceable is the stated advantage, and every new
  record must independently meet the admission bar (established
  literature + human review, two-source rule, Lean check where claimed).
- **Proposed improvement:** when MN-BL-01/02 are done, admit ONE new
  classical theorem (candidate: Fundamental Theorem of Arithmetic, or
  Euclid's proof of the infinitude of primes in a second form — to be
  chosen on evidence, not assumed) through the full admission process.
- **Expected benefit:** proves the ingestion pipeline works for a new
  record, not just the seed four. **Effort:** high. **Risk:** medium —
  the credibility trap (wrong statement, misattribution, overstated
  Lean claim) is highest here. **Dependencies:** MN-BL-01, MN-BL-02,
  human review.
- **Test procedure:** `test_model.py` passes with 5 theorems;
  two-source rule holds for the new label; Lean run recorded if claimed.

## MN-BL-10 — Levels 4–6 learning pathways
- **Status:** blocked — no admitted Level 4–6 material exists yet
- **Problem:** Pathways exist only for Levels 1–3 (MN-PTH-000001–
  000003). Levels 4–6 are in the frozen spec (§7) but have no content,
  and no pathway may point at unadmitted material.
- **Proposed improvement:** build Levels 4–6 only after collection
  growth (MN-BL-09) supplies admitted advanced material; until then,
  the prototype must not imply they exist.
- **Expected benefit:** completes the learning system as specified.
  **Effort:** high. **Risk:** low (blocked, not attempted).
  **Dependencies:** MN-BL-09.
- **Test procedure:** each pathway step is an admitted theorem; every
  prerequisite appears earlier in the pathway (spec §7 rule, tested).

---

## Rejected / not in the top 10

- **From-source recompile of Mathlib (independent Lean re-run):**
  rejected as impractical at £0 on this VM — a full `lake build`
  was killed at 18,270/27,379 jobs compiling C objects (audit §17.5);
  the VM is CPU-throttled. The bounded claim (pre-built .olean cache,
  exit 0, standard axioms) is the honest one and is now re-checked by
  MN-BL-01. Revisit only if a stronger machine is available.
- **Independent Lean re-run of Test.lean by an independent party:**
  previously blocked by the `.git` hooks execution-risk check in
  `lean-test/leantest/` (audit §§6.7, 19.5). Re-checked Cycle 1:
  `.git/hooks/` contains ONLY `*.sample` files — no active hooks exist
  — so the blocker no longer applies to running Lean itself, and
  MN-BL-01 re-runs Test.lean as part of its pipeline. A re-run by a
  genuinely independent *party* (not just a re-run on this machine)
  is still outstanding and is a Gemini-challenge item, not a Cycle 1
  build item.
- **Content-aware mathematical search** (search by symbol / MN-ID /
  formula): useful, but text search already exists and the collection
  is 4 theorems — premature at this size. Revisit after MN-BL-09.
- **Contribution / review process for new proofs:** needed before any
  public launch, premature while the repo is private and Jake is the
  only editor. Revisit with any public-launch decision (Jake's approval
  required).

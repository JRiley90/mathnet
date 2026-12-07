# MATHNET — Ranked Improvement Backlog (permanent)

Created Cycle 1, 5 Dec 2026. Ranked by mathematical value, reliability,
usefulness and implementation cost, per Directive v2.0 (authorised by
Jake 5 Dec 2026 ~9:11pm; supersedes the v1 Autonomous Evolution
Directive). Verification infrastructure outranks superficial expansion
and collection growth (Gemini Brief 002 challenge — pipeline/tests
before a 5th theorem).

Cycle 2 (5 Dec 2026): MN-BL-01 hardened (pipeline v2 + 23 unit tests —
the backlog's earlier "22" was a count error; `grep -c "def test_"`
= 23, counted on disk); MN-BL-11 added (independent-party
re-run, blocked — moved out of Rejected, Cycle 2 correction);
MN-BL-12 added (parser unit tests, done in Cycle 2); MN-BL-09
candidate list corrected (see below).

Cycle 4 (5 Dec 2026, first cycle under Directive v2.0): MN-BL-04 and
MN-BL-05 done (sources verified live, see below); pipeline v3 +
generated-HTML suite hardened per Gemini's Cycle 3 challenge;
MN-BL-13 added (CI / pre-commit wiring, future).

Cycle 6 (5 Dec 2026, Directive v2.0): Gemini Cycle 5 challenge
implemented — test-suite blind spots closed (T9–T13, MN-BL-15,
done); pipeline v4 (ERROR/FAIL hardening, atomic latest.json,
subset-only Test.lean gate, 55 unit tests); R9 error-state policy
with banner + fail-loud generator, prototype v9; MN-BL-05 re-marked
done (partial) with Appendix 27 split out as MN-BL-14 (blocked —
Heath Vol. 3 NOT ACCESSIBLE); check_committed_html.py added as the
MN-BL-13 precursor (CI itself still todo). Cycle 4's self-reports
were NOT certified by Gemini (files not in evidence in its chat) —
Cycle 6 ships a pasteable evidence pack (cycle-06-evidence-pack.md)
so Cycle 7 can certify from the actual files.

Cycle 14 (6 Dec 2026): Euclid's Lemma admitted as theorem #6
(MN-THM-000006, Wave 1 second, per Jake's Growth Directive) via the
full Admission Checklist; T13f prerequisites/dependents symmetry
check added to test_model.py (Gemini Cycle 14 verdict (b)); FTA data
fixes (VRF-000007 duration 13.3 → 18.1, THM-000005 dependents [] →
[MN-THM-000002]); R8 POS regex fixed for hyphenated legacy ids
(`\w+` → `[\w-]+`); CI runs #9 and #12 observed GREEN, so MN-BL-13
is now done (workflow v14 refs pending the parent web-UI push).

Frozen spec: `02-technical-specification.md` — amended only as
recorded in its §0 scope-change log (Cycle 3: §§3.6/4.5 MN-VRF reserve
policy, Jake authorised ~8:43pm; Cycle 4: §§3.2.5/3.6/4.5 failure-vs-
infrastructure-error split, under the Directive as a correction to a
just-made amendment). No other spec rule is amended by any backlog
item. Proven, checkable world proofs only; every proof credited by
name or 'unknown' plainly; five evidence dimensions never conflated;
discovery order ≠ dependency order; alternative proofs preserved.
NQE 8.7 stays QUARANTINED (pulled by Jake 5 Dec ~5:10pm, SymPy-only,
awaiting human review) — 0 mentions in prototype HTML and
theorem/proof records; 1 exclusion notice in model.scope_note (which
names NQE 8.7 only to say it is EXCLUDED).

Baseline at backlog creation: build v7 live, 74,724 bytes,
SHA-256 `69b97e71a51bb2ad64db25753668a2843848e8cd54afa282919a250abc8c0a10`;
model v1 valid (`test_model.py` ALL TESTS PASS, T1–T8); private repo
`JRiley90/mathnet` head `3df75fc3` (v7 confirmation, 5 Dec 2026 7:12pm);
VerifyClassics.lean SHA-256
`ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf`,
axioms [propext, Classical.choice, Quot.sound] only, no sorryAx.

Status values: `todo` / `in_progress` / `done` / `blocked` / `deferred` /
`rejected`. (These are backlog-item statuses, distinct from Directive
v2.0's mathematical acceptance statuses — UNREVIEWED / SOURCE
IDENTIFIED / FORMALISATION IN PROGRESS / VERIFICATION FAILED /
VERIFICATION BLOCKED / VERIFIED / INDEPENDENTLY REPRODUCED /
SUPERSEDED / WITHDRAWN — which describe collection records, and from
its evidence labels — VERIFIED / EXACTLY VERIFIED / DERIVED /
REPORTED / PROPOSED / BLOCKED / NOT ACCESSIBLE / FAILED — which
describe how strongly each claim in a cycle log is evidenced. Cycle
logs use the v2.0 labels; nothing in this backlog certifies itself.)

---

## MN-BL-01 — Automated Lean verification pipeline (Gemini Brief 002, Step 2)
- **Status:** done (Cycle 1, 5 Dec 2026 ~8:14pm UTC — see `cycle-01-log.md`)
- **Outcome:** `lean-test/verify_pipeline.py` built; run 2 PASS, 11/11
  checks (VerifyClassics exit 0, 8.2s; all five axioms exactly
  [propext, Classical.choice, Quot.sound]; Test.lean exit 0). Run 1
  FAIL kept on record (axiom parser bug, fixed). Run records in
  `lean-test/runs/`.
- **Cycle 2 update (5 Dec 2026):** pipeline hardened to v2 per
  Gemini's Cycle 1 challenge — pure `parse_axioms()` (duplicates,
  zero-axiom form, order-independent allowed-set check, forbidden
  axioms), `strip_comments()` handling nested block comments and
  strings, toolchain/Mathlib/Test.lean SHAs pinned against the model,
  boundary derived from the model, Test.lean axiom probe, FAIL
  records on startup errors, microsecond run filenames,
  `lean-test/runs/latest.json` pointer. 23 unit tests in
  `lean-test/test_verify_pipeline.py`, all passing (the "22" in the
  first Cycle 2 note was a count error). MN-VRF policy
  resolved: routine re-runs log standalone records + latest.json;
  MN-VRF minting reserved for material events (see cycle-02-log §6 —
  RESOLVED Cycle 3, 5 Dec 2026 ~8:45pm: spec §§3.6/4.5 amended in
  place, §0 scope-change entry added, Jake authorised via "do what
  you suggest best").
- **Cycle 6 update (5 Dec 2026, Directive v2.0):**
  pipeline v4 per Gemini's Cycle 5 challenge — negative return
  codes and 137/143 are infrastructure ERROR, not FAIL; missing
  `.olean` cache detected upfront (ERROR, Lean runs skipped);
  FAIL keeps precedence over ERROR for sorry/sorryAx and SHA
  mismatch (unit-tested); axiom parsing skipped, not failed, when
  a Lean run does not complete; latest.json written atomically
  (tmp + os.replace); consecutive ERRORs counted, >=3 consecutive
  timeouts on the same pinned SHA escalates as a logged BLOCKER;
  mint_decision computed in code (only a genuine FAIL on a
  currently-verified proof requires a mint — the pipeline still
  never mints and never edits the model; the operator mint remains
  an open control gap, recorded in cycle-06-log.md); Test.lean
  axiom gate is subset-only (exact-match check REMOVED). 55 unit
  tests, all passing (29 in Cycle 4 + 26 new Cycle 6, incl. real-
  subprocess timeout / missing-binary / SIGKILL tests and the
  atomic-write + no-model-touch invariant test). Full pipeline
  re-run PASS, 20 checks, run-20261205T214403561977Z.json.
- **Cycle 4 update (5 Dec 2026, first cycle under Directive v2.0):**
  pipeline v3 per Gemini's Cycle 3 challenge — failure vs
  infrastructure error split (genuine failure: result FAIL, mints
  MN-VRF on status transition; transient infra error: result ERROR,
  no status change, no mint; pure `classify_result()` with 6 unit
  tests); Test.lean axiom comment corrected ([propext] on
  three_dvd_twelve comes from Nat's Decidable instance for (∣),
  NOT of_decide_eq_true — probe-verified; per-declaration reasons
  recorded; subset gate added alongside the exact-match check);
  model environment pins both Lean files by repo-relative path
  (verify_file + test_file) and the pipeline verifies both paths
  resolve. 29 unit tests, all passing.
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

## MN-BL-02 — Automated generated-HTML code/data test suite (Gemini Brief 002, Step 3a)
- **Status:** done (Cycle 3, 5 Dec 2026 — see `cycle-03-log.md`)
- **Outcome:** `model/test_prototype.py` built (stdlib only); 13
  checks (R0–R8b) ALL PASS on v7; deliberate-break tests confirm
  it fails cleanly — MN id deleted in a temp copy fails R1 + R4,
  wrapping rule removed fails R6, both exit 1 (a first-version
  `KeyError` crash in R4 on an unknown mnId was caught by the
  break test and fixed). Wired into `build_prototype.py` (step
  13): the generator runs the suite on its output and exits
  non-zero on failure; a full generator re-run produced a
  byte-identical v7 (SHA-256 `69b97e71…c8c0a10`), so no v8.
- **Cycle 6 update (5 Dec 2026, Directive v2.0):**
  R9 hardened per Gemini's Cycle 5 challenge — footer latest-run
  line must match latest.json EXACTLY (result + run file +
  run_finished_utc + verify_file_sha256 prefix); banner presence
  must match the result (present iff FAIL/ERROR); missing /
  malformed / SHA-mismatched latest.json FAILS R9, and the
  generator FAILS LOUDLY and ships nothing in that case (exit 1,
  proven by break test). ERROR-latest break test proven: banner
  rendered, footer count qualified, R9 PASS. Prototype v9
  (75,126 bytes, SHA-256 d47f6ad570fa3d1971903be82e7f0e3ea76c26e6ebf7226353fcf6c882d82bfd),
  R0–R9 ALL PASS. Standalone committed-HTML freshness check
  added (`model/check_committed_html.py`, pre-commit/CI-ready;
  CI itself is still MN-BL-13, not claimed done). Live artifact
  is still v7 — v7 has no latest-run line and is pre-latest-
  run-line; v8/v9 are generated on disk only, NOT deployed.
- **Cycle 4 update (5 Dec 2026, first cycle under Directive v2.0):**
  relabelled accurately — this is a generated-HTML **code/data**
  suite, NOT a rendered-page suite (it cannot see 390px layout or
  browser rendering; that is MN-BL-03, blocked). R8 fixed to
  actually parse POS and LEVELS visit arrays (the old substring
  check was a false-pass); R3 no longer hardcodes 8 edges (count
  derived from the model) and is guarded against short edges;
  R2 case-insensitive; R5/R6/R6b relabelled as code-presence
  checks; JSONDecodeError / missing-mnId / StopIteration crash
  paths now fail with a named check, never a traceback; step-13
  wiring writes to a temp file and only ships on PASS; new R9
  checks the footer surfaces the latest Lean re-run from
  `lean-test/runs/latest.json` (result + run file).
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
- **Status:** done (6 Dec 2026 ~09:01am — artifact inspection
  798b2f6b on live v16, superseding the v7 scope)
- **Outcome:** at exactly 390px: NO horizontal scrolling, NO cut-off
  content (measured scroll_width 390 = viewport 390, 0px overflow,
  no clipped elements, no unreachable controls; header/pills/tabs
  wrap cleanly; no console errors at either viewport). Graph at
  390px is usable-with-zoom, not readable at a glance (900×520
  viewBox renders ~0.39×: node titles ~5px, edge labels ~4px;
  zoom/pan/tap-select work). Evidence limits: no scrolled 390px
  graph capture, no live touch test, no iOS Safari. The mobile
  graph usability improvements are carried by MN-BL-17.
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
- **Cycle 2 note:** Gemini suggested combining this live check with
  the MN-BL-02 rendered-page suite in one pass where possible
  (correct pair: MN-BL-02 + MN-BL-03 — not MN-BL-03 + MN-BL-06,
  which was an item-number error in Gemini's reply).

## MN-BL-04 — Strengthen the sum theorem's second source (thin, 2 parties)
- **Status:** done (Cycle 4, 5 Dec 2026 — see `cycle-04-log.md`)
- **Outcome:** MN-THM-000003 (sum 1..n) now has **4 parties** —
  UT Austin course text (MN-SRC-000009) + Mathlib (MN-SRC-000008)
  + Oscar Levin, Discrete Mathematics: An Open Introduction, 4th
  edition, §4.3 (MN-SRC-000013, **VERIFIED** — fetched live,
  reverse-and-add proof of T_n = n(n+1)/2 verified verbatim) +
  Strang & Herman, Calculus Volume 1 (OpenStax, 2016), §5.1
  (MN-SRC-000014, **VERIFIED** — fetched live, sum formula stated
  verbatim as a rule; statement only, not a proof). `test_model.py`
  T3 passes with sum at 4 parties; theorem revision_history v2.
  Evidence labels per Directive v2.0: Levin + OpenStax = VERIFIED;
  author/edition attributions = REPORTED (as cited in the Cycle 4
  brief, not shown on the fetched page excerpts).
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
- **Blocks MN-BL-09:** the 5th theorem must not be admitted while
  the collection's weakest PROVED label is still thin (Cycle 2).

## MN-BL-05 — Independently re-verify Gemini-sourced history claims
- **Status:** done (partial) — RE-MARKED Cycle 6, 5 Dec 2026 (see `cycle-06-log.md`). It was marked "done" in Cycle 4 while Appendix 27 remained secondary-source-only (Heath Vol. 3 NOT ACCESSIBLE). That was an overstatement: the I.47/I.48 and Aristotle I.23 parts are done and verified; the Appendix 27 part is NOT done and is now its own tracked item, MN-BL-14, with its blocker stated. MN-BL-05 returns to fully done only when MN-BL-14 is verified.
- **Cycle 4 status (superseded by the Cycle 6 re-mark above):** done (Cycle 4, 5 Dec 2026 — see `cycle-04-log.md`)
- **Outcome:** all three history claims re-verified live against
  recognised editions. Joyce I.47 + I.48 (MN-SRC-000002/000003)
  moved to the canonical aleph0.clarku.edu URLs and verified
  verbatim (**VERIFIED**); the Proclus nuance ("often called the
  Pythagorean theorem, called so by Proclus and others centuries
  after Pythagoras"; per Proclus the Elements proof is Euclid's
  own) and the Old Babylonian ca. 1900–1600 BCE note are recorded
  in MN-THM-000004's author note (revision v2). Aristotle
  Prior Analytics I.23 (Jenkinson translation, MN-SRC-000015)
  fetched live and verified verbatim (**VERIFIED** — diagonal
  incommensurate, odd numbers equal to evens if commensurate
  supposed); the witness-vs-author nuance is recorded
  (Aristotle is the earliest surviving textual witness, NOT the
  discoverer; c. 350 BCE is a scholarly estimate, not stated in
  the text). Book X Appendix 27 stays **REPORTED**
  (secondary-source-only): Sangalli 2009 / arXiv:2501.08708 report
  Heiberg's relegation, but Heath Vol. 3 was NOT read verbatim
  (**NOT ACCESSIBLE** — Internet Archive could not be browsed
  directly) and a live fetch of Joyce's Book X contents page could
  not confirm X.115 (**FAILED** — fetch inconclusive, not a
  refutation). Bekker numbers 41a23–30 were not displayed on the
  fetched Jenkinson page — not claimed as verified from that fetch.
  Evidence labels per Directive v2.0; audit §26 records the limits.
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
- **Blocks MN-BL-09:** the 5th theorem must not be admitted while
  the collection's largest unverified factual claim is still
  Gemini-sourced only (Cycle 2).

## MN-BL-06 — Per-source Mathlib doc URLs / DOI coverage
- **Status:** done (Mathlib URLs, Cycle 20) — every formal proof
  now carries a pinned GitHub permalink (fc4f59e) + mathlib4_docs
  link in the Formal tab and the Lean Centre queue (17 rows);
  R22 asserts all 17 permalinks/docs links + queue rows. The docs
  URL pattern was live-verified for 2 declarations (Cycle 20
  coordinator check); the GitHub permalink fetch failed with a
  network error (not 404) and is sound by construction from the
  pinned rev + grepped file:line — logged honestly in
  cycle-20-log.md. DOI sweep remains open only for sources that
  actually carry DOIs (none of the 46 current sources records
  one; the Bolzano source carries a DML persistent handle).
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
- **Status:** done (partial) — Cycle 13: unique factorisation CLOSED
  (FTA admitted as MN-THM-000005; the dependency is now the traced
  theorem→theorem edge MN-DEP-000011, sqrt2 -> fta). **Cycle 14:
  Euclid's lemma CLOSED** (admitted as MN-THM-000006; the dependency
  is now the traced theorem→theorem edge MN-DEP-000012, fta ->
  euclid-lemma; MN-PRF-000013's ancestry entry upgraded kind "text"
  -> "theorem" with theorem_id). Book VI similarity theory
  (MN-PRF-000012, Pythagoras) is STILL unmodelled — that half of
  this item remains open. Concept nodes are still not spec §3.1
  entities (frozen spec has no concept type).
  **Cycle 15 (6 Dec 2026): Bézout's Identity CLOSED** (admitted as
  MN-THM-000007; the Bézout route behind Euclid's lemma is now the
  traced theorem→theorem edge MN-DEP-000013, euclid-lemma ->
  bezout, relationship "proves_using" — the first non-depends_on
  theorem→theorem edge in the graph, and the reason T13f was
  strengthened in Cycle 15 to cover ALL valid §3.2.6 relationships
  instead of depends_on only). MN-PRF-000014's ancestry entry
  "Modern era — Bézout's identity proof" is now backed by a theorem
  record instead of a text note. Book VI similarity theory is still
  the only open half of this item.
  **Cycle 16 (6 Dec 2026): Fermat's Little Theorem CLOSED** (admitted
  as MN-THM-000008; the distinctness step in its permutation proof
  uses Euclid's lemma, now the traced theorem→theorem edge
  MN-DEP-000015, fermat -> euclid-lemma, relationship
  "proves_using"). Book VI similarity theory is still the only open
  half of this item.
  **Cycle 20 (6 Dec 2026): Book VI similarity CLOSED** — MN-SRC-000046
  (Euclid, Heath/Joyce edition, Book VI) added with live-verified
  VI.31 statement/proof + VI.8/VI.4 excerpts; MN-PRF-000012's
  ancestry now sources its similarity steps to Book VI and
  MN-THM-000004's status_sources include it (same Joyce party, so
  L1 parties unchanged). The only residue of this item is the
  frozen-spec concept-type gap (concepts are not spec §3.1
  entities), which stays by design — no spec change.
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
- **Status:** done (Cycle 22) — the v21 live interaction test
  (6 Dec 2026 ~7:45pm) verified the keyboard walk in the real
  browser: mirror-button focus shows the visible chip + canvas
  double ring, Enter opens the focused theorem, Escape clears
  selection/highlight, search live-filters and Enter selects,
  and the canvas/mirror stay in sync. R24 computes light-mode
  contrast >= 4.5 and R25 guards the focus/search/refit wiring.
  Screen-reader limit, stated plainly: no NVDA/JAWS/VoiceOver
  pass was run; the sr-only mirror/aria contract is code- and
  Node-verified (R21/R25), not assistive-technology verified.
  Reopen if a full screen-reader audit is required.
  Previous status kept for the record: Cycle 19 implements graph keyboard
  navigation (theorem nodes: `tabindex="0"`, `role="button"`,
  `aria-label`; Enter/Space select + highlight; Escape clears
  highlight + previews; `:focus-visible` styling; focus restored
  after the renderGraph rebuild a selection triggers), verified
  on disk by R14 fragment checks + Node tests (break-proven).
  Cycle 20 strengthens this: the Canvas graph ships an sr-only
  keyboard mirror (one focusable button per visible node,
  focus ring drawn on canvas), light-mode contrast is computed
  and asserted >= 4.5 by R24, and R21 verifies the mirror
  contract + cones against Python BFS. NOT marked done: the
  full audit (screen-reader pass, keyboard-only walk of every
  view with no trapped focus, live contrast spot-checks) still
  needs the live browser — parent live check after upload.
  Cycle 21 (Part A fix 1): mirror-button focus now draws a
  canvas double ring + bold label on the focused node, centres
  off-stage nodes, and the focused mirror button pops out as a
  labelled chip with a 3px outline (the old 1px sr-only box
  clipped focus entirely); Node-tested (29 PASS) + R25-guarded
  + break-proven. Still NOT done: parent must live-verify the
  focus chip/ring, keyboard-only walk and screen-reader pass.
  See cycle-19-log.md §6, cycle-20-log.md, cycle-21-log.md.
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
- **Status:** done — Cycle 13: Fundamental Theorem of Arithmetic
  admitted as MN-THM-000005 (Wave 1, FTA first, per Jake's Growth
  Directive), via the full Admission Checklist: ≥2 independent source
  parties verified live (Gauss §16, Euclid VII.30 + IX.14, Mathlib),
  Mathlib declaration Nat.primeFactorsList_unique (Factors.lean:168)
  at the pinned rev, Lean pipeline PASS (23 checks), MN-VRF-000007
  minted. Honest limit, unchanged from the other four theorems:
  human_review_status is "unreviewed" — no human specialist has
  reviewed the admission; the bar met is established literature +
  Lean verification + two-source rule, per the Directive.
- **Cycle 14 update (6 Dec 2026):** Wave 1 continues — Euclid's
  Lemma admitted as theorem #6 (MN-THM-000006) via the same
  Checklist: 4 independent source parties verified live (Joyce
  VII.30, Perseus/Heath Vol. 2 p. 331, ProofWiki Bézout proof,
  Mathlib Nat.Prime.dvd_mul, Defs.lean:424, pinned rev fc4f59e),
  Lean pipeline PASS (24 checks), MN-VRF-000008 minted. Same honest
  limit: human_review_status "unreviewed".
- **Cycle 15 update (6 Dec 2026):** Wave 1 continues — Bézout's
  Identity admitted as theorem #7 (MN-THM-000007) via the same
  Checklist: 4 independent source parties verified live (ProofWiki
  Bézout's Identity, Southampton MATH1001 Theorem 3.16, Wikipedia
  Bézout's identity, Mathlib Int.gcd_eq_gcd_ab, GCD.lean:172,
  pinned rev fc4f59e), Lean pipeline PASS (25 checks),
  MN-VRF-000009 minted. Same honest limit: human_review_status
  "unreviewed". Next Wave 1 candidate per the Cycle 9 list:
  Fermat's Little Theorem (#4).
- **Cycle 16 update (6 Dec 2026):** Wave 1 continues — Fermat's
  Little Theorem admitted as theorem #8 (MN-THM-000008) via the same
  Checklist: 4 independent source parties verified live (ProofWiki
  Fermat's Little Theorem, Wikipedia Fermat's little theorem,
  Keith Conrad (UConn) Theorem 1.2, Mathlib
  ZMod.pow_card_sub_one_eq_one, FieldTheory/Finite/Basic.lean:579,
  pinned rev fc4f59e), Lean pipeline PASS (26 checks),
  MN-VRF-000010 minted. Same honest limit: human_review_status
  "unreviewed". Next Wave 1 candidate per the Cycle 9 list: see the
  shared Doc (Cycle 9 verdict's candidate list) — read it back
  before Cycle 17.
- **Cycle 17 update (6 Dec 2026):** Wave 1 COMPLETE — Sum of
  Angles of a Triangle admitted as theorem #9 (MN-THM-000009,
  Euclid I.32) and Sum of a Geometric Series admitted as theorem
  #10 (MN-THM-000010, Euclid IX.35), batched in one cycle via the
  same Checklist: sources verified live (Joyce I.32 + Wikipedia;
  Joyce IX.35 + OpenStax §5.2), Mathlib declarations grepped at
  fc4f59e (angle_add_angle_add_angle_eq_pi, Triangle.lean:315 —
  hypothesis p₂ ≠ p₁, correcting Gemini's p₂ ≠ p₃ candidate;
  geom_sum_eq, Field/GeomSum.lean:43), direct type-check exit 0
  (11 declarations, standard axioms only), Lean pipeline PASS (28
  checks, run-20261206T033733310315Z.json), MN-VRF-000011 +
  MN-VRF-000012 minted, ONE regeneration (chain 103 → 117). The
  admissions ran on Jake's explicit go-ahead (6 Dec ~03:22am,
  recorded verbatim in cycle-17-log.md §9) after the execution-
  risk block. Same honest limit: human_review_status
  "unreviewed". **Wave 1 is complete: 10 theorems.** Wave 2
  candidates for the next cycle (NOT started): #7 Pigeonhole
  Principle, #8 Binomial Theorem, #9 Cantor's Theorem (all Level
  1–3, no Level 4+ template edit needed); IVT stays gated behind
  MN-BL-10. Live-browser verification of v16/v17 interactivity +
  390px layout (MN-BL-03) is the next gap before deploying v17
  live.
- **Cycle 19 update (6 Dec 2026):** Wave 2 Batch 1 COMPLETE —
  Pigeonhole Principle (#11, MN-THM-000011), Binomial Theorem
  (#12, MN-THM-000012) and Cantor's Theorem (#13,
  MN-THM-000013) admitted via the same Checklist: sources
  live-verified (Ilioaea §6.3 + Wikipedia; OpenStax §9.6 +
  Wikipedia; Dorr NYU notes + Cantor's own 1891 Jahresbericht
  paper + Wikipedia), Mathlib declarations grepped at fc4f59e
  (Fintype.exists_ne_map_eq_of_card_lt, Pigeonhole.lean:47;
  add_pow, Nat/Choose/Sum.lean:76; Function.cantor_surjective,
  Logic/Function/Basic.lean:374 — the last depends on NO axioms,
  the diagonal argument is constructive), Lean pipeline PASS
  (31 checks, run-20261206T134208480376Z.json), MN-VRF-000013/
  14/15 minted, ONE regeneration (chain 117 → 145, cumulative
  7d0e180b30c7). Counts: 13 theorems / 22 proofs /
  14 formal / 15 runs / 22 deps / 37 sources / 13 contributors.
  Same honest limit: human_review_status "unreviewed".
  **13 theorems.** Wave 2 continues toward the 100+ roadmap
  (MN-BL-18); IVT stays gated behind MN-BL-10 (Level 4+ copy).
- **(Previous status, kept for the record:** deferred — Gemini Brief
  002 challenge: pipeline/tests first (MN-BL-01/02), then growth)
- **Problem:** 4 theorems is small next to ProofWiki's thousands; but
  small-and-fully-traceable is the stated advantage, and every new
  record must independently meet the admission bar (established
  literature + human review, two-source rule, Lean check where claimed).
- **Proposed improvement:** when MN-BL-01/02 are done, admit ONE new
  classical theorem through the full admission process.
  **PRIMARY candidate: Fundamental Theorem of Arithmetic** (unique
  prime factorisation). It is the primary candidate because it
  directly closes the unmodelled dependency flagged in MN-BL-07:
  unique factorisation is used by MN-PRF-000006 (√2) but is not a
  record in the collection; admitting it as MN-THM-000005 turns that
  flagged dependency into a traced one. (Cycle 2 correction: the
  earlier candidate "Euclid's proof of the infinitude of primes in
  a second form" is REMOVED — infinitude of primes is already
  MN-THM-000001 / Nat.infinite_setOfPred_prime; a second proof of
  it would be a new MN-PRF record, not a new MN-THM.)
- **Blockers update (Cycle 4):** MN-BL-04 and MN-BL-05 are now DONE,
  so the source-discipline blockers are cleared. The 5th theorem
  still needs **human review** before admission (Directive v2.0
  acceptance policy — Muse/Gemini cannot admit a theorem on their
  own say-so), and MN-BL-07's unmodelled-dependency question still
  stands. Do NOT treat MN-BL-04/05 completion as admission.
- **Expected benefit:** proves the ingestion pipeline works for a new
  record, not just the seed four. **Effort:** high. **Risk:** medium —
  the credibility trap (wrong statement, misattribution, overstated
  Lean claim) is highest here. **Dependencies:** MN-BL-01, MN-BL-02,
  human review. **Blockers:** MN-BL-04 (sum theorem thin source)
  and MN-BL-05 (Gemini-sourced history claims) — both must be done
  first (Cycle 2).
- **Test procedure:** `test_model.py` passes with 5 theorems;
  two-source rule holds for the new label; Lean run recorded if claimed.

## MN-BL-10 — Levels 4–6 learning pathways
- **Status:** done (Level 4, Cycle 20) — MN-PTH-000004 (Level 4 —
  Real Analysis) admitted with the Intermediate Value Theorem
  (MN-THM-000016) as its first theorem; LEVELS n=4 copy ("The
  Real Numbers & Continuity") shipped and step-6 derivation
  passes. Levels 5–6 remain todo: no admitted material at those
  levels yet (Path C targets — completeness, Archimedean,
  Bolzano–Weierstrass — sit in model/target-queue.json).
- **Cycle 14 note (Gemini Cycle 14 verdict (c), Wave 2 gate —
  do NOT act now):** admitting a Level 4+ theorem (e.g.
  Intermediate Value Theorem) will INTENTIONALLY fail generator
  step 6 until Level 4+ pedagogical copy (name/lede/skills/
  scaffold) is added to the template — the LEVELS entries carry
  copy that is not in the model, so a genuinely new level needs a
  template edit, not a silent omission. Recorded here as a known
  Wave 2 gate; no Level 4+ copy is built in Cycle 14.
- **(Previous status, kept for the record:** blocked — no admitted
  Level 4–6 material exists yet)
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

## MN-BL-11 — Independent-party Lean re-run
- **Status:** blocked — needs a genuinely independent party (not just
  a re-run on this machine); moved out of Rejected in Cycle 2
  (it was never rejected on merit — it was blocked on who can run it)
- **Cycle 23 update:** preparation DONE — `scripts/independent_verify.sh`
  (test-run PASS; FAIL paths proven), `model/attestations/` schema
  (README + unconfirmed example), fail-closed L4 attestation rule in
  evidence_layers.py (R28d + WS-F break-tests 40/40). Three theorems now
  carry L4 present via external machine re-verification (RH
  MN-THM-000032, FLT MN-THM-000033, Poincaré MN-THM-000034) — none of
  them is "human checked" (no human has read any formalisation through;
  L6 human reviews = 0). The blocker for the other 31 theorems is purely
  an external party + maintainer confirmation of an attestation; the
  Cycle 23 VerifyClassics pin change voids prior attestations by design.
- **Problem:** Every Lean run so far was run by Muse on this machine.
  MN-BL-01 re-runs Test.lean as part of its pipeline, and the
  `.git` hooks blocker no longer applies (Cycle 1 re-check: only
  `*.sample` files in `lean-test/leantest/.git/hooks/`; global
  `core.hooksPath` unset; all 9 `.lake/packages/*/.git/hooks/`
  hold 0 non-sample hooks — verified Cycle 2), but that is still
  Muse re-running its own work, not independent verification.
- **Proposed improvement:** a second party (Gemini on its own
  machine, or a human) re-runs `lake env lean
  Leantest/VerifyClassics.lean` + `lean Test.lean` from the pinned
  environment and confirms exit 0 + the same five axiom lists.
- **Expected benefit:** closes the last "AI agreeing with AI is not
  independent verification" gap (directive §4 / Phase E).
  **Effort:** low (one run elsewhere). **Risk:** low.
  **Dependencies:** MN-BL-01 (pipeline defines the exact commands).
- **Test procedure:** the independent party's run log (exit codes,
  axiom lists, SHAs) matches the Cycle 1/2 records.

## MN-BL-12 — Parser unit tests for the Lean pipeline
- **Status:** done (Cycle 2, 5 Dec 2026 — Gemini noted their absence
  in the Cycle 1 challenge)
- **Outcome:** `lean-test/test_verify_pipeline.py`, 23 tests in
  Cycle 2, all passing (the "22" in earlier notes was a count
  error — counted on disk, 23): wrapped output, reordered/empty
  axiom lists, sorryAx, custom axioms, Lean.ofReduceBool /
  Lean.trustCompiler, duplicates (both forms), extra/missing
  declarations, stderr sorry/error, block-comment and string
  handling, boundary derivation, run-filename uniqueness.
- **Cycle 4 update:** 6 more tests for `classify_result()`
  (failure-vs-infrastructure-error split) + axiom-reason coverage
  — 29 tests total, all passing.
- **Problem:** Cycle 1 shipped `parse_axioms` inline with no unit
  tests; its first failure mode (wrong `#print axioms` format) was
  caught only by a full 200s Lean run.
- **Proposed improvement:** a `unittest` suite over the pure
  functions (`parse_axioms`, `strip_comments`,
  `boundary_from_model`, `unique_run_path`) with fixtures for every
  failure mode above.
- **Expected benefit:** parser regressions fail in milliseconds
  instead of after a full Lean run.
- **Test procedure:** `python3 test_verify_pipeline.py` exits 0.

## MN-BL-14 — Verify Heath Vol. 3, Book X Appendix 27, locally
- **Status:** blocked — Heath Vol. 3 NOT ACCESSIBLE (split out of
  MN-BL-05, Cycle 6, 5 Dec 2026 — see `cycle-06-log.md`)
- **Problem:** The √2 record's Appendix 27 claim (Euclid, Elements,
  Book X, Appendix 27, formerly Proposition 117, a later
  interpolation relegated by Heiberg) rests on secondary sources
  only: Sangalli, *Pythagoras' Revenge* (2009) and arXiv:2501.08708
  report Heiberg's relegation, but Heath Vol. 3 was NOT read
  verbatim (Internet Archive bookreader could not be browsed
  directly) and a live fetch of Joyce's Book X contents page could
  not confirm that Book X ends at Prop. X.115. The model records
  this honestly (MN-SRC-000005 publication_reference says
  SECONDARY-SOURCE-ONLY), but the claim must not be presented as
  primary-source-verified until Vol. 3 is checked.
- **Proposed improvement:** obtain Heath Vol. 3 (Internet Archive
  download, library copy, or another verifiable edition) and read
  the Appendix 27 passage verbatim; record the exact wording,
  page, and edition in MN-SRC-000005, and only then remove the
  secondary-source-only note. If Vol. 3 cannot be obtained, record
  the best available alternative edition explicitly — do not
  upgrade the claim on secondary evidence.
- **Expected benefit:** closes the last known secondary-only claim
  in the collection; MN-BL-05 returns to fully done.
- **Effort:** low–medium. **Risk:** low. **Dependencies:** access
  to Heath Vol. 3 or an equivalent verifiable edition.
- **Test procedure:** verbatim passage quoted from the named
  edition with page/edition recorded; model + audit updated.

## MN-BL-15 — Model integrity tests T9–T13 (test-suite blind spots)
- **Status:** done (Cycle 6, 5 Dec 2026 — see `cycle-06-log.md`)
- **Outcome:** `model/test_model.py` extended with T9–T13, ALL
  TESTS PASS, each proven by a deliberate-break test (wrong-party
  source swap, dropped proof 12→11, raw-URL / MN-SRC-999999 /
  Mathlib-repo publication references, dummy 64-hex SHAs, missing
  latest.json): T9 source↔theorem binding via
  `supports_theorems` (new per-source field) + verified formal
  proofs must have a passing MN-VRF; T10 append-only integrity
  (record_manifest counts, contiguous MN-PRF/MN-VRF ids,
  revision_history 1..n, revision_chain hash chain recomputation,
  dated NQE 8.7 tombstone); T11 publication-reference integrity
  (MN-SRC key + canonical URL; "present" peer review needs
  source_type peer_reviewed_journal / published_monograph /
  critical_edition — new per-source field); T12 latest-run
  freshness (latest.json result/SHAs vs model AND on-disk files);
  T13 statement/author/date integrity + dependency endpoints.
  Model data added: `supports_theorems` + `source_type` on all 15
  sources, `record_manifest`, `tombstones`, `revision_chain`
  (27 entries). Gap found and fixed in the cycle: the six MN-VRF
  records carried no `revision_history` at all (spec §3.1 says
  every record carries one) — v1 entries added, chain recomputed.
  Open gaps recorded, not claimed done: the revision chain covers
  record versions, not full prior-version content (a tampered
  earlier version is caught only via the manifest/counts, not via
  a stored prior hash); dependency `date_established` is not
  validated against ancestor dates.
- **Cycle 14 update (6 Dec 2026):** T13f added (Gemini Cycle 14
  verdict (b)) — per-theorem prerequisites/dependents must match
  the theorem→theorem MN-DEP edges, in both directions (12 checks
  for 6 theorems). Proven by break test: the literal Cycle 13 drift
  (MN-THM-000005 dependents=[]) and a spurious prerequisite both
  FAIL T13f naming the drifted theorem. test_model.py now 249 PASS,
  0 FAIL.
- **Cycle 15 update (6 Dec 2026):** T13f strengthened (Gemini Cycle
  15 verdict (b)) — covers ALL valid spec §3.2.6 theorem→theorem
  relationships (not just depends_on) and rejects cycles (incl.
  self-loops) and duplicate (from_id, to_id) edges. test_model.py
  now 282 PASS, 0 FAIL.
- **Cycle 16 update (6 Dec 2026):** test_model.py now 313 PASS,
  0 FAIL (T13f = 16 checks for 8 theorems: prerequisites +
  dependents each). (314 at build time; pre-upload fix per Gemini
  Cycle 17 verdict dropped the duplicate MN-CON-000009 — exactly one
  fewer PASS line, the removed contributor's per-record T10c line.)
  No T13f change this cycle — the Fermat
  admission passed it as written (MN-DEP-000015 fermat ->
  euclid-lemma, proves_using, is covered by the Cycle 15
  strengthening).
- **Problem:** Gemini Cycle 5 challenge: T1–T8 left blind spots —
  a wrong-party source, a silently dropped revision/proof, a bad
  publication reference, or a format-only SHA could all pass.
- **Expected benefit:** model corruption now fails loudly with a
  named check instead of passing silently.
- **Effort:** medium. **Risk:** low — tests only, plus additive
  model fields. **Dependencies:** MN-BL-01/02 (same discipline).

## MN-BL-13 — CI / pre-commit wiring for the test suites
- **Status:** done (Cycle 14, 6 Dec 2026 — first live Actions runs
  observed GREEN, runs #9 and #12; was done (partial) since Cycle 8
  pending a live green run)
- **Cycle 8 outcome (kept for the record):** `.github/workflows/mathnet-ci.yml` is committed: on every push/PR it runs test_model.py, test_verify_pipeline.py, test_prototype.py on the committed v10 HTML, check_committed_html.py, and model/check_anchor_history.py (anchor pinned against the previous commit). `.githooks/pre-commit` is committed (install with `git config core.hooksPath .githooks` — NOT installed by default, by design). Every CI step was run locally and passes on this tree. HONEST LIMIT (as of Cycle 8): the first GitHub Actions run has NOT yet been observed — do NOT claim CI runs in GitHub until a workflow run is seen passing there. Also, the workflow does NOT run the live Lean pipeline (no pre-built Mathlib .olean cache on GitHub runners; a from-source build is impractical) — the live run stays an operator step, and its run record is what R9 checks against.
- **Cycle 10 hardening (Gemini Cycle 9 challenge), 5 Dec 2026 ~11:30pm–12:00am:** the workflow now checks out with fetch-depth: 0 (was 2 — a shallow checkout silently disabled the anchor-history gate on any multi-commit push: the base SHA was not in the clone, git show failed, and the tool skipped every history rule as a "first anchor commit"); check_anchor_history.py FAILS LOUDLY when its base ref is missing from git history instead of skipping; the workflow runs test_prototype.py / check_committed_html.py on the committed v11 HTML and the R0–R10 suite; the run-*.json file latest.json points at is now committed with it (T12c/T12f need it on disk in CI — this was the Cycle 9 pack discrepancy 2 blocker). The workflow file itself goes in via the GitHub web UI (the connector cannot create .github/workflows/* files — GitHub Apps lack the workflows permission). MN-BL-13 stays done (partial) until the first live Actions run is observed and passes.
- **Cycle 14 update (6 Dec 2026):** first live GitHub Actions runs
  OBSERVED GREEN — run #9 (commit ed61bf558,
  https://github.com/JRiley90/mathnet/actions/runs/47587038933,
  first green run ever) and run #12 (commit 1fb72b1,
  https://github.com/JRiley90/mathnet/actions/runs/47589704243,
  second green, first on the v13 workflow with FTA). MN-BL-13 is
  now **done** (was done (partial) pending a live green run).
  Workflow v13→v14 reference change (generated-prototype-v13.html
  → -v14.html, two steps + header comment) is reported for the
  parent to push via the GitHub web UI — the connector cannot create
  `.github/workflows/*` files. **Status: done** (Cycle 14).
- **Cycle 6 precursor:** `model/check_committed_html.py` exists and
  passes on v9 (pre-commit/CI-ready: runs test_prototype.py on the
  committed HTML and checks the footer latest-run line against
  latest.json). It is a script, not a hook or workflow — no commit
  or push is blocked by anything yet. MN-BL-13 stays todo until a
  hook or CI workflow actually runs it.
- **Problem:** The three test suites (`test_model.py`,
  `test_verify_pipeline.py`, `test_prototype.py`) and the Lean
  pipeline only run when a human or agent remembers to run them.
  The generator's step-13 wiring catches prototype regressions
  at build time, but nothing enforces the model/pipeline suites
  before a commit.
- **Proposed improvement:** a pre-commit hook or CI workflow that
  runs all three suites (and the pipeline on a schedule) before a
  push; a failing suite blocks the push. Keep it £0 (local hooks
  and/or GitHub Actions free tier).
- **Expected benefit:** regressions fail at commit time, not after.
  **Effort:** low–medium. **Risk:** low. **Dependencies:** MN-BL-01,
  MN-BL-02 (the suites it wires up).
- **Test procedure:** a deliberately broken suite fails the hook;
  a clean tree passes it.

---

## Rejected / not in the top 10

- **From-source recompile of Mathlib (independent Lean re-run):**
  rejected as impractical at £0 on this VM — a full `lake build`
  was killed at 18,270/27,379 jobs compiling C objects (audit §17.5);
  the VM is CPU-throttled. The bounded claim (pre-built .olean cache,
  exit 0, standard axioms) is the honest one and is now re-checked by
  MN-BL-01. Revisit only if a stronger machine is available.
- **Independent Lean re-run of Test.lean by an independent party:**
  MOVED to MN-BL-11 (blocked) in Cycle 2 — it was never rejected on
  merit. The `.git` hooks blocker no longer applies to running Lean
  itself (only `*.sample` hooks; see MN-BL-11); what is outstanding
  is a genuinely independent *party*.
- **Content-aware mathematical search** (search by symbol / MN-ID /
  formula): useful, but text search already exists and the collection
  is 6 theorems — premature at this size. Revisit when the collection
  grows further.
- **Contribution / review process for new proofs:** needed before any
  public launch, premature while the repo is private and Jake is the
  only editor. Revisit with any public-launch decision (Jake's approval
  required).

## MN-BL-16 — Extend T13f relationship validation to theorem→concept edges
- **Status:** done (Cycle 17, 6 Dec 2026 — T13g added per Gemini
  Cycle 17 (d): `_TT_RELATIONSHIPS` renamed `_VALID_RELATIONSHIPS`,
  T13g iterates ALL dependencies and fails naming id:relationship.
  Break test `cycle17-break-scripts/break_t13g.py` PROVEN: mutating
  MN-DEP-000001 (theorem→concept) to "depend_on" FAILs T13g naming
  MN-DEP-000001:depend_on; the real model PASSes. test_model 315
  PASS pre-admission; on the completed 10-theorem model test_model
  is 363 PASS with T13g green over all 19 edges (6 Dec ~03:38am).
- **Problem:** T13f validates the `relationship` value on
  theorem→theorem edges only (model/test_model.py: the `_tt` list is
  kind-filtered to theorem→theorem, `_TT_RELATIONSHIPS` =
  depends_on / generalises / specialises / uses_definition /
  proves_using / enables). Theorem→concept edges DO carry
  relationships (10 edges in the Cycle 16 model: depends_on,
  proves_using, uses_definition) and nothing validates those values
  against spec §3.2.6. A typo'd relationship on a theorem→concept
  edge (e.g. "depend_on") would pass the whole suite today.
- **Decision (Cycle 16):** NOT in Cycle 16 scope — recorded as a
  backlog item, not silently expanded. The Fermat admission and the
  live-page/interactivity fixes were the cycle; this is a small,
  well-bounded test hardening for a later cycle.
- **Proposed improvement:** extend the T13f relationship check (or
  add T13g) to assert every theorem→concept MN-DEP edge's
  `relationship` is in `_TT_RELATIONSHIPS`, and prove it with a
  deliberate-break test (a typo'd relationship must FAIL naming the
  edge). **Effort:** low. **Risk:** low — tests only.

## MN-BL-17 — Mobile graph usability (from the 390px check, 6 Dec 2026)
- **Status:** done (6 Dec 2026 — 390px inspection PASS + live touch
  test PASS: portrait layout holds all 15 nodes, titles ~11.2px,
  tap updates the panel and scrolls it into view; pinch verified
  by code/Node tests only — no live pinch possible in the test
  browser, recorded honestly. Cycle 19 polish: narrow edge-label
  stacking seen on the live render). The Cycle 18 narrow view (k=1.95 centred) was found
  by the post-upload 390px inspection to crop 11 of 15 nodes
  off-screen (incl. angle-sum x=105, geom-sum x=740) inside a
  ~201px letterboxed band. Cycle 18b replaces it: portrait
  narrow viewBox 560×928 computed from the model (columns by
  field, rows by level + model order, concepts packed into a
  top band), stage aspect-ratio 560/928 (577px tall at 390px,
  no letterbox), fit-all default view {0,0,1} on both layouts,
  narrow fonts 18/16.5/16.5px rendering 11.19px titles /
  10.25px subs / 10.25px edge labels at 390px, all 15 nodes
  visible at load. Kept from Cycle 18: pinch zoom, 1:1 pan,
  hit circles r=34/26, `touch-action:pan-y` scroll
  pass-through (`graph-zoomed` captures when zoomed), panel
  scrollIntoView, breakpoint-resize reset (now also switches
  layout/viewBox both ways). Verified on disk: R16 narrow
  geometry check (break-proven), Node layout tests, narrow
  label analysis CLEAN under R16 + PIL metrics, PRE-FLIGHT OK.
  Honest limit: no DOM test on this VM — the live touch check
  decides. See cycle-18-log.md §14.
  Also fixed in Cycle 18 (v16 live-check defects, same scope):
  hover-preview clip (measured placement) and edge-label crowding
  (EDGE_POS retune + node-text halo + R13 (i)/(ii)).
- **Parity guard (Cycle 18, Gemini (d)1):** R15 in
  test_prototype.py asserts every theorem's field is one of the
  emitted field-filter `<option>` values (both selects agree;
  model == page). Break-proven. Wave 2 note: "Combinatorics"
  (Pigeonhole) is not yet an option — add it with the admission
  (unused options are lawful in advance).
- **Test-hardening notes (Gemini (d)2/(d)3, non-blocking, todo):**
  T4c duplicate-name check misses accent/name variants ("L. Euler"
  vs "Leonhard Euler"); R12 checks substring presence rather than
  the verbatim axiom list vs latest.json. Harden when the
  contributor/axiom sets next change.
- **Problem (original):** at 390px the graph renders at ~0.39× (900×520 viewBox
  in a ~348px column): node titles ~5px, edge labels ~4px,
  letterboxed in the 520px stage; node cores ~15px (fiddly taps);
  no pinch zoom; pan at ~0.39× finger speed; `touch-action:none`
  traps page scroll starting on the graph; tap feedback panel below
  the fold. Layout itself passes (MN-BL-03 done) — this is
  usability, not overflow.
- **Proposed improvement (all scoped under the existing 860px
  breakpoint so desktop is untouched):** portrait-friendlier initial
  scale / label sizes ≥11px without zoom; two-finger pinch zoom;
  invisible larger tap targets; 1:1 pan tracking (divide client
  delta by the viewBox scale); page-scroll pass-through at default
  zoom; scroll the stacked detail panel into view on node tap.
  (v17 already adds touch node-drag.) Re-verify with a scrolled
  390px graph capture + a real touch test before calling it done.
- **Expected benefit:** the graph becomes readable at a glance on a
  phone, not just usable-with-zoom. **Effort:** medium (generator
  only). **Risk:** low — scoped to narrow widths, desktop preserved.

## MN-BL-18 — 100+ proofs expansion roadmap (Jake, 6 Dec 2026)
- **Status:** in progress — 34 theorems after Cycle 23
  (Wave 4 analysis: Rolle, MVT, Squeeze, EVT; √p
  irrationality; landmarks RH, FLT, Poincaré 3D on
  community-certified formal proofs — see cycle-23-log.md
  §§1–2, 10). Jake's directives: 100+ proofs at the same
  bar (6 Dec ~12:55pm) and "a lot more" each cycle
  (~10:09pm). target-queue.json rebuilt Cycle 23 (41
  entries): ranks 1–3 landmarks (Weil, GRH-Dirichlet,
  Robin — community-verified, statement-home gates);
  ranks 4–25 twenty-two declaration-verified candidates
  (PNT, Dirichlet AP, FTC, Basel, Euler product,
  Bertrand, Σ1/p, Chebyshev, quadratic reciprocity, sum
  of two squares, four-square, FLT n=4, Taylor, exp
  limit, Heine–Cantor, Banach, Lagrange group, FTA-
  algebra, Cayley–Hamilton, rank–nullity,
  Schröder–Bernstein, Thales); rank 26 Euclid VI.31
  (declaration-missing); ranks 27–30 claimed set
  (smooth 4D Poincaré, Navier–Stokes ×2, Yang–Mills —
  gates recorded, none admissible now); ranks 31–41
  Axiom self-reviewed set (Comparator/independent
  gates). Bigger batches from Cycle 24; the bar does
  not move. Research Lab re-checked Cycle 23:
  COMPLETE-WITH-EXCLUSIONS (39 items, 0 missing;
  NQE 8.1–8.6 still need manuscript sourcing + Jake's
  decision; NQE 8.7 quarantined).
- **Problem:** 13 theorems is a strong start, not a library.
  Growth must not lower the bar: every admission keeps ≥2
  independent literature parties live-verified, the Mathlib
  declaration grepped at the pinned rev, a Lean pipeline PASS,
  honest evidence dimensions, and credit by name or "unknown".
- **Proposed improvement:** Wave 2 continues in batches of ~3
  (Batch 1 done in Cycle 19: Pigeonhole, Binomial, Cantor);
  Waves 3–5 planned by field so the graph's field columns stay
  balanced (Number theory / Algebra & series / Geometry /
  Combinatorics / Set theory & logic, then Analysis once
  MN-BL-10 unlocks Level 4+ copy — IVT first). Each batch:
  sources verified live BEFORE staging, ONE regeneration per
  cycle, layout re-searched under the strengthened R13/R16
  metric (the desktop packing gets harder with every theorem —
  see MN-BL-19). Candidate lists come from Gemini's verdicts +
  the parent; no candidate is admitted on a summary alone.
- **Expected benefit:** the collection Jake asked for, without
  diluting the proof bar that makes it worth having. **Effort:**
  large, ongoing. **Risk:** medium — layout congestion and
  source-verification time per batch. **Dependencies:**
  MN-BL-09 (growth process), MN-BL-10 (Level 4+ copy for
  analysis admissions), MN-BL-19 (graph scalability).

## MN-BL-19 — Graph scalability for 100+ theorems (Cycle 20 scope)
- **Status:** in progress — Cycle 20 ships graph v2: field-
  clustered hybrid layout (field columns × foundational depth),
  quadratic-Bezier curved routing with deterministic node-shift
  descent (desktop AND narrow hard geometry violations = 0 at
  16 theorems, R13/R16 — the narrow 88-crossing bound is beaten
  outright), search-to-focus, prerequisite/dependent cone
  semantics replacing dependencyChain (R21 BFS-verified), and
  a 1150-unit legibility width cap. Synthetic 100-theorem
  evidence (full test mode, 37s): stage 1036×6544, titles
  12.42px at 804px, label geometry (a)–(e) all zero; curve
  crossings (f) = 405 at 100 nodes under the large-graph
  route budget — that residue keeps this item in progress.
  At 16 theorems crossings are 0 on both layouts. Cycle 21:
  hard geometry violations still 0 at 21 theorems on both
  layouts (R13/R16, incl. new c-inner concept + 13 new edges);
  live search filtering + filter auto-refit shipped (Part A
  fixes 3–4). Synthetic-100 crossings residue (405) unchanged;
  next architectural step past ~25–30 nodes: field-cluster
  collapse/expand + routed inter-cluster bundles. See
  cycle-20-log.md §11 and cycle-21-log.md. Cycle 22: field-
  cluster collapse/expand shipped (collapse a field into one
  pill "N theorems"; mirror lists drawn nodes + pill buttons;
  search auto-expands hit clusters; counter reports hidden-in-
  clusters; default all expanded). Geometry at shipped 26:
  hard violations 0 on desktop AND narrow incl. (f)=0
  (R13/R16 + bench30 real baseline). Synthetic-30 (26 real +
  4 synthetic, bench30.py): (a)–(e) 0 both layouts; (f)
  desktop 0, narrow 2 — first non-zero narrow crossings at
  30; clusters are the mitigation path, routed inter-cluster
  bundles + the synthetic-100 (f)=405 residue keep this item
  in progress. See cycle-22-log.md. Cycle 22 live-fix
  (6 Dec 2026 evening): the v22 live test found the shipped
  clusters unusable live — counter stuck at "Showing 0 of
  26" (pre-init summary over empty pos, never refreshed)
  and chips absent from the document (pre-init detached
  container cached). Fixed disk-only with one refresh path
  (onClusterChange after layout/visibility/toggle/expand,
  pre-init counter fallback, container re-attach), guarded
  by R27 + a Node init-order harness that reproduces both
  defects on the pre-fix HTML; live re-test owed after
  re-verification + upload. See cycle-22-log.md §10.
  Cycle 23: Collapse all / Expand all shipped through the
  single cb.clusterChange() path (R27 re-pinned at 5
  sites); dependency-knockout simulator shipped (R28a);
  layout descent budget raised at 75+ edges (threshold
  60→90) + targeted concept-shift pass (desktop/narrow)
  after descent stalled at f=2 (desktop) / f=9 (narrow)
  at 32 theorems. Routed inter-cluster bundling remains
  queued for 35–40+ nodes (34 theorems shipped Cycle
  23 — next cycle crosses the threshold; plan bundling
  or accept cluster-first default there).
- **Problem:** the desktop graph is a hand-searched 900×520
  packing; at 13 theorems the strengthened R13 metric (glyph
  boxes + margin + non-incident line crossings) already needs
  annealing + descent to reach zero hard violations, and the
  narrow portrait layout carries 88 bounded line-vs-label
  crossings (R16 no-regression bound — straight edges from
  lower rows to the concept band must pass upper label zones).
  Neither scales to 100+ nodes.
- **Proposed improvement:** (a) field clustering — group nodes
  by field with cluster-aware placement (force-directed seed +
  metric descent); (b) search-to-focus — typing a theorem name
  centres + highlights it (builds on the Cycle 19 hash
  deep-linking); (c) curved/elbow edge routing in the narrow
  layout to cut the 88 crossings toward zero (the structural
  cure the R16 bound is holding the line for); (d) revisit the
  dependencyChain semantics (Cycle 16 direction-separated
  closure misses e.g. Pythagoras in Bézout's chain — full
  undirected closure or explicit prerequisite/dependent walks;
  observed in Cycle 19, deliberately not redefined mid-cycle).
- **Expected benefit:** the graph stays readable and honest at
  100+ theorems. **Effort:** large. **Risk:** medium — renderer
  changes need the full R13/R16 guard treatment. **Dependencies:**
  MN-BL-18 (growth), MN-BL-08 (keyboard nav must survive any
  re-layout).

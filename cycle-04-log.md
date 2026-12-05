# MATHNET — Cycle 4 Development Log

**Cycle:** 4 — first cycle under Directive v2.0 (authorised by Jake,
5 Dec 2026 ~9:11pm; supersedes the v1 Autonomous Evolution Directive)
**Date:** 5 Dec 2026, ~9:01–9:35pm UTC
**Operator:** Muse (Banzai), coordinator/lead. Gemini: Cycle 3
challenge (source of this cycle's work) + Cycle 4 challenge to be
requested after this log — see "For Gemini" below. No independent
verification of Cycle 4 exists yet: this log is Muse's own
verification, labelled as such per Directive v2.0 (neither AI may
certify its own work as independently verified).
**Spend:** £0. Nothing published, nothing shared externally, nothing
sold. No public deployment. No new theorem added (MN-BL-09 deferred).
NQE 8.7 NOT re-added (quarantined). No acceptance-policy change.

Evidence labels in this log follow Directive v2.0: VERIFIED,
EXACTLY VERIFIED, DERIVED, REPORTED, PROPOSED, BLOCKED,
NOT ACCESSIBLE, FAILED. Acceptance statuses for collection records
use the v2.0 set (UNREVIEWED / SOURCE IDENTIFIED / VERIFIED /
INDEPENDENTLY REPRODUCED / VERIFICATION FAILED / VERIFICATION
BLOCKED / SUPERSEDED / WITHDRAWN). Nothing here is labelled
VERIFIED unless a live check produced it.

## Objective

Implement Gemini's Cycle 3 challenge (PASS WITH CHANGES on all
three items) plus MN-BL-04/05 research, under Directive v2.0.

## Part 1 — Spec amendment: failure vs infrastructure error (Job 1a)

Gemini's Cycle 3 challenge: split genuine verification failure from
transient infrastructure error. Implemented; recorded as a dated §0
scope-change entry (5 Dec 2026 ~9:05pm), authorised under the
Autonomous Evolution Directive / Directive v2.0 as a **correction to
a just-made amendment** (Cycle 3, ~20 minutes earlier), not a new
policy direction.

- **§3.2.5** — "One execution of one formal proof…" → "One
  **material** execution of one formal proof against one pinned
  environment (see §3.6). … Routine re-runs and transient
  infrastructure errors are logged as standalone run records, not
  MN-VRFs."
- **§3.6 "What counts as a change"** — a **transient infrastructure
  error** (timeout, missing `.olean` cache, missing toolchain
  binary, VM interruption) logs as a standalone run record with
  result `ERROR`; no status change, no MN-VRF minted, so one hiccup
  cannot create flapping MN-VRF pairs. A **genuine verification
  failure** (proof does not type-check, `sorry` found, axiom check
  fails, pinned file SHA mismatches) is a material event: mints an
  MN-VRF with `build_result = failure`, sets `verification_status
  = failed` (§4.5).
- **§4.5** — new bullet: a transient infrastructure error is not a
  verification failure; if infrastructure errors persist, the
  latest-run pointer (`lean-test/runs/latest.json`) shows `ERROR`,
  and the prototype footer must surface that the last re-run did
  not complete — a page must never show a green "verified"
  indicator on the strength of a stale successful run while the
  latest re-run is `ERROR`.
- **Model/prototype surfacing:** the generator now writes a
  "Latest Lean verification re-run: <strong>RESULT</strong> — run
  file (date)" line into the footer from `latest.json`, and the
  suite's new R9 checks it matches (see Part 3).

**Correction to a Cycle 3 record (found while implementing R9):**
the Cycle 3 §0 entry says `latest.json` holds `{run_file,
run_finished_utc, result, verify_file_sha256,
run_record_sha256}`. That was overstated: the Cycle 3 pipeline
added `run_record_file` to the in-memory dict only *after*
writing, so the stored file contained **no file name at all**
(R9's first run proved it — footer showed "unknown"), and
`run_record_sha256` is a post-write value (the hash of the stored
file) that can never be inside the file itself. Cycle 4 fixes the
first half: `write_record()` now injects `run_file` before
serialising, so the stored run record and `latest.json` both
carry it (**VERIFIED** — latest.json now reads
`run_file: run-20261205T211733519042Z.json`). The
`run_record_sha256` wording in the Cycle 3 §0 entry remains a
shorthand, corrected here rather than by rewriting history.

## Part 2 — Lean pipeline v3 (Job 1b/1c)

`lean-test/verify_pipeline.py` — Cycle 4 (Step 2, v3):

- **Failure/infra split:** `classify_result(failures,
  infra_failures)` is a pure function returning
  (`result`, `result_kind`): genuine failure → ("FAIL",
  "verification_failure"); infrastructure-only → ("ERROR",
  "infrastructure_error"); pipeline error only → ("ERROR",
  "pipeline_error"); none → ("PASS", "pass"). A genuine failure
  outranks an infra error. Timeouts in all three Lean steps now
  record via `check_infra()`; the outer exception handler
  classifies `TimeoutExpired` / `FileNotFoundError` / `OSError`
  as infra, anything else as a pipeline error. The last-resort
  crash handler now writes result `ERROR` (was `FAIL` — a crash
  is not a verification failure). Run records carry
  `result_kind` + `infra_failures`.
- **Test.lean axiom map (Job 1b):** KEPT `by decide` (safer option
  — no Test.lean change, no pin change; the [propext] is honest
  and now documented with a reason per declaration). The Cycle 2
  comment was **wrong** and is corrected: [propext] on
  `three_dvd_twelve` comes from Nat's Decidable instance for (∣)
  (`decidable_of_iff`), NOT from `of_decide_eq_true`. Probe
  evidence (**EXACTLY VERIFIED** — Lean run, exit 0,
  `/tmp/probe_axioms.lean`, 5 Dec 2026): `decide` on 3 ∣ 12 →
  [propext]; `decide` on a plain Nat equality → []; explicit
  ⟨4, rfl⟩ → []; `of_decide_eq_true` → []. A new subset gate
  `test_axioms_within_allowed` runs alongside the exact-match
  check, and `TEST_AXIOM_REASONS` is recorded in the run record.
- **File pins (Job 1c):** model `environment.verify_file` is now
  the repo-relative path
  `lean-test/leantest/Leantest/VerifyClassics.lean` (was a
  workspace-relative path) and `test_file` is added symmetrically
  (`lean-test/Test.lean`); the pipeline reads both from the model
  (single source of truth, no hardcoding) and checks both paths
  resolve — `verify_file_path_resolves` + `test_file_path_resolves`
  both PASS.
- **Unit tests:** 6 new tests for `classify_result()` + axiom-reason
  coverage — **29 tests total, all passing** (was 23; the backlog's
  old "22" was a count error, corrected here and in the backlog).

## Part 3 — Generated-HTML suite hardened (Job 1b)

`model/test_prototype.py` — relabelled accurately as a
**generated-HTML code/data suite**, NOT a rendered-page suite
(it cannot see 390px layout or browser rendering; that is
MN-BL-03, blocked). R5/R6/R6b relabelled as code-presence checks.

- **R8 fixed (was a false-pass):** POS and LEVELS visit arrays
  are now actually parsed (POS entries via regex, LEVELS `visit:`
  arrays collected) instead of substring search.
- **R3:** edge count derived from the model (no hardcoded 8);
  short-edge guard added. **Defect found by this cycle's own
  break test:** the first guard fixed the `any()` but the
  `unresolved` comprehension itself still indexed `e[1]` —
  a truncated edge crashed the suite with `IndexError`, caught
  as `suite_error`. Fixed properly with an `edge_endpoints()`
  helper (missing element → `None`, fails R3 as unresolved, never
  crashes). Re-tested: truncated edge now FAILs R3 + R3b cleanly.
- **R2** case-insensitive. **R4** `next(..., None)` guard (no
  StopIteration). **extract_js_array** guards JSONDecodeError.
  Whole suite wrapped so any unexpected exception fails with a
  named `suite_error` check, never a traceback.
- **New R9:** footer must surface the latest Lean re-run from
  `lean-test/runs/latest.json` (result + run file); a tampered
  footer result FAILs R9 (proven by break test B4).
- **Step-13 wiring (`build_prototype.py`):** the generator now
  writes to `generated-prototype-v8.html.tmp`, runs the suite on
  the temp file, and only `os.replace()`s it into place on PASS.
  A failure removes the temp file and leaves the previous shipped
  output untouched — **proven live** this cycle: the first v8
  attempt failed R9 (the `run_file` gap in Part 1), the temp file
  was removed, no v8 shipped, v7's SHA unchanged
  (`69b97e71…c8c0a10`). CI / pre-commit wiring is a future item
  (new MN-BL-13), not claimed done.

## Part 4 — MN-BL-04 + MN-BL-05 (Job 2)

All sources below were re-verified live by Muse in this cycle
before being added; nothing was taken on Gemini's word alone.

### MN-BL-04 — sum 1..n (MN-THM-000003): done

Status sources **2 → 4 parties** (test_model.py T3 passes):

- **MN-SRC-000013 — Levin** (VERIFIED): Oscar Levin, Discrete
  Mathematics: An Open Introduction, 4th edition, §4.3
  "Polynomial Sequences", subsection "Summing Arithmetic
  Sequences: Reverse and Add",
  https://discrete.openmathbooks.org/dmoi4/sec_seq-polynomial.html
  — fetched live 5 Dec 2026: "the triangular numbers, the sum of
  the first n positive integers, have closed formula T_n =
  n(n+1)/2"; reverse-and-add derives "2T_n = n(n+1). Solving for
  T_n gives us, T_n = n(n+1)/2, as expected." A proof, not just a
  statement.
- **MN-SRC-000014 — OpenStax** (VERIFIED): Strang & Herman,
  Calculus Volume 1 (OpenStax, 2016), §5.1,
  https://openstax.org/books/calculus-volume-1/pages/5-1-approximating-areas
  — fetched live 5 Dec 2026: "Rule: Sums and Powers of Integers —
  1. The sum of n integers is given by ∑i=1..n i = 1+2+⋯+n =
  n(n+1)/2." Statement only, recorded as such.
- Author/edition attributions (Levin; Strang & Herman, 2016) are
  **REPORTED** — as cited in the Cycle 4 brief, not shown on the
  fetched page excerpts; recorded that way in the source records.
- Theorem revision_history v2; `status_sources_note` rewritten
  (4 parties, Levin proves / OpenStax states).

### MN-BL-05 — history claims: done, with one limit kept

- **Joyce I.47 + I.48 (MN-SRC-000002/000003)** (VERIFIED):
  moved to the canonical aleph0.clarku.edu URLs and fetched live
  5 Dec 2026; both statements verified verbatim. The Proclus
  nuance is recorded in MN-THM-000004's author note (revision
  v2): I.47 is "often called the Pythagorean theorem, called so
  by Proclus and others centuries after Pythagoras"; per Proclus
  the specific proof in the Elements is Euclid's own; the
  relation was known to Old Babylonians ca. 1900–1600 BCE
  (Plimpton 322). Pythagorean attribution is traditional/via
  Proclus, not Pythagoras's own proof.
- **Aristotle I.23, Jenkinson translation (MN-SRC-000015)**
  (VERIFIED): http://www.logoslibrary.org/aristotle/prior/123.html
  fetched live 5 Dec 2026 — "Translated by A. J. Jenkinson, Book
  I, Chapter 23"; quote verified verbatim: "e.g. that the
  diagonal of the square is incommensurate with the side, because
  odd numbers are equal to evens if it is supposed to be
  commensurate." Nuance recorded: Aristotle is the earliest
  surviving textual witness citing an already-known odd/even
  reductio, NOT its discoverer/author; c. 350 BCE is a standard
  scholarly date estimate, not stated in the text. Bekker numbers
  41a23–30 were NOT displayed on the fetched page — not claimed
  as verified from that fetch. Added to MN-THM-000002's
  `publication_reference` (revision v2); status sources
  unchanged (Jenkinson is the same witness as MN-SRC-000004, a
  different translation — not a new independent party).
- **Book X Appendix 27 (MN-SRC-000005)** stays **REPORTED**
  (secondary-source-only): secondary literature (Sangalli,
  Pythagoras' Revenge, 2009; arXiv:2501.08708) reports Heiberg
  relegated it to Appendix 27, but Heath Vol. 3 was NOT read
  verbatim (**NOT ACCESSIBLE** — Internet Archive could not be
  browsed directly) and a live fetch of Joyce's Book X contents
  page could not confirm that Book X ends at Prop. X.115
  (**FAILED** — fetch inconclusive, not a refutation). Recorded
  in the source record and in audit §26, not hidden.

### Gemini claims — live-check results

No Gemini claim added to the model failed its live check. One
Gemini claim was **corrected, not failed**: the Cycle 2 comment
that propext enters via `of_decide_eq_true` — probe-verified
false (see Part 2). One Gemini claim stayed **REPORTED** rather
than VERIFIED: the Appendix 27 / Heiberg relegation (secondary
sources only, see above). Gemini's item-number error (merge is
MN-BL-02 + MN-BL-03, not MN-BL-03 + MN-BL-06) is noted, not
acted on.

## Part 5 — Build v8 + test results

- **Pipeline (v3):** PASS — 20 checks, 0 failures. Run record
  `lean-test/runs/run-20261205T211733519042Z.json`
  (SHA-256 `0acccf9814b4…`), result PASS / kind `pass`;
  VerifyClassics exit 0 (69.2s, warm cache), all five
  declarations exactly [propext, Classical.choice, Quot.sound];
  Test.lean exit 0, axioms as expected + within allowed.
  (First v3 run: PASS 20/20, run-20261205T211547917617Z.json,
  SHA-256 `ac1121886f09…`, VerifyClassics 244.6s cold.)
  A second pipeline run was needed after the `run_file` fix in
  Part 1 — no MN-VRF minted (routine re-run, same outcome, spec
  §3.6 reserve policy).
- **Prototype v8:** generated ONLY via `build_prototype.py`.
  75,028 bytes, SHA-256
  `aa1d74c80819fdd8d0ca5e11af86fba88f2ce5a96d429b16967cb3f26ef50db4`.
  It IS a version bump (not byte-identical to v7): the footer now
  carries the latest-run line —
  "Latest Lean verification re-run: **PASS** —
  run-20261205T211733519042Z.json (5 Dec 2026)". Model counts
  unchanged (4 theorems, 12 proofs, 8 edges, 5 formal proofs,
  6 verification runs). 0 "NQE" / "Theorem 8.7" / "Jensen" / "8.7"
  strings. Generator re-run after the R3 fix: byte-identical v8
  (`cmp` clean), so the shipped v8 was produced and tested by the
  final suite version.
- **Suites on v8:** `test_prototype.py` ALL CHECKS PASS (R0–R9);
  `test_model.py` ALL TESTS PASS (T1–T8); `query_model.py`
  QUERY OK (4 theorems, 8 edges, 1 theorem→theorem);
  `test_verify_pipeline.py` 29 tests, ALL PASS.
- **Deliberate-break tests (all on temp copies, deleted):**
  B1 MN id deleted → FAILs R1 + R4, exit 1; B2 wrapping rule
  removed → FAILs R6; B3 POS entry removed → FAILs R8 (proves
  the parse, not the old substring check); B4 footer result
  tampered → FAILs R9; B5 truncated edge → FAILs R3 + R3b
  (after the `edge_endpoints()` fix; first attempt exposed the
  IndexError crash path — see Part 3). No traceback in any case.
  One break-test attempt (B5 first try) was a no-op because the
  replacement string did not match the rendered edge — the
  attempt was re-done with the exact rendered string, not counted
  as a pass.

## Part 6 — Log / backlog accuracy fixes

- `cycle-03-log.md`: confirmation commit `d3377687` added
  (hash verified live via `list_commits` 5 Dec 2026 — the log
  had omitted it).
- `backlog.md`: header corrected (spec amendments recorded in §0;
  Directive v2.0 named as the standing mission; v2.0 acceptance
  statuses + evidence labels defined); MN-BL-01 Cycle 4 update
  (pipeline v3); MN-BL-02 relabelled as a generated-HTML code/data
  suite (not rendered-page); MN-BL-04 + MN-BL-05 → done;
  MN-BL-12 count corrected 22 → 23 (Cycle 2) → 29 (Cycle 4);
  MN-BL-09 blockers note (MN-BL-04/05 done, human review still
  outstanding — completion does NOT admit FTA); new MN-BL-13
  (CI / pre-commit wiring, todo, future).
- `model/README.md`: sum counts 2 → 4 parties; gaps marked
  resolved (Cycle 4); v8 build entry added.

## Defects found and fixed in this cycle

1. Cycle 3 `latest.json` carried no run file name (R9 exposed
   it) — fixed in `write_record()` (Part 1).
2. Cycle 2 Test.lean comment blamed `of_decide_eq_true` for
   [propext] — probe-verified wrong, comment + reasons corrected
   (Part 2).
3. R8 was a false-pass (substring search) — now parses POS +
   LEVELS visit arrays (Part 3).
4. R3 short-edge crash path (`IndexError` in the `unresolved`
   comprehension) — fixed with `edge_endpoints()` (Part 3).
5. Step-13 wiring left a broken output on disk as if shipped —
   temp-file + ship-on-PASS only (Part 3).

## Security findings

None. No secrets, credentials, keys or webhook URLs touched or
added. No new dependencies. No external submissions. Repo stays
private.

## Limitations (stated, not hidden)

- **No independent verification of Cycle 4 yet.** Everything
  above is Muse's own checking; Gemini's Cycle 5 challenge is
  the independent review and has not run. Per Directive v2.0,
  this log does not claim independent verification.
- **390px live check still untested** (MN-BL-03, blocked —
  needs a parent browser task; tested at 886px screenshots
  only). Never claim 390px.
- **MN-BL-11** (independent-party Lean re-run) still
  outstanding — every Lean run so far was on this machine.
- Appendix 27 claim is REPORTED, not VERIFIED (Part 4).
- Author/edition attributions for Levin / Strang & Herman are
  REPORTED, not VERIFIED from the fetched pages (Part 4).
- The v8 artifact is generated on disk only — NOT deployed
  publicly (needs Jake's separate approval; the live artifact
  is still v7).

## Repo version / commit(s)

- Baseline head (verified live): `d3377687` (Cycle 3 confirmation).
- Cycle 4 push — CONFIRMED LIVE 5 Dec 2026 ~9:35pm UTC: commit
  `956a24059b5106c1d57429b9bef26385d787b126` — "MATHNET Cycle 4:
  Gemini Cycle 3 challenge fixes + MN-BL-04/05 sources +
  prototype v8 (Directive v2.0)", 14 files, all pushed blob SHAs
  verified live against local files (spec `846c1d17…`, backlog
  `76e8a07f…`, cycle-03 log `d5a5939f…`, cycle-04 log `db7928d5…`,
  audit `bd1c5b0f…`, README `9f792f72…`, directive v2.0
  `b1b06eff…`, model README `22ccf18e…`, model `c10cc9bc…`,
  test_prototype `478c3efa…`, build_prototype `6a55ecf3…`, v8
  `c481f235…`, verify_pipeline `1c157b21…`,
  test_verify_pipeline `20d03bf8…`). Sync base confirmed before
  pushing (remote head was `d3377687`; all 11 previously-pushed
  paths matched their last-synced blobs). Nothing from
  `lean-test/leantest/.git` touched; no `.lake/` content pushed.
  Run records in `lean-test/runs/` not pushed (local working logs).
  £0, nothing published publicly, nothing deleted. See audit §26.4.

## For Gemini — Cycle 5 challenge (complementary, non-duplicate)

Muse's Cycle 4 work above is the thing to challenge; Gemini must
NOT redo it (no re-verification of the same sources, no second
implementation of the same fixes). Instead, Gemini's Cycle 5
assignment is the next highest-value v2.0 item — **verification /
test integrity first**: audit the *test suites themselves* for
blind spots Muse's break tests did not cover — (a) `test_model.py`
T1–T8: what model corruption would still pass (e.g. a wrong
`status_sources` party, a silently dropped revision, a
publication_reference pointing at a non-source)? (b) the
pipeline's `ERROR` vs `FAIL` split: construct a real timeout and
a real axiom failure and confirm the record kinds + no MN-VRF
flap; (c) R9's failure mode: if `latest.json` is ERROR, does the
footer surface it and does anything downstream still claim
"verified"? Report PASS WITH CHANGES / FAIL per item with file
+ line evidence. After that, the following cycle takes
MN-BL-06/07/08 (Mathlib doc URLs, unmodelled dependencies,
accessibility) with the 390px MN-BL-03 check and CI (MN-BL-13)
in the same browser/CI pass where possible.

## Next task (after Cycle 4)

Cycle 5 per "For Gemini" above (Gemini challenges Cycle 4 +
test-suite blind-spot audit), then MN-BL-06/07/08, MN-BL-03
(390px, parent browser task), MN-BL-13 (CI). MN-BL-09 (5th
theorem, FTA) stays deferred pending human review.

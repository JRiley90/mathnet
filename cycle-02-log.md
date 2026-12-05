# MATHNET — Cycle 2 Development Log

**Cycle:** 2 (Autonomous Evolution Directive, Master Directive 5 Dec 2026)
**Date:** 5 Dec 2026, ~8:20–8:45pm UTC
**Operator:** Muse (Banzai), coordinator. Gemini challenge: Cycle 1
reply received ("Mathnet Review Challenge" chat) — overall
PASS WITH CHANGES, 8 required changes; all 8 are addressed below.
**Spend:** £0. Nothing published, nothing shared externally, nothing sold.
Frozen spec NOT amended. No new theorem added (MN-BL-09 deferred).
NQE 8.7 NOT re-added (quarantined).

## Baseline re-verified (Phase A — actual checks, not assumed)

- **Model:** `model/mathnet-model-v1.json` valid JSON; 4 theorems,
  12 proofs, 5 formal proofs, 6 verification runs, 8 dependencies,
  12 sources. `python3 test_model.py` — ALL TESTS PASS (T1–T8);
  `python3 query_model.py` — QUERY OK. One model change this cycle:
  `environment.test_file_sha256` added (see item 3 below);
  `model_version` stays 1 — no MN- record changed, and
  `build_prototype.py` does not read `model_version` or
  `environment`, so the prototype output is unaffected (v7 SHA
  re-checked, unchanged).
- **Prototype v7:** 74,724 bytes, SHA-256
  `69b97e71a51bb2ad64db25753668a2843848e8cd54afa282919a250abc8c0a10`
  (re-checked this cycle, unchanged). No regeneration: no Cycle 2
  change affects the prototype, so there is no build v8.
- **Lean:** VerifyClassics.lean SHA-256
  `ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf`
  (matches model pinned value, unchanged). Lean 4.36.0, Mathlib rev
  `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
- **GitHub:** private repo `JRiley90/mathnet`, head `90d5c6f1`
  (Cycle 1 confirmation), verified live via the GitHub connector
  `list_commits` before pushing. Repo stays private.

## Gemini's 8 required changes — what was done

All 8 were implemented, except where noted as a reasoned partial
rejection. Every Gemini claim was verified against the actual files
on disk with grep/read — never against a file-viewer search.

### 1. Harden the axiom parser — DONE
`parse_axioms(stdout, stderr)` is now a pure function in
`verify_pipeline.py`: rejects duplicate declarations (both
`depends on axioms` and `does not depend on any axioms` forms),
parses the zero-axiom form as `[]`, checks axiom sets
order-independently against {propext, Classical.choice,
Quot.sound}, forbids sorryAx / Lean.ofReduceBool /
Lean.trustCompiler / any custom axiom, asserts
`set(axioms.keys()) == set(EXPECTED_DECLS)`, and fails on
sorry/error text in stderr.

### 2. Parser unit tests — DONE
New `lean-test/test_verify_pipeline.py`: 23 tests, all passing.
Fixtures: wrapped output, reordered axiom lists, zero-axiom form,
sorryAx, custom axioms, Lean.ofReduceBool, Lean.trustCompiler,
duplicates (both forms), extra/missing declarations, stderr
sorry/error, empty stdout, block comments (incl. nested),
"--" inside string literals, boundary derivation, run-filename
uniqueness, and the Test.lean expected-axiom map (see "Problems
discovered").

### 3. Pin toolchain / Mathlib / Test.lean SHA; dynamic boundary — DONE
The model DOES pin `lean_toolchain` ("4.36.0") and `mathlib_rev`
("fc4f59e577feb1a4956671bc04ac18aaaf8cd842") — the pipeline now
checks the `lean-toolchain` file
("leanprover/lean4:v4.36.0") and the manifest Mathlib rev against
them. The model did NOT pin `test_file_sha256`, so it was added
to `environment` as a new pin (Test.lean SHA-256
`6aba60dad63505614c2eb0abfdb2f24d1fb4f2edda94a11206a6536cb3c71e9a`,
measured, not invented). This is a manifest extension, not a spec
amendment: no pinned value changed, no MN- record changed,
`model_version` stays 1, and `test_model.py` does not validate
`environment` (grep: no "environment" reference in it). The
BOUNDARY is now derived from the model's
`environment.verification_boundary` verbatim — "Mathlib v4.36.0"
is no longer hardcoded in the pipeline.

### 4. Fix strip_comments + Test.lean checks — DONE
`strip_comments()` is a scanner: nested `/- ... -/` block
comments, `--` line comments, and `"..."` string literals
(with escapes) preserved verbatim, so "--" inside a string is
not treated as a comment. Test.lean is now checked like
VerifyClassics.lean: sorry/sorryAx in stripped code, plus a
`#print axioms` probe run on a temp copy (temp file deleted
afterwards), with its stdout/stderr recorded in the run record.
The "independent re-run" wording is removed from the pipeline
comment — the step is now labelled "LOCAL re-run".

### 5. FAIL records on startup errors; --timeout; collision-safe names — DONE
`main()` wraps startup/subprocess work so any exception adds a
`pipeline_error` check and still writes a FAIL run record; a
last-resort handler in `__main__` writes a minimal FAIL record
if `main()` itself crashes. `--timeout` now applies to the
Test.lean run and the axiom probe too (was hardcoded 180s).
Run filenames use microsecond stamps plus a collision counter
(`run-<stamp>.json`, counter appended only on collision).

### 6. MN-VRF vs standalone-log policy — DONE (with a recorded tension)
Resolved against the frozen spec as follows. The spec as written
says a re-run creates a new MN-VRF record (§3.6: "a re-run
creates a new MN-VRF record"; §4.5: a failed run creates an
MN-VRF record). Minting 5 new MN-VRF records per routine
pipeline re-run (one per formal proof, same version, same
environment) would inflate the verification count without adding
evidence, and would change model counts + the prototype footer
on every routine run. Cycle 2 policy, adopted as a documented
operational interpretation: **MN-VRF minting is reserved for
material events** — new theorem, changed Lean file SHA,
toolchain/Mathlib upgrade, independent re-run — and routine
re-runs are logged as standalone run records in
`lean-test/runs/`, pointed to by `lean-test/runs/latest.json`
(updated by the pipeline on every run; it now points at the
Cycle 2 PASS record). **RESOLVED 5 Dec 2026 ~8:45pm (Cycle 3):**
Jake authorised the amendment ("do what you suggest best",
~8:43pm); spec §§3.6/4.5 were amended in place and a dated entry
added to the §0 scope-change log. The reserve policy is now
spec-compliant as amended. The model-field variant of the pointer
(`environment.latest_verification_run`) was REJECTED: the
pipeline must never mutate the model (spec §3.6 immutable
versions), and a hand-maintained pointer would go stale after
the next run. `latest.json` is the pointer; MN-VRF-000001–
000006 remain the records of the material 5 Dec runs.

### 7. Log/backlog inaccuracies — DONE
- **d25e9e52 paradox — resolved, no paradox.** Verified live via
  the GitHub connector at both refs: `cycle-01-log.md` at
  `d25e9e52` contains no `d25e9e52` string and ends "Cycle 1 push:
  see audit §23.4 (commit SHA to be recorded there after the push
  is verified live)"; audit §23.4 at `d25e9e52` reads "PENDING
  (commit SHA to be recorded here after verification)". The hash
  first appears in confirmation commit
  `90d5c6f11050ddbdd6de4be6e20ce9a1f458c547`. A committed file
  never contained its own hash. Correction section appended to
  `cycle-01-log.md`.
- **NQE wording** — backlog + audit §23.1 corrected to Gemini's
  tightening: "0 mentions in prototype HTML and theorem/proof
  records; 1 exclusion notice in model.scope_note". (The Cycle 1
  log's own wording was already in that form.)
- **"Independent re-run"** removed from the pipeline comment
  (item 4 above).
- **Independent-party re-run moved Rejected → Blocked** in the
  backlog as new item MN-BL-11.
- **Hooks verified:** global `core.hooksPath` unset; all 9
  `.lake/packages/*/.git/hooks/` hold 0 non-sample hooks;
  `lean-test/leantest/.git/hooks/` holds samples only (re-checked).
- **Run 1's 6th failure** accounted for: `axioms_all_five_present`
  (`found=0`) — the same parser bug, not a separate defect
  (see "Problems discovered").

### 8. Backlog dependencies + MN-BL-09 — DONE
- MN-BL-04 (sum theorem thin source) and MN-BL-05
  (Gemini-sourced history claims) are now explicit blockers on
  MN-BL-09 (both in MN-BL-04/05 entries and in MN-BL-09's
  Dependencies).
- "Euclid's proof of the infinitude of primes in a second form"
  REMOVED as an MN-BL-09 candidate: infinitude of primes is
  already MN-THM-000001 / Nat.infinite_setOfPred_prime — a second
  proof would be a new MN-PRF record, not a new MN-THM.
- **Fundamental Theorem of Arithmetic promoted to PRIMARY
  MN-BL-09 candidate**, because it is unique prime factorisation
  and directly closes the unmodelled dependency on MN-PRF-000006
  (√2) flagged in MN-BL-07 — that link is now recorded
  explicitly in MN-BL-09.
- **Item-number error fixed in my own notes:** the merge
  suggestion is MN-BL-02 (rendered-page test suite) + MN-BL-03
  (390px live check), NOT MN-BL-03 + MN-BL-06 (that was an
  item-number error in Gemini's reply). Recorded on MN-BL-03.
- **Parser unit tests added to the backlog** as MN-BL-12
  (status: done, Cycle 2).

## Browser assertions — verified on disk (Gemini was right)

The browser agent that read Gemini's reply claimed three Gemini
assertions were unverifiable in the files. All three ARE in
`verify_pipeline.py` on disk (verified by grep/read this cycle):
the `lean-toolchain` / `lake-manifest.json` reads in `main()`,
the check name `axioms_all_five_present`, and the comment
`# --- 6. Core-Lean smoke test (Test.lean, independent re-run) ---`
(now reworded in v2). The browser's file-viewer search was wrong,
not Gemini. Lesson recorded: verify Gemini claims against the
actual files on disk, never against a file-viewer search.

## Tests run + results (Phase E)

- **Unit tests:** `python3 test_verify_pipeline.py` — 23 tests,
  ALL PASS (0.003s).
- **Pipeline run 1 (Cycle 2 v2, 8:38pm UTC):** FAIL — 16 checks,
  1 failure: `test_axioms_parse` — "forbidden/custom axioms for
  'three_dvd_twelve': ['propext'] (allowed: [])". The pipeline
  caught a real error in Cycle 2's own expectation: I had assumed
  all four Test.lean theorems depend on no axioms, but
  `three_dvd_twelve` (`by decide`) depends on [propext] — verified
  live by a direct `lean` probe (see "Problems discovered").
  Record kept: `lean-test/runs/run-20261205T203859150888Z.json`
  (SHA-256 `3fa26149d40ac412b9970c2f54e77e7e26be4a224e10937b108055f574ed8f2e`;
  FAIL, not deleted).
- **Fix:** per-decl expected axiom map `TEST_EXPECTED_AXIOMS`
  (three_dvd_twelve: [propext], the other three: []), checked
  order-independently; new unit test for that map.
- **Pipeline run 2 (Cycle 2 v2, 8:39pm UTC):** PASS — 17 checks,
  0 failures. VerifyClassics exit 0 (7.2s), all five axioms exactly
  [propext, Classical.choice, Quot.sound], Test.lean exit 0 (0.9s),
  Test.lean axioms match the expected map, all four SHA pins match
  the model, boundary taken from the model. Record:
  `lean-test/runs/run-20261205T203931772472Z.json`, SHA-256
  `8602e2a2096e03812f12af4d254c6aca444138555786860e3a1d8ba551ae7756`;
  `lean-test/runs/latest.json` points at it (verified identical).
- **Regression checks:** `python3 test_model.py` — ALL TESTS PASS;
  `python3 query_model.py` — QUERY OK; v7 SHA re-checked,
  unchanged (`69b97e71…c8c0a10`); 0 NQE/Jensen/8.7 in v7.

## Mathematical results verified

- The four classical theorems' Dimension-3 claim was re-checked by
  an actual Lean run this cycle (VerifyClassics exit 0, five
  `#print axioms` lines, standard axiom closure only, no sorryAx),
  plus the Test.lean smoke test with its axioms now correctly
  recorded (three_dvd_twelve: propext; the rest: none).
- No new theorem added; no theorem statement, author, date or
  source changed. No verification log, citation or hash invented —
  every hash/SHA in this log is a measured value from this cycle.

## Problems discovered

- **My own wrong assumption, caught by the pipeline:**
  I assumed all four Test.lean theorems were axiom-free. Live
  probe (`lean` on a temp copy with `#print axioms`, 5 Dec 2026)
  shows: two_plus_two — no axioms; three_dvd_twelve — [propext];
  add_comm_example — no axioms; sum_first_three — no axioms.
  The `decide` tactic's proof goes through `of_decide_eq_true`,
  which uses propext. The Cycle 2 run 1 FAIL was honest and
  correct; the expectation was fixed, not the parser. This is
  the hardened pipeline working as designed.
- **Run 1 (Cycle 1) 6th failure accounted for** (see item 7):
  `axioms_all_five_present` found=0, same parser bug.
- **MN-VRF policy tension** (item 6): the reserve-minting policy
  conflicts with spec §3.6/§4.5 as written — RESOLVED Cycle 3
  (5 Dec 2026 ~8:45pm): Jake authorised the spec amendment
  ("do what you suggest best"); §§3.6/4.5 amended in place, §0
  entry added. Not papered over — the amendment is the fix.

## Improvements rejected (this cycle)

- **Model-field `latest_verification_run` pointer** — rejected
  (item 6): the pipeline must never mutate the model, and a
  hand-maintained pointer goes stale. `latest.json` is the pointer.
- **Minting an MN-VRF per routine run** — rejected (item 6):
  inflates verification counts without new evidence; reserved for
  material events per the Cycle 2 policy (spec amendment RESOLVED
  Cycle 3, 5 Dec 2026 ~8:45pm).

## Outstanding blockers

- MN-BL-03 (390px live check) — parent browser task. Never
  claimed as done.
- MN-BL-11 (independent-party Lean re-run) — needs a genuinely
  independent party.
- MN-VRF policy spec amendment — RESOLVED Cycle 3 (5 Dec 2026 ~8:45pm, Jake authorised; spec §§3.6/4.5 amended in place).
- No automated rendered-page test suite yet (MN-BL-02, next priority).

## Next priority

MN-BL-02 — automated rendered-page test suite (Step 3a), then
MN-BL-03 (390px live check, parent browser task). Gemini should
independently challenge in Cycle 3: the MN-VRF reserve policy
vs spec §3.6/§4.5 (is the reserve policy acceptable, or must
routine runs mint MN-VRFs?); the per-decl Test.lean axiom map
(is [propext] for `decide` the right recorded expectation, or
should Test.lean avoid `decide`?); and whether the
`test_file_sha256` pin belongs in the model environment or in a
separate environment manifest.

## Repo version / commit(s)

- Baseline head (verified live): `90d5c6f1` (Cycle 1 confirmation).
- Cycle 2 push — CONFIRMED LIVE 5 Dec 2026 ~8:45pm UTC: commit
  `56e32fe361d4bdf3158e24589cf72d6f12c04153` — "MATHNET Cycle 2:
  Gemini Cycle 1 challenge — hardened Lean pipeline v2 + unit
  tests + backlog + audit §24", 11 files, all pushed blob SHAs
  verified live against local files. See audit §24.4.

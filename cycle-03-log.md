# MATHNET — Cycle 3 Development Log

**Cycle:** 3 (Autonomous Evolution Directive, Master Directive 5 Dec 2026)
**Date:** 5 Dec 2026, ~8:45–9:05pm UTC
**Operator:** Muse (Banzai), coordinator. Gemini challenge: Cycle 2
challenge not yet run in this cycle — see "For Gemini" below.
**Spend:** £0. Nothing published, nothing shared externally, nothing sold.
Spec amended ONLY as authorised below (§§3.6/4.5 + §0 entry); no other
spec rule changed. No new theorem added (MN-BL-09 deferred).
NQE 8.7 NOT re-added (quarantined).

## Part 1 — Spec amendment (Jake's decision, authorised)

Jake was asked: amend the spec to allow the reserve MN-VRF policy, or
keep the spec as written and mint a record per run. He replied
"Do what you suggest best" (5 Dec 2026 ~8:43pm). Recommendation
authorised: **AMEND the spec** — minting a formal MN-VRF record for
every routine Lean re-run would inflate model counts, change the
prototype footer and force a model version bump on every run, without
adding evidence; reserving MN-VRFs for material events plus a
`latest_verification_run` pointer is the sound, standard approach.

### Old wording → new wording (in place, §3.6 and §4.5)

**§3.6 "What counts as a change" — old:**
> A verification run itself is never edited; a re-run creates a new
> `MN-VRF` record.

**§3.6 — new:**
> A verification run itself is never edited; a re-run creates a new
> record. A **routine re-run** — same formal-proof version, same
> pinned environment, same outcome as the latest `MN-VRF` record
> for that formal proof — is recorded as a standalone run record
> in `lean-test/runs/`, pointed to by `lean-test/runs/latest.json`
> (which holds `{run_file, run_finished_utc, result,
> verify_file_sha256, run_record_sha256}`), and does **not** mint a
> new `MN-VRF` record. A new `MN-VRF` record is minted **only for
> a material event**: a new theorem, a changed Lean file SHA, a
> toolchain/Mathlib upgrade, an independent re-run, or a run that
> changes a formal proof's `verification_status` (including a
> failure). (Amended 5 Dec 2026 — see §0 scope-change log.)

**§4.5 Failure handling, first bullet — old:**
> A failed run creates an `MN-VRF` record (`build_result =
> failure`) with the full log, and sets the formal proof's
> `verification_status = failed`.

**§4.5 — new:** the same sentence, plus: "A failure is a material
event under §3.6 — it changes the formal proof's
`verification_status` — so it always mints an `MN-VRF`; only a
routine re-run that passes with no change in file, environment or
status is logged as a standalone run record instead (see §3.6).
(Amended 5 Dec 2026 — see §0 scope-change log.)"

The failure case is deliberately kept minting an `MN-VRF`: a
failure changes `verification_status`, so it is a material event
by the §3.6 definition, and §4.5's original rule is preserved in
substance. Only a routine re-run that *passes* with nothing
changed is logged standalone. No other spec rule was changed —
§3.2.5's `MN-VRF` table still describes the record type; it now
reads in light of §3.6 (an `MN-VRF` is a *material* execution;
routine executions are standalone records). No `MN-VRF` was
minted for this amendment itself (not a verification event).

**§0 scope-change log:** new dated entry added, 5 Dec 2026
~8:45pm, recording the decision, the authorisation ("do what you
suggest best", ~8:43pm), the old vs new rule, the reason, and
that no `MN-VRF` was minted for the amendment. This satisfies
§10 (changes after the freeze require a dated §0 entry).

**Records updated:** `cycle-02-log.md` §6, "Problems discovered"
and "Outstanding blockers" now read RESOLVED (Cycle 3,
5 Dec 2026 ~8:45pm) instead of open/pending; `backlog.md`
MN-BL-01 likewise. Audit §24.3/§24.4 tension is resolved by
this amendment (recorded in audit §25).

## Part 2 — Baseline re-verified (Phase A)

- **Model:** `model/mathnet-model-v1.json` valid JSON; 4 theorems,
  12 proofs, 5 formal proofs, 6 verification runs, 8 dependencies,
  12 sources. `python3 test_model.py` — ALL TESTS PASS (T1–T8);
  `python3 query_model.py` — QUERY OK. No model change this cycle.
- **Prototype v7:** 74,724 bytes, SHA-256
  `69b97e71a51bb2ad64db25753668a2843848e8cd54afa282919a250abc8c0a10`
  (re-checked this cycle, unchanged — including after the
  generator was re-run with the MN-BL-02 wiring; the re-run
  produced a byte-identical file, see "Tests run").
- **Lean:** VerifyClassics.lean SHA-256 unchanged
  (`ad407d7b…c8bbf`, matches model pin). No Lean run was needed
  this cycle — no Lean file, toolchain or environment changed.
- **GitHub:** private repo `JRiley90/mathnet`, head `6c61c10a`
  (Cycle 2 confirmation), verified live via the GitHub connector
  before pushing. Repo stays private.

## Part 2 — What changed (Phase D — implemented)

**MN-BL-02 — Automated rendered-page test suite (Step 3a).**

- New file: `model/test_prototype.py` (stdlib only, no Node
  needed). Tests the HTML users actually see against the model:
  R0 PROOFS/CONCEPTS/EDGES parse as JSON; R1 exactly 4 theorems
  with MN- IDs matching the model; R2 0 "NQE" / "Theorem 8.7" /
  "Jensen" strings; R3 8 edges, all endpoints resolving to a
  theorem legacy id or concept id, theorem→theorem edge
  sqrt2 → pythagoras present, count matches the model; R4
  evidence 5 rows per proof, labels = the 5 dimension labels,
  values in {present, absent, unknown}, values matching the model
  main proof's evidence for that theorem; R5 back-nav +
  scroll-restoration code present (11 needles: detailOrigin,
  openDetail(id, origin), dynamic back label, showView
  (detailOrigin), detailReturnScroll / detailReturnLevel /
  backFromDetail); R6 wrapping CSS present (`.term pre`:
  white-space:pre-wrap, overflow-wrap:anywhere,
  word-break:break-word; `td.note`: overflow-wrap:anywhere,
  word-break:break-word); R7 footer model counts match the model
  (4 theorems, 12 proof records, 8 edges (1 theorem→theorem),
  5 formal proofs, 6 verification runs); R8 LEVELS + POS contain
  all 4 legacy ids, no duplicate MN- IDs or proof ids. Exit 0
  only on full pass; exit 1 with the failing check named.
- Wired into the generator: `model/build_prototype.py` step 13
  runs `test_prototype.py` on the just-written output and exits
  non-zero if it fails, so a generator regression cannot ship
  silently. Reversible: the wiring is one clearly-marked block
  at the end of the generator.
- `backlog.md` MN-BL-02 → done (Cycle 3).

## Tests run + results (Phase E)

- **Suite on v7:** `python3 test_prototype.py
  generated-prototype-v7.html mathnet-model-v1.json` — ALL
  CHECKS PASS (R0–R8b, 13 checks), exit 0.
- **Deliberate-break test 1 (MN id deleted in a temp copy):**
  `MN-THM-000003` replaced by `MN-THM-XXXXXX` in a `/tmp` copy —
  suite FAILs R1 + R4, exit 1, with the failing checks named.
  This test caught a real bug in the suite itself: R4 crashed
  with a `KeyError` on the unknown mnId instead of failing
  cleanly. Fixed (guard: unknown mnId records an R4 failure and
  continues), re-run: v7 still PASS, broken copy FAILs R1 + R4
  cleanly, exit 1, no traceback. Temp copies deleted.
- **Deliberate-break test 2 (wrapping rule removed in a temp
  copy):** `white-space:pre-wrap` removed from `.term pre` —
  suite FAILs R6 only, exit 1. Temp copy deleted.
- **Generator end-to-end:** `python3 build_prototype.py` re-run
  with the wiring — exit 0, suite PASS inside the generator run,
  output byte-identical to pre-run v7 (SHA-256
  `69b97e71…c8c0a10`, `cmp` clean). No build v8: no change
  affects the prototype.
- **Regression checks:** `python3 test_model.py` — ALL TESTS
  PASS; `python3 query_model.py` — QUERY OK;
  `lean-test/test_verify_pipeline.py` — 23 tests, ALL PASS
  (0.003s); v7 SHA unchanged; 0 NQE/Jensen/8.7 in v7.

## Mathematical results verified

- No new theorem added; no theorem statement, author, date or
  source changed. The suite cross-checks the rendered page's
  evidence values against the model's main-proof evidence, so a
  generator mapping error in the five dimensions would now fail
  the build. No verification log, citation or hash invented —
  every hash/SHA in this log is a measured value from this cycle.

## Problems discovered

- **Suite's own crash on bad input (fixed):** R4 assumed every
  PROOFS mnId exists in the model and raised `KeyError` on a
  broken id. A test suite must fail with a named check, never
  crash. Fixed with a guard; both deliberate-break tests now
  fail cleanly.
- **Spec §3.2.5 reading note:** the `MN-VRF` table says "One
  execution of one formal proof" — under the amended §3.6 this
  reads as one *material* execution. Not edited (task boundary:
  §§3.6/4.5 only); recorded here so a future reader is not
  confused.

## Improvements rejected (this cycle)

- **Node suite:** backlog allowed Node *or* Python; Python
  (stdlib only) was chosen to match `test_model.py` and avoid a
  new dependency at £0. No capability lost — the checks are
  string/JSON checks, not browser checks.
- **Minting an MN-VRF for the spec amendment:** rejected — the
  amendment is not a verification event (§0 entry says so).

## Outstanding blockers

- MN-BL-03 (390px live check) — parent browser task. Never
  claimed as done. Note: MN-BL-02 + MN-BL-03 can now be combined
  in one browser pass (rendered-page suite is automated; the
  live 390px check is the only browser-dependent part left).
- MN-BL-11 (independent-party Lean re-run) — needs a genuinely
  independent party.
- MN-BL-04 / MN-BL-05 still block MN-BL-09 (5th theorem).

## Next priority

MN-BL-04 — strengthen the sum theorem's second source (thin,
2 parties), then MN-BL-05 (independently re-verify the
Gemini-sourced history claims); both block MN-BL-09. Gemini
should independently challenge in Cycle 3: the MN-VRF reserve
policy as now amended (is the failure-always-mints carve-out
right, or should a failed routine re-run also log standalone?);
the per-decl Test.lean axiom map (is [propext] for `decide` the
right recorded expectation, or should Test.lean avoid `decide`?);
and whether the `test_file_sha256` pin belongs in the model
environment or in a separate environment manifest.

## Repo version / commit(s)

- Baseline head (verified live): `6c61c10a` (Cycle 2 confirmation).
- Cycle 3 push — CONFIRMED LIVE 5 Dec 2026 ~8:50pm UTC: commit
  `51e37c66ced06abc2651b2448c72f0e3eac937f2` — "MATHNET Cycle 3:
  MN-VRF spec amendment (§§3.6/4.5) + rendered-page test suite
  (MN-BL-02) + audit §25", 8 files, all pushed blob SHAs verified
  live against local files. See audit §25.4.
- Push confirmation commit (added Cycle 4 — this log originally
  omitted it; hash verified live via `list_commits` 5 Dec 2026):
  `d3377687fa84aa02f04125f131a2b24e40be74a7` — "MATHNET Cycle 3:
  audit §25.4 + cycle log — push confirmation (commit 51e37c66)",
  5 Dec 2026 20:48:48 UTC. Head after Cycle 3: `d3377687`.

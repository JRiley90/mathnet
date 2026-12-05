# MATHNET — Cycle 1 Development Log

**Cycle:** 1 (Autonomous Evolution Directive, Master Directive 5 Dec 2026)
**Date:** 5 Dec 2026, ~8:00–8:15pm UTC
**Operator:** Muse (Banzai), coordinator. Gemini challenge: not yet run in
this cycle — see "For Gemini" below.
**Spend:** £0. Nothing published, nothing shared externally, nothing sold.
Frozen spec NOT amended. NQE 8.7 NOT re-added (quarantined).

## Baseline verified (Phase A — actual checks, not assumed)

- **Model:** `model/mathnet-model-v1.json` valid JSON; 4 theorems
  (MN-THM-000001–000004), 12 proofs, 5 formal proofs, 6 verification
  runs, 8 dependencies (1 theorem→theorem, MN-DEP-000008 √2→Pythagoras),
  12 sources, 4 contributors, 1 AI agent, 5 concepts, 3 pathways.
  `python3 test_model.py` — ALL TESTS PASS (T1–T8, incl. two-source
  rule, referential integrity, axiom audit, NQE exclusion).
  `python3 query_model.py` — QUERY OK.
- **Prototype v7:** `model/generated-prototype-v7.html`, 74,724 bytes,
  SHA-256 `69b97e71a51bb2ad64db25753668a2843848e8cd54afa282919a250abc8c0a10`
  (re-checked this cycle, matches the recorded value). 0 "NQE" /
  0 "Theorem 8.7" / 0 "Jensen" strings. MN ids 4/4 present; back-nav
  + scroll-restoration code present; Lean `<pre>` wrap rule present.
  Live artifact link (unchanged, v7):
  https://muse.ai/s/mathnet-mathematical-41fc90cd-txt6xuxfzxyxfuxen/pT3NlKKqIHmKV06PsCJkw8uKVk8EypqHzKNWMYhes8A
- **Lean:** `lean-test/leantest/Leantest/VerifyClassics.lean` SHA-256
  `ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf`
  (matches model pinned value). Lean 4.36.0, Mathlib rev
  `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Toolchain found at
  `~/.elan/bin` (NOT on default PATH — the pipeline prepends it).
  Boundary: type-checked locally against Mathlib v4.36.0 pre-built
  .olean cache; upstream proofs not recompiled from source.
- **GitHub:** private repo `JRiley90/mathnet`, head `3df75fc3`
  (v7 confirmation, 5 Dec 2026 7:12pm UTC), verified live via the
  GitHub connector `list_commits`. Repo is private; public launch
  still needs Jake's separate approval — NOT done.
- **`.git` hooks blocker — re-checked, no longer applies to running
  Lean:** `lean-test/leantest/.git/hooks/` contains ONLY `*.sample`
  files — no active hooks exist. Running `lake`/`lean` executes no
  hook. (A re-run by a genuinely independent *party* is still
  outstanding — see backlog MN-BL-01 notes / Gemini challenge.)
- **Known open items re-verified:** (1) exact 390px live check still
  UNTESTED (backlog MN-BL-03, blocked on parent browser task);
  (2) Gemini Brief 002 Step 2 was not started before this cycle —
  implemented now as MN-BL-01; Step 3 (testing & accessibility)
  not started — MN-BL-02 / MN-BL-08; (3) independent from-source
  Lean re-run not done — rejected as impractical on this VM
  (see backlog, "Rejected"); (4) NQE 8.7 quarantined, 0 mentions
  in model/prototype (only the model's `scope_note` names it to say
  it is EXCLUDED).

## What changed (Phase D — implemented)

**MN-BL-01 — Automated Lean verification pipeline (Step 2).**
Top-ranked improvement, implemented in full.

- New file: `lean-test/verify_pipeline.py` (7.7 KB). Re-runs
  `lake env lean Leantest/VerifyClassics.lean` + core `lean Test.lean`,
  checks the VerifyClassics SHA against the model, checks for `sorry`
  in code (comments stripped first), parses the five `#print axioms`
  lines (must be exactly [propext, Classical.choice, Quot.sound]),
  writes a timestamped run record JSON to `lean-test/runs/`.
  Exit 0 only on full pass. No model, prototype or GitHub state is
  changed by the script.
- New files: `lean-test/runs/run-20261205T201335Z.json` (first run —
  FAIL, see "Problems discovered") and
  `lean-test/runs/run-20261205T201400Z.json` (second run — PASS).
- New file: `backlog.md` — permanent ranked backlog, top 10
  (MN-BL-01–MN-BL-10) + rejected items, each with problem, proposal,
  benefit, evidence, effort, risk, dependencies, test procedure.
- No prototype regeneration: the change does not affect the prototype,
  so there is no build v8. Prototype stays v7.

## Tests run + results (Phase E)

- **Pipeline run 1 (8:13pm UTC):** FAIL — 11 checks, 6 failures.
  Lean exit 0 (199.5s), Test.lean exit 0 (2.0s), SHA match, no sorry —
  but all five axiom checks failed with `got=None`. Cause: my parser
  expected Lean's `#print axioms` format `axioms NAME : [...]`; Lean
  4.36.0 actually prints `'NAME' depends on axioms: [...]`, with long
  lines wrapping mid-list. The Lean run itself was fine; the parser
  was wrong. Record kept as the FAIL run JSON (honest record, not
  deleted).
- **Fix:** parser rewritten to match the real format on whitespace-
  normalised joined stdout; run record now stores the full stdout,
  not just the last 5 lines.
- **Pipeline run 2 (8:14pm UTC):** PASS — 11 checks, 0 failures.
  VerifyClassics exit 0 (8.2s, cache warm), all five axioms exactly
  [propext, Classical.choice, Quot.sound], Test.lean exit 0 (1.0s),
  SHA match, no sorry. Run record:
  `lean-test/runs/run-20261205T201400Z.json`.
- **Regression checks:** `python3 test_model.py` — ALL TESTS PASS;
  `python3 query_model.py` — QUERY OK; v7 SHA re-checked, unchanged
  (`69b97e71…c8c0a10`); 0 NQE/Jensen/8.7 in v7.

## Mathematical results verified

- The four classical theorems' Dimension-3 claim was re-checked by
  an actual Lean run this cycle (not re-asserted from prose):
  VerifyClassics.lean exit 0, five `#print axioms` lines, standard
  axiom closure only, no sorryAx. Boundary unchanged and stated in
  the run record: pre-built .olean cache, upstream proofs not
  recompiled from source.
- No new theorem added; no theorem statement, author, date or source
  changed. No verification log, citation or hash invented — every
  hash/SHA in this log is a measured value from this cycle.

## Problems discovered

- Parser bug (above) — fixed, both runs kept on record.
- Lean toolchain is at `~/.elan/bin`, not on default PATH — a plain
  `which lean` / `lake` fails in this environment. The pipeline
  prepends `~/.elan/bin` itself; any future operator must do the same.
- `du -sh` on `.lake/` hangs (very large cache) — do not run it;
  presence of the cache is checked by listing, not by sizing.

## Improvements rejected (this cycle)

- **390px live check (MN-BL-03)** — top-3 by value, but needs a live
  browser; a subagent cannot run one. Recorded as blocked, for the
  parent's browser task. Never claimed as done.
- **Adding a 5th theorem (MN-BL-09)** — deferred; Gemini's challenge
  (pipeline/tests first) stands.
- **From-source Mathlib recompile** — rejected as impractical on this
  VM (earlier full build killed at 18,270/27,379 jobs).
- **Minting a new MN-VRF record for this run in the model** — not done
  this cycle: it would change model counts + the prototype footer and
  needs a model version bump with Gemini challenge. The run is logged
  as a standalone record; minting is a Cycle 2 decision.

## Outstanding blockers

- MN-BL-03 (390px live check) — parent browser task.
- Gemini Brief 002 reply — not yet received; parent to launch.
- Independent Lean re-run by a genuinely independent party — still
  outstanding.
- No automated rendered-page test suite yet (MN-BL-02, next priority).

## Next priority

MN-BL-02 — automated rendered-page test suite (Step 3a), then MN-BL-03
(390px live check, parent browser task). Gemini should independently
challenge: the pipeline's axiom parsing, whether a standalone run log
is enough or MN-VRF minting is required by the spec, and the MN-BL-09
deferral.

## Repo version / commit(s)

- Baseline head (verified live): `3df75fc3` (v7 confirmation).
- Cycle 1 push — CONFIRMED LIVE 5 Dec 2026 ~20:15 UTC: commit
  `d25e9e52e8b577d2ac0de1efc0a1315de9d08bca` — "MATHNET Cycle 1:
  automated Lean verification pipeline (Step 2) + ranked backlog +
  audit §23", 7 files, all pushed blob SHAs verified live against
  local files. See audit §23.4.

## Corrections recorded in Cycle 2 (5 Dec 2026, ~8:40pm UTC)

These correct the Cycle 1 record above; the original sections are
left as written and the corrections are listed here, with evidence.

1. **d25e9e52 "paradox" — resolved, no paradox.** A committed file
   cannot contain the hash of the commit introducing that version of
   itself — and neither file did. Checked live via the GitHub
   connector at both refs: `cycle-01-log.md` at `d25e9e52` ends
   "Cycle 1 push: see audit §23.4 (commit SHA to be recorded there
   after the push is verified live)" and contains no `d25e9e52`
   string; audit §23.4 at `d25e9e52` reads "PENDING (commit SHA to
   be recorded here after verification)". The hash first appears in
   confirmation commit `90d5c6f11050ddbdd6de4be6e20ce9a1f458c547`,
   which updated both files. Two-commit pattern (work, then
   push-confirmation) worked as designed.
2. **Run 1's 6th failure.** The log explained the five `got=None`
   axiom failures but not the sixth. The sixth was
   `axioms_all_five_present` (`found=0`) — the same parser bug
   (no declarations parsed at all), not a separate defect.
   Run record `run-20261205T201335Z.json` confirms: 11 checks,
   6 failures, the five per-decl `got=None` plus the count check.
3. **NQE wording.** This log's §"Known open items" wording was
   already the tightened form (0 mentions in model/prototype
   "only the model's scope_note names it to say it is EXCLUDED").
   The looser wording ("0 mentions in model/prototype") stood in
   audit §23.1 and in `backlog.md`; both were corrected in Cycle 2
   to Gemini's tightening: "0 mentions in prototype HTML and
   theorem/proof records; 1 exclusion notice in model.scope_note".
4. **"Independent re-run" wording.** Cycle 1's pipeline comment
   called the Test.lean step an "independent re-run". It is a
   local re-run, not an independent one. Fixed in pipeline v2
   (Cycle 2); the Test.lean step is now labelled "LOCAL re-run".
5. **Hooks verification completed.** Cycle 1 checked only
   `lean-test/leantest/.git/hooks/` (samples only). Cycle 2 also
   verified: global `core.hooksPath` is unset, and all 9
   `.lake/packages/*/.git/hooks/` hold 0 non-sample hooks. The
   independent-party re-run is therefore blocked only on finding
   an independent party, not on hooks — it moved from Rejected to
   Blocked in the backlog as MN-BL-11.

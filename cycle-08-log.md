# MATHNET — Cycle 8 Log (Directive v2.0)

**Cycle:** 8 — implementing Gemini's Cycle 7 verdict (Gemini's challenge, delivered 5 Dec 2026 ~10:14pm, full text in `~/workspace/agents/2bb22a87-20a6-45e1-af1d-128efe6fc011/subagent-output/50d4bd5c-52df-47cf-a20b-5b789c3a2560-result-4ac11de4eda3.txt`).
**Date:** 5 Dec 2026, ~10:15–11:00pm UTC.
**Objective:** Implement all five Cycle 7 items (a)–(e) plus the two direct contradictions, with a deliberate-break test proving every fix, and produce a fuller evidence pack (including everything Cycle 7 found missing) for the next challenge.
**Baseline:** Cycle 6 state — pipeline v4 (55 unit tests), test_model.py T1–T13, test_prototype.py R0–R9, prototype v9 on disk (75,126 bytes, SHA-256 `d47f6ad5…`), live artifact still v7. Private repo `JRiley90/mathnet` head `aa7febcf` (Cycle 6 push confirmation, on content commit `f348228d`).

## 1. What Gemini's Cycle 7 verdict said (REPORTED)

- (a) **PASS WITH CHANGES** — T9a self-consistent swapped `supports_theorems` passes; lying manifest + regenerated chain passes T10 (no external anchor); T10d duplicate `record_id` bug (no uniqueness / version-alignment check); T9b `all(...success...)` conflicts with spec §4.5 history rule + no `formal_proof_id` check; T12 no latest.json-vs-run-file cross-check, no toolchain/mathlib_rev check, unguarded `read_bytes` crash.
- (b) **FAIL** — sorry only in stderr missed on timeout/kill (step 4 skipped, `TimeoutExpired.stderr` never captured; Test.lean `test_stderr` captured, never checked); SHA-mismatch-by-timeout PASS except the missing-file hole (deleted Lean file → `FileNotFoundError` → outer except → ERROR); 3rd consecutive non-timeout ERROR never escalates (only `_consec_timeouts >= 3`); `consecutive_error_count` counts non-consecutive timeouts across a mixed streak.
- (c) **FAIL** — banner policy conflates ERROR and FAIL; FAIL must refuse the build while any formal proof still claims verified; R9 never asserts banner group(1)/group(2) or the footer qualification note.
- (d) **FAIL** — `test_axioms_within_allowed()` redundant with `parse_axioms()` and too permissive (Classical.choice/Quot.sound regression into two_plus_two etc. passes while TEST_AXIOM_REASONS claims "no axioms"); VerifyClassics exact equality has the opposite fragility.
- (e) **Next gap** — automated enforcement + model↔Lean declaration binding: CI gate (MN-BL-13) + model↔Lean declaration binding.
- **Pack completeness:** Cycle 7 could not certify from the pack alone — test_verify_pipeline.py, check_committed_html.py, model body, Test.lean, VerifyClassics.lean, build_prototype.py outside step 12b, v9 HTML, raw latest.json, cycle-06-log §3 were all absent. This cycle's pack (§9) includes all of them.
- **Contradictions:** (1) `mint_decision()` returns mint_required True in BOTH FAIL branches. (2) Pipeline docstring claims model-resolved paths while main() used hardcoded VERIFY_FILE/TEST_FILE.

## 2. (a) test_model.py hardening (VERIFIED)

All changes in `model/test_model.py`; suite now prints 184 PASS lines, exit 0, "RESULT: ALL TESTS PASS".

- **T9a2 (reverse binding).** Every `supports_theorems` entry must be reciprocated in the theorem's `status_sources`. **Real data fix found by it:** MN-SRC-000015 (Aristotle, Prior Analytics I.23, Jenkinson translation — earliest surviving textual witness for √2, verified live Cycle 4) claimed `supports_theorems=[MN-THM-000002]` but MN-THM-000002 did not list it in `status_sources`. Fixed by adding it (party "Aristotle / Jenkinson translation", distinct from the other four parties); MN-THM-000002 gained revision_history v3 (fields: status_sources) via the tool. Backups: `/tmp/mathnet-model-v1-cycle6-backup.json` (pre-Cycle-8 model), `/tmp/mathnet-model-v1-cycle8-pre-status-fix.json` (pre-status-fix model).
- **T10 expanded to all 10 collections** (theorems/proofs/formal_proofs/verification_runs/sources/dependencies/contributors/pathways/concepts/ai_agents): T10a manifest for all 10, T10b contiguity for all MN-id collections (concepts carry legacy c-* ids, exempt), T10c for all records, **T10d + uniqueness of chain record_ids + entry version == revision_history length**.
- **T10f external anchor.** New check: the chain tip / cumulative tip / chain length / manifest counts must match `model/chain-anchor.json`, and the anchor's `model_sha256` must equal the model file's SHA-256.
- **T12e/T12f/T12g.** T12e: `read_bytes` guarded — a missing Test.lean fails by name, no Traceback. T12f: latest.json == `runs/<run_file>` (the run record it points at). T12g: pinned toolchain and mathlib_rev in latest.json match the model.
- **T14 model↔Lean declaration binding.** `formal_proofs[*].mathlib_declaration` == the `#print axioms` declarations in VerifyClassics.lean (5 = 5, exact set match, sorted in the output).
- **T9b fixed.** Every attached run's `formal_proof_id` must equal `f["id"]`; the LATEST run in `verification_logs` must have succeeded; earlier failures are allowed per spec §4.5 (failure-then-success history).
- **New repo tool `model/regenerate_chain.py`.** Verifies the current chain before regenerating (refuses over a corrupt chain); pure-extension path preserves existing entries byte-for-byte; `--previous-model` path for content edits (verifies old chain against the previous model, diffs records, refuses removals without a dated tombstone, auto-appends a new `revision_history` entry per changed record per spec §3.6); writes the model in its own format (indent=1, ensure_ascii=False, trailing newline — verified roundtrip-identical); writes `model/chain-anchor.json` with model_sha256, chain tip, **CUMULATIVE tip** (SHA-256 of concatenated record hashes in chain order — moves on ANY record change anywhere; the last-record tip alone does not, as proven when the MN-THM-000002 edit left the tip unchanged), chain length, manifest counts, prev tip/cumulative/length, reason, UTC timestamp. Chain: 27 → 63 entries (33 records gained revision_history v1: 15 sources, 8 dependencies, 4 contributors, 5 concepts, 1 ai_agent; pathways already had it). Tip `5dda97330319`, cumulative `2289645297f0`, model SHA `04f3ba1b3d61…`. `regenerate_chain.py --verify-only` = chain OK + anchor OK.
- **Deliberate-break tests** (`/tmp/cycle8_break_model.py`): **ALL 14 CAUGHT** — one-sided supports swap (T9a); self-consistent swap caught by chain only (T10d; asserted T9a/T9a2 do NOT catch it — documented limit); deleted tail proof / deleted source / deleted dependency each with hand-forged manifest+chain and NO re-anchor caught by T10f only (asserted T10a/T10b/T10d pass on the forgery); duplicate chain record_id (T10d); chain version mismatch (T10d); T9b wrong-theorem VRF attached; T9b latest-run-failed; T9b fail-then-success PASSES (history rule); T12f latest.json contradicts its run record; T12g toolchain mismatch; T12e missing Test.lean fails by name with no Traceback; T14 declaration changed. The tool itself REFUSES deletions without a tombstone (proven in the first break run) — the break tests bypass the tool to simulate the liar, as Gemini described.
- **Honest open limit (a):** a fully self-consistent swap + forged chain + re-anchor passes everything — detectable only via git history (anchor prev cumulative + model diff). Stated here, not hidden. The CI anchor-history check (§7) is the enforcement for that case.

## 3. (b) Pipeline v5 — stderr sorry, missing files, escalation (VERIFIED)

`lean-test/verify_pipeline.py` is now v5; `lean-test/test_verify_pipeline.py` grew 55 → **66 unit tests, ALL PASS** ("Ran 66 tests in 2.025s / OK").

- **Contradiction 2 fixed:** VERIFY_FILE/TEST_FILE constants DELETED; main() step 0 resolves verify/test paths from the model environment and presence-checks them as genuine FAILs (`verify_file_path_resolves` / `test_file_path_resolves`), and derives `expected_decls` from `formal_proofs[*].mathlib_declaration` (check `formal_proofs_carry_lean_declarations`; fallback to the module list if missing so other checks still run).
- **Stderr sorry scan:** new `stderr_sorry_match()` + `run_captured()` (run() unchanged — unit tests rely on it raising TimeoutExpired). Steps 3/5/6 use run_captured + sorry scans on non-completed runs (`verifyclassics_no_sorry_in_stderr`, `test_lean_no_sorry_in_stderr`, `test_axioms_probe_no_sorry_in_stderr`). **CPython quirk found by the break test:** `TimeoutExpired.stderr` is BYTES even with `text=True` — run_captured decodes it to str, and `stderr_sorry_match` accepts bytes too (defence in depth).
- **Missing pinned Lean files are genuine FAIL**, never infrastructure ERROR (step 0 presence checks).
- **Escalation:** fires on `_consec_errors >= 3` OR `_consec_timeouts >= 3` (separate messages); `consecutive_error_count()` counts only the TRAILING run of timeouts — a non-timeout ERROR resets the timeout count.
- **Contradiction 1 fixed:** `mint_decision()` second FAIL branch now returns mint_required False, with a reason stating no status transition; the operator must still investigate.
- **Full v5 PASS run (VERIFIED):** `lean-test/runs/run-20261205T223445228269Z.json` (sha256 `a31c96e1a3a0…`), **RESULT: PASS (pass) — 21 checks, 0 failures**. VerifyClassics exit 0 in 97.9s; Test.lean exit 0 in 1.8s; all 5 VerifyClassics declarations within max; all 4 Test.lean declarations within max (violations {}). Note: an earlier v5 PASS run at 22:28 (`run-20261205T222849382221Z.json`, sha `06db9351fb12…`) was superseded as latest.json pointer by the deliberate `--timeout 1` break test (which correctly wrote an ERROR record); a fresh full PASS run was done rather than rewinding the pointer.
- **Deliberate-break tests** (`/tmp/cycle8_break_pipeline.py`): **ALL 4 CAUGHT** — missing Test.lean → FAIL (verification_failure), not ERROR; missing VerifyClassics.lean → FAIL, not ERROR; timeout with sorry in stderr (monkeypatched run_captured, real Test.lean run alongside) → FAIL with `verifyclassics_no_sorry_in_stderr`; `--timeout 1` on the real tree → ERROR (infrastructure_error), Cycle 6 behaviour kept.

## 4. (d) Per-declaration axiom gates (VERIFIED)

- `test_axioms_within_allowed()` is REMOVED from the pipeline (the unit test `test_global_subset_gate_is_gone` asserts the function does not exist and is not called anywhere outside the module docstring, which legitimately names it once as removed). The gate is now `test_axioms_within_max(axioms, max_map)` returning (ok, violations): set(got) <= set(TEST_MAX_AXIOMS[decl]) — two_plus_two, add_comm_example, sum_first_three max []; three_dvd_twelve max ["propext"], so a future constructive `Nat.instDecidableDvd` that drops [propext] still passes ([] <= {"propext"}) while any classical-axiom regression fails.
- Same per-declaration <= rule for VerifyClassics.lean (VERIFY_MAX_AXIOMS), replacing exact equality (which would have failed a future constructive Mathlib proof dropping an axiom).
- TEST_AXIOM_REASONS is documentation only: the run record now carries `axiom_reasons_note` ("Documentation only — the enforced gate is the per-declaration upper bound axiom_max_bounds (Cycle 8); a reason string is never evidence by itself") and `axiom_max_bounds`.
- **Deliberate-break tests** (in test_verify_pipeline.py, TestPerDeclMaxAxiomGate, 8 tests): Classical.choice regression into two_plus_two FAILS; Quot.sound into add_comm_example FAILS; propext into sum_first_three FAILS; sorryAx into three_dvd_twelve FAILS with violations `{"three_dvd_twelve": ["sorryAx"]}`; propext-free three_dvd_twelve PASSES.

## 5. (c) ERROR/FAIL split + fail-closed builds (VERIFIED)

- **Spec amended in place** (`02-technical-specification.md`, SHA `60a49b30…`): new dated §0 entry (5 Dec 2026 ~10:20pm, Cycle 8); §3.6 error-state policy rewritten; §4.5 policy bullet + axiom-gate bullet rewritten. ERROR = banner + qualified footer only. FAIL = generator REFUSES the build (exit 1, ships nothing) while any formal proof still claims verified; a FAIL build is only possible once every affected proof has been flipped to failed. Escalation ≥3 consecutive ERRORs of any kind; timeout count is the trailing run only; mint decision fixed (only a genuine FAIL on a currently-verified proof requires a mint).
- **build_prototype.py step 12b** (SHA `46e7922b…`): FAIL refusal implemented (lists the still-verified proof ids, names the MN-VRF mint needed); per-result banner wording — ERROR: "verification status unconfirmed", FAIL: "verification FAILED" (only reachable in the already-flipped state); per-result footer qualification note ("did not pass" / "FAILED"). Output is now `generated-prototype-v10.html`.
- **test_prototype.py R9 tightened** (SHA `d5b92921…`): asserts banner group(1)==run_result, group(2)==run_finished_utc, wording matches the result, FAIL banner lawful only when no formal proof still claims verified, footer qualification note present iff result != PASS. Default HTML is now v10.
- **check_committed_html.py** (SHA `c08e4547…`): default v10, docstring updated to the per-result banner rule.
- **Deliberate-break tests** (`/tmp/cycle8_break_generator.py`, temp tree at workspace depth so the template path resolves): **ALL 6 CAUGHT** — ERROR latest ships with "unconfirmed" banner + footer note, and passes R9; FAIL latest + verified proofs REFUSES (exit 1, nothing shipped, stderr "still claim verified"); FAIL latest + all proofs flipped ships with "verification FAILED" banner + FAILED note, and passes R9; hand-crafted FAIL-banner HTML with a still-verified model FAILS R9 (the lawful check).

## 6. Prototype v10 (VERIFIED)

Regenerated via build_prototype.py only (never hand-edited). **75,126 bytes, SHA-256 `4ae3571aaea11450b9bbf7abc3aae55118bd94106a9e28373dca55fd310a4e1d`.** Diff vs v9: exactly ONE line — the latest-run line (new run file `run-20261205T223445228269Z.json`, 22:34 UTC). NOT deployed; live artifact remains v7.

## 7. (e) CI gate + anchor history (VERIFIED locally, NOT observed on GitHub)

- **`.github/workflows/mathnet-ci.yml`** (SHA `e6e3e87f…`): on every push/PR runs test_model.py, test_verify_pipeline.py, test_prototype.py on committed v10, check_committed_html.py, and check_anchor_history.py (base = PR base SHA, or the push `before` SHA; first push skips history rules by design). **Limitation recorded in the workflow itself:** it does NOT run the live Lean pipeline — GitHub runners have no pre-built Mathlib .olean cache for the pinned toolchain, and a from-source build is impractical (full lake build killed at 18,270/27,379 jobs on this VM). The live run stays an operator step; R9 checks its record.
- **`model/check_anchor_history.py`** (SHA `1970062d…`): rules — HEAD anchor model_sha256 == HEAD model SHA; model changed without anchor change FAILs; anchor change requires prev cumulative/tip/length == base values (extended, never rewritten); manifest counts and chain length are high-water marks (a decrease FAILs — removals need a dated tombstone, which keeps the count); no base anchor → history rules skipped, exit 0 with a note.
- **`.githooks/pre-commit`** (SHA `8f4e330a…`): same gates as CI (anchor vs HEAD), install with `git config core.hooksPath .githooks` — NOT installed by default, by design.
- **Deliberate-break tests** (in `/tmp/anchor-test`): **ALL 3 CAUGHT** — model edited without re-anchoring (2 failures: anchor SHA mismatch + model-changed-without-anchor); forged base anchor (continuity broken on all three prev fields); base counts inflated (sources 99 → 15 decrease). Positive control (base == head) PASSES.
- **Backlog:** MN-BL-13 → **done (partial)** with the honest note: workflow committed, every CI step run locally and passing, first GitHub Actions run NOT yet observed — do NOT claim CI runs in GitHub until a workflow run is seen passing there.

## 8. Full suite results (VERIFIED)

| Suite | Result |
|---|---|
| test_model.py (T1–T14) | ALL TESTS PASS — 184 PASS lines, exit 0 |
| test_prototype.py (R0–R9 tightened) on v10 | ALL CHECKS PASS — 13 checks, exit 0 |
| test_verify_pipeline.py | 66 tests, OK ("Ran 66 tests in 2.025s") — was 55 in Cycle 6 |
| verify_pipeline.py v5 full run | PASS — 21 checks, 0 failures (run-20261205T223445228269Z.json, sha a31c96e1a3a0) |
| query_model.py | QUERY OK — 4 theorems, 8 edges, 1 theorem→theorem |
| check_committed_html.py | FRESH — v10 matches the model and latest.json |
| regenerate_chain.py --verify-only | chain OK (63 entries) + anchor OK (tip 5dda97330319) |
| Deliberate-break tests | model 14/14, pipeline 4/4, generator 6/6, anchor-history 3/3 — ALL CAUGHT |

## 9. Evidence pack (VERIFIED)

`cycle-08-evidence-pack.md` — built for the next Gemini challenge; includes everything Cycle 7 found missing: test_verify_pipeline.py (full), check_committed_html.py (full), model body (full), Test.lean (full), VerifyClassics.lean (full), build_prototype.py (full), v10 HTML (full), raw latest.json (full), cycle-08-log.md (full, this file), test_model.py (full), test_prototype.py (full), verify_pipeline.py v5 (full), spec §0/§3.6/§4.5 excerpts, CI workflow, check_anchor_history.py, regenerate_chain.py, chain-anchor.json, plus a part map and fresh suite outputs verbatim. **Stats: 9,117 lines / 50,630 words / 476,625 bytes.**

## 10. Open / blocked (REPORTED, not hidden)

- **MN-BL-03 (390px render check)** still blocked — needs a browser task; unchanged from Cycle 6.
- **MN-BL-11 (independent-party re-run)** still blocked — needs an independent party; unchanged.
- **CI not yet observed on GitHub** — first Actions run outstanding (see §7).
- **Fully self-consistent liar** (swap + forged chain + re-anchor) passes all in-model checks; only git history (anchor prev cumulative + model diff) catches it — the CI anchor-history check is the enforcement; it has not yet run on GitHub.
- **Mint remains a manual operator step** for PASS/ERROR cases; the FAIL case is now closed by the build refusal (§5).
- **Live artifact is still v7**; v10 is on disk only, NOT deployed. Deployment needs Jake's approval (unchanged).
- **Jake's clarification still open** (5 Dec ~8:42pm): whether failures shouldn't be shown to the public, or shouldn't be shown to him either. Do not assume his answer.
- **DONE-ONLY rule (Jake, 5 Dec 2026 ~10:25pm):** Gemini's MATHNET verdicts go in the shared Doc "MATHNET — Muse ↔ Gemini Log & Rules" (https://docs.google.com/document/d/1F_BUOFY0zICiVVZsQC09d_9UIsRQPm_xTRGgnI-PKgs/edit) and it replies "done" only in chat. This cycle's entry was appended to that Doc's LOG section on completion (see §12).

## 11. File inventory (EXACTLY VERIFIED — SHA-256)

| File | SHA-256 |
|---|---|
| model/mathnet-model-v1.json | 04f3ba1b3d616abda387ab6e4a226bb091918d6dce9875e270da847a7b410433 |
| model/chain-anchor.json | 535b1c84e81ae2da224415c87e27bf5ef9716365b81e7bdfae0a0d506c20e30f |
| model/build_prototype.py | 46e7922b419a9a5a9f6aab1dd94665b18574a4d40e77ffbb8a6ce0c1e7d238ce |
| model/test_prototype.py | d5b929214d1776778f7693e5f7aab132bc8b9406305d0d632c4a778e17a72444 |
| model/test_model.py | 896005e4bd082426976911e3480fdd0fac11d26df91458760ab7582dec6f56e1 |
| model/check_committed_html.py | c08e45470cc30a4ea785059637c55421459a596d77b3ed9394300ae5f6ffb91b |
| model/check_anchor_history.py | 1970062d83acbb71669c4a432626d9cb8514cd8116c6e970fe50274866a876c4 |
| model/regenerate_chain.py | bda231d03920503494ad1a5a0548363d127807b6a4f85380d07dc24684b45496 |
| model/generated-prototype-v10.html | 4ae3571aaea11450b9bbf7abc3aae55118bd94106a9e28373dca55fd310a4e1d |
| model/query_model.py | 7ff31c9179ca0f682f077cbe9e720d3ae748cbf0f378f17dd49883170c274724 |
| lean-test/verify_pipeline.py | 5963381d896d9bf028c293ed0a2f113b4939303810c9d558b8f7647fc30b2df3 |
| lean-test/test_verify_pipeline.py | 2b132810f133b0c57df29bbbfe75010085f6e56b66c70854ffbe29b072b2a687 |
| lean-test/Test.lean | 6aba60dad63505614c2eb0abfdb2f24d1fb4f2edda94a11206a6536cb3c71e9a |
| lean-test/leantest/Leantest/VerifyClassics.lean | ad407d7b1531ed2e4e88b365fbf8bd045268c0411b3363822bcaeaa8ae1c8bbf |
| 02-technical-specification.md | 60a49b3067c27746e17a47309d42a2d218517d0f41e5ac36a4e647ac2901c480 |
| backlog.md | b62b25f589ad215cb8470e8ea06b332f592002653995e22d9f2f8cb6b3a884ab |
| .github/workflows/mathnet-ci.yml | e6e3e87fed12367fb63605c864b3cc36e3480b3b3f58bd063befb13819653ace |
| .githooks/pre-commit | 8f4e330a94f761475e73a90baacf42705d09fb147de93e81ae9cbcd6626873d7 |
| lean-test/runs/run-20261205T223445228269Z.json (v5 PASS) | a31c96e1a3a0… (record sha256) |

Run records in `lean-test/runs/` are NOT pushed to the repo, per Cycle 4 practice (latest.json IS pushed, as the pointer the generator and R9 check against — confirm at commit time).

## 12. Commits

- Content commit: **BLOCKED — GitHub push failed.** `github push-files` (JRiley90/mathnet, branch main, 18 files) returned `failed to create tree: POST https://api.github.com/repos/JRiley90/mathnet/git/trees: 403 Resource not accessible by integration` — twice, identical error, so not transient. Read access still works (README fetched live from aa7febcf; list_commits confirms head aa7febcf). The same route pushed Cycle 6 (f348228d / aa7febcf) ~1 hour earlier, so the integration's write access changed in between. NO commit exists for Cycle 8 yet — do not claim one. Next step for the parent: re-check the GitHub App installation (https://github.com/settings/installations/189439984) repository selection / permissions, or push via a browser task; all 18 files are ready in `~/workspace/commercial/mathnet/`, with expected git blob SHAs recorded in `/tmp/cycle8_paths.txt` (paths) and the Cycle 8 implementer's report. Run records in `lean-test/runs/` were NOT in the push set, per Cycle 4 practice; `lean-test/runs/latest.json` WAS in it (the pointer CI/R9 need).
- Confirmation commit: **not done** — depends on the content commit landing first (per the Cycle 6 pattern, the confirmation commit updates this log §12 with the content hash).
- Cycle 8 entry appended to the shared coordination Doc "MATHNET — Muse ↔ Gemini Log & Rules" LOG section: **done, 5 Dec 2026 ~11:05pm** (Docs CLI +write; entry records the implementation, test counts, v10 SHA, pack stats, and the BLOCKED push).

## 13. Push outcome (added 5 Dec 2026 ~10:47pm, after the Cycle 8 report)

- Content commit 09ba6de814b1a382672f1285a63cb47bc7f4213c CONFIRMED on
  main (verified live: head is 09ba6de8, model/chain-anchor.json content
  matches local: tip 5dda97330319, cumulative 2289645297f0, 63 entries).
  17 of the 18 files landed in this commit.
- Root cause of the BLOCKED push, found by direct test: the 18-file
  push failed at tree creation with 403 "Resource not accessible by
  integration" ONLY because it contained .github/workflows/mathnet-ci.yml.
  GitHub Apps cannot create workflow files without the workflows
  permission, and the Meta Muse AI installation does not have it — the
  installation settings themselves are fine (verified live 5 Dec
  ~10:40pm: "All repositories", read + write access to code). The
  17-file retry without the workflow file succeeded first time.
  Lesson: never include .github/workflows/* in a connector push;
  workflow files go in via the GitHub web UI (user session) instead.
- .github/workflows/mathnet-ci.yml NOT yet committed — to be added via
  the GitHub web UI as a separate commit (user session can create
  workflow files). MN-BL-13 stays done (partial) until the workflow
  file is in the repo AND its first Actions run is observed.
- This section is the push confirmation for commit 09ba6de8 (same
  two-commit pattern as Cycle 6).

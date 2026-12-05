
## §3. Test results (all run, all pass — final state)

Baseline (Cycle 8 state, before Cycle 10 edits, 5 Dec ~11:20pm): test_model.py ALL TESTS PASS; test_verify_pipeline.py 66 OK; test_prototype.py ALL CHECKS PASS (v10); query_model.py QUERY OK; check_committed_html.py FRESH (v10); regenerate_chain.py --verify-only chain OK (63) + anchor OK. (First baseline attempt ran from the wrong directory and failed on relative paths — suites must run from `model/` for test_model.py/test_prototype.py.)

### Fresh verify_pipeline.py v6 full run — PASS, 22 checks, 0 failures
- Run: 5 Dec 2026 11:36pm GMT (started 11:33pm, duration ~167s; VerifyClassics step 164.6s — CPU-throttled VM, longer than the ~98s of earlier runs).
- Run record: `lean-test/runs/run-20261205T233640059712Z.json` (8,087 bytes, SHA-256 `bbc2f1a38f9308ce09008e0c39838937b8a06db20ca820ccb45ec9d2513d6f13`); `latest.json` byte-IDENTICAL to it.
- `pipeline`: "MATHNET Cycle 10 — automated Lean verification (Step 2, v6)"; `result`: PASS; `run_finished_utc`: 2026-12-05T23:36:40.059514+00:00.
- Checks (22, was 21 in v5 — the 22nd is the new `axioms_every_declaration_has_explicit_max_bound`): verify_file/test_file paths resolve (repo-relative); formal_proofs carry Lean declarations (5); verify_file SHA `ad407d7b1531…` matches model; toolchain `leanprover/lean4:v4.36.0` matches; Mathlib rev `fc4f59e577fe…` matches; test_file SHA `6aba60dad635…` matches; .olean cache present (2 files); no sorry in either Lean file; VerifyClassics exit 0; axioms parsed (5); **axioms_every_declaration_has_explicit_max_bound — 5 declarations, all with explicit max bounds**; per-declaration within-max for all 5 VerifyClassics declarations (each got `[propext, Classical.choice, Quot.sound]`, max the same set); all expected present (5/5); Test.lean exit 0; Test.lean axioms parsed (4); test_axioms_within_max — `three_dvd_twelve: [propext]`, others `[]`, violations `{}`.
- Cleanliness scan of the new run file before committing: no `/home/`, `/root/`, `passwd`, `credential`, `private_key`, `gmail.com`, `hotmail`, `Authorization`, `Bearer` substrings. Observed toolchain `leanprover/lean4:v4.36.0`, Mathlib `fc4f59e577fe…`. **CLEAN.**

### Model suite — test_model.py T1–T14 ALL TESTS PASS
- 185 PASS lines, 0 FAIL (was 184 in Cycle 8 — +1 for the new T10g check). Includes T6b (reconciled), T10g, T12g (observed values), T14 (model path + comment stripping).

### Pipeline unit suite — test_verify_pipeline.py 71 tests OK
- "Ran 71 tests in 2.024s — OK" (was 66). Includes the 5 new `TestPerDeclMaxAxiomGate` tests.

### Generated-HTML suite — test_prototype.py R0–R10 ALL CHECKS PASS
- 14 PASS lines (R0, R1, R2, R3, R3b, R4, R5, R6, R6b, R7, R8, R8b, R9, R10) on the final v11, 0 FAIL. R9 footer line: "PASS — run-20261205T233640059712Z.json (2026-12-05T23:36:40.059514+00:00, sha ad407d7b1531…); banner absent with result wording; footer note absent as required for PASS". R10: "4 proofs, checkTag derived from dim3".

### Other suites
- `query_model.py`: QUERY OK — 4 theorems, 8 edges, 1 theorem→theorem edge.
- `check_committed_html.py`: FRESH — generated-prototype-v11.html matches the model and latest.json.
- `regenerate_chain.py --verify-only`: chain (Cycle 8 (10 collections)): OK — 63 entries verify; anchor: OK — tip=5dda97330319 model tip=5dda97330319 tombstones=3f7472b17ed6 env=844977ea1d7a tombstone_count=1.
- `model/check_anchor_history.py`: behaves correctly on the new cases — see the 6 deliberate-break tests in §4 (missing-ref fail-loud, rule-4 tombstone decrease, rule-3 prev-field continuity, first-anchor skip, env re-anchor control).

## §4. Deliberate-break tests (all caught; scripts in /tmp, NOT in the repo)

Four scripts, following the Cycle 8 pattern (fake-tree copies under /tmp; `fresh()` copies model/ + lean-test/ minus runs/__pycache__/.lake, copies latest.json + the run file it points at). Each case mutates ONE thing and asserts the EXPECTED check fails (or passes) by name.

### /tmp/cycle10_break_model.py — 16/16 CAUGHT
1. T12g forged OBSERVED lean_toolchain in latest.json → FAIL T12g (pinned copies intact — the old check would have passed).
2. T12g forged OBSERVED mathlib_rev in latest.json → FAIL T12g.
3. T12g control: observed toolchain in bare form `"4.36.0"` → whole suite PASS.
4. T12g control: forged PINNED lean_toolchain → FAIL T12g (the pinned half was not dropped).
5. T14: `#print axioms Fake.Decl` inside a `/- -/` block comment in VerifyClassics.lean → T14 does NOT fail (control: the raw comment-unaware regex DOES find Fake.Decl — that is the bug the old code had). T12e correctly fails on the changed file SHA (the comment changed the file, so the hash check fires — expected, not a miss).
6. T14: model `environment.verify_file` pointed at Test.lean (no `#print axioms` lines) → FAIL T14 (proves the path comes from the model).
7. T10g: NQE tombstone deleted without re-anchor → FAIL T10g.
8. T10g: environment block tampered (verification_boundary rewritten) without re-anchor → FAIL T10g.
9. T6b: ALL proofs flipped to failed + dim3 absent + FAIL latest (re-chained) → whole suite PASS (the reconciliation).
10. T6b: SINGLE proof flipped to failed + dim3 absent + FAIL latest (re-chained) → T6b does not fail; whole suite PASS.
11. T6b: flipped to failed but latest run still PASS → FAIL T6b.
12. T6b: flipped to failed but dim3 still `"present"` + FAIL latest → FAIL T6b (the flip must be status AND dimension together).
13. T6b (documented property): verified proof + FAIL latest.json → T6b does NOT fail; whole suite PASS (T6b's verified case is gated by the passing MN-VRF logs; the generator's step 12b is the enforcement point for the latest run).

### /tmp/cycle10_break_pipeline.py — 6/6 CAUGHT
1. (d)(i) `test_axioms_within_max({}, TEST_MAX_AXIOMS)` → `(False, {"__empty__": [...]})` (was `(True, {})`).
2. (d)(i) control: valid axiom map still passes; over-axiom map still fails by name.
3. (d)(ii) `explicit_max_bounds(["Nat.infinite_setOfPred_prime", "Some.New.Decl"])` → missing `["Some.New.Decl"]` (no silent default). Control: all 5 real declarations have explicit bounds.
4. (d)(ii) wiring: no `VERIFY_MAX_AXIOMS.get(` in the code outside the module docstring; step 4 calls `explicit_max_bounds(expected_decls)`.
- Honest limit: the unknown-declaration case was NOT exercised through a live Lean run (it would need a 6th declaration in VerifyClassics.lean plus a model change). It is covered by the pure-function tests + the source assertion + the live v6 run exercising step 4 with the real 5 declarations (all with explicit max bounds).

### /tmp/cycle10_break_generator.py — 8/8 CAUGHT
1. (c) Gap 2, NEW: FAIL latest + statuses flipped to failed but dim3 still `"present"` → generator REFUSES (exit 1, ships nothing; stderr names the dim3 condition). The old code would have shipped.
2. FAIL latest + statuses still verified → REFUSES (Cycle 8 behaviour re-verified under v6).
3. FAIL latest + statuses AND dim3 all flipped → ships with "verification FAILED" banner + FAILED footer note; R9 passes WITH the new group(1)/group(2) assertions (a real FAIL build).
4. R9 group(1): the lawful FAIL build with ONLY the banner's result group lied about (ERROR instead of FAIL — wording, note and footer kept correct for FAIL) → R9 FAILs. Isolated by the passing control (case 3) differing in exactly that one substitution.
5. R9 group(2): the lawful FAIL build with ONLY the banner's timestamp group lied about → R9 FAILs. Same control reasoning.
6. R9 dim3 lawfulness mirror: statuses flipped but dim3 present, with a hand-crafted FAIL banner (the HTML a lying generator would ship) → R9 FAILs.
7. R10 checkTag: one proof's dim3 absent (PASS latest) → build ships; tags `["lean", "lean", "lean", "none"]`; suite passes R10.

### /tmp/cycle10_break_anchor.py — 6/6 CAUGHT
1. (b)1: base ref `0000…0000` not in the clone's history → FAIL LOUDLY ("is not in this clone's git history … History rules NOT skipped silently"), exit 1. (This VM has no `.git` in the mathnet tree, so any ref is missing — exactly the shallow-clone situation the fix targets.)
2. (b)4: tombstone deletion + chained-record edit + proper re-anchor → FAIL rule 4 ("tombstone_count decreased: 1 -> 0 — a tombstone was deleted; tombstones are append-only"). This is the bundled case T10d/T10f could not see.
3. (b)4 control: same chained edit + re-anchor WITHOUT touching the tombstone → ANCHOR HISTORY OK.
4. First-anchor skip: `--base-model` given, no `--base-anchor` → NOTE + exit 0 (a genuinely missing anchor file at an existing ref is the first-anchor case, not a failure).
5. (b)4 rule 3: re-anchored head with `prev_tombstones_sha256` rewritten to zeros → FAIL ("anchor continuity broken: HEAD prev_tombstones_sha256 …").
6. Env-only edit + proper re-anchor → ANCHOR HISTORY OK (the env pinning does not break legitimate re-anchors: `anchor_changed` fires on the env hash, rule 3 continuity holds on `prev_environment_sha256`).

## §5. Prototype v11
- Built ONLY via `model/build_prototype.py` (never hand-edited). 75,126 bytes.
- First build (against the v5 latest.json): SHA-256 `4ae3571aaea11450b9bbf7abc3aae55118bd94106a9e28373dca55fd310a4e1d` — **byte-identical to v10** (`cmp`: identical). Expected and honest: no rendered content changed (the status_sources_note fix is model-only; checkTag derives to `"lean"` for all 4 proofs, as before). The version bump is still correct (new generator + new checks), but the file content was unchanged at that point.
- Final build (after the fresh v6 run, footer line now shows the v6 run file): SHA-256 `5e383c6436bda67711cb2a59907fd3ab43d433a4dcb87cedea48600aeef9820f`, 75,126 bytes. Footer: "Latest Lean verification re-run: PASS — run-20261205T233640059712Z.json (2026-12-05T23:36:40.059514+00:00, sha ad407d7b1531…)".
- **NOT deployed.** Live artifact remains v7. Deployment needs Jake's approval.

## §6. Spec and backlog amendments
- `02-technical-specification.md` §0: dated Cycle 10 entry appended after the Cycle 8 entry (5 Dec 2026 ~11:30pm). §3.6 (~line 336) and §4.5 (~line 460) amended IN PLACE: the FAIL-refusal sentence now fires "while any affected formal proof still claims verification_status == 'verified' in the model OR its proof's formal_lean_verification dimension still reads 'present'; a FAIL build is only possible once every affected proof has already been flipped to failed AND its dimension flipped to 'absent'". The T6b reconciliation is recorded in the §0 entry as a clarification of the existing §4.5 lifecycle, not a rule change. No MN-VRF is minted for this amendment itself (it is not a verification event). No other spec rule changed.
- `backlog.md`: MN-BL-13 status note updated (Cycle 10 hardening: fetch-depth 0, fail-loud anchor history, v11, run file committed; still done (partial) until the first Actions run is observed).

## §7. Files changed in this cycle (on disk, with SHA-256)
| File | SHA-256 (first 12) | Notes |
|---|---|---|
| model/mathnet-model-v1.json | e86a6da19e57… | MN-THM-000002 note → five sources (rev v4); chain 63 entries |
| model/chain-anchor.json | 919ec4d41efb… | + tombstones/environment hashes, tombstone_count 1 |
| model/test_model.py | 1c57716b5014… | 625 lines; T6b, T12g, T14, T10g |
| model/test_prototype.py | 3e9e7c1233b5… | 467 lines; R9 groups, R10, v11 |
| model/build_prototype.py | 4051f19c1d65… | 525 lines; step 12b dim3, checkTag derivation, v11 |
| model/check_anchor_history.py | 8e1e64848a6b… | 274 lines; fail-loud missing ref, tombstone/env rules |
| model/check_committed_html.py | 3985a62e1da1… | 55 lines; default v11 |
| model/regenerate_chain.py | f64339c163fc… | 459 lines; section pins, prev hashes |
| model/generated-prototype-v11.html | 5e383c6436bd… | 75,126 bytes; NOT deployed |
| lean-test/verify_pipeline.py | 2353e1f6de9d… | 1,221 lines; v6, empty-guard, explicit_max_bounds |
| lean-test/test_verify_pipeline.py | 41bf46f59e88… | 593 lines; 71 tests |
| lean-test/runs/latest.json | bbc2f1a38f93… | = v6 run file, byte-identical |
| lean-test/runs/run-20261205T233640059712Z.json | bbc2f1a38f93… | v6 PASS run, 8,087 bytes, scanned CLEAN |
| 02-technical-specification.md | 258d64f84939… | 690 lines; §0 entry + §3.6/§4.5 |
| backlog.md | 4e057b0a3f23… | 563 lines; MN-BL-13 note |
| .github/workflows/mathnet-ci.yml | c763ce76b9af… | LOCAL ONLY — web-UI push, NOT connector (see §8) |
| .githooks/pre-commit | 8f4e330a94f7… | unchanged (Cycle 8 file) |
| cycle-10-log.md | (this file) | §12 appended after the push |
| cycle-10-evidence-pack.md | — | see §9 |

## §8. The workflow file — NOT in the connector push
`.github/workflows/mathnet-ci.yml` CANNOT go through the GitHub connector push-files route: GitHub Apps lack the workflows permission (Cycle 8 lesson — a 403 "Resource not accessible by integration" blocked a whole 18-file push; the 17-file retry without the workflow succeeded first time). The workflow change is reported EXACTLY to the parent agent for the GitHub web-UI push. Verified diff vs the committed file (SHA `d62cd07adc611831adfe9d97ada8ff0ee3195847`, head `b1949a6c`):
- Header comment: Cycle 8 → "Cycle 8, backlog MN-BL-13; Cycle 10 hardening"; unit tests 66 → 71; suite R0–R9 → R0–R10; rule-5 text gains "manifest counts, chain length and tombstone_count are high-water marks"; run-record text now states the referenced run-*.json MUST be committed with latest.json (T12c/T12f need it on disk); new paragraph: full-history checkout + the shallow-clone hole + fail-loud fix.
- `fetch-depth: 2` → `fetch-depth: 0` (the functional change).
- "Generated-HTML suite (R0–R9)" → "(R0–R10)"; `generated-prototype-v10.html` → `generated-prototype-v11.html` (both steps).
- Nothing else changed. Trailing newline preserved.

## §9. Evidence pack
`cycle-10-evidence-pack.md` — same completeness standard as the Cycle 8 pack: full files, no SHA-only substitutes, fresh suite outputs verbatim. Parts: header + push status; the four break scripts in full (responding to Gemini's Cycle 9 note that the Cycle 8 break scripts were only REPORTED, not included); full source files (model, test_model, test_prototype, build_prototype, check_anchor_history, check_committed_html, regenerate_chain, chain-anchor, verify_pipeline, test_verify_pipeline, workflow diff, spec excerpts, backlog excerpt, v11 HTML, model JSON, latest.json + v6 run file); this log; suite outputs verbatim. The Cycle 8 pack's Part 18 tail truncation (SUITE OUTPUTS cut off at `anchor: OK — t`) was NOT repeated — the pack tail was verified complete before pushing.

## §10. Open / blocked items (carried forward, unchanged except as noted)
- **MN-BL-13 — first live GitHub Actions run NOT yet observed.** The workflow is committed (Cycle 8) and hardened (Cycle 10, web-UI push pending). Do NOT claim CI runs until a real Actions run is seen passing. This is the (e) item; the preparation in this cycle is done.
- **MN-BL-03** exact 390px live verification (untested; combine with MN-BL-02/MN-BL-08 in one browser pass).
- **MN-BL-11** independent-party Lean re-run (needs a genuinely independent party, not a re-run on this machine).
- **MN-BL-14** verify Heath Vol. 3 Book X Appendix 27 locally (Internet Archive NOT ACCESSIBLE).
- **Manual-mint gap (Cycle 6, still open for PASS/ERROR):** the pipeline never mints and never edits the model; minting on a material event remains a manual operator step. The FAIL case is now closed by the build refusal (step 12b) — a FAIL build cannot ship until the flip + mint happen. The PASS/ERROR cases remain manual; a missed mint would be caught only by the next T12/R9 cross-check.
- **Fully self-consistent liar** (swap + forged chain + re-anchor) passes all in-model checks; only git history catches it — the CI anchor-history check is the enforcement, not yet observed on GitHub. **New residual limit (Cycle 10):** a tombstone SWAP (delete real, add fake, keep count, re-anchor) also passes the automated checks; only the git diff catches it.
- **Live artifact is still v7**; v11 on disk only, NOT deployed. Deployment needs Jake's approval.
- **Gemini's 12 proposed expansion candidates are PROPOSED only** — Cycle 11 follow-up work, NOT Cycle 10. FTA is the primary candidate; MN-BL-09 still needs human review before any 5th theorem is admitted.
- **Jake's failures clarification still open** (5 Dec ~8:42pm): whether failures shouldn't be shown to the public, or shouldn't be shown to him either. Do not assume his answer.

## §11. What was NOT done (and why)
- No new theorems added (out of scope for Cycle 10; Cycle 11).
- No NQE 8.7 work (quarantined until human review).
- No live deployment (needs Jake's approval).
- No workflow file in the connector push (GitHub Apps cannot create workflow files — see §8).
- No live Lean run of the unknown-declaration case for step 4 (see §4 pipeline note — covered by pure-function + source tests + the live v6 run with the real 5 declarations).
- No claim that CI runs (first Actions run unobserved).
- The `.githooks/pre-commit` file was NOT run, installed, built, tested, imported, loaded or sourced (security constraint from Cycle 8: content flagged as executable during ordinary processing). It is included in the push as an unchanged file upload via the connector route only (no local execution), same as Cycle 8.

## §12. Push outcome (appended after the push)
- **Content commit:** `15414e7417edeed08b8e18082e73bc3cfc70dd86` (5 Dec 2026 11:40pm GMT), 18 files, branch main, parent `b1949a6c`. Verified live: head is the new SHA; remote `model/chain-anchor.json` matches local (tip `5dda97330319…`, cumulative `32d8ce8d6c1c…`, tombstones `3f7472b17ed6…`, tombstone_count 1). Sync record updated (3 entries, valid JSON).
- **Workflow file:** NOT in this commit (connector cannot create `.github/workflows/*`). The exact diff is in §8 and in the parent agent's report — push via the GitHub web UI. Until that lands, the live CI workflow is the Cycle 8 one (fetch-depth 2, v10) — the Cycle 10 hardening (fetch-depth 0, v11, fail-loud history) takes effect only after the web-UI push.
- **Confirmation commit:** this §12 was added after the content push and committed separately (same two-commit pattern as Cycles 6 and 8). Its SHA is recorded below once confirmed.


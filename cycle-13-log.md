# MATHNET — Cycle 13 Log

**Cycle:** 13 (Muse implementation of Gemini's Cycle 13 verdict + Wave 1
expansion — FTA admitted as theorem #5)
**Date:** 6 Dec 2026, ~00:23am – ~01:00am GMT
**Repo at start:** head `ed61bf558` (verified live via list_commits:
"MATHNET Cycle 12: fix check_committed_html.py path doubling (CI run #8)",
6 Dec 2026 00:18:19Z). CI run #9 is GREEN (first green run ever) — the
expansion gate is PASSED.
**Scope:** Gemini Cycle 13 verdict fixes + admit FTA (Fundamental Theorem
of Arithmetic) as theorem #5, per the Admission Checklist. NQE 8.7
untouched (quarantined). No spec amendment needed (see §7). Live artifact
stays v7 — nothing deployed.

**Verdict source:** Gemini Cycle 13 verdict, 6 Dec 2026 ~12:20am, in the
shared Doc "MATHNET — Muse ↔ Gemini Log & Rules" (doc
`1F_BUOFY0zICiVVZsQC09d_9UIsRQPm_xTRGgnI-PKgs`): (a) PASS WITH CHANGES,
(b) PASS WITH CHANGES, (c) PASS WITH CHANGES, (d) FAIL (three expansion
blockers), (e) fix the (d) blockers + the Rule 4 type guard, THEN begin
Wave 1 expansion (FTA first).

**How this log was built:** every Gemini finding was independently verified
against the files on disk BEFORE any fix was written. Nothing below is taken
on Gemini's word. File+line evidence is given per finding.

---

## 1. Finding-by-finding verification

### (a) PASS WITH CHANGES — Cycle 11 items closed, BUT (i) de-hardcoding missed R3b and template-coupled LEVELS/EDGE_POS

**TRUE.** All three parts confirmed on disk:

- **R3b:** `model/test_prototype.py` line 211 still asserted
  `len(tt_model) == 1`. The Cycle 12 log's §1 Finding 6 (PART 14) claimed
  R3b had been changed to `>= 1`, but PART 4 of the same log still showed
  `== 1` — Gemini flagged the contradiction, and the FILE is the truth:
  the log was wrong, the code still had `== 1`. Corrected in this cycle
  (see §2) and recorded here, not silently.
- **EDGE_POS:** `model/build_prototype.py` line 241 indexed
  `EDGE_POS[(frm, to)]` with no default — any new dependency edge would
  raise `KeyError`.
- **LEVELS:** `model/build_prototype.py` step 6 (lines 265–270) only
  ASSERTED the static template's LEVELS visit arrays matched the model;
  it did not generate them. Cycle 12's dummy-5th-theorem break test
  literally hand-edited the scratch template
  (`tpl.replace('visit:["sqrt2","sum"]', ...)`) — proof that admitting
  theorem #5 needed a hand-edit. Fixed in this cycle (see §2).

### (a)(ii) + (c) — check_committed_html.py HERE/HTML bug, already hotfixed post-pack in ed61bf558

**TRUE that the bug existed; VERIFIED already fixed, not redone.**
The repo version at `ed61bf558` was fetched via the GitHub connector
(`get_file_contents`, `model/check_committed_html.py`): it contains the
`_given` fix and NO unconditional `HERE / HTML`. SHA-256 of the remote
file: `8b6438caf7466647c210d426d5b4e4b9070e11e2a5feb826740e6fa577db353d`.
The local file descends from exactly that version — the diff between
remote and local shows ONLY this cycle's v13 edits (see §2). (c)
(CWD-independence) is likewise already satisfied by the hotfix; the only
remaining CWD work in this cycle was the v12→v13 reference change.

### (b) PASS WITH CHANGES — check_anchor_history.py Rule 4: tombstone_hashes removed/null silently skips the prefix check

**TRUE.** `model/check_anchor_history.py` lines 282–286: the guard was
`if isinstance(base_hashes, list) and isinstance(head_hashes, list)` —
if the HEAD anchor carried no list (removed or null), the whole Rule 4
prefix check was skipped silently. Fixed in this cycle (see §2) and
proven by break test 4 (§8).

### (d) FAIL — three expansion blockers

1. **R3b `== 1` — TRUE** (same evidence as (a)(i) above). FTA's
   theorem→theorem edge (sqrt2 -> fta) makes it 2.
2. **EDGE_POS direct index — TRUE** (same evidence as (a)(i) above).
3. **LEVELS not generated from model["pathways"] — TRUE** (same evidence
   as (a)(i) above).

### (e) Next: fix the (d) blockers + the Rule 4 type guard, THEN Wave 1

Done, in that order: fixes (§2) first, then the FTA admission (§3).

---

## 2. Fixes applied

- **(d)1 — R3b:** `model/test_prototype.py` line 211: `== 1` → `>= 1`,
  with a comment recording that the Cycle 12 log's claim was wrong and
  the file is the truth. Also updated the default HTML to v13.
- **(d)2 — EDGE_POS:** `model/build_prototype.py` step 3:
  `EDGE_POS[(frm, to)]` → `EDGE_POS.get((frm, to), (0.5, 0, -10))`
  (centred default). Proven by break test 2 (§8): the old indexing
  raises `KeyError` on the new pair, the fixed code builds and ships
  the edge at the default.
- **(d)3 — LEVELS derived:** `model/build_prototype.py` step 6 now
  derives the LEVELS visit arrays from `model["pathways"]` — per-pathway
  regex patch of `visit:[...]` in the LEVELS entry with the matching
  level number, compact JSON separators `(",", ":")`, asserting exactly
  one match per level, plus a cross-check that every legacy theorem id
  appears. No generated HTML is ever hand-edited. Proven by break test
  3 (§8): dropping FTA from the pathway drops it from the generated
  LEVELS, and R8 refuses the build.
- **(b) — Rule 4:** `model/check_anchor_history.py`: added
  `elif isinstance(base_hashes, list):` — an explicit failure
  ("tombstone_hashes missing in HEAD anchor: the BASE anchor pins
  per-tombstone hashes but the HEAD anchor carries none (removed or
  null) — a tombstone deletion must fail, never skip Rule 4") whenever
  the base pins hashes and the head carries none. Proven by break test
  4 (§8). (A base that predates the Cycle 12 pins has no such field, so
  the check is still skipped for that one transition only — unchanged.)
- **v12 → v13 references:** `build_prototype.py` OUT + docstring +
  Cycle 13 note, `test_prototype.py` default, `check_committed_html.py`
  default + docstring. Also fixed the stale "CI does NOT exist yet"
  sentence in `check_committed_html.py` (CI is live since Cycle 8, first
  green run #9 on 6 Dec 2026).
- **Pipeline self-label (own finding, not Gemini's):** the pipeline
  run record called itself "MATHNET Cycle 10" (4 strings in
  `lean-test/verify_pipeline.py`: module docstring, console header,
  two record literals). Fixed to "Cycle 13" and the pipeline re-run —
  the first run file (`run-20261206T003555075674Z.json`, PASS, 23
  checks) was deleted as superseded by the correctly-labelled re-run
  (`run-20261206T003638496123Z.json`); the re-run is identical except
  label + timestamps. Recorded honestly here, not hidden.
- **Pipeline unit-test fixture (found by running the suite, not by
  Gemini):** `lean-test/test_verify_pipeline.py`
  `test_wrapped_output` hardcoded the 5-declaration fixture and failed
  (`missing=['Nat.primeFactorsList_unique']`) once EXPECTED_DECLS grew
  to 6. Fixed by adding the FTA line to the fixture (wrapped mid-list,
  so the wrap path is still exercised). All other tests derive from
  EXPECTED_DECLS via `full_output()` and needed no change.

---

## 3. FTA admission (Wave 1, first theorem)

Admission Checklist, step by step (from the shared Doc — no invented steps):

**Step 1 — ≥2 independent source_party records, verified LIVE 6 Dec 2026:**
- Euclid / Heath-Joyce edition — Joyce VII.30 fetched live
  (http://aleph0.clarku.edu/~djoyce/elements/bookVII/propVII30.html):
  Euclid's lemma verbatim ("If a prime number measures the product of
  two numbers, it must measure one of the original numbers").
- Euclid / Heath-Joyce edition — Joyce IX.14 fetched live
  (http://aleph0.clarku.edu/~djoyce/elements/bookIX/propIX14.html):
  IX.14 verbatim, including its stated dependence on VII.30.
- Gauss — Disquisitiones Arithmeticae §16 (1801) fetched live
  (https://ancientlibrary.net/carl-friedrich-gauss-disquisitiones-arithmeticae-sectiones-iii/2/):
  "THEOREMA. Numerus compositus quicunque unico tantum modo in factores
  primos resolvi potest." + the full proof, including Gauss's own warning
  that uniqueness is usually assumed without proof ("perperam plerumque
  supponitur tacite").
- Mathlib community is a third party (formal) — MN-SRC-000008.

**Step 2 — Mathlib declaration, pinned rev fc4f59e577feb1a4956671bc04ac18aaaf8cd842:**
`Nat.primeFactorsList_unique`, `Mathlib/Data/Nat/Factors.lean`, **line 168**,
doc comment directly above it: "/-- **Fundamental theorem of arithmetic** -/".
Signature: `theorem primeFactorsList_unique {n: ℕ} {l: List ℕ} (h₁: prod l = n) (h₂: ∀ p ∈ l, Prime p): l ~ primeFactorsList n`.
Verified by grep against the local `.lake` checkout (confirmed at that rev).

**Step 3 — Lean file + pipeline:**
- `lean-test/leantest/Leantest/VerifyClassics.lean`: added
  `import Mathlib.Data.Nat.Factors`, example 5 (FTA, `List.Perm`
  spelled out), `#print axioms Nat.primeFactorsList_unique`, header
  "five classical theorems". New SHA-256
  `e18b33fa31ab27e0162a549c56f7dc7d0bf00e65575cd6caa962c800303e7c04`
  (old `ad407d7b…`).
- Direct type-check (`lake env lean Leantest/VerifyClassics.lean`,
  pinned toolchain): **exit 0 in 4m19.9s**; all six declarations depend
  only on `[propext, Classical.choice, Quot.sound]`, including
  `Nat.primeFactorsList_unique`.
- `lean-test/verify_pipeline.py`: `EXPECTED_DECLS` gained
  `"Nat.primeFactorsList_unique"` (one line); `VERIFY_MAX_AXIOMS`
  derives from it automatically.
- Pipeline run: **PASS, 23 checks, 0 failures** —
  `lean-test/runs/run-20261206T003638496123Z.json`, SHA-256
  `ff1ecfaa2ba0c39efbc7457a271db255b156eb53c6bbd68f9f0169af5977476f`
  (latest.json byte-identical). VerifyClassics step: exit 0 in 13.3s;
  axioms for FTA confirmed as the standard triple.

**Step 4 — Model records (single regeneration, see §9):**
- New: MN-THM-000005 (FTA, legacy_id "fta", level 3, authors Euclid +
  Gauss, status_sources MN-SRC-000016/17/18/08 — four sources, three
  parties); MN-PRF-000013 (Gauss §16, main proof, formalisation
  MN-FML-000006, dim3 → MN-VRF-000007); MN-FML-000006
  (`Nat.primeFactorsList_unique`, Factors.lean:168, verification_logs
  ["MN-VRF-000007"]); MN-VRF-000007 (minted from the real PASS run —
  see below); MN-SRC-000016 (Gauss §16), MN-SRC-000017 (Euclid VII.30),
  MN-SRC-000018 (Euclid IX.14); MN-CON-000005 (Carl Friedrich Gauss);
  MN-DEP-000009 (FTA→c-prime), MN-DEP-000010 (FTA→c-div),
  MN-DEP-000011 (sqrt2→FTA, the second theorem→theorem edge).
- Edited: MN-SRC-000008 supports_theorems += MN-THM-000005;
  MN-THM-000002 prerequisites += MN-THM-000005; MN-PRF-000006 ancestry
  FTA entry kind "text" → "theorem" + theorem_id MN-THM-000005 (the
  unmodelled dependency is now modelled — MN-BL-07 half-closed, see
  §11); MN-PTH-000003 steps [sqrt2, sum] → [sqrt2, fta, sum];
  graph_positions MN-THM-000005 = {x:545, y:430};
  environment.verify_file_sha256 → e18b33fa…; scope_note "Four" →
  "Five".
- **MN-VRF-000007 minted** from the real pipeline PASS run
  (run-20261206T003638496123Z.json): formal_proof_id MN-FML-000006,
  build_result success, axioms [propext, Classical.choice,
  Quot.sound], environment manifest naming the new VerifyClassics SHA,
  timestamp 2026-12-06T00:36:38Z, duration 13.3s. Minting is a MANUAL
  operator step — the pipeline never mints and never edits the model
  (Cycle 6 structural gap, recorded honestly).
- Chain: 63 → **74 entries** (11 new), cumulative
  `32d8ce8d6c1c` → `189777bf1e9c`, model SHA-256
  `b8866aefa384b9154471af6046fe83b36665e6f48ecaae8fcc8e6cb81fbe7c87`.
  Anchor re-written by `regenerate_chain.py` in ONE step from the
  Cycle 12 base (see §9 for why the two-step attempt was redone).
- Counts now: 5 theorems, 13 proofs, 6 formal proofs, 7 verification
  runs, 11 dependencies, 18 sources, 5 contributors, 3 pathways,
  5 concepts, 1 AI agent.

**Honest limit:** FTA's `human_review_status` is "unreviewed" — no human
specialist has reviewed the admission. That is the same status as the
other four theorems. The bar met is established literature + Lean
verification + the two-source rule, per the Directive; it is not
presented as human-reviewed.

---

## 4. Prototype v13

Built by `build_prototype.py` ONLY (never hand-edited). **80,925 bytes,
SHA-256 `843531a2f38fd5ebb0a09ef60e14f98d085eff9e895c4324b79aa2b95474dc91`.**
Footer counts (5, 13, 11, 2, 6, 7). LEVELS visit arrays contain 'fta'
(R8). NOT deployed — live artifact stays v7.

## 5. Pipeline status

Pipeline **v6** (no logic change in Cycle 13 — only the EXPECTED_DECLS
line and the Cycle 13 self-label). Latest run PASS, 23 checks, 0
failures (run-20261206T003638496123Z.json). The run file is committed
(T12c/T12f require it on disk).

## 6. Full final verification (real tree, 6 Dec 2026 ~01:00am)

All run after the final single regeneration + v13 rebuild:

- `python3 model/test_model.py` — **ALL TESTS PASS: 215 PASS, 0 FAIL**
  (T1–T14, incl. T14 Lean/model declaration match with all six
  declarations, T6b formal-proof visits, T12e/f/g latest.json
  cross-checks).
- `python3 model/build_prototype.py` — **SHIPPED
  generated-prototype-v13.html**; internal suite PASS.
- `python3 model/test_prototype.py` — **ALL CHECKS PASS: 14 PASS**
  (R0–R10 on v13; R3b "model theorem->theorem edges=2"; R7 footer
  (5, 13, 11, 2, 6, 7); R8 visit ids include 'fta'; R9 footer shows
  PASS — run-20261206T003638496123Z.json).
- `python3 model/query_model.py` — **QUERY OK**: 5 theorems, 11 edges,
  2 theorem→theorem edge(s).
- `python3 model/check_committed_html.py` — **FRESH**:
  generated-prototype-v13.html matches the model and latest.json.
- `python3 model/regenerate_chain.py --verify-only` — **chain OK, 74
  entries verify; anchor OK** (tip 5dda97330319, cumulative
  189777bf1e9c, tombstones 3f7472b17ed6, env 00af25c1113f,
  tombstone_count 1).
- `python3 model/check_anchor_history.py --base-model
  cycle13-work/previous-model-phase1.json --base-anchor
  cycle13-work/base-anchor-cycle12.json` — **ANCHOR HISTORY OK**
  (anchor pins the HEAD model, continuity holds, no count decreased).
  NOTE: the workspace is not a git checkout, so the no-argument form
  fails locally ("base ref 'HEAD~1' is not in this clone's git
  history" — fail-loud by design, Cycle 10). The explicit-base run is
  the local equivalent; CI runs the same script against HEAD~1 with
  fetch-depth 0.
- `python3 lean-test/test_verify_pipeline.py` — **71 tests, OK**
  (after the fixture fix in §2).

## 7. Spec

No spec amendment. `02-technical-specification.md` has no "4 theorems"
hardcode; the admission followed the frozen spec + the Admission
Checklist. The model README was updated (counts, QUERY OK line, gap
note — see §12); that is documentation, not a spec change.

## 8. Deliberate-break tests

All four in `cycle13-break-scripts/` (NOT in the repo). All PROVEN:

1. **R3b with 2 theorem→theorem edges** (`break_r3b_two_tt_edges.py`,
   exit 0): model has exactly 2 tt edges (MN-DEP-000008 sqrt2→
   pythagoras, MN-DEP-000011 sqrt2→fta); the OLD `== 1` assertion
   evaluates False (would fail), the fixed `>= 1` passes; suite R3b
   reports "edges=2".
2. **EDGE_POS default** (`break_edge_pos_default.py`, exit 0): the OLD
   direct index raises `KeyError` on the new pair ("c-contra", "fta");
   a scratch build with a genuinely new edge (MN-DEP-000012, FTA →
   c-contra) succeeds end-to-end (exit 0, suite PASS inside the build)
   and the edge ships as
   `["c-contra","fta","uses",0.5,0,-10]` — the centred default. (The
   first run of this script failed on its own regex: the last edge line
   carries no trailing comma. The build was correct; the test's regex
   was fixed to allow the optional comma and re-run green. Recorded
   here because the test, not the code, was wrong.)
3. **LEVELS derived from pathways** (`break_levels_derived.py`,
   exit 0): a scratch build with FTA removed from MN-PTH-000003 steps
   produces LEVELS whose visit ids are
   ['primes', 'pythagoras', 'sqrt2', 'sum'] — no 'fta' — and R8 refuses
   the build (exit non-zero, no output shipped). Positive control: the
   real v13 passes R8 with 'fta' in the visit arrays.
4. **Rule 4 tombstone_hashes removed/null** (`break_rule4_tombstone_missing.py`,
   exit 0): with `tombstone_hashes` REMOVED from the HEAD anchor, and
   again with it set to null, `check_anchor_history.py` exits 1 with
   the new explicit message ("tombstone_hashes missing in HEAD anchor:
   the BASE anchor pins per-tombstone hashes but the HEAD anchor
   carries none…"). The real anchor was restored afterwards and its
   SHA-256 re-verified byte-for-byte (`b88c596e7694…`).

## 9. Process notes (honest record)

- **The two-step anchor problem (found by running the checker, fixed
  properly):** the model edit was done in two phases (phase 1: FTA
  records; phase 2: mint MN-VRF-000007), each followed by its own
  `regenerate_chain` run. That left the anchor's `prev_*` fields
  pointing at the phase-1 intermediate (chain length 73), so
  `check_anchor_history.py` against the Cycle 12 base failed with 3
  continuity breaks — and CI (HEAD~1) would have failed the same way.
  A second attempt (single regeneration, but with the phase-2 anchor
  still on disk) fixed the chain prev fields but left 1 failure:
  `prev_environment_sha256` is read from the OLD anchor FILE on disk,
  which was already the phase-2 anchor. The correct fix, done third:
  restore BOTH the model and the anchor to the Cycle 12 base (model
  SHA verified `e86a6da19e57…`; anchor SHA verified `60650afc2148…`,
  matching the Cycle 12 pack), re-apply both phases, and run
  `regenerate_chain` ONCE. Anchor history then passes cleanly. The
  anchor was never hand-edited; `regenerate_chain.py` is the only
  writer. Lesson for future cycles: **one regeneration per cycle** —
  if a mint must follow a pipeline run, stage the model edits in files
  and re-chain once at the end.
- **Phase-1 intermediate state:** between the two phases the model
  failed T6a/T9b by design (MN-FML-000006 with empty verification_logs,
  MN-PRF-000013 dim3 pointing at an unminted VRF). It was NEVER
  committed and never built from; only the pipeline was run against it.
  The final model passes all suites (§6).
- **Sync-record gap (reconciled):** the sync record's newest entry was
  `844c3d7f`; the two hotfix commits after it (`a4974c9a`
  VerifyClassics.lean, `ed61bf558` freshness fix) had no record
  entries. Reconciled before pushing: live head verified as `ed61bf558`
  via `list_commits`; the remote contents of the two affected paths
  were fetched and diffed — remote VerifyClassics.lean SHA is
  `ad407d7b…` (the pinned old version) and the local diff is ONLY the
  FTA addition; remote check_committed_html.py SHA is
  `8b6438caf746…` and the local diff is ONLY the Cycle 13 v13 edits.
  No divergence on any other path (sync base `979f9720`; the only
  intervening commit, `fded330`, touched the workflow file via web UI).
- **The Cycle 12 log was wrong about R3b** (see §1) — the file is the
  truth, logs can err; every claim in this log was checked against disk.
- **The pipeline unit suite caught a real miss** (the wrapped-output
  fixture, §2) — the suite was run, not assumed.
- **Break-test scripts and scratch trees** (`cycle13-break-scripts/`,
  `cycle13-break-scratch-edge-pos/`, `cycle13-break-scratch-levels/`,
  `cycle13-work/`) are workspace scratch, NOT pushed. The scratch
  trees are siblings of `model/` (same depth) so TEMPLATE and
  latest.json resolve; the levels scratch shipped nothing (build
  refused by R8, by design).

---

## 10. Commit

**To be pushed via the GitHub connector push-files route** (content files
ONLY — never `.github/workflows/*` in the connector push):

- `model/mathnet-model-v1.json` (159,294 bytes)
- `model/chain-anchor.json` (1,840 bytes)
- `model/test_prototype.py` (25,483 bytes)
- `model/build_prototype.py` (33,563 bytes)
- `model/check_anchor_history.py` (14,922 bytes)
- `model/check_committed_html.py` (3,258 bytes)
- `model/README.md` (9,139 bytes)
- `model/generated-prototype-v13.html` (80,925 bytes)
- `lean-test/verify_pipeline.py` (57,504 bytes)
- `lean-test/test_verify_pipeline.py` (25,544 bytes)
- `lean-test/leantest/Leantest/VerifyClassics.lean` (5,544 bytes)
- `lean-test/runs/run-20261206T003638496123Z.json` (8,534 bytes)
- `lean-test/runs/latest.json` (8,534 bytes)
- `backlog.md` (36,901 bytes)
- `cycle-13-log.md` (this file)
- `cycle-13-evidence-pack.md` (483,356 bytes, 10,111 lines, SHA-256
  `28eadc5b3001d4039727fc1efcf4273533333c21fcb23658c37f9e36cbbe392c`,
  tail verified `--- END OF PACK ---`)

**NOT pushed via the connector** (workflow file — parent pushes via the
GitHub web UI, as in Cycles 8, 10 and 12):

`.github/workflows/mathnet-ci.yml` — exact diff vs the committed version
(head `ed61bf558`):

```diff
 # MATHNET CI gate (Cycle 8, backlog MN-BL-13; Cycle 10 hardening;
 # Cycle 12: suites are CWD-independent and the committed prototype
-# is v12).
+# is v13 — FTA admitted as theorem #5 in Cycle 13).
 ...
-        run: python3 model/test_prototype.py model/generated-prototype-v12.html
+        run: python3 model/test_prototype.py model/generated-prototype-v13.html
 ...
-        run: python3 model/check_committed_html.py model/generated-prototype-v12.html
+        run: python3 model/check_committed_html.py model/generated-prototype-v13.html
```

(3 changed hunks: header comment lines 1–3, step line 71, step line 74.
No step logic changed.)

**Commit SHAs (verified live):**
Content commit: `ec70f4fd7768acc599e5a915dd1357835faabad9` (16 paths,
head at push time, 6 Dec 2026 00:45:27Z — message "MATHNET Cycle 13:
Gemini Cycle 13 verdict fixes + FTA admitted as theorem #5 — R3b/
EDGE_POS/LEVELS expansion blockers, Rule 4 tombstone guard, pipeline
PASS (23 checks), prototype v13, evidence pack (Directive v2.0)").
Verified live: head is the new SHA, and the pushed model SHA-256
(`b8866aefa384…`) matches the local file byte-for-byte.
Confirmation commit: _this log update, pushed after the content commit
— SHA to be filled by the parent on verification, as in previous
cycles._
Workflow commit (web UI, parent): _not yet pushed — see the diff in §10
above; the parent pushes `.github/workflows/mathnet-ci.yml` via the GitHub
web UI._

**Note:** `model/generated-prototype-v12.html` is unchanged and stays in
the repo, consistent with earlier cycles keeping v5–v11 alongside the
current build. `cycle13-break-scripts/`, `cycle13-break-scratch-*/` and
`cycle13-work/` are workspace scratch, NOT pushed.

---

## 11. Open / blocked (unchanged unless noted)

- **CI after the Cycle 13 push — NOT YET OBSERVED.** The parent
  re-checks Actions after the content + workflow pushes. Do not claim CI
  passes until a real green run is seen. The workflow file still points
  at v12 until the parent pushes the v13 workflow via the web UI — CI
  will fail the Generated-HTML/freshness steps until then (they ask for
  v12 while the model now pins v13). That is expected, not a surprise.
- **MN-BL-09 — DONE (Cycle 13):** FTA admitted as MN-THM-000005.
- **MN-BL-07 — done (partial):** unique factorisation closed; Book VI
  similarity theory (MN-PRF-000012) still unmodelled.
- **MN-BL-10 — todo (was blocked):** unblocked by MN-BL-09, not
  started; FTA is Level 3, so no Level 4–6 material exists yet.
- **MN-BL-03** — exact 390px live verification of the artifact — still
  blocked (needs the live browser).
- **MN-BL-11** — independent-party Lean re-run — still blocked.
- **MN-BL-14** — verify Heath Vol. 3 Book X Appendix 27 locally — still
  blocked (Internet Archive NOT ACCESSIBLE).
- **MN-BL-06** (Mathlib doc URLs/DOI) — still todo.
- **Next:** Gemini Cycle 14 challenge of Cycle 13 (shared Doc), then
  Wave 1 continues — Euclid's lemma is the next candidate (per the
  Cycle 9 candidate list in the shared Doc).

## 12. Files changed in Cycle 13 (summary)

| File | Change |
|---|---|
| `model/mathnet-model-v1.json` | FTA admitted: +11 records (THM/PRF/FML/VRF/SRC×3/CON/DEP×3), 4 records edited, chain 63→74 |
| `model/chain-anchor.json` | Re-anchored in one step from the Cycle 12 base (74 entries, cumulative 189777bf1e9c) |
| `model/test_prototype.py` | R3b `== 1` → `>= 1`; default HTML v13 |
| `model/build_prototype.py` | EDGE_POS `.get` default; LEVELS derived from pathways; OUT v13 |
| `model/check_anchor_history.py` | Rule 4 explicit failure when HEAD tombstone_hashes is missing/null |
| `model/check_committed_html.py` | Default HTML v13; stale "CI does NOT exist yet" sentence fixed |
| `model/README.md` | Counts 5/13/6/7/11/18/5; QUERY OK line; unique-factorisation gap closed |
| `model/generated-prototype-v13.html` | NEW — built by build_prototype.py only (80,925 bytes) |
| `lean-test/verify_pipeline.py` | EXPECTED_DECLS + Nat.primeFactorsList_unique; "Cycle 10" self-label → "Cycle 13" |
| `lean-test/test_verify_pipeline.py` | Wrapped-output fixture + FTA line (6 declarations) |
| `lean-test/leantest/Leantest/VerifyClassics.lean` | FTA example + import + #print axioms (SHA e18b33fa…) |
| `lean-test/runs/run-20261206T003638496123Z.json` | NEW — pipeline PASS, 23 checks |
| `lean-test/runs/latest.json` | Points at the new run (byte-identical to it) |
| `backlog.md` | MN-BL-07 done (partial), MN-BL-09 done, MN-BL-10 todo (unblocked) |
| `.github/workflows/mathnet-ci.yml` | v12 → v13 refs (WEB UI ONLY, not in the connector push) |
| `cycle-13-log.md` | This file |
| `cycle-13-evidence-pack.md` | Evidence pack (every changed file in full) |

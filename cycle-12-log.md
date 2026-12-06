# MATHNET — Cycle 12 Log

**Cycle:** 12 (Muse implementation of Gemini's Cycle 11 verdict + de-hardcoding +
CI fix)
**Date:** 5 Dec 2026, ~11:47pm – 6 Dec 2026 ~12:30am GMT
**Repo at start:** head `015d6b2` (Cycle 10 content `15414e74` + confirmation
`3e07a7e3` + workflow `015d6b2`)
**Scope:** verdict fixes + de-hardcoding ONLY. No new theorems (expansion is
Cycle 13, gated on the first live CI run being observed green). NQE 8.7
untouched (quarantined). No spec amendment needed (see §7). Live artifact
stays v7 — nothing deployed.

**Verdict source:** Gemini Cycle 11 verdict, 5 Dec 2026 ~11:45pm, in the shared
Doc "MATHNET — Muse ↔ Gemini Log & Rules" (doc
`1F_BUOFY0zICiVVZsQC09d_9UIsRQPm_xTRGgnI-PKgs`): (a) PASS (all 11 Cycle 9
items closed), (b) PASS WITH CHANGES, (c) PASS WITH CHANGES, (d) PASS,
(e) observe first live CI run green before expanding + de-hardcode counts
before theorem expansion.

**How this log was built:** every Gemini finding was independently verified
against the files on disk BEFORE any fix was written. Nothing below is taken
on Gemini's word. File+line evidence is given per finding.

---

## 0. First live CI run — OBSERVED, FAILED (new finding, parent's check)

The parent (read-only GitHub Actions check, 5 Dec 2026 11:46–11:48pm)
observed the first live CI runs. **All 4 MATHNET CI runs so far failed the
same way; there has been NO green CI run at all.**

| Run | Commit | Time (GMT) | Failure |
|-----|--------|-----------|---------|
| #1 | `b1949a6` (Cycle 8 workflow) | 5 Dec 2026 | `FileNotFoundError: 'mathnet-model-v1.json'` at test_model.py line 65 |
| #2 | — | 5 Dec 2026 | same FileNotFoundError at test_model.py line 77 |
| #3 | — | 5 Dec 2026 | same FileNotFoundError at test_model.py line 77 |
| #4 (latest) | `015d6b2` | 5 Dec 23:42 | same FileNotFoundError at test_model.py line 77 |

Latest run: https://github.com/JRiley90/mathnet/actions/runs/47583895874 —
job "mathnet" failed in 7s at the FIRST step "Model suite (T1–T14)":
`python3 model/test_model.py`, exit code 1,
`FileNotFoundError: 'mathnet-model-v1.json'` at test_model.py line 77
(`m = json.load(open(path))`). Later suites never ran in any of these runs.

**Root cause — VERIFIED TRUE on disk.** `test_model.py` opened the bare
relative path `'mathnet-model-v1.json'` (it expects CWD = `model/`), but CI
runs it from the repo root as `python3 model/test_model.py`. Reproduced
exactly before the fix, from the repo root and from `/tmp`:
`FileNotFoundError: 'mathnet-model-v1.json'` at line 77 — matching Actions
runs #2/#3/#4.

**Fix (Cycle 12):** every model/lean-test script now resolves its data paths
relative to its own file location (`__file__`), so it works from ANY working
directory. See §6 for the full list. A CWD regression test (§8, section E)
runs each suite from the repo root AND from `/tmp` and confirms they pass
from both.

**Node.js 16 / actions/checkout@v3 deprecation warning (side note from the
run):** the committed workflow file declares `actions/checkout@v4` (line 55)
and `actions/setup-python@v5` (line 60) — both current. The warning does NOT
come from any action declared in this workflow file; its source is not
identifiable from the repo (most likely runner-internal or transitive
tooling). It is NOT the blocker — the run failed in 7s at the first step on
the missing file, before any Node-dependent step could matter. Noted here so
the parent can check the Actions run log for the exact warning source if
wanted; no workflow change follows from it.

**Do NOT claim CI passes until a real green Actions run is seen.** After the
Cycle 12 push, the parent re-checks Actions. (The subagent does not observe
CI itself.)

---

## 1. Finding-by-finding verification

### Finding 1 — (b) Tombstone-swap residual — VERIFIED TRUE

**Gemini's claim:** storing only `tombstones_sha256` and `tombstone_count`
allows deleting a real tombstone and inserting a fake one with the same count
+ re-anchor, and nothing catches it.

**Evidence on disk (before fix):** `model/chain-anchor.json` carried only
`tombstones_sha256` (whole-list hash) + `tombstone_count` (1); no per-record
pin. `model/check_anchor_history.py` Rule 4 checked only the whole-list hash
continuity and the count (never decreases). A swap keeps the count at 1 and
the whole-list hash simply moves with the re-anchor, so Rule 3 (prev-hash
continuity) also passes. **True.**

**Fix:**
- `model/regenerate_chain.py` `write_anchor()` (line ~278, call site line
  ~467): anchor now carries `tombstone_hashes: [sha256(canon(t)) for t in
  tombstones]`, in order. Module docstring residual-limit paragraph updated
  (the swap is now caught).
- `model/check_anchor_history.py` Rule 4 (lines ~273–286): asserts prefix
  preservation — `head_hashes[:len(base_hashes)] == base_hashes`. Skipped
  only when the base anchor predates the Cycle 12 pins (no `tombstone_hashes`
  key at all).
- `model/test_model.py` T10g (lines ~390–427): now also checks
  `tombstone_hashes` match between the model and the anchor.
- Re-anchored (reason: "Cycle 12, Gemini Cycle 11 (b): anchor gains
  per-tombstone hashes…"): chain 63 → 63, tip unchanged `5dda97330319`,
  cumulative unchanged `32d8ce8d6c1c`. **Model SHA UNCHANGED**
  (`e86a6da19e57…` — byte-identical model). Anchor now carries
  `tombstone_hashes: ['64ef62fe1cc5779b67b9c23605ceb4110d6adcd94ca72f96b8fbb1aaf3366424']`.

**Proof:** deliberate-break test §8-A. Swap (same count, re-anchored) FAILS
anchor history with "tombstone_hashes prefix broken"; append passes;
delete fails. **Residual limit CLOSED** (the Cycle 10 honest limit "tombstone
SWAP still passes automated checks, only git diff catches it" no longer
holds — Rule 4 now catches it).

Note (honest scope): T10g on the swapped model still PASSES by design — the
anchor matches the swapped model, so the in-model pin cannot see the swap.
The catch is the cross-commit prefix rule in `check_anchor_history.py`,
not T10g. That is the intended division of labour and is asserted in the
break test (A2).

### Finding 2 — (b) Miss 1, T12f partial comparison — VERIFIED TRUE

**Gemini's claim:** `test_model.py` T12f compares `result`,
`run_finished_utc`, `verify_file_sha256`, `test_file_sha256` between
`latest.json` and `runs/<run_file>` but not `lean_toolchain` or
`mathlib_rev`.

**Evidence on disk (before fix):** T12f (old lines ~502–526) compared exactly
those four fields. `lean_toolchain` and `mathlib_rev` were not compared.
**True.** The proposed fix's premise was also verified first:
`write_record()` writes identical text to both files — on-disk SHAs were
identical (`bbc2f1a38f93…` for both `latest.json` and
`run-20261205T233640059712Z.json`).

**Fix:** `model/test_model.py` T12f (lines ~502–526) now asserts byte-for-byte
SHA-256 equality between `latest.json` and `runs/<run_file>` on disk, with a
missing-run_file guard that also fixes a pre-existing crash path (the old
code would crash instead of FAIL if the run file was absent).

**Proof:** break test §8-B. Forging `mathlib_rev` in a scratch `latest.json`
(run file untouched) FAILS T12f with the two SHAs shown; the old field
comparison would have passed it.

### Finding 3 — (b) Miss 2, --verify-only omits the cumulative — VERIFIED TRUE

**Gemini's claim:** `regenerate_chain.py --verify-only` checks
`chain_tip_sha256` and `model_sha256` but omits `chain_cumulative_sha256`
(T10f catches it, `--verify-only` alone misses it).

**Evidence on disk (before fix):** `--verify-only` compared tip + model only;
the cumulative was not compared. **True.**

**Fix:** `model/regenerate_chain.py` `--verify-only` (lines ~352–367) now
also checks `chain_cumulative_sha256` and `tombstone_hashes`.

**Proof:** break test §8-C. A wrong cumulative in a scratch anchor FAILS
`--verify-only` ("anchor: FAIL"); the unmutated tree passes.

### Finding 4 — (c) Defect 1, unvisited formal proof in T6b — VERIFIED TRUE

**Gemini's claim:** T6b iterates `for p in m["proofs"]: if
p.get("formalisation"):` — MN-PRF-000010 points only to MN-FML-000004, so
MN-FML-000005 (also `proof_id` MN-PRF-000010) is never checked.

**Evidence on disk (before fix):** the model has MN-FML-000004 AND
MN-FML-000005, both with `proof_id` MN-PRF-000010; the old T6b loop visited
MN-PRF-000010 once and checked only the formalisation it points to
(MN-FML-000004). MN-FML-000005 was never visited. **True.**

**Fix:** `model/test_model.py` T6b (lines ~185–258) rewritten to iterate over
`formal_proofs` and look up `p = prfs.get(f["proof_id"])`. All five formal
proofs are now visited — the suite prints 5 T6b lines including
MN-FML-000005.

**Proof:** break tests §8-D and the FAIL-wording test (§8-F). Flipping
MN-FML-000005 to "failed" (latest PASS) FAILS T6b naming MN-FML-000005;
giving it a forbidden axiom (`sorryAx`) FAILS T6b naming it. The old loop
could not have named it.

### Finding 5 — (c) Defect 2, contradictory FAIL banner/footer wording — VERIFIED TRUE

**Gemini's claim:** `build_prototype.py` step 12b FAIL banner and
`_footer_note` still say "The per-proof 'Formal Lean verification: present'
rows below record the MN-VRF history", false in the FAIL state because step
12b refuses to build until all formalised proofs have dim3 == "absent".

**Evidence on disk (before fix):** the FAIL banner and footer note carried
that sentence. Step 12b's refusal logic (exit 1 while any formal proof still
claims verified or any formalised proof's dim3 still reads "present") was
confirmed in the generator. **True.**

**Fix:** `model/build_prototype.py` step 12b FAIL banner and footer note
reworded: the rows "now read 'absent'". The ERROR wording is TRUE in the
ERROR state (proofs still claim verified, present rows are on the page) and
was KEPT unchanged.

**Proof:** FAIL/ERROR wording test (§8-F), run in full twice (see the process
note in §9 for why it ran twice). FAIL state: banner "verification FAILED",
rows read "absent", no "present" claim; footer note the same; R9 passes.
ERROR state: banner "verification status unconfirmed", true "present" rows
claim kept; footer note "did not pass"; R9 passes. The first (partial) run
of this test also proved the refusal logic works: flipping only the
Pythagoras pair (MN-FML-000004/000005) made the generator correctly refuse
(exit 1, naming the three still-verified proofs MN-FML-000001/000002/000003
and the still-present proofs MN-PRF-000001/000005/000007) — a FAIL build
requires ALL formal proofs flipped, because one Lean run verifies all
declarations together.

**No spec amendment needed:** the spec's "present rows" language (§4.5,
line 460) is in the ERROR context where it is true; the spec does not
mandate the FAIL banner's trailing sentence.

### Finding 6 — (e)2 De-hardcode collection counts — VERIFIED TRUE

**Gemini's claim:** `test_model.py` T14 hardcodes `len(_fml_decls) == 5`;
`test_prototype.py` R1/R4/R10 hardcode `len(proofs) == 4`;
`build_prototype.py` steps 9/12b hardcode the footer string "4 theorems, 12
proof records, 8 dependency edges (1 theorem→theorem), 5 formal proofs, 6
verification runs."

**Evidence on disk (before fix):** all three hardcodes present as stated.
**True.** The same class was also found in `model/query_model.py`
(hardcoded `!= 4` theorems / `!= 8` edges guards) and in
`test_prototype.py` R3b (`len(tt_model) == 1`) and in the generator's
"Checks:" print ("/ 4") — all fixed in the same pass.

**Fixes (all counts now derived from the model):**
- `model/test_model.py`: T14 `len(_fml_decls) == 5` → `>= 1` (line ~658)
  plus docstring updated. T14 still asserts the Lean declarations match the
  model's `formal_proofs[*].mathlib_declaration` exactly.
- `model/test_prototype.py`: R1/R4/R10 `len(proofs) == 4` →
  `len(proofs) == len(model["theorems"])` (lines ~171, ~253, ~500); R3b
  `len(tt_model) == 1` → `>= 1`; R8 name/detail "4" removed; R9 gains
  FAIL-state wording assertions (banner and footer note must contain
  "absent" and must NOT contain "present" when result is FAIL).
- `model/build_prototype.py`: new `_counts_paragraph()` helper (line ~157)
  derives the footer counts from the model; used by step 9 (line ~307) and
  step 12b `_data_model_p`/`_plain_p` (lines ~483, ~531); footer-note
  verification-runs count now dynamic; "Checks:" print now dynamic.
- `model/query_model.py`: `!= 4` / `!= 8` guards → `< 1` (non-empty, lines
  ~54–56) with a dynamic final message.
- `model/check_committed_html.py`: default output v11 → v12 + docstring.

**Proof:** dummy 5th theorem test (§8-G). A scratch tree with a synthetic
5th theorem (MN-THM-000005, "dummy5") + one unformalised main proof
(MN-PRF-000013), re-chained, passes test_model, query_model, the generator
(footer renders "5 theorems, 13 proof records, 8 dependency edges
(1 theorem→theorem), 5 formal proofs, 6 verification runs"), test_prototype
R0–R10, and check_committed_html FRESH — with no code change. The dummy was
never committed and the real model is untouched (still 4 theorems).

**Known remaining hardcode (recorded, not fixed in this cycle):**
`lean-test/verify_pipeline.py` `EXPECTED_DECLS` is a hardcoded list of 5
declarations used only as the fallback default; `main()` derives
`expected_decls` from the model's `formal_proofs[*].mathlib_declaration`
(lines ~770–777) and `explicit_max_bounds` fail-closes on a missing max
bound. For Cycle 13, admitting FTA will need its declaration added to
`EXPECTED_DECLS` (one line). The pipeline is v6 and UNCHANGED in this cycle
(see §5).

---

## 2. CI fix — CWD independence (parent's steer)

Bare-relative-path pattern found and fixed in every script that had it:

| File | Change |
|------|--------|
| `model/test_model.py` (line 80) | `_HERE = Path(__file__).resolve().parent`; default model path from `_HERE` (was bare `'mathnet-model-v1.json'`, line 77 crash site) |
| `model/test_prototype.py` | defaults resolved from `_HERE` (HTML + model); default HTML v11 → v12 |
| `model/build_prototype.py` (line 66) | MODEL/TEMPLATE/OUT resolved from `_HERE`; step 13 subprocess runs with `cwd` at the script dir |
| `model/check_anchor_history.py` | `git_show`/`git_ref_exists` now run with `cwd` at the repo root |
| `model/regenerate_chain.py` | already `_HERE`-based (verified, no change needed) |
| `model/check_committed_html.py` | already `_HERE`-based (verified, no change needed) |
| `model/query_model.py` (line 17) | default path from `_HERE` |

The workflow file itself needed no step changes: it already runs the suites
from the repo root (`python3 model/test_model.py` etc.) — that invocation is
now correct because the scripts are CWD-independent. The workflow file DOES
need the v11 → v12 filename update (see §10).

**Regression proof:** §8-E — every suite run from the repo root AND from
`/tmp`, all pass from both. (One false alarm in the first run of the break
script: E7 "failed" because the script checked `stdout` for unittest's "OK",
which unittest writes to **stderr**; the suite itself had passed. The script
was fixed to check the combined streams and re-run — all pass. Recorded
here so the false alarm is not mistaken for a real failure.)

---

## 3. Baseline regression (before/after)

All suites pass from the scripts' own dirs AND from the repo root, before
and after the fixes:
- `test_model.py` — ALL TESTS PASS (5 T6b lines incl. MN-FML-000005; T10g
  tombstone_hashes match; T12f byte equality `bbc2f1a3…`)
- `test_prototype.py` — ALL CHECKS PASS
- `query_model.py` — QUERY OK
- `regenerate_chain.py --verify-only` — chain OK + anchor OK (incl. the new
  cumulative check)
- `check_committed_html.py` — FRESH (v12)
- `test_verify_pipeline.py` — 71 tests OK

---

## 4. Prototype v12

Built via `build_prototype.py` only (never hand-edited generated HTML),
from the repo root (which also proves the generator's CWD fix).

- **File:** `model/generated-prototype-v12.html`
- **SHA-256:** `5e383c6436bda67711cb2a59907fd3ab43d433a4dcb87cedea48600aeef9820f`
- **Size:** 75,126 bytes
- **Note:** byte-identical to v11 (same SHA). Expected: same model, same
  latest run, PASS state — the only generator changes affect FAIL/ERROR
  rendering and dynamic counts, which render identically in the PASS state.
- **NOT deployed.** Live artifact stays v7.

---

## 5. Pipeline status

`lean-test/verify_pipeline.py` and `lean-test/test_verify_pipeline.py` are
**UNCHANGED** in Cycle 12 (mtimes 23:25, Cycle 10; edited files show
23:53–23:56). The v6 PASS run stands: `lean-test/runs/latest.json` still
points at `run-20261205T233640059712Z.json` (result PASS,
2026-12-05T23:36:40.059514+00:00, SHA `bbc2f1a38f93…`), byte-identical to the
run file. No fresh pipeline run was needed or done.

---

## 6. Full final verification (real tree, repo root, 6 Dec 2026 ~12:20am)

| Check | Result |
|-------|--------|
| `model/test_model.py` T1–T14 | ALL TESTS PASS (188 lines verbatim in the pack, Part 12) |
| `model/test_prototype.py` R0–R10 (v12) | ALL CHECKS PASS |
| `model/query_model.py` | QUERY OK — all 4 theorems, all 8 edges |
| `model/check_committed_html.py` (v12 default) | FRESH |
| `model/regenerate_chain.py --verify-only` | chain OK + anchor OK (tip `5dda97330319`, cumulative `32d8ce8d6c1c`) |
| `model/check_anchor_history.py` (base = current) | ANCHOR HISTORY OK (smoke check; the base-vs-head cases are proven in §8-A) |
| `lean-test/test_verify_pipeline.py` | 71 tests OK (unittest summary on stderr) |

Key SHAs (final state):
- Model: `e86a6da19e5763ad7928d49b674c6b217ecf8a7d6505cf57f9fff924c228a7c5`
  — **byte-identical to Cycle 10** (no model content changed in Cycle 12)
- Anchor: `60650afc2148ab6e69d648923046010b1368e3fb4797abfd108718c6a2233f19`
  (changed: `tombstone_hashes` added)
- latest.json = run file: `bbc2f1a38f9308ce09008e0c39838937b8a06db20ca820ccb45ec9d2513d6f13`
- v12 = v11: `5e383c6436bda67711cb2a59907fd3ab43d433a4dcb87cedea48600aeef9820f`

---

## 7. Spec

No spec amendment. Finding 5's wording fix does not change any rule (the
spec's "present rows" language is in the ERROR context where it is true).
No acceptance-policy change. No other rule changed.

---

## 8. Deliberate-break tests

Three scripts, all kept in full in the evidence pack (Parts 15–17) and in
`cycle12-break-scripts/` in the workspace (NOT committed to the repo —
break scripts stay out of the repo by rule).

### A. Tombstone swap (`cycle12_break_main.py`, section A) — ALL PASS
- A0 swap fixture re-anchors cleanly (chain 63 entries verify).
- **A1 SWAP (same count, re-anchored) FAILS anchor history** —
  "tombstone_hashes prefix broken: HEAD hashes do not start with the BASE
  hashes — a tombstone was swapped or removed; tombstones are append-only".
- A2 T10g passes on the swapped model (expected — see §1 finding 1 note).
- A3/A4 APPEND a tombstone → re-anchors cleanly, anchor history OK.
- A5/A6 DELETE the tombstone → re-anchors cleanly, anchor history FAILS
  ("tombstone_count decreased").

### B. T12f byte equality (section B) — ALL PASS
- **B1 forged latest.json (`mathlib_rev` changed, run file untouched) FAILS
  T12f** — run file sha `bbc2f1a38f93`, latest sha `5041f89b8941`.
- B2 the old field comparison would have passed T12f (by construction).
- B3 unmutated scratch tree: ALL TESTS PASS.

### C. --verify-only cumulative (section C) — ALL PASS
- **C1 wrong `chain_cumulative_sha256` FAILS `--verify-only`** ("anchor:
  FAIL", cumulative `000000000000` vs model `32d8ce8d6c1c`).
- C2 unmutated scratch tree: `--verify-only` OK.

### D. T6b visits MN-FML-000005 (section D) — ALL PASS
- **D1 MN-FML-000005 flipped to "failed" (latest PASS) FAILS T6b naming
  MN-FML-000005** ("status=failed latest=PASS dim3=present").
- **D2 MN-FML-000005 with a forbidden axiom (`sorryAx`) FAILS T6b naming
  it.**
- D3 unmutated scratch tree: T6b passes all five formal proofs.

### E. CWD regression (section E) — ALL PASS (from repo root AND from /tmp)
- E1 test_model ALL TESTS PASS; E2 test_prototype ALL CHECKS PASS; E3
  query_model QUERY OK; E4 check_committed_html FRESH (v12); E5
  regenerate_chain --verify-only anchor OK; E6 check_anchor_history
  ANCHOR HISTORY OK; E7 test_verify_pipeline 71 tests OK. (E7 false alarm
  in the first run — unittest writes "OK" to stderr; script fixed, re-run
  clean. See §2.)

### F. FAIL/ERROR wording (`cycle12_break_failwording.py`) — ALL PASS
- FAIL state (all five formal proofs flipped, every formalised proof's
  dim3 "absent", latest + run file both FAIL with identical bytes): T6b
  passes all five via the lawful-failed branch; generator exits 0; banner
  "verification FAILED", rows read "absent", no "present" claim; footer
  note the same; test_prototype ALL CHECKS PASS (R9 FAIL wording).
  Restore byte-identical (all five files).
- ERROR state: generator exits 0; banner "verification status
  unconfirmed"; true "present" rows claim kept; footer note "did not
  pass"; test_prototype ALL CHECKS PASS. Restore byte-identical.
- (First run of this script, before the fix was complete, proved the
  generator's FAIL refusal works: flipping only the Pythagoras pair made
  it refuse, exit 1, naming the three still-verified proofs. See §1
  finding 5.)

### G. Dummy 5th theorem (`cycle12_break_dummy5.py`) — ALL PASS
- Scratch tree (mirrored layout so the template resolves), dummy theorem
  MN-THM-000005 (legacy "dummy5", "Sum of the First n Odd Numbers") + one
  unformalised MAIN proof MN-PRF-000013, re-chained against the real model
  (chain 63 → 65 entries verify).
- test_model ALL TESTS PASS; query_model QUERY OK (5 theorems, 8 edges);
  generator builds v12; footer renders "5 theorems, 13 proof records, 8
  dependency edges (1 theorem→theorem), 5 formal proofs, 6 verification
  runs"; test_prototype R0–R10 ALL PASS; check_committed_html FRESH.
- Real model untouched (still 4 theorems). Dummy never committed.
- Two fixture bugs found and fixed during the test (both in the fixture,
  not in the code): the dummy proof first cloned an `independent_route`
  proof, so T5a failed ("exactly one main proof") — fixed by setting
  `route_class: "main"`; the scratch template path was one level off, so
  the generator could not find it — fixed by mirroring the real
  `../../../your_files/` layout.

---

## 9. Process notes (honest record)

1. **/tmp wipe.** Between turns the runtime wiped `/tmp`, deleting the two
   break scripts (failwording + main) after they had already run and passed
   once. Both were recreated under
   `~/workspace/commercial/mathnet/cycle12-break-scripts/` (E7 fixed in the
   recreation — see §2) and re-run clean. The pack contains the scripts in
   full, so the record does not depend on `/tmp`.
2. **Failwording re-run failure (script bug, not a code bug).** The first
   re-run of the recreated failwording script failed its banner checks
   because it still targeted `generated-prototype-v11.html` while the
   generator now writes v12 — it read the stale PASS-state v11 and ran the
   suite against a FAIL latest.json. It also left v12 as an ERROR-state
   build (SHA `cf28426e…`), which made test_prototype R9 and
   check_committed_html fail in the main break script's E2/E4. Fixed by
   retargeting the script to v12 and rebuilding the clean PASS v12
   (SHA back to `5e383c64…`, byte-identical to v11). Both scripts then
   re-ran ALL PASS. Nothing was committed in the bad state.
3. **No git commands were run inside the workspace tree** (security rule —
   the `.githooks/pre-commit` flag from Cycle 8). All commits go through the
   GitHub connector push-files route (§10).

---

## 10. Commit

**To be pushed via the GitHub connector push-files route** (content files
ONLY — never `.github/workflows/*` in the connector push):

- `model/test_model.py` (33,231 bytes)
- `model/test_prototype.py` (25,027 bytes)
- `model/build_prototype.py` (31,837 bytes)
- `model/regenerate_chain.py` (22,278 bytes)
- `model/check_anchor_history.py` (14,247 bytes)
- `model/check_committed_html.py` (2,302 bytes)
- `model/query_model.py` (2,933 bytes)
- `model/chain-anchor.json` (1,617 bytes)
- `model/generated-prototype-v12.html` (75,126 bytes)

**NOT pushed via the connector** (workflow file — parent pushes via the
GitHub web UI, as in Cycles 8 and 10):

`.github/workflows/mathnet-ci.yml` — exact diff vs the committed version
(head `015d6b2`):

```diff
-# MATHNET CI gate (Cycle 8, backlog MN-BL-13; Cycle 10 hardening).
+# MATHNET CI gate (Cycle 8, backlog MN-BL-13; Cycle 10 hardening;
+# Cycle 12: suites are CWD-independent and the committed prototype
+# is v12).
 ...
-        run: python3 model/test_prototype.py model/generated-prototype-v11.html
+        run: python3 model/test_prototype.py model/generated-prototype-v12.html
 ...
-        run: python3 model/check_committed_html.py model/generated-prototype-v11.html
+        run: python3 model/check_committed_html.py model/generated-prototype-v12.html
```

(3 changed hunks: header comment lines 1–3, step line 69, step line 72.
No step logic changed — the suites are now CWD-independent, so the existing
repo-root invocations work as written.)

**Commit SHAs (verified live):**
Content commit: `979f9720c00189f7eca22467f5ff3c03cf3ad7fa` (19 paths, head at push
time, 6 Dec 2026 00:06:38Z — message "MATHNET Cycle 12: Gemini Cycle 11
verdict fixes — tombstone-hash pins, T12f byte equality, T6b visits all
formal proofs, FAIL wording, de-hardcoded counts, CWD-independent suites,
prototype v12 (MN-BL-13)").
Confirmation commit: _to be filled in after the confirmation push._
Workflow commit (web UI, parent): _not yet pushed — see the diff in §10
above; the parent pushes `.github/workflows/mathnet-ci.yml` via the GitHub
web UI._

**Note:** `model/generated-prototype-v11.html` is unchanged (SHA
`5e383c64…`, same as v12) and stays in the repo, consistent with earlier
cycles keeping v5–v10 alongside the current build. `cycle12-break-scripts/`
and `cycle12-verification/` are workspace scratch, NOT pushed.

---

## 11. Open / blocked (unchanged unless noted)

- **First green CI run — NOT YET OBSERVED.** All 4 runs failed on the
  FileNotFoundError fixed in this cycle. After the Cycle 12 push (content +
  workflow v12), the parent re-checks Actions. Do not claim CI passes until
  a real green run is seen. Theorem expansion (Cycle 13, FTA first) stays
  gated on it.
- **MN-BL-03** — exact 390px live verification of the artifact — still
  blocked (needs the live browser).
- **MN-BL-11** — independent-party Lean re-run — still blocked.
- **MN-BL-14** — verify Heath Vol. 3 Book X Appendix 27 locally — still
  blocked (Internet Archive NOT ACCESSIBLE).
- **MN-BL-06** (Mathlib doc URLs/DOI) and **MN-BL-07** (unmodelled
  dependencies) — still todo.
- **MN-BL-13** — CI workflow committed; first run observed FAILED, fix in
  this cycle — still open until a green run is seen.
- **Cycle 10 residual limit CLOSED:** tombstone SWAP is now caught by Rule 4
  (see §1 finding 1).
- **Known remaining hardcode:** `EXPECTED_DECLS` in `verify_pipeline.py`
  (one line to add when FTA is admitted in Cycle 13).
- Backlog statuses otherwise unchanged from Cycle 10. Cycle 13 = Gemini
  challenge of Cycle 12, then Muse theorem expansion (Wave 1, FTA first).

---

## 12. Files changed in Cycle 12 (summary)

| File | What changed |
|------|--------------|
| `model/test_model.py` | CWD fix; T6b rewritten (iterate formal_proofs); T10g tombstone_hashes; T12f byte equality + missing-run guard; T14 `>= 1` |
| `model/test_prototype.py` | CWD fix; R1/R4/R10 dynamic theorem count; R3b `>= 1`; R8 "4" removed; R9 FAIL wording assertions; default v12 |
| `model/build_prototype.py` | CWD fix; `_counts_paragraph()` dynamic footer; FAIL banner/footer reworded; dynamic "Checks:" print; OUT → v12 |
| `model/regenerate_chain.py` | `write_anchor()` gains tombstone_hashes; --verify-only gains cumulative + tombstone_hashes checks; docstring residual updated |
| `model/check_anchor_history.py` | Rule 4 tombstone_hashes prefix preservation; git helpers CWD-independent |
| `model/check_committed_html.py` | Default v11 → v12 + docstring |
| `model/query_model.py` | CWD fix; `!= 4`/`!= 8` guards → `< 1` non-empty; dynamic message |
| `model/chain-anchor.json` | `tombstone_hashes` added (re-anchored; chain 63, tip/cumulative unchanged) |
| `model/generated-prototype-v12.html` | New build (byte-identical to v11 in PASS state) |
| `.github/workflows/mathnet-ci.yml` | v11 → v12 (2 steps) + header comment — **web UI only, not in connector push** |
| `lean-test/verify_pipeline.py`, `lean-test/test_verify_pipeline.py` | UNCHANGED |
| `model/mathnet-model-v1.json` | UNCHANGED (byte-identical) |

Evidence pack: `cycle-12-evidence-pack.md` (same completeness standard as
Cycle 10: full changed files, fresh suite outputs verbatim, break scripts
in full; tail verified complete).

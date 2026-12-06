# MATHNET — Cycle 15 Log

**Date:** 6 Dec 2026, ~01:26–02:00am (implementation agent).
**Scope:** Gemini's Cycle 15 verdict fixes + admit Bézout's Identity as
theorem #7 (Wave 1, third theorem).
**Rule in force:** Jake's no-upload-before-verification rule (6 Dec 2026
~01:25am) — **NOTHING was pushed. No GitHub push, no workflow push, no
upload of any kind. Everything in this cycle is on disk only.** The
parent uploads ONCE after Gemini verifies the evidence pack. Repo head
stays 7ad0213 through this cycle. **No CI run exists for this cycle
yet — do NOT claim CI passes.**
**Live artifact:** still v7 (NOT deployed; v15 is on disk only).

## 1. Finding-by-finding verification

Every Gemini Cycle 15 finding was verified against disk BEFORE any fix.
All five were TRUE. None was wrong, none was skipped.

### (a) PASS WITH CHANGES — Cycle 14 items closed; TWO changes needed
1. **MN-VRF-000008.log "PASS, 23 checks" → "24 checks" — TRUE.**
   The run record `lean-test/runs/run-20261206T010428165672Z.json` has
   `len(checks) == 24` and `failures == []`; `cycle-14-log.md` §3
   records 24 checks. The model record said 23 — the Cycle 14 mint
   script hardcoded "23 checks" while its run file had 24. Fixed in
   the single Cycle 15 regeneration (log now reads "PASS, 24 checks").
   Lesson recorded in the staging script and in the mint: duration and
   check count are now read FROM THE RUN FILE, never hardcoded.
2. **The critical var POS JS SyntaxError — TRUE** (see (c) below).
- Pack discrepancy 1: Cycle 14 pack PART 12 pasted the v13 workflow
  file while its header claimed v13→v14. TRUE — the pack is a record
  of the cycle's disk state; the workflow change lives in the web-UI
  push. For THIS cycle's pack, PART 12 is a "pending upload" section:
  the exact v14→v15 workflow diff, stated plainly as NOT yet pushed
  (see §10 below). No workflow file is pasted as if it were disk
  state.

### (b) PASS WITH CHANGES — T13f gaps in model/test_model.py
1. **T13f filtered `_tt` by `d.get("relationship") == "depends_on"`
   only — TRUE.** `model/test_model.py` ~line 584 (Cycle 14 code).
   A theorem→theorem MN-DEP edge with another valid spec §3.2.6
   relationship (`proves_using`, `generalises`, `specialises`,
   `uses_definition`, `enables`) was ignored. Fixed: T13f now covers
   ALL theorem→theorem edges whatever their valid relationship, and
   asserts each one's relationship is in the §3.2.6 set
   (`depends_on / generalises / specialises / uses_definition /
   proves_using / enables` — read from `02-technical-specification.md`
   §3.2.6, not guessed).
2. **T13f did not reject cycles or duplicate edges — TRUE.** No cycle
   or duplicate check existed. Fixed: T13f now asserts (i) no
   duplicate `(from_id, to_id)` theorem→theorem pair, (ii) the
   theorem→theorem graph is acyclic (depth-first search; a self-loop
   A -> A is a cycle of length 1). Proven by break tests (§8):
   a 2-cycle, a duplicate edge and a self-loop each FAIL T13f.

### (c) FAIL — CRITICAL BUG: var POS unquoted JS object keys — TRUE
Verified on disk before fixing. `model/generated-prototype-v14.html`
line 445:
`var POS = { primes:{x:290,y:225}, sqrt2:{x:545,y:225}, sum:{x:775,y:265}, pythagoras:{x:290,y:430}, fta:{x:545,y:430}, euclid-lemma:{x:775,y:430}};`
The unquoted `euclid-lemma` key is invalid JavaScript (a hyphen is
subtraction in an unquoted key) — a SyntaxError that breaks the entire
`<script>` block, i.e. the whole app UI, in a browser. The Cycle 14
R8 regex change (`[\w-]+`) MASKED the bug instead of catching it: the
regex could "see" the hyphenated key but never checked the JavaScript
was valid. Proven by the new suite run against the old v14 file (§8):
R8 FAIL (POS ids=[]) and R11 FAIL (`node --check FAILED` at the POS
line). Fixed FIRST, before the admission (§2).

### (d) PASS WITH CHANGES — Euclid's Lemma admission verified
Sources, Mathlib declaration, axioms, MN-VRF-000008 duration 26.6s,
single regeneration 74 → 81 — all verified TRUE against disk. Same
minor log fix as (a)1 (done).

### (e) Next: fix var POS immediately + log fix + T13f cycle/duplicate check, then Wave 1 continues — Bézout's Identity (Int.gcd_eq_gcd_ab) next
Done — see §2 and §3.

## 2. Fixes applied

### 2.1 var POS — quoted keys + real JS syntax check (Gemini (c), fix FIRST)
- `model/build_prototype.py` step 4: POS is now emitted with
  `json.dumps(...)` — quoted string keys, valid JSON/JS for ANY
  identifier shape (hyphens included). v15 line 448:
  `var POS = {"primes": {"x": 290, "y": 225}, …, "euclid-lemma": {"x": 775, "y": 430}, "bezout": {"x": 545, "y": 265}};`
- `model/test_prototype.py` R8: POS is now parsed with
  `extract_js_array(html, "POS")` (real `json.loads`) instead of
  regex. Unquoted keys fail to parse, so R8 fails on the exact bug
  that shipped in v14.
- `model/test_prototype.py` new R11: emitted JavaScript must parse.
  Two mechanisms, both recorded in the check detail:
  (1) if `node` is on PATH, `node --check` on the page's whole
  `<script>` block — a real JS parse of everything the browser will
  execute (node v24.22.1 at `/usr/bin/node`, confirmed present on
  this VM);
  (2) ALWAYS: `json.loads` of every emitted JSON data block (PROOFS,
  CONCEPTS, EDGES, POS, SHORT_LABEL) via `extract_js_array` — the
  data blocks are JSON by construction, so an unquoted key or a
  truncated block fails here even where node is unavailable (e.g. a
  minimal CI image).
  Either mechanism failing fails R11, and the generator refuses to
  ship (step 13 runs this suite on the temp output and ships only on
  PASS).
- `model/build_prototype.py` step 3 (own finding, same class as the
  Cycle 13 EDGE_POS fix): `EDGE_LABEL[d["relationship"]]` would
  KeyError on a future edge with a valid §3.2.6 relationship outside
  the map (`generalises` / `specialises` / `enables`). Now
  `EDGE_LABEL.get(d["relationship"], d["relationship"])` — the
  relationship name itself is a readable label.

### 2.2 T13f — all relationships + cycle + duplicate rejection (Gemini (b))
- `model/test_model.py` T13f: `_tt` is now ALL theorem→theorem edges
  (kind-based, not relationship-based); new aggregate checks assert
  (i) every tt edge's relationship is a valid spec §3.2.6 value,
  (ii) no duplicate `(from_id, to_id)` pair, (iii) the tt graph is
  acyclic (DFS; self-loop = cycle of length 1). The per-theorem
  prerequisites/dependents symmetry checks are unchanged in form but
  now run over the full edge set.
- test_model on the Cycle 14 model with the strengthened T13f:
  **252 PASS, 0 FAIL** (was 249 — the +3 are the new aggregate
  checks).

### 2.3 MN-VRF-000008.log "23 checks" → "24 checks" (Gemini (a)1, (d))
Applied in the staging script (`cycle15-work/apply_model_edits.py`),
in the single regeneration. Verified in the final model: the log now
reads "PASS, 24 checks, 0 failures" and the duration 26.6s is
unchanged (verified correct against the run file).

### 2.4 Stale footer counts (own finding — found while verifying v15)
The template's footer carries hardcoded counts the generator never
touched. Step 9 inserts the derived "Data model" paragraph after
"Access to browse", but the template's ORIGINAL Data model paragraph
(still "4 theorems, 12 proof records, 8 dependency edges
(1 theorem→theorem), 5 formal proofs, 6 verification runs") stayed
in the footer below it — **so every shipped build from v8 to v14
showed two contradictory Data model lines**. The template also
hardcodes the collection size in two more sentences: the section-sub
"Four records: four established proven results" and the footer
"Credibility first" sentence ("four established proven results").
Fix (generator only, never hand-edited HTML): step 12b now removes
the template-original paragraph and derives all three sentences from
the model; R7 asserts exactly one "Data model:" paragraph remains.
The old v14 HTML FAILs the new R7 (paragraphs=2) — the check catches
the defect it was written for. Final v15: exactly 1 "Data model:"
paragraph, "7 records: 7 established proven results", "deliberately
small: 7 established proven results", zero stale "4 theorems" /
"four established proven results" strings.

### 2.5 test_verify_pipeline.py fixture correction (own finding)
The `test_wrapped_output` fixture line for `Int.gcd_eq_gcd_ab` was
first written with the full three-axiom list; the live type-check
showed the declaration genuinely depends only on
`[propext, Quot.sound]` (no `Classical.choice`). The fixture was
corrected to the true output — and that exposed an over-strict test
assertion: `test_wrapped_output` required every declaration's parsed
axioms to EQUAL the full allowed set. A declaration may use FEWER
axioms than allowed; the production gate is the `<=` rule
(`test_axioms_within_max`). The assertion is now a subset check,
matching the production gate. Unit tests: **71 OK**.

### 2.6 Version refs v14 → v15
`build_prototype.py` (OUT + docstring), `test_prototype.py`
(default HTML + usage line), `check_committed_html.py` (default +
usage line), `verify_pipeline.py` self-label "Cycle 14" → "Cycle 15"
(4 strings).

## 3. Bézout's Identity admission (Wave 1, third theorem)

Per the Admission Checklist in the shared Doc (Cycle 9 verdict).

### 3.1 Sources verified LIVE (≥2 independent source parties — four used)
1. **ProofWiki community** — "Bézout's Identity" page fetched live:
   theorem verbatim, six proofs (Euclidean-algorithm-backwards,
   smallest element, induction, ideal, coprime, Euclidean domain),
   historical note (Bachet first noticed it, Bézout generalised it
   to polynomials), sources: Oxford Dictionary of Mathematics (6th
   ed., 2021), Dictionary of Mathematics (1989). →
   MN-SRC-000021.
2. **University of Southampton MATH1001 Introduction to Number
   Theory** — Theorem 3.16 Bézout's Identity fetched live
   (https://www.southampton.ac.uk/~wright/1001/bezouts-identity.html):
   statement verbatim + ideal proof via Lemmas 3.18/3.19 + extended
   Euclidean algorithm computation + worked examples (e.g. 1815 and
   1415 give u=46, v=-59). → MN-SRC-000022.
3. **Wikipedia community** — "Bézout's identity" fetched live:
   statement verbatim, worked example 15×(−9) + 69×2 = 3, existence
   proof, history (Bézout 1779 polynomials, Bachet earlier for
   integers, Granville/Bourbaki misattribution note), and the note
   "Many other theorems in elementary number theory, such as Euclid's
   lemma or the Chinese remainder theorem, can be formally deduced
   from Bézout's identity" — which supports the euclid-lemma →
   bezout edge. → MN-SRC-000023.
4. **Mathlib community (formal)** — declaration verified by grep
   against the pinned local checkout (see §3.2). → MN-SRC-000008
   (Mathlib v4.36.0, already in the model; supports_theorems +=
   MN-THM-000007).
- NOT recorded as a source: Hardy & Wright was named in the Cycle 9
  candidate list, but its exact theorem number was NOT verified live
  — only the three fetched pages + Mathlib are recorded.

### 3.2 Mathlib declaration (pinned rev fc4f59e577feb1a4956671bc04ac18aaaf8cd842)
`Int.gcd_eq_gcd_ab`, `Mathlib/Data/Int/GCD.lean`, **line 172**
(verified by grep against the local `.lake` checkout, HEAD confirmed
at the pinned rev):
`theorem gcd_eq_gcd_ab: ∀ x y: ℤ, (gcd x y: ℤ) = x * gcdA x y + y * gcdB x y`
with the doc comment directly above it reading "**Bézout's lemma**".
Note the trap: `Nat.gcd_eq_gcd_ab` at GCD.lean:124 is the ℕ version
(`x y : ℕ`) — NOT the declaration used; the ℤ version at line 172 is
`Int.gcd_eq_gcd_ab`. The break test (§8) proves the wrong one fails
T14.

### 3.3 Lean verification (live, pinned toolchain)
- `lean-test/leantest/Leantest/VerifyClassics.lean`: header "six" →
  "seven" classical theorems; added `import Mathlib.Data.Int.GCD`;
  added example 7 + `#print axioms Int.gcd_eq_gcd_ab`:
  `example (x y : ℤ) : (Int.gcd x y : ℤ) = x * Int.gcdA x y + y * Int.gcdB x y := Int.gcd_eq_gcd_ab x y`
  with a comment recording the declaration, file, line, the
  "**Bézout's lemma**" doc comment, and the Nat-form trap.
- Direct type-check (`lake env lean Leantest/VerifyClassics.lean`,
  `~/.elan/bin` prepended to PATH): **exit 0 in 3m5.6s**; all eight
  declarations type-checked; `Int.gcd_eq_gcd_ab` depends on axioms
  **[propext, Quot.sound]** only (no `Classical.choice` — a genuine
  property of this declaration, not an error).
- `lean-test/verify_pipeline.py`: `EXPECTED_DECLS` +=
  `Int.gcd_eq_gcd_ab` (8 entries); `VERIFY_MAX_AXIOMS` derives
  automatically (8th entry gets the full allowed set as its max).
  Pipeline run: **PASS, 25 checks, 0 failures** —
  `lean-test/runs/run-20261206T013649514264Z.json`
  (SHA-256 `644a0392492b…`, run_finished_utc
  2026-12-06T01:36:49.514136+00:00; `latest.json` byte-identical).
  VerifyClassics step duration 9.5s (the pipeline's own replay;
  the 3m5.6s above is the separate direct type-check).
- **MN-VRF-000009 minted** from that PASS run (manual operator mint
  — the pipeline never mints, Cycle 6 structural gap). Duration
  9.5s and "25 checks" read FROM THE RUN FILE (Cycle 15 lesson from
  (a)1 — never hardcoded).

### 3.4 New records (one regeneration — see §6)
- **MN-THM-000007** Bézout's Identity (legacy_id "bezout", level 3,
  authors MN-CON-000006 Bachet de Méziriac + MN-CON-000007 Étienne
  Bézout, date 1624 / 1779). New contributors MN-CON-000006/000007.
- **MN-PRF-000015** — the main proof: extended Euclidean algorithm
  (running Euclid's algorithm backwards), worked on 69 and 15 →
  3 = 69×2 + 15×(−9).
- **MN-FML-000008** — `Int.gcd_eq_gcd_ab`, GCD.lean:172,
  axioms_used [propext, Quot.sound], verification_logs
  ["MN-VRF-000009"].
- **MN-SRC-000021/22/23** — ProofWiki / Southampton MATH1001 /
  Wikipedia (see §3.1).
- **MN-DEP-000013** — euclid-lemma → bezout, relationship
  **"proves_using"** (from_id = dependent, to_id = prerequisite,
  same convention as MN-DEP-000012): the Bézout route PROVES
  Euclid's lemma — if a prime p does not divide a, then gcd(p,a)=1,
  so Bézout gives xp + ya = 1, and multiplying by b shows p divides
  b (ProofWiki Euclid's Lemma Proof 2; Wikipedia's deduction note).
  This is the first non-`depends_on` theorem→theorem edge, and the
  reason T13f had to cover all §3.2.6 relationships.
- **MN-DEP-000014** — bezout → c-div, "uses_definition" (same
  pattern as MN-DEP-000002/000003/000010): the identity is stated in
  terms of divisibility.
- Edits to existing records: MN-THM-000006 prerequisites [] →
  ["MN-THM-000007"]; MN-PTH-000003 steps [sqrt2, euclid-lemma, fta,
  sum] → [sqrt2, bezout, euclid-lemma, fta, sum] (bezout before
  euclid-lemma — the logical order); MN-SRC-000008
  supports_theorems += MN-THM-000007; environment.verify_file_sha256
  → new VerifyClassics SHA `976d2c9c27959f5206672653b511c920b36f74e50cae7f34fb6bb90822f6b2b9`;
  scope_note "Six" → "Seven"; graph_positions MN-THM-000007 =
  {x:545, y:265} (the free in-bounds spot on the middle row, viewBox
  900×520).
- Counts now: **7 theorems, 15 proofs, 8 formal proofs, 9
  verification runs, 14 dependencies (4 theorem→theorem), 23
  sources, 7 contributors.** Chain 81 → 92.

## 4. Prototype v15

Built via `build_prototype.py` ONLY (never hand-edited HTML).
`model/generated-prototype-v15.html` — **SHA-256
`a8e4146215588e68807c0e5d1994f71d336998fea1049cd51dc236980630d402`,
91,908 bytes**. Footer: "7 theorems, 15 proof records, 14 dependency
edges (4 theorem→theorem), 8 formal proofs, 9 verification runs".
POS line 448 (quoted keys, incl. `"bezout": {"x": 545, "y": 265}`).
Direct real JS parse of the extracted `<script>` block (1 block):
**`node --check`: OK** (node v24.22.1, `/usr/bin/node`).
Live artifact is still v7 — NOT deployed.

## 5. Pipeline status

- Direct type-check: exit 0 in 3m5.6s, 8 declarations, axioms
  [propext, Classical.choice, Quot.sound] for the seven older
  declarations, [propext, Quot.sound] for `Int.gcd_eq_gcd_ab`.
- Pipeline run `run-20261206T013649514264Z.json`: **PASS, 25 checks,
  0 failures** (was 24 checks in Cycle 14 — the +1 is the new
  `axioms_Int.gcd_eq_gcd_ab_within_max` check).
- Pipeline unit tests (`test_verify_pipeline.py`): **71 OK** (after
  the §2.5 fixture/assertion correction).
- Boundary wording (unchanged): "Type-checked locally against
  Mathlib v4.36.0 pre-built .olean cache, upstream proofs not
  recompiled from source."

## 6. Full final verification (real tree, 6 Dec 2026 ~01:55am)

- `model/test_model.py`: **282 PASS, 0 FAIL** (was 252 on the Cycle
  14 model with strengthened T13f; +30 from the new theorem/proof/
  formal/source/dependency/contributor records and their checks).
- `model/test_prototype.py` on v15: **ALL CHECKS PASS** (15 checks:
  R0, R1, R2, R3, R3b, R4, R5, R6, R6b, R7, R8, R8b, R9, R10, R11).
  R7 footer=('7','15','14','4','8','9'), 'Data model:' paragraphs=1.
  R8 POS ids include 'bezout' + 'euclid-lemma' (parsed, not regex).
  R9 footer shows PASS — run-20261206T013649514264Z.json
  (2026-12-06T01:36:49.514136+00:00, sha 976d2c9c2795…); banner
  absent; footer note absent as required for PASS. R11 node --check
  OK (1 script block).
- `model/query_model.py`: **QUERY OK** — complete correct list for
  all 7 theorems and all 14 edges (4 theorem→theorem).
- `model/check_committed_html.py`: **FRESH** —
  generated-prototype-v15.html matches the model and latest.json.
- `model/regenerate_chain.py --verify-only`: chain OK — 92 entries
  verify; anchor OK — tip=5dda97330319, cumulative=1030610da35e,
  tombstones=3f7472b17ed6, env=3b7a930ee2be, tombstone_count=1.
- `model/check_anchor_history.py` (explicit base — the Cycle 14 base
  model + anchor in `cycle15-work/`): **ANCHOR HISTORY OK** — anchor
  pins the HEAD model, continuity holds, no count decreased;
  chain_length=81→92. Note: the DEFAULT invocation fails locally
  because `~/workspace/commercial/mathnet/` is not a git repository
  (git history lives on GitHub); the explicit
  `--base-model/--base-anchor` route is the tool's own documented
  local-testing route, and CI (fetch-depth: 0) runs the git path.
- `lean-test/test_verify_pipeline.py`: **71 OK**.
- **One regeneration only.** All model edits (the (a)1 log fix + the
  Bézout records) went through `cycle15-work/apply_model_edits.py`
  STAGE, then MINT from the PASS run file, then a SINGLE
  `regenerate_chain.py --previous-model cycle15-work/base-model-cycle14.json`
  call: chain 81 → 92, cumulative b1aaba000e99 → 1030610da35e. No
  manual revision_history bumps anywhere (regenerate_chain is the
  only writer). No trap occurred; no restore was needed. Base model
  SHA d950100c… (= Cycle 14 final) and base anchor SHA 590c9cc9…
  were snapshotted in `cycle15-work/` before staging.

## 7. Spec

No spec change in Cycle 15. T13f's relationship list was read from
spec §3.2.6 as written; no amendment was needed. (The frozen spec
already lists all six valid theorem→theorem relationships.)

## 8. Deliberate-break tests

Scripts in `cycle15-break-scripts/` (NOT in the repo). All three
scripts exit 0 — every break CAUGHT.

- `break_pos.py` — POS fix (Gemini (c)):
  - Case A (old unquoted emission restored into a v15 copy):
    **CAUGHT** — R8 + R11 FAIL, exit 1. (The same emission SHIPPED
    in v14.)
  - Case B (real v15, quoted POS): PASS, all checks pass.
- `break_t13f.py` — T13f (Gemini (b)):
  - Case A (2-cycle A -> B -> A): **CAUGHT** — acyclic check FAILs.
  - Case B (duplicate `(from_id, to_id)` edge): **CAUGHT** —
    duplicate check FAILs.
  - Case C (self-loop A -> A): **CAUGHT** — acyclic check FAILs.
  - Case D (positive control): real model passes, and THM-000006's
    prerequisites include THM-000007 via a `proves_using` edge —
    the new coverage is live, not just tested.
- `break_bezout.py` — Bézout admission gates (Cycle 14 pattern):
  - Case A (`Nat.gcd_eq_gcd_ab` instead of `Int.gcd_eq_gcd_ab`):
    **CAUGHT** — T14 FAILs.
  - Case B (`sorryAx` in MN-FML-000008 axioms_used): **CAUGHT** —
    T6b FAILs.
- Also verified inline (not a script): the OLD v14 HTML FAILs the new
  R7 ('Data model:' paragraphs=2) — the stale-footer check catches
  the defect it was written for.
- Harness artifact, recorded honestly: break scripts run
  `test_model.py` against a `/tmp` model copy, so the run ALSO fails
  T10d/T10f/T10g/T12a (chain-anchor.json and latest.json resolve
  relative to the temp copy's directory). Those are harness-path
  artifacts, not model defects; each script asserts only its targeted
  check.

## 9. Process notes (honest record)

- The Cycle 15 (a)1 lesson is now enforced in code: the mint reads
  duration and check count FROM THE RUN FILE. The Cycle 14 mint's
  hardcoded "23 checks" is the reason the (a)1 fix existed at all.
- `Int.gcd_eq_gcd_ab` uses only [propext, Quot.sound] — two axioms,
  not three. That is a property of the Mathlib declaration (verified
  by the live type-check), and it is what exposed the over-strict
  `test_wrapped_output` equality assertion (§2.5). A declaration
  using fewer axioms than allowed is normal, not a failure.
- The stale-footer defect (§2.4) shipped in v8–v14 and was invisible
  to every suite until now, because R7 only checked the DERIVED
  paragraph's counts and never counted how many "Data model:"
  paragraphs the page carried. Same class of miss as the Cycle 14
  POS bug: a check that looked at the right place but not at the
  whole page.
- The generator's fail-closed behaviour worked as designed during
  this cycle: the first rebuild after the §2.4 fix aborted on an
  assertion (the "Credibility first" phrase occurs twice in the
  template, not once — the section-sub at template line 301 also
  carries it) and shipped NOTHING; the previous v15 file stayed on
  disk untouched until the fix was corrected and the rebuild passed.
- The local `.github/workflows/mathnet-ci.yml` still reads v13 (it
  was never updated on disk when the Cycle 13/14 workflow pushes went
  via web UI). The pending workflow diff in §10 is against the REPO
  file at commit 7ad0213 (SHA 702bfb13…), read live for this log —
  the uploader must apply it to the repo file, not the local v13 copy.

## 10. Pending upload (NOT yet pushed — Gemini verifies first)

**Nothing in this section has been uploaded.** Per Jake's
no-upload-before-verification rule, the parent uploads ONCE after
Gemini verifies the evidence pack. Repo head stays 7ad0213 until
then. The content paths below are the Cycle 14 set, updated for
Cycle 15 (same files, v15 refs). The workflow file goes via the
GitHub web UI (GitHub Apps cannot create `.github/workflows/*`
files — 403, Cycle 8 lesson); everything else goes via the
connector push-files route.

### 10.1 Content paths to push (after verification)
- `model/mathnet-model-v1.json` (7 theorems; chain 92)
- `model/chain-anchor.json`
- `model/generated-prototype-v15.html`
- `model/build_prototype.py` (POS json.dumps, stale-footer removal,
  EDGE_LABEL.get fallback, v15 refs)
- `model/test_prototype.py` (R8 real-JSON POS parse, new R11 JS
  syntax check, R7 single-paragraph assertion, v15 refs)
- `model/test_model.py` (strengthened T13f)
- `model/check_committed_html.py` (v15 default)
- `model/README.md` (Cycle 15 section)
- `lean-test/verify_pipeline.py` (EXPECTED_DECLS +=
  Int.gcd_eq_gcd_ab, Cycle 15 self-label)
- `lean-test/test_verify_pipeline.py` (fixture line + subset
  assertion)
- `lean-test/leantest/Leantest/VerifyClassics.lean` (import
  Mathlib.Data.Int.GCD, Bézout example + #print axioms, header
  "seven")
- `lean-test/runs/run-20261206T013649514264Z.json` (pipeline PASS
  run — MUST be committed with latest.json; T12c/T12f require the
  run record file on disk)
- `lean-test/runs/latest.json` (byte-identical to the run file)
- `backlog.md` (MN-BL-07 + MN-BL-09 Cycle 15 updates)
- `cycle-15-log.md` (this file)
- `cycle-15-evidence-pack.md` (the pack for Gemini's verification)

### 10.2 Workflow diff (v14 → v15) — pending, NOT yet pushed
Exact diff against the repo file at commit 7ad0213
(SHA 702bfb13a546c1086baf6454421b327da06653d6), read live:
```diff
--- a/.github/workflows/mathnet-ci.yml
+++ b/.github/workflows/mathnet-ci.yml
@@ -1,7 +1,7 @@
 # MATHNET CI gate (Cycle 8, backlog MN-BL-13; Cycle 10 hardening;
 # Cycle 12: suites are CWD-independent and the committed prototype
-# is v14 — Euclid's lemma admitted as theorem #6 in Cycle 14).
+# is v15 — Bézout's Identity admitted as theorem #7 in Cycle 15).
 #
 # Runs on every push and every pull request:
 #   1. test_model.py            — model integrity (T1–T14), incl. the
 #                                revision-chain + external anchor checks
 #   2. test_verify_pipeline.py  — pipeline unit tests (71 in Cycle 10)
-#   3. test_prototype.py        — generated-HTML suite (R0–R10) on the
+#   3. test_prototype.py        — generated-HTML suite (R0–R11) on the
 #                                committed prototype
 #   4. check_committed_html.py  — committed HTML is fresh vs latest.json
 #   5. check_anchor_history.py  — the revision-chain anchor is pinned
@@ -68,8 +68,8 @@ jobs:
       - name: Generated-HTML suite (R0–R10)
-        run: python3 model/test_prototype.py model/generated-prototype-v14.html
+        run: python3 model/test_prototype.py model/generated-prototype-v15.html
       - name: Committed HTML freshness
-        run: python3 model/check_committed_html.py model/generated-prototype-v14.html
+        run: python3 model/check_committed_html.py model/generated-prototype-v15.html
```
Note: the two `run:` lines above are shown as they appear in the
repo file (v14 refs). The local disk copy still reads v13 (see §9)
— apply this diff to the REPO file via the web UI, not to the local
copy. (The step NAME "Generated-HTML suite (R0–R10)" is left as-is
in the diff's context lines; the uploader may update it to R0–R11
for consistency — it is a display name only and does not affect the
run.)

## 11. Open / blocked (unchanged unless noted)

- **MN-BL-03 (390px layout check):** still blocked — needs a browser
  task; the generated-HTML suite is code/data only, not a rendering
  check. The new R11 node --check proves the JS parses; it does not
  prove the page renders correctly at 390px.
- **MN-BL-07:** Bézout's Identity CLOSED this cycle; Book VI
  similarity theory (MN-PRF-000012, Pythagoras) is still the only
  open half.
- **MN-BL-08 (accessibility):** still todo.
- **MN-BL-10 (Wave 2 gate):** still todo — a Level 4+ theorem will
  intentionally fail generator step 6 until the Level 4+ template
  copy is added.
- **MN-BL-11 (independent-party re-run):** still blocked (who runs
  it).
- **MN-BL-14 (Heath Vol. 3 Appendix 27):** still blocked
  (NOT ACCESSIBLE).
- **MN-BL-06 (Mathlib doc URLs/DOI):** still todo.
- **Next Wave 1 candidate:** Fermat's Little Theorem (candidate #4
  per the Cycle 9 list), once this cycle is verified + uploaded.
- **Human review:** every theorem's `human_review_status` is still
  "unreviewed" — no human specialist has reviewed any admission.
  The bar met is established literature + Lean verification +
  two-source rule, per the Directive. NQE 8.7 stays OUT.
- **Live artifact:** still v7. v15 is on disk only until the
  upload + a green CI run + deployment approval (deployment is a
  separate approval-gated step).

## 12. Files changed in Cycle 15 (summary)

- `model/mathnet-model-v1.json` — VRF-000008 log fix + Bézout
  admission (7 theorems, chain 81 → 92)
- `model/chain-anchor.json` — regenerated (cumulative
  b1aaba000e99 → 1030610da35e)
- `model/generated-prototype-v15.html` — new, SHA a8e41462…,
  91,908 bytes
- `model/build_prototype.py` — POS json.dumps, stale-footer removal,
  EDGE_LABEL.get fallback, v15 refs
- `model/test_prototype.py` — R8 real-JSON POS, R11 JS syntax check,
  R7 single-paragraph assertion, v15 refs
- `model/test_model.py` — strengthened T13f
- `model/check_committed_html.py` — v15 default
- `model/README.md` — Cycle 15 section
- `lean-test/verify_pipeline.py` — EXPECTED_DECLS +=
  Int.gcd_eq_gcd_ab, Cycle 15 label
- `lean-test/test_verify_pipeline.py` — Bézout fixture line + subset
  assertion
- `lean-test/leantest/Leantest/VerifyClassics.lean` — Bézout example
  + import + #print axioms (new SHA 976d2c9c…)
- `lean-test/runs/run-20261206T013649514264Z.json` — new PASS run
  (25 checks)
- `lean-test/runs/latest.json` — updated (byte-identical to the run
  file)
- `backlog.md` — MN-BL-07 + MN-BL-09 Cycle 15 updates
- `cycle15-work/apply_model_edits.py` — new (STAGE + MINT)
- `cycle15-work/base-model-cycle14.json` + `base-anchor-cycle14.json`
  — Cycle 14 base snapshots (rollback safety)
- `cycle15-break-scripts/break_pos.py`, `break_t13f.py`,
  `break_bezout.py` — new (NOT in the repo)
- `cycle-15-log.md` — this file
- `cycle-15-evidence-pack.md` — the pack for Gemini's verification
  (assembled by `cycle15-work/assemble_pack.py`; tail verified
  `--- END OF PACK ---`. The pack's SHA is printed by the assembly
  run — it is NOT recorded here, because embedding it in the log
  would change the pack itself on every re-assembly.)
- NOT changed on disk: `.github/workflows/mathnet-ci.yml` (still
  v13 locally; the pending v14→v15 diff is in §10.2, applied via
  web UI after verification)

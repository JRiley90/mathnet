# MATHNET Relational Data Model — v1

Single source of truth for the prototype's collection data. Created 5 Dec 2026
(MATHNET Step 1 — Gemini Brief 002 top-ranked next step). The prototype HTML
is **generated from this model**; do not hand-edit the prototype data after
this. Frozen spec: `../02-technical-specification.md` (§3.1–§3.2) — NOT amended.

## Files

| File | What it is |
|---|---|
| `mathnet-model-v1.json` | The model. 6 theorems, 14 proofs, 7 formal proofs, 8 verification runs, 12 dependencies, 20 sources, 5 contributors, 1 AI agent, 5 concepts, 3 pathways. |
| `build_prototype.py` | Generator. Reads the model, uses the on-disk export (`workspace/your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html`, currently v5 content) as template, writes `generated-prototype-v8.html`. Most patches are idempotent (skip if already applied) so the generator can be re-run against its own earlier output; the data-block patches regenerate from the model every run. Every non-idempotent patch must match exactly once or the build FAILS. |
| `generated-prototype-v8.html` | Generated prototype (75,028 bytes, SHA-256 `aa1d74c80819fdd8d0ca5e11af86fba88f2ce5a96d429b16967cb3f26ef50db4`). JS syntax-checked; data-level runtime checks pass (see below). Build v8: footer surfaces the latest Lean verification re-run from `lean-test/runs/latest.json` (spec §4.5, Cycle 4). Diff v7→v8 is the footer latest-run line only. |
| `generated-prototype-v7.html` | Previous generated prototype (74,724 bytes, SHA-256 `69b97e71…c8c0a10`), kept for the v7→v8 diff. |
| `generated-prototype-v6.html` | Previous generated prototype (74,658 bytes, SHA-256 `22134c0b…51f5aa1b7`), kept for the v6→v7 diff. |
| `query_model.py` | Gemini evidence (1): lists all theorems with MN- IDs and all dependency edges with sources. Exit 0 only if complete. |
| `test_model.py` | Gemini evidence (2) + (3) + Two-Person, Two-Source Rule + referential integrity + formal-proof/axiom checks + NQE exclusion. Exit 1 if any test fails. |

## What the model holds

- **Theorems** `MN-THM-000001–000006`: primes, √2, sum, Pythagoras, FTA,
  Euclid's lemma. Status PROVED.
  Each carries `status_sources` — the sources backing its PROVED label.
- **Proofs** `MN-PRF-000001–000014`: one `main` per theorem plus
  `independent_route` / `variant` records, each with its own ancestry
  (logical + historical) and its own five evidence dimensions.
- **Formal proofs** `MN-FML-000001–000007`: the six classical theorems
  (Pythagoras twice — geometry iff form + vector inner-product form —
  plus FTA and Euclid's lemma),
  each an exact application of a named Mathlib declaration, verified by
  `lake env lean` / `lake build` exit 0 with only the standard axioms
  (propext, Classical.choice, Quot.sound). No sorryAx.
- **Verification runs** `MN-VRF-000001–000008`: the seven VerifyClassics runs
  plus the core-Lean Test.lean smoke-test run kept as a separate record so
  it is never confused with a theorem verification.
- **Dependencies** `MN-DEP-000001–000012`: 9 concept edges (as stored:
  theorem→concept) + **3 theorem→theorem edges** — MN-THM-000002 (√2)
  depends on MN-THM-000004 (Pythagoras), traced to Heath via Corry's
  footnote on Aristotle I.23: the preserved √2 proof's step AC² = 2AB²
  rests on Elements I.47. Nuance recorded in the edge: the arithmetic
  parity argument itself does not use Pythagoras; the geometric framing does.
  MN-THM-000002 (√2) also depends on MN-THM-000005 (FTA, unique
  factorisation — MN-DEP-000011), and MN-THM-000005 (FTA) depends on
  MN-THM-000006 (Euclid's lemma — MN-DEP-000012).
- **Sources** `MN-SRC-000001–000020`: live-verified URLs/DOIs where a stable
  recognised edition exists. No DOIs invented. The Pollack DOI (10.4171/EM/268)
  is for Pollack 2015 discussing Euler's proof, NOT Euler's original paper —
  recorded as such. Mathlib is cited by file path + pinned rev fc4f59e +
  line (verified locally by grep); public per-file mathlib4_docs URLs were
  not returned by search — open gap, noted in the model.
- **Pathways** `MN-PTH-000001–000003`: Levels 1–3 Proof Journey. Levels 4–6
  do not exist yet — no pathway may point at unadmitted material.

## Two-Person, Two-Source Rule (Gemini)

Every theorem's PROVED label must have ≥2 independent sources
(distinct `source_party` values in `status_sources`). Enforced by
`test_model.py` T3 — the build fails if any label has fewer.
Current counts: primes 5 parties, √2 4, sum 4 (Cycle 4: Levin §4.3
+ OpenStax §5.1 added, both verified live — was 2, "only just"),
Pythagoras 3, FTA 3, Euclid's lemma 4.

## Known gaps / debts (recorded in the model, not hidden)

- Concept nodes (c-prime, c-div, c-contra, c-induct, c-right) are
  definition/method nodes, NOT spec §3.1 entities — the frozen spec has
  no concept type. Recorded as a gap.
- Unmodelled dependencies flagged in the model: Book VI similarity
  theory (MN-PRF-000012) is NOT a record in the collection. Unique
  factorisation (MN-PRF-000006) was unmodelled until Cycle 13, when
  FTA was admitted as MN-THM-000005 and the dependency became the
  theorem→theorem edge MN-DEP-000011 (sqrt2 -> fta) — closed.
  Euclid's lemma (MN-PRF-000013 ancestry) was a cited lemma, not a
  record, until Cycle 14, when it was admitted as MN-THM-000006 and
  the dependency became the theorem→theorem edge MN-DEP-000012
  (fta -> euclid-lemma) — closed.
- MN-DEP-000005 (primes ↔ proof by contradiction) is
  `inferred_from_source`, not `traced` — the contradiction framing is a
  modern textbook re-dressing, not Euclid's wording.
- The Aristotle / Euclid X Appendix 27 claims were Gemini-sourced,
  not independently re-verified against a primary source (§18.6) —
  RESOLVED Cycle 4: Joyce I.47/I.48 + Jenkinson I.23 verified live
  verbatim against the canonical editions; Appendix 27 remains
  SECONDARY-SOURCE-ONLY (Heath Vol. 3 not read verbatim; Joyce Book
  X fetch inconclusive on X.115) — see cycle-04-log.md.
- Sum's second source is thin (2 parties only) — see the Two-Source Rule note.
  RESOLVED Cycle 4: sum now has 4 parties (Levin + OpenStax added).

## Verification (5 Dec 2026)

- `python3 query_model.py` — QUERY OK: 6 theorems, 12 edges, 3 theorem→theorem.
- `python3 test_model.py` — ALL TESTS PASS (T1–T8, incl. two-source rule,
  referential integrity, axiom audit, NQE exclusion).
- Generator output: JS syntax valid (`node --check`); Node data-level
  checks pass — all 8 edge endpoints resolve via `nodePos`, all LEVELS
  visit ids resolve, fields match the filter options exactly
  ("Number theory", "Geometry", "Algebra & series").
- 0 "NQE" / "Theorem 8.7" / "Jensen" strings in the generated HTML.
- Back-nav fix (§19.1) confirmed present in the template — the v3 export
  on disk already contains it (correcting the earlier summary claim that
  it did not). The generator asserts its presence and does not re-apply it.
- Build v8 (5 Dec 2026 ~21:17 UTC, Cycle 4): footer surfaces the latest
  Lean verification re-run from `lean-test/runs/latest.json` (spec §4.5
  — a page must never show a green "verified" on a stale successful
  run while the latest re-run is FAIL/ERROR). Latest run at build time:
  PASS, run-20261205T211733519042Z.json (pipeline v3, 20 checks).
  Diff v7→v8 is the footer latest-run line only. Generated v8:
  75,028 bytes, SHA-256
  `aa1d74c80819fdd8d0ca5e11af86fba88f2ce5a96d429b16967cb3f26ef50db4`.
  Suite on v8: ALL CHECKS PASS (R0–R9, incl. new R9 latest-run
  surfacing); deliberate-break tests B1–B5 all fail cleanly with
  named checks, no traceback.
- Build v7 (5 Dec 2026 ~19:10 UTC): Lean code-block wrapping
  (`.term pre`: `white-space:pre-wrap; overflow-wrap:anywhere;
  word-break:break-word`, `overflow-x:auto` kept as fallback). Fixes the
  defect found in the live v6 re-test (§22: Test.lean `<pre>` cut at the
  card's right edge at narrow width). Same wrapping pattern as the §21
  evidence-cell fix. Applies to all four Lean `<pre>` blocks in the
  Verification Centre — the VerifyClassics lines are far longer than
  Test.lean's, so the same latent cut applied to them. Diff v6→v7 is
  exactly 1 line, the fix only. Generated v7: 74,724 bytes, SHA-256
  `69b97e71a51bb2ad64db25753668a2843848e8cd54afa282919a250abc8c0a10`.
- Build v6 (5 Dec 2026 ~19:00 UTC): scroll restoration on Back (§19.3 fix —
  `detailReturnScroll` / `detailReturnLevel` / `backFromDetail`, tab clicks
  still scroll to top) and evidence-cell wrapping
  (`table.evidence td.note`: `overflow-wrap:anywhere; word-break:break-word`).
  Fixes for the two defects found in the live v5 click-through (audit §21:
  Q3 FAIL, Q5 clipped Lean cell). Live re-test on v6 performed 5 Dec 2026
  (audit §22) — found one further defect (Lean `<pre>` cut), fixed in v7.
- Generator note: the printed size is now the UTF-8 **byte** count (74,658),
  not `len(html)` characters (73,993) — the chars-vs-bytes confusion behind
  the §20.4 "73,671 bytes" stale figure.

## How to regenerate

```bash
cd workspace/commercial/mathnet/model
python3 build_prototype.py        # writes generated-prototype-v8.html
python3 query_model.py            # evidence (1)
python3 test_model.py             # evidence (2), (3), two-source rule
```

Then rebuild the artifact with `artifact.edit` on slug
`mathnet-mathematical-intelligence-network`, pointing the builder at
`generated-prototype-v8.html`. Do NOT push to GitHub without explicit
plain-words confirmation from Jake (recorded as pending in audit §20).

## Cycle 15 (6 Dec 2026) — Bézout's Identity admitted (theorem #7)

- **var POS fix (Gemini Cycle 15 (c), CRITICAL):** the generator used
  to emit unquoted JS object keys, so `euclid-lemma` shipped as
  `euclid-lemma:{x:775,y:430}` — invalid JavaScript that broke the
  whole app UI in a browser. Keys are now emitted with `json.dumps`
  (quoted strings); `test_prototype.py` R8 parses POS with
  `extract_js_array` (real `json.loads`), and new R11 runs a real JS
  syntax check (`node --check` on the page's `<script>` block when
  node is on PATH, plus a JSON parse of every emitted data block) —
  the generator refuses to ship (exit 1) when the emitted JS does not
  parse.
- **T13f strengthened (Gemini Cycle 15 (b)):** covers ALL valid
  spec §3.2.6 theorem→theorem relationships (not just `depends_on`),
  and rejects cycles (incl. self-loops) and duplicate
  `(from_id, to_id)` edges. The new Bézout edge MN-DEP-000013 is the
  first `proves_using` theorem→theorem edge.
- **Stale footer counts (own finding):** the template's original
  "Data model" paragraph (still "4 theorems, 12 proof records…")
  survived alongside the derived one, so every build from v8 to v14
  showed two contradictory Data model lines; the template also
  hardcoded "four established proven results" in two sentences. The
  generator now removes the template original and derives all three
  from the model; R7 asserts exactly one "Data model:" paragraph.
- **Bézout's Identity (MN-THM-000007):** `Int.gcd_eq_gcd_ab`
  (Mathlib/Data/Int/GCD.lean:172), pipeline PASS (25 checks),
  MN-VRF-000009 minted. Counts now: 7 theorems, 15 proofs,
  8 formal proofs, 9 verification runs, 14 dependencies, 23 sources.
- **No-upload rule (Jake, 6 Dec 2026 ~01:25am):** NOTHING is pushed
  until Gemini has verified the evidence pack. Cycle 15 is on disk
  only; the workflow file update (v14→v15 refs) is a pending upload,
  recorded in cycle-15-log.md — it is NOT yet pushed, and no CI run
  exists for this cycle yet.

## Cycle 16 (6 Dec 2026) — Fermat's Little Theorem + live-page fixes + interactivity
- **Fermat's Little Theorem (MN-THM-000008):** `ZMod.pow_card_sub_one_eq_one`
  (Mathlib/FieldTheory/Finite/Basic.lean:579), pipeline PASS (26 checks),
  MN-VRF-000010 minted. Counts now: 8 theorems, 16 proofs,
  9 formal proofs, 10 verification runs, 17 dependencies (5 theorem→theorem),
  26 sources, 9 contributors. Chain 92 -> 104.
  (Pre-upload fix per Gemini Cycle 17 verdict, 6 Dec 2026 ~02:47am:
  MN-CON-000009 deduplicated to MN-CON-000003 — 8 contributors,
  chain 92 -> 103, test_model 313 PASS.)
- **Live-page fixes (the v15 page said "Four records" / "four classical
  theorems" / "the five checks" beside a 7-theorem footer):** the hero
  tagline + pill and the whole Lean Centre (section-sub, replay paragraph,
  "VerifyClassics.lean — the N checks" headings, "What this means",
  Run-date ver-box, Axiom-audit headings + code) are now derived in the
  generator — counts from the model, the VerifyClassics examples from the
  Lean file on disk, the axiom audit from the latest run record. New R12
  asserts it (old v15 fails R12).
- **Graph re-spaced:** the v15 layout had the sqrt2 label + sub sitting
  on the bezout node circle (2 label problems) and 3 edge-label problems.
  New layout (rows 170/300/430, 8 theorems) + 6 EDGE_POS retunes/new
  entries. Verified 0 label problems and 0 edge-label overlaps with
  real font metrics (cycle16-work/verify_layout.py) and by new R13
  (conservative char-width estimates, no PIL). Known accepted residual:
  the sqrt2->fta line still passes through the bezout circle — the line
  is drawn before the nodes, so the circle covers it.
- **Interactivity (Jake's ask):** node hover preview (name, plain-English
  summary, proof-record count from a new `proofCount` on PROOFS), click
  highlights the full dependency chain (prerequisites + dependents,
  transitive, via a standalone `dependencyChain` function) and dims the
  rest, edge click shows the relationship + source (EDGES entries now
  carry source title + relationship value as elements 6/7), theorem
  nodes draggable (layout holds until reload). New R14 asserts the
  data/handlers are present; cycle16-break-scripts/break_interactivity.py
  runs the emitted dependencyChain in node against the real emitted
  EDGES/PROOFS data (6 chains exact). No headless browser exists on
  this VM, so no DOM interaction test was possible — recorded honestly.
- **Gemini Cycle 16 verdict notes (Step 1):** T13f validates
  `relationship` on theorem→theorem edges only — recorded as new
  backlog item MN-BL-16 (todo), not silently expanded. R11's
  node-absent fallback is documented honestly in the code (acceptable,
  no change).
- **No-upload rule (Jake, 6 Dec 2026 ~01:25am):** NOTHING is pushed
  until Gemini has verified the evidence pack. Cycle 16 is on disk
  only; the workflow file update (v15→v16 refs) is a pending upload,
  recorded in cycle-16-log.md — it is NOT yet pushed, and no CI run
  exists for this cycle yet.

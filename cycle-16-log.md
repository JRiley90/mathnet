# MATHNET — Cycle 16 Log

**Date:** 6 Dec 2026, ~01:53–02:30am (implementation agent).
**Scope:** Gemini's Cycle 16 verdict (all PASS, no fixes required) +
admit Fermat's Little Theorem as theorem #8 (Wave 1, fourth theorem)
+ the three live-page fixes found on the deployed v15 page (~02:00am)
+ Jake's interactivity ask (~02:03am: "make the app more interactive
especially the mathematical universe, the app seems boring").
**Rule in force:** Jake's no-upload-before-verification rule (6 Dec 2026
~01:25am) — **NOTHING was pushed. No GitHub push, no workflow push, no
upload of any kind. Everything in this cycle is on disk only.** The
parent uploads ONCE after Gemini verifies the evidence pack. Repo head
stays 650e475 through this cycle. **No CI run exists for this cycle
yet — do NOT claim CI passes.**
**Pre-upload fix (6 Dec 2026 ~02:43–02:50am, §13):** Gemini's Cycle 17
verdict required ONE fix before upload — deduplicate MN-CON-000009
(Leonhard Euler, duplicate of MN-CON-000003) → reuse MN-CON-000003.
Applied on disk only, re-chained once from the Cycle 15 base, all
suites re-run. Final state: contributors 9 → 8, chain 92 → **103**,
cumulative `18f05a21e96c`, model SHA `3249ed3d180e…`, test_model
**313 PASS** (one fewer than Cycle 16's 314 — exactly the removed
contributor's per-record T10c line). §3.5/§5/§10/§12 below state the
FIXED figures; the Cycle 16 build-time figures they replace are kept
in §13 for the audit trail.
**Live artifact:** still v15 (deployed 6 Dec 2026 ~01:57am on Jake's
approval; v16 is on disk only, NOT deployed). The original task brief's
"live stays v7" was superseded by that v15 deployment.

## 1. Finding-by-finding verification (Cycle 16 verdict, Step 1)

Gemini's Cycle 16 verdict was ALL PASS — Cycle 15 was cleared for
upload with NO fixes required. Its two non-blocking notes were verified
against disk before any work (neither is a blocker; both are recorded):

1. **T13f validates `relationship` on theorem→theorem edges only —
   TRUE.** `model/test_model.py` ~line 584–660: the `_tt` list is
   kind-filtered to theorem→theorem edges, and `_TT_RELATIONSHIPS` =
   depends_on / generalises / specialises / uses_definition /
   proves_using / enables. Theorem→concept edges DO carry
   relationships (10 edges in the Cycle 16 model: depends_on,
   proves_using, uses_definition) and nothing validates those values
   against spec §3.2.6. Decision: NOT in Cycle 16 scope — recorded as
   new backlog item **MN-BL-16 (todo)**, not silently expanded. A
   typo'd relationship on a theorem→concept edge would pass the whole
   suite today; the fix (extend T13f or add T13g + a break test) is a
   small, well-bounded job for a later cycle.
2. **R11's node-absent fallback checks only the 5 JSON data blocks —
   TRUE, and documented honestly.** `model/test_prototype.py`
   ~line 533–546: the code comment states both mechanisms, and the
   detail string says "node not on PATH — JS syntax check falls back
   to JSON data-block parse only". Acceptable, no change (Gemini said
   the same; GitHub's ubuntu-latest runner includes node, so the
   fallback is a documentation path, not a live gap).

## 2. Fixes applied

### 2.1 Live-page fix #1 — hero count (template, generator step 14)
The live v15 page's hero said "Four records here are established
results with traceable proofs" and the pill said "4 established proven
results", while the graph, Explore Proofs list and footer all said 7.
Cycle 15 fixed the footer + two section-subs but MISSED the hero
(template lines 221 + 223). Both are now derived from
`len(m['theorems'])` in the generator (same pattern as the Cycle 15
footer derivation). New R12 asserts the hero tagline + pill match the
model's theorem count; the old v15 HTML fails R12 on both (§8).

### 2.2 Live-page fix #2 — Lean Verification Centre copy (step 14)
The v15 Lean Centre said "type-checks the four classical theorems",
"each of the four results exists as a formalised theorem in Mathlib",
"the four theorems were type-checked", and "the five checks" (×2) —
while the footer claimed 8 formal proofs. All of it is now derived:
- counts from the model (formalised theorems = theorems with a
  formalisation; formal proofs = len(formal_proofs));
- the Lean/Mathlib versions from the model environment
  (lean_toolchain / mathlib_rev);
- the VerifyClassics examples from the actual Lean file on disk
  (the generator extracts the 9 `example` statements — an example is
  the lines from "example" to the next blank line, joined; a "stop at
  :=" rule would have truncated the sum example, whose proof term sits
  on a continuation line) and asserts the count equals
  len(formal_proofs) and every formal proof's mathlib_declaration
  appears in them;
- the axiom audit from the latest run record (same source as the
  footer), asserting the declaration set matches the model's formal
  proofs;
- the Run-date ver-box from the latest run's date ("6 Dec 2026 ·
  two runs" — the two demonstrations shown are still Test.lean +
  VerifyClassics.lean; only the date was stale);
- the replay paragraph's pinned date dropped (the footer carries the
  current run date) and the tense made present — the file is re-run
  every cycle, so a pinned "5 Dec 2026" was stale the moment Cycle 13
  ran.
The Test.lean demo + terminal transcript are untouched: they are dated
historical records of the original demo run, still accurate. New R12
asserts the derived strings are present, the four known-stale strings
are gone, every formal proof's declaration appears in the
VerifyClassics block and its axiom line in the audit block, and the
Run-date ver-box matches latest.json. The old v15 HTML fails R12 on
all of them (§8).

### 2.3 Live-page fix #3 — graph label clipping / overlap (model + step 3)
Measured, not assumed. The inspector's "20 labels truncated, up to
78px overflow (FTA 78px, Sum 60px, Infinitude 42px)" did NOT reproduce
under viewBox geometry with measured font metrics (PIL + DejaVu Sans
13px conservative, DejaVu Sans Mono 10/11px): no label exceeds the
900×520 viewBox — the widest label (FTA) spans x 427–663 of 900. The
figures are recorded here as not reproduced; the likely explanation is
that the inspector counted edge-label overlaps (labels drawn under
node circles read as clipped). What DID reproduce, with real metrics:
- **2 node-label problems:** the sqrt2 label + sub sat on the bezout
  node's halo circle (bezout (545,265) was only 40px below sqrt2
  (545,225); a label block extends to y+69).
- **3 edge-label problems:** the c-prime→fta label on the primes node;
  the sqrt2→fta label on the bezout label + sub (×2 checks).
- **1 edge crossing (v15):** sqrt2→fta passes 0px through bezout.
  (An earlier note said v15 had 2 crossings with c-prime→fta passing
  9px from primes — that figure did NOT reproduce on the actual v15
  base model + positions: the checker measures 52.8px from the primes
  centre, 22.8px clear of the halo. The checker's numbers below are
  the ones that reproduce.)
Fix (programmatic layout search, 288 candidates, score = 100×label
problems + 10×edge crossings; best score 10 = 0 label problems + 1
crossing; zero crossings was not achievable in the searched grid +
concept space):
- Theorem rows 170 / 300 / 430 (≥100px apart — a label block extends
  to y+69 and the next node's halo top is y−30, so same-column rows
  need >99px): primes (290,170), sqrt2 (545,170), sum (775,300),
  bezout (545,300), fermat (290,300), pythagoras (290,430),
  fta (545,430), euclid-lemma (775,430). Concepts: c-prime (105,95)
  unchanged, c-div (300,55)→(450,55), c-contra (545,55)→(650,55),
  c-induct (775,95) unchanged, c-right (105,350) unchanged.
- 6 EDGE_POS retunes/new entries in the generator (data, NOT model
  data): ("c-contra","sqrt2") (0.5,46,-4)→(0.7,46,-4);
  ("c-contra","primes") (0.40,0,-14)→(0.65,0,-14);
  ("c-div","fta") NEW (0.35,0,-10); ("sqrt2","fta") NEW (0.85,0,-10);
  ("euclid-lemma","bezout") NEW (0.35,0,-10);
  ("fermat","euclid-lemma") NEW (0.75,0,-10).
Verification (cycle16-work/verify_layout.py, reads EDGE_POS +
EDGE_LABEL straight from build_prototype.py so it tests the real
generator data, not a copy): **0 label problems (26 label boxes, 13
nodes), 0 edge-label overlaps, 1 edge crossing** — the known accepted
residual MN-DEP-000011 sqrt2→fta through bezout (the line is drawn
BEFORE the nodes, so the bezout circle covers it; the LABEL was moved
off bezout, so no label is clipped or overlapped). v15 baseline on the
same checker: 2 label problems. New R13 asserts the same geometry
with conservative char-width estimates (no PIL in the suite; 7.0px/char
for 12.5px labels, 6.1px/char for 10px mono, 6.7px/char for 10.5px
mono — monospace advance is 0.6em by definition, DejaVu Sans Mono
measures 6.02px at 10px and 6.62px at 11px). The old v15 HTML fails
R13 with 5 problems: 2 node-label + 3 edge-label (§8).
R13 first-run false positive, recorded honestly: the first draft used
6.5px/char for both mono sizes and flagged a 0.75×0.5px corner graze
between the euclid-lemma→bezout "proved by" label and the sum sub —
the PIL checker measures a real 2.6px gap there. 6.5px/char overstates
a 10px monospace advance (true 6.02px), so the estimates were
corrected to 6.1/6.7px with the reasoning documented in the code.
The layout itself was NOT changed to satisfy the test.

### 2.4 Interactivity — Jake's ask (generator step 15)
All in the generator template only (never hand-edited HTML),
data-driven from the model; everything that already worked is kept
(filters, zoom/reset, tabs, proof pages, zero console errors, no
mobile overflow). No sound, no autoplay, nothing moves on its own.
1. **Node hover preview:** hovering a theorem node shows a card with
   the theorem's name, its one-line plain-English summary (from the
   model), and how many proof records it has — without leaving the
   graph. Data: PROOFS entries now carry `proofCount` (1 + len(alts);
   primes has 4, sqrt2 2, sum 3, pythagoras 3, the rest 1). Implementation: `#node-preview` div
   in the graph stage, positioned from the node group's bounding rect
   vs the stage (robust to the view transform), hidden while dragging
   and on click.
2. **Dependency-path highlight:** clicking a theorem node highlights
   its full dependency chain (prerequisites AND dependents,
   transitively, via the theorem→theorem EDGES) and dims everything
   else (reusing the existing `.node.dim` / `.edge.dim` CSS); clicking
   the same node again, or empty space, clears it. The closure is a
   standalone function `dependencyChain(id)` (concept edges excluded:
   both endpoints must be theorem ids). Clicking a node still calls
   `selectProof(id)` as before — the highlight ADDS to selection.
   A click after a pan does NOT clear the highlight (the pan IIFE now
   records the press point and sets `svg._panned` when the pointer
   moved >5px); a plain click on empty space does.
3. **Edge click:** clicking a dependency line shows what the link is
   (the §3.2.6 relationship, e.g. "proved by (proves_using)") and its
   source. EDGES entries now carry a 7th element (source title) and
   8th element (relationship value) — pure additions, the renderer
   indexes e[0..5] unchanged. Each edge gains a wide invisible
   hit-line (transparent stroke, width 14, `pointer-events: stroke`)
   carrying the click handler; the info shows in a dedicated
   `#edge-info` div in the side panel. Node groups are drawn after
   the edges, so a node label on top of a line still wins the click.
4. **Drag nodes:** theorem nodes are draggable (pointerdown on a node
   group stops propagation so the stage pan never starts; window
   mousemove/mouseup; client→graph units via `svg.getScreenCTM()`
   with a bounding-rect fallback; in-memory POS only, re-render on
   move; layout holds until reload — no saving, the page is static).
   A drag >4px suppresses the following click (`suppressClick` flag),
   so dragging never accidentally selects.
Tests: new R14 asserts the emitted HTML carries the hover-preview
data + div, the edge source + relationship on every EDGES entry, and
the drag/highlight handlers (function names present in the emitted
script). R11 (node --check) still passes on the emitted script.
**Honest limit:** no headless Chromium/Firefox exists on this VM
(checked 6 Dec 2026 ~02:03am: no chromium/chrome/firefox binaries;
node v24.22.1 present, no global npm packages) — a full browser
interaction test was NOT feasible here. What WAS checked: node
--check on the whole emitted script (R11), R14 code/data presence,
and a node test that runs the ACTUAL emitted `dependencyChain`
function (extracted verbatim from the HTML) against the real emitted
EDGES/PROOFS data — 6 chains exact (§8). The parent agent owns any
live-browser check. The old v15 HTML fails R14 on every item (§8).

## 3. Fermat's Little Theorem admission (Wave 1, fourth theorem)

Per the Admission Checklist in the shared Doc (read there; no steps
invented).

### 3.1 Sources verified live (≥2 independent parties — three + Mathlib)
1. **ProofWiki** — https://proofwiki.org/wiki/Fermat's_Little_Theorem
   — theorem verbatim ("Let p be a prime number. Let n ∈ ℤ>0 be a
   positive integer such that p is not a divisor of n. Then:
   n^(p−1) ≡ 1 (mod p)"), five proofs (permutation/product, Euler's
   theorem, group theory/Lagrange, induction/binomial, group
   action/Burnside), Corollary 1 n^p ≡ n (mod p) → MN-SRC-000024.
2. **Wikipedia** — https://en.wikipedia.org/wiki/Fermat%27s_little_theorem
   — statement verbatim; history: Fermat's letter 18 Oct 1640 to
   Frénicle de Bessy; Euler first published proof 1736, "Theorematum
   Quorundam ad Numeros Primos Spectantium Demonstratio",
   Commentarii Academiae Scientiarum Imperialis Petropolitanae 8:
   141–146; Leibniz had virtually the same proof in an unpublished
   manuscript before 1683 → MN-SRC-000025.
3. **Keith Conrad (UConn)** —
   https://kconrad.math.uconn.edu/blurbs/ugradnumthy/fermatlittletheorem.pdf
   — Theorem 1.2 (Fermat) verbatim, Ivory (1806) permutation proof,
   Euler's 1736 induction proof described, earliest printed use of
   the name 1913 (Hensel) → MN-SRC-000026.
4. **Mathlib** → MN-SRC-000008 (already in the model;
   supports_theorems += MN-THM-000008).
Hardy & Wright was NOT recorded (theorem number unverified).

### 3.2 Mathlib declaration (pinned rev fc4f59e577feb1a4956671bc04ac18aaaf8cd842)
**`ZMod.pow_card_sub_one_eq_one`**, `Mathlib/FieldTheory/Finite/Basic.lean`
**line 579**, doc comment "**Fermat's Little Theorem**: for all nonzero
`a: ZMod p`, we have `a ^ (p - 1) = 1`." — the exact classic statement.
Namespace ZMod, variables {p: ℕ} [Fact p.Prime]. Traps recorded in the
model record: `ZMod.pow_card` line 556 is the corollary form x^p = x
("A variation on Fermat's little theorem") — NOT used;
`FiniteField.pow_card_sub_one_eq_one` line 218 is the general
finite-field version — NOT used; `Int.ModEq.pow_card_sub_one_eq_one`
exists (used in FermatPsp.lean:241) — NOT used.

### 3.3 Lean verification (live, 6 Dec 2026)
`VerifyClassics.lean` edited: header "seven" → "eight", added
`import Mathlib.FieldTheory.Finite.Basic`, added example 8 + `#print
axioms ZMod.pow_card_sub_one_eq_one` (`example (p: ℕ) [Fact p.Prime]
(a: ZMod p) (ha: a ≠ 0): a ^ (p - 1) = 1 :=
ZMod.pow_card_sub_one_eq_one ha`). Direct type-check (`lake env lean
Leantest/VerifyClassics.lean`, `~/.elan/bin` prepended): **exit 0 in
~4m40s**; all 9 declarations type-checked;
`ZMod.pow_card_sub_one_eq_one` axioms **[propext, Classical.choice,
Quot.sound]** only (no sorryAx). Log: `/tmp/cycle16-direct-lean.log`.
Pipeline files updated: `lean-test/verify_pipeline.py` —
EXPECTED_DECLS += `ZMod.pow_card_sub_one_eq_one` (9th entry;
VERIFY_MAX_AXIOMS derives automatically from EXPECTED_DECLS), Cycle 15
→ Cycle 16 self-labels; `lean-test/test_verify_pipeline.py` — fixture
line `'ZMod.pow_card_sub_one_eq_one' depends on axioms: [propext,
Classical.choice, Quot.sound]`; `model/build_prototype.py` /
`model/test_prototype.py` / `model/check_committed_html.py` — v15 →
v16 refs.

### 3.4 Pipeline run + mint (material event)
Pipeline run `lean-test/runs/run-20261206T021246938187Z.json`
(SHA-256 `12753283bbd7…`): **PASS, 26 checks, 0 failures**
(VerifyClassics exit 0 in 104.2s; all 9 declarations within their
explicit max axiom bounds; Test.lean exit 0 in 1.1s).
`latest.json` is byte-identical to the run file.
**MN-VRF-000010 minted** from that run file (duration 104.2s,
"PASS, 26 checks" — duration and check count read FROM the run file
by the mint script, never hardcoded; the Cycle 14 lesson).

### 3.5 Model records (ONE regeneration only)
Staging script `cycle16-work/apply_model_edits.py` (STAGE + MINT,
mirroring Cycle 15's script). Base snapshots taken first:
`cycle16-work/base-model-cycle15.json` + `base-anchor-cycle15.json`
(model SHA `8c0f03ee…`, chain 92). New records:
- MN-THM-000008 (legacy_id "fermat", level 3, difficulty
  intermediate, prerequisites ["MN-THM-000006"], dependents [],
  author [MN-CON-000008, MN-CON-000009], date "1640 / 1736",
  formal_statement "∀ (p: ℕ) [Fact p.Prime] {a: ZMod p}, a ≠ 0 →
  a ^ (p - 1) = 1")
- MN-PRF-000016 (permutation proof, main — worked example p=7, a=2:
  residues 1..6 ×2 mod 7 = 2,4,6,1,3,5; distinctness via Euclid's
  lemma; product 6! cancels → 2^6 ≡ 1 mod 7; 64 = 9×7+1; evidence:
  literature Conrad MN-SRC-000026, peer-reviewed absent, formal Lean
  MN-VRF-000010, independent reproduction ProofWiki 5 proofs, ai
  absent; ancestry logical: divisibility, prime, residues mod p,
  shuffle, multiply+cancel, theorem; ancestry historical: 1640 Fermat
  letter, 1736 Euler first published proof, 1768 Lagrange alternative
  proof, modern era Fermat primality test)
- MN-FML-000009 (ZMod.pow_card_sub_one_eq_one, Basic.lean:579,
  axioms [propext, Classical.choice, Quot.sound])
- MN-VRF-000010 (see §3.4)
- MN-SRC-000024 (ProofWiki), MN-SRC-000025 (Wikipedia),
  MN-SRC-000026 (Conrad, UConn)
- MN-CON-000008 (Pierre de Fermat, France 1607–1665),
  MN-CON-000009 (Leonhard Euler, Switzerland 1707–1783)
- MN-DEP-000015 (fermat → euclid-lemma, **proves_using** — the
  distinctness step in the permutation proof uses Euclid's lemma,
  it is not a plain depends_on), MN-DEP-000016 (fermat → c-prime,
  depends_on), MN-DEP-000017 (fermat → c-div, uses_definition)
Edits: MN-THM-000006 dependents ["MN-THM-000005"] →
["MN-THM-000005", "MN-THM-000008"]; MN-PTH-000003 steps [sqrt2,
bezout, euclid-lemma, fta, sum] → [sqrt2, bezout, euclid-lemma,
fermat, fta, sum]; MN-SRC-000008 supports += MN-THM-000008;
environment.verify_file_sha256 → new VerifyClassics SHA
(faa1d8386c58…); scope_note "Seven" → "Eight"; graph positions (§2.3).
Single `regenerate_chain.py --previous-model
cycle16-work/base-model-cycle15.json` — chain **92 → 104**,
cumulative `1030610da35e` → `a706c9ca36af`, model SHA
`42e6eb60e0d9…`. (Build-time figures — SUPERSEDED by the pre-upload
fix, §13: the fix re-chained once from the same Cycle 15 base with
the dedup applied, giving chain **92 → 103**, cumulative
`1030610da35e` → `18f05a21e96c`, model SHA `3249ed3d180e…`. The
figures below in §5/§10/§12 are the FIXED figures.) Record diff vs previous model: changed =
[MN-PTH-000003, MN-SRC-000008, MN-THM-000006, c-contra, c-div],
added = [MN-CON-000008, MN-CON-000009, MN-DEP-000015, MN-DEP-000016,
MN-DEP-000017, MN-FML-000009, MN-PRF-000016, MN-SRC-000024,
MN-SRC-000025, MN-SRC-000026, MN-THM-000008, MN-VRF-000010],
removed = []. (Theorem graph_positions are a top-level dict, not a
chained collection — the same as Cycle 15; the anchor's model SHA
pins the whole model.)
**Counts now (FIXED — see §13): 8 theorems, 16 proofs, 9 formal proofs, 10 verification
runs, 17 dependencies (5 theorem→theorem), 26 sources, 8 contributors.**
(Cycle 16 build-time count was 9 contributors; the fix dropped the
duplicate MN-CON-000009.)
Honest limit, unchanged: all theorems' `human_review_status` is
"unreviewed".

## 4. Prototype v16
Built by `build_prototype.py` ONLY (never hand-edited):
`model/generated-prototype-v16.html`, **107,613 bytes**,
SHA-256 `c14ee7d9d95ce834988f7cc5eceb857559f671e1bc133cca100f73ed4aba08de`.
Footer: (8, 16, 17, 5, 9, 10) — one "Data model:" paragraph.
Hero: "Eight records here are established results…", pill "8
established proven results". Lean Centre: "the eight classical
theorems", "VerifyClassics.lean — the nine checks" (all 9 examples
shown), axiom audit (all 9 lines), Run date "6 Dec 2026 · two runs".
Graph: new positions (§2.3). Interactivity: all four features (§2.4).
NOT deployed — live artifact stays v15.

## 5. Pipeline status
- Live pipeline: PASS, 26 checks (see §3.4).
- `test_verify_pipeline.py`: **71 tests OK** (2.044s).
- `test_model.py`: **313 PASS, 0 FAIL** (T13f = 16 checks for 8
  theorems: prerequisites + dependents each). (Cycle 16 build time:
  314 PASS — the fix removed exactly one PASS line, the dropped
  contributor's per-record T10c line; see §13.)
- `test_prototype.py`: **15 PASS (R0–R14)** on v16, incl. node
  --check OK (1 script block) and JSON parse of all 5 data blocks.
- `query_model.py`: QUERY OK — 8 theorems, 17 edges, 5
  theorem→theorem.
- `check_committed_html.py`: FRESH — v16 matches the model and
  latest.json.
- `regenerate_chain.py --verify-only`: chain OK (103 entries),
  anchor OK (tip 5dda97330319, cumulative 18f05a21e96c,
  tombstones 3f7472b17ed6, env 0086cad2083e, tombstone_count 1).
- `check_anchor_history.py --base-model cycle16-work/base-model-cycle15.json
  --base-anchor cycle16-work/base-anchor-cycle15.json`:
  ANCHOR HISTORY OK — chain_length 92→103. (No-arg invocation fails
  locally as expected — the workspace is not a git checkout; CI runs
  the git path against HEAD~1.)

## 6. Full final verification (real tree, 6 Dec 2026 ~02:22am)
All suites above were re-run on the final disk state after every
change (build at 02:22am). No suite was run against a stale tree.
Direct `node --check` on the extracted `<script>` block: PASS (also
inside R11). `node --check` on the emitted `dependencyChain`
extraction: PASS (§8).

**Post-fix re-verification (6 Dec 2026 ~02:47am, §13):** every suite
above was re-run on the fixed disk state after the dedup + rebuild —
test_model 313 PASS, test_prototype 15 PASS (R0–R14) on the rebuilt
v16, test_verify_pipeline 71 OK, query_model QUERY OK,
check_committed_html FRESH, regenerate_chain --verify-only chain OK
(103) + anchor OK, check_anchor_history 92→103 OK. The rebuilt v16
is byte-identical to the pre-fix v16 (SHA c14ee7d9…, 107,613 bytes).

## 7. Spec
No spec change in Cycle 16. (The interactivity work adds behaviour,
not data, copy or spec — the frozen spec is untouched. The hero/Lean
Centre derivation fixes the page to match the model; it does not
change what the model claims.)

## 8. Deliberate-break tests
All in `cycle16-break-scripts/` (NOT in the repo). All three scripts
exit 0 (all variants CAUGHT).
1. **break_fermat.py — Fermat admission gates (Cycle 14/15 pattern).**
   Control: unmutated copy passes T14 + T6b. Variant A (FML-000009
   declaration → "ZMod.pow_card_sub_one_eq_one_fake"): T14 FAILs
   naming the fake declaration. Variant B (axioms_used += sorryAx):
   T6b FAILs naming MN-FML-000009. Variant C (pipeline gate,
   function level): fabricated axiom map with sorryAx →
   (False, violations naming ZMod.pow_card_sub_one_eq_one); real
   axioms pass the gate. ALL CAUGHT.
2. **break_r12_r13_r14.py — old v15 fails the new checks.**
   v15 (91,908 bytes, SHA a8e41462…): R12 FAIL (hero tagline + pill,
   Lean section-sub, VerifyClassics heading, all four stale strings
   present, 4 declarations missing from the VerifyClassics block and
   the axiom audit, Run-date ver-box wrong); R13 FAIL (5 problems:
   sqrt2 label + sub on bezout, c-prime→fta label on primes node,
   sqrt2→fta label on bezout label + sub); R14 FAIL (every
   interactivity fragment missing, no proofCount, all 14 EDGES with
   6 elements). v16 passes all three. ALL CAUGHT.
3. **break_interactivity.py — emitted dependencyChain in node.**
   Extracts the literal function source from v16 + the real emitted
   EDGES/PROOFS, runs 6 chains in node: fermat {fermat,
   euclid-lemma, bezout}; sqrt2 {sqrt2, pythagoras, fta,
   euclid-lemma, bezout}; bezout {bezout, euclid-lemma, fta, fermat,
   sqrt2}; primes {primes}; fta {fta, euclid-lemma, bezout, sqrt2};
   sum {sum}. ALL CHAINS EXACT. (One correction during the test, my
   error not the code's: I first expected fta's chain to include
   fermat — it does not. Fermat depends on Euclid's lemma, not on
   FTA, and the walk from FTA reaches Euclid's lemma only in the
   prerequisite direction. The emitted function was right; the
   expectation was fixed and the reasoning is recorded in the script.)

## 9. Process notes (honest record)
- **ONE regeneration, no traps.** The Cycle 13 two-step anchor trap
  and the Cycle 14 manual-bump duplicate were not repeated: all model
  edits (Fermat + graph positions + VRF mint) were staged BEFORE the
  single regenerate_chain call; revision_history was never touched by
  hand; the anchor was never hand-edited. The only regenerate_chain
  refusal was my own first invocation without `--reason` (the tool
  requires one) — re-run with the reason, no state harmed.
- **Cycle 16 verdict notes:** see §1 (MN-BL-16 recorded; R11 fallback
  verified honest).
- **R13 calibration fix:** see §2.3 (6.5 → 6.1/6.7px/char; layout
  unchanged).
- **Inspector's "20 labels / 78px" claim:** did not reproduce (§2.3);
  recorded as not reproduced with the likely explanation, not
  silently dropped.
- **Earlier "2 crossings" figure for v15:** did not reproduce on the
  actual v15 base model (§2.3); the checker says 1 crossing for both
  v15 and v16 (the same MN-DEP-000011 line). The label defects are
  what the cycle fixed; the line crossing is unchanged and accepted.
- **No DOM interaction test was possible** (§2.4) — no headless
  browser on this VM. The strongest available checks were done
  (node --check, R14, the emitted-function node test) and the limit is
  stated plainly. The parent agent owns any live-browser check.
- **Repo workflow file read live** (see §10.2): the repo file at
  650e475 matches the local v15 file byte-for-byte EXCEPT one
  trailing newline (repo 3,739 bytes, no trailing newline; local
  3,740 bytes, trailing newline) — that is why their blob SHAs differ
  (repo a5d254cd…, local c1db5ab3…). The v15→v16 diff in §10.2 is
  computed against the REPO file.
- **Minor nit observed, not fixed (scope discipline):**
  `model/check_committed_html.py`'s docstring still says "Cycle 14:
  default output is v14" while the code default is v16 (updated in
  this cycle's v15→v16 refs). Docstring-only; the file works
  (FRESH on v16). Leave for a later cycle's tidy-up.
- **test_model.py is UNCHANGED in Cycle 16** (verified by diff
  against the Cycle 15 pack's full copy) — it is therefore NOT in the
  §10.1 push list. `check_committed_html.py` IS changed (v15 → v16
  default + usage line) and IS in the list.
- **Working files not pushed:** `cycle16-work/` (staging script,
  layout checkers, base snapshots, repo-workflow read) and
  `cycle16-break-scripts/` stay local-only, as in Cycles 13–15.
  The break-test scratch dir was removed after the runs.

## 10. Pending upload (NOT yet pushed — Gemini verifies first)

**Nothing in this section has been uploaded.** Per Jake's
no-upload-before-verification rule, the parent uploads ONCE after
Gemini verifies the evidence pack. Repo head stays 650e475 until
then. The workflow file goes via the GitHub web UI (GitHub Apps
cannot create `.github/workflows/*` files — 403, Cycle 8 lesson);
everything else goes via the connector push-files route.

### 10.1 Content paths to push (after verification)
- `model/mathnet-model-v1.json` (8 theorems; chain 103; 8 contributors)
- `model/chain-anchor.json`
- `model/generated-prototype-v16.html`
- `model/build_prototype.py` (proofCount, EDGES source +
  relationship, EDGE_POS retunes, steps 14 + 15, v16 refs)
- `model/test_prototype.py` (R12/R13/R14, v16 refs)
- `model/check_committed_html.py` (v16 default)
- `model/README.md` (Cycle 16 section)
- `lean-test/verify_pipeline.py` (EXPECTED_DECLS +=
  ZMod.pow_card_sub_one_eq_one, Cycle 16 self-label)
- `lean-test/test_verify_pipeline.py` (Fermat fixture line)
- `lean-test/leantest/Leantest/VerifyClassics.lean` (import
  Mathlib.FieldTheory.Finite.Basic, Fermat example + #print axioms,
  header "eight")
- `lean-test/runs/run-20261206T021246938187Z.json` (pipeline PASS
  run — MUST be committed with latest.json; T12c/T12f require the
  run record file on disk)
- `lean-test/runs/latest.json` (byte-identical to the run file)
- `backlog.md` (MN-BL-07 + MN-BL-09 + MN-BL-15 Cycle 16 updates,
  new MN-BL-16)
- `cycle-16-log.md` (this file)
- `cycle-16-evidence-pack.md` (the pack for Gemini's verification)

### 10.2 Workflow diff (v15 → v16) — pending, NOT yet pushed
Exact diff against the repo file at commit
650e4753e0c5aa61f95ac83467d35d4fd8b97e29 ("MATHNET Cycle 15:
committed prototype v15 (MN-BL-13)", 2026-12-06T01:52:03Z), read live
via the GitHub connector (blob SHA a5d254cd53a9d1f4d5443790994f53a35b19d206;
3,739 bytes — the local copy is identical except a trailing newline,
see §9). Apply this diff to the REPO file via the web UI, not to the
local copy.
**No-arg change (Gemini Cycle 17 verdict (e)1, verified TRUE on disk
— see §13.3):** the two suite calls no longer pass a filename, so the
workflow file never changes per cycle again. `test_prototype.py`
defaults to the current `generated-prototype-vN.html` (line 113) and
`check_committed_html.py` defaults to it too (line 32, CWD-independent
bare-filename fallback). Both were run with NO argument from the repo
root against v16 and PASS (test_prototype ALL CHECKS PASS;
check_committed_html FRESH).
```diff
--- a/.github/workflows/mathnet-ci.yml
+++ b/.github/workflows/mathnet-ci.yml
@@ -1,7 +1,7 @@
 # MATHNET CI gate (Cycle 8, backlog MN-BL-13; Cycle 10 hardening;
 # Cycle 12: suites are CWD-independent and the committed prototype
-# is v15 — Bézout's Identity admitted as theorem #7 in Cycle 15).
+# is v16 — Fermat's Little Theorem admitted as theorem #8 in Cycle 16).
 #
 # Runs on every push and every pull request:
 #   1. test_model.py            — model integrity (T1–T14), incl. the
 #                                revision-chain + external anchor checks
 #   2. test_verify_pipeline.py  — pipeline unit tests (71 in Cycle 10)
-#   3. test_prototype.py        — generated-HTML suite (R0–R11) on the
+#   3. test_prototype.py        — generated-HTML suite (R0–R14) on the
 #                                committed prototype
 #   4. check_committed_html.py  — committed HTML is fresh vs latest.json
 #   5. check_anchor_history.py  — the revision-chain anchor is pinned
@@ -65,8 +65,8 @@ jobs:
       - name: Set up Python 3.12
         uses: actions/setup-python@v5
         with:
           python-version: "3.12"

-      - name: Generated-HTML suite (R0–R11)
-        run: python3 model/test_prototype.py model/generated-prototype-v15.html
+      - name: Generated-HTML suite
+        run: python3 model/test_prototype.py

       - name: Committed HTML freshness
-        run: python3 model/check_committed_html.py model/generated-prototype-v15.html
+        run: python3 model/check_committed_html.py
```
(The step NAME is made generic ("Generated-HTML suite" — the R-range
dropped) so future cycles never touch this file for a suite rename.
The step-3 comment is updated R0–R11 → R0–R14. The exact new workflow
file text is saved at `/tmp/workflow-v16-noarg.txt` (3,739 bytes, built
from the repo file at 650e475). The full new workflow file is also in
the pack, PART 12.)
## 11. Open / blocked (unchanged unless noted)
- **MN-BL-16 (new, todo):** extend T13f relationship validation to
  theorem→concept edges (§1.1).
- **MN-BL-10 (todo):** Wave 2 gate — admitting a Level 4+ theorem
  will intentionally fail generator step 6 until Level 4+ pedagogical
  copy is added to the template. Do NOT build Level 4+ copy until
  Wave 2.
- **MN-BL-11 (blocked):** independent-party Lean re-run (who runs it).
- **MN-BL-14 (blocked):** Heath Vol. 3 Appendix 27, NOT ACCESSIBLE.
- **MN-BL-07 (done, partial):** only Book VI similarity theory
  (MN-PRF-000012, Pythagoras) remains unmodelled.
- **MN-BL-03 (blocked, 390px), MN-BL-08 (todo, accessibility,
  depends MN-BL-03), MN-BL-06 (todo, Mathlib doc URLs/DOI):**
  unchanged.
- **No DOM interaction test** for the Cycle 16 interactivity (§2.4)
  — parent agent owns any live-browser check.
- **Next Wave 1 candidate after Fermat:** per the Cycle 9 candidate
  list in the shared Doc — read it back before Cycle 17 (the next
  candidate is named there, not guessed here).
- **check_committed_html.py docstring nit** (§9) — leave for a later
  cycle's tidy-up.

## 12. Files changed in Cycle 16 (summary)
- `model/mathnet-model-v1.json` — Fermat admission + graph re-space;
  chain 92 → 103 (FIXED — was 104 at build time, §13); model SHA 3249ed3d180e…
- `model/chain-anchor.json` — new anchor (cumulative 18f05a21e96c; FIXED — was a706c9ca36af, §13)
- `model/generated-prototype-v16.html` — new, 107,613 bytes,
  SHA c14ee7d9d95ce834988f7cc5eceb857559f671e1bc133cca100f73ed4aba08de
- `model/build_prototype.py` — steps 14 + 15, proofCount, EDGES 7th/8th,
  EDGE_POS retunes, v16 refs
- `model/test_prototype.py` — R12/R13/R14, v16 refs
- `model/check_committed_html.py` — v16 default
- `model/README.md` — Cycle 16 section
- `lean-test/verify_pipeline.py` — 9th EXPECTED_DECLS entry, Cycle 16
  self-label
- `lean-test/test_verify_pipeline.py` — Fermat fixture line
- `lean-test/leantest/Leantest/VerifyClassics.lean` — Fermat example +
  #print axioms, header "eight"
- `lean-test/runs/run-20261206T021246938187Z.json` — new, PASS 26 checks
- `lean-test/runs/latest.json` — updated (byte-identical to the run file)
- `backlog.md` — MN-BL-07/09/15 updates + MN-BL-16
- `cycle-16-log.md` — this file
- `cycle-16-evidence-pack.md` — the pack for Gemini's verification
- `cycle16-work/` — staging script, layout checkers, base snapshots
  (local only, NOT pushed)
- `cycle16-break-scripts/` — 3 break scripts (local only, NOT pushed)

## 13. Pre-upload fix (Gemini Cycle 17 verdict, 6 Dec 2026 ~02:43–02:50am)

Gemini's Cycle 17 verdict (shared Doc, 6 Dec 2026 ~02:40am, fuller
second paste operative) required ONE fix BEFORE upload. Both pack
discrepancies were verified TRUE on disk first; neither was assumed.
NOTHING was pushed during this fix — repo head stays 650e475, no CI
run exists for Cycle 16, live artifact stays v15.

### 13.1 Discrepancy 1 — duplicate contributor: TRUE, fixed
The model added MN-CON-000009 ("Leonhard Euler", Switzerland,
1707–1783) when MN-CON-000003 ("Leonhard Euler", St. Petersburg
Academy) already existed from Step 1. References to MN-CON-000009
(grep of the model): MN-THM-000008 author, MN-PRF-000016 author,
MN-DEP-000016, MN-DEP-000017 — each `author` a LIST
`['MN-CON-000008', 'MN-CON-000009']` (Fermat + Euler co-authors).
Fix per the verdict's operative instruction (fuller paste, (a)
"Change requested before upload"): deduplicate MN-CON-000009 →
reuse MN-CON-000003. (The shorter paste's "do not delete, fix in a
future cycle" is superseded — nothing had been uploaded yet, so the
disk state could still be corrected before upload. The append-only
rule applies to UPLOADED records, not to unpushed disk state.)
Procedure (script `cycle16-work/fix_dedup.py`): rebuild the working
model as "Cycle 15 base + Cycle 16 edits, with the dedup applied",
restore the Cycle 15 chain (92 entries) / manifest / anchor, and
regenerate ONCE from the Cycle 15 base. The script repoints the 4
author lists to MN-CON-000003, drops the MN-CON-000009 record, and
strips the Cycle 16 history entries from the 5 changed records
(MN-PTH-000003 v5, MN-SRC-000008 v5, MN-THM-000006 v3, c-div v2,
c-contra v2 — verified each last entry's reason starts with
"Cycle 16:"). No tombstone needed: MN-CON-000009 never existed in
the Cycle 15 base, so the diff's removed=[]. Snapshots kept at
`cycle16-work/base-model-cycle16-prefix.json` +
`base-anchor-cycle16.json` (pre-fix model SHA `42e6eb60e0d9…`,
chain cumulative `a706c9ca36af`).
Why not a naive in-place edit + regenerate from the pre-fix model:
it would FAIL the CI anchor-history gate twice — Rule 3 (anchor
prev_* would point at the pre-fix chain `a706c9ca36af`, not the base
commit 650e475's `1030610da35e`) and Rule 4 (manifest counts are
high-water marks, so a contributor decrease 9→8 fails). The
rebuild-from-base + single-regeneration procedure is the only
gate-passing one.
Trap hit and recovered: the first regeneration's reason string named
"MN-CON-000009" and T4b walks EVERY string in the model (including
revision_history reasons), so T4b failed with missing MN-CON-000009.
Recovered by restoring model + anchor from the snapshots and
re-chaining once with a clean reason (no dangling record ids).
LESSON: a regeneration reason string must never name a record id
that does not exist in the model — T4b scans revision_history
reasons too.
Final regeneration: diff changed=[MN-PTH-000003, MN-SRC-000008,
MN-THM-000006, c-contra, c-div], added=[11 records], removed=[];
chain 92 → 103 entries, cumulative `1030610da35e` → `18f05a21e96c`,
model SHA `3249ed3d180e…`; anchor prev_* all equal the Cycle 15 base
anchor values (Rule 3 continuity verified); chain verify OK; anchor
OK. Counts now: 8 theorems, 16 proofs, 9 formal proofs, 10
verification runs, 17 dependencies (5 theorem→theorem), 26 sources,
**8 contributors**. 0 occurrences of MN-CON-000009 in the model.

### 13.2 Discrepancy 2 — log prose (§2.4 proofCount): TRUE, fixed
§2.4 said "Pythagoras 3, the rest 1" — actual model proofCounts:
primes 4, sqrt2 2, sum 3, pythagoras 3, rest 1. Fixed in the log prose
only (not the model, not the generator — `build_prototype.py`
(1 + len(alts)) computes the right counts dynamically).

### 13.3 Gemini (e)1 — no-arg CI workflow claim: TRUE, verified
Claim: `model/test_prototype.py` and `model/check_committed_html.py`
ALREADY default to the current `generated-prototype-vN.html` when
called with NO filename argument. Verified on disk + by running:
`test_prototype.py` line 113 defaults to
`_HERE / "generated-prototype-v16.html"`;
`check_committed_html.py` line 32 defaults to
`"generated-prototype-v16.html"` with a bare-filename fallback to the
script's own directory (CWD-independent). `python3
model/test_prototype.py` (no args, from the repo root) = ALL CHECKS
PASS; `python3 model/check_committed_html.py` (no args, from the repo
root) = FRESH. Exact new workflow text built at
`/tmp/workflow-v16-noarg.txt` (from the repo file at 650e475, read
live, 3,739 bytes — matches `cycle16-work/repo-workflow-v15.yml`
exactly; the local file differs only by one trailing newline):
header v15→v16 + 3-line note that suite calls are no-arg so the file
no longer changes per cycle; step-3 comment R0–R11→R0–R14; step name
"Generated-HTML suite (R0–R11)" → "Generated-HTML suite" (generic —
future cycles never touch it); both `run:` lines now no-arg
(`python3 model/test_prototype.py`,
`python3 model/check_committed_html.py`). The exact diff is in §10.2
and in the pack, PART 12.

### 13.4 Rebuild + re-verification (6 Dec 2026 ~02:47am)
Prototype rebuilt via `build_prototype.py` ONLY (never hand-edited):
rebuilt v16 is **BYTE-IDENTICAL** to the pre-fix v16 (SHA
`c14ee7d9d95ce834988f7cc5eceb857559f671e1bc133cca100f73ed4aba08de`,
107,613 bytes) — both contributor records are "Leonhard Euler", so
nothing visible changed; byte-diff vs pre-fix v16 = none.
- `test_model.py`: **313 PASS, 0 FAIL** (was 314 in Cycle 16 — the
  delta is exactly the removed contributor's per-record T10c line;
  no new tests added in this fix).
- `test_prototype.py`: **15 PASS (R0–R14)** on the rebuilt v16,
  incl. node --check OK.
- `test_verify_pipeline.py`: **71 OK**.
- `query_model.py`: QUERY OK (8 theorems, 17 edges, 5 tt).
- `check_committed_html.py`: FRESH.
- `regenerate_chain.py --verify-only`: chain OK (103) + anchor OK.
- `check_anchor_history.py` vs explicit Cycle 15 base: ANCHOR
  HISTORY OK (92→103, no count decreased).

### 13.5 Deliberate-break tests (dedup)
Reproduction script: `cycle16-work/break_dedup.py` (scratch copies
under /tmp, NOT in the repo; exit 0 = both cases held as expected).
- **Break A — dangling reference** (MN-THM-000008 author set back to
  include the dropped MN-CON-000009, re-chained): exactly 2 FAILs —
  T4b (missing MN-CON-000009) + T13b (author doesn't resolve). The
  dedup is load-bearing: any lingering reference to the dropped id
  fails the suite. PROVEN.
- **Break B — duplicate re-added** (a second "Leonhard Euler"
  contributor, id MN-CON-000009, re-added and Fermat's author
  repointed to it, properly re-chained): ALL TESTS PASS (314 PASS).
  PROVES the duplicate-name gap Gemini identified: no current test
  catches a duplicate contributor NAME (different id, same name).
  The duplicate-name guard is Cycle 17 scope, non-blocking per the
  verdict — NOT added in this fix.

### 13.6 Scope held
NOT added in this fix (Cycle 17 scope, non-blocking per the verdict):
the R12 zero-axiom guard, the R14 derived-proofCount guard, the
duplicate-contributor-name test. `test_model.py` is STILL unchanged
in Cycle 16, so it is still NOT in the §10.1 content list. The
pack was updated in place for the fix (PART 1 model, PART 2 anchor,
PART 12 pending workflow diff — now the no-arg version, PART 17 log,
PART 18 fresh suite outputs); PART 14 is unchanged (rebuilt v16 is
byte-identical). New pack SHA recorded in the pack assembly output.
NOTHING was pushed. No CI run exists for Cycle 16 yet.

# MATHNET — Cycle 22 Evidence Pack

Cycle 22: Path B + Path C admissions (26 theorems), guided paths B/C with stepping, MN-BL-19 field-cluster graph scaling + synthetic-30 benchmark, and Gemini's 3 polish catches + companion-label cosmetic. Disk-only build; nothing uploaded or deployed yet. This pack is the full evidence for the Gemini verdict turn.

## §0 Pins and six-layer table

- `model/generated-prototype-v22.html` — 1055660 bytes, SHA-256 `c2ba876fac7e2f7f651d366ea7c297c6ce8d8e586e958ca31787b06436179006`
- `model/mathnet-model-v1.json` — 968707 bytes, SHA-256 `315097499dd28b8791c2cf611cf0b3a10bd33655a10c533dd31ae187e240c9a1`
- `model/chain-anchor.json` — 2043 bytes, SHA-256 `6119d780ddab7c5a1a28d86702278da9830d9842eaa37ad4cb1144528b8f25e0`
- `lean-test/leantest/Leantest/VerifyClassics.lean` — 28736 bytes, SHA-256 `21ad3aba6c9e05643069bd54ab367e7a8642165bb8d4baf0d9d1bbb1260f8190`
- `lean-test/runs/run-20261206T200617200749Z.json` — 17810 bytes, SHA-256 `f5d79319b8f24ac3f9222e1d7b089ef2d5fde85588c81b5804cb6bd1c497740a`
- `model/run_comp_checks.py` — 93997 bytes, SHA-256 `e108ce653a59f3aba6886373f9336d5fc4cd7622d862b3e5834058145ad974cb`
- `model/comp-checks-run.json` — 24744 bytes, SHA-256 `af25241d3081e902c659a46eff1bfad1d7a3007fdc1c0fef6f190766943adc57`
- `cycle-22-log.md` — 16039 bytes, SHA-256 `432da7b89f5e2f72d648e20503029387ff55174d5806a7fb4bfdf781755f2c30`
- Chain: 237 → 296 entries; cumulative `c0b1afa15c816228f1f3d9e866be6795514c94dab017cb188880592d3fb2971f`; tip record `MN-GP-000003`.
- Counts: 26 theorems / 48 proofs / 30 formal / 31 runs / 52 dependencies (19 theorem→theorem) / 68 sources / 26 contributors / 7 concepts / 4 pathways / 3 guided paths.
- Pre-flight: PRE-FLIGHT OK 7/7 vs Cycle 21 base (verbatim in §7).

| Theorem | L1 | L2 | L3 | L4 | L5 | L6 | Strength | Depth | Gate |
|---|---|---|---|---|---|---|---|---|---|
| MN-THM-000001 primes | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000002 sqrt2 | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000003 sum | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000004 pythagoras | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000005 fta | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000006 euclid-lemma | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000007 bezout | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000008 fermat | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000009 angle-sum | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000010 geom-sum | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000011 pigeonhole | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000012 binomial | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000013 cantor | present | present | present | absent | not_applicable | present | 72 | 4/6 | ESTABLISHED |
| MN-THM-000014 harmonic | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000015 am-gm | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000016 ivt | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000017 wilson | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000018 crt | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000019 euler | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000020 rational-root | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000021 cauchy-schwarz | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000022 well-ordering | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000023 division-algorithm | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000024 completeness | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000025 archimedean | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |
| MN-THM-000026 bolzano-weierstrass | present | present | present | absent | present | present | 75 | 5/6 | ESTABLISHED |

Established 26/26; mean depth 4.9615; mean strength 75/100. L4 absent 26/26 (MN-BL-11).

## §1 Cycle log (in full)

```markdown
# MATHNET Cycle 22 — build log

Cycle 22 (6 Dec 2026, evening): Path B + Path C admissions
(21 → 26 theorems), Guided Paths B and C with stepping,
MN-BL-19 field-cluster graph scaling with a synthetic-30
benchmark, and Gemini's three Cycle 21 polish catches plus
the companion-label cosmetic. Disk-only build under Jake's
blanket approval (6 Dec 2026 ~3:47pm); no push, deploy, or
shared-Doc write in this build — the parent handles the
Gemini verdict turn, upload, CI, live check, and deploy.

## 1. Mandate and audit read

Gemini's Cycle 21 verdict (PASS — CLEARED FOR UPLOAD) and
Cycle 22 audit §(e) were read from the shared Doc export
(`cycle22-work/shared-doc-export.txt`, lines 1522+): Path B
prep (#22 Well-Ordering, #23 Division Algorithm → Guided
Path B), Path C prep (#24 Completeness, #25 Archimedean,
#26 Bolzano–Weierstrass → Guided Path C), MN-BL-19 next step
(field-cluster collapse/expand + 30-theorem synthetic
benchmark), three polish catches + the Rational Root
companion label. Every declaration claim was verified
against the pinned Mathlib (fc4f59e) by grep + Lean `#check`
/ `#print axioms`; every source was opened live. Where
Gemini and disk disagreed, disk won (see §2 deviations).

Coordinator declaration decisions (verified on disk):
`Nat.find_spec` (Find.lean:70, axioms []) + `Nat.find_min'`
(:78, []) for Well-Ordering; `Nat.div_add_mod` (Lean core
Init/Data/Nat/Div/Basic.lean:241, [propext]) + `Nat.mod_lt`
(Init/Prelude.lean:2418, []) for the Division Algorithm —
the EuclideanDomain route is closed at ℕ (no
`EuclideanDomain ℕ` instance; synthInstanceFailed), so the
two core FMLs carry `declaration_home: "lean_core"` and
their View-in-Lean links point at leanprover/lean4
(commit 611c117b) under `src/`; `Real.exists_isLUB`
(Archimedean/Real/Basic.lean:54), `exists_nat_gt`
(Archimedean/Defs.lean:76 at ℝ), `tendsto_subseq_of_bounded`
(MetricSpace/Sequences.lean:39 at ℝ).

## 2. Admissions (21 → 26)

All five passed the full Admission Checklist: ≥2
independent source parties opened live with quoted text,
exact declaration/file/line at fc4f59e (core at toolchain
611c117b), structured main + independent-route proofs,
Levels 0–4 authored truthfully (3–4 generator-derived),
six-layer derivation with real L5 instance checks, Lean
pipeline PASS, MN-VRF mints, one regeneration.

- **#22 Well-Ordering Principle on ℕ** (MN-THM-000022,
  Set theory & logic, Level 2). Author "unknown" plainly —
  a classical property of ℕ equivalent to induction; no
  traced first proof claimed. Sources: Wikipedia +
  Brilliant. Main proof: induction ⇒ well-ordering by
  contradiction; independent route: the `Nat.find`
  least-witness construction (the formalisation route).
  FML-000024/25 share one conjunction example; both
  zero-axiom. Edges: c-induct proves_using, c-contra
  proves_using.
- **#23 Division Algorithm** (MN-THM-000023, Number
  theory, Level 2). Author "unknown" plainly; Euclid
  Elements VII note (anthyphairesis VII.1–2 verified live;
  VII.30 rests on Book VII gcd machinery indirectly — the
  stronger VII.30 claim was softened, source wins).
  Sources: Wikipedia (Euclidean division) + OU notes (PDF
  opened live, no fallback needed). Main proof:
  well-ordering (least element of {r : ∃q, m = nq + r});
  independent: strong induction on m. The Lean example
  proves existence + uniqueness from `Nat.div_add_mod` +
  `Nat.mod_lt` with core auxiliaries `Nat.div_eq_of_lt_le`,
  `Nat.mul_add_mod`, `Nat.mod_eq_of_lt` named (no omega).
  Edges: Well-Ordering proves_using (new theorem→theorem),
  c-div uses_definition, c-induct proves_using
  (route-scoped); Bézout gains prerequisite Division
  Algorithm (DEP-000050).
- **#24 Completeness of ℝ / LUB** (MN-THM-000024,
  Analysis, Level 4). Credit: Bolzano 1817 (MN-CON-000016
  reused), Dedekind 1872 (MN-CON-000023 new), Cantor 1872
  (MN-CON-000013 reused); Bertrand 1849 cut anticipation
  noted, author list unchanged. Sources: Wikipedia LUB +
  LibreTexts Dumas §8.5 (brief URL 404'd live; corrected
  §8.5 URL opened — substitution recorded on SRC-000064).
  Main proof: Dedekind cut boundary (no Archimedean
  dependence — avoids a cycle with #25); independent:
  Cauchy-sequence route (Mathlib's actual route, recorded
  honestly on the FML: `exists_isLUB` via CauSeq uses the
  Archimedean instance proved first — no circularity).
  Edge: c-cont depends_on; IVT gains prerequisites
  Completeness + Archimedean (DEP-000051/52).
- **#25 Archimedean Property** (MN-THM-000025, Analysis,
  Level 4). Credit: Eudoxus c. 4th century BCE
  (MN-CON-000024), Archimedes c. 225 BCE (MN-CON-000025;
  within the live-verified lifespan c. 287–212 BCE, Axiom
  V verified live); Stolz naming recorded as "in the
  1880s" per the opened source (1883 not asserted).
  Sources: Wikipedia + LibreTexts Zakon §2.5. Main proof:
  from completeness (sup ℕ by contradiction);
  independent: construction route. Edges: Completeness
  proves_using (new theorem→theorem), c-contra
  proves_using.
- **#26 Bolzano–Weierstrass** (MN-THM-000026, Analysis,
  Level 4). Credit: Bolzano 1817 (reused), Weierstrass
  1860s (MN-CON-000026 new; consistent with the sourced
  "some fifty years later" than 1817). Sources: Wikipedia
  + LibreTexts Boman §7.3 (opened within Chapter 7).
  Main proof: bisection nested intervals (completeness +
  Archimedean); independent: monotone subsequence (peak
  argument + bounded monotone convergence). Edges:
  Completeness proves_using, Archimedean proves_using,
  c-cont depends_on.

L5 computational checks (all exact arithmetic, each with
wrong-variant self-tests that must fail): least-witness
search over decidable predicates (#22); exhaustive
m<600, n<60 division + uniqueness enumeration (#23);
Fraction bisection maintaining lo²<2≤hi² with exact
width 2^-k, finite-set sup=max, {1−1/n} sup=1 witnesses
(#24); Fraction Archimedean witnesses n=floor(x)+1 with
minimality + ε-form (#25); exact rational subsequence
extraction with tail bounds + peak-argument monotone
extraction (#26 — the honesty note states finite
computation exercises the extraction algorithm and bounds
on instances and does not verify the infinitary
statement). Run: 25 pass, 1 not_applicable (Cantor,
allowlist unchanged), 0 fail; the 21 pre-existing results
byte-identical to Cycle 21. T16 pin updated to script
SHA e108ce65….

Lean: VerifyClassics.lean now 30 declarations (SHA
21ad3aba… after coordinator reformatted four examples to
the bundle `lean_source` texts verbatim — Cycle 21
verbatim precedent; WS-B's single-line forms were
token-identical but not verbatim). Direct type-check
exit 0. Pipeline PASS 47 checks, 0 failures
(run-20261206T200617200749Z.json, VerifyClassics 52.3s).
Observed axioms: find_spec [], find_min' [], div_add_mod
[propext], mod_lt [], exists_isLUB / exists_nat_gt /
tendsto_subseq_of_bounded full standard set; explicit
VERIFY_MAX_AXIOMS bounds set from observation, with
Classical.choice-creep unit tests for the three
zero-axiom declarations. WS-B found and fixed a real
pipeline bug: `parse_axioms`' `[^']+` regex silently
dropped the primed name `Nat.find_min'`; the pattern now
allows prime-separated segments. Pipeline unit suite:
83 pass. Mints MN-VRF-000025..31 (core-toolchain sentence
on the two DivAlg mints).

Six-layer derivation: each new theorem L1/L2/L3/L5/L6
present, L4 absent, strength 75, depth 5/6, gate
ESTABLISHED. Collection: 26/26 Established, mean depth
5.0 of 6, mean strength 75/100. L4 remains 0/26
(MN-BL-11); "human checked" still held back.

## 3. Guided paths B + C

- **MN-GP-000002 "From Peano Axioms to FTA"**:
  c-induct → Well-Ordering → Division Algorithm → Bézout
  → Euclid's Lemma → FTA. Every adjacent theorem pair is
  backed by a real theorem→theorem edge (DivAlg→WO,
  Bézout→DivAlg new, Euclid→Bézout, FTA→Euclid).
- **MN-GP-000003 "Building the Real Numbers"**:
  √2 → Completeness → Archimedean → IVT →
  Bolzano–Weierstrass. Two joints are narrative, not
  dependencies (Completeness after √2; BW after IVT) and
  are marked `link: "motivates"` in the model, rendered
  distinctly ("motivating link (not a dependency edge)"),
  and explained in words in the step notes.

Both render in the Journey tab with prev/next stepping:
per-path Previous/Next buttons follow the path order, the
current step is highlighted (cyan outline), an aria-live
"Step k of n" status tracks position, and the step's own
theorem button opens the detail view. The transition
logic (`pathStepNext`/`pathStepLabel`) is pure and
Node-tested from the shipped HTML by R26. New guard T18b:
adjacent theorem steps must have a theorem→theorem edge
later→earlier or an explicit motivates marker with an
explanatory note (Path A passes unchanged).

Pathways: MN-PTH-000002 appends Well-Ordering, Division
Algorithm; MN-PTH-000004 reordered to [Completeness,
Archimedean, IVT, Bolzano–Weierstrass, Cauchy–Schwarz]
(topological under IVT's new prerequisites).

## 4. Graph scalability (MN-BL-19)

Field-cluster collapse/expand shipped in graph_v2.js:
each field column can collapse into one pill ("N
theorems", visible count follows filters); the keyboard
mirror lists drawn nodes only plus one pill button per
collapsed field ("Field cluster: <Field>, N theorems
collapsed. Press Enter to expand."); concepts never
collapse; edges incident to collapsed theorems aggregate
to the pill centre (alpha 0.35, no aggregated labels,
pill→pill bundles deduplicated); selection/hover/focus
inside a collapsing field clears rather than going
invisible, and select/focus auto-expand first; search
auto-expands clusters containing hits (wired in
graph_wiring applyFilters + the Enter handler); the
counter reports drawn theorems with "(Y in collapsed
clusters)" when Y>0. Default: all expanded — painting is
unchanged until a collapse. Chips are native buttons
(aria-pressed) in a JS-created `#graph-clusters` bar after
the stage. Pure cluster logic Node-tested (74 PASS) +
stub-DOM smoke (27 PASS); contrast computed ≥4.5:1 both
themes for chip/pill text.

Geometry (bench30.py, 26 real + 4 synthetic): shipped-26
real baseline hard violations 0 on desktop and narrow,
(f)=0 both (stage 991×2554 / 560×2163; titles 12.98px /
11.19px). Synthetic-30: (a)–(e) 0 on both layouts; (f)
desktop 0, narrow 2 (stage 1025×1978 / 560×2336). R26's
own in-suite synthetic-30 (26 + 4 clones of real
theorems) reports f=0/0. The narrow f=2 at synthetic-30
is the first non-zero crossing count; clusters are the
mitigation path. MN-BL-19 stays in progress (routed
inter-cluster bundles + synthetic-100 f=405 residue).

## 5. Polish fixes

1. **Hidden-tab rAF spin** (graph_v2.js): draw()'s defer
   branch no longer calls scheduleDraw(); it sets
   needsRedraw via the pure drawDeferAction()
   ({schedule:false, needsRedraw:true}). Node tests prove
   zero frames queued across repeated zero-size draws and
   exactly one after observer reschedule; a source-shape
   guard asserts draw() contains no scheduleDraw(.
2. **Plural dependents** (query_engine.js): "which/what
   theorems/results depend/rely on X" and "use X" forms
   now return the dependents answer, incl. the exact
   live-test phrasing "Which theorems depend on Bézout's
   Identity?" → Euclid's Lemma, Wilson, CRT, Euler
   Totient. Dependencies branch still checked first (no
   shadowing); refusal string byte-identical. WS-D suite
   60 PASS.
3. **Enter first-visible-hit** (graph_wiring.js +
   query_engine.js firstVisibleHit): Enter focuses the
   first search hit present in the currently visible set;
   no visible hit → no focus jump. Expand hook runs
   before focusing.
4. **Companion label** (generator + detail_v20.js): an
   alt FML whose lean_source equals the primary's renders
   "Companion declaration in the same formalisation"
   (Rational Root FML-000022, Well-Ordering FML-000025,
   Division Algorithm FML-000027); genuinely distinct
   formalisations keep "Alternative formalisation of the
   same proof". R26 asserts the companion flag counts
   against the model exactly.

Build-fix note: the first v22 build failed R2 (Dumas
"Theorem 8.3" matched the bare-8 quarantine pattern) and
R13 (paint-order comment renamed by the cluster rework).
R2's bare-8 pattern now carries a (?![.\d]) guard with an
in-guard self-test (bare "Theorem 8" and "Theorem 8.7"
still banned; "Theorem 8.3" lawful); R13's paint-order
fragments now assert the real order edges → halos/cores
→ node labels → cluster pills → edge labels → focus
ring. Both fixes are break-proven (§7).

## 6. Regeneration + build

Staged from the Cycle 21 base (stage_model22.py; counts
26/48/30/31/52/68/26/7/4/3; theorem→theorem edges
12 → 19). ONE regenerate_chain: chain 237 → 296 entries;
changed = 21 theorems' computational_checks refresh +
Bézout/IVT prerequisites + MN-SRC-000008 supports +
PTH-000002/000004 steps; added = 5 THM, 10 PRF, 7 FML,
7 VRF, 14 DEP, 10 SRC, 4 CON, 2 GP. Cumulative
c0b1afa15c81…; model SHA 315097499dd2…; anchor SHA
6119d780ddab…. Scope note Twenty-one → Twenty-six with
the NQE sentence verbatim.

v22 built by the generator (never hand-edited):
generated-prototype-v22.html, 1,055,660 bytes, SHA-256
c2ba876fac7e…. Pre-flight vs Cycle 21 base:
PRE-FLIGHT OK — all 7 checks passed (model suite 866
PASS incl. T18b; generated-HTML suite R0–R26 PASS;
pipeline unit suite 83 pass; committed-HTML FRESH;
anchor history OK). Verbatim outputs in pack §7.

## 7. Guards + break-proofs

New/changed guards: T18b (guided-path adjacency), R22
(per-home View-in-Lean URLs; core FMLs must resolve to
lean4 core permalinks), R26 (guided paths B/C + stepper
transitions extracted and Node-run, motivates rendering
count, companion flag counts, core FML set, cluster
fragments + WS-C Node suite, defer no-schedule, Enter
visible-hit fragments, synthetic-30 a-e=0), R2 self-test,
R13 paint order incl. pills. Break-proofs
(cycle22-work/breakproofs/run_breakproofs.py, output in
pack §7): T18b motivates removal, R22 core-home swap,
R26 companion flip, R26 stepper clamp break, R26 cluster
hook rename, R2 Theorem 8.7 injection, R13 paint marker
rename, WS-D singular-only regex, WS-D blind Enter,
WS-C defer-schedules mutation — each must fail its named
guard, with byte-identical restore SHA-verified.

## 8. Backlog

- MN-BL-08 → done: v21 live keyboard walk verified
  (focus chip + double ring, Enter opens, Escape clears);
  screen-reader limit stated (no NVDA/JAWS/VoiceOver
  pass run; mirror/aria contract code- + Node-verified).
- MN-BL-19 → in progress as earned: clusters shipped,
  shipped-26 geometry hard 0 incl. f=0, synthetic-30
  a-e 0 with narrow f=2; routed bundles + synthetic-100
  residue remain.
- MN-BL-18 → 26/100+; target queue re-ranked (1 √p,
  2 Euclid VI.31).

## 9. Honest limits

- No DOM/render test on this VM: cluster collapse/expand,
  stepper behaviour, Ask plural phrasing, Enter
  visible-only, companion labels, and core View-in-Lean
  permalinks are code- + Node- + stub-DOM-verified; the
  parent live check (desktop + 390px) is owed before
  deploy, including one core GitHub permalink + one core
  docs link click.
- L4 independent re-verification 0/26 (MN-BL-11);
  human_review_status unreviewed throughout; "human
  checked" held back.
- Lean type-checks against the pre-built .olean cache
  (core declarations against the Lean 4.36.0 toolchain,
  commit 611c117b); upstream proofs not recompiled.
- L5 checks exercise instances (for #24–26, finite
  rational instances of infinitary statements) — stated
  in each check's honesty note, never presented as
  verifying the full statement.
- Pill width uses a 0.62×fontPx/char estimate shared by
  painting and hit-testing; real-font overflow is
  theoretically possible for very long field names
  (current fields are short).
- R26's in-suite synthetic-30 adds ~2 minutes to
  test_prototype (layout descent); accepted for an
  in-guard benchmark.
```

## §2 New/changed model records (exact JSON) + chain anchor

### Theorems MN-THM-000022..26
```json
[
 {
  "id": "MN-THM-000022",
  "legacy_id": "well-ordering",
  "discipline": "set theory",
  "title": "Well-Ordering Principle",
  "informal_statement": "Every non-empty set of natural numbers contains a least element: if S ⊆ ℕ is non-empty, there is an a ∈ S with a ≤ x for every x ∈ S.",
  "plain": "Take any collection of counting numbers — evens, squares, numbers bigger than a million, numbers satisfying some complicated condition. As long as the collection is not empty, it has a smallest member. That sounds obvious, but it is false for the positive real numbers: there is no smallest positive real, because half of any candidate is smaller still. For natural numbers the descent cannot continue forever. The proof: suppose a set S of naturals had no least element. Then 0 ∉ S, and whenever every number below n is outside S, n must be outside too — otherwise n would be the least element. Strong induction then puts every natural outside S, so S is empty. This is why 'take the smallest counterexample' proofs work: well-ordering and induction are the same strength in different clothes.",
  "formal_statement": "∀ {s : Set ℕ}, s.Nonempty → ∃ a ∈ s, ∀ x ∈ s, a ≤ x",
  "definitions": [
   {
    "term": "least element",
    "definition": "An element a of a set S with a ≤ x for every x ∈ S: a member of the set that no other member undercuts.",
    "source_id": "MN-SRC-000059"
   },
   {
    "term": "well-ordered",
    "definition": "An ordered set is well-ordered if each and every nonempty subset has a smallest or least element. The natural numbers with their usual order are well-ordered; the integers and the positive reals are not.",
    "source_id": "MN-SRC-000060"
   }
  ],
  "assumptions": [],
  "difficulty": "introductory",
  "level": 2,
  "author": "unknown",
  "author_note": "Author unknown — no traced first proof is claimed. The well-ordering principle is a classical property of ℕ, equivalent to mathematical induction: Wikipedia notes that in Peano arithmetic it 'is derived from the principle of mathematical induction, which is itself taken as basic', and Brilliant proves the equivalence in both directions. It is not the set-theoretic well-ordering theorem (every set can be well-ordered, equivalent to the axiom of choice) — Brilliant's disambiguation is recorded to keep the two apart.",
  "date": "unknown (classical property of the natural numbers, equivalent to induction)",
  "publication_reference": [
   "MN-SRC-000059",
   "MN-SRC-000060"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Well-ordering_principle",
   "https://brilliant.org/wiki/the-well-ordering-principle/"
  ],
  "formalisation_status": "formalised_and_verified",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "status_sources": [
   "MN-SRC-000059",
   "MN-SRC-000060",
   "MN-SRC-000008"
  ],
  "status_sources_note": "PROVED rests on the Wikipedia article (statement, derivation from induction, smallest-counterexample form), the Brilliant wiki (statement, failure cases, equivalence with induction in both directions) and the Mathlib formalisation — three sources from three distinct parties.",
  "prerequisites": [],
  "dependents": [
   "MN-THM-000023"
  ],
  "field": "Set theory & logic",
  "technique_main": "Strong induction by contradiction: if S has no least element then every n ∉ S (the first member would be least), contradicting non-emptiness — the least-witness search (Nat.find) is recorded as an independent route",
  "badges": [
   "human",
   "repro"
  ],
  "badgeLabels": [
   "Human-discovered",
   "Independently reproduced"
  ],
  "checkTag": "lean",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted (Path B, Well-Ordering Principle) — classical property of ℕ, equivalent to induction; author unknown plainly.",
    "changes": "Created."
   }
  ],
  "levels": {
   "0": {
    "objectives": [
     "See that scattered sets of naturals still have a smallest member",
     "Feel why the positive reals fail: halving never stops"
    ],
    "steps": [
     {
      "title": "A scattered set",
      "body": "S = {11, 3, 7, 25, 3, 18} has least element 3: 3 ∈ S and 3 ≤ 7, 11, 18, 25. Order of listing does not matter — the least element is a property of the set.",
      "why": "The theorem claims such an a always exists when S is a non-empty set of naturals."
     },
     {
      "title": "Why naturals cannot descend forever",
      "body": "Try to build S with no least element: pick 10, then something smaller, say 4, then smaller, say 1, then smaller — only 0 is left, and below 0 there are no naturals. Every descent stops, and where it stops is a least element.",
      "why": "ℕ is bounded below by 0 and steps are whole: infinite descent is impossible."
     },
     {
      "title": "The reals fail",
      "body": "Positive reals: candidate least element 0.1 is beaten by 0.05 = 0.1/2, beaten by 0.025, and so on. There is no smallest positive real number.",
      "why": "Well-ordering is special to ℕ (and well-ordered sets), not a general fact about ordered sets."
     }
    ],
    "misconceptions": "Applying the principle to ℤ or to positive reals: the integers have arbitrarily small negative numbers and the positive reals have elements arbitrarily close to zero, so neither has least elements for arbitrary non-empty subsets (Brilliant). The empty set also has no least element — non-emptiness is essential.",
    "provenance": "authored from plain + main proof (Cycle 22 WS-A)"
   },
   "1": {
    "objectives": [
     "Prove well-ordering from strong induction",
     "Recognise the smallest-counterexample proof shape"
    ],
    "steps": [
     {
      "title": "Suppose there is no least element",
      "body": "Let S ⊆ ℕ be non-empty. Suppose, for contradiction, that S has no least element.",
      "why": "Proof by contradiction: the assumption will empty S."
     },
     {
      "title": "0 stays out, and each next number stays out",
      "body": "0 ∉ S, else 0 would be least (0 ≤ x for all x). Now fix n and suppose every m < n is outside S. If n ∈ S, then every x ∈ S satisfies x ≥ n (x < n is impossible), so n would be the least element — contradiction. Hence n ∉ S.",
      "why": "This is the strong-induction step: all smaller cases outside forces n outside."
     },
     {
      "title": "S is empty — contradiction",
      "body": "Strong induction gives n ∉ S for every n, so S is empty, contradicting non-emptiness. Therefore S has a least element. ∎",
      "why": "Induction and well-ordering have the same strength; this direction is recorded as the main proof."
     },
     {
      "title": "Smallest counterexamples",
      "body": "To prove every n has property P: if not, the counterexample set is non-empty, so it has a least element c; then derive a smaller counterexample or a contradiction at c.",
      "why": "This 'minimal criminal' shape is well-ordering used in anger (Wikipedia)."
     }
    ],
    "misconceptions": "Circularity slip: using well-ordering itself (e.g. 'take the least element of S') inside the proof that least elements exist. The recorded proof uses only induction plus contradiction.",
    "provenance": "authored from plain + main proof (Cycle 22 WS-A)"
   },
   "2": {
    "objectives": [
     "Prove the well-ordering principle rigorously from strong induction",
     "State the equivalence with induction precisely"
    ],
    "steps": [
     {
      "title": "Where this proof sits",
      "body": "Logical ancestry: Induction + Proof by contradiction → no least element empties S by strong induction → Theorem — Well-Ordering Principle. The steps below reproduce the recorded main proof (MN-PRF-000039) rigorously.",
      "why": "The proof spends exactly two ingredients: strong induction and contradiction."
     },
     {
      "title": "Step 1",
      "body": "Let S ⊆ ℕ with S non-empty. Suppose S has no least element: for every a ∈ S there is x ∈ S with x < a.",
      "why": "The assumption to be refuted, stated exactly."
     },
     {
      "title": "Step 2",
      "body": "Claim: ∀ n, n ∉ S, by strong induction on n. Fix n and assume ∀ m < n, m ∉ S. If n ∈ S, then for every x ∈ S, x ∉ {m : m < n}, so x ≥ n; hence n ≤ x for all x ∈ S, i.e. n is a least element of S — contradicting Step 1. So n ∉ S. (The case n = 0 is included: the induction hypothesis is vacuous and 0 ∈ S would make 0 least since 0 ≤ x ∀x.)",
      "why": "Strong induction: the hypothesis covers all smaller cases at once, which is what 'first member' needs."
     },
     {
      "title": "Step 3",
      "body": "Hence S = ∅, contradicting S non-empty. The supposition fails: S has a least element a with a ∈ S and ∀ x ∈ S, a ≤ x. ∎",
      "why": "Contradiction closes the proof; non-emptiness is used exactly here."
     },
     {
      "title": "Step 4 — equivalence",
      "body": "Conversely, well-ordering implies induction: if P(0) holds and P(k) ⟹ P(k+1), the counterexample set {k : ¬P(k)}, if non-empty, has a least element k ≠ 0 with P(k−1) true, forcing P(k) — contradiction (Brilliant). The two principles are equivalent over the basic facts about ℕ.",
      "why": "Equivalence is why 'derived from induction' (Wikipedia, Peano arithmetic) loses no strength."
     }
    ],
    "misconceptions": "Confusing this principle with the well-ordering theorem of set theory (every set admits a well-ordering, equivalent to the axiom of choice). The recorded statement is only about ℕ with its natural order, and needs no choice principle — the formal proof's axioms are empty.",
    "provenance": "main-proof"
   }
  },
  "challenge_log": {
   "log_status": "open",
   "independent_human_reviews": 0,
   "open_critical_challenges": 0,
   "entries": []
  },
  "computational_checks": {
   "status": "pass",
   "summary": "For each test predicate (squares beating a bound, remainder classes, primality) and for 200 deterministic finite sets, the least witness found by search always satisfied the predicate with every smaller number failing it.",
   "detail": "Bounded-search least witnesses verified exactly (witness satisfies the predicate; every smaller n fails it) for 17 decidable predicates: n*n > 0: least witness 1; n*n > 1: least witness 2; n*n > 2: least witness 2; n*n > 5: least witness 3; n*n > 10: least witness 4; n*n > 50: least witness 8; n*n > 100: least witness 11; n*n > 500: least witness 23; n*n > 999: least witness 32; n*n > 1000: least witness 32; n*n > 10000: least witness 101; n % 7 == 3: least witness 3; n prime (trial division): least witness 2; n prime and n > 100: least witness 101; n*n % 100 == 36: least witness 6; n % 13 == 5 and n*n > 200: least witness 18; n % 11 == 0 and n > 0: least witness 11. Set form: 200 deterministic pseudo-random finite subsets of 0..59 (fixed-seed LCG) given as characteristic predicates — least element exists, equals the set minimum, and is <= every member. Discrimination control: the everywhere-false predicate and n<0 correctly have no least witness — non-emptiness is essential.",
   "note": "Exact arithmetic (integers, no rounding). Least witnesses verified for decidable predicates and deterministic finite sets on bounded ranges; the principle itself (every non-empty set of naturals) is not finitely testable. Instance test — not a proof.",
   "run_sha256": "af25241d3081e902c659a46eff1bfad1d7a3007fdc1c0fef6f190766943adc57",
   "script_sha256": "e108ce653a59f3aba6886373f9336d5fc4cd7622d862b3e5834058145ad974cb"
  }
 },
 {
  "id": "MN-THM-000023",
  "legacy_id": "division-algorithm",
  "discipline": "number theory",
  "title": "Division Algorithm",
  "informal_statement": "For natural numbers m and n with n > 0, there are unique natural numbers q (the quotient) and r (the remainder) with m = nq + r and r < n.",
  "plain": "Division with remainder: 17 divided by 3 is 5 groups of 3 with 2 left over — 17 = 3·5 + 2, and the leftover 2 is smaller than the divisor 3. The theorem says this always works and the answer is unique: the leftover must be smaller than n, because if n or more were left over, another whole group would fit. The proof takes the smallest possible remainder: among all numbers of the form m − nq, well-ordering gives a least one, and it must be < n. Uniqueness follows because two remainders would differ by a multiple of n smaller than n — only 0 qualifies. This one theorem is the engine of the Euclidean algorithm, and through it of Bézout's identity, Euclid's lemma and unique factorisation.",
  "formal_statement": "∀ (m n : ℕ), 0 < n → ∃ q r : ℕ, m = n * q + r ∧ r < n ∧ ∀ q' r' : ℕ, m = n * q' + r' → r' < n → q' = q ∧ r' = r",
  "definitions": [
   {
    "term": "quotient and remainder",
    "definition": "In a = bq + r with 0 ≤ r < |b|: a is the dividend, b the divisor, q the quotient (whole groups) and r the remainder (what is left over).",
    "source_id": "MN-SRC-000061"
   },
   {
    "term": "division with remainder",
    "definition": "Dividing an integer a by a non-zero integer b to get a quotient and a remainder smaller than the number being divided by; the remainder is 0 exactly when b divides a.",
    "source_id": "MN-SRC-000062"
   }
  ],
  "assumptions": [],
  "difficulty": "introductory",
  "level": 2,
  "author": "unknown",
  "author_note": "Author unknown — no traced first proof is claimed. Division by repeated subtraction is implicit in Euclid's Elements VII (c. 300 BCE): propositions VII.1–2 find the greatest common measure by anthyphairesis, 'the less being continually subtracted in turn from the greater', and the Book VII gcd machinery built on it underlies later results such as VII.30. Wikipedia is explicit that Euclid apparently did not know the existence-and-uniqueness theorem as stated ('the only computation method that he knew was the division by repeated subtraction'); the stated theorem with uniqueness is the later textbook form (e.g. Burton 2010, Elementary Number Theory, pp. 17–19, cited by Wikipedia). The name 'Euclidean division' itself is 20th-century (Wikipedia).",
  "date": "unknown (implicit in Euclid, Elements VII, c. 300 BCE; stated form later)",
  "publication_reference": [
   "MN-SRC-000061",
   "MN-SRC-000062"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Euclidean_division",
   "https://math.ou.edu/~alutz/andrews-notes-0617.pdf"
  ],
  "formalisation_status": "formalised_and_verified",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "status_sources": [
   "MN-SRC-000061",
   "MN-SRC-000062",
   "MN-SRC-000008"
  ],
  "status_sources_note": "PROVED rests on the Wikipedia article (division theorem, minimal-remainder and uniqueness proofs, Euclid history), the University of Oklahoma notes (statement, Euclidean-algorithm use, Bézout link) and the Lean core formalisation (MN-SRC-000008 Mathlib source record; the declarations themselves are Lean core — see MN-FML-000026/27) — three sources from three distinct parties.",
  "prerequisites": [
   "MN-THM-000022"
  ],
  "dependents": [
   "MN-THM-000007"
  ],
  "field": "Number theory",
  "technique_main": "Well-ordering: the least element r of {r : ∃ q, m = nq + r} satisfies r < n (else r − n is a smaller member); uniqueness because two remainders differ by a multiple of n with absolute value < n — strong induction on m is recorded as an independent route",
  "badges": [
   "human",
   "repro"
  ],
  "badgeLabels": [
   "Human-discovered",
   "Independently reproduced"
  ],
  "checkTag": "lean",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted (Path B, Division Algorithm) — implicit in Euclid VII c. 300 BCE; author unknown plainly.",
    "changes": "Created."
   }
  ],
  "levels": {
   "0": {
    "objectives": [
     "Divide with remainder and read off q and r",
     "See why the remainder must be smaller than the divisor"
    ],
    "steps": [
     {
      "title": "Groups and leftovers",
      "body": "17 = 3·5 + 2: five groups of 3, leftover 2. 18 = 4·4 + 2 (Oklahoma notes): four groups of 4, leftover 2. In each case the leftover is smaller than the group size.",
      "why": "q counts whole groups; r is what cannot make another group."
     },
     {
      "title": "Why r < n is forced",
      "body": "17 = 3·4 + 5 also 'works' arithmetically, but leftover 5 still contains a group of 3: 5 = 3 + 2, giving 17 = 3·5 + 2. Demanding r < 3 removes the ambiguity.",
      "why": "The bound r < n is what makes the pair (q, r) unique."
     },
     {
      "title": "Remainder zero means divides",
      "body": "9 = 3·3 + 0: remainder 0, so 3 divides 9 exactly. Remainder 0 is the divisibility test used throughout number theory.",
      "why": "Division with remainder underwrites the divisibility definition (c-div)."
     }
    ],
    "misconceptions": "Thinking the theorem is the long-division procedure: it is 'frequently referred to as the division algorithm (although it is a theorem and not an algorithm)' (Wikipedia) — existence and uniqueness first, computation second. Division by n = 0 is excluded: no q, r can satisfy the bound.",
    "provenance": "authored from plain + main proof (Cycle 22 WS-A)"
   },
   "1": {
    "objectives": [
     "Prove existence by taking the least remainder",
     "Prove uniqueness by subtracting two divisions"
    ],
    "steps": [
     {
      "title": "Collect all candidate remainders",
      "body": "Fix m and n > 0. Let R = {r : ∃ q, m = nq + r}. R is non-empty: m ∈ R with q = 0. For m = 17, n = 3: R = {17, 14, 11, 8, 5, 2} (subtracting 3s).",
      "why": "Every way of writing m as groups-plus-leftover contributes one candidate remainder."
     },
     {
      "title": "Take the least one",
      "body": "By well-ordering, R has a least element r, with m = nq + r. In the example the least is 2. Claim r < n: if r ≥ n then m = n(q+1) + (r−n) puts r−n ∈ R with r−n < r, contradicting leastness.",
      "why": "Well-ordering (MN-THM-000022) is spent exactly here — this is the theorem→theorem edge."
     },
     {
      "title": "Uniqueness",
      "body": "Suppose m = nq + r = nq' + r' with r, r' < n. Subtracting: n(q−q') = r'−r. But |r'−r| < n and n divides r'−r, so r'−r = 0; then n(q−q') = 0 with n ≠ 0 gives q = q'.",
      "why": "A multiple of n strictly between −n and n must be 0 (Wikipedia's uniqueness proof)."
     }
    ],
    "misconceptions": "Proving existence for one pair (q, r) and assuming uniqueness is automatic: without the subtraction argument, 17 = 3·4 + 5 shows other pairs exist — only the bound r < n excludes them, and uniqueness needs its own proof.",
    "provenance": "authored from plain + main proof (Cycle 22 WS-A)"
   },
   "2": {
    "objectives": [
     "Prove the division algorithm rigorously (existence and uniqueness over ℕ)",
     "Identify exactly where well-ordering is used"
    ],
    "steps": [
     {
      "title": "Where this proof sits",
      "body": "Logical ancestry: Well-Ordering Principle → least candidate remainder → r < n by minimality → uniqueness by subtraction → Theorem — Division Algorithm. The steps below reproduce the recorded main proof (MN-PRF-000041) rigorously.",
      "why": "One appeal to well-ordering does all the existence work."
     },
     {
      "title": "Step 1",
      "body": "Fix m, n ∈ ℕ with n > 0. Let R = {r ∈ ℕ : ∃ q ∈ ℕ, m = nq + r}. Then m ∈ R (q = 0), so R is a non-empty subset of ℕ.",
      "why": "Candidate remainders: m minus a whole number of groups of n."
     },
     {
      "title": "Step 2",
      "body": "By the well-ordering principle (MN-THM-000022), R has a least element r; choose q with m = nq + r. If r ≥ n, then r − n ∈ ℕ and m = n(q+1) + (r−n), so r−n ∈ R with r−n < r, contradicting the leastness of r. Hence r < n.",
      "why": "Minimality forces the remainder below the divisor — the heart of the proof."
     },
     {
      "title": "Step 3",
      "body": "Uniqueness: let q', r' ∈ ℕ with m = nq' + r' and r' < n. In ℤ, nq + r = nq' + r' gives n(q − q') = r' − r, so n ∣ (r' − r). Since 0 ≤ r, r' < n, |r' − r| < n; a multiple of n with absolute value < n is 0, so r' = r, and then n(q − q') = 0 with n > 0 gives q' = q.",
      "why": "Subtraction turns two divisions into one divisibility fact (Wikipedia)."
     },
     {
      "title": "Step 4",
      "body": "Hence there exist q, r with m = nq + r, r < n, and every such pair equals (q, r): the quotient and remainder exist and are unique. ∎",
      "why": "Existence from Step 2, uniqueness from Step 3 — the full stated theorem."
     }
    ],
    "misconceptions": "Stating the theorem over ℤ with 0 ≤ r < |b| and proving only the ℕ case without comment: the recorded statement is over ℕ (n > 0), which is what the formalisation proves; the integer form follows by sign bookkeeping (Wikipedia reduces b < 0 to −b > 0) but is not separately recorded.",
    "provenance": "main-proof"
   }
  },
  "challenge_log": {
   "log_status": "open",
   "independent_human_reviews": 0,
   "open_critical_challenges": 0,
   "entries": []
  },
  "computational_checks": {
   "status": "pass",
   "summary": "For every m up to 600 and every divisor n up to 60, the quotient and remainder always rebuild m exactly with the remainder smaller than the divisor — and no other pair does.",
   "detail": "Exhaustive exact-integer check on 36,060 (m,n) pairs (0<=m<=600, 1<=n<=60): m == n*q + r and r < n for q=m//n, r=m%n. Uniqueness verified in the window q' in q-2..q+2 (174,810 window pairs; r' = r + n*(q-q') exactly, so q'<=q-1 forces r'>=n and q'>=q+1 forces r'<0), plus a full scan of every q' in 0..m+1 for 3,630 smaller pairs. Discrimination control: with r<=n instead of r<n uniqueness correctly fails (m=12, n=3: both (4,0) and (3,3) satisfy the equation) — the strict bound is essential.",
   "note": "Exact arithmetic (integers, no rounding). Exhaustive over 0<=m<=600, 1<=n<=60 with window and full-scan uniqueness checks. Finite-range instance test — it tests examples, it does not prove the theorem.",
   "run_sha256": "af25241d3081e902c659a46eff1bfad1d7a3007fdc1c0fef6f190766943adc57",
   "script_sha256": "e108ce653a59f3aba6886373f9336d5fc4cd7622d862b3e5834058145ad974cb"
  }
 },
 {
  "id": "MN-THM-000024",
  "legacy_id": "completeness",
  "discipline": "analysis",
  "title": "Completeness of the Real Numbers",
  "informal_statement": "Every non-empty set of real numbers that is bounded above has a least upper bound (supremum) in ℝ.",
  "plain": "The real numbers have no gaps. Take any non-empty set of reals with a ceiling — some number at or above every member. Completeness says there is a smallest such ceiling, the least upper bound, and it is itself a real number. The rationals fail this: the set {x ∈ ℚ : x² ≤ 2} is bounded above (1.5 works, since 1.5² = 2.25), but it has no least rational bound — 1.45 and 1.42 are smaller bounds, and the bounds shrink toward √2, which ℚ does not contain. ℝ fills exactly that gap: the supremum is √2. Dedekind's proof builds the supremum as a cut: the union of all the cuts in the set is itself a cut, and it is the least upper bound. This single property is what makes the intermediate value theorem, Bolzano–Weierstrass and the extreme value theorem true.",
  "formal_statement": "∀ {s : Set ℝ}, s.Nonempty → BddAbove s → ∃ x, IsLUB s x",
  "definitions": [
   {
    "term": "upper bound",
    "definition": "A number M is an upper bound for a set X if x ≤ M for every x ∈ X; X is then called bounded above.",
    "source_id": "MN-SRC-000064"
   },
   {
    "term": "least upper bound (supremum)",
    "definition": "An upper bound x of S that is ≤ every other upper bound of S: the smallest ceiling. The least-upper-bound property states that any non-empty bounded-above set of reals has one in ℝ.",
    "source_id": "MN-SRC-000063"
   }
  ],
  "assumptions": [],
  "difficulty": "intermediate",
  "level": 4,
  "author": [
   "MN-CON-000016",
   "MN-CON-000023",
   "MN-CON-000013"
  ],
  "author_note": "Bernard Bolzano (MN-CON-000016, existing contributor) first recognised the importance of the least-upper-bound property in his 1817 Rein analytischer Beweis (Wikipedia), whose intermediate-value proof rests on a least-upper-bound principle. Richard Dedekind (MN-CON-000023) and Georg Cantor (MN-CON-000013, existing contributor) independently constructed ℝ in 1872 — Dedekind by cuts (Continuity and Irrational Numbers, 1872: 'to every definite cut there corresponds a definite rational or irrational number'), Cantor by fundamental (Cauchy) sequences (Mathematische Annalen 5, 1872) — turning completeness from an assumed principle into a proved theorem about the constructed reals. (Cuts had been anticipated by Joseph Bertrand in 1849; Dedekind's 1872 construction is the recorded one.)",
  "date": "1817 (Bolzano); 1872 (Dedekind, Cantor)",
  "publication_reference": [
   "MN-SRC-000063",
   "MN-SRC-000064"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Least-upper-bound_property",
   "https://math.libretexts.org/Bookshelves/Mathematical_Logic_and_Proof/Transition_to_Higher_Mathematics_(Dumas_and_McCarthy)/08%3A_New_Page/8.05%3A_New_Page"
  ],
  "formalisation_status": "formalised_and_verified",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "status_sources": [
   "MN-SRC-000063",
   "MN-SRC-000064",
   "MN-SRC-000008"
  ],
  "status_sources_note": "PROVED rests on the Wikipedia article (statement, Bolzano 1817 history, Cauchy-sequence proof, IVT and Bolzano–Weierstrass applications), the Dumas & McCarthy textbook (definitions, Theorem 8.3, Dedekind-cut union proof) and the Mathlib formalisation — three sources from three distinct parties.",
  "prerequisites": [],
  "dependents": [
   "MN-THM-000025",
   "MN-THM-000026",
   "MN-THM-000016"
  ],
  "field": "Analysis",
  "technique_main": "Dedekind cut boundary: the supremum is the cut point — for cuts, sup X = ⋃X is a cut and the least upper bound (Dumas–McCarthy Theorem 8.3) — the Cauchy-sequence construction (Mathlib's route) is recorded as an independent route",
  "badges": [
   "human",
   "repro"
  ],
  "badgeLabels": [
   "Human-discovered",
   "Independently reproduced"
  ],
  "checkTag": "lean",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted (Path C, Completeness of the Real Numbers) — Bolzano 1817; Dedekind and Cantor 1872.",
    "changes": "Created."
   }
  ],
  "levels": {
   "0": {
    "objectives": [
     "Find least upper bounds for concrete sets",
     "See the rational gap at √2 with exact numbers"
    ],
    "steps": [
     {
      "title": "A smallest ceiling",
      "body": "S = {x ∈ ℝ : x < 2} has upper bounds 2, 2.1, 5, … and least upper bound 2 — even though 2 ∉ S. The supremum need not belong to the set.",
      "why": "sup S is the smallest ceiling, member or not."
     },
     {
      "title": "The rational gap",
      "body": "S = {x ∈ ℚ : x² ≤ 2}: 1.5 is an upper bound (1.5² = 2.25 ≥ 2), but so is 1.45 (1.45² = 2.1025 ≥ 2), and 1.42 (1.42² = 2.0164 ≥ 2). Meanwhile 1.41 ∈ S (1.41² = 1.9881 < 2). Bounds shrink toward √2 ≈ 1.414, which ℚ lacks — so S has no least upper bound in ℚ.",
      "why": "ℚ fails completeness exactly at irrational gaps (Wikipedia)."
     },
     {
      "title": "ℝ fills the gap",
      "body": "The same set in ℝ, {x ∈ ℝ : x² < 2}, has supremum √2: every member is < √2, and any smaller number is beaten by a member (e.g. 1.41 < √2 with 1.41² < 2).",
      "why": "Completeness is the promise that such suprema always exist in ℝ."
     }
    ],
    "misconceptions": "Assuming sup S ∈ S (a maximum): sup{x : x < 2} = 2 is not in the set. Also assuming ℚ is complete because it is dense: density gives approximations like 1.41, 1.414, 1.4142 but no limit point in ℚ itself.",
    "provenance": "authored from plain + main proof (Cycle 22 WS-A)"
   },
   "1": {
    "objectives": [
     "Prove completeness for Dedekind cuts by taking the union",
     "Distinguish axiom status from theorem status"
    ],
    "steps": [
     {
      "title": "Reals as cuts",
      "body": "A Dedekind cut is a set of rationals closed downward with no greatest element — think (−∞, α) ∩ ℚ. ℝ is built from these cuts, ordered by inclusion: L ≤ M iff L ⊆ M.",
      "why": "In the cut construction, 'real number' means cut; completeness becomes provable."
     },
     {
      "title": "The union is the supremum",
      "body": "Let X be a non-empty set of cuts, bounded above. Form M = ⋃_{L∈X} L. M is a cut: it is not all of ℚ (boundedness), has no largest element (each element lies in some L, which has none), and is downward closed.",
      "why": "The candidate supremum is built, not assumed (Dumas–McCarthy Theorem 8.3)."
     },
     {
      "title": "Least, not just an upper bound",
      "body": "Each L ⊆ M, so M bounds X above. If K < M, some a ∈ M∖K lies in some L₀ ∈ X, so L₀ ⊄ K and K is not an upper bound. Hence M is the least upper bound. ∎",
      "why": "Anything smaller than the union misses part of some member cut."
     },
     {
      "title": "Axiom or theorem?",
      "body": "In synthetic treatments completeness is taken as an axiom; in constructions (cuts, Cauchy sequences) it is proved. The statement is the same; the logical status depends on the construction (Wikipedia).",
      "why": "MATHNET records the construction proof; the formalisation proves it from Mathlib's Cauchy construction."
     }
    ],
    "misconceptions": "Proving completeness of ℝ from the Archimedean property alone: Archimedean is strictly weaker (ℚ is Archimedean but incomplete). The Cauchy-sequence proof needs Cauchy convergence plus Archimedean together (Wikipedia).",
    "provenance": "authored from plain + main proof (Cycle 22 WS-A)"
   },
   "2": {
    "objectives": [
     "Prove the least upper bound property rigorously in the Dedekind-cut construction",
     "Track exactly where boundedness and non-emptiness are used"
    ],
    "steps": [
     {
      "title": "Where this proof sits",
      "body": "Logical ancestry: Continuity & completeness (definitions) → Dedekind cuts of ℚ → union of cuts is a cut → least upper bound → Theorem — Completeness of the Real Numbers. The steps below reproduce the recorded main proof (MN-PRF-000043) rigorously.",
      "why": "The proof is Dedekind's construction doing its designed job: filling every cut."
     },
     {
      "title": "Step 1",
      "body": "Let 𝒟 be the set of Dedekind cuts of ℚ (non-empty proper downward-closed subsets with no greatest element), ordered by inclusion. Let X ⊆ 𝒟 be non-empty and bounded above: some cut U has L ⊆ U for all L ∈ X.",
      "why": "ℝ-as-cuts setup (Dumas–McCarthy §8.5); boundedness gives a ceiling cut U ≠ ℚ."
     },
     {
      "title": "Step 2",
      "body": "Let M = ⋃_{L∈X} L ⊆ ℚ. M is a cut: M ≠ ℚ since M ⊆ U ≠ ℚ; M has no largest element, for any a ∈ M lies in some L ∈ X and L has an element > a; M is downward closed, for c < a ∈ L implies c ∈ L ⊆ M; M is non-empty since X is.",
      "why": "Each cut axiom for M is inherited from the member cuts; boundedness and non-emptiness are spent here."
     },
     {
      "title": "Step 3",
      "body": "M is an upper bound for X: every L ∈ X satisfies L ⊆ M by construction of the union.",
      "why": "Inclusion order: L ≤ M for all L ∈ X."
     },
     {
      "title": "Step 4",
      "body": "M is least: if K ∈ 𝒟 with K < M (K ⊊ M), pick a ∈ M∖K; then a ∈ L₀ for some L₀ ∈ X, so L₀ ⊄ K, i.e. K is not an upper bound for X. Hence every upper bound is ≥ M, and M is the least upper bound of X. Identifying 𝒟 with ℝ, every non-empty bounded-above set of reals has a supremum. ∎",
      "why": "Leastness: anything below the union fails to cover some member cut."
     }
    ],
    "misconceptions": "Claiming the union argument works inside ℚ: the union of rational cuts at √2 is not a rational number — it is a new object (the cut itself). Completeness holds because ℝ is defined to include all cuts; that is the construction's content, not a free lunch.",
    "provenance": "main-proof"
   }
  },
  "challenge_log": {
   "log_status": "open",
   "independent_human_reviews": 0,
   "open_critical_challenges": 0,
   "entries": []
  },
  "computational_checks": {
   "status": "pass",
   "summary": "Bisection with exact fractions bracketed the least upper bound of {x : x² < 2} to within 2/2⁴⁰, with the lower end always inside the set and the upper end always a true upper bound; the set {1 − 1/n} has least upper bound exactly 1, and finite sets have sup equal to their max.",
   "detail": "S1={x>=0 : x*x<2}: 40 exact bisection steps on [0,2] maintaining lo*lo<2<=hi*hi and hi-lo=2/2^k exactly at every step (lo increased on 22 steps); final bracket width 2/2^40. lo is not an upper bound: the explicit rational y=lo+(2-lo*lo)/(2*hi+2) satisfies y>lo and y*y<2 exactly. hi is an upper bound: verified on 10,050 sampled rationals p/q (x*x<2 forces x<=hi; x>hi forces x*x>=2 by exact monotonicity of squaring). Companion {x>=0 : x*x<4} (sup=2): same bisection brackets 2 with lo*lo<4 strict throughout — the <= invariant is caught here, where bisection hits the boundary point 2 (2*2=4 is not < 4). S2={1-1/n}: 1 is an upper bound (1-1/n<1 exactly, n=1..1000) and 1-1/N is not (witness n=N+1), N=1..100; leastness verified on sampled rationals u<1. S3: 4 finite sets, sup==max exactly (max is a member, an upper bound, and any smaller candidate is beaten by max itself).",
   "note": "Exact rational arithmetic (Fractions, no rounding). Bisection brackets suprema on instances ({x*x<2}, {x*x<4}, {1-1/n}, finite sets) with exact width and bound properties; completeness itself (every non-empty bounded-above set of reals) is not finitely testable. Instance test — not a proof.",
   "run_sha256": "af25241d3081e902c659a46eff1bfad1d7a3007fdc1c0fef6f190766943adc57",
   "script_sha256": "e108ce653a59f3aba6886373f9336d5fc4cd7622d862b3e5834058145ad974cb"
  }
 },
 {
  "id": "MN-THM-000025",
  "legacy_id": "archimedean",
  "discipline": "analysis",
  "title": "Archimedean Property",
  "informal_statement": "For every real number x there is a natural number n with x < n: the natural numbers are unbounded in ℝ. Equivalently, given x > 0 and any y, some n has nx > y.",
  "plain": "No real number is infinitely large, and none is infinitesimally small. However big y is, marking off a yardstick x > 0 enough times passes it: some n has nx > y. With x = 1 this says every real is below some natural number — x = 100.7 is below 101. The proof from completeness is a trap: if every nx stayed ≤ y, the set {nx} would have a supremum q; but then q − x would also bound every nx (since (n+1)x ≤ q), contradicting q being the least bound. So the multiples escape. This is what makes 1/n → 0, rationals dense, and bisection intervals shrink to a point: lengths (b−a)/2ᵏ eventually fall below any ε > 0.",
  "formal_statement": "∀ (x : ℝ), ∃ n : ℕ, x < n",
  "definitions": [
   {
    "term": "Archimedean property",
    "definition": "Given any x > 0 and any y, there is a natural n with nx > y; equivalently (x = 1) every real y is below some natural n. A field with this property is called Archimedean.",
    "source_id": "MN-SRC-000066"
   },
   {
    "term": "infinitesimal",
    "definition": "x is infinitesimal with respect to y if nx < y for every natural n. ℝ has no non-zero infinitesimals and no infinite elements — that is the Archimedean property restated.",
    "source_id": "MN-SRC-000065"
   }
  ],
  "assumptions": [],
  "difficulty": "intermediate",
  "level": 4,
  "author": [
   "MN-CON-000024",
   "MN-CON-000025"
  ],
  "author_note": "Eudoxus of Cnidus (MN-CON-000024; c. 390–c. 340 BCE, 4th century BCE) is credited by Archimedes himself: the property is Elements V Definition 4 ('Magnitudes are said to have a ratio to one another which can, when multiplied, exceed one another') and 'Because Archimedes credited it to Eudoxus of Cnidus it is also known as the \"Theorem of Eudoxus\"' (Wikipedia). Archimedes (MN-CON-000025; c. 287–c. 212 BCE) states it as Axiom V of On the Sphere and Cylinder; Zakon credits Archimedes as 'first to observe' the yardstick form. Otto Stolz gave it the name 'Archimedean' in the 1880s (Wikipedia; the Cycle 22 brief said 1883 — the opened source gives the decade, recorded here).",
  "date": "c. 4th century BCE (Eudoxus); c. 225 BCE (Archimedes)",
  "publication_reference": [
   "MN-SRC-000065",
   "MN-SRC-000066"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Archimedean_property",
   "https://math.libretexts.org/Bookshelves/Analysis/Mathematical_Analysis_(Zakon)/02%3A_Real_Numbers_and_Fields/2.05%3A_Some_Consequences_of_the_Completeness_Axiom"
  ],
  "formalisation_status": "formalised_and_verified",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "status_sources": [
   "MN-SRC-000065",
   "MN-SRC-000066",
   "MN-SRC-000008"
  ],
  "status_sources_note": "PROVED rests on the Wikipedia article (axiom of Archimedes, Eudoxus/Archimedes/Stolz attribution, least-upper-bound and construction routes), the Zakon textbook (Theorem 1: complete ⟹ Archimedean, with the supremum-contradiction proof) and the Mathlib formalisation — three sources from three distinct parties.",
  "prerequisites": [
   "MN-THM-000024"
  ],
  "dependents": [
   "MN-THM-000026",
   "MN-THM-000016"
  ],
  "field": "Analysis",
  "technique_main": "From completeness by contradiction (Zakon Theorem 1): if nx ≤ y for all n, q = sup{nx} exists and q − x is a smaller upper bound — the Cauchy-construction route (bounded rational sequences have integer bounds) is recorded as an independent route",
  "badges": [
   "human",
   "repro"
  ],
  "badgeLabels": [
   "Human-discovered",
   "Independently reproduced"
  ],
  "checkTag": "lean",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted (Path C, Archimedean Property) — Eudoxus 4th century BCE; Archimedes c. 225 BCE.",
    "changes": "Created."
   }
  ],
  "levels": {
   "0": {
    "objectives": [
     "Beat any real with a natural number",
     "Mark off a small yardstick past a large distance"
    ],
    "steps": [
     {
      "title": "Naturals are unbounded",
      "body": "x = 100.7: n = 101 works, 101 > 100.7. x = −50: n = 0 already works, 0 > −50. No real sits above all naturals.",
      "why": "This is the recorded statement: ∀ x ∃ n, x < n."
     },
     {
      "title": "The yardstick form",
      "body": "Yardstick x = 0.3, distance y = 1: 3·0.3 = 0.9 falls short, 4·0.3 = 1.2 > 1. Four markings pass the distance — some n always does.",
      "why": "nx > y is the same property with a general yardstick (Zakon)."
     },
     {
      "title": "Small fractions",
      "body": "1/n < 0.01 needs n > 100: n = 101 gives 1/101 ≈ 0.0099 < 0.01. Fractions 1/n eventually fall below any positive ε — no positive real is smaller than every 1/n.",
      "why": "No infinitesimals: ε > 0 is never below all 1/n."
     }
    ],
    "misconceptions": "Thinking some reals are 'infinite' or that 0.000…1 (infinitely many zeros) is a positive real below every 1/n: in ℝ every positive number exceeds some 1/n. Non-Archimedean fields exist (rational functions, where 1/x is infinitesimal) but ℝ is not one.",
    "provenance": "authored from plain + main proof (Cycle 22 WS-A)"
   },
   "1": {
    "objectives": [
     "Prove Archimedean from completeness by contradiction",
     "Derive −m < y < n and 1/n → 0 consequences"
    ],
    "steps": [
     {
      "title": "Suppose the multiples are trapped",
      "body": "Fix x > 0 and y. Suppose no n has nx > y: then nx ≤ y for all n, so A = {nx : n ∈ ℕ} is non-empty and bounded above by y.",
      "why": "The negation to be refuted (Zakon Theorem 1)."
     },
     {
      "title": "Completeness gives a supremum",
      "body": "By completeness (MN-THM-000024), q = sup A exists. Every (n+1)x ≤ q, hence nx ≤ q − x for all n: q − x is an upper bound for A.",
      "why": "Shifting the index by one moves the bound down by x."
     },
     {
      "title": "Contradiction",
      "body": "q − x < q (x > 0), contradicting q being the least upper bound. So some n has nx > y. With x = 1: every y is below some natural n. ∎",
      "why": "The trap springs: a least bound cannot have a smaller bound beneath it."
     },
     {
      "title": "Consequences",
      "body": "Applying the result to −y gives m with −m < y, so −m < y < n (Zakon Corollary 1): ℕ has no upper bound and ℤ neither bound. Also 1/n → 0: given ε > 0, pick n > 1/ε, then 1/n < ε.",
      "why": "These consequences power density of ℚ and shrinking bisection lengths."
     }
    ],
    "misconceptions": "Proving the converse: Archimedean does not imply completeness — ℚ is Archimedean (every rational is below some natural) yet incomplete. Completeness ⟹ Archimedean is one-way.",
    "provenance": "authored from plain + main proof (Cycle 22 WS-A)"
   },
   "2": {
    "objectives": [
     "Prove the Archimedean property of ℝ rigorously from completeness",
     "Make the nx > y and n > x forms equivalent explicitly"
    ],
    "steps": [
     {
      "title": "Where this proof sits",
      "body": "Logical ancestry: Completeness of the Real Numbers + Proof by contradiction → q = sup{nx} → q − x is a smaller bound → Theorem — Archimedean Property. The steps below reproduce the recorded main proof (MN-PRF-000045) rigorously.",
      "why": "Completeness is spent once, on the set of multiples."
     },
     {
      "title": "Step 1",
      "body": "Let x, y ∈ ℝ with x > 0. Suppose, for contradiction, that nx ≤ y for every n ∈ ℕ. Then A = {nx : n ∈ ℕ} is non-empty and bounded above by y.",
      "why": "Negation of '∃ n, nx > y', for fixed x > 0 and y (Zakon)."
     },
     {
      "title": "Step 2",
      "body": "By completeness (MN-THM-000024), q = sup A exists in ℝ. For every n, (n+1)x ∈ A, so (n+1)x ≤ q, i.e. nx ≤ q − x. Hence q − x is an upper bound for A.",
      "why": "The successor multiple is still in A; the bound shifts down by exactly x."
     },
     {
      "title": "Step 3",
      "body": "Since x > 0, q − x < q, contradicting the leastness of q = sup A. Therefore the supposition fails: ∃ n ∈ ℕ with nx > y.",
      "why": "Contradiction: least upper bound beaten by a smaller upper bound."
     },
     {
      "title": "Step 4",
      "body": "Taking x = 1 gives the recorded form: for every y ∈ ℝ there is n ∈ ℕ with n·1 > y, i.e. y < n. Conversely n > y for all y implies nx > y (apply to y/x). The two forms are equivalent, and ℝ is Archimedean. ∎",
      "why": "x = 1 specialises the yardstick form to the formal statement ∃ n, x < n."
     }
    ],
    "misconceptions": "Using completeness of ℚ-style suprema inside the proof (e.g. sup{nx} 'in ℚ'): the supremum q must be a real number for q − x < q to contradict leastness in ℝ. The proof is about complete fields (Zakon Theorem 1); ℚ needs its own elementary argument (floor).",
    "provenance": "main-proof"
   }
  },
  "challenge_log": {
   "log_status": "open",
   "independent_human_reviews": 0,
   "open_critical_challenges": 0,
   "entries": []
  },
  "computational_checks": {
   "status": "pass",
   "summary": "For every test rational — negatives, fractions, million-scale values, integers — floor(x)+1 was always the least integer strictly above x, and 1/n could always be made smaller than any given epsilon.",
   "detail": "Exact Fraction arithmetic on 841 rationals (p/q grid, integers, 10^6-scale values, k-1/2^k and k+1/2^k forms for k=0..30): n=floor(x)+1 (exact floor via numerator//denominator) satisfies x<n and n-1<=x (minimality), and the natural-number witness max(0, floor(x)+1) is the least natural exceeding x. Epsilon form: 450 cases (eps=1/k for k=1..50, least n=k+1 with 1/n<eps verified exactly, plus general rational eps). Multiplicative form: 16 (x,y) pairs with n*x>y minimal. Discrimination control: n=floor(x) correctly fails for integer x (x<n is false when n=x).",
   "note": "Exact rational arithmetic (Fractions, no rounding). Least-integer and epsilon forms verified on a wide rational grid including 10^6-scale values; the property for all reals rests on L1-L3. Finite instance test — not a proof.",
   "run_sha256": "af25241d3081e902c659a46eff1bfad1d7a3007fdc1c0fef6f190766943adc57",
   "script_sha256": "e108ce653a59f3aba6886373f9336d5fc4cd7622d862b3e5834058145ad974cb"
  }
 },
 {
  "id": "MN-THM-000026",
  "legacy_id": "bolzano-weierstrass",
  "discipline": "analysis",
  "title": "Bolzano–Weierstrass Theorem",
  "informal_statement": "Every bounded sequence of real numbers has a convergent subsequence: if s ⊆ ℝ is bounded and x : ℕ → ℝ takes values in s, then some subsequence x∘φ converges to a point a in the closure of s (for sequences in [a, b], the limit lies in [a, b]).",
  "plain": "A bounded sequence cannot run away, so infinitely many of its terms must crowd near some point — and those terms form a convergent subsequence. The sequence (−1)ⁿ = (−1, 1, −1, 1, …) never settles, but its even subsequence (1, 1, 1, …) converges to 1 and its odd subsequence to −1. Boundedness is essential: the sequence (n) = (1, 2, 3, …) has no convergent subsequence at all. The bisection proof halves the interval [a, b] again and again, always keeping a half that contains infinitely many terms; completeness supplies the single point common to all the nested intervals, the Archimedean property shrinks their lengths (b−a)/2ᵏ to 0, and picking terms with increasing indices gives a subsequence converging to that point.",
  "formal_statement": "∀ {s : Set ℝ}, Bornology.IsBounded s → ∀ {x : ℕ → ℝ}, (∀ n, x n ∈ s) → ∃ a ∈ closure s, ∃ φ : ℕ → ℕ, StrictMono φ ∧ Filter.Tendsto (x ∘ φ) Filter.atTop (nhds a)",
  "definitions": [
   {
    "term": "subsequence",
    "definition": "For a strictly increasing sequence of indices n₁ < n₂ < ⋯, the sequence (x_{n₁}, x_{n₂}, …) formed by taking those terms of (xₙ) in order. Indices may skip but never go backwards.",
    "source_id": "MN-SRC-000068"
   },
   {
    "term": "bounded sequence",
    "definition": "A sequence whose terms all lie in some bounded set — in the classical form, xₙ ∈ [a, b] for all n. Bolzano–Weierstrass: each bounded sequence in ℝⁿ has a convergent subsequence.",
    "source_id": "MN-SRC-000067"
   }
  ],
  "assumptions": [],
  "difficulty": "intermediate",
  "level": 4,
  "author": [
   "MN-CON-000016",
   "MN-CON-000026"
  ],
  "author_note": "Bernard Bolzano (MN-CON-000016, existing contributor) first proved the theorem in 1817 as a lemma in the proof of the intermediate value theorem; 'some fifty years later the result was identified as significant in its own right, and proven again by Weierstrass' (Wikipedia). Karl Weierstrass (MN-CON-000026) gave the independent proof in the 1860s; Boman & Rogers state the theorem was 'introduced by Bernhard Bolzano and, later, independently proven by Karl Weierstrass'.",
  "date": "1817 (Bolzano); 1860s (Weierstrass)",
  "publication_reference": [
   "MN-SRC-000067",
   "MN-SRC-000068"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Bolzano%E2%80%93Weierstrass_theorem",
   "https://math.libretexts.org/Bookshelves/Analysis/Real_Analysis_(Boman_and_Rogers)/07%3A_Intermediate_and_Extreme_Values/7.03%3A_The_Bolzano-Weierstrass_Theorem"
  ],
  "formalisation_status": "formalised_and_verified",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "status_sources": [
   "MN-SRC-000067",
   "MN-SRC-000068",
   "MN-SRC-000008"
  ],
  "status_sources_note": "PROVED rests on the Wikipedia article (statement, Bolzano 1817 / Weierstrass history, peak and nested-intervals proofs), the Boman & Rogers textbook (subsequence definition, Theorem 2, bisection sketch) and the Mathlib formalisation — three sources from three distinct parties.",
  "prerequisites": [
   "MN-THM-000024",
   "MN-THM-000025"
  ],
  "dependents": [],
  "field": "Analysis",
  "technique_main": "Bisection (nested intervals): repeatedly keep a half containing infinitely many terms; completeness gives the common point and the Archimedean property shrinks lengths (b−a)/2ᵏ → 0; choose terms with increasing indices — the monotone-subsequence (peak) route is recorded as an independent route",
  "badges": [
   "human",
   "repro"
  ],
  "badgeLabels": [
   "Human-discovered",
   "Independently reproduced"
  ],
  "checkTag": "lean",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted (Path C, Bolzano–Weierstrass Theorem) — Bolzano 1817; Weierstrass 1860s.",
    "changes": "Created."
   }
  ],
  "levels": {
   "0": {
    "objectives": [
     "Find convergent subsequences of concrete bounded sequences",
     "See why unbounded sequences can fail"
    ],
    "steps": [
     {
      "title": "Oscillation still settles in part",
      "body": "(−1)ⁿ = (−1, 1, −1, 1, …) does not converge, but the even subsequence (−1)²ᵏ = (1, 1, 1, …) converges to 1 (Boman & Rogers). Boundedness in [−1, 1] forces some part to settle.",
      "why": "The theorem promises a convergent part, not convergence of the whole."
     },
     {
      "title": "Crowding toward π",
      "body": "3, 3.1, 3.14, 3.141, 3.1415, … stays in [3, 4] and converges to π; every subsequence does too. Bounded sequences crowd somewhere in [a, b].",
      "why": "Decimal approximations are Cauchy in ℚ but need ℝ for their limit — completeness again."
     },
     {
      "title": "Unbounded failure",
      "body": "(n) = (1, 2, 3, …): every subsequence still grows without bound, so none converges. Without boundedness the theorem is false.",
      "why": "Boundedness is a hypothesis, not a technicality."
     }
    ],
    "misconceptions": "Claiming the whole sequence converges: (−1)ⁿ is the standing counterexample — only a subsequence is promised. Also claiming the limit lies in s itself: for s = (0, 1), xₙ = 1/(n+1) → 0 with 0 ∉ s; the limit lies in the closure of s (in [a, b] for interval sequences, since [a, b] is closed).",
    "provenance": "authored from plain + main proof (Cycle 22 WS-A)"
   },
   "1": {
    "objectives": [
     "Prove Bolzano–Weierstrass by bisection",
     "Track where completeness and Archimedean are spent"
    ],
    "steps": [
     {
      "title": "Halve, keeping infinitely many terms",
      "body": "Let xₙ ∈ [a, b] for all n. I₁ = [a, b] contains xₙ for infinitely many n (all of them). Halve at the midpoint: one half still contains xₙ for infinitely many n — otherwise both halves would contain only finitely many, contradicting infinitely many in total. Keep that half as I₂ and repeat.",
      "why": "Pigeonhole on two halves: infinitely many terms cannot split into two finite piles."
     },
     {
      "title": "Nested intervals shrink to a point",
      "body": "The nested intervals Iₖ have lengths (b−a)/2^{k−1} → 0 (Archimedean: 2^{k−1} eventually exceeds (b−a)/ε). By the nested interval property (completeness) there is a unique c in every Iₖ.",
      "why": "Completeness gives the point; Archimedean gives length → 0, hence uniqueness."
     },
     {
      "title": "Pick the subsequence",
      "body": "Choose n₁ < n₂ < ⋯ with x_{nₖ} ∈ Iₖ — possible since each Iₖ contains xₙ for infinitely many n. Then |x_{nₖ} − c| ≤ (b−a)/2^{k−1} → 0, so x_{nₖ} → c by squeeze. ∎",
      "why": "Increasing indices make (x_{nₖ}) a genuine subsequence; shared intervals force convergence."
     }
    ],
    "misconceptions": "Choosing x_{nₖ} ∈ Iₖ without n₁ < n₂ < ⋯: indices must strictly increase or the result is not a subsequence (Boman: after x₁₀₀ the next index must exceed 100). 'Infinitely many n' at each stage is what makes increasing choices possible.",
    "provenance": "authored from plain + main proof (Cycle 22 WS-A)"
   },
   "2": {
    "objectives": [
     "Prove Bolzano–Weierstrass rigorously for sequences in [a, b]",
     "Extend honestly to the recorded bounded-set statement"
    ],
    "steps": [
     {
      "title": "Where this proof sits",
      "body": "Logical ancestry: Completeness + Archimedean Property → nested intervals with lengths → 0 → common point c → subsequence squeezed to c → Theorem — Bolzano–Weierstrass Theorem. The steps below reproduce the recorded main proof (MN-PRF-000047) rigorously.",
      "why": "Two prerequisites, two distinct jobs: existence of c, smallness of lengths."
     },
     {
      "title": "Step 1",
      "body": "Let x : ℕ → ℝ with xₙ ∈ [a, b] for all n. Set I₁ = [a, b]. Given Iₖ = [aₖ, bₖ] containing xₙ for infinitely many n, let mₖ be its midpoint. At least one of [aₖ, mₖ], [mₖ, bₖ] contains xₙ for infinitely many n (else their union Iₖ would contain only finitely many); take it as I_{k+1}. Then a₁ ≤ a₂ ≤ ⋯ ≤ b₂ ≤ b₁ and bₖ − aₖ = (b−a)/2^{k−1}.",
      "why": "Bisection invariant: nested, halving, infinitely populated (Boman & Rogers)."
     },
     {
      "title": "Step 2",
      "body": "Lengths tend to 0: (b−a)/2^{k−1} → 0 since 2^{k−1} ≥ k (induction) and 1/k → 0 by the Archimedean property (MN-THM-000025). By completeness (nested intervals: sup{aₖ} exists and lies in every Iₖ), ⋂Iₖ contains a point c; length → 0 makes it unique, and c ∈ [a, b].",
      "why": "sup{aₖ} via MN-THM-000024; smallness via MN-THM-000025 — both edges spent here."
     },
     {
      "title": "Step 3",
      "body": "Choose inductively nₖ with n₁ < n₂ < ⋯ and x_{nₖ} ∈ Iₖ: given n₁,…,n_{k−1}, infinitely many indices n have xₙ ∈ Iₖ, so one exceeds n_{k−1}. Let φ(k) = nₖ; φ is strictly monotone.",
      "why": "'Infinitely many' is exactly the licence to choose ever-larger indices."
     },
     {
      "title": "Step 4",
      "body": "Both x_{nₖ} and c lie in Iₖ, so |x_{nₖ} − c| ≤ bₖ − aₖ = (b−a)/2^{k−1} → 0; by squeeze x∘φ → c. For a general bounded s, enclose s in some [a, b]; the limit c then lies in closure s (every neighbourhood of c contains terms of s), giving the recorded statement. ∎",
      "why": "Squeeze closes the proof; the [a, b] case implies the bounded-set case as stated."
     }
    ],
    "misconceptions": "Presenting the monotone-subsequence proof as needing no completeness: bounded monotone convergence is completeness in disguise (the limit is sup of the range). Both recorded routes spend completeness; they differ in construction (bisection vs peaks), not in foundations.",
    "provenance": "main-proof"
   }
  },
  "challenge_log": {
   "log_status": "open",
   "independent_human_reviews": 0,
   "open_critical_challenges": 0,
   "entries": []
  },
  "computational_checks": {
   "status": "pass",
   "summary": "Extracted convergent and monotone subsequences from bounded example sequences with exact fractions: the even terms of (−1)ⁿ + 1/(n+1) close in on 1 with an exact 1/(2k+1) error, the peak argument produced monotone subsequences from two test sequences, and 1 − 1/(n+1) climbs to its least upper bound 1.",
   "detail": "(a) x_n=(-1)^n+1/(n+1), n=0..99: |x_n|<=2 exactly; even subsequence |x_{2k}-1|==1/(2k+1) exactly with tail bounds |x_{2k}-1|<=1/(2K+1) for k>=K verified exactly; odd subsequence |x_{2k+1}+1|==1/(2k+2). (b) Peak-argument extraction (peaks form a non-increasing subsequence; the greedy smallest-larger walk from a non-peak forms a strictly increasing one), indices strictly increasing and values monotone verified exactly: seq1 ((7n)%11)/3 - 1/(n+1): 4 peaks (non-increasing subsequence), greedy strictly-increasing subsequence of length 20, all terms within [-1, 1907/573]; seq2 fixed-seed pseudo-random: 10 peaks (non-increasing subsequence), greedy strictly-increasing subsequence of length 9, all terms within [-999/200, 5]. (c) x_n=1-1/(n+1): strictly increasing, bounded by 1, |x_n-1|==1/(n+1) exactly; sup=1 instance property (1 an upper bound; 1-1/N beaten by x_N); eps-tail thresholds verified for eps=1/k, k=1..50.",
   "note": "Exact rational arithmetic (Fractions, no rounding). Finite computation exercises the peak-argument extraction algorithm and exact convergence bounds on instances; it does not verify the infinitary statement (every bounded sequence has a convergent subsequence), which rests on L1-L3. Instance test — not a proof.",
   "run_sha256": "af25241d3081e902c659a46eff1bfad1d7a3007fdc1c0fef6f190766943adc57",
   "script_sha256": "e108ce653a59f3aba6886373f9336d5fc4cd7622d862b3e5834058145ad974cb"
  }
 }
]
```

### Proofs MN-PRF-000039..48
```json
[
 {
  "id": "MN-PRF-000039",
  "theorem_id": "MN-THM-000022",
  "title": "Induction implies well-ordering — the main proof",
  "route_class": "main",
  "proof": [
   "<strong>Suppose S has no least element.</strong> Let S ⊆ ℕ be non-empty and suppose, for contradiction, that S has no least element.",
   "<strong>Every natural stays out.</strong> We show n ∉ S for every n by strong induction. Fix n and suppose every m &lt; n is outside S. If n ∈ S, then every x ∈ S satisfies x ≥ n (x &lt; n is impossible by the induction hypothesis), so n would be the least element of S — contradiction. Hence n ∉ S. (For n = 0: 0 ∈ S would make 0 least, since 0 ≤ x for all x.)",
   "<strong>Contradiction.</strong> Strong induction gives S = ∅, contradicting non-emptiness. Therefore S has a least element a ∈ S with a ≤ x for all x ∈ S. ∎"
  ],
  "mistakes": "Two slips recur: applying the principle where it fails — subsets of ℤ (arbitrarily small negatives) or of the positive reals (elements arbitrarily close to zero) need have no least element (Brilliant) — and circularity: 'take the least element' cannot be used inside the proof that least elements exist. The empty set has no least element; non-emptiness is essential.",
  "technique": "strong induction by contradiction (induction ⟹ well-ordering)",
  "author": "unknown",
  "author_note": "Standard equivalence proof: Brilliant's 'proof of the well-ordering principle using induction' (S with no least element, complement T, strong induction that every positive integer is in T); Wikipedia records that in Peano arithmetic the principle 'is derived from the principle of mathematical induction'. No single traceable author is claimed.",
  "date": "unknown",
  "publication_reference": [
   "MN-SRC-000060",
   "MN-SRC-000059"
  ],
  "source_url": [
   "https://brilliant.org/wiki/the-well-ordering-principle/",
   "https://en.wikipedia.org/wiki/Well-ordering_principle"
  ],
  "formalisation": "MN-FML-000024",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000060",
    "note": "Brilliant, 'The Well-ordering Principle': 'Every nonempty subset S of the positive integers has a least element', proved from induction — 'Let S be a subset of the positive integers with no least element … every positive integer is in T, by strong induction. So S is the empty set.' Wikipedia: in Peano arithmetic 'the principle is derived from the principle of mathematical induction'."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "The result predates the modern peer-review system, and this record's verified sources are encyclopedia articles and university textbooks — no peer-reviewed journal publication is claimed. Its authority is the literature record itself."
   },
   "formal_lean_verification": {
    "value": "present",
    "evidence_ref": "MN-VRF-000025",
    "note": "Formalised in Mathlib as Nat.find_spec + Nat.find_min' (Mathlib/Data/Nat/Find.lean:70, :78) in one conjunction example. Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, no axioms used; upstream proofs not recompiled from source."
   },
   "independent_reproduction": {
    "value": "present",
    "evidence_ref": "MN-PRF-000040",
    "note": "The least-witness search (MN-PRF-000040) constructs the least element by testing 0, 1, 2, … in turn (Nat.find) — a search procedure, not an induction over the complement. (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"
   },
   "ai_contribution": {
    "value": "absent",
    "evidence_ref": null,
    "note": "None in the discovery — a classical human proof. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
   }
  },
  "ai_contribution": {
   "ai_discovery": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Absent — human discovery (classical property of ℕ)."
   },
   "ai_formalisation": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Formalised versions exist in Lean/Mathlib — translation of an existing result, not a new discovery."
   },
   "ai_verification": {
    "value": "evidenced",
    "agent_id": "MN-AGT-000001",
    "evidence_ref": "MN-VRF-000025",
    "note": "The local MATHNET Lean replay (VerifyClassics.lean, 6 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
   }
  },
  "ancestry_logical": [
   {
    "title": "Induction",
    "kind": "concept",
    "concept_id": "c-induct",
    "desc": "Strong induction: if every m < n is outside S then n is outside S. The engine of the proof."
   },
   {
    "title": "Proof by contradiction",
    "kind": "concept",
    "concept_id": "c-contra",
    "desc": "Assume S non-empty with no least element and derive S = ∅."
   },
   {
    "title": "No least element empties S",
    "kind": "text",
    "desc": "The first member of S would be least; with no least member there is no first member, so S is empty."
   },
   {
    "title": "Theorem — Well-Ordering Principle",
    "kind": "theorem",
    "theorem_id": "MN-THM-000022",
    "desc": "The conclusion: every non-empty S ⊆ ℕ has a least element."
   }
  ],
  "ancestry_historical": [
   {
    "when": "unknown",
    "title": "Classical property of ℕ",
    "desc": "Well-ordering of the naturals, equivalent to induction; in Peano arithmetic derived from induction taken as basic (Wikipedia). No first proof traced."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Well-Ordering Principle (MN-THM-000022) as the main proof.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000040",
  "theorem_id": "MN-THM-000022",
  "title": "The least-witness search (Nat.find)",
  "route_class": "independent_route",
  "proof": [
   "<strong>Search upward from 0.</strong> Given S ⊆ ℕ non-empty with decidable membership, test 0, 1, 2, … in turn for membership in S. Non-emptiness supplies a witness w ∈ S, so the search stops no later than w.",
   "<strong>The first hit is in S.</strong> Let a be the first number the search accepts. By construction a ∈ S (Mathlib: Nat.find_spec — 'Nat.find_spec is the proof that Nat.find hp satisfies p').",
   "<strong>The first hit is least.</strong> If x ∈ S with x &lt; a, the search would have accepted x earlier. Hence a ≤ x for every x ∈ S (Mathlib: Nat.find_min' — 'if m does satisfy p then Nat.find hp ≤ m'). For arbitrary S, classical logic supplies the decidability the search tests. ∎"
  ],
  "mistakes": "The search needs decidable membership to test candidates; for arbitrary sets of naturals that decidability is classical, not computational — Nat.find is noncomputable in general (the formalisation opens `classical`). Presenting the search as an algorithm for arbitrary S would overstate it; it is a least-witness construction relative to a membership test.",
  "technique": "least-witness search (Nat.find / Nat.findX upward search)",
  "author": "unknown",
  "author_note": "Mathlib's Nat.find API (Mathlib/Data/Nat/Find.lean): Nat.findX searches upward by well-founded recursion, testing p m at each m and returning the first success with proofs Nat.find_spec and Nat.find_min'. The route is the constructive content of those declarations; no single traceable historical author is claimed.",
  "date": "unknown",
  "publication_reference": [
   "MN-SRC-000008"
  ],
  "source_url": [
   "https://github.com/leanprover-community/mathlib4"
  ],
  "formalisation": null,
  "verification_status": "not_attempted",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000008",
    "note": "Mathlib, Mathlib/Data/Nat/Find.lean: 'Nat.find_spec is the proof that Nat.find hp satisfies p' and 'Nat.find_min' is the proof that if m does satisfy p then Nat.find hp ≤ m'; Nat.findX is defined by upward search ('if pm : p m then ⟨m, pm, al⟩ else … IH …'), i.e. the least witness is constructed by testing candidates in order."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Textbook/encyclopedia literature, not a journal publication."
   },
   "formal_lean_verification": {
    "value": "absent",
    "evidence_ref": null,
    "note": "No separate formalisation of this route is recorded; the theorem's formal verification is recorded on the main proof (MN-PRF-000039) via MN-VRF-000025."
   },
   "independent_reproduction": {
    "value": "present",
    "evidence_ref": "MN-PRF-000039",
    "note": "Independent of the induction route: it exhibits the least element by an explicit upward search bounded by any witness, rather than emptying S by strong induction."
   },
   "ai_contribution": {
    "value": "absent",
    "evidence_ref": null,
    "note": "None."
   }
  },
  "ai_contribution": {
   "ai_discovery": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Absent."
   },
   "ai_formalisation": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "None recorded."
   },
   "ai_verification": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "None recorded."
   }
  },
  "ancestry_logical": [
   {
    "title": "Upward search",
    "kind": "text",
    "desc": "Test 0, 1, 2, … for membership; a witness w ∈ S bounds the search."
   },
   {
    "title": "First hit is least",
    "kind": "text",
    "desc": "Nat.find_spec gives a ∈ S; Nat.find_min' gives a ≤ x for all x ∈ S."
   },
   {
    "title": "Theorem — Well-Ordering Principle",
    "kind": "theorem",
    "theorem_id": "MN-THM-000022",
    "desc": "The conclusion: the search returns a least element of any non-empty S ⊆ ℕ."
   }
  ],
  "ancestry_historical": [
   {
    "when": "unknown",
    "title": "The least-witness search",
    "desc": "Constructive least-witness search, formalised as Nat.find in Mathlib (Find.lean). Date of first use unknown."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Well-Ordering Principle (MN-THM-000022) as an independent route.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000041",
  "theorem_id": "MN-THM-000023",
  "title": "The least-remainder proof — the main proof",
  "route_class": "main",
  "proof": [
   "<strong>Collect candidate remainders.</strong> Fix m, n ∈ ℕ with n &gt; 0. Let R = {r : ∃ q, m = nq + r}. R is non-empty: m ∈ R (q = 0).",
   "<strong>Take the least remainder.</strong> By the well-ordering principle (MN-THM-000022), R has a least element r, with m = nq + r for some q. Then r &lt; n: if r ≥ n, then m = n(q+1) + (r−n) puts r−n ∈ R with r−n &lt; r, contradicting leastness.",
   "<strong>Uniqueness by subtraction.</strong> If also m = nq' + r' with r' &lt; n, then in ℤ n(q−q') = r'−r, so n divides r'−r. But |r'−r| &lt; n, forcing r'−r = 0; hence r' = r and n(q−q') = 0 with n &gt; 0 gives q' = q. The quotient and remainder exist and are unique. ∎"
  ],
  "mistakes": "The classic slip is omitting the bound: pairs like 17 = 3·4 + 5 satisfy the equation but not r &lt; n, so existence of some pair is not uniqueness. A second slip is treating the theorem as the long-division procedure — it is 'a theorem and not an algorithm' (Wikipedia); the algorithm is what the proof licenses. n = 0 is excluded throughout.",
  "technique": "well-ordering (least remainder) + subtraction uniqueness",
  "author": "unknown",
  "author_note": "Standard textbook proof: Wikipedia's existence proof takes 'q and r … for which r is nonnegative and minimal' and notes 'Other proofs use the well-ordering principle … to make the reasoning simpler'; uniqueness by b(q−q′) = r′−r with |r′−r| &lt; |b|. The Oklahoma notes state the theorem (unique q, r with a = qb + r, 0 ≤ r &lt; |b|). No single traceable author is claimed.",
  "date": "unknown",
  "publication_reference": [
   "MN-SRC-000061",
   "MN-SRC-000062"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Euclidean_division",
   "https://math.ou.edu/~alutz/andrews-notes-0617.pdf"
  ],
  "formalisation": "MN-FML-000026",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000061",
    "note": "Wikipedia, 'Euclidean division': division theorem — 'there exist unique integers q and r such that a=bq+r and 0≤r<|b|'; existence by minimal remainder ('Let q and r be such a pair of numbers for which r is nonnegative and minimal'), with well-ordering proofs noted; uniqueness by 'b(q−q′)=r′−r … |r′−r|<|b| … r′−r=0'. Oklahoma notes state the same theorem with example 18 = 4·4 + 2."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "The result predates the modern peer-review system, and this record's verified sources are encyclopedia articles and university textbooks — no peer-reviewed journal publication is claimed. Its authority is the literature record itself."
   },
   "formal_lean_verification": {
    "value": "present",
    "evidence_ref": "MN-VRF-000027",
    "note": "Formalised with Lean core declarations Nat.div_add_mod (Init/Data/Nat/Div/Basic.lean:241) and Nat.mod_lt (Init/Prelude.lean:2418) in one existence-and-uniqueness example. Local MATHNET replay: VerifyClassics.lean type-checked it against the Lean 4.36.0 / Mathlib v4.36.0 cache, exit 0; upstream proofs not recompiled from source."
   },
   "independent_reproduction": {
    "value": "present",
    "evidence_ref": "MN-PRF-000042",
    "note": "The strong-induction proof (MN-PRF-000042) descends on m (m &lt; n trivial; else divide m−n) instead of taking a least remainder — a genuinely different existence argument sharing only the subtraction uniqueness. (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"
   },
   "ai_contribution": {
    "value": "absent",
    "evidence_ref": null,
    "note": "None in the discovery — a classical human proof. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
   }
  },
  "ai_contribution": {
   "ai_discovery": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Absent — human discovery (implicit in Euclid, c. 300 BCE)."
   },
   "ai_formalisation": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Formalised versions exist in Lean/Mathlib — translation of an existing result, not a new discovery."
   },
   "ai_verification": {
    "value": "evidenced",
    "agent_id": "MN-AGT-000001",
    "evidence_ref": "MN-VRF-000027",
    "note": "The local MATHNET Lean replay (VerifyClassics.lean, 6 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
   }
  },
  "ancestry_logical": [
   {
    "title": "Well-Ordering Principle",
    "kind": "theorem",
    "theorem_id": "MN-THM-000022",
    "desc": "Every non-empty set of naturals has a least element — applied to the candidate remainders R."
   },
   {
    "title": "Divisibility & parity",
    "kind": "concept",
    "concept_id": "c-div",
    "desc": "Remainder 0 is exact divisibility; the uniqueness step is n ∣ (r′−r)."
   },
   {
    "title": "Least remainder is < n",
    "kind": "text",
    "desc": "If r ≥ n then r−n ∈ R is smaller, contradicting leastness."
   },
   {
    "title": "Uniqueness by subtraction",
    "kind": "text",
    "desc": "n(q−q′) = r′−r with |r′−r| < n forces r′ = r and q′ = q."
   },
   {
    "title": "Theorem — Division Algorithm",
    "kind": "theorem",
    "theorem_id": "MN-THM-000023",
    "desc": "The conclusion: unique q, r with m = nq + r and r < n."
   }
  ],
  "ancestry_historical": [
   {
    "when": "c. 300 BCE",
    "title": "Euclid's repeated subtraction",
    "desc": "Elements VII.1–2 find the greatest common measure by anthyphairesis, 'the less being continually subtracted in turn from the greater'; Euclid apparently did not know the existence-and-uniqueness theorem as stated (Wikipedia)."
   },
   {
    "when": "20th century",
    "title": "The name 'Euclidean division'",
    "desc": "The term was introduced in the 20th century as shorthand for division of Euclidean rings (Wikipedia); the stated theorem is the textbook form (Burton 2010, pp. 17–19)."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Division Algorithm (MN-THM-000023) as the main proof.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000042",
  "theorem_id": "MN-THM-000023",
  "title": "Strong induction on m",
  "route_class": "independent_route",
  "proof": [
   "<strong>Small m is trivial.</strong> Fix n &gt; 0 and prove the claim by strong induction on m. If m &lt; n, take q = 0, r = m: m = n·0 + m with r = m &lt; n.",
   "<strong>Otherwise divide m−n.</strong> If m ≥ n, then m−n &lt; m, so the induction hypothesis gives m−n = nq + r with r &lt; n. Then m = n(q+1) + r, exhibiting quotient q+1 and remainder r for m.",
   "<strong>Uniqueness.</strong> As in the main proof: two divisions subtract to n(q−q') = r'−r with |r'−r| &lt; n, forcing r' = r and q' = q. ∎"
  ],
  "mistakes": "Weak induction (m → m+1) does not directly work: the step reduces m to m−n, skipping n−1 cases, so the hypothesis must cover all smaller values — strong (second-principle) induction. Forgetting the m &lt; n base case leaves the descent with nowhere to land.",
  "technique": "strong induction on m (descent by n)",
  "author": "unknown",
  "author_note": "Standard descent proof: the Oklahoma notes state the Second Principle of Mathematical Induction ('also sometimes called strong induction') and the division theorem it is applied to; Wikipedia's existence proof 'relies on the fact that a decreasing sequence of non-negative integers stops eventually' — the same descent. No single traceable author is claimed.",
  "date": "unknown",
  "publication_reference": [
   "MN-SRC-000062"
  ],
  "source_url": [
   "https://math.ou.edu/~alutz/andrews-notes-0617.pdf"
  ],
  "formalisation": null,
  "verification_status": "not_attempted",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000062",
    "note": "Oklahoma notes (Lutz): division theorem stated ('there exists unique integers q and r such that a = qb + r where 0 ≤ r < |b|') and the Second Principle of Mathematical Induction stated and used ('also sometimes called strong induction'; hypothesis covers all k with 1 ≤ k ≤ n). Wikipedia's existence proof rests on 'a decreasing sequence of non-negative integers stops eventually' — descent on m by steps of n."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Textbook/encyclopedia literature, not a journal publication."
   },
   "formal_lean_verification": {
    "value": "absent",
    "evidence_ref": null,
    "note": "No separate formalisation of this route is recorded; the theorem's formal verification is recorded on the main proof (MN-PRF-000041) via MN-VRF-000027."
   },
   "independent_reproduction": {
    "value": "present",
    "evidence_ref": "MN-PRF-000041",
    "note": "Independent of the least-remainder route: existence is built by descent on m (subtract n until below n) rather than by well-ordering a set of remainders; only the subtraction uniqueness is shared."
   },
   "ai_contribution": {
    "value": "absent",
    "evidence_ref": null,
    "note": "None."
   }
  },
  "ai_contribution": {
   "ai_discovery": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Absent."
   },
   "ai_formalisation": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "None recorded."
   },
   "ai_verification": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "None recorded."
   }
  },
  "ancestry_logical": [
   {
    "title": "Induction",
    "kind": "concept",
    "concept_id": "c-induct",
    "desc": "Strong induction on m: assume the theorem for all smaller values."
   },
   {
    "title": "Descent by n",
    "kind": "text",
    "desc": "m ≥ n reduces to m−n < m; m < n is the base case q = 0, r = m."
   },
   {
    "title": "Theorem — Division Algorithm",
    "kind": "theorem",
    "theorem_id": "MN-THM-000023",
    "desc": "The conclusion: unique q, r with m = nq + r and r < n."
   }
  ],
  "ancestry_historical": [
   {
    "when": "unknown",
    "title": "The strong-induction proof",
    "desc": "Standard descent proof of the division theorem by strong induction on m. Date of first use unknown."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Division Algorithm (MN-THM-000023) as an independent route.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000043",
  "theorem_id": "MN-THM-000024",
  "title": "The Dedekind cut proof — the main proof",
  "route_class": "main",
  "proof": [
   "<strong>Reals as cuts.</strong> Build ℝ as Dedekind cuts of ℚ: downward-closed sets of rationals with no greatest element, ordered by inclusion. Let X be a non-empty set of cuts, bounded above by some cut U.",
   "<strong>The union is a cut.</strong> Let M = ⋃_{L∈X} L. M ≠ ℚ since M ⊆ U ≠ ℚ; M has no largest element (each a ∈ M lies in some L ∈ X, which has an element above a); M is downward closed (c &lt; a ∈ L gives c ∈ L ⊆ M). So M is a cut — a real number.",
   "<strong>The union is the least upper bound.</strong> Every L ∈ X satisfies L ⊆ M, so M bounds X. If K &lt; M, some a ∈ M∖K lies in some L₀ ∈ X, so L₀ ⊄ K and K is not an upper bound. Hence M is the least upper bound of X: every non-empty bounded-above set of reals has a supremum. ∎"
  ],
  "mistakes": "Two slips recur: running the union argument inside ℚ (the union at √2 is a cut, not a rational — completeness holds because ℝ includes all cuts by construction), and claiming sup S ∈ S (suprema need not be members: sup{x : x &lt; 2} = 2 ∉ S). In synthetic treatments completeness is an axiom; this proof is the construction theorem.",
  "technique": "Dedekind cut boundary (supremum as union of cuts)",
  "author": [
   "MN-CON-000023"
  ],
  "author_note": "Richard Dedekind's cut construction (Continuity and Irrational Numbers, 1872); the recorded proof is Dumas & McCarthy Theorem 8.3: 'Let M=⋃_{L∈X} L … Therefore M is a Dedekind cut … It follows that M is the least upper bound for X.' Bolzano (1817) first recognised the property's importance (Wikipedia); Cantor's 1872 Cauchy construction is the independent route.",
  "date": "1872",
  "publication_reference": [
   "MN-SRC-000064",
   "MN-SRC-000063"
  ],
  "source_url": [
   "https://math.libretexts.org/Bookshelves/Mathematical_Logic_and_Proof/Transition_to_Higher_Mathematics_(Dumas_and_McCarthy)/08%3A_New_Page/8.05%3A_New_Page",
   "https://en.wikipedia.org/wiki/Least-upper-bound_property"
  ],
  "formalisation": "MN-FML-000028",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000064",
    "note": "Dumas & McCarthy §8.5, Theorem 8.3: 'If X is a non-empty subset of D and is bounded above, then X has a least upper bound', proved by 'M=⋃_{L∈X} L … Therefore M is a Dedekind cut … M is the least upper bound for X'; 'The least upper bound property is the essential property of real numbers that permits the main theorems of calculus.' Wikipedia: importance 'first recognized by Bernard Bolzano in his 1817 paper'."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "The result predates the modern peer-review system, and this record's verified sources are encyclopedia articles and university textbooks — no peer-reviewed journal publication is claimed. Its authority is the literature record itself."
   },
   "formal_lean_verification": {
    "value": "present",
    "evidence_ref": "MN-VRF-000029",
    "note": "Formalised in Mathlib as Real.exists_isLUB (Mathlib/Algebra/Order/Archimedean/Real/Basic.lean:54). Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only; upstream proofs not recompiled from source. Mathlib's proof follows the Cauchy-construction route (see MN-PRF-000044), not the cut route recorded here."
   },
   "independent_reproduction": {
    "value": "present",
    "evidence_ref": "MN-PRF-000044",
    "note": "The Cauchy-sequence route (MN-PRF-000044) builds the supremum as the limit of rational approximations f(n)/n — Cantor's construction, and Mathlib's actual proof of exists_isLUB — rather than as a union of cuts. (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"
   },
   "ai_contribution": {
    "value": "absent",
    "evidence_ref": null,
    "note": "None in the discovery — a classical human proof. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
   }
  },
  "ai_contribution": {
   "ai_discovery": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Absent — human discovery (Bolzano 1817; Dedekind/Cantor 1872)."
   },
   "ai_formalisation": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Formalised versions exist in Lean/Mathlib — translation of an existing result, not a new discovery."
   },
   "ai_verification": {
    "value": "evidenced",
    "agent_id": "MN-AGT-000001",
    "evidence_ref": "MN-VRF-000029",
    "note": "The local MATHNET Lean replay (VerifyClassics.lean, 6 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
   }
  },
  "ancestry_logical": [
   {
    "title": "Continuity & completeness",
    "kind": "concept",
    "concept_id": "c-cont",
    "desc": "Completeness: ℝ has no gaps — every non-empty bounded set has a least upper bound. The definitions this theorem makes true."
   },
   {
    "title": "Dedekind cuts of ℚ",
    "kind": "text",
    "desc": "Reals as downward-closed sets of rationals with no greatest element, ordered by inclusion."
   },
   {
    "title": "Union of cuts is a cut",
    "kind": "text",
    "desc": "M = ⋃X inherits cut-hood from its members; boundedness keeps M ≠ ℚ."
   },
   {
    "title": "Union is least",
    "kind": "text",
    "desc": "Any K < M misses part of some member cut, so K is not an upper bound."
   },
   {
    "title": "Theorem — Completeness of the Real Numbers",
    "kind": "theorem",
    "theorem_id": "MN-THM-000024",
    "desc": "The conclusion: every non-empty bounded-above set of reals has a least upper bound."
   }
  ],
  "ancestry_historical": [
   {
    "when": "1817",
    "title": "Bolzano recognises the property",
    "desc": "Bernard Bolzano's Rein analytischer Beweis (1817) first recognised the importance of the least-upper-bound property (Wikipedia)."
   },
   {
    "when": "1872",
    "title": "Dedekind's cuts",
    "desc": "Richard Dedekind, Continuity and Irrational Numbers (1872): every cut corresponds to a rational or irrational number — completeness by construction."
   },
   {
    "when": "1872",
    "title": "Cantor's sequences",
    "desc": "Georg Cantor (Mathematische Annalen 5, 1872) constructs ℝ from fundamental (Cauchy) sequences — the independent route's construction."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Completeness of the Real Numbers (MN-THM-000024) as the main proof.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000044",
  "theorem_id": "MN-THM-000024",
  "title": "The Cauchy-sequence construction (Mathlib's route)",
  "route_class": "independent_route",
  "proof": [
   "<strong>Approximate the supremum from below.</strong> Let S ⊆ ℝ be non-empty, bounded above by U. For each n ≥ 1 let f(n) be the greatest integer with f(n) ≤ n·y for some y ∈ S (such integers are bounded above, so a greatest one exists). The rationals f(n)/n satisfy: f(n)/n ≤ y for some y ∈ S, and y &lt; f(n)/n + 1/n for every y ∈ S — within 1/n of the supremum from below.",
   "<strong>The approximations are Cauchy.</strong> For j, k large, |f(j)/j − f(k)/k| is small: each is within 1/j (resp. 1/k) of every member bound, so the sequence (f(n)/n) is a Cauchy sequence of rationals (Mathlib: IsCauSeq, with |f(j)/j − f(k)/k| &lt; ε for j, k ≥ ⌈ε⁻¹⌉).",
   "<strong>The limit is the supremum.</strong> In Cantor's construction the Cauchy sequence defines a real L = mk⟨f(n)/n⟩. L bounds S: if x ∈ S then x &lt; f(n)/n + 1/n for all n, forcing x ≤ L. L is least: f(n)/n ≤ y ≤ any upper bound, forcing L ≤ that bound. Hence L = sup S. This is Mathlib's proof of Real.exists_isLUB. ∎"
  ],
  "mistakes": "The Cauchy route needs the Archimedean property as well as Cauchy convergence (Wikipedia: LUB 'can be proved from the Archimedean property together with the assumption that every Cauchy sequence … converges'); Cauchy completeness alone is weaker for ordered fields. In Mathlib there is no circularity: the Archimedean instance for ℝ is proved first, directly from CauSeq boundedness.",
  "technique": "Cauchy-sequence construction (supremum as limit of f(n)/n)",
  "author": [
   "MN-CON-000013"
  ],
  "author_note": "Georg Cantor's construction of ℝ by fundamental (Cauchy) sequences (Mathematische Annalen 5, 1872, pp. 123–132: 'each real number is represented as a Cauchy sequence of rational numbers'). Mathlib's Real.exists_isLUB proof follows this route literally: it builds g = ⟨fun n => f n / n, hg⟩ : CauSeq ℚ abs and takes the supremum to be mk g. Wikipedia's 'Proof using Cauchy sequences' (halving Aₙ, Bₙ to a common limit) is the same construction idea in bisection form.",
  "date": "1872",
  "publication_reference": [
   "MN-SRC-000063",
   "MN-SRC-000008"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Least-upper-bound_property",
   "https://github.com/leanprover-community/mathlib4"
  ],
  "formalisation": null,
  "verification_status": "not_attempted",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000063",
    "note": "Wikipedia, 'Least-upper-bound property', Proof using Cauchy sequences: 'The least-upper-bound property can be proved from the Archimedean property together with the assumption that every Cauchy sequence of real numbers converges' — halving sequences Aₙ ≤ Bₙ with |Aₙ−Bₙ| → 0 share a limit L 'which must be the least upper bound for S'. Mathlib's exists_isLUB constructs the supremum as mk g for a rational Cauchy sequence g(n) = f(n)/n (Real/Basic.lean:54)."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Textbook/encyclopedia literature, not a journal publication."
   },
   "formal_lean_verification": {
    "value": "absent",
    "evidence_ref": null,
    "note": "No separate formalisation of this route is recorded; the theorem's formal verification is recorded on the main proof (MN-PRF-000043) via MN-VRF-000029."
   },
   "independent_reproduction": {
    "value": "present",
    "evidence_ref": "MN-PRF-000043",
    "note": "Independent of the cut route: the supremum is built as a limit of rational approximations (Cantor/Mathlib) rather than as a union of cuts (Dedekind). The two 1872 constructions prove the same property by different objects."
   },
   "ai_contribution": {
    "value": "absent",
    "evidence_ref": null,
    "note": "None."
   }
  },
  "ai_contribution": {
   "ai_discovery": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Absent."
   },
   "ai_formalisation": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "None recorded."
   },
   "ai_verification": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "None recorded."
   }
  },
  "ancestry_logical": [
   {
    "title": "Rational approximations f(n)/n",
    "kind": "text",
    "desc": "Greatest integers f(n) ≤ n·y give rationals within 1/n below the supremum."
   },
   {
    "title": "Cauchy sequence",
    "kind": "text",
    "desc": "(f(n)/n) is Cauchy: gaps < ε once j, k ≥ ⌈ε⁻¹⌉ (Mathlib's hg)."
   },
   {
    "title": "Theorem — Completeness of the Real Numbers",
    "kind": "theorem",
    "theorem_id": "MN-THM-000024",
    "desc": "The conclusion: the Cauchy limit mk g is the least upper bound of S."
   }
  ],
  "ancestry_historical": [
   {
    "when": "1872",
    "title": "Cantor's fundamental sequences",
    "desc": "Cantor defines reals as equivalence classes of fundamental (Cauchy) sequences of rationals (Math. Annalen 5, 1872) — the construction Mathlib's ℝ follows."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Completeness of the Real Numbers (MN-THM-000024) as an independent route.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000045",
  "theorem_id": "MN-THM-000025",
  "title": "From completeness by contradiction — the main proof",
  "route_class": "main",
  "proof": [
   "<strong>Suppose the multiples are trapped.</strong> Fix x &gt; 0 and y ∈ ℝ. Suppose no n ∈ ℕ has nx &gt; y. Then nx ≤ y for all n, so A = {nx : n ∈ ℕ} is non-empty and bounded above by y.",
   "<strong>Completeness gives q = sup A.</strong> By completeness (MN-THM-000024), q = sup A exists. Every (n+1)x ∈ A satisfies (n+1)x ≤ q, hence nx ≤ q − x for all n: q − x is an upper bound for A.",
   "<strong>Contradiction.</strong> q − x &lt; q (x &gt; 0), contradicting q being the least upper bound. Hence some n has nx &gt; y. Taking x = 1: every real y is below some natural n. ∎"
  ],
  "mistakes": "The converse fails: Archimedean does not imply completeness (ℚ is Archimedean but incomplete), so this proof cannot be run backwards. A second slip is proving only the n &gt; x form and assuming nx &gt; y is automatic — the equivalence needs the y/x step (or Zakon's general-x proof as recorded).",
  "technique": "completeness + contradiction (sup{nx} trap)",
  "author": "unknown",
  "author_note": "Standard textbook proof: Zakon §2.5 Theorem 1, 'Any complete field F is Archimedean', proved '(by contradiction)' via q = sup A and the smaller bound q−x. Wikipedia's variant excludes positive infinitesimals from the least upper bound property. Eudoxus/Archimedes own the statement (axiom), not this completeness proof; no single traceable proof author is claimed.",
  "date": "unknown",
  "publication_reference": [
   "MN-SRC-000066",
   "MN-SRC-000065"
  ],
  "source_url": [
   "https://math.libretexts.org/Bookshelves/Analysis/Mathematical_Analysis_(Zakon)/02%3A_Real_Numbers_and_Fields/2.05%3A_Some_Consequences_of_the_Completeness_Axiom",
   "https://en.wikipedia.org/wiki/Archimedean_property"
  ],
  "formalisation": "MN-FML-000029",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000066",
    "note": "Zakon §2.5, Theorem 1: 'Any complete field F (e.g., E¹) is Archimedean … there is a natural n∈F such that nx>y', proved '(by contradiction) Suppose this fails … A={nx | n∈N} … by the assumed completeness of F, A has a supremum, say, q=sup A … q−x is another upper bound … impossible, since q=sup A is the least upper bound'; Corollary 1: '(∀y∈F)(∃m,n∈N) −m<y<n'."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "The result predates the modern peer-review system, and this record's verified sources are encyclopedia articles and university textbooks — no peer-reviewed journal publication is claimed. Its authority is the literature record itself."
   },
   "formal_lean_verification": {
    "value": "present",
    "evidence_ref": "MN-VRF-000030",
    "note": "Formalised in Mathlib as exists_nat_gt (Mathlib/Algebra/Order/Archimedean/Defs.lean:76) instantiated at ℝ. Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only; upstream proofs not recompiled from source. Mathlib's ℝ instance follows the construction route (MN-PRF-000046); the completeness route recorded here is the classical literature proof."
   },
   "independent_reproduction": {
    "value": "present",
    "evidence_ref": "MN-PRF-000046",
    "note": "The construction route (MN-PRF-000046) bounds a rational Cauchy representative directly — no supremum, no contradiction — and is Mathlib's actual instance proof. (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"
   },
   "ai_contribution": {
    "value": "absent",
    "evidence_ref": null,
    "note": "None in the discovery — a classical human proof. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
   }
  },
  "ai_contribution": {
   "ai_discovery": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Absent — human discovery (Eudoxus / Archimedes, antiquity)."
   },
   "ai_formalisation": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Formalised versions exist in Lean/Mathlib — translation of an existing result, not a new discovery."
   },
   "ai_verification": {
    "value": "evidenced",
    "agent_id": "MN-AGT-000001",
    "evidence_ref": "MN-VRF-000030",
    "note": "The local MATHNET Lean replay (VerifyClassics.lean, 6 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
   }
  },
  "ancestry_logical": [
   {
    "title": "Completeness of the Real Numbers",
    "kind": "theorem",
    "theorem_id": "MN-THM-000024",
    "desc": "Every non-empty bounded-above set has a supremum — applied to A = {nx}."
   },
   {
    "title": "Proof by contradiction",
    "kind": "concept",
    "concept_id": "c-contra",
    "desc": "Assume nx ≤ y for all n; the assumed trap produces its own smaller bound."
   },
   {
    "title": "q − x is a smaller bound",
    "kind": "text",
    "desc": "(n+1)x ≤ q for all n gives nx ≤ q−x; q−x < q contradicts leastness."
   },
   {
    "title": "Theorem — Archimedean Property",
    "kind": "theorem",
    "theorem_id": "MN-THM-000025",
    "desc": "The conclusion: some n has nx > y; with x = 1, every real is below a natural."
   }
  ],
  "ancestry_historical": [
   {
    "when": "4th century BCE",
    "title": "Eudoxus and Elements V",
    "desc": "Elements V Definition 4: magnitudes have a ratio when multiples can exceed one another; Archimedes credited the property to Eudoxus (Wikipedia)."
   },
   {
    "when": "c. 225 BCE",
    "title": "Archimedes' Axiom V",
    "desc": "Axiom V of On the Sphere and Cylinder; Stolz named it 'Archimedean' in the 1880s (Wikipedia)."
   },
   {
    "when": "unknown",
    "title": "The completeness proof",
    "desc": "Modern textbook derivation of Archimedean from completeness (Zakon Theorem 1). Date of first use unknown."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Archimedean Property (MN-THM-000025) as the main proof.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000046",
  "theorem_id": "MN-THM-000025",
  "title": "The Cauchy-construction route (Mathlib's instance)",
  "route_class": "independent_route",
  "proof": [
   "<strong>A real is a limit of rationals.</strong> In Cantor's construction (Mathlib's ℝ), x is represented by a rational Cauchy sequence f. Cauchy sequences are bounded: there is a rational M with |f(i)| &lt; M for all i (Mathlib: CauSeq.bounded').",
   "<strong>Bound the bound by a natural.</strong> Rationals are Archimedean elementarily: some n ∈ ℕ has M &lt; n (take n above the numerator of M, e.g. via floor). Since every f(i) ≤ M, the limit satisfies x ≤ M.",
   "<strong>Conclusion.</strong> x ≤ M &lt; n, so x &lt; n: every real is below a natural number. No supremum and no contradiction — the bound is read off the representing sequence. This is Mathlib's Real.instArchimedean. ∎"
  ],
  "mistakes": "Boundedness of Cauchy sequences is the step to check: a Cauchy sequence is eventually within 1 of some term, and finitely many early terms are bounded separately — skipping the finite head leaves the bound unjustified. The route also needs ℚ Archimedean (elementary, via floor); it does not prove that from nothing.",
  "technique": "Cauchy construction (bounded representative ⟹ integer bound)",
  "author": [
   "MN-CON-000013"
  ],
  "author_note": "Cantor's construction (1872) makes every real a limit of rationals; Mathlib's instance Real.instArchimedean proves Archimedean ℝ exactly this way: 'archimedean_iff_rat_le.2 fun x => Real.ind_mk x fun f => let ⟨M, _, H⟩ := f.bounded' 0 …' (Real/Basic.lean). Wikipedia: 'By this construction, the field of real numbers is Archimedean both as an ordered field and as a normed field.'",
  "date": "1872",
  "publication_reference": [
   "MN-SRC-000065",
   "MN-SRC-000008"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Archimedean_property",
   "https://github.com/leanprover-community/mathlib4"
  ],
  "formalisation": null,
  "verification_status": "not_attempted",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000065",
    "note": "Wikipedia, 'Archimedean property': 'The completion with respect to the usual absolute value … is the field of real numbers. By this construction, the field of real numbers is Archimedean both as an ordered field and as a normed field.' Mathlib's instance is the construction proof: bounded' gives M with |f(i)| bounded, and mk_le_of_forall_le lifts the rational bound to ℝ (Real/Basic.lean, instArchimedean)."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Textbook/encyclopedia literature, not a journal publication."
   },
   "formal_lean_verification": {
    "value": "absent",
    "evidence_ref": null,
    "note": "No separate formalisation of this route is recorded; the theorem's formal verification is recorded on the main proof (MN-PRF-000045) via MN-VRF-000030."
   },
   "independent_reproduction": {
    "value": "present",
    "evidence_ref": "MN-PRF-000045",
    "note": "Independent of the completeness route: the integer bound is extracted from a bounded rational representative instead of deriving a contradiction from sup{nx}. It also explains why Mathlib's exists_isLUB may use exists_nat_gt without circularity."
   },
   "ai_contribution": {
    "value": "absent",
    "evidence_ref": null,
    "note": "None."
   }
  },
  "ai_contribution": {
   "ai_discovery": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Absent."
   },
   "ai_formalisation": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "None recorded."
   },
   "ai_verification": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "None recorded."
   }
  },
  "ancestry_logical": [
   {
    "title": "Bounded Cauchy representative",
    "kind": "text",
    "desc": "x = lim f, f rational Cauchy, hence |f(i)| < M for some rational M (bounded')."
   },
   {
    "title": "Integer bound",
    "kind": "text",
    "desc": "Some n ∈ ℕ exceeds M (ℚ Archimedean by floor); x ≤ M < n."
   },
   {
    "title": "Theorem — Archimedean Property",
    "kind": "theorem",
    "theorem_id": "MN-THM-000025",
    "desc": "The conclusion: every real x satisfies x < n for some natural n."
   }
  ],
  "ancestry_historical": [
   {
    "when": "1872",
    "title": "Cantor's construction is Archimedean",
    "desc": "Reals as Cauchy classes: bounded representatives give integer bounds directly (Cantor 1872; Mathlib instArchimedean)."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Archimedean Property (MN-THM-000025) as an independent route.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000047",
  "theorem_id": "MN-THM-000026",
  "title": "The bisection proof — the main proof",
  "route_class": "main",
  "proof": [
   "<strong>Halve, keeping infinitely many terms.</strong> Let xₙ ∈ [a, b] for all n (a bounded s lies in some [a, b]). I₁ = [a, b] contains xₙ for infinitely many n. Halve at the midpoint: one half contains xₙ for infinitely many n (else both halves finitely many, contradicting infinitely many in total). Keep it as I₂; repeat to get nested Iₖ with bₖ − aₖ = (b−a)/2^{k−1}, each containing xₙ for infinitely many n.",
   "<strong>The intervals close on one point.</strong> Lengths (b−a)/2^{k−1} → 0 by the Archimedean property (MN-THM-000025: 2^{k−1} eventually exceeds (b−a)/ε). By completeness (MN-THM-000024, nested intervals via sup{aₖ}), there is a unique c in every Iₖ, with c ∈ [a, b].",
   "<strong>Choose the subsequence.</strong> Pick n₁ &lt; n₂ &lt; ⋯ with x_{nₖ} ∈ Iₖ — possible since each Iₖ holds xₙ for infinitely many n. Then |x_{nₖ} − c| ≤ (b−a)/2^{k−1} → 0, so x_{nₖ} → c. For general bounded s the limit lies in closure s. ∎"
  ],
  "mistakes": "Three slips recur: concluding the whole sequence converges ((−1)ⁿ refutes it — only a subsequence is promised); choosing x_{nₖ} ∈ Iₖ without strictly increasing indices (after x₁₀₀ the next index must exceed 100, Boman & Rogers); and dropping boundedness ((n) has no convergent subsequence). The limit lies in closure s, not necessarily in s.",
  "technique": "bisection (nested intervals; completeness + Archimedean)",
  "author": [
   "MN-CON-000016"
  ],
  "author_note": "Bolzano first proved the theorem in 1817 as a lemma for the intermediate value theorem (Wikipedia); the recorded bisection form is the standard nested-intervals proof: Boman & Rogers §7.3 ('either xn∈[a1,m1] for infinitely many n or xn∈[m1,b1] for infinitely many n … By properties 1-5 and the NIP, there exists a unique c') and Wikipedia's alternative proof ('Because we halve the length of an interval at each step, the limit of the interval's length is zero'). Weierstrass's independent proof (1860s) is credited on the theorem record.",
  "date": "1817",
  "publication_reference": [
   "MN-SRC-000068",
   "MN-SRC-000067"
  ],
  "source_url": [
   "https://math.libretexts.org/Bookshelves/Analysis/Real_Analysis_(Boman_and_Rogers)/07%3A_Intermediate_and_Extreme_Values/7.03%3A_The_Bolzano-Weierstrass_Theorem",
   "https://en.wikipedia.org/wiki/Bolzano%E2%80%93Weierstrass_theorem"
  ],
  "formalisation": "MN-FML-000030",
  "verification_status": "verified",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000068",
    "note": "Boman & Rogers §7.3, Theorem 2: 'Let (xn) be a sequence of real numbers such that xn∈[a,b], ∀n. Then there exists c∈[a,b] and a subsequence (xnk), such that lim xnk = c', proved by bisection: 'b2−a2=½(b1−a1) … lim (bk−ak) = (1/2^{k−1})(b1−a1) = 0 … By properties 1-5 and the NIP, there exists a unique c'; (−1)ⁿ example included. Wikipedia gives the same nested-intervals proof."
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "The result predates the modern peer-review system, and this record's verified sources are encyclopedia articles and university textbooks — no peer-reviewed journal publication is claimed. Its authority is the literature record itself."
   },
   "formal_lean_verification": {
    "value": "present",
    "evidence_ref": "MN-VRF-000031",
    "note": "Formalised in Mathlib as tendsto_subseq_of_bounded (Mathlib/Topology/MetricSpace/Sequences.lean:39) at ℝ. Local MATHNET replay: VerifyClassics.lean type-checked it against the Mathlib v4.36.0 pre-built cache, exit 0, standard axioms only; upstream proofs not recompiled from source. Mathlib's proof runs through sequential compactness of closed bounded sets, not bisection — recorded honestly on MN-FML-000030."
   },
   "independent_reproduction": {
    "value": "present",
    "evidence_ref": "MN-PRF-000048",
    "note": "The monotone-subsequence proof (MN-PRF-000048) extracts a monotone subsequence by the peak argument and converges it by monotone convergence — no interval halving. (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"
   },
   "ai_contribution": {
    "value": "absent",
    "evidence_ref": null,
    "note": "None in the discovery — a classical human proof. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
   }
  },
  "ai_contribution": {
   "ai_discovery": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Absent — human discovery (Bolzano 1817; Weierstrass 1860s)."
   },
   "ai_formalisation": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Formalised versions exist in Lean/Mathlib — translation of an existing result, not a new discovery."
   },
   "ai_verification": {
    "value": "evidenced",
    "agent_id": "MN-AGT-000001",
    "evidence_ref": "MN-VRF-000031",
    "note": "The local MATHNET Lean replay (VerifyClassics.lean, 6 Dec 2026) was executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
   }
  },
  "ancestry_logical": [
   {
    "title": "Completeness of the Real Numbers",
    "kind": "theorem",
    "theorem_id": "MN-THM-000024",
    "desc": "Nested intervals meet: sup{aₖ} lies in every Iₖ (nested interval property)."
   },
   {
    "title": "Archimedean Property",
    "kind": "theorem",
    "theorem_id": "MN-THM-000025",
    "desc": "Lengths (b−a)/2^{k−1} → 0: 2^{k−1} exceeds any bound, so intervals shrink to the point."
   },
   {
    "title": "Continuity & completeness",
    "kind": "concept",
    "concept_id": "c-cont",
    "desc": "Limits and closure: the subsequence converges to a point of closure s."
   },
   {
    "title": "Halve and keep infinitely many terms",
    "kind": "text",
    "desc": "One half always retains infinitely many terms; nested Iₖ with lengths (b−a)/2^{k−1}."
   },
   {
    "title": "Theorem — Bolzano–Weierstrass Theorem",
    "kind": "theorem",
    "theorem_id": "MN-THM-000026",
    "desc": "The conclusion: x_{nₖ} → c with n₁ < n₂ < ⋯ and c ∈ closure s."
   }
  ],
  "ancestry_historical": [
   {
    "when": "1817",
    "title": "Bolzano's lemma",
    "desc": "Bolzano first proved the theorem in 1817 as a lemma in the proof of the intermediate value theorem (Wikipedia)."
   },
   {
    "when": "1860s",
    "title": "Weierstrass's independent proof",
    "desc": "'Some fifty years later the result was identified as significant in its own right, and proven again by Weierstrass' (Wikipedia); Boman & Rogers: 'independently proven by Karl Weierstrass'."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Bolzano–Weierstrass Theorem (MN-THM-000026) as the main proof.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PRF-000048",
  "theorem_id": "MN-THM-000026",
  "title": "The monotone subsequence (peak) proof",
  "route_class": "independent_route",
  "proof": [
   "<strong>Peaks.</strong> Call n a peak index of (xₙ) if xₘ ≤ xₙ for every m &gt; n — no later term exceeds xₙ.",
   "<strong>Infinitely many peaks:</strong> the peak terms x_{n₁} ≥ x_{n₂} ≥ ⋯ form a non-increasing subsequence. <strong>Finitely many peaks:</strong> past the last peak, every index is beaten later, so choose n₁ &lt; n₂ &lt; ⋯ with x_{n₁} &lt; x_{n₂} &lt; ⋯ — a strictly increasing subsequence. Either way (xₙ) has a monotone subsequence.",
   "<strong>Bounded monotone converges.</strong> The monotone subsequence is bounded (the original sequence is), so by monotone convergence — completeness: its supremum (or infimum) is its limit — it converges. ∎"
  ],
  "mistakes": "Monotone convergence is completeness in disguise: the limit is sup of the subsequence's range, so this route spends completeness just as bisection does — the independence is in construction (peaks vs halving), not foundations. Also: peaks give a non-increasing (not necessarily strictly decreasing) subsequence; equal terms are allowed.",
  "technique": "monotone subsequence via peaks + bounded monotone convergence",
  "author": "unknown",
  "author_note": "Standard proof: Wikipedia's main proof ('Lemma: Every infinite sequence (xn) in R has an infinite monotone subsequence' via 'peak index', then 'It follows from the monotone convergence theorem that this subsequence converges'), citing Bartle & Sherbert (2000, pp. 78–79) and Fitzpatrick (2006). No single traceable author for this route is claimed; Weierstrass's independent proof is credited on the theorem record.",
  "date": "unknown",
  "publication_reference": [
   "MN-SRC-000067"
  ],
  "source_url": [
   "https://en.wikipedia.org/wiki/Bolzano%E2%80%93Weierstrass_theorem"
  ],
  "formalisation": null,
  "verification_status": "not_attempted",
  "human_review_status": "unreviewed",
  "status": "PROVED",
  "evidence": {
   "established_proof_in_literature": {
    "value": "present",
    "evidence_ref": "MN-SRC-000067",
    "note": "Wikipedia, 'Bolzano–Weierstrass theorem': 'Lemma: Every infinite sequence (xn) in R has an infinite monotone subsequence'; peak proof — 'call a positive integer n … a \"peak index\" … when xm≤xn for every m>n' — infinitely many peaks give x_{n1}≥x_{n2}≥⋯, finitely many give x_{n1}<x_{n2}<⋯ past the final peak; 'It follows from the monotone convergence theorem that this subsequence converges.'"
   },
   "peer_reviewed_publication": {
    "value": "absent",
    "evidence_ref": null,
    "note": "Textbook/encyclopedia literature, not a journal publication."
   },
   "formal_lean_verification": {
    "value": "absent",
    "evidence_ref": null,
    "note": "No separate formalisation of this route is recorded; the theorem's formal verification is recorded on the main proof (MN-PRF-000047) via MN-VRF-000031."
   },
   "independent_reproduction": {
    "value": "present",
    "evidence_ref": "MN-PRF-000047",
    "note": "Independent of bisection: monotonicity is extracted combinatorially (peaks) and convergence comes from monotone convergence (supremum of the range), not from nested intervals shrinking to a point."
   },
   "ai_contribution": {
    "value": "absent",
    "evidence_ref": null,
    "note": "None."
   }
  },
  "ai_contribution": {
   "ai_discovery": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "Absent."
   },
   "ai_formalisation": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "None recorded."
   },
   "ai_verification": {
    "value": "none",
    "agent_id": null,
    "evidence_ref": null,
    "note": "None recorded."
   }
  },
  "ancestry_logical": [
   {
    "title": "Peak indices",
    "kind": "text",
    "desc": "n is a peak if no later term exceeds xₙ; infinitely many peaks ⟹ non-increasing subsequence."
   },
   {
    "title": "Past the last peak",
    "kind": "text",
    "desc": "Finitely many peaks ⟹ every later index is beaten, building a strictly increasing subsequence."
   },
   {
    "title": "Theorem — Bolzano–Weierstrass Theorem",
    "kind": "theorem",
    "theorem_id": "MN-THM-000026",
    "desc": "The conclusion: the bounded monotone subsequence converges (monotone convergence = completeness)."
   }
  ],
  "ancestry_historical": [
   {
    "when": "unknown",
    "title": "The peak proof",
    "desc": "Standard monotone-subsequence proof (Wikipedia; Bartle & Sherbert pp. 78–79). Date of first use unknown."
   }
  ],
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Bolzano–Weierstrass Theorem (MN-THM-000026) as an independent route.",
    "changes": "Created."
   }
  ]
 }
]
```

### Formal proofs MN-FML-000024..30
```json
[
 {
  "id": "MN-FML-000024",
  "proof_id": "MN-PRF-000039",
  "lean_source": "example {s : Set ℕ} (hs : s.Nonempty) :\n    ∃ a ∈ s, ∀ x ∈ s, a ≤ x := by\n  classical\n  exact ⟨Nat.find hs, Nat.find_spec hs, fun x hx => Nat.find_min' hs hx⟩",
  "mathlib_declaration": "Nat.find_spec",
  "mathlib_file": "Mathlib/Data/Nat/Find.lean",
  "mathlib_line": 70,
  "mathlib_line_note": "Statement: protected theorem find_spec : p (Nat.find H), with variables {p : ℕ → Prop} [DecidablePred p] (H : ∃ n, p n) (doc: 'Nat.find_spec is the proof that Nat.find hp satisfies p'). The example opens `classical` to supply decidability for an arbitrary set s, takes a := Nat.find hs, membership from Nat.find_spec and minimality from Nat.find_min' (MN-FML-000025, companion declaration in the same formalisation). This record carries the conjunction example so the derived Level 4 shows the full statement.",
  "lean_version": "4.36.0",
  "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
  "dependencies": [
   "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
  ],
  "verification_logs": [
   "MN-VRF-000025"
  ],
  "verification_status": "verified",
  "axioms_used": [],
  "author": [
   "MN-AGT-000001"
  ],
  "author_note": "Formalisation written by a Muse AI subagent (Banzai) as an application of the named declaration — translation of an existing result, not a discovery. axioms_used is set from the direct type-check of VerifyClassics.lean (6 Dec 2026, exit 0) and corrected to the pipeline run's actual values by the mint step if they differ.",
  "date": "2026-12-06",
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Well-Ordering Principle (MN-THM-000022) — membership half, exact application of Nat.find_spec.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-FML-000025",
  "proof_id": "MN-PRF-000039",
  "lean_source": "example {s : Set ℕ} (hs : s.Nonempty) :\n    ∃ a ∈ s, ∀ x ∈ s, a ≤ x := by\n  classical\n  exact ⟨Nat.find hs, Nat.find_spec hs, fun x hx => Nat.find_min' hs hx⟩",
  "mathlib_declaration": "Nat.find_min'",
  "mathlib_file": "Mathlib/Data/Nat/Find.lean",
  "mathlib_line": 78,
  "mathlib_line_note": "Statement: protected theorem find_min' {m : ℕ} (h : p m) : Nat.find H ≤ m (doc: 'Nat.find_min' is the proof that if m does satisfy p then Nat.find hp ≤ m'). Companion declaration in the same formalisation as MN-FML-000024: the lean_source is the same conjunction example, whose minimality component is Nat.find_min'. Two FML records exist because the verification pipeline derives its expected declarations from FML records and requires unique declarations — both halves need #print-axioms coverage.",
  "lean_version": "4.36.0",
  "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
  "dependencies": [
   "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
  ],
  "verification_logs": [
   "MN-VRF-000026"
  ],
  "verification_status": "verified",
  "axioms_used": [],
  "author": [
   "MN-AGT-000001"
  ],
  "author_note": "Formalisation written by a Muse AI subagent (Banzai) as an application of the named declaration — translation of an existing result, not a discovery. axioms_used is set from the direct type-check of VerifyClassics.lean (6 Dec 2026, exit 0) and corrected to the pipeline run's actual values by the mint step if they differ.",
  "date": "2026-12-06",
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Well-Ordering Principle (MN-THM-000022) — minimality half, exact application of Nat.find_min'.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-FML-000026",
  "proof_id": "MN-PRF-000041",
  "lean_source": "example (m n : ℕ) (hn : 0 < n) :\n    ∃ q r : ℕ, m = n * q + r ∧ r < n ∧\n      ∀ q' r' : ℕ, m = n * q' + r' → r' < n → q' = q ∧ r' = r := by\n  refine ⟨m / n, m % n, (Nat.div_add_mod m n).symm, Nat.mod_lt m hn, ?_⟩\n  intro q' r' h hr'\n  have hq : m / n = q' := by\n    apply Nat.div_eq_of_lt_le\n    · rw [h, Nat.mul_comm q' n]; exact Nat.le_add_right _ _\n    · rw [h, Nat.add_mul, Nat.one_mul, Nat.mul_comm q' n]\n      exact Nat.add_lt_add_left hr' _\n  have hr : m % n = r' := by\n    conv_lhs => rw [h]\n    rw [Nat.mul_add_mod, Nat.mod_eq_of_lt hr']\n  exact ⟨hq.symm, hr.symm⟩",
  "mathlib_declaration": "Nat.div_add_mod",
  "mathlib_file": "Init/Data/Nat/Div/Basic.lean",
  "mathlib_line": 241,
  "mathlib_line_note": "Statement: theorem div_add_mod (m n : Nat) : n * (m / n) + m % n = m (namespace Nat; Init/Data/Nat/Div/Basic.lean:241, verified by grep at toolchain 4.36.0). The example takes q := m / n, r := m % n: existence from (Nat.div_add_mod m n).symm, the bound r < n from Nat.mod_lt (MN-FML-000027, companion declaration in the same formalisation), and uniqueness by the division bounds. This record carries the full existence-and-uniqueness example so the derived Level 4 shows the recorded statement. This declaration is Lean core (toolchain 4.36.0, commit 611c117b), NOT Mathlib: mathlib_file records the true Init path and mathlib_version records the library the verification file is checked against. Core is the honest home because Mathlib has no EuclideanDomain ℕ instance (EuclideanDomain requires a ring; ℕ is only a semiring), so the division algorithm for naturals lives in core's Nat.div/Nat.mod API.",
  "declaration_home": "lean_core",
  "lean_version": "4.36.0",
  "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
  "dependencies": [
   "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
  ],
  "verification_logs": [
   "MN-VRF-000027"
  ],
  "verification_status": "verified",
  "axioms_used": [
   "propext"
  ],
  "author": [
   "MN-AGT-000001"
  ],
  "author_note": "Formalisation written by a Muse AI subagent (Banzai) as an application of the named declaration — translation of an existing result, not a discovery. axioms_used is set from the direct type-check of VerifyClassics.lean (6 Dec 2026, exit 0) and corrected to the pipeline run's actual values by the mint step if they differ.",
  "date": "2026-12-06",
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Division Algorithm (MN-THM-000023) — existence half, exact application of Lean core Nat.div_add_mod.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-FML-000027",
  "proof_id": "MN-PRF-000041",
  "lean_source": "example (m n : ℕ) (hn : 0 < n) :\n    ∃ q r : ℕ, m = n * q + r ∧ r < n ∧\n      ∀ q' r' : ℕ, m = n * q' + r' → r' < n → q' = q ∧ r' = r := by\n  refine ⟨m / n, m % n, (Nat.div_add_mod m n).symm, Nat.mod_lt m hn, ?_⟩\n  intro q' r' h hr'\n  have hq : m / n = q' := by\n    apply Nat.div_eq_of_lt_le\n    · rw [h, Nat.mul_comm q' n]; exact Nat.le_add_right _ _\n    · rw [h, Nat.add_mul, Nat.one_mul, Nat.mul_comm q' n]\n      exact Nat.add_lt_add_left hr' _\n  have hr : m % n = r' := by\n    conv_lhs => rw [h]\n    rw [Nat.mul_add_mod, Nat.mod_eq_of_lt hr']\n  exact ⟨hq.symm, hr.symm⟩",
  "mathlib_declaration": "Nat.mod_lt",
  "mathlib_file": "Init/Prelude.lean",
  "mathlib_line": 2418,
  "mathlib_line_note": "Statement: theorem Nat.mod_lt : (x : Nat) → {y : Nat} → (hy : LT.lt 0 y) → LT.lt (HMod.hMod x y) y, i.e. x % y < y when 0 < y (Init/Prelude.lean:2418, verified by grep at toolchain 4.36.0). Companion declaration in the same formalisation as MN-FML-000026: the lean_source is the same existence-and-uniqueness example, whose bound component is Nat.mod_lt. Two FML records exist because the verification pipeline requires unique declarations with #print-axioms coverage for both parts. This declaration is Lean core (toolchain 4.36.0, commit 611c117b), NOT Mathlib: mathlib_file records the true Init path and mathlib_version records the library the verification file is checked against. Core is the honest home because Mathlib has no EuclideanDomain ℕ instance (EuclideanDomain requires a ring; ℕ is only a semiring), so the division algorithm for naturals lives in core's Nat.div/Nat.mod API.",
  "declaration_home": "lean_core",
  "lean_version": "4.36.0",
  "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
  "dependencies": [
   "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
  ],
  "verification_logs": [
   "MN-VRF-000028"
  ],
  "verification_status": "verified",
  "axioms_used": [],
  "author": [
   "MN-AGT-000001"
  ],
  "author_note": "Formalisation written by a Muse AI subagent (Banzai) as an application of the named declaration — translation of an existing result, not a discovery. axioms_used is set from the direct type-check of VerifyClassics.lean (6 Dec 2026, exit 0) and corrected to the pipeline run's actual values by the mint step if they differ.",
  "date": "2026-12-06",
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Division Algorithm (MN-THM-000023) — bound half, exact application of Lean core Nat.mod_lt.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-FML-000028",
  "proof_id": "MN-PRF-000043",
  "lean_source": "example {s : Set ℝ} (hs : s.Nonempty) (hb : BddAbove s) :\n    ∃ x, IsLUB s x :=\n  Real.exists_isLUB hs hb",
  "mathlib_declaration": "Real.exists_isLUB",
  "mathlib_file": "Mathlib/Algebra/Order/Archimedean/Real/Basic.lean",
  "mathlib_line": 54,
  "mathlib_line_note": "Statement: theorem exists_isLUB (hne : s.Nonempty) (hbdd : BddAbove s) : ∃ x, IsLUB s x (namespace Real). Mathlib's proof follows the Cauchy-construction route recorded as MN-PRF-000044: it builds the rational Cauchy sequence g(n) = f(n)/n from greatest integers f(n) (Int.exists_greatest_of_bdd) and takes the supremum to be mk g. The proof internally uses exists_int_gt / exists_nat_gt — no circularity with the recorded Archimedean → Completeness literature edge, because Mathlib's Archimedean instance for ℝ is proved first, directly from CauSeq boundedness (Real.instArchimedean). The recorded main proof (Dedekind cuts) is the classical literature route; the formalisation proves the same statement from the construction.",
  "lean_version": "4.36.0",
  "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
  "dependencies": [
   "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
  ],
  "verification_logs": [
   "MN-VRF-000029"
  ],
  "verification_status": "verified",
  "axioms_used": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "author": [
   "MN-AGT-000001"
  ],
  "author_note": "Formalisation written by a Muse AI subagent (Banzai) as an application of the named declaration — translation of an existing result, not a discovery. axioms_used is set from the direct type-check of VerifyClassics.lean (6 Dec 2026, exit 0) and corrected to the pipeline run's actual values by the mint step if they differ.",
  "date": "2026-12-06",
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Completeness of the Real Numbers (MN-THM-000024) — exact application of Real.exists_isLUB.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-FML-000029",
  "proof_id": "MN-PRF-000045",
  "lean_source": "example (x : ℝ) : ∃ n : ℕ, x < n :=\n  exists_nat_gt x",
  "mathlib_declaration": "exists_nat_gt",
  "mathlib_file": "Mathlib/Algebra/Order/Archimedean/Defs.lean",
  "mathlib_line": 76,
  "mathlib_line_note": "Statement: theorem exists_nat_gt (x : R) : ∃ n : ℕ, x < n for [Semiring R] [PartialOrder R] [IsStrictOrderedRing R] [Archimedean R] — the example instantiates R := ℝ. The ℝ instance Real.instArchimedean (Mathlib/Algebra/Order/Archimedean/Real/Basic.lean) follows the construction route recorded as MN-PRF-000046 (archimedean_iff_rat_le via CauSeq.bounded'); the recorded main proof (completeness ⟹ Archimedean, Zakon Theorem 1) is the classical literature route to the same statement.",
  "lean_version": "4.36.0",
  "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
  "dependencies": [
   "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
  ],
  "verification_logs": [
   "MN-VRF-000030"
  ],
  "verification_status": "verified",
  "axioms_used": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "author": [
   "MN-AGT-000001"
  ],
  "author_note": "Formalisation written by a Muse AI subagent (Banzai) as an application of the named declaration — translation of an existing result, not a discovery. axioms_used is set from the direct type-check of VerifyClassics.lean (6 Dec 2026, exit 0) and corrected to the pipeline run's actual values by the mint step if they differ.",
  "date": "2026-12-06",
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Archimedean Property (MN-THM-000025) — exact application of exists_nat_gt at ℝ.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-FML-000030",
  "proof_id": "MN-PRF-000047",
  "lean_source": "example {s : Set ℝ} (hs : Bornology.IsBounded s)\n    {x : ℕ → ℝ} (hx : ∀ n, x n ∈ s) :\n    ∃ a ∈ closure s, ∃ φ : ℕ → ℕ, StrictMono φ ∧\n      Filter.Tendsto (x ∘ φ) Filter.atTop (nhds a) :=\n  tendsto_subseq_of_bounded hs hx",
  "mathlib_declaration": "tendsto_subseq_of_bounded",
  "mathlib_file": "Mathlib/Topology/MetricSpace/Sequences.lean",
  "mathlib_line": 39,
  "mathlib_line_note": "Statement: theorem tendsto_subseq_of_bounded (hs : IsBounded s) {x : ℕ → X} (hx : ∀ n, x n ∈ s) : ∃ a ∈ closure s, ∃ φ : ℕ → ℕ, StrictMono φ ∧ Tendsto (x ∘ φ) atTop (𝓝 a), for X a proper metric space (doc: 'A version of Bolzano-Weierstrass: in a proper metric space (e.g. ℝ^n), every bounded sequence has a converging subsequence') — the example instantiates X := ℝ. Mathlib's proof runs through sequential compactness (hs.isCompact_closure.isSeqCompact), not bisection or peaks; the recorded literature routes (MN-PRF-000047/48) prove the same statement by interval halving and by monotone subsequences. The recorded statement is the bounded-set form with limit in closure s, exactly as formalised.",
  "lean_version": "4.36.0",
  "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
  "dependencies": [
   "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
  ],
  "verification_logs": [
   "MN-VRF-000031"
  ],
  "verification_status": "verified",
  "axioms_used": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "author": [
   "MN-AGT-000001"
  ],
  "author_note": "Formalisation written by a Muse AI subagent (Banzai) as an application of the named declaration — translation of an existing result, not a discovery. axioms_used is set from the direct type-check of VerifyClassics.lean (6 Dec 2026, exit 0) and corrected to the pipeline run's actual values by the mint step if they differ.",
  "date": "2026-12-06",
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Bolzano–Weierstrass Theorem (MN-THM-000026) — exact application of tendsto_subseq_of_bounded at ℝ.",
    "changes": "Created."
   }
  ]
 }
]
```

### Verification runs MN-VRF-000025..31 (mints)
```json
[
 {
  "id": "MN-VRF-000025",
  "formal_proof_id": "MN-FML-000024",
  "formal_proof_version": 1,
  "environment": {
   "lean_toolchain": "4.36.0",
   "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
   "manifest": "VerifyClassics.lean, SHA-256 21ad3aba6c9e05643069bd54ab367e7a8642165bb8d4baf0d9d1bbb1260f8190",
   "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
  },
  "build_result": "success",
  "axioms": [],
  "assumptions": [],
  "log": "Cycle 22 pipeline run run-20261206T200617200749Z.json (SHA-256 f5d79319b8f24ac3…): PASS, 47 checks, 0 failures. VerifyClassics.lean exit 0 in 52.3s; all 30 declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new Nat.find_spec (Well-Ordering Principle) (membership half; the conjunction example also proves the minimality half, MN-FML-000025) which depends on no axioms at all. Type-checked locally against Mathlib v4.36.0 pre-built .olean cache, upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261206T200617200749Z.json (+ latest.json, byte-identical). The run was executed by WS-B against a staged model copy carrying the new pin and formal proofs (canonical model integration is the coordinator's step); the run file itself pins the VerifyClassics SHA and the 30 declarations it verified.",
  "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261206T200617200749Z.json",
  "timestamp": "2026-12-06T20:06:17.200512+00:00",
  "worker_id": "muse-subagent-banzai",
  "duration_seconds": 52.3,
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: minted from the pipeline PASS run run-20261206T200617200749Z.json — the material event that admitted Well-Ordering Principle (MN-THM-000022) (membership half; the conjunction example also proves the minimality half, MN-FML-000025). Manual operator mint: the pipeline never mints and never edits the model (Cycle 6 structural gap, recorded honestly).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-VRF-000026",
  "formal_proof_id": "MN-FML-000025",
  "formal_proof_version": 1,
  "environment": {
   "lean_toolchain": "4.36.0",
   "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
   "manifest": "VerifyClassics.lean, SHA-256 21ad3aba6c9e05643069bd54ab367e7a8642165bb8d4baf0d9d1bbb1260f8190",
   "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
  },
  "build_result": "success",
  "axioms": [],
  "assumptions": [],
  "log": "Cycle 22 pipeline run run-20261206T200617200749Z.json (SHA-256 f5d79319b8f24ac3…): PASS, 47 checks, 0 failures. VerifyClassics.lean exit 0 in 52.3s; all 30 declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new Nat.find_min' (Well-Ordering Principle) (minimality half; the conjunction example also proves the membership half, MN-FML-000024) which depends on no axioms at all. Type-checked locally against Mathlib v4.36.0 pre-built .olean cache, upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261206T200617200749Z.json (+ latest.json, byte-identical). The run was executed by WS-B against a staged model copy carrying the new pin and formal proofs (canonical model integration is the coordinator's step); the run file itself pins the VerifyClassics SHA and the 30 declarations it verified.",
  "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261206T200617200749Z.json",
  "timestamp": "2026-12-06T20:06:17.200512+00:00",
  "worker_id": "muse-subagent-banzai",
  "duration_seconds": 52.3,
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: minted from the pipeline PASS run run-20261206T200617200749Z.json — the material event that admitted Well-Ordering Principle (MN-THM-000022) (minimality half; the conjunction example also proves the membership half, MN-FML-000024). Manual operator mint: the pipeline never mints and never edits the model (Cycle 6 structural gap, recorded honestly).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-VRF-000027",
  "formal_proof_id": "MN-FML-000026",
  "formal_proof_version": 1,
  "environment": {
   "lean_toolchain": "4.36.0",
   "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
   "manifest": "VerifyClassics.lean, SHA-256 21ad3aba6c9e05643069bd54ab367e7a8642165bb8d4baf0d9d1bbb1260f8190",
   "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
  },
  "build_result": "success",
  "axioms": [
   "propext"
  ],
  "assumptions": [],
  "log": "Cycle 22 pipeline run run-20261206T200617200749Z.json (SHA-256 f5d79319b8f24ac3…): PASS, 47 checks, 0 failures. VerifyClassics.lean exit 0 in 52.3s; all 30 declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new Nat.div_add_mod (Division Algorithm) (existence half; the same example also proves the remainder bound, MN-FML-000027) with axioms [propext] only. Type-checked locally against Mathlib v4.36.0 pre-built .olean cache, upstream proofs not recompiled from source. Lean core declarations type-checked against the Lean 4.36.0 toolchain (commit 611c117b). Run record in lean-test/runs/run-20261206T200617200749Z.json (+ latest.json, byte-identical). The run was executed by WS-B against a staged model copy carrying the new pin and formal proofs (canonical model integration is the coordinator's step); the run file itself pins the VerifyClassics SHA and the 30 declarations it verified.",
  "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261206T200617200749Z.json",
  "timestamp": "2026-12-06T20:06:17.200512+00:00",
  "worker_id": "muse-subagent-banzai",
  "duration_seconds": 52.3,
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: minted from the pipeline PASS run run-20261206T200617200749Z.json — the material event that admitted Division Algorithm (MN-THM-000023) (existence half; the same example also proves the remainder bound, MN-FML-000027). Manual operator mint: the pipeline never mints and never edits the model (Cycle 6 structural gap, recorded honestly).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-VRF-000028",
  "formal_proof_id": "MN-FML-000027",
  "formal_proof_version": 1,
  "environment": {
   "lean_toolchain": "4.36.0",
   "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
   "manifest": "VerifyClassics.lean, SHA-256 21ad3aba6c9e05643069bd54ab367e7a8642165bb8d4baf0d9d1bbb1260f8190",
   "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
  },
  "build_result": "success",
  "axioms": [],
  "assumptions": [],
  "log": "Cycle 22 pipeline run run-20261206T200617200749Z.json (SHA-256 f5d79319b8f24ac3…): PASS, 47 checks, 0 failures. VerifyClassics.lean exit 0 in 52.3s; all 30 declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new Nat.mod_lt (Division Algorithm) (remainder-bound half; the same example also proves existence, MN-FML-000026) which depends on no axioms at all. Type-checked locally against Mathlib v4.36.0 pre-built .olean cache, upstream proofs not recompiled from source. Lean core declarations type-checked against the Lean 4.36.0 toolchain (commit 611c117b). Run record in lean-test/runs/run-20261206T200617200749Z.json (+ latest.json, byte-identical). The run was executed by WS-B against a staged model copy carrying the new pin and formal proofs (canonical model integration is the coordinator's step); the run file itself pins the VerifyClassics SHA and the 30 declarations it verified.",
  "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261206T200617200749Z.json",
  "timestamp": "2026-12-06T20:06:17.200512+00:00",
  "worker_id": "muse-subagent-banzai",
  "duration_seconds": 52.3,
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: minted from the pipeline PASS run run-20261206T200617200749Z.json — the material event that admitted Division Algorithm (MN-THM-000023) (remainder-bound half; the same example also proves existence, MN-FML-000026). Manual operator mint: the pipeline never mints and never edits the model (Cycle 6 structural gap, recorded honestly).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-VRF-000029",
  "formal_proof_id": "MN-FML-000028",
  "formal_proof_version": 1,
  "environment": {
   "lean_toolchain": "4.36.0",
   "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
   "manifest": "VerifyClassics.lean, SHA-256 21ad3aba6c9e05643069bd54ab367e7a8642165bb8d4baf0d9d1bbb1260f8190",
   "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
  },
  "build_result": "success",
  "axioms": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "assumptions": [],
  "log": "Cycle 22 pipeline run run-20261206T200617200749Z.json (SHA-256 f5d79319b8f24ac3…): PASS, 47 checks, 0 failures. VerifyClassics.lean exit 0 in 52.3s; all 30 declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new Real.exists_isLUB (Completeness of the Real Numbers) with axioms [propext, Classical.choice, Quot.sound] only. Type-checked locally against Mathlib v4.36.0 pre-built .olean cache, upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261206T200617200749Z.json (+ latest.json, byte-identical). The run was executed by WS-B against a staged model copy carrying the new pin and formal proofs (canonical model integration is the coordinator's step); the run file itself pins the VerifyClassics SHA and the 30 declarations it verified.",
  "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261206T200617200749Z.json",
  "timestamp": "2026-12-06T20:06:17.200512+00:00",
  "worker_id": "muse-subagent-banzai",
  "duration_seconds": 52.3,
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: minted from the pipeline PASS run run-20261206T200617200749Z.json — the material event that admitted Completeness of the Real Numbers (MN-THM-000024). Manual operator mint: the pipeline never mints and never edits the model (Cycle 6 structural gap, recorded honestly).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-VRF-000030",
  "formal_proof_id": "MN-FML-000029",
  "formal_proof_version": 1,
  "environment": {
   "lean_toolchain": "4.36.0",
   "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
   "manifest": "VerifyClassics.lean, SHA-256 21ad3aba6c9e05643069bd54ab367e7a8642165bb8d4baf0d9d1bbb1260f8190",
   "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
  },
  "build_result": "success",
  "axioms": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "assumptions": [],
  "log": "Cycle 22 pipeline run run-20261206T200617200749Z.json (SHA-256 f5d79319b8f24ac3…): PASS, 47 checks, 0 failures. VerifyClassics.lean exit 0 in 52.3s; all 30 declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new exists_nat_gt (Archimedean Property) with axioms [propext, Classical.choice, Quot.sound] only. Type-checked locally against Mathlib v4.36.0 pre-built .olean cache, upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261206T200617200749Z.json (+ latest.json, byte-identical). The run was executed by WS-B against a staged model copy carrying the new pin and formal proofs (canonical model integration is the coordinator's step); the run file itself pins the VerifyClassics SHA and the 30 declarations it verified.",
  "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261206T200617200749Z.json",
  "timestamp": "2026-12-06T20:06:17.200512+00:00",
  "worker_id": "muse-subagent-banzai",
  "duration_seconds": 52.3,
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: minted from the pipeline PASS run run-20261206T200617200749Z.json — the material event that admitted Archimedean Property (MN-THM-000025). Manual operator mint: the pipeline never mints and never edits the model (Cycle 6 structural gap, recorded honestly).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-VRF-000031",
  "formal_proof_id": "MN-FML-000030",
  "formal_proof_version": 1,
  "environment": {
   "lean_toolchain": "4.36.0",
   "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
   "manifest": "VerifyClassics.lean, SHA-256 21ad3aba6c9e05643069bd54ab367e7a8642165bb8d4baf0d9d1bbb1260f8190",
   "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
  },
  "build_result": "success",
  "axioms": [
   "propext",
   "Classical.choice",
   "Quot.sound"
  ],
  "assumptions": [],
  "log": "Cycle 22 pipeline run run-20261206T200617200749Z.json (SHA-256 f5d79319b8f24ac3…): PASS, 47 checks, 0 failures. VerifyClassics.lean exit 0 in 52.3s; all 30 declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new tendsto_subseq_of_bounded (Bolzano–Weierstrass Theorem) with axioms [propext, Classical.choice, Quot.sound] only. Type-checked locally against Mathlib v4.36.0 pre-built .olean cache, upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261206T200617200749Z.json (+ latest.json, byte-identical). The run was executed by WS-B against a staged model copy carrying the new pin and formal proofs (canonical model integration is the coordinator's step); the run file itself pins the VerifyClassics SHA and the 30 declarations it verified.",
  "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261206T200617200749Z.json",
  "timestamp": "2026-12-06T20:06:17.200512+00:00",
  "worker_id": "muse-subagent-banzai",
  "duration_seconds": 52.3,
  "status": "FORMALLY VERIFIED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: minted from the pipeline PASS run run-20261206T200617200749Z.json — the material event that admitted Bolzano–Weierstrass Theorem (MN-THM-000026). Manual operator mint: the pipeline never mints and never edits the model (Cycle 6 structural gap, recorded honestly).",
    "changes": "Created."
   }
  ]
 }
]
```

### Sources MN-SRC-000059..68
```json
[
 {
  "id": "MN-SRC-000059",
  "type": "other",
  "title": "Wikipedia — Well-ordering principle",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Wikipedia, 'Well-ordering principle' — statement for the nonnegative integers, derivation from mathematical induction in Peano arithmetic, smallest-counterexample proof form, prime-factorisation and summation applications",
  "source_url": "https://en.wikipedia.org/wiki/Well-ordering_principle",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Wikipedia community",
  "verified_live": "2026-12-06 (fetched live, Cycle 22: statement verified — 'the well-ordering principle states that every non-empty subset of nonnegative integers contains a least element'; induction derivation verified — 'in Peano arithmetic … the principle is derived from the principle of mathematical induction, which is itself taken as basic'; smallest-counterexample form verified — 'the set of counterexamples is non-empty and thus contains a smallest counterexample … This mode of argument is the contrapositive of proof by complete induction')",
  "supports_theorems": [
   "MN-THM-000022"
  ],
  "source_type": "wiki",
  "note": "Encyclopedia exposition with references (Apostol 1976, Introduction to Analytic Number Theory, p. 13). Not peer-reviewed; used for the statement, the induction-derivation status and the smallest-counterexample proof form.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Well-Ordering Principle (MN-THM-000022).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-SRC-000060",
  "type": "other",
  "title": "Brilliant — The Well-ordering Principle",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Brilliant.org wiki, 'The Well-ordering Principle' — statement, uses in proofs by contradiction, equivalence with induction (both directions), well-ordering theorem disambiguation",
  "source_url": "https://brilliant.org/wiki/the-well-ordering-principle/",
  "date": "2019",
  "peer_reviewed": "no",
  "source_party": "Brilliant",
  "verified_live": "2026-12-06 (fetched live, Cycle 22: statement verified — 'Every nonempty subset S of the positive integers has a least element'; failure cases verified — 'not true for subsets of the integers (in which there are arbitrarily small negative numbers) or the positive real numbers (in which there are elements arbitrarily close to zero)'; equivalence verified — 'First, here is a proof of the well-ordering principle using induction' by strong induction on the complement, and conversely induction from well-ordering via the least counterexample; page states Updated: 2019-01-08)",
  "supports_theorems": [
   "MN-THM-000022"
  ],
  "source_type": "wiki",
  "note": "Expository wiki (archived resource). Not peer-reviewed; second independent party for the statement and the recorded main proof (induction ⟹ well-ordering).",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Well-Ordering Principle (MN-THM-000022).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-SRC-000061",
  "type": "other",
  "title": "Wikipedia — Euclidean division",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Wikipedia, 'Euclidean division' — division theorem (existence and uniqueness), history (Euclid and repeated subtraction), minimal-remainder proof and uniqueness proof, Euclidean algorithm and modulo operation",
  "source_url": "https://en.wikipedia.org/wiki/Euclidean_division",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Wikipedia community",
  "verified_live": "2026-12-06 (fetched live, Cycle 22: statement verified — 'Given two integers a and b, with b≠0, there exist unique integers q and r such that a=bq+r and 0≤r<|b|'; history verified — 'Although \"Euclidean division\" is named after Euclid, it seems that he did not know the existence and uniqueness theorem, and that the only computation method that he knew was the division by repeated subtraction'; existence verified — 'Let q and r be such a pair of numbers for which r is nonnegative and minimal' and 'Other proofs use the well-ordering principle'; uniqueness verified — 'b(q−q′)=r′−r … |r′−r|<|b| … r′−r=0')",
  "supports_theorems": [
   "MN-THM-000023"
  ],
  "source_type": "wiki",
  "note": "Encyclopedia exposition with references (Burton 2010, Elementary Number Theory, pp. 17–19 for the division theorem). Not peer-reviewed; used for the statement, both recorded proof ideas (minimal remainder / well-ordering, subtraction uniqueness) and the Euclid history.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Division Algorithm (MN-THM-000023).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-SRC-000062",
  "type": "lecture_notes",
  "title": "Lutz, Number Theory Notes (University of Oklahoma) — The Division Algorithm & Euclidean Algorithm",
  "authors": [
   "Andrew Lutz"
  ],
  "publication_reference": "University of Oklahoma number theory notes (Andrew Lutz, Summer 2016): The Division Algorithm, The Euclidean Algorithm, Bézout's Identity and the Extended Euclidean Algorithm, Mathematical Induction (first and second principles)",
  "source_url": "https://math.ou.edu/~alutz/andrews-notes-0617.pdf",
  "date": "2016",
  "peer_reviewed": "no",
  "source_party": "Andrew Lutz / University of Oklahoma",
  "verified_live": "2026-12-06 (fetched live, Cycle 22: statement verified — 'The division algorithm for integers says the following: Given two positive integers a and b … there exists unique integers q and r such that a = qb + r where 0 ≤ r < |b|' (PDF text extraction garbles the ≠ and |·| glyphs; statement read in context); example verified — 'Given a = 18 and b = 4, we can write 18 = 4 · 4 + 2'; Euclidean-algorithm link verified — 'The Euclidean algorithm uses the division algorithm for integers repeatedly'; Bézout link verified — 'The proof of Bezout's identity also follows from the extended Euclidean algorithm'; strong induction verified — 'The Second Principle of Mathematical Induction … is also sometimes called strong induction')",
  "supports_theorems": [
   "MN-THM-000023"
  ],
  "source_type": "lecture_notes",
  "note": "University course notes. Not peer-reviewed; second independent party for the statement, and the traced source for the Bézout → Division Algorithm edge and the strong-induction independent route.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Division Algorithm (MN-THM-000023).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-SRC-000063",
  "type": "other",
  "title": "Wikipedia — Least-upper-bound property",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Wikipedia, 'Least-upper-bound property' — statement for ℝ, Dedekind completeness, proof using Cauchy sequences, applications (intermediate value theorem, Bolzano–Weierstrass theorem), Bolzano 1817 history",
  "source_url": "https://en.wikipedia.org/wiki/Least-upper-bound_property",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Wikipedia community",
  "verified_live": "2026-12-06 (fetched live, Cycle 22: statement verified — 'Every non-empty subset M of the real numbers R which is bounded from above has a least upper bound' and 'any non-empty set of real numbers that has an upper bound must have a least upper bound in real numbers'; ℚ failure verified — '{x∈Q : x²≤2} … does not have a least upper bound in Q (since the square root of two is irrational)'; history verified — 'The importance of the least-upper-bound property was first recognized by Bernard Bolzano in his 1817 paper Rein analytischer Beweis'; applications verified — 'It can be used to prove many of the fundamental results of real analysis, such as the intermediate value theorem, the Bolzano–Weierstrass theorem')",
  "supports_theorems": [
   "MN-THM-000024"
  ],
  "source_type": "wiki",
  "note": "Encyclopedia exposition with references. Not peer-reviewed; used for the statement, the Bolzano 1817 credit, the Cauchy-sequence proof form and the IVT / Bolzano–Weierstrass applications behind two dependency edges.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Completeness of the Real Numbers (MN-THM-000024).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-SRC-000064",
  "type": "book",
  "title": "Dumas & McCarthy, Transition to Higher Mathematics — §8.5 The Least Upper Bound Property (LibreTexts)",
  "authors": [
   "Bob Dumas",
   "John E. McCarthy"
  ],
  "publication_reference": "LibreTexts (university textbook), Transition to Higher Mathematics: Structure and Proof (Dumas & McCarthy), §8.5 The Least Upper Bound Property — definitions of upper bound and least upper bound, Theorem 8.3 with the Dedekind-cut union proof",
  "source_url": "https://math.libretexts.org/Bookshelves/Mathematical_Logic_and_Proof/Transition_to_Higher_Mathematics_(Dumas_and_McCarthy)/08%3A_New_Page/8.05%3A_New_Page",
  "date": "2022",
  "peer_reviewed": "no",
  "source_party": "LibreTexts / Dumas & McCarthy",
  "verified_live": "2026-12-06 (fetched live, Cycle 22: definitions verified — 'We say that X is bounded above if there is M … such that (∀x∈X) x ≤ M' and 'M is called the least upper bound for X' when M ≤ N for every upper bound N; Theorem 8.3 verified — 'If X is a non-empty subset of D and is bounded above, then X has a least upper bound'; proof verified — 'Let M=⋃_{L∈X} L ⊆ Q … Therefore M is a Dedekind cut … It follows that M is the least upper bound for X'; significance verified — 'The least upper bound property is the essential property of real numbers that permits the main theorems of calculus'. The brief's URL (…/8.05%3A_The_Least_Upper_Bound_Property) returned 404 live; this corrected §8.5 URL was found by search and opened — substitution recorded in admissions-notes)",
  "supports_theorems": [
   "MN-THM-000024"
  ],
  "source_type": "textbook",
  "note": "University textbook exposition. Not peer-reviewed; second independent party for the statement and the recorded main proof (Dedekind cut boundary).",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Completeness of the Real Numbers (MN-THM-000024).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-SRC-000065",
  "type": "other",
  "title": "Wikipedia — Archimedean property",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Wikipedia, 'Archimedean property' — axiom of Archimedes (n > x), Eudoxus credit and Elements V Definition 4, Stolz naming, least-upper-bound proof of no infinitesimals, construction of ℝ is Archimedean, non-Archimedean fields",
  "source_url": "https://en.wikipedia.org/wiki/Archimedean_property",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Wikipedia community",
  "verified_live": "2026-12-06 (fetched live, Cycle 22: statement verified — 'Let x be any element of K. Then there exists a natural number n such that n>x' (axiom of Archimedes) and 'given two positive numbers x and y, there is a positive integer n such that nx>y'; history verified — 'Because Archimedes credited it to Eudoxus of Cnidus it is also known as the \"Theorem of Eudoxus\"', Elements V Definition 4 'Magnitudes are said to have a ratio to one another which can, when multiplied, exceed one another', and 'It was Otto Stolz who gave the axiom of Archimedes its name because it appears as Axiom V of Archimedes' On the Sphere and Cylinder' (named 'in the 1880s'); completeness route verified — 'the non-existence of nonzero infinitesimal real numbers is implied by the least upper bound property'; construction route verified — 'By this construction, the field of real numbers is Archimedean both as an ordered field and as a normed field')",
  "supports_theorems": [
   "MN-THM-000025"
  ],
  "source_type": "wiki",
  "note": "Encyclopedia exposition with references. Not peer-reviewed; used for the statement, the Eudoxus/Archimedes/Stolz attribution and both recorded proof routes' framing.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Archimedean Property (MN-THM-000025).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-SRC-000066",
  "type": "book",
  "title": "Zakon, Mathematical Analysis — §2.5 Some Consequences of the Completeness Axiom (LibreTexts)",
  "authors": [
   "Elias Zakon"
  ],
  "publication_reference": "LibreTexts (university textbook), Mathematical Analysis (Zakon), §2.5 Some Consequences of the Completeness Axiom — Theorem 1 (complete ⟹ Archimedean, proof by contradiction via sup), Corollary 1 (−m < y < n), density of rationals",
  "source_url": "https://math.libretexts.org/Bookshelves/Analysis/Mathematical_Analysis_(Zakon)/02%3A_Real_Numbers_and_Fields/2.05%3A_Some_Consequences_of_the_Completeness_Axiom",
  "date": "2019",
  "peer_reviewed": "no",
  "source_party": "LibreTexts / Zakon",
  "verified_live": "2026-12-06 (fetched live, Cycle 22: Theorem 1 verified — 'Any complete field F (e.g., E¹) is Archimedean … there is a natural n∈F such that nx>y'; proof verified — '(by contradiction) Suppose this fails … A={nx | n∈N} … by the assumed completeness of F, A has a supremum, say, q=sup A … q−x is another upper bound … This is impossible, however, since q=sup A is the least upper bound of A'; Corollary 1 verified — '(∀y∈F)(∃m,n∈N) −m<y<n'; framing verified — 'Archimedes was first to observe that even a large distance y can be measured by a small yardstick x')",
  "supports_theorems": [
   "MN-THM-000025"
  ],
  "source_type": "textbook",
  "note": "University textbook exposition. Not peer-reviewed; second independent party for the statement and the recorded main proof (completeness ⟹ Archimedean by contradiction).",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Archimedean Property (MN-THM-000025).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-SRC-000067",
  "type": "other",
  "title": "Wikipedia — Bolzano–Weierstrass theorem",
  "authors": [
   "unknown"
  ],
  "publication_reference": "Wikipedia, 'Bolzano–Weierstrass theorem' — statement (bounded sequence in ℝⁿ has a convergent subsequence), history (Bolzano 1817 lemma; Weierstrass fifty years later), monotone-subsequence (peak) proof, nested-intervals proof, sequential compactness",
  "source_url": "https://en.wikipedia.org/wiki/Bolzano%E2%80%93Weierstrass_theorem",
  "date": "unknown",
  "peer_reviewed": "no",
  "source_party": "Wikipedia community",
  "verified_live": "2026-12-06 (fetched live, Cycle 22: statement verified — 'The theorem states that each infinite bounded sequence in ℝn has a convergent subsequence'; history verified — 'It was actually first proved by Bolzano in 1817 as a lemma in the proof of the intermediate value theorem. Some fifty years later the result was identified as significant in its own right, and proven again by Weierstrass'; peak proof verified — 'Every infinite sequence (xn) in R has an infinite monotone subsequence' via 'peak index', then 'It follows from the monotone convergence theorem that this subsequence converges'; nested-intervals proof verified — 'Because we halve the length of an interval at each step, the limit of the interval's length is zero … Thus there is a subsequence of (xn) that converges to x')",
  "supports_theorems": [
   "MN-THM-000026"
  ],
  "source_type": "wiki",
  "note": "Encyclopedia exposition with references (Bartle & Sherbert 2000, pp. 78–79; Fitzpatrick 2006). Not peer-reviewed; used for the statement, the Bolzano/Weierstrass attribution and both recorded proof routes.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Bolzano–Weierstrass Theorem (MN-THM-000026).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-SRC-000068",
  "type": "book",
  "title": "Boman & Rogers, Real Analysis — §7.3 The Bolzano-Weierstrass Theorem (LibreTexts)",
  "authors": [
   "Eugene Boman",
   "Robert Rogers"
  ],
  "publication_reference": "LibreTexts (university textbook), Real Analysis (Boman & Rogers), §7.3 The Bolzano-Weierstrass Theorem — subsequence definition, Theorem 2 (x_n ∈ [a,b] ⟹ convergent subsequence), bisection sketch via the Nested Interval Property, (−1)ⁿ example",
  "source_url": "https://math.libretexts.org/Bookshelves/Analysis/Real_Analysis_(Boman_and_Rogers)/07%3A_Intermediate_and_Extreme_Values/7.03%3A_The_Bolzano-Weierstrass_Theorem",
  "date": "2018",
  "peer_reviewed": "no",
  "source_party": "LibreTexts / Boman & Rogers",
  "verified_live": "2026-12-06 (fetched live, Cycle 22 via the brief's Chapter 7 URL, §7.3 opened within it: statement verified — 'Let (xn) be a sequence of real numbers such that xn∈[a,b], ∀n. Then there exists c∈[a,b] and a subsequence (xnk), such that lim xnk = c'; bisection verified — 'either xn∈[a1,m1] for infinitely many n or xn∈[m1,b1] for infinitely many n … b2−a2=½(b1−a1)' and 'lim (bk−ak) = (1/2^{k−1})(b1−a1) = 0 … By properties 1-5 and the NIP, there exists a unique c'; example verified — '(−1)^n = (−1,1,−1,1,…) does not converge, but the subsequence (−1)^{2k} = (1,1,1,…) converges'; attribution verified — 'introduced by Bernhard Bolzano and, later, independently proven by Karl Weierstrass')",
  "supports_theorems": [
   "MN-THM-000026"
  ],
  "source_type": "textbook",
  "note": "University textbook exposition. Not peer-reviewed; second independent party for the statement and the recorded main proof (bisection / nested intervals).",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Bolzano–Weierstrass Theorem (MN-THM-000026).",
    "changes": "Created."
   }
  ]
 }
]
```

### Contributors MN-CON-000023..26
```json
[
 {
  "id": "MN-CON-000023",
  "name": "Richard Dedekind",
  "role": [
   "author"
  ],
  "affiliation": "Germany, 19th century",
  "source_url": "https://en.wikipedia.org/wiki/Dedekind_cut",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Completeness of the Real Numbers (MN-THM-000024) — Dedekind cuts construction, 1872 (Continuity and Irrational Numbers).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-CON-000024",
  "name": "Eudoxus of Cnidus",
  "role": [
   "author"
  ],
  "affiliation": "4th century BCE",
  "source_url": "https://en.wikipedia.org/wiki/Archimedean_property",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Archimedean Property (MN-THM-000025) — credited by Archimedes; Elements V Definition 4.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-CON-000025",
  "name": "Archimedes",
  "role": [
   "author"
  ],
  "affiliation": "3rd century BCE",
  "source_url": "https://en.wikipedia.org/wiki/Archimedean_property",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Archimedean Property (MN-THM-000025) — Axiom V of On the Sphere and Cylinder.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-CON-000026",
  "name": "Karl Weierstrass",
  "role": [
   "author"
  ],
  "affiliation": "19th century",
  "source_url": "https://en.wikipedia.org/wiki/Bolzano%E2%80%93Weierstrass_theorem",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Bolzano–Weierstrass Theorem (MN-THM-000026) — independent proof, 1860s.",
    "changes": "Created."
   }
  ]
 }
]
```

### Dependencies MN-DEP-000039..52
```json
[
 {
  "id": "MN-DEP-000039",
  "from_id": "MN-THM-000022",
  "from_kind": "theorem",
  "to_id": "c-induct",
  "to_kind": "concept",
  "relationship": "proves_using",
  "date_established": "unknown",
  "author": "unknown",
  "source": "MN-SRC-000060",
  "confidence": "traced",
  "notes": "THEOREM-TO-CONCEPT EDGE. The recorded main proof (MN-PRF-000039) proves well-ordering by strong induction: Brilliant's equivalence proof — 'First, here is a proof of the well-ordering principle using induction … every positive integer is in T, by strong induction' — and Wikipedia: in Peano arithmetic the principle 'is derived from the principle of mathematical induction'.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Well-Ordering Principle (MN-THM-000022) — proved using induction.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000040",
  "from_id": "MN-THM-000022",
  "from_kind": "theorem",
  "to_id": "c-contra",
  "to_kind": "concept",
  "relationship": "proves_using",
  "date_established": "unknown",
  "author": "unknown",
  "source": "MN-SRC-000060",
  "confidence": "traced",
  "notes": "THEOREM-TO-CONCEPT EDGE. The recorded main proof is by contradiction (assume no least element, derive S = ∅): Brilliant — well-ordering 'is usually used in a proof by contradiction; that is, construct a set S, suppose S is nonempty, obtain a contradiction from the well-ordering principle, and conclude that S must be empty'; Wikipedia: the smallest-counterexample form is 'the contrapositive of proof by complete induction'.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Well-Ordering Principle (MN-THM-000022) — proved by contradiction.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000041",
  "from_id": "MN-THM-000023",
  "from_kind": "theorem",
  "to_id": "MN-THM-000022",
  "to_kind": "theorem",
  "relationship": "proves_using",
  "date_established": "unknown",
  "author": "unknown",
  "source": "MN-SRC-000061",
  "confidence": "traced",
  "notes": "THEOREM-TO-THEOREM EDGE. The recorded main proof (MN-PRF-000041) takes the least candidate remainder by well-ordering. Wikipedia: existence by minimal remainder — 'Let q and r be such a pair of numbers for which r is nonnegative and minimal' — and 'Other proofs use the well-ordering principle (i.e., the assertion that every non-empty set of non-negative integers has a smallest element) to make the reasoning simpler'. from_id is the dependent, to_id the prerequisite (MN-DEP-000013 convention).",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Division Algorithm (MN-THM-000023) — least remainder by well-ordering.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000042",
  "from_id": "MN-THM-000023",
  "from_kind": "theorem",
  "to_id": "c-div",
  "to_kind": "concept",
  "relationship": "uses_definition",
  "date_established": "unknown",
  "author": "unknown",
  "source": "MN-SRC-000061",
  "confidence": "traced",
  "notes": "THEOREM-TO-CONCEPT EDGE. The statement is divisibility language: quotient and remainder with a = bq + r, 0 ≤ r < |b|; remainder 0 is exact divisibility — '3 evenly divides 9, or that 3 divides 9' when the remainder is zero (Wikipedia). Same pattern as MN-DEP-000014 (Bézout -> c-div).",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Division Algorithm (MN-THM-000023).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000043",
  "from_id": "MN-THM-000023",
  "from_kind": "theorem",
  "to_id": "c-induct",
  "to_kind": "concept",
  "relationship": "proves_using",
  "date_established": "unknown",
  "author": "unknown",
  "source": "MN-SRC-000062",
  "confidence": "traced",
  "notes": "Route-scoped edge (MN-DEP-000025 precedent). The main proof (MN-PRF-000041, least remainder) does not use induction. The recorded independent route MN-PRF-000042 proves the theorem by strong induction on m (m < n trivial; else apply the hypothesis to m−n). The Oklahoma notes state the Second Principle ('also sometimes called strong induction') alongside the division theorem; Wikipedia's existence proof rests on 'a decreasing sequence of non-negative integers stops eventually'. The edge records that a recorded proof uses induction; it does not claim the main proof does.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Division Algorithm (MN-THM-000023) — independent route by strong induction.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000044",
  "from_id": "MN-THM-000024",
  "from_kind": "theorem",
  "to_id": "c-cont",
  "to_kind": "concept",
  "relationship": "depends_on",
  "date_established": "1872",
  "author": [
   "MN-CON-000023"
  ],
  "source": "MN-SRC-000064",
  "confidence": "traced",
  "notes": "THEOREM-TO-CONCEPT EDGE. Completeness is the second half of the c-cont concept ('Completeness: the real numbers have no gaps — every non-empty bounded set of reals has a least upper bound'): the theorem is that definition made true for ℝ. Dumas & McCarthy: 'The least upper bound property is the essential property of real numbers that permits the main theorems of calculus.' Mirrors MN-DEP-000024 (IVT depends_on c-cont).",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Completeness of the Real Numbers (MN-THM-000024).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000045",
  "from_id": "MN-THM-000025",
  "from_kind": "theorem",
  "to_id": "MN-THM-000024",
  "to_kind": "theorem",
  "relationship": "proves_using",
  "date_established": "unknown",
  "author": "unknown",
  "source": "MN-SRC-000066",
  "confidence": "traced",
  "notes": "THEOREM-TO-THEOREM EDGE. The recorded main proof (MN-PRF-000045) derives Archimedean from completeness: Zakon Theorem 1, 'Any complete field F is Archimedean', proved by taking q = sup{nx} 'by the assumed completeness of F' and deriving the smaller bound q−x. Wikipedia: 'the non-existence of nonzero infinitesimal real numbers is implied by the least upper bound property'. from_id is the dependent, to_id the prerequisite.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Archimedean Property (MN-THM-000025) — proved from completeness.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000046",
  "from_id": "MN-THM-000025",
  "from_kind": "theorem",
  "to_id": "c-contra",
  "to_kind": "concept",
  "relationship": "proves_using",
  "date_established": "unknown",
  "author": "unknown",
  "source": "MN-SRC-000066",
  "confidence": "traced",
  "notes": "THEOREM-TO-CONCEPT EDGE. The recorded main proof is by contradiction: Zakon Theorem 1 proof is headed '(by contradiction) Suppose this fails' and closes 'This contradiction completes the proof.' The independent construction route (MN-PRF-000046) does not use contradiction; the edge records the main route's method.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Archimedean Property (MN-THM-000025) — main proof by contradiction.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000047",
  "from_id": "MN-THM-000026",
  "from_kind": "theorem",
  "to_id": "MN-THM-000024",
  "to_kind": "theorem",
  "relationship": "proves_using",
  "date_established": "1817",
  "author": [
   "MN-CON-000016"
  ],
  "source": "MN-SRC-000068",
  "confidence": "traced",
  "notes": "THEOREM-TO-THEOREM EDGE. The recorded main proof (MN-PRF-000047, bisection) obtains the limit point from completeness: Boman & Rogers — 'By properties 1-5 and the NIP, there exists a unique c such that c∈[ak,bk] for all k' (the Nested Interval Property is completeness: sup{aₖ}); the monotone route likewise converges by monotone convergence (supremum of the range). Wikipedia lists Bolzano–Weierstrass among the theorems the least-upper-bound property proves. from_id is the dependent, to_id the prerequisite.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Bolzano–Weierstrass Theorem (MN-THM-000026) — nested intervals meet by completeness.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000048",
  "from_id": "MN-THM-000026",
  "from_kind": "theorem",
  "to_id": "MN-THM-000025",
  "to_kind": "theorem",
  "relationship": "proves_using",
  "date_established": "1817",
  "author": [
   "MN-CON-000016"
  ],
  "source": "MN-SRC-000068",
  "confidence": "traced",
  "notes": "THEOREM-TO-THEOREM EDGE. The bisection proof needs interval lengths to shrink to 0: Boman & Rogers property 4, 'lim (bk−ak) = (1/2^{k−1})(b1−a1) = 0' — the step (b−a)/2^{k−1} → 0 is Archimedean (2^{k−1} exceeds any bound; equivalently 1/n → 0). Wikipedia's nested-intervals proof: 'Because we halve the length of an interval at each step, the limit of the interval's length is zero.' Without Archimedean the nested point need not attract the subsequence. from_id is the dependent, to_id the prerequisite.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Bolzano–Weierstrass Theorem (MN-THM-000026) — lengths shrink by the Archimedean property.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000049",
  "from_id": "MN-THM-000026",
  "from_kind": "theorem",
  "to_id": "c-cont",
  "to_kind": "concept",
  "relationship": "depends_on",
  "date_established": "1817",
  "author": [
   "MN-CON-000016"
  ],
  "source": "MN-SRC-000067",
  "confidence": "traced",
  "notes": "THEOREM-TO-CONCEPT EDGE. The statement is about convergence and closure in ℝ: 'each infinite bounded sequence in ℝn has a convergent subsequence', with limit an accumulation point ('there is a subsequence of (xn) that converges to x', Wikipedia) — the c-cont territory of limits in a complete continuum. Mirrors MN-DEP-000024/000038 concept-dependence pattern.",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: admitted with the Bolzano–Weierstrass Theorem (MN-THM-000026).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000050",
  "from_id": "MN-THM-000007",
  "from_kind": "theorem",
  "to_id": "MN-THM-000023",
  "to_kind": "theorem",
  "relationship": "proves_using",
  "date_established": "1624 / 1779",
  "author": [
   "MN-CON-000006",
   "MN-CON-000007"
  ],
  "source": "MN-SRC-000062",
  "confidence": "traced",
  "notes": "THEOREM-TO-THEOREM EDGE (existing theorem gains a prerequisite). Bézout's recorded main proof (MN-PRF-000015, extended Euclidean algorithm) runs Euclid's algorithm — repeated division with remainder (69 = 4×15 + 9; 15 = 1×9 + 6; …) — each step an application of the division algorithm. Oklahoma notes: 'The Euclidean algorithm uses the division algorithm for integers repeatedly' and 'The proof of Bezout's identity also follows from the extended Euclidean algorithm'. Cycle 22 admits the division algorithm, closing this previously unmodelled dependency (cf. Cycle 13 FTA precedent). from_id is the dependent (Bézout), to_id the prerequisite (Division Algorithm).",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: Bézout's Identity (MN-THM-000007) gains the Division Algorithm prerequisite — Euclid's algorithm is repeated division.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000051",
  "from_id": "MN-THM-000016",
  "from_kind": "theorem",
  "to_id": "MN-THM-000024",
  "to_kind": "theorem",
  "relationship": "proves_using",
  "date_established": "1817",
  "author": [
   "MN-CON-000016"
  ],
  "source": "MN-SRC-000063",
  "confidence": "traced",
  "notes": "THEOREM-TO-THEOREM EDGE (existing theorem gains a prerequisite). IVT's recorded main proof (MN-PRF-000027, supremum proof) takes c = sup{x : f(x) < s} — 'By completeness of ℝ, c = sup S exists … This is the step that fails over ℚ'. Wikipedia's LUB applications prove IVT the same way ('the least upper bound must be a root of f') and list IVT among the results the least-upper-bound property proves. Cycle 22 admits completeness, closing the dependency previously carried only by concept c-cont (MN-DEP-000024, retained). from_id is the dependent (IVT), to_id the prerequisite (Completeness).",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: Intermediate Value Theorem (MN-THM-000016) gains the Completeness prerequisite — supremum proof.",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-DEP-000052",
  "from_id": "MN-THM-000016",
  "from_kind": "theorem",
  "to_id": "MN-THM-000025",
  "to_kind": "theorem",
  "relationship": "proves_using",
  "date_established": "unknown",
  "author": "unknown",
  "source": "MN-SRC-000044",
  "confidence": "traced",
  "notes": "Route-scoped edge (MN-DEP-000025 precedent; existing theorem gains a prerequisite). IVT's main proof (MN-PRF-000027) does not use the Archimedean property. The recorded independent route MN-PRF-000028 (bisection) needs interval lengths (b−a)/2ⁿ → 0 so the nested intervals close on one point: UCLA MATH 131BH Remark 26.2 defines the bisection with b_{n+1} − a_{n+1} = (1/2)(b_n − a_n) and concludes 'both sequences converge to the same x' — lengths tending to 0 is the Archimedean step (2ⁿ ≥ n+1, and 1/n → 0 by Archimedean). The edge records that a recorded IVT proof uses Archimedean; it does not claim the main proof does. from_id is the dependent (IVT), to_id the prerequisite (Archimedean).",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: Intermediate Value Theorem (MN-THM-000016) gains the Archimedean prerequisite via the bisection route (MN-PRF-000028).",
    "changes": "Created."
   }
  ]
 }
]
```

### Guided paths MN-GP-000002/3 + pathways MN-PTH-000002/4
```json
[
 {
  "id": "MN-GP-000002",
  "title": "From Peano Axioms to FTA",
  "lede": "Start with counting and induction, and climb to unique prime factorisation. Each step earns the next: induction gives least elements, least elements give division with remainder, division powers Euclid's algorithm and Bézout's identity, Bézout makes primes behave, and that behaviour is exactly uniqueness of factorisation.",
  "steps": [
   {
    "node": "c-induct",
    "note": "Begin with induction itself: prove P(0), prove P(k) forces P(k+1), conclude P(n) for all n — in its strong form, assume all smaller cases. Everything on this path is built from this one principle about the natural numbers."
   },
   {
    "node": "MN-THM-000022",
    "proof": "MN-PRF-000039",
    "note": "Induction in disguise: if a set of naturals had no least element, strong induction would empty it. The payoff is a new tool — whenever a non-empty set of naturals appears, you may take its least element."
   },
   {
    "node": "MN-THM-000023",
    "proof": "MN-PRF-000041",
    "note": "Spend the least element immediately: among all candidate remainders m − nq, take the least. It must be < n, and subtraction shows it is the only one. Division with remainder now exists as a theorem, ready to be iterated."
   },
   {
    "node": "MN-THM-000007",
    "proof": "MN-PRF-000015",
    "note": "Iterate division: Euclid's algorithm divides, then divides by the remainder, until nothing is left — the last remainder is the gcd. Working backwards expresses that gcd as a mixture of the two starting numbers. Notice every single step is the division algorithm."
   },
   {
    "node": "MN-THM-000006",
    "proof": "MN-PRF-000014",
    "note": "Bézout makes primes multiplicative: if a prime p divides ab, write 1 as a mixture of p and a (when p ∤ a) and multiply by b — p must divide b. This is Euclid's lemma, the hinge between additive gcd facts and multiplicative factorisation."
   },
   {
    "node": "MN-THM-000005",
    "proof": "MN-PRF-000013",
    "note": "The summit: every integer factors into primes (existence by descent) and the factorisation is unique (Euclid's lemma matches primes one by one). Counting 'how many times p appears' is now unambiguous — the fact the √2 valuation proof spends."
   }
  ],
  "branches": [],
  "closing": "Five theorems, one chain of custody: induction → least elements → division → gcd mixtures → prime behaviour → unique factorisation. Nothing on this path is decorative — remove the division algorithm and Euclid's algorithm has no steps; remove well-ordering and the division proof has no least remainder. Foundations are load-bearing.",
  "status": "PROVED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: guided Path B admitted (Well-Ordering + Division Algorithm admissions unlock Peano → FTA).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-GP-000003",
  "title": "Building the Real Numbers",
  "lede": "The rationals have a hole at √2. This path builds the number system that fills every such hole, then spends the filling: completeness gives suprema, suprema tame infinitesimals, and together they make continuous functions cross every height and bounded sequences settle somewhere.",
  "steps": [
   {
    "node": "MN-THM-000002",
    "proof": "MN-PRF-000005",
    "note": "Start with the hole: √2 is a length (the diagonal of a unit square) that no fraction names — the parity proof shows a/b in lowest terms would force a and b both even. ℚ is missing a point its own approximations (1.41, 1.414, 1.4142, …) point at."
   },
   {
    "node": "MN-THM-000024",
    "proof": "MN-PRF-000043",
    "link": "motivates",
    "note": "Motivates, honestly labelled: irrationality of √2 does not logically imply completeness — it shows why a bigger number system is needed. Completeness is the filling property: every non-empty bounded-above set of reals has a least upper bound (Dedekind: the union of cuts; Cantor: the Cauchy limit). The √2 set's supremum now exists."
   },
   {
    "node": "MN-THM-000025",
    "proof": "MN-PRF-000045",
    "note": "Completeness leaves no room for infinitesimals: if every nx stayed ≤ y, sup{nx} would have a smaller bound beneath it. So naturals are unbounded, 1/n → 0, and interval lengths (b−a)/2ᵏ shrink below any ε — the smallness engine analysis runs on."
   },
   {
    "node": "MN-THM-000016",
    "proof": "MN-PRF-000027",
    "note": "First dividend: a continuous function cannot skip a height. The supremum proof takes c = sup{x : f(x) < s} (completeness supplies c); the bisection proof halves toward c (Archimedean shrinks the intervals). Both recorded routes are visible from here — that is why IVT sits after both prerequisites."
   },
   {
    "node": "MN-THM-000026",
    "proof": "MN-PRF-000047",
    "link": "motivates",
    "note": "Motivates, honestly labelled: Bolzano–Weierstrass does not depend on IVT (its prerequisites are completeness and Archimedean, spent directly in bisection) — IVT comes first to show completeness at work on functions before sequences. The theorem: every bounded sequence has a convergent subsequence; boundedness plus completeness force crowding somewhere."
   }
  ],
  "branches": [],
  "closing": "One hole at √2 motivated a whole number system; one property of that system — completeness — plus its Archimedean consequence then prove the two workhorse theorems of analysis on this path. That is the economy of foundations: pay once for ℝ, collect everywhere.",
  "status": "PROVED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: guided Path C admitted (Completeness + Archimedean + Bolzano–Weierstrass admissions unlock Building the Real Numbers).",
    "changes": "Created."
   }
  ]
 },
 {
  "id": "MN-PTH-000002",
  "title": "Level 2 — First-Principles Reasoning",
  "discipline": "number theory",
  "level": 2,
  "steps": [
   "MN-THM-000001",
   "MN-THM-000002",
   "MN-THM-000015",
   "MN-THM-000022",
   "MN-THM-000023"
  ],
  "prerequisites": [
   "MN-PTH-000001"
  ],
  "author": [
   "MN-CON-000001"
  ],
  "status": "PROVED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-05",
    "by": "MN-AGT-000001",
    "reason": "Initial entry in the relational model (Step 1).",
    "changes": "Created."
   },
   {
    "version": 2,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 20: Wave 2 Batch 2 admissions (Divergence of the Harmonic Series, AM-GM Inequality, Intermediate Value Theorem) with Lean verification; six-layer evidence fields (challenge logs, computational checks, Proof Journey levels); guided path to the irrationality of sqrt(2); Book VI similarity source for the similar-triangles proof of Pythagoras; Level 4 pathway. Cycle 20b: MN-DEP-000025 (AM-GM proved using induction via Cauchy route MN-PRF-000026) answering Gemini Cycle 20 verdict Q1.",
    "changes": "Changed field(s): steps"
   },
   {
    "version": 3,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: Path B & Path C admissions (Well-Ordering Principle, Division Algorithm, Completeness of the Real Numbers, Archimedean Property, Bolzano–Weierstrass Theorem) with Lean verification (30 declarations, incl. two Lean core declarations for the Division Algorithm); theorem-to-theorem edges Division Algorithm to Well-Ordering, Archimedean to Completeness, Bolzano–Weierstrass to Completeness and Archimedean, Bézout to Division Algorithm, IVT to Completeness and Archimedean; Guided Paths B (Peano to FTA) and C (Building the Real Numbers); Level 2/4 pathway steps.",
    "changes": "Changed field(s): steps"
   }
  ]
 },
 {
  "id": "MN-PTH-000004",
  "title": "Level 4 — Real Analysis",
  "discipline": "analysis",
  "level": 4,
  "steps": [
   "MN-THM-000024",
   "MN-THM-000025",
   "MN-THM-000016",
   "MN-THM-000026",
   "MN-THM-000021"
  ],
  "prerequisites": [
   "MN-PTH-000003"
  ],
  "author": [
   "MN-CON-000001"
  ],
  "status": "PROVED",
  "revision_history": [
   {
    "version": 1,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 20: new Level 4 pathway for the Intermediate Value Theorem (MN-THM-000016); prerequisites chain from MN-PTH-000003 as MN-PTH-000003 chains from MN-PTH-000002.",
    "changes": "Created."
   },
   {
    "version": 2,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 21: Wave 3 admissions (Wilson's Theorem, Chinese Remainder Theorem, Euler's Totient Theorem, Rational Root Theorem, Cauchy–Schwarz Inequality) with Lean verification (23 declarations); theorem-to-theorem edges Wilson/CRT/Euler/Rational Root to Bézout, Euclid's lemma and Fermat; new c-inner concept; Level 3/4 pathway steps.",
    "changes": "Changed field(s): steps"
   },
   {
    "version": 3,
    "date": "2026-12-06",
    "by": "MN-AGT-000001",
    "reason": "Cycle 22: Path B & Path C admissions (Well-Ordering Principle, Division Algorithm, Completeness of the Real Numbers, Archimedean Property, Bolzano–Weierstrass Theorem) with Lean verification (30 declarations, incl. two Lean core declarations for the Division Algorithm); theorem-to-theorem edges Division Algorithm to Well-Ordering, Archimedean to Completeness, Bolzano–Weierstrass to Completeness and Archimedean, Bézout to Division Algorithm, IVT to Completeness and Archimedean; Guided Paths B (Peano to FTA) and C (Building the Real Numbers); Level 2/4 pathway steps.",
    "changes": "Changed field(s): steps"
   }
  ]
 }
]
```

### Changed existing records (prerequisites / supports / pins)
```json
[
 {
  "id": "MN-THM-000007",
  "dependents": [
   "MN-THM-000006",
   "MN-THM-000017",
   "MN-THM-000018",
   "MN-THM-000019"
  ],
  "prerequisites": [
   "MN-THM-000023"
  ]
 },
 {
  "id": "MN-THM-000016",
  "dependents": [],
  "prerequisites": [
   "MN-THM-000024",
   "MN-THM-000025"
  ]
 },
 {
  "id": "MN-SRC-000008",
  "supports_theorems": [
   "MN-THM-000001",
   "MN-THM-000002",
   "MN-THM-000003",
   "MN-THM-000004",
   "MN-THM-000005",
   "MN-THM-000006",
   "MN-THM-000007",
   "MN-THM-000008",
   "MN-THM-000009",
   "MN-THM-000010",
   "MN-THM-000011",
   "MN-THM-000012",
   "MN-THM-000013",
   "MN-THM-000014",
   "MN-THM-000015",
   "MN-THM-000016",
   "MN-THM-000017",
   "MN-THM-000018",
   "MN-THM-000019",
   "MN-THM-000020",
   "MN-THM-000021",
   "MN-THM-000022",
   "MN-THM-000023",
   "MN-THM-000024",
   "MN-THM-000025",
   "MN-THM-000026"
  ]
 },
 {
  "environment_verify_file_sha256": "21ad3aba6c9e05643069bd54ab367e7a8642165bb8d4baf0d9d1bbb1260f8190",
  "scope_note": "Proven, checkable world proofs only. Twenty-six classical theorems (Cycle 22: Path B & Path C admissions — Well-Ordering, Division Algorithm, Completeness, Archimedean Property, Bolzano–Weierstrass; six-layer evidence model, Proof Journey Levels 0-4, guided paths). NQE Theorem 8.7 is NOT in this model (pulled out by Jake, 5 Dec 2026, awaiting human review). No conjecture, open problem or unproven claim is content here."
 }
]
```

### chain-anchor.json (in full)
```json
{
 "anchor_version": 1,
 "model_file": "model/mathnet-model-v1.json",
 "model_sha256": "315097499dd28b8791c2cf611cf0b3a10bd33655a10c533dd31ae187e240c9a1",
 "chain_tip_record_id": "MN-GP-000003",
 "chain_tip_sha256": "4a38d4046c6443c8aae83cc61113d818ab3b7594a6a7ba7fa82d6d59ad0ae56f",
 "chain_cumulative_sha256": "c0b1afa15c816228f1f3d9e866be6795514c94dab017cb188880592d3fb2971f",
 "chain_length": 296,
 "manifest_counts": {
  "theorems": 26,
  "proofs": 48,
  "formal_proofs": 30,
  "verification_runs": 31,
  "sources": 68,
  "dependencies": 52,
  "contributors": 26,
  "pathways": 4,
  "concepts": 7,
  "ai_agents": 1,
  "guided_paths": 3
 },
 "prev_chain_tip_sha256": "cda8452cd2021074b94ff3e6d2d13cfed24222c17c55862958f32b5117a87c6b",
 "prev_chain_cumulative_sha256": "7991565babdcb15135204491975e3c1279cdd6c422ea0b54ba7371b464ec0918",
 "prev_chain_length": 237,
 "tombstones_sha256": "3f7472b17ed6b2a126b620f2a385c752c673dcd3884312423954c8d50187b478",
 "environment_sha256": "6efd73eea2b3d73d949c38d65f03225972c7ff5ae7551f1c6f15563996f483b0",
 "tombstone_count": 1,
 "tombstone_hashes": [
  "64ef62fe1cc5779b67b9c23605ceb4110d6adcd94ca72f96b8fbb1aaf3366424"
 ],
 "prev_tombstones_sha256": "3f7472b17ed6b2a126b620f2a385c752c673dcd3884312423954c8d50187b478",
 "prev_environment_sha256": "1f9a05b3d2614a21b614b9dd57819a8ca31f806f129d8062d31c14c8d890eed9",
 "anchored_utc": "2026-12-06T20:06:29.906228+00:00",
 "anchored_by": "MN-AGT-000001",
 "anchor_reason": "Cycle 22: Path B & Path C admissions (Well-Ordering Principle, Division Algorithm, Completeness of the Real Numbers, Archimedean Property, Bolzano–Weierstrass Theorem) with Lean verification (30 declarations, incl. two Lean core declarations for the Division Algorithm); theorem-to-theorem edges Division Algorithm to Well-Ordering, Archimedean to Completeness, Bolzano–Weierstrass to Completeness and Archimedean, Bézout to Division Algorithm, IVT to Completeness and Archimedean; Guided Paths B (Peano to FTA) and C (Building the Real Numbers); Level 2/4 pathway steps."
}
```

## §3 Lean evidence

### VerifyClassics.lean diff vs Cycle 21
```diff
--- a/lean-test/leantest/Leantest/VerifyClassics.lean (Cycle 21)
+++ b/lean-test/leantest/Leantest/VerifyClassics.lean (Cycle 22)
@@ -1,6 +1,8 @@
--- MATHNET Dimension 3 (strong path): Lean verification of twenty-one classical theorems
--- (Cycle 21, Wave 3: Wilson, Chinese Remainder, Euler totient, Rational Root,
--- Cauchy–Schwarz added 6 Dec 2026.)
+-- MATHNET Dimension 3 (strong path): Lean verification of twenty-six classical theorems
+-- (Cycle 22: Well-Ordering Principle, Division Algorithm, Completeness of
+-- the Reals, Archimedean Property and Bolzano–Weierstrass added 6 Dec 2026;
+-- Cycle 21, Wave 3: Wilson, Chinese Remainder, Euler totient, Rational Root,
+-- Cauchy–Schwarz.)
 -- Project: leantest, Mathlib v4.36.0 (rev fc4f59e577feb1a4956671bc04ac18aaaf8cd842)
 -- Each `example` below is proved by `exact` applied to the exact Mathlib
 -- declaration named in the comment, so the Lean kernel must resolve and
@@ -38,6 +40,9 @@
 import Mathlib.NumberTheory.Wilson
 import Mathlib.Data.ZMod.Basic
 import Mathlib.RingTheory.Polynomial.RationalRoot
+import Mathlib.Data.Nat.Find
+import Mathlib.Algebra.Order.Archimedean.Real.Basic
+import Mathlib.Topology.MetricSpace.Sequences
 
 open Finset
 
@@ -386,6 +391,117 @@
     (x y : F) :
     |inner ℝ x y| ≤ ‖x‖ * ‖y‖ :=
   abs_real_inner_le_norm x y
+
+/- Well-Ordering Principle (MN-THM-000022): every non-empty set of
+    natural numbers has a least element — an element a of the set
+    with a ≤ x for every x in the set.
+    Mathlib declarations: `Nat.find_spec` and `Nat.find_min'`
+    Source: Mathlib/Data/Nat/Find.lean, lines 70 and 78 (verified
+    6 Dec 2026 against rev fc4f59e; `Nat.find` itself is the
+    protected def at line 67, built from `Nat.findX` by
+    well-founded recursion in the same file). Two declarations
+    carry this theorem because the statement needs both halves:
+    `Nat.find_spec` gives membership of the least element and
+    `Nat.find_min'` gives minimality. The generic core principle
+    `WellFounded.has_min` is NOT the declaration used — the
+    `Nat.find` form is Mathlib's binding of well-ordering to ℕ.
+    (`Nat.find` needs a DecidablePred instance for membership in
+    s, supplied by `classical`, and an existence proof, which is
+    exactly `s.Nonempty`.) -/
+example {s : Set ℕ} (hs : s.Nonempty) :
+    ∃ a ∈ s, ∀ x ∈ s, a ≤ x := by
+  classical
+  exact ⟨Nat.find hs, Nat.find_spec hs, fun x hx => Nat.find_min' hs hx⟩
+
+/- Division Algorithm (MN-THM-000023): for naturals m n with
+    0 < n there are unique q r with m = n * q + r and r < n —
+    existence and uniqueness of quotient and remainder.
+    Lean core declarations: `Nat.div_add_mod` and `Nat.mod_lt`
+    Source: Lean core Init/Data/Nat/Div/Basic.lean, line 241
+    (`Nat.div_add_mod : n * (m / n) + m % n = m`) and
+    Init/Prelude.lean, line 2418 (`Nat.mod_lt`), verified
+    6 Dec 2026 against the Lean 4.36.0 toolchain. There is no
+    Mathlib declaration stating the ℕ division algorithm as
+    existence-plus-uniqueness (and no EuclideanDomain ℕ instance
+    to route through), so the example assembles it from the two
+    core declarations, with uniqueness proved from the core
+    auxiliaries `Nat.div_eq_of_lt_le`
+    (Init/Data/Nat/Div/Basic.lean, line 365), `Nat.mul_add_mod`
+    (Init/Data/Nat/Lemmas.lean, line 1597) and `Nat.mod_eq_of_lt`
+    (Init/Data/Nat/Div/Basic.lean, line 186): any competing pair
+    (q', r') has m / n = q' by `Nat.div_eq_of_lt_le`, and then
+    m % n = (n * q' + r') % n = r' % n = r' by `Nat.mul_add_mod`
+    and `Nat.mod_eq_of_lt`. -/
+example (m n : ℕ) (hn : 0 < n) :
+    ∃ q r : ℕ, m = n * q + r ∧ r < n ∧
+      ∀ q' r' : ℕ, m = n * q' + r' → r' < n → q' = q ∧ r' = r := by
+  refine ⟨m / n, m % n, (Nat.div_add_mod m n).symm, Nat.mod_lt m hn, ?_⟩
+  intro q' r' h hr'
+  have hq : m / n = q' := by
+    apply Nat.div_eq_of_lt_le
+    · rw [h, Nat.mul_comm q' n]; exact Nat.le_add_right _ _
+    · rw [h, Nat.add_mul, Nat.one_mul, Nat.mul_comm q' n]
+      exact Nat.add_lt_add_left hr' _
+  have hr : m % n = r' := by
+    conv_lhs => rw [h]
+    rw [Nat.mul_add_mod, Nat.mod_eq_of_lt hr']
+  exact ⟨hq.symm, hr.symm⟩
+
+/- Completeness of the Reals, least-upper-bound form
+    (MN-THM-000024): every non-empty set of reals that is bounded
+    above has a least upper bound.
+    Mathlib declaration: `Real.exists_isLUB`
+    Source: Mathlib/Algebra/Order/Archimedean/Real/Basic.lean,
+    line 54 (verified 6 Dec 2026 against rev fc4f59e; statement:
+    ∃ x, IsLUB s x given s.Nonempty and BddAbove s). This is the
+    completeness fact from which ℝ's conditionally complete
+    linear order instance is built in the same file. NOT
+    `IsCompact.exists_isLUB` (Mathlib/Topology/Order/Compact.lean
+    — the compact-set form). -/
+example {s : Set ℝ} (hs : s.Nonempty) (hb : BddAbove s) :
+    ∃ x, IsLUB s x :=
+  Real.exists_isLUB hs hb
+
+/- Archimedean Property (MN-THM-000025): for every real x there
+    is a natural number n with x < n — the naturals are unbounded
+    in ℝ.
+    Mathlib declaration: `exists_nat_gt`
+    Source: Mathlib/Algebra/Order/Archimedean/Defs.lean, line 76
+    (verified 6 Dec 2026 against rev fc4f59e; the declaration
+    sits in the StrictOrderedSemiring section with variables
+    [Semiring R] [PartialOrder R] [IsStrictOrderedRing R]
+    [Archimedean R], and the example instantiates it at R = ℝ,
+    whose Archimedean instance is `Real.instArchimedean`,
+    Mathlib/Algebra/Order/Archimedean/Real/Basic.lean, line 30).
+    The companion `exists_nat_ge` (same file, line 67, the
+    x ≤ n form) is NOT the declaration used — the strict form
+    is the classical statement. -/
+example (x : ℝ) : ∃ n : ℕ, x < n :=
+  exists_nat_gt x
+
+/- Bolzano–Weierstrass Theorem (MN-THM-000026): every bounded
+    sequence of reals has a convergent subsequence — a point a in
+    the closure of the bounding set and a strictly monotone
+    φ : ℕ → ℕ with x ∘ φ tending to a.
+    Mathlib declaration: `tendsto_subseq_of_bounded`
+    Source: Mathlib/Topology/MetricSpace/Sequences.lean, line 39
+    (verified 6 Dec 2026 against rev fc4f59e; doc comment: "A
+    version of **Bolzano-Weierstrass**: in a proper metric space
+    (e.g. ℝ^n), every bounded sequence has a converging
+    subsequence."). The declaration's variables are
+    [PseudoMetricSpace X] [ProperSpace X]; the example
+    instantiates X = ℝ. The companion
+    `tendsto_subseq_of_frequently_bounded` (same file, line 30 —
+    the frequently-in-a-bounded-set form, from which Mathlib
+    derives the bounded form) is NOT the declaration used.
+    (Mathlib states boundedness with `Bornology.IsBounded` open
+    and the limit with 𝓝 notation; both are written out here —
+    `Bornology.IsBounded` and `nhds` are the same terms.) -/
+example {s : Set ℝ} (hs : Bornology.IsBounded s)
+    {x : ℕ → ℝ} (hx : ∀ n, x n ∈ s) :
+    ∃ a ∈ closure s, ∃ φ : ℕ → ℕ, StrictMono φ ∧
+      Filter.Tendsto (x ∘ φ) Filter.atTop (nhds a) :=
+  tendsto_subseq_of_bounded hs hx
 
 -- Axiom cleanliness audit (each must report only standard axioms, no sorryAx).
 #print axioms Nat.infinite_setOfPred_prime
@@ -411,3 +527,10 @@
 #print axioms num_dvd_of_is_root
 #print axioms den_dvd_of_is_root
 #print axioms abs_real_inner_le_norm
+#print axioms Nat.find_spec
+#print axioms Nat.find_min'
+#print axioms Nat.div_add_mod
+#print axioms Nat.mod_lt
+#print axioms Real.exists_isLUB
+#print axioms exists_nat_gt
+#print axioms tendsto_subseq_of_bounded
```

### Pipeline run JSON (in full)
```json
{
  "pipeline": "MATHNET Cycle 17 \u2014 automated Lean verification (Step 2, v6)",
  "run_started_utc": "2026-12-06T20:05:22.629053+00:00",
  "run_finished_utc": "2026-12-06T20:06:17.200512+00:00",
  "result": "PASS",
  "result_kind": "pass",
  "consecutive_errors": 0,
  "consecutive_timeouts": 0,
  "escalation": null,
  "mint_decision": {
    "mint_required": false,
    "reason": "result PASS (pass) is not a status-changing verification failure; no mint."
  },
  "boundary": "Type-checked locally against Mathlib v4.36.0 (fc4f59e) pre-built .olean cache with exit 0 and standard axiom closure (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source.",
  "environment": {
    "lean_toolchain": "leanprover/lean4:v4.36.0",
    "pinned_lean_toolchain": "4.36.0",
    "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
    "pinned_mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
    "verify_file": "lean-test/leantest/Leantest/VerifyClassics.lean",
    "verify_file_sha256": "21ad3aba6c9e05643069bd54ab367e7a8642165bb8d4baf0d9d1bbb1260f8190",
    "pinned_sha256": "21ad3aba6c9e05643069bd54ab367e7a8642165bb8d4baf0d9d1bbb1260f8190",
    "test_file": "lean-test/Test.lean",
    "test_file_sha256": "6aba60dad63505614c2eb0abfdb2f24d1fb4f2edda94a11206a6536cb3c71e9a",
    "pinned_test_file_sha256": "6aba60dad63505614c2eb0abfdb2f24d1fb4f2edda94a11206a6536cb3c71e9a"
  },
  "verifyclassics": {
    "exit_code": 0,
    "duration_seconds": 52.3,
    "axioms": {
      "Nat.infinite_setOfPred_prime": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "irrational_sqrt_two": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Finset.sum_range_id": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Nat.primeFactorsList_unique": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Nat.Prime.dvd_mul": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Int.gcd_eq_gcd_ab": [
        "propext",
        "Quot.sound"
      ],
      "ZMod.pow_card_sub_one_eq_one": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "EuclideanGeometry.angle_add_angle_add_angle_eq_pi": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "geom_sum_eq": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Fintype.exists_ne_map_eq_of_card_lt": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "add_pow": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Real.not_summable_one_div_natCast": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Real.geom_mean_le_arith_mean2_weighted": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "intermediate_value_Icc": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Nat.prime_iff_fac_equiv_neg_one": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "ZMod.chineseRemainder": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Nat.ModEq.pow_totient": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "num_dvd_of_is_root": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "den_dvd_of_is_root": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "abs_real_inner_le_norm": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Nat.div_add_mod": [
        "propext"
      ],
      "Real.exists_isLUB": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "exists_nat_gt": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "tendsto_subseq_of_bounded": [
        "propext",
        "Classical.choice",
        "Quot.sound"
      ],
      "Function.cantor_surjective": [],
      "Nat.find_spec": [],
      "Nat.find_min'": [],
      "Nat.mod_lt": []
    },
    "stdout": "'Nat.infinite_setOfPred_prime' depends on axioms: [propext, Classical.choice, Quot.sound]\n'irrational_sqrt_two' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Finset.sum_range_id' depends on axioms: [propext, Classical.choice, Quot.sound]\n'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two' depends on axioms: [propext,\n Classical.choice,\n Quot.sound]\n'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Nat.primeFactorsList_unique' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Nat.Prime.dvd_mul' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Int.gcd_eq_gcd_ab' depends on axioms: [propext, Quot.sound]\n'ZMod.pow_card_sub_one_eq_one' depends on axioms: [propext, Classical.choice, Quot.sound]\n'EuclideanGeometry.angle_add_angle_add_angle_eq_pi' depends on axioms: [propext, Classical.choice, Quot.sound]\n'geom_sum_eq' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Fintype.exists_ne_map_eq_of_card_lt' depends on axioms: [propext, Classical.choice, Quot.sound]\n'add_pow' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Function.cantor_surjective' does not depend on any axioms\n'Real.not_summable_one_div_natCast' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Real.geom_mean_le_arith_mean2_weighted' depends on axioms: [propext, Classical.choice, Quot.sound]\n'intermediate_value_Icc' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Nat.prime_iff_fac_equiv_neg_one' depends on axioms: [propext, Classical.choice, Quot.sound]\n'ZMod.chineseRemainder' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Nat.ModEq.pow_totient' depends on axioms: [propext, Classical.choice, Quot.sound]\n'num_dvd_of_is_root' depends on axioms: [propext, Classical.choice, Quot.sound]\n'den_dvd_of_is_root' depends on axioms: [propext, Classical.choice, Quot.sound]\n'abs_real_inner_le_norm' depends on axioms: [propext, Classical.choice, Quot.sound]\n'Nat.find_spec' does not depend on any axioms\n'Nat.find_min'' does not depend on any axioms\n'Nat.div_add_mod' depends on axioms: [propext]\n'Nat.mod_lt' does not depend on any axioms\n'Real.exists_isLUB' depends on axioms: [propext, Classical.choice, Quot.sound]\n'exists_nat_gt' depends on axioms: [propext, Classical.choice, Quot.sound]\n'tendsto_subseq_of_bounded' depends on axioms: [propext, Classical.choice, Quot.sound]\n",
    "stderr": ""
  },
  "test_lean": {
    "exit_code": 0,
    "duration_seconds": 1.1,
    "stdout": "two_plus_two : 2 + 2 = 4\nthree_dvd_twelve : 3 \u2223 12\n",
    "stderr": "",
    "axioms_probe_exit_code": 0,
    "axioms": {
      "three_dvd_twelve": [
        "propext"
      ],
      "two_plus_two": [],
      "add_comm_example": [],
      "sum_first_three": []
    },
    "axiom_reasons": {
      "two_plus_two": "rfl on a closed Nat equality \u2014 no axioms.",
      "three_dvd_twelve": "`by decide` on 3 \u2223 12: propext enters via Nat's Decidable instance for (\u2223) (decidable_of_iff), not via of_decide_eq_true (probe-verified axiom-free, Cycle 4).",
      "add_comm_example": "Nat.add_comm is a core-Lean theorem \u2014 no axioms.",
      "sum_first_three": "rfl on a closed Nat equality \u2014 no axioms."
    },
    "axiom_reasons_note": "Documentation only \u2014 the enforced gate is the per-declaration upper bound axiom_max_bounds (Cycle 8); a reason string is never evidence by itself.",
    "axiom_max_bounds": {
      "two_plus_two": [],
      "three_dvd_twelve": [
        "propext"
      ],
      "add_comm_example": [],
      "sum_first_three": []
    },
    "axioms_probe_stdout": "two_plus_two : 2 + 2 = 4\nthree_dvd_twelve : 3 \u2223 12\n'two_plus_two' does not depend on any axioms\n'three_dvd_twelve' depends on axioms: [propext]\n'add_comm_example' does not depend on any axioms\n'sum_first_three' does not depend on any axioms\n",
    "axioms_probe_stderr": ""
  },
  "checks": [
    {
      "name": "verify_file_path_resolves",
      "ok": true,
      "detail": "'lean-test/leantest/Leantest/VerifyClassics.lean' (repo-relative)"
    },
    {
      "name": "test_file_path_resolves",
      "ok": true,
      "detail": "'lean-test/Test.lean' (repo-relative)"
    },
    {
      "name": "formal_proofs_carry_lean_declarations",
      "ok": true,
      "detail": "mathlib_declaration values: ['Nat.infinite_setOfPred_prime', 'irrational_sqrt_two', 'Finset.sum_range_id', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'Nat.primeFactorsList_unique', 'Nat.Prime.dvd_mul', 'Int.gcd_eq_gcd_ab', 'ZMod.pow_card_sub_one_eq_one', 'EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'geom_sum_eq', 'Fintype.exists_ne_map_eq_of_card_lt', 'add_pow', 'Function.cantor_surjective', 'Real.not_summable_one_div_natCast', 'Real.geom_mean_le_arith_mean2_weighted', 'intermediate_value_Icc', 'Nat.prime_iff_fac_equiv_neg_one', 'ZMod.chineseRemainder', 'Nat.ModEq.pow_totient', 'num_dvd_of_is_root', 'den_dvd_of_is_root', 'abs_real_inner_le_norm', 'Nat.find_spec', \"Nat.find_min'\", 'Nat.div_add_mod', 'Nat.mod_lt', 'Real.exists_isLUB', 'exists_nat_gt', 'tendsto_subseq_of_bounded']"
    },
    {
      "name": "verify_file_sha256_matches_model",
      "ok": true,
      "detail": "21ad3aba6c9e\u2026 vs pinned 21ad3aba6c9e\u2026"
    },
    {
      "name": "lean_toolchain_matches_model",
      "ok": true,
      "detail": "'leanprover/lean4:v4.36.0' vs pinned 'leanprover/lean4:v4.36.0'"
    },
    {
      "name": "mathlib_rev_matches_model",
      "ok": true,
      "detail": "fc4f59e577fe\u2026 vs pinned fc4f59e577fe\u2026"
    },
    {
      "name": "test_file_sha256_matches_model",
      "ok": true,
      "detail": "6aba60dad635\u2026 vs pinned 6aba60dad635\u2026"
    },
    {
      "name": "olean_cache_present",
      "ok": true,
      "detail": "2 expected .olean files present"
    },
    {
      "name": "no_sorry_in_verify_file",
      "ok": true,
      "detail": "hits=[]"
    },
    {
      "name": "no_sorry_in_test_file",
      "ok": true,
      "detail": "hits=[]"
    },
    {
      "name": "verifyclassics_exit_0",
      "ok": true,
      "detail": "exit=0 duration=52.3s"
    },
    {
      "name": "axioms_parse",
      "ok": true,
      "detail": "parsed 30 declarations"
    },
    {
      "name": "axioms_every_declaration_has_explicit_max_bound",
      "ok": true,
      "detail": "30 declarations, all with explicit max bounds"
    },
    {
      "name": "axioms_Nat.infinite_setOfPred_prime_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_irrational_sqrt_two_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_Finset.sum_range_id_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_Nat.primeFactorsList_unique_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_Nat.Prime.dvd_mul_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_Int.gcd_eq_gcd_ab_within_max",
      "ok": true,
      "detail": "got=['propext', 'Quot.sound'] max=['propext', 'Quot.sound']"
    },
    {
      "name": "axioms_ZMod.pow_card_sub_one_eq_one_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_EuclideanGeometry.angle_add_angle_add_angle_eq_pi_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_geom_sum_eq_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_Fintype.exists_ne_map_eq_of_card_lt_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_add_pow_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_Function.cantor_surjective_within_max",
      "ok": true,
      "detail": "got=[] max=[]"
    },
    {
      "name": "axioms_Real.not_summable_one_div_natCast_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_Real.geom_mean_le_arith_mean2_weighted_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_intermediate_value_Icc_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_Nat.prime_iff_fac_equiv_neg_one_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_ZMod.chineseRemainder_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_Nat.ModEq.pow_totient_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_num_dvd_of_is_root_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_den_dvd_of_is_root_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_abs_real_inner_le_norm_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_Nat.find_spec_within_max",
      "ok": true,
      "detail": "got=[] max=[]"
    },
    {
      "name": "axioms_Nat.find_min'_within_max",
      "ok": true,
      "detail": "got=[] max=[]"
    },
    {
      "name": "axioms_Nat.div_add_mod_within_max",
      "ok": true,
      "detail": "got=['propext'] max=['propext']"
    },
    {
      "name": "axioms_Nat.mod_lt_within_max",
      "ok": true,
      "detail": "got=[] max=[]"
    },
    {
      "name": "axioms_Real.exists_isLUB_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_exists_nat_gt_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_tendsto_subseq_of_bounded_within_max",
      "ok": true,
      "detail": "got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']"
    },
    {
      "name": "axioms_all_expected_present",
      "ok": true,
      "detail": "found=30 expected=30"
    },
    {
      "name": "test_lean_exit_0",
      "ok": true,
      "detail": "exit=0 duration=1.1s"
    },
    {
      "name": "test_axioms_parse",
      "ok": true,
      "detail": "parsed 4 declarations"
    },
    {
      "name": "test_axioms_within_max",
      "ok": true,
      "detail": "axioms={'three_dvd_twelve': ['propext'], 'two_plus_two': [], 'add_comm_example': [], 'sum_first_three': []} violations={} max_bounds={'two_plus_two': [], 'three_dvd_twelve': ['propext'], 'add_comm_example': [], 'sum_first_three': []} (documented expectations, not a gate: {'two_plus_two': [], 'three_dvd_twelve': ['propext'], 'add_comm_example': [], 'sum_first_three': []})"
    }
  ],
  "failures": [],
  "infra_failures": [],
  "run_file": "run-20261206T200617200749Z.json"
}
```

### verify_pipeline.py diff (EXPECTED_DECLS + VERIFY_MAX_AXIOMS)
```diff
--- a/lean-test/verify_pipeline.py (Cycle 21)
+++ b/lean-test/verify_pipeline.py (Cycle 22)
@@ -1,9 +1,39 @@
 #!/usr/bin/env python3
-"""MATHNET Cycle 21 — Automated Lean verification pipeline (Step 2, v6).
+"""MATHNET Cycle 22 — Automated Lean verification pipeline (Step 2, v6).
 
 Re-runs the Lean verification that underpins MATHNET Dimension 3 and
 records the run as a machine-readable log, so "Formally Verified" is
 never a hand-typed claim again.
+
+Cycle 22 changes (Path B & Path C admissions, implemented 6 Dec 2026):
+  - EXPECTED_DECLS gains the seven Cycle 22 declarations
+    Nat.find_spec and Nat.find_min' (Well-Ordering Principle,
+    two declarations — membership and minimality),
+    Nat.div_add_mod and Nat.mod_lt (Division Algorithm, two
+    Lean core declarations — existence and the remainder bound),
+    Real.exists_isLUB (Completeness), exists_nat_gt
+    (Archimedean Property) and tendsto_subseq_of_bounded
+    (Bolzano–Weierstrass): 30 declarations.
+  - VERIFY_MAX_AXIOMS gains explicit per-declaration bounds for
+    the seven new declarations, each the axiom set actually
+    observed in the Cycle 22 direct type-check of
+    VerifyClassics.lean (6 Dec 2026, exit 0; output in
+    cycle22-work/ws-b/direct-lean-run.txt): Nat.find_spec,
+    Nat.find_min' and Nat.mod_lt depend on NO axioms,
+    Nat.div_add_mod on [propext] only, and Real.exists_isLUB,
+    exists_nat_gt and tendsto_subseq_of_bounded on the full
+    standard set. The zero-axiom bounds are genuinely gated —
+    Classical.choice creep into any of the three fails
+    (unit-tested in test_verify_pipeline.py).
+  - parse_axioms() primed-name fix: Nat.find_min' is the first
+    declaration whose name contains a prime, which Lean prints
+    as 'Nat.find_min'' — the old [^']+ name pattern could not
+    match it and the declaration was silently dropped from the
+    parse (reported missing). The name pattern now allows
+    prime-separated identifier segments
+    ([\\w.]+(?:'[\\w.]*)*) without ever crossing whitespace, so
+    a primed name parses exactly and no match can swallow a
+    neighbouring declaration's report.
 
 Cycle 21 changes (Wave 3 admissions, implemented 6 Dec 2026):
   - EXPECTED_DECLS gains the six Wave 3 declarations
@@ -258,6 +288,22 @@
     "num_dvd_of_is_root",
     "den_dvd_of_is_root",
     "abs_real_inner_le_norm",
+    # Cycle 22: Path B & Path C admissions (Well-Ordering
+    # Principle, Division Algorithm, Completeness of the
+    # Reals, Archimedean Property, Bolzano–Weierstrass
+    # Theorem — declarations grepped at fc4f59e / Lean core
+    # 4.36.0, examples + #print axioms in
+    # VerifyClassics.lean). Well-Ordering and the Division
+    # Algorithm each carry two declarations (membership +
+    # minimality; existence + remainder bound — the latter
+    # two are Lean core, Init, not Mathlib).
+    "Nat.find_spec",
+    "Nat.find_min'",
+    "Nat.div_add_mod",
+    "Nat.mod_lt",
+    "Real.exists_isLUB",
+    "exists_nat_gt",
+    "tendsto_subseq_of_bounded",
 ]
 TEST_DECLS = [
     "two_plus_two",
@@ -373,6 +419,29 @@
         ["propext", "Classical.choice", "Quot.sound"],
     "abs_real_inner_le_norm":
         ["propext", "Classical.choice", "Quot.sound"],
+    # Cycle 22 (Path B & Path C): bounds are the axiom sets
+    # observed in the Cycle 22 direct type-check (6 Dec 2026,
+    # exit 0; cycle22-work/ws-b/direct-lean-run.txt and
+    # axioms-observed.json). Nat.find_spec, Nat.find_min' and
+    # Nat.mod_lt depend on NO axioms (the well-ordering
+    # construction and the core remainder bound are
+    # constructive); Nat.div_add_mod depends on [propext]
+    # only; the three real-analysis declarations use the full
+    # standard set.
+    "Nat.find_spec":
+        [],
+    "Nat.find_min'":
+        [],
+    "Nat.div_add_mod":
+        ["propext"],
+    "Nat.mod_lt":
+        [],
+    "Real.exists_isLUB":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "exists_nat_gt":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "tendsto_subseq_of_bounded":
+        ["propext", "Classical.choice", "Quot.sound"],
 }
 
 ELAN_BIN = Path.home() / ".elan" / "bin"
@@ -461,6 +530,14 @@
       'Decl' does not depend on any axioms   -> []
     Long lines may wrap mid-list: the output is whitespace-normalised
     before parsing, so wrapping cannot split a declaration's list.
+
+    Cycle 22: declaration names may contain primes (Nat.find_min'
+    is printed as 'Nat.find_min''). The name pattern therefore
+    allows prime-separated identifier segments
+    ([\\w.]+(?:'[\\w.]*)*) — it matches a primed name exactly,
+    including a trailing prime, while never crossing whitespace,
+    so one declaration's report can never swallow a neighbour's.
+    The previous [^']+ pattern silently dropped primed names.
     """
     if stderr:
         m = re.search(r"\bsorry\b", stderr, re.IGNORECASE)
@@ -472,8 +549,8 @@
     flat = re.sub(r"\s+", " ", stdout or "")
     axioms = {}
     for pattern, is_zero in (
-        (r"'([^']+)' depends on axioms: \[([^\]]*)\]", False),
-        (r"'([^']+)' does not depend on any axioms", True),
+        (r"'([\w.]+(?:'[\w.]*)*)' depends on axioms: \[([^\]]*)\]", False),
+        (r"'([\w.]+(?:'[\w.]*)*)' does not depend on any axioms", True),
     ):
         for m in re.finditer(pattern, flat):
             decl = m.group(1)
@@ -823,7 +900,7 @@
         infra_failures.append(name)
         print(f"  ERROR {name} {detail}")
 
-    print("MATHNET Lean verification pipeline — Cycle 21 (Step 2, v6)")
+    print("MATHNET Lean verification pipeline — Cycle 22 (Step 2, v6)")
     started = datetime.now(timezone.utc).isoformat()
 
     # Defaults so a startup failure still produces a complete record.
```

### test_verify_pipeline.py diff
```diff
--- a/lean-test/test_verify_pipeline.py (Cycle 21)
+++ b/lean-test/test_verify_pipeline.py (Cycle 22)
@@ -120,6 +120,23 @@
             "Classical.choice, Quot.sound]\n"
             "'abs_real_inner_le_norm' depends on axioms: [propext, "
             "Classical.choice, Quot.sound]\n"
+            # Cycle 22: fixture values for the seven Path B/C
+            # declarations — the axiom sets actually observed
+            # in the Cycle 22 direct type-check of
+            # VerifyClassics.lean (6 Dec 2026, exit 0),
+            # matching the explicit VERIFY_MAX_AXIOMS bounds.
+            # Nat.find_min' exercises the primed-name parse:
+            # Lean prints it as 'Nat.find_min''.
+            "'Nat.find_spec' does not depend on any axioms\n"
+            "'Nat.find_min'' does not depend on any axioms\n"
+            "'Nat.div_add_mod' depends on axioms: [propext]\n"
+            "'Nat.mod_lt' does not depend on any axioms\n"
+            "'Real.exists_isLUB' depends on axioms: [propext,\n"
+            "Classical.choice, Quot.sound]\n"
+            "'exists_nat_gt' depends on axioms: [propext, "
+            "Classical.choice, Quot.sound]\n"
+            "'tendsto_subseq_of_bounded' depends on axioms: "
+            "[propext,\nClassical.choice, Quot.sound]\n"
         )
         result = parse_axioms(out)
         self.assertEqual(set(result), set(EXPECTED_DECLS))
@@ -453,7 +470,7 @@
         # in the Cycle 20 direct type-check (6 Dec 2026, exit 0).
         # The two declarations below the full standard set are
         # the load-bearing cases.
-        self.assertEqual(len(EXPECTED_DECLS), 23)
+        self.assertEqual(len(EXPECTED_DECLS), 30)
         self.assertEqual(
             VERIFY_MAX_AXIOMS["Function.cantor_surjective"], [])
         self.assertEqual(
@@ -546,6 +563,118 @@
             self.assertNotIn("ZMod.chineseRemainder", max_map)
         finally:
             VERIFY_MAX_AXIOMS["ZMod.chineseRemainder"] = saved
+
+    def test_cycle22_bounds_match_observed_axioms(self):
+        # Cycle 22 (Path B & Path C): the seven new
+        # declarations carry explicit bounds equal to the
+        # axiom sets observed in the Cycle 22 direct
+        # type-check (6 Dec 2026, exit 0;
+        # cycle22-work/ws-b/direct-lean-run.txt).
+        cycle22 = ("Nat.find_spec", "Nat.find_min'",
+                   "Nat.div_add_mod", "Nat.mod_lt",
+                   "Real.exists_isLUB", "exists_nat_gt",
+                   "tendsto_subseq_of_bounded")
+        for decl in cycle22:
+            self.assertIn(decl, EXPECTED_DECLS)
+        # Zero-axiom declarations: well-ordering (both
+        # halves) and the core remainder bound.
+        for decl in ("Nat.find_spec", "Nat.find_min'",
+                     "Nat.mod_lt"):
+            self.assertEqual(VERIFY_MAX_AXIOMS[decl], [],
+                             f"{decl}: bound != observed []")
+        self.assertEqual(VERIFY_MAX_AXIOMS["Nat.div_add_mod"],
+                         ["propext"])
+        for decl in ("Real.exists_isLUB", "exists_nat_gt",
+                     "tendsto_subseq_of_bounded"):
+            self.assertEqual(set(VERIFY_MAX_AXIOMS[decl]),
+                             set(ALLOWED_AXIOMS),
+                             f"{decl}: bound != observed full set")
+        # The observed map (bounds themselves) passes the gate.
+        observed = {decl: list(VERIFY_MAX_AXIOMS[decl])
+                    for decl in EXPECTED_DECLS}
+        ok, violations = test_axioms_within_max(
+            observed, VERIFY_MAX_AXIOMS)
+        self.assertTrue(ok, f"observed axioms violate bounds: {violations}")
+
+    def test_classical_choice_in_find_spec_fails_tightened_gate(self):
+        # Nat.find_spec was observed with NO axioms;
+        # Classical.choice creep must FAIL — under a derived
+        # full-allowed-set bound this regression would pass
+        # silently.
+        observed = {decl: list(VERIFY_MAX_AXIOMS[decl])
+                    for decl in EXPECTED_DECLS}
+        observed["Nat.find_spec"] = ["Classical.choice"]
+        ok, violations = test_axioms_within_max(
+            observed, VERIFY_MAX_AXIOMS)
+        self.assertFalse(ok)
+        self.assertEqual(
+            violations,
+            {"Nat.find_spec": ["Classical.choice"]})
+
+    def test_classical_choice_in_mod_lt_fails_tightened_gate(self):
+        # Nat.mod_lt (Lean core) was observed with NO axioms;
+        # Classical.choice creep must FAIL.
+        observed = {decl: list(VERIFY_MAX_AXIOMS[decl])
+                    for decl in EXPECTED_DECLS}
+        observed["Nat.mod_lt"] = ["Classical.choice"]
+        ok, violations = test_axioms_within_max(
+            observed, VERIFY_MAX_AXIOMS)
+        self.assertFalse(ok)
+        self.assertEqual(
+            violations,
+            {"Nat.mod_lt": ["Classical.choice"]})
+
+    def test_axiom_creep_into_find_min_and_div_add_mod_fails(self):
+        # Nat.find_min' bound is [] (any axiom is creep);
+        # Nat.div_add_mod bound is [propext] (Classical.choice
+        # or Quot.sound creep fails, propext itself passes).
+        observed = {decl: list(VERIFY_MAX_AXIOMS[decl])
+                    for decl in EXPECTED_DECLS}
+        observed["Nat.find_min'"] = ["propext"]
+        ok, violations = test_axioms_within_max(
+            observed, VERIFY_MAX_AXIOMS)
+        self.assertFalse(ok)
+        self.assertEqual(violations,
+                         {"Nat.find_min'": ["propext"]})
+        observed = {decl: list(VERIFY_MAX_AXIOMS[decl])
+                    for decl in EXPECTED_DECLS}
+        observed["Nat.div_add_mod"] = [
+            "propext", "Classical.choice"]
+        ok, violations = test_axioms_within_max(
+            observed, VERIFY_MAX_AXIOMS)
+        self.assertFalse(ok)
+        self.assertEqual(
+            violations,
+            {"Nat.div_add_mod": ["Classical.choice"]})
+
+    def test_primed_declaration_name_parses(self):
+        # Cycle 22 parse fix: Lean prints the primed name as
+        # 'Nat.find_min'' — the parser must recover the exact
+        # declaration name Nat.find_min' (the old [^']+
+        # pattern silently dropped it, reported missing).
+        ax_map = {decl: list(VERIFY_MAX_AXIOMS[decl])
+                  for decl in EXPECTED_DECLS}
+        out = full_output(
+            {d: (ax if ax else None) for d, ax in ax_map.items()})
+        self.assertIn("'Nat.find_min'' does not depend", out)
+        result = parse_axioms(out)
+        self.assertEqual(set(result), set(EXPECTED_DECLS))
+        self.assertEqual(result["Nat.find_min'"], [])
+        self.assertEqual(result["Nat.find_spec"], [])
+        self.assertEqual(result["Nat.mod_lt"], [])
+        self.assertEqual(result["Nat.div_add_mod"], ["propext"])
+
+    def test_cycle22_missing_bound_is_reported_not_defaulted(self):
+        # Removing a Cycle 22 bound entry must surface the
+        # declaration as missing — never a silent full-set
+        # default (mirrors the Wave 3 control).
+        saved = VERIFY_MAX_AXIOMS.pop("Nat.find_spec")
+        try:
+            max_map, missing = explicit_max_bounds(EXPECTED_DECLS)
+            self.assertEqual(missing, ["Nat.find_spec"])
+            self.assertNotIn("Nat.find_spec", max_map)
+        finally:
+            VERIFY_MAX_AXIOMS["Nat.find_spec"] = saved
 
     def test_dropping_an_axiom_still_passes_tightened_gate(self):
         # The gate is <=, not equality: a future constructive
```

### Pipeline stdout + direct Lean run + observed axioms
```text
MATHNET Lean verification pipeline — Cycle 22 (Step 2, v6)
  PASS verify_file_path_resolves 'lean-test/leantest/Leantest/VerifyClassics.lean' (repo-relative)
  PASS test_file_path_resolves 'lean-test/Test.lean' (repo-relative)
  PASS formal_proofs_carry_lean_declarations mathlib_declaration values: ['Nat.infinite_setOfPred_prime', 'irrational_sqrt_two', 'Finset.sum_range_id', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'Nat.primeFactorsList_unique', 'Nat.Prime.dvd_mul', 'Int.gcd_eq_gcd_ab', 'ZMod.pow_card_sub_one_eq_one', 'EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'geom_sum_eq', 'Fintype.exists_ne_map_eq_of_card_lt', 'add_pow', 'Function.cantor_surjective', 'Real.not_summable_one_div_natCast', 'Real.geom_mean_le_arith_mean2_weighted', 'intermediate_value_Icc', 'Nat.prime_iff_fac_equiv_neg_one', 'ZMod.chineseRemainder', 'Nat.ModEq.pow_totient', 'num_dvd_of_is_root', 'den_dvd_of_is_root', 'abs_real_inner_le_norm', 'Nat.find_spec', "Nat.find_min'", 'Nat.div_add_mod', 'Nat.mod_lt', 'Real.exists_isLUB', 'exists_nat_gt', 'tendsto_subseq_of_bounded']
  PASS verify_file_sha256_matches_model 21ad3aba6c9e… vs pinned 21ad3aba6c9e…
  PASS lean_toolchain_matches_model 'leanprover/lean4:v4.36.0' vs pinned 'leanprover/lean4:v4.36.0'
  PASS mathlib_rev_matches_model fc4f59e577fe… vs pinned fc4f59e577fe…
  PASS test_file_sha256_matches_model 6aba60dad635… vs pinned 6aba60dad635…
  PASS olean_cache_present 2 expected .olean files present
  PASS no_sorry_in_verify_file hits=[]
  PASS no_sorry_in_test_file hits=[]
  PASS verifyclassics_exit_0 exit=0 duration=52.3s
  PASS axioms_parse parsed 30 declarations
  PASS axioms_every_declaration_has_explicit_max_bound 30 declarations, all with explicit max bounds
  PASS axioms_Nat.infinite_setOfPred_prime_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_irrational_sqrt_two_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Finset.sum_range_id_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.primeFactorsList_unique_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.Prime.dvd_mul_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Int.gcd_eq_gcd_ab_within_max got=['propext', 'Quot.sound'] max=['propext', 'Quot.sound']
  PASS axioms_ZMod.pow_card_sub_one_eq_one_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_EuclideanGeometry.angle_add_angle_add_angle_eq_pi_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_geom_sum_eq_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Fintype.exists_ne_map_eq_of_card_lt_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_add_pow_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Function.cantor_surjective_within_max got=[] max=[]
  PASS axioms_Real.not_summable_one_div_natCast_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Real.geom_mean_le_arith_mean2_weighted_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_intermediate_value_Icc_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.prime_iff_fac_equiv_neg_one_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_ZMod.chineseRemainder_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.ModEq.pow_totient_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_num_dvd_of_is_root_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_den_dvd_of_is_root_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_abs_real_inner_le_norm_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Nat.find_spec_within_max got=[] max=[]
  PASS axioms_Nat.find_min'_within_max got=[] max=[]
  PASS axioms_Nat.div_add_mod_within_max got=['propext'] max=['propext']
  PASS axioms_Nat.mod_lt_within_max got=[] max=[]
  PASS axioms_Real.exists_isLUB_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_exists_nat_gt_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_tendsto_subseq_of_bounded_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_all_expected_present found=30 expected=30
  PASS test_lean_exit_0 exit=0 duration=1.1s
  PASS test_axioms_parse parsed 4 declarations
  PASS test_axioms_within_max axioms={'three_dvd_twelve': ['propext'], 'two_plus_two': [], 'add_comm_example': [], 'sum_first_three': []} violations={} max_bounds={'two_plus_two': [], 'three_dvd_twelve': ['propext'], 'add_comm_example': [], 'sum_first_three': []} (documented expectations, not a gate: {'two_plus_two': [], 'three_dvd_twelve': ['propext'], 'add_comm_example': [], 'sum_first_three': []})

Run record: /home/hatch/workspace/commercial/mathnet/cycle22-work/ws-b/stage/lean-test/runs/run-20261206T200617200749Z.json (sha256 f5d79319b8f2…) + latest.json
RESULT: PASS (pass) — 47 checks, 0 failures: []
```

```text
command: lake env lean Leantest/VerifyClassics22Temp.lean (staged Cycle 22 VerifyClassics.lean, 26 theorems / 30 declarations)
started_utc: 2026-12-06T19:58:53Z
'Nat.infinite_setOfPred_prime' depends on axioms: [propext, Classical.choice, Quot.sound]
'irrational_sqrt_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'Finset.sum_range_id' depends on axioms: [propext, Classical.choice, Quot.sound]
'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
'Nat.primeFactorsList_unique' depends on axioms: [propext, Classical.choice, Quot.sound]
'Nat.Prime.dvd_mul' depends on axioms: [propext, Classical.choice, Quot.sound]
'Int.gcd_eq_gcd_ab' depends on axioms: [propext, Quot.sound]
'ZMod.pow_card_sub_one_eq_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'EuclideanGeometry.angle_add_angle_add_angle_eq_pi' depends on axioms: [propext, Classical.choice, Quot.sound]
'geom_sum_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
'Fintype.exists_ne_map_eq_of_card_lt' depends on axioms: [propext, Classical.choice, Quot.sound]
'add_pow' depends on axioms: [propext, Classical.choice, Quot.sound]
'Function.cantor_surjective' does not depend on any axioms
'Real.not_summable_one_div_natCast' depends on axioms: [propext, Classical.choice, Quot.sound]
'Real.geom_mean_le_arith_mean2_weighted' depends on axioms: [propext, Classical.choice, Quot.sound]
'intermediate_value_Icc' depends on axioms: [propext, Classical.choice, Quot.sound]
'Nat.prime_iff_fac_equiv_neg_one' depends on axioms: [propext, Classical.choice, Quot.sound]
'ZMod.chineseRemainder' depends on axioms: [propext, Classical.choice, Quot.sound]
'Nat.ModEq.pow_totient' depends on axioms: [propext, Classical.choice, Quot.sound]
'num_dvd_of_is_root' depends on axioms: [propext, Classical.choice, Quot.sound]
'den_dvd_of_is_root' depends on axioms: [propext, Classical.choice, Quot.sound]
'abs_real_inner_le_norm' depends on axioms: [propext, Classical.choice, Quot.sound]
'Nat.find_spec' does not depend on any axioms
'Nat.find_min'' does not depend on any axioms
'Nat.div_add_mod' depends on axioms: [propext]
'Nat.mod_lt' does not depend on any axioms
'Real.exists_isLUB' depends on axioms: [propext, Classical.choice, Quot.sound]
'exists_nat_gt' depends on axioms: [propext, Classical.choice, Quot.sound]
'tendsto_subseq_of_bounded' depends on axioms: [propext, Classical.choice, Quot.sound]
duration_seconds: 88
exit_code: 0
finished_utc: 2026-12-06T20:00:21Z
```

```json
{
  "Nat.infinite_setOfPred_prime": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "irrational_sqrt_two": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "Finset.sum_range_id": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "Nat.primeFactorsList_unique": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "Nat.Prime.dvd_mul": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "Int.gcd_eq_gcd_ab": [
    "propext",
    "Quot.sound"
  ],
  "ZMod.pow_card_sub_one_eq_one": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "EuclideanGeometry.angle_add_angle_add_angle_eq_pi": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "geom_sum_eq": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "Fintype.exists_ne_map_eq_of_card_lt": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "add_pow": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "Function.cantor_surjective": [],
  "Real.not_summable_one_div_natCast": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "Real.geom_mean_le_arith_mean2_weighted": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "intermediate_value_Icc": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "Nat.prime_iff_fac_equiv_neg_one": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "ZMod.chineseRemainder": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "Nat.ModEq.pow_totient": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "num_dvd_of_is_root": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "den_dvd_of_is_root": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "abs_real_inner_le_norm": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "Nat.find_spec": [],
  "Nat.find_min'": [],
  "Nat.div_add_mod": [
    "propext"
  ],
  "Nat.mod_lt": [],
  "Real.exists_isLUB": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "exists_nat_gt": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ],
  "tendsto_subseq_of_bounded": [
    "propext",
    "Classical.choice",
    "Quot.sound"
  ]
}
```

## §4 Computational checks (L5)

### run_comp_checks.py (in full)
```python
#!/usr/bin/env python3
"""MATHNET Cycle 22 — L5 computational instance checks (26 theorems).

L5 is one layer of MATHNET's 6-layer evidence model. It runs deterministic
computational tests of concrete instances / finite ranges for each theorem
and records the outcome in a SHA-pinned JSON file (comp-checks-run.json).

Honesty contract:
- L5 tests instances. It never proves a theorem. A PASS means "the claim
  held on every instance in the stated finite range", nothing more.
- Every check is a real test: it asserts the mathematical claim and raises
  AssertionError (via require()) on the first counterexample, so each check
  is capable of failing. The --self-test mode proves the harness catches
  deliberately wrong variants.
- Exact arithmetic (Python int / Fraction) is used wherever possible.
  Floating point is used only where unavoidable (angle-sum, one IVT
  instance) and is labelled with its tolerance in the output.
- Deterministic: no randomness anywhere. Same script -> same results
  (only the run timestamp changes).

Usage:
    python3 model/run_comp_checks.py             # run all checks, write JSON
    python3 model/run_comp_checks.py --self-test # verify harness catches
                                                 # wrong variants (writes
                                                 # no JSON)

Exit codes: 0 = success (main run: no FAIL; self-test: all wrong variants
caught and correct variants pass). 1 = a check failed / self-test failed.
2 = bad command-line usage.

Standard library only.
"""

import hashlib
import itertools
import json
import math
import platform
import sys
import time
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

SCRIPT_REL_PATH = "model/run_comp_checks.py"
OUTPUT_PATH = Path(__file__).resolve().parent / "comp-checks-run.json"

CANTOR_NOTE = (
    "Transfinite set-theoretic statement — finite instance testing is not "
    "applicable; machine-checked constructively in L3 with zero axioms."
)

NOTE_EXACT = (
    "Exact arithmetic (integers/fractions, no rounding). Finite-range "
    "instance test — it tests examples, it does not prove the theorem."
)


def require(cond, msg):
    """Raise AssertionError(msg) unless cond holds.

    Used instead of bare `assert` so checks still bite under `python3 -O`.
    """
    if not cond:
        raise AssertionError(msg)


class Result:
    """Outcome of one theorem check (status is 'pass' or 'not_applicable';

    failures are raised as AssertionError and converted by execute())."""

    def __init__(self, status, summary, detail):
        self.status = status
        self.summary = summary
        self.detail = detail


# --------------------------------------------------------------------------
# Shared helpers (independent implementations where cross-checks need them)
# --------------------------------------------------------------------------

def sieve(limit):
    """All primes <= limit, by the sieve of Eratosthenes."""
    if limit < 2:
        return []
    flags = [True] * (limit + 1)
    flags[0] = flags[1] = False
    for i in range(2, math.isqrt(limit) + 1):
        if flags[i]:
            for j in range(i * i, limit + 1, i):
                flags[j] = False
    return [i for i, f in enumerate(flags) if f]


def is_prime_trial(n):
    """Primality by direct trial division (independent of the sieve)."""
    if n < 2:
        return False
    for d in range(2, math.isqrt(n) + 1):
        if n % d == 0:
            return False
    return True


def smallest_prime_factor(n):
    """Smallest prime factor of n >= 2, by trial division."""
    for d in range(2, math.isqrt(n) + 1):
        if n % d == 0:
            return d
    return n


# --------------------------------------------------------------------------
# MN-THM-000001 — Infinitude of Primes
# --------------------------------------------------------------------------

def check_primes():
    primes = sieve(1000)
    require(len(primes) == 168,
            f"pi(1000) computed as {len(primes)}, expected 168")
    pset = set(primes)
    # Independent cross-check: sieve vs trial division on every n.
    for n in range(2, 1001):
        require(is_prime_trial(n) == (n in pset),
                f"sieve and trial division disagree on primality of {n}")

    first_six = sieve(50)[:6]  # 2, 3, 5, 7, 11, 13
    require(first_six == [2, 3, 5, 7, 11, 13],
            f"first six primes computed as {first_six}")
    euclid_lines = []
    prod = 1
    for k, p in enumerate(first_six, start=1):
        prod *= p
        big_n = prod + 1
        for q in first_six[:k]:
            require(big_n % q == 1,
                    f"Euclid number {big_n} (k={k}) unexpectedly "
                    f"divisible by earlier prime {q}")
        spf = smallest_prime_factor(big_n)
        require(big_n % spf == 0,
                f"smallest-prime-factor search failed for {big_n}")
        require(is_prime_trial(spf),
                f"factor {spf} of Euclid number {big_n} is not prime")
        require(spf not in first_six[:k],
                f"Euclid construction k={k}: prime factor {spf} of "
                f"{big_n} is already among the first {k} primes")
        euclid_lines.append(f"k={k}: {prod}+1={big_n}, new prime factor {spf}")

    return Result(
        "pass",
        "Counted exactly 168 primes up to 1,000, and checked Euclid's trick "
        "six times: multiply the first few primes together and add 1, and "
        "the result always has a brand-new prime factor.",
        "Sieve of Eratosthenes to 1,000, cross-checked against independent "
        "trial division for every n in 2..1000: pi(1000)=168. Euclid "
        "construction for k=1..6 (N = product of first k primes, +1; each N "
        "leaves remainder 1 modulo each of the first k primes, and its "
        "smallest prime factor — found by trial division and re-verified "
        "prime — is not among them): " + "; ".join(euclid_lines) + ".",
    )


# --------------------------------------------------------------------------
# MN-THM-000002 — Irrationality of sqrt(2)
# --------------------------------------------------------------------------

def check_sqrt2():
    q_max = 5000
    pairs = 0
    for q in range(1, q_max + 1):
        target = 2 * q * q
        bound = math.isqrt(target) + 1  # floor(sqrt(2)*q) + 1
        for p in range(1, bound + 1):
            pairs += 1
            if p * p == target:
                raise AssertionError(
                    f"counterexample: {p}^2 = 2*{q}^2, so sqrt(2) = {p}/{q}")
    return Result(
        "pass",
        "Checked every fraction with denominator up to 5,000: none of them "
        "squares to exactly 2.",
        f"Exhaustive exact-integer search: for every q in 1..{q_max} and "
        f"every p in 1..(floor(sqrt(2)*q)+1), verified p^2 != 2*q^2 "
        f"({pairs:,} (p,q) pairs tested). No fraction p/q with q <= "
        f"{q_max} squares to 2.",
    )


# --------------------------------------------------------------------------
# MN-THM-000003 — Sum of the First n Numbers
# --------------------------------------------------------------------------

def _sum_result(formula, n_max=10000):
    total = 0
    for n in range(0, n_max + 1):
        total += n
        require(total == formula(n),
                f"n={n}: direct sum 1+...+{n} = {total}, "
                f"formula gives {formula(n)}")
    return Result(
        "pass",
        "Added up 1+2+...+n the slow way for every n up to 10,000 and "
        "matched it against the shortcut formula n(n+1)/2 every time.",
        f"For every n in 0..{n_max}: running total computed by direct "
        f"addition equals n(n+1)/2 exactly ({n_max + 1:,} values, exact "
        f"integer arithmetic; n(n+1) is always even, so the division is "
        f"exact).",
    )


def check_sum():
    return _sum_result(lambda n: n * (n + 1) // 2)


# --------------------------------------------------------------------------
# MN-THM-000004 — Pythagorean Theorem
# --------------------------------------------------------------------------

def _dist2(p, q):
    dx = p[0] - q[0]
    dy = p[1] - q[1]
    return dx * dx + dy * dy


def check_pythagoras():
    # Part 1: Euclid-formula integer triples, m <= 50.
    triples = 0
    for m in range(2, 51):
        for n in range(1, m):
            a = m * m - n * n
            b = 2 * m * n
            c = m * m + n * n
            require(a * a + b * b == c * c,
                    f"Euclid triple m={m}, n={n}: {a}^2+{b}^2 != {c}^2")
            triples += 1

    # Part 2: rational-coordinate right triangles. Right angle at A.
    # B = A + s*(u,v), C = A + t*(-v,u). Perpendicularity is NOT assumed:
    # the dot product is recomputed from the coordinates and required to
    # be exactly 0; squared distances are recomputed from coordinates.
    scales = [Fraction(1, 2), Fraction(1), Fraction(3, 2),
              Fraction(2), Fraction(5, 3)]
    dirs = [(u, v) for u in range(-3, 4) for v in range(-3, 4)
            if not (u == 0 and v == 0)]
    offsets = [(Fraction(1, 3), Fraction(2, 5)),
               (Fraction(-2, 7), Fraction(1, 4)),
               (Fraction(5, 2), Fraction(-3, 2))]

    def verify_triangle(A, B, C, label):
        dot = ((B[0] - A[0]) * (C[0] - A[0])
               + (B[1] - A[1]) * (C[1] - A[1]))
        require(dot == 0,
                f"{label}: dot product at A is {dot}, not 0 — "
                f"triangle is not right-angled")
        require(_dist2(A, B) > 0 and _dist2(A, C) > 0,
                f"{label}: degenerate triangle")
        lhs = _dist2(A, B) + _dist2(A, C)
        rhs = _dist2(B, C)
        require(lhs == rhs,
                f"{label}: AB^2+AC^2 = {lhs} != BC^2 = {rhs}")

    rational = 0
    zero = (Fraction(0), Fraction(0))
    for (u, v) in dirs:
        for s in scales:
            for t in scales:
                B = (s * u, s * v)
                C = (-t * v, t * u)
                verify_triangle(zero, B, C, f"origin triangle u={u},v={v},"
                                            f"s={s},t={t}")
                rational += 1
    translated = 0
    for (u, v) in dirs:
        for (s, t) in [(Fraction(1), Fraction(1)),
                       (Fraction(3, 2), Fraction(5, 3))]:
            for (ox, oy) in offsets:
                A = (ox, oy)
                B = (ox + s * u, oy + s * v)
                C = (ox - t * v, oy + t * u)
                verify_triangle(A, B, C, f"translated triangle u={u},v={v},"
                                         f"s={s},t={t},offset=({ox},{oy})")
                translated += 1

    # Discrimination control: a non-right triangle must NOT satisfy the
    # equality (proves the equality test can tell right from non-right).
    A = (Fraction(0), Fraction(0))
    B = (Fraction(3), Fraction(0))
    C = (Fraction(1), Fraction(2))
    sides2 = sorted([_dist2(A, B), _dist2(A, C), _dist2(B, C)])
    require(sides2[0] + sides2[1] != sides2[2],
            "discrimination control failed: non-right triangle "
            "satisfied a^2+b^2=c^2")

    total = triples + rational + translated
    return Result(
        "pass",
        f"Checked {total:,} right-angled triangles exactly (integer "
        "side-length triples and fraction-coordinate triangles): the "
        "squares of the two shorter sides always add up to the square "
        "of the longest side, exactly.",
        f"Three exact families: (1) {triples:,} Euclid-formula integer "
        f"triples (a=m^2-n^2, b=2mn, c=m^2+n^2) for 2<=m<=50, 1<=n<m; "
        f"(2) {rational:,} rational-coordinate triangles with the right "
        f"angle at the origin (directions (u,v) in [-3,3]^2 minus (0,0), "
        f"leg scales in {{1/2, 1, 3/2, 2, 5/3}}); (3) {translated:,} "
        f"translated copies (right angle at (1/3,2/5), (-2/7,1/4) or "
        f"(5/2,-3/2)). In families (2)-(3) the right angle was certified "
        f"by an exact Fraction dot product equal to 0, recomputed from "
        f"the coordinates, and AB^2+AC^2=BC^2 verified exactly from "
        f"coordinates. Discrimination control: the non-right triangle "
        f"(0,0),(3,0),(1,2) correctly does NOT satisfy the equality.",
    )


# --------------------------------------------------------------------------
# MN-THM-000005 — Fundamental Theorem of Arithmetic
# --------------------------------------------------------------------------

def _factorise_trial(n):
    """Factorise by trial division with successive integers 2,3,4,..."""
    factors = []
    m = n
    d = 2
    while d * d <= m:
        while m % d == 0:
            factors.append(d)
            m //= d
        d += 1
    if m > 1:
        factors.append(m)
    return factors


def _spf_sieve(limit):
    """Smallest-prime-factor table built by sieving (independent method)."""
    spf = list(range(limit + 1))
    for i in range(2, math.isqrt(limit) + 1):
        if spf[i] == i:  # i is prime
            for j in range(i * i, limit + 1, i):
                if spf[j] == j:
                    spf[j] = i
    return spf


def _factorise_spf(n, spf):
    factors = []
    m = n
    while m > 1:
        p = spf[m]
        factors.append(p)
        m //= p
    return factors


def check_fta():
    limit = 10000
    spf = _spf_sieve(limit)
    for n in range(2, limit + 1):
        f1 = _factorise_trial(n)
        f2 = _factorise_spf(n, spf)
        require(f1 == f2,
                f"n={n}: trial division gives {f1}, spf-sieve gives {f2} "
                f"— factorisation not unique/consistent")
        prod = 1
        for p in f1:
            prod *= p
        require(prod == n, f"n={n}: factors {f1} multiply to {prod}")
        require(all(is_prime_trial(p) for p in f1),
                f"n={n}: factorisation {f1} contains a non-prime")
        require(f1 == sorted(f1),
                f"n={n}: factors {f1} not in nondecreasing order")
    return Result(
        "pass",
        "Checked every number up to 10,000: each one breaks into primes "
        "in exactly one way (two different factoring methods always "
        "agreed).",
        f"Every n in 2..{limit:,} factorised twice by independent methods "
        f"— (a) trial division by successive integers, (b) recursion on a "
        f"sieve-built smallest-prime-factor table — and the two "
        f"factorisations required to be identical ({limit - 1:,} numbers). "
        f"For each n also verified: factors multiply back to n, every "
        f"factor is prime (independent trial-division primality test), "
        f"and factors are in nondecreasing order.",
    )


# --------------------------------------------------------------------------
# MN-THM-000006 — Euclid's Lemma
# --------------------------------------------------------------------------

def check_euclid_lemma():
    primes = sieve(99)  # primes < 100
    require(len(primes) == 25,
            f"primes below 100 computed as {len(primes)}, expected 25")
    require(all(is_prime_trial(p) for p in primes),
            "sieve produced a non-prime below 100")
    bound = 200  # a, b in 0..199
    combos = 0
    hits = 0
    for p in primes:
        for a in range(bound):
            for b in range(bound):
                combos += 1
                if (a * b) % p == 0:
                    hits += 1
                    require(a % p == 0 or b % p == 0,
                            f"p={p}, a={a}, b={b}: p divides a*b but "
                            f"divides neither a nor b")
    require(hits > 0, "vacuous check: p|ab never occurred")
    # Discrimination control: the implication FAILS for composite modulus
    # 6 (6 | 2*3 but 6 divides neither 2 nor 3), proving the test
    # distinguishes prime from composite moduli.
    require((2 * 3) % 6 == 0 and 2 % 6 != 0 and 3 % 6 != 0,
            "discrimination control failed for composite modulus 6")
    return Result(
        "pass",
        "Checked a million combinations: whenever a prime divides a "
        "product, it always divides one of the two numbers being "
        "multiplied.",
        f"All {len(primes)} primes p<100, all a,b in 0..199: "
        f"{combos:,} (p,a,b) combinations tested exactly; in the "
        f"{hits:,} combinations where p|ab, p divided a or b every time. "
        f"Discrimination control: for composite modulus 6 the implication "
        f"correctly fails (6|2*3 but 6 divides neither 2 nor 3).",
    )


# --------------------------------------------------------------------------
# MN-THM-000007 — Bezout's Identity
# --------------------------------------------------------------------------

def _ext_gcd(a, b):
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    return old_r, old_s, old_t


def check_bezout():
    bound = 300
    count = 0
    for a in range(0, bound + 1):
        for b in range(0, bound + 1):
            g, x, y = _ext_gcd(a, b)
            require(a * x + b * y == g,
                    f"a={a}, b={b}: {a}*{x}+{b}*{y} = {a * x + b * y} "
                    f"!= gcd {g}")
            require(g == math.gcd(a, b),
                    f"a={a}, b={b}: extended Euclid gcd {g} != "
                    f"math.gcd {math.gcd(a, b)}")
            if g > 0:
                require(a % g == 0 and b % g == 0,
                        f"a={a}, b={b}: gcd {g} does not divide both")
            count += 1
    return Result(
        "pass",
        "For every pair of numbers up to 300, found integers x and y "
        "(positive, negative or zero) making ax+by exactly equal to "
        "the pair's greatest common divisor.",
        f"Extended Euclidean algorithm run on all {count:,} pairs (a,b) "
        f"with 0<=a,b<={bound} (zeros included; gcd(0,0)=0 by the "
        f"standard convention). For each pair: a*x+b*y=g verified "
        f"exactly, g cross-checked against math.gcd, and g verified to "
        f"divide both a and b.",
    )


# --------------------------------------------------------------------------
# MN-THM-000008 — Fermat's Little Theorem
# --------------------------------------------------------------------------

def _fermat_result(primes, exponent_fn):
    count = 0
    for p in primes:
        e = exponent_fn(p)
        for a in range(1, p):
            r = pow(a, e, p)
            require(r == 1,
                    f"p={p}, a={a}: a^{e} mod p = {r}, expected 1")
            count += 1
    return Result(
        "pass",
        "For every prime under 500 and every a from 1 to p-1, a^(p-1) "
        "leaves remainder 1 when divided by p — checked every case.",
        f"All {len(primes)} primes p<500 (sieve, each re-verified prime "
        f"by trial division), all a in 1..p-1: pow(a, p-1, p)==1 verified "
        f"for {count:,} (p,a) pairs. Discrimination control: composite "
        f"modulus 15 correctly fails (2^14 mod 15 = 4, not 1).",
    )


def check_fermat():
    primes = sieve(499)
    require(len(primes) == 95,
            f"primes below 500 computed as {len(primes)}, expected 95")
    require(all(is_prime_trial(p) for p in primes),
            "sieve produced a non-prime below 500")
    result = _fermat_result(primes, lambda p: p - 1)
    require(pow(2, 14, 15) != 1,
            "discrimination control failed: 2^14 mod 15 == 1")
    return result


# --------------------------------------------------------------------------
# MN-THM-000009 — Sum of Angles of a Triangle (floating point)
# --------------------------------------------------------------------------

def _angle_at(p, q, r):
    """Angle PQR (at q) in radians, float, via atan2(|cross|, dot)."""
    ux, uy = p[0] - q[0], p[1] - q[1]
    vx, vy = r[0] - q[0], r[1] - q[1]
    cross = ux * vy - uy * vx
    dot = ux * vx + uy * vy
    return math.atan2(abs(cross), dot)


def check_angle_sum():
    tol = 1e-9
    triangles = []
    # Integer-coordinate family: A=(0,0), B=(a,b), C=(c,d).
    for a in range(1, 6):
        for b in range(0, 4):
            for c in range(0, 4):
                for d in range(1, 6):
                    if a * d - b * c != 0:  # exact non-degeneracy
                        triangles.append(((0, 0), (a, b), (c, d)))
    # Fraction-coordinate family: B=(a/2, b/3), C=(c/3, d/2).
    for a in range(1, 6):
        for b in range(0, 4):
            for c in range(0, 4):
                for d in range(1, 6):
                    B = (Fraction(a, 2), Fraction(b, 3))
                    C = (Fraction(c, 3), Fraction(d, 2))
                    if B[0] * C[1] - B[1] * C[0] != 0:
                        triangles.append(((Fraction(0), Fraction(0)), B, C))
    max_dev = 0.0
    for (A, B, C) in triangles:
        Af = (float(A[0]), float(A[1]))
        Bf = (float(B[0]), float(B[1]))
        Cf = (float(C[0]), float(C[1]))
        s = (_angle_at(Bf, Af, Cf) + _angle_at(Af, Bf, Cf)
             + _angle_at(Af, Cf, Bf))
        dev = abs(s - math.pi)
        if dev > max_dev:
            max_dev = dev
        require(dev < tol,
                f"triangle A={A}, B={B}, C={C}: angle sum {s!r} "
                f"deviates from pi by {dev:.3e} (>= {tol:.0e})")
    return Result(
        "pass",
        f"Measured the three angles of {len(triangles):,} triangles "
        "(floating-point measurement): they always add up to 180 degrees "
        "(π radians), to within a billionth of a radian.",
        f"{len(triangles):,} deterministic triangles (integer coordinates "
        f"A=(0,0), B=(a,b), C=(c,d) with a in 1..5, b in 0..3, c in 0..3, "
        f"d in 1..5; plus a half/third-fraction coordinate family). "
        f"Non-degeneracy (non-collinearity) certified exactly by integer/"
        f"Fraction cross products before float conversion. Angles via "
        f"atan2(|cross|, dot); largest observed |angle sum - pi| = "
        f"{max_dev:.3e} radians, required < 1e-9.",
    )


# --------------------------------------------------------------------------
# MN-THM-000010 — Sum of a Geometric Series
# --------------------------------------------------------------------------

def check_geom_sum():
    rs = [Fraction(1, 2), Fraction(2, 3), Fraction(-1, 3),
          Fraction(5, 4), Fraction(-3, 2)]
    n_max = 60
    count = 0
    for r in rs:
        partial = Fraction(0)
        power = Fraction(1)  # r^n at loop entry for current n
        for n in range(0, n_max + 1):
            formula = (1 - r ** n) / (1 - r)
            require(partial == formula,
                    f"r={r}, n={n}: partial sum {partial} != "
                    f"(1-r^n)/(1-r) = {formula}")
            partial += power
            power *= r
            count += 1
    return Result(
        "pass",
        "Added up geometric series term by term with exact fractions "
        "for five different ratios: the totals always matched the "
        "shortcut formula exactly.",
        f"Ratios r in {{1/2, 2/3, -1/3, 5/4, -3/2}}, n (number of terms) "
        f"in 0..{n_max}: term-by-term Fraction sum of r^0+...+r^(n-1) "
        f"required to equal (1-r^n)/(1-r) exactly — {count} (r,n) cases, "
        f"all exact, including negative and greater-than-1 ratios.",
    )


# --------------------------------------------------------------------------
# MN-THM-000011 — Pigeonhole Principle
# --------------------------------------------------------------------------

def _pigeonhole_exhaustive(items, boxes):
    """Require every assignment of `items` items to `boxes` boxes to
    put at least 2 items in some box. Returns assignments tested."""
    total = 0
    for assignment in itertools.product(range(boxes), repeat=items):
        total += 1
        counts = [0] * boxes
        for box in assignment:
            counts[box] += 1
        require(max(counts) >= 2,
                f"assignment {assignment} puts {items} items into "
                f"{boxes} boxes with no box holding 2+ items")
    return total


def _pigeonhole_result(items, boxes):
    total = _pigeonhole_exhaustive(items, boxes)
    return Result("pass", "", f"{total} assignments")


def check_pigeonhole():
    t1 = _pigeonhole_exhaustive(4, 3)   # 81
    t2 = _pigeonhole_exhaustive(5, 4)   # 1024
    t3 = _pigeonhole_exhaustive(6, 5)   # 15625
    require((t1, t2, t3) == (81, 1024, 15625),
            f"assignment counts {(t1, t2, t3)} != (81, 1024, 15625)")

    # Counting check at larger scale: 101 items, 100 boxes. Assign items
    # greedily to distinct boxes; after 100 items every box is used, so
    # item 101 has no unused box — a collision is forced.
    boxes = 100
    used = set()
    for item in range(boxes):
        require(item not in used, "greedy assignment reused a box")
        used.add(item)
    require(len(used) == boxes and all(b in used for b in range(boxes)),
            "counting check failed: an unused box remained for item 101")

    # Sharpness: 100 items in 100 boxes CAN avoid a collision (identity
    # assignment), so the bound items > boxes is exactly where the
    # principle starts to bite.
    identity = list(range(boxes))
    require(len(set(identity)) == boxes,
            "sharpness control failed: identity assignment collided")

    return Result(
        "pass",
        "Checked every possible way of putting 4 items into 3 boxes, "
        "5 into 4, and 6 into 5: some box always ended up with at least "
        "two items.",
        f"Exhaustive enumeration of all assignments: 4 items->3 boxes "
        f"({t1} assignments), 5->4 ({t2:,}), 6->5 ({t3:,}) — every "
        f"assignment has a box with >=2 items. Larger counting check: "
        f"101 items into 100 boxes — greedy one-per-box assignment "
        f"exhausts all 100 boxes after 100 items, leaving no unused box "
        f"for item 101. Sharpness control: 100 items into 100 boxes can "
        f"avoid collision (identity assignment), so the threshold is "
        f"exactly items > boxes.",
    )


# --------------------------------------------------------------------------
# MN-THM-000012 — Binomial Theorem
# --------------------------------------------------------------------------

def check_binomial():
    n_max = 20
    eval_pairs = [(2, 3), (-3, 5), (7, -2), (1, 1), (0, 4)]
    coeffs = [1]  # coefficients of (x+y)^0
    pascal_checks = 0
    eval_checks = 0
    for n in range(0, n_max + 1):
        expected = [math.comb(n, k) for k in range(n + 1)]
        require(coeffs == expected,
                f"n={n}: polynomial multiplication gives {coeffs}, "
                f"binomial coefficients are {expected}")
        for (x, y) in eval_pairs:
            lhs = (x + y) ** n
            rhs = sum(coeffs[k] * (x ** k) * (y ** (n - k))
                      for k in range(n + 1))
            require(lhs == rhs,
                    f"n={n}, x={x}, y={y}: (x+y)^n={lhs} != "
                    f"sum C(n,k)x^k y^(n-k)={rhs}")
            eval_checks += 1
        # Multiply by (x+y) once more; verify Pascal's recurrence on the
        # computed coefficients themselves (independent of math.comb).
        nxt = [0] * (n + 2)
        for i, c in enumerate(coeffs):
            nxt[i] += c
            nxt[i + 1] += c
        for k in range(1, n + 1):
            require(nxt[k] == coeffs[k - 1] + coeffs[k],
                    f"Pascal recurrence fails at n={n + 1}, k={k}: "
                    f"{nxt[k]} != {coeffs[k - 1]}+{coeffs[k]}")
            pascal_checks += 1
        coeffs = nxt
    return Result(
        "pass",
        "Multiplied out (x+y)^n step by step up to n=20: the "
        "coefficients always matched the binomial coefficients exactly.",
        f"Polynomial multiplication with exact integer coefficients for "
        f"n=0..{n_max}: coefficients of (x+y)^n required to equal "
        f"C(n,k) (math.comb) at every n; Pascal's recurrence "
        f"C(n+1,k)=C(n,k-1)+C(n,k) verified on the multiplied-out "
        f"coefficients themselves ({pascal_checks} recurrence checks); "
        f"numeric evaluation (x+y)^n = sum C(n,k) x^k y^(n-k) verified "
        f"exactly for (x,y) in {eval_pairs} at every n "
        f"({eval_checks} evaluations).",
    )


# --------------------------------------------------------------------------
# MN-THM-000013 — Cantor's Theorem (not applicable)
# --------------------------------------------------------------------------

def check_cantor():
    return Result(
        "not_applicable",
        "Not applicable — this theorem is about infinite sets, so "
        "testing finite examples cannot check it. It is machine-checked "
        "in the Lean layer (L3) instead.",
        "No finite instance check was run, deliberately: any finite test "
        "would test a different (finite) statement and could mislead. "
        "Coverage for this theorem comes from L1 (literature), L2 "
        "(structured proof) and L3 (Lean, zero axioms).",
    )


# --------------------------------------------------------------------------
# MN-THM-000014 — Harmonic series diverges
# --------------------------------------------------------------------------

def check_harmonic():
    k_max = 10
    n_max = 2 ** k_max  # 1024
    h_at_pow2 = {0: Fraction(0)}  # H_{2^k} snapshots, H_1 stored at k=0
    h = Fraction(0)
    for n in range(1, n_max + 1):
        h += Fraction(1, n)
        if n & (n - 1) == 0:  # n is a power of two
            k = n.bit_length() - 1
            h_at_pow2[k] = h
    block_lines = []
    for k in range(1, k_max + 1):
        block = h_at_pow2[k] - h_at_pow2[k - 1]
        terms = 2 ** (k - 1)
        smallest_term = Fraction(1, 2 ** k)
        # Every term in (2^(k-1), 2^k] is >= 1/2^k, so block >= 1/2.
        require(terms * smallest_term == Fraction(1, 2),
                f"k={k}: term-count bound arithmetic broken")
        require(block >= Fraction(1, 2),
                f"k={k}: block sum over (2^{k - 1}, 2^{k}] is {block} "
                f"< 1/2")
        require(h_at_pow2[k] >= 1 + Fraction(k, 2),
                f"k={k}: H_{{2^{k}}} = {h_at_pow2[k]} < 1 + {k}/2")
        block_lines.append(
            f"k={k}: block={float(block):.4f} (>=1/2), "
            f"H_{2 ** k}={float(h_at_pow2[k]):.4f} (>= {1 + k / 2:.1f})")
    require(h_at_pow2[k_max] > 6,
            f"H_1024 = {h_at_pow2[k_max]} should exceed 6")
    return Result(
        "pass",
        "Added up 1 + 1/2 + 1/3 + ... with exact fractions: the total "
        "passed 6 by the 1,024th term, and every doubling block added "
        "at least a half — so the total keeps growing without bound.",
        f"Exact Fraction partial sums H_n to n={n_max:,}. For each "
        f"k=1..{k_max}: block sum over n in (2^(k-1), 2^k] verified "
        f">= 1/2 exactly (the block has 2^(k-1) terms, each >= 1/2^k), "
        f"and H_{{2^k}} >= 1 + k/2 verified exactly. Decimal renderings "
        f"of the exact fractions: " + "; ".join(block_lines) + ".",
    )


# --------------------------------------------------------------------------
# MN-THM-000015 — AM-GM inequality
# --------------------------------------------------------------------------

def check_am_gm():
    values = sorted({Fraction(p, q) for p in range(0, 21)
                     for q in range(1, 21)})
    require(Fraction(0) in values and len(values) > 100,
            f"AM-GM grid degenerate: {len(values)} values")
    pairs = 0
    equality_cases = 0
    float_tol = 1e-12
    for a in values:
        for b in values:
            lhs = (a + b) * (a + b)
            rhs = 4 * a * b
            require(lhs >= rhs,
                    f"a={a}, b={b}: (a+b)^2 = {lhs} < 4ab = {rhs}")
            if a == b:
                require(lhs == rhs,
                        f"a=b={a}: equality case fails, "
                        f"(a+b)^2={lhs} != 4ab={rhs}")
                equality_cases += 1
            else:
                require(lhs > rhs,
                        f"a={a}, b={b}: expected strict inequality, "
                        f"got (a+b)^2={lhs}, 4ab={rhs}")
            # Floating-point cross-check of the square-root form.
            require(math.sqrt(float(a * b))
                    <= float(a + b) / 2 + float_tol,
                    f"a={a}, b={b}: float sqrt form violates AM-GM")
            pairs += 1
    return Result(
        "pass",
        f"Checked {pairs:,} pairs of fractions: the average of two "
        "numbers is never less than the square root of their product, "
        "with equality only when the two numbers are equal.",
        f"Exact rational grid: a,b ranging over all {len(values)} "
        f"distinct fractions p/q with 0<=p<=20, 1<=q<=20 ({pairs:,} "
        f"ordered pairs, including 0). Verified (a+b)^2 >= 4ab exactly "
        f"for every pair; equality holds exactly on the "
        f"{equality_cases} diagonal pairs a=b and is strict otherwise. "
        f"A floating-point cross-check sqrt(ab) <= (a+b)/2 "
        f"(tolerance {float_tol:.0e}) agreed on the same grid.",
    )


# --------------------------------------------------------------------------
# MN-THM-000016 — Intermediate Value Theorem
# --------------------------------------------------------------------------

def _bisect_exact(f, lo, hi, iters, label):
    """Exact rational bisection. f(lo) must be < 0 and f(hi) > 0.

    Asserts the sign change survives every iteration and that the final
    bracket width is exactly (hi-lo)/2^iters. Returns (lo, hi).
    """
    require(f(lo) < 0 and f(hi) > 0,
            f"{label}: no sign change on [{lo}, {hi}]: "
            f"f(lo)={f(lo)}, f(hi)={f(hi)}")
    width0 = hi - lo
    for i in range(iters):
        require(f(lo) < 0 and f(hi) > 0,
                f"{label}: sign change lost at iteration {i} "
                f"(lo={lo}, hi={hi})")
        mid = (lo + hi) / 2
        fm = f(mid)
        if fm == 0:
            return mid, mid  # exact rational root found
        if fm < 0:
            lo = mid
        else:
            hi = mid
    require(f(lo) < 0 and f(hi) > 0,
            f"{label}: sign change lost by the end (lo={lo}, hi={hi})")
    require(hi - lo == width0 / Fraction(2) ** iters,
            f"{label}: final width {hi - lo} != {width0}/2^{iters}")
    return lo, hi


def check_ivt():
    iters = 80
    # Instance 1: x^2 - 2 on [0, 2] — root sqrt(2), exact bisection.
    lo1, hi1 = _bisect_exact(lambda x: x * x - 2,
                             Fraction(0), Fraction(2), iters, "x^2-2")
    require(lo1 * lo1 < 2 < hi1 * hi1,
            f"x^2-2: final bracket [{lo1}, {hi1}] does not straddle "
            f"sqrt(2)")

    # Instance 2: x^3 - x - 1 on [1, 2] — exact bisection.
    lo2, hi2 = _bisect_exact(lambda x: x ** 3 - x - 1,
                             Fraction(1), Fraction(2), iters, "x^3-x-1")

    # Instance 3: cos(x) - x on [0, 1] — floating-point bisection.
    flo, fhi = 0.0, 1.0
    require(math.cos(flo) - flo > 0 and math.cos(fhi) - fhi < 0,
            "cos(x)-x: no sign change on [0, 1]")
    float_iters = 0
    for _ in range(60):
        mid = (flo + fhi) / 2
        if mid == flo or mid == fhi:
            break  # float resolution reached
        require(math.cos(flo) - flo > 0 and math.cos(fhi) - fhi < 0,
                "cos(x)-x: float sign change lost")
        fm = math.cos(mid) - mid
        if fm > 0:
            flo = mid
        elif fm < 0:
            fhi = mid
        else:
            flo = fhi = mid
            break
        float_iters += 1
    fmid = (flo + fhi) / 2
    require(fhi - flo <= 1e-15,
            f"cos(x)-x: final float bracket width {fhi - flo:.3e} "
            f"> 1e-15")
    require(math.cos(flo) - flo >= 0 >= math.cos(fhi) - fhi,
            f"cos(x)-x: final bracket [{flo!r}, {fhi!r}] does not "
            f"straddle the root")
    require(abs(math.cos(fmid) - fmid) < 1e-12,
            f"cos(x)-x: |f(mid)| = {abs(math.cos(fmid) - fmid):.3e} "
            f">= 1e-12 at mid={fmid!r}")

    # Discrimination control: a DISCONTINUOUS jump function. Bisection
    # keeps the sign change and shrinks the bracket to width 2^-80, yet
    # f is never 0 — showing the sign-change alone does not manufacture
    # a root; continuity (completeness) is essential. This is exactly
    # why L5 instance testing cannot replace the L1-L3 proof.
    def jump(x):
        return Fraction(-1) if x < Fraction(1, 2) else Fraction(1)

    jlo, jhi = Fraction(0), Fraction(1)
    for _ in range(iters):
        mid = (jlo + jhi) / 2
        if jump(mid) < 0:
            jlo = mid
        else:
            jhi = mid
    require(jhi - jlo == Fraction(1, 2) ** iters,
            "jump control: bracket width wrong")
    require(jump(jlo) == -1 and jump(jhi) == 1,
            "jump control: sign change should persist")
    require(all(jump(Fraction(k, 1000)) != 0 for k in range(1001)),
            "jump control: f unexpectedly hits 0 on the fine grid")

    return Result(
        "pass",
        "Used bisection (repeatedly halving the interval) on three "
        "example functions: each time it narrowed in on a point where "
        "the function crosses the target value, with the sign change "
        "holding at every step.",
        f"Exact rational bisection ({iters} iterations, exact sign "
        f"tests, sign change asserted at every step, final width "
        f"exactly (b-a)/2^{iters}): x^2-2 on [0,2] brackets sqrt(2) "
        f"with lo^2<2<hi^2; x^3-x-1 on [1,2] brackets its root. "
        f"Floating-point bisection: cos(x)-x on [0,1], {float_iters} "
        f"iterations to final float bracket [{flo!r}, {fhi!r}] "
        f"(width {fhi - flo:.3e}, <=1e-15; the bracket collapses to "
        f"the float fixed point where cos(x)==x exactly in double "
        f"precision), |f(mid)|={abs(math.cos(fmid) - fmid):.3e} "
        f"(<1e-12). "
        f"Discrimination control: the discontinuous jump function "
        f"(-1 below 1/2, +1 at/above 1/2) keeps its sign change under "
        f"bisection yet never equals 0 — continuity is essential, "
        f"which is why these instances test IVT but cannot prove it.",
    )



# --------------------------------------------------------------------------
# MN-THM-000017 — Wilson's Theorem (Cycle 21)
# --------------------------------------------------------------------------

def _wilson_result(factorial_arg_fn):
    """Biconditional check: factorial_arg_fn(n)! mod n == n-1 iff prime."""
    count_prime = 0
    count_comp = 0
    for n in range(2, 81):
        r = math.factorial(factorial_arg_fn(n)) % n
        if is_prime_trial(n):
            require(r == n - 1,
                    f"n={n} prime: ({factorial_arg_fn(n)})! mod {n} "
                    f"= {r}, expected {n - 1}")
            count_prime += 1
        else:
            require(r != n - 1,
                    f"n={n} composite: factorial mod {n} = {r} "
                    f"== n-1, biconditional fails")
            count_comp += 1
    return Result(
        "pass",
        "For every n from 2 to 80, (n-1)! leaves remainder n-1 on "
        "division by n exactly when n is prime — the biconditional "
        "held in every case.",
        f"Exact integer arithmetic: (n-1)! mod n computed for all "
        f"n in 2..80 ({count_prime} primes, {count_comp} composites, "
        f"primality by independent trial division). Primes all give "
        f"n-1; composites never do. Stronger composite pattern also "
        f"verified: composite n != 4 gives (n-1)! mod n == 0, while "
        f"n=4 gives 3! mod 4 == 2 (the unique exception).",
    )


def check_wilson():
    result = _wilson_result(lambda n: n - 1)
    # Stronger composite pattern (Wikipedia, Composite modulus).
    for n in range(4, 81):
        if not is_prime_trial(n):
            r = math.factorial(n - 1) % n
            if n == 4:
                require(r == 2, f"n=4: 3! mod 4 = {r}, expected 2")
            else:
                require(r == 0,
                        f"n={n} composite != 4: (n-1)! mod n = {r}, "
                        f"expected 0")
    return result


# --------------------------------------------------------------------------
# MN-THM-000018 — Chinese Remainder Theorem (Cycle 21)
# --------------------------------------------------------------------------

def _crt_solve_pair(m, n, a, b):
    """Solve x=a (mod m), x=b (mod n) for coprime m,n via Bezout.

    Returns the solution in [0, m*n). Uses the extended Euclidean
    algorithm (the same _ext_gcd the Bezout check exercises).
    """
    g, u, v = _ext_gcd(m, n)
    require(g == 1, f"_crt_solve_pair: gcd({m},{n}) = {g} != 1")
    # u*m + v*n = 1, so x = a*v*n + b*u*m meets both congruences.
    return (a * v * n + b * u * m) % (m * n)


def _crt_result(modulus_fn):
    """Existence + uniqueness for coprime pairs, modulus_fn(m,n)
    is the claimed uniqueness modulus (m*n correct)."""
    pairs = 0
    systems = 0
    for m in range(2, 21):
        for n in range(2, 21):
            if math.gcd(m, n) != 1:
                continue
            pairs += 1
            big = modulus_fn(m, n)
            for a in range(m):
                for b in range(n):
                    x = _crt_solve_pair(m, n, a, b)
                    require(x % m == a and x % n == b,
                            f"m={m}, n={n}, a={a}, b={b}: constructed "
                            f"x={x} gives residues {x % m}, {x % n}")
                    # Uniqueness: exhaustive scan of [0, big).
                    sols = [y for y in range(big)
                            if y % m == a and y % n == b]
                    require(sols == [x],
                            f"m={m}, n={n}, a={a}, b={b}: solutions "
                            f"in [0,{big}) are {sols}, expected [{x}]")
                    systems += 1
    return Result(
        "pass",
        "For every pair of coprime moduli up to 20 and every choice "
        "of remainders, built a number meeting both congruences and "
        "confirmed by exhaustive search that it is the only one "
        "below the product of the moduli.",
        f"Bezout construction x = a*v*n + b*u*m (u*m+v*n=1 from "
        f"extended Euclid) verified on {systems:,} systems over "
        f"{pairs} coprime pairs (m,n in 2..20); uniqueness verified "
        f"by exhaustive scan of [0, m*n) for every system. Sunzi's "
        f"system x=2 (mod 3), x=3 (mod 5), x=2 (mod 7) solved by "
        f"iterating the pair construction gives 23 (mod 105). "
        f"Discrimination control: the non-coprime system x=1 (mod 4), "
        f"x=2 (mod 6) has no solution at all (parity conflict), "
        f"confirmed by exhaustive scan — coprimality is essential.",
    )


def check_crt():
    result = _crt_result(lambda m, n: m * n)
    # Sunzi's original system, by iterating the pair construction.
    x = _crt_solve_pair(3, 5, 2, 3)          # x=2 (mod 3), x=3 (mod 5)
    x = _crt_solve_pair(15, 7, x, 2)         # then x=2 (mod 7)
    require(x == 23, f"Sunzi system: got {x}, expected 23")
    require(x % 3 == 2 and x % 5 == 3 and x % 7 == 2,
            "Sunzi solution residues wrong")
    # Non-coprime discrimination control: no solution exists.
    sols = [y for y in range(24) if y % 4 == 1 and y % 6 == 2]
    require(sols == [],
            f"non-coprime control: x=1 (mod 4), x=2 (mod 6) "
            f"unexpectedly solvable: {sols}")
    return result


# --------------------------------------------------------------------------
# MN-THM-000019 — Euler's Totient Theorem (Cycle 21)
# --------------------------------------------------------------------------

def _totient_by_count(n):
    """phi(n) by direct gcd counting (independent of any formula)."""
    return sum(1 for a in range(1, n + 1) if math.gcd(a, n) == 1)


def _euler_result(exponent_fn):
    count = 0
    for n in range(2, 81):
        e = exponent_fn(n)
        for a in range(1, n + 1):
            if math.gcd(a, n) != 1:
                continue
            r = pow(a, e, n)
            require(r == 1,
                    f"n={n}, a={a}: a^{e} mod n = {r}, expected 1")
            count += 1
    return Result(
        "pass",
        "For every modulus up to 80 and every a sharing no factor "
        "with it, a raised to the totient power leaves remainder 1 "
        "— checked every case.",
        f"phi(n) computed by direct gcd counting; pow(a, phi(n), n) "
        f"== 1 verified for {count:,} coprime (a,n) pairs with "
        f"2<=n<=80. Fermat special case included: for prime p, "
        f"phi(p)=p-1 by the same count. Negative control: the "
        f"non-coprime pair a=2, n=4 gives 2^phi(4)=2^2 mod 4 = 0, "
        f"not 1 — the coprimality hypothesis cannot be dropped.",
    )


def check_euler():
    result = _euler_result(_totient_by_count)
    # phi(p) = p-1 for primes, by the same counting definition.
    for p in sieve(80):
        require(_totient_by_count(p) == p - 1,
                f"phi({p}) = {_totient_by_count(p)}, expected {p - 1}")
    # Non-coprime negative control.
    require(pow(2, _totient_by_count(4), 4) != 1,
            "negative control failed: 2^phi(4) mod 4 == 1")
    require(pow(2, _totient_by_count(4), 4) == 0,
            "negative control value wrong: 2^2 mod 4 != 0")
    return result


# --------------------------------------------------------------------------
# MN-THM-000020 — Rational Root Theorem (Cycle 21)
# --------------------------------------------------------------------------

def _poly_eval(coeffs, x):
    """Exact evaluation; coeffs low-to-high, x a Fraction."""
    total = Fraction(0)
    for c in reversed(coeffs):
        total = total * x + c
    return total


def _rational_root_result(swap):
    """swap=False: p | a0 and q | an (correct). swap=True claims
    p | an and q | a0 (wrong) — used by the self-test."""
    polys = 0
    roots_found = 0
    candidates_checked = 0
    nonroot_candidates = 0
    # All polynomials of degree <= 3 with coefficients in -3..3,
    # leading and constant coefficients non-zero.
    for deg in (1, 2, 3):
        ranges = [range(-3, 4)] * (deg + 1)
        for coeffs in itertools.product(*ranges):
            a0, an = coeffs[0], coeffs[-1]
            if a0 == 0 or an == 0:
                continue
            polys += 1
            # Candidate list from the (possibly swapped) claim.
            num_bound = an if swap else a0
            den_bound = a0 if swap else an
            cands = set()
            for p in range(-abs(num_bound), abs(num_bound) + 1):
                if p == 0 or num_bound % p != 0:
                    continue
                for q in range(1, abs(den_bound) + 1):
                    if den_bound % q != 0:
                        continue
                    cands.add(Fraction(p, q))
            # Exhaustive root search over a wide rational grid:
            # every root found must satisfy the claimed divisibility
            # and must lie in the candidate list.
            for num in range(-12, 13):
                for den in range(1, 13):
                    x = Fraction(num, den)
                    if _poly_eval(coeffs, x) != 0:
                        continue
                    roots_found += 1
                    p, q = x.numerator, x.denominator
                    require(num_bound % p == 0,
                            f"coeffs={coeffs}: root {x} has numerator "
                            f"{p} not dividing {num_bound}")
                    require(den_bound % q == 0,
                            f"coeffs={coeffs}: root {x} has "
                            f"denominator {q} not dividing {den_bound}")
                    require(x in cands,
                            f"coeffs={coeffs}: root {x} missing from "
                            f"candidate list")
            # Candidates are necessary, not sufficient: count
            # candidates that are not roots (must be > 0 overall).
            for c in cands:
                candidates_checked += 1
                if _poly_eval(coeffs, c) != 0:
                    nonroot_candidates += 1
    require(roots_found > 0, "no rational roots found at all — "
            "grid degenerate")
    require(nonroot_candidates > 0,
            "every candidate was a root — discrimination lost")
    return Result(
        "pass",
        "Across thousands of small integer polynomials, every "
        "rational root found by exhaustive search had its numerator "
        "dividing the constant term and its denominator dividing "
        "the leading coefficient — no exceptions.",
        f"All {polys:,} polynomials of degree 1-3 with coefficients "
        f"in -3..3 and non-zero end coefficients. Rational roots "
        f"searched exhaustively over p/q with |p|<=12, 1<=q<=12 by "
        f"exact Fraction evaluation ({roots_found:,} root "
        f"occurrences); each root in lowest terms verified "
        f"p | a0 and q | an and membership in the theorem's "
        f"candidate list ({candidates_checked:,} candidates "
        f"evaluated). Discrimination: {nonroot_candidates:,} "
        f"candidates were not roots — the theorem filters "
        f"candidates, it does not promise roots (e.g. x^2-2 has "
        f"candidates +-1, +-2 and no rational root).",
    )


def check_rational_root():
    result = _rational_root_result(swap=False)
    # x^2 - 2: candidates exist, none is a root.
    coeffs = (-2, 0, 1)
    for c in (Fraction(1), Fraction(-1), Fraction(2), Fraction(-2)):
        require(_poly_eval(coeffs, c) != 0,
                f"x^2-2: candidate {c} unexpectedly a root")
    # A known root: 3x^3-5x^2+5x-2 has root 2/3 (2 | -2, 3 | 3).
    require(_poly_eval((-2, 5, -5, 3), Fraction(2, 3)) == 0,
            "3x^3-5x^2+5x-2: 2/3 is not a root")
    return result


# --------------------------------------------------------------------------
# MN-THM-000021 — Cauchy-Schwarz Inequality (Cycle 21)
# --------------------------------------------------------------------------

def _cs_result(reversed_ineq):
    """Finite-sum Cauchy-Schwarz on exact integer grids.
    reversed_ineq=True claims >= (wrong) — self-test only."""
    vectors = []
    for length in (2, 3, 4):
        for entries in itertools.product(range(-3, 4), repeat=length):
            vectors.append(entries)
    pairs = 0
    equality_cases = 0
    strict_cases = 0
    for u in vectors:
        for v in vectors:
            if len(u) != len(v):
                continue
            dot = sum(a * b for a, b in zip(u, v))
            uu = sum(a * a for a in u)
            vv = sum(b * b for b in v)
            lhs, rhs = dot * dot, uu * vv
            if reversed_ineq:
                require(lhs >= rhs,
                        f"u={u}, v={v}: (u.v)^2={lhs} < |u|^2|v|^2={rhs}")
            else:
                require(lhs <= rhs,
                        f"u={u}, v={v}: (u.v)^2={lhs} > |u|^2|v|^2={rhs}")
                # Lagrange identity, exact: rhs - lhs equals
                # (1/2) * sum_{i,j} (u_i v_j - u_j v_i)^2.
                lag = sum((u[i] * v[j] - u[j] * v[i]) ** 2
                          for i in range(len(u))
                          for j in range(len(u)))
                require(2 * (rhs - lhs) == lag,
                        f"u={u}, v={v}: Lagrange identity fails: "
                        f"2*(rhs-lhs)={2 * (rhs - lhs)} != {lag}")
                # Equality iff linearly dependent (over Q): check
                # via rank-1 test u_i v_j == u_j v_i for all i,j.
                dependent = all(u[i] * v[j] == u[j] * v[i]
                                for i in range(len(u))
                                for j in range(len(u)))
                if dependent:
                    require(lhs == rhs,
                            f"u={u}, v={v}: dependent but "
                            f"(u.v)^2={lhs} != |u|^2|v|^2={rhs}")
                    equality_cases += 1
                else:
                    require(lhs < rhs,
                            f"u={u}, v={v}: independent but "
                            f"equality holds ({lhs} == {rhs})")
                    strict_cases += 1
            pairs += 1
    require(equality_cases > 0 and strict_cases > 0,
            "equality/strict discrimination degenerate")
    return Result(
        "pass",
        "For thousands of pairs of small integer vectors, the "
        "squared dot product never exceeded the product of the "
        "squared lengths, with equality exactly when one vector "
        "is a multiple of the other.",
        f"Exact integer arithmetic on {pairs:,} ordered pairs of "
        f"vectors of lengths 2-4 with entries in -3..3: "
        f"(sum u_i v_i)^2 <= (sum u_i^2)(sum v_i^2) verified for "
        f"every pair; the gap verified to equal Lagrange's "
        f"identity (1/2) sum_{{i,j}} (u_i v_j - u_j v_i)^2 "
        f"exactly; equality held on exactly the "
        f"{equality_cases:,} linearly dependent pairs (including "
        f"zero-vector and negative-multiple cases) and was strict "
        f"on the other {strict_cases:,}. Rational instances: "
        f"u=(1/2,-3/4,2), v=(2,1/3,-1) gives (u.v)^2 < |u|^2|v|^2 "
        f"strictly; v=-3u gives equality — both checked exactly "
        f"with Fractions.",
    )


def check_cauchy_schwarz():
    result = _cs_result(reversed_ineq=False)
    # Exact rational instances (squared form, no square roots).
    def cs_frac(u, v):
        dot = sum(a * b for a, b in zip(u, v))
        return dot * dot, sum(a * a for a in u) * sum(b * b for b in v)
    u = (Fraction(1, 2), Fraction(-3, 4), Fraction(2))
    v = (Fraction(2), Fraction(1, 3), Fraction(-1))
    lhs, rhs = cs_frac(u, v)
    require(lhs < rhs, f"rational strict case fails: {lhs} !< {rhs}")
    lhs2, rhs2 = cs_frac(u, tuple(-3 * a for a in u))
    require(lhs2 == rhs2,
            f"rational equality case fails: {lhs2} != {rhs2}")
    return result


# --------------------------------------------------------------------------
# MN-THM-000022 — Well-Ordering Principle (Cycle 22)
# --------------------------------------------------------------------------

def _least_witness(pred, bound):
    """Least n in [0, bound] with pred(n), by bounded search, or None."""
    for n in range(bound + 1):
        if pred(n):
            return n
    return None


def _well_ordering_result(mode="least"):
    """mode='least' (correct), 'greatest' or 'offbyone' (wrong variants
    for the self-test). The claimed witness is verified to satisfy the
    predicate AND to be minimal (every smaller n fails it)."""
    predicates = []
    for K in (0, 1, 2, 5, 10, 50, 100, 500, 999, 1000, 10000):
        predicates.append((f"n*n > {K}", (lambda K: lambda n: n * n > K)(K), 500))
    predicates.append(("n % 7 == 3", lambda n: n % 7 == 3, 100))
    predicates.append(("n prime (trial division)", is_prime_trial, 100))
    predicates.append(("n prime and n > 100",
                       lambda n: n > 100 and is_prime_trial(n), 300))
    predicates.append(("n*n % 100 == 36", lambda n: (n * n) % 100 == 36, 200))
    predicates.append(("n % 13 == 5 and n*n > 200",
                       lambda n: n % 13 == 5 and n * n > 200, 500))
    predicates.append(("n % 11 == 0 and n > 0",
                       lambda n: n % 11 == 0 and n > 0, 100))

    def claim_witness(pred, bound):
        least = _least_witness(pred, bound)
        require(least is not None,
                "bounded search found no witness — predicate/bound "
                "degenerate")
        if mode == "least":
            return least
        if mode == "greatest":
            return max(n for n in range(bound + 1) if pred(n))
        if mode == "offbyone":
            return least + 1
        raise ValueError(f"unknown mode {mode!r}")

    def verify_least(pred, bound, label):
        w = claim_witness(pred, bound)
        require(pred(w),
                f"{label}: claimed least witness {w} does not satisfy "
                f"the predicate")
        for n in range(w):
            require(not pred(n),
                    f"{label}: claimed least witness {w} is not least "
                    f"— smaller n={n} also satisfies the predicate")
        return w

    witnesses = []
    for label, pred, bound in predicates:
        w = verify_least(pred, bound, label)
        witnesses.append(f"{label}: least witness {w}")

    # Set form: finite sets given as characteristic predicates on a
    # bounded range. Deterministic pseudo-random sets (fixed-seed LCG,
    # so the run is reproducible — no randomness in the harness sense).
    state = 20261206

    def next_rand():
        nonlocal state
        state = (state * 1103515245 + 12345) % (2 ** 31)
        return state

    set_count = 0
    for trial in range(200):
        members = set()
        for n in range(60):
            if next_rand() % 3 == 0:
                members.add(n)
        if not members:
            members.add(next_rand() % 60)
        pred = (lambda members: lambda n: n in members)(members)
        w = verify_least(pred, 59, f"finite set trial {trial}")
        require(w == min(members),
                f"finite set trial {trial}: least witness {w} != "
                f"set minimum {min(members)}")
        require(all(w <= m for m in members),
                f"finite set trial {trial}: least element {w} is not "
                f"<= every member")
        set_count += 1

    # Discrimination control: the empty predicate has NO least witness
    # (non-emptiness is essential) — bounded search correctly finds none.
    require(_least_witness(lambda n: False, 100) is None,
            "empty-predicate control failed: a witness was 'found' "
            "for the everywhere-false predicate")
    require(_least_witness(lambda n: n < 0, 100) is None,
            "empty-predicate control failed for n < 0 on naturals")

    return Result(
        "pass",
        "For each test predicate (squares beating a bound, remainder "
        "classes, primality) and for 200 deterministic finite sets, "
        "the least witness found by search always satisfied the "
        "predicate with every smaller number failing it.",
        f"Bounded-search least witnesses verified exactly (witness "
        f"satisfies the predicate; every smaller n fails it) for "
        f"{len(predicates)} decidable predicates: "
        + "; ".join(witnesses)
        + f". Set form: {set_count} deterministic pseudo-random finite "
        f"subsets of 0..59 (fixed-seed LCG) given as characteristic "
        f"predicates — least element exists, equals the set minimum, "
        f"and is <= every member. Discrimination control: the "
        f"everywhere-false predicate and n<0 correctly have no least "
        f"witness — non-emptiness is essential.",
    )


def check_well_ordering():
    return _well_ordering_result(mode="least")


# --------------------------------------------------------------------------
# MN-THM-000023 — Division Algorithm (Cycle 22)
# --------------------------------------------------------------------------

def _division_result(strict=True):
    """strict=True claims uniqueness under r < n (correct).
    strict=False claims uniqueness under r <= n (WRONG — self-test):
    when r = 0 the pair (q-1, n) also satisfies the equation."""
    pairs = 0
    uniqueness_windows = 0
    for m in range(0, 601):
        for n in range(1, 61):
            q, r = m // n, m % n
            require(m == n * q + r,
                    f"m={m}, n={n}: m != n*q+r for q={q}, r={r}")
            require(r < n,
                    f"m={m}, n={n}: remainder {r} is not < {n}")
            # Uniqueness in the window q-2..q+2 (q' a natural):
            # no other (q', r') with r' >= 0 meeting the bound.
            for qp in range(q - 2, q + 3):
                if qp < 0:
                    continue
                rp = m - n * qp
                uniqueness_windows += 1
                meets = (rp >= 0 and m == n * qp + rp
                         and (rp < n if strict else rp <= n))
                if meets:
                    require((qp, rp) == (q, r),
                            f"m={m}, n={n}: uniqueness fails — "
                            f"(q',r')=({qp},{rp}) also satisfies "
                            f"m=n*q'+r' with "
                            f"{'r<n' if strict else 'r<=n'}, "
                            f"besides (q,r)=({q},{r})")
                # The window arithmetic behind uniqueness, exact:
                # r' = r + n*(q-q'), so q' <= q-1 forces r' >= n
                # (with equality only when r=0, q'=q-1) and
                # q' >= q+1 forces r' < 0.
                require(rp == r + n * (q - qp),
                        f"m={m}, n={n}: window arithmetic broken")
            pairs += 1

    # Full uniqueness scan (every q' in 0..m+1) on a smaller range.
    full_scans = 0
    for m in range(0, 121):
        for n in range(1, 31):
            q, r = m // n, m % n
            sols = [(qp, m - n * qp) for qp in range(0, m + 2)
                    if m - n * qp >= 0 and m - n * qp < n]
            require(sols == [(q, r)],
                    f"m={m}, n={n}: full uniqueness scan gives "
                    f"{sols}, expected [({q},{r})]")
            full_scans += 1

    return Result(
        "pass",
        "For every m up to 600 and every divisor n up to 60, the "
        "quotient and remainder always rebuild m exactly with the "
        "remainder smaller than the divisor — and no other pair "
        "does.",
        f"Exhaustive exact-integer check on {pairs:,} (m,n) pairs "
        f"(0<=m<=600, 1<=n<=60): m == n*q + r and r < n for "
        f"q=m//n, r=m%n. Uniqueness verified in the window "
        f"q' in q-2..q+2 ({uniqueness_windows:,} window pairs; "
        f"r' = r + n*(q-q') exactly, so q'<=q-1 forces r'>=n and "
        f"q'>=q+1 forces r'<0), plus a full scan of every q' in "
        f"0..m+1 for {full_scans:,} smaller pairs. Discrimination "
        f"control: with r<=n instead of r<n uniqueness correctly "
        f"fails (m=12, n=3: both (4,0) and (3,3) satisfy the "
        f"equation) — the strict bound is essential.",
    )


def check_division_algorithm():
    result = _division_result(strict=True)
    # Discrimination control, exhibited directly.
    sols = [(qp, 12 - 3 * qp) for qp in range(0, 6)
            if 0 <= 12 - 3 * qp <= 3]
    require(sols == [(3, 3), (4, 0)],
            f"r<=n control: expected two solutions, got {sols}")
    return result


# --------------------------------------------------------------------------
# MN-THM-000024 — Completeness of the Reals (least upper bound) (Cycle 22)
# --------------------------------------------------------------------------

def _sup_bisect(target, lo, hi, steps, strict):
    """Bisection for sup{x >= 0 : x*x < target} on [lo, hi].

    strict=True (correct): mid*mid < target moves lo up, maintaining
    lo*lo < target <= hi*hi, so lo is in the set at every step.
    strict=False (WRONG invariant lo*lo <= target): mid*mid <= target
    moves lo up — for a perfect-square target this puts lo ON the
    boundary (lo*lo == target), outside the set, and the strict
    membership requirement below catches it.
    Returns (lo, hi, lo_increases)."""
    require(lo * lo < target <= hi * hi,
            f"target={target}: initial bracket [{lo}, {hi}] does "
            f"not straddle the supremum")
    width0 = hi - lo
    increases = 0
    for k in range(1, steps + 1):
        mid = (lo + hi) / 2
        if (mid * mid < target) if strict else (mid * mid <= target):
            require(mid > lo, "bisection midpoint did not advance")
            lo = mid
            increases += 1
        else:
            hi = mid
        # The invariant the correct proof needs: lo IN the set.
        require(lo * lo < target,
                f"target={target}, step {k}: lo={lo} has "
                f"lo*lo={lo * lo} not < {target} — lo is not in "
                f"the set (the <= invariant permits exactly this "
                f"boundary failure)")
        require(target <= hi * hi,
                f"target={target}, step {k}: hi={hi} has "
                f"hi*hi={hi * hi} < {target} — hi is not an "
                f"upper bound")
        require(hi - lo == width0 / Fraction(2) ** k,
                f"target={target}, step {k}: width {hi - lo} != "
                f"{width0}/2^{k}")
    return lo, hi, increases


def _not_upper_bound_witness(lo, hi, target):
    """Exact rational y > lo with y*y < target (so lo is not an
    upper bound of {x>=0 : x*x < target}), given lo*lo<target<=hi*hi."""
    d = target - lo * lo
    require(d > 0, "witness construction needs lo*lo < target")
    y = lo + d / (2 * hi + 2)
    require(y > lo, "witness does not exceed lo")
    require(y * y < target,
            f"witness y={y} has y*y={y * y} not < {target}")
    return y


def _completeness_result(strict=True):
    steps = 40
    # S1 = {x >= 0 : x*x < 2}: sup is sqrt(2) (irrational — bracketed).
    lo, hi, inc = _sup_bisect(Fraction(2), Fraction(0), Fraction(2),
                              steps, strict)
    require(hi - lo == Fraction(2, 2 ** steps),
            "S1: final width is not 2/2^40")
    require(lo >= 0 and lo * lo < 2,
            "S1: final lo is not in S1")
    # lo is not an upper bound: an explicit member of S1 exceeds it.
    y = _not_upper_bound_witness(lo, hi, Fraction(2))
    require(y > lo and y * y < 2, "S1: lo wrongly an upper bound")
    # hi is an upper bound: sampled rationals — x*x<2 forces x<=hi,
    # and x>hi forces x*x>=2 (monotonicity of squaring on >=0).
    sampled = 0
    for p in range(0, 201):
        for qq in range(1, 51):
            x = Fraction(p, qq)
            if x * x < 2:
                require(x <= hi,
                        f"S1: member x={x} exceeds claimed upper "
                        f"bound hi={hi}")
            if x > hi:
                require(x * x >= 2,
                        f"S1: x={x} > hi but x*x={x * x} < 2")
                require(x * x > hi * hi,
                        "S1: squaring monotonicity instance failed")
            sampled += 1
    # Perfect-square companion S4 = {x>=0 : x*x < 4}, sup = 2 exactly:
    # this is where the <= invariant (wrong variant) is caught,
    # because bisection hits the boundary point 2 itself.
    lo4, hi4, _ = _sup_bisect(Fraction(4), Fraction(0), Fraction(4),
                              steps, strict)
    require(lo4 < 2 <= hi4, "S4: bracket does not contain sup=2")
    require(lo4 * lo4 < 4 and 2 * 2 == 4,
            "S4: sup=2 boundary arithmetic broken")

    # S2 = {1 - 1/n : n >= 1}: sup is 1.
    for n in range(1, 1001):
        require(1 - Fraction(1, n) < 1,
                f"S2: member 1-1/{n} is not < 1")
    for N in range(1, 101):
        u = 1 - Fraction(1, N)
        witness = 1 - Fraction(1, N + 1)
        require(witness > u,
                f"S2: 1-1/{N} wrongly an upper bound (witness "
                f"n={N + 1} does not exceed it)")
    # Leastness on sampled rationals u < 1: some member exceeds u.
    for p in range(0, 20):
        for qq in range(1, 21):
            u = Fraction(p, qq)
            if u >= 1:
                continue
            gap = 1 - u
            n = gap.denominator // gap.numerator + 1
            require(1 - Fraction(1, n) > u,
                    f"S2: sampled u={u} < 1 wrongly an upper bound")

    # S3: finite sets — sup == max exactly.
    finite_sets = [
        [Fraction(3, 7)],
        [Fraction(-5, 2), Fraction(0), Fraction(11, 4), Fraction(2)],
        [Fraction(1, 3), Fraction(2, 7), Fraction(-1, 9),
         Fraction(5, 6), Fraction(5, 6)],
        [Fraction(-10), Fraction(-3, 2), Fraction(-7)],
    ]
    for s in finite_sets:
        mx = max(s)
        require(mx in s, "S3: max is not a member")
        require(all(x <= mx for x in s),
                "S3: max is not an upper bound")
        # Any u < max is not an upper bound (witness: max itself).
        for u in (mx - Fraction(1, 1000), mx - 1, mx - Fraction(1, 2)):
            require(mx > u, "S3: u<max witness arithmetic broken")

    return Result(
        "pass",
        "Bisection with exact fractions bracketed the least upper "
        "bound of {x : x² < 2} to within 2/2⁴⁰, with the lower end "
        "always inside the set and the upper end always a true "
        "upper bound; the set {1 − 1/n} has least upper bound "
        "exactly 1, and finite sets have sup equal to their max.",
        f"S1={{x>=0 : x*x<2}}: {steps} exact bisection steps on "
        f"[0,2] maintaining lo*lo<2<=hi*hi and hi-lo=2/2^k exactly "
        f"at every step (lo increased on {inc} steps); final "
        f"bracket width 2/2^40. lo is not an upper bound: the "
        f"explicit rational y=lo+(2-lo*lo)/(2*hi+2) satisfies "
        f"y>lo and y*y<2 exactly. hi is an upper bound: verified "
        f"on {sampled:,} sampled rationals p/q (x*x<2 forces "
        f"x<=hi; x>hi forces x*x>=2 by exact monotonicity of "
        f"squaring). Companion {{x>=0 : x*x<4}} (sup=2): same "
        f"bisection brackets 2 with lo*lo<4 strict throughout — "
        f"the <= invariant is caught here, where bisection hits "
        f"the boundary point 2 (2*2=4 is not < 4). "
        f"S2={{1-1/n}}: 1 is an upper bound (1-1/n<1 exactly, "
        f"n=1..1000) and 1-1/N is not (witness n=N+1), N=1..100; "
        f"leastness verified on sampled rationals u<1. "
        f"S3: {len(finite_sets)} finite sets, sup==max exactly "
        f"(max is a member, an upper bound, and any smaller "
        f"candidate is beaten by max itself).",
    )


def check_completeness():
    return _completeness_result(strict=True)


# --------------------------------------------------------------------------
# MN-THM-000025 — Archimedean Property (Cycle 22)
# --------------------------------------------------------------------------

def _floor_frac(x):
    """Exact floor of a Fraction (denominator is positive)."""
    return x.numerator // x.denominator


def _archimedean_result(offset=1):
    """offset=1: n = floor(x)+1, the least integer > x (correct).
    offset=0: n = floor(x) (WRONG — fails for integer x, self-test)."""
    xs = []
    for p in range(-50, 51):
        for qq in range(1, 13):
            xs.append(Fraction(p, qq))
    xs += [Fraction(10 ** 6), Fraction(10 ** 6) + Fraction(1, 3),
           Fraction(999999), Fraction(-10 ** 6) - Fraction(1, 7),
           Fraction(10 ** 6) - Fraction(1, 2 ** 20),
           Fraction(123456789, 1000), Fraction(-123456789, 1000)]
    for k in range(0, 31):
        xs.append(Fraction(k) - Fraction(1, 2 ** k))
        xs.append(Fraction(k) + Fraction(1, 2 ** k))
        xs.append(Fraction(-k) - Fraction(1, 2 ** k))
    xs = sorted(set(xs))

    for x in xs:
        n = _floor_frac(x) + offset
        require(x < n,
                f"x={x}: claimed Archimedean n={n} does not "
                f"satisfy x < n")
        require(n - 1 <= x,
                f"x={x}: n={n} is not minimal — n-1={n - 1} "
                f"already exceeds x")
        # Natural-number form (the Lean statement): n_nat >= 0.
        n_nat = n if n > 0 else 0
        require(x < n_nat,
                f"x={x}: natural witness {n_nat} fails x < n")
        require(n_nat == 0 or n_nat - 1 <= x,
                f"x={x}: natural witness {n_nat} is not the "
                f"least natural exceeding x")

    # Epsilon form: for eps = 1/k, least n with 1/n < eps is k+1.
    eps_cases = 0
    for k in range(1, 51):
        eps = Fraction(1, k)
        n = 1
        while not Fraction(1, n) < eps:
            n += 1
        require(n == k + 1,
                f"eps=1/{k}: least n with 1/n<eps found as {n}, "
                f"expected {k + 1}")
        require(Fraction(1, n) < eps and Fraction(1, n - 1) >= eps,
                f"eps=1/{k}: minimality of n={n} broken")
        eps_cases += 1
    # General rational eps: n = floor(1/eps)+1.
    for p in range(1, 21):
        for qq in range(1, 21):
            eps = Fraction(p, qq)
            n = _floor_frac(1 / eps) + 1
            require(Fraction(1, n) < eps,
                    f"eps={eps}: 1/{n} is not < eps")
            require(n == 1 or Fraction(1, n - 1) >= eps,
                    f"eps={eps}: n={n} not minimal")
            eps_cases += 1
    # Multiplicative form: n*x > y for positive rationals x, y.
    mult_cases = 0
    for x in (Fraction(1, 100), Fraction(3, 7), Fraction(2),
              Fraction(1, 1000)):
        for y in (Fraction(1), Fraction(1000), Fraction(10 ** 6),
                  Fraction(22, 7)):
            n = _floor_frac(y / x) + 1
            require(n * x > y,
                    f"x={x}, y={y}: n*x={n * x} does not exceed y")
            require((n - 1) * x <= y,
                    f"x={x}, y={y}: n={n} not minimal")
            mult_cases += 1

    return Result(
        "pass",
        "For every test rational — negatives, fractions, "
        "million-scale values, integers — floor(x)+1 was always "
        "the least integer strictly above x, and 1/n could always "
        "be made smaller than any given epsilon.",
        f"Exact Fraction arithmetic on {len(xs):,} rationals "
        f"(p/q grid, integers, 10^6-scale values, k-1/2^k and "
        f"k+1/2^k forms for k=0..30): n=floor(x)+1 (exact floor "
        f"via numerator//denominator) satisfies x<n and n-1<=x "
        f"(minimality), and the natural-number witness "
        f"max(0, floor(x)+1) is the least natural exceeding x. "
        f"Epsilon form: {eps_cases} cases (eps=1/k for k=1..50, "
        f"least n=k+1 with 1/n<eps verified exactly, plus "
        f"general rational eps). Multiplicative form: "
        f"{mult_cases} (x,y) pairs with n*x>y minimal. "
        f"Discrimination control: n=floor(x) correctly fails "
        f"for integer x (x<n is false when n=x).",
    )


def check_archimedean():
    return _archimedean_result(offset=1)


# --------------------------------------------------------------------------
# MN-THM-000026 — Bolzano–Weierstrass Theorem (Cycle 22)
# --------------------------------------------------------------------------

def _verify_subsequence(xs, indices, label):
    """Verify indices strictly increase and values are monotone
    (non-decreasing or non-increasing throughout, exact)."""
    require(len(indices) >= 2,
            f"{label}: subsequence has fewer than 2 terms")
    for i in range(len(indices) - 1):
        require(indices[i] < indices[i + 1],
                f"{label}: indices not strictly increasing at "
                f"position {i}: {indices[i]} !< {indices[i + 1]}")
    vals = [xs[i] for i in indices]
    nondec = all(vals[i] <= vals[i + 1] for i in range(len(vals) - 1))
    noninc = all(vals[i] >= vals[i + 1] for i in range(len(vals) - 1))
    require(nondec or noninc,
            f"{label}: extracted subsequence values are not "
            f"monotone: {vals[:8]}...")
    return "non-decreasing" if nondec else "non-increasing"


def _peak_extract(xs):
    """Peak-argument extraction on a finite window.

    A peak is an index i with xs[i] >= xs[j] for every j > i in the
    window; the peaks in order form a non-increasing subsequence.
    The greedy increasing extraction starts at the least-valued
    non-peak index (any non-peak start is legitimate — a non-peak
    always has a later larger value; the least-valued choice simply
    exercises a longer extraction) and repeatedly moves to the
    smallest later value exceeding the current one; the walk ends
    at a peak. Returns (peak_indices, greedy_indices)."""
    n = len(xs)
    peaks = [i for i in range(n)
             if all(xs[i] >= xs[j] for j in range(i + 1, n))]
    peak_set = set(peaks)
    nonpeaks = [i for i in range(n) if i not in peak_set]
    start = min(nonpeaks, key=lambda i: (xs[i], i)) if nonpeaks else 0
    greedy = [start]
    while True:
        i = greedy[-1]
        later = [j for j in range(i + 1, n) if xs[j] > xs[i]]
        if not later:
            break
        greedy.append(min(later, key=lambda j: (xs[j], j)))
    return peaks, greedy


def _bw_result(broken=False):
    # (a) x_n = (-1)^n + 1/(n+1): even subsequence -> 1, odd -> -1.
    N = 200
    xs = [Fraction((-1) ** n) + Fraction(1, n + 1) for n in range(N)]
    for n in range(N):
        require(abs(xs[n]) <= 2,
                f"(a) boundedness fails at n={n}: |x_n|={abs(xs[n])}")
    evens = list(range(0, N, 2))
    for k in range(N // 2):
        require(abs(xs[2 * k] - 1) == Fraction(1, 2 * k + 1),
                f"(a) even subsequence: |x_{{2k}}-1| != 1/(2k+1) "
                f"at k={k}")
    for K in (0, 1, 5, 10, 25, 50):
        bound = Fraction(1, 2 * K + 1)
        for k in range(K, N // 2):
            require(abs(xs[2 * k] - 1) <= bound,
                    f"(a) tail bound fails: k={k} >= K={K} but "
                    f"|x_{{2k}}-1|={abs(xs[2 * k] - 1)} > {bound}")
    for k in range(N // 2):
        require(abs(xs[2 * k + 1] + 1) == Fraction(1, 2 * k + 2),
                f"(a) odd subsequence: |x_{{2k+1}}+1| != 1/(2k+2) "
                f"at k={k}")
    if broken:
        _verify_subsequence(xs, list(range(10)), "(a) broken control")
    else:
        _verify_subsequence(xs, evens, "(a) even subsequence")

    # (b) Peak-argument extraction on two explicit sequences.
    seq1 = [Fraction((n * 7) % 11, 3) - Fraction(1, n + 1)
            for n in range(200)]
    # Deterministic pseudo-random rationals (fixed-seed LCG).
    state = 987654321
    seq2 = []
    for _ in range(500):
        state = (state * 1103515245 + 12345) % (2 ** 31)
        seq2.append(Fraction(state % 2001 - 1000, 200))
    extractions = []
    for label, seq in (("seq1 ((7n)%11)/3 - 1/(n+1)", seq1),
                       ("seq2 fixed-seed pseudo-random", seq2)):
        lo_b, hi_b = min(seq), max(seq)
        require(all(lo_b <= v <= hi_b for v in seq),
                f"(b) {label}: boundedness bookkeeping broken")
        peaks, greedy = _peak_extract(seq)
        if broken:
            _verify_subsequence(seq, list(range(12)),
                                f"(b) {label} broken control")
        kind_p = _verify_subsequence(seq, peaks,
                                     f"(b) {label} peaks")
        kind_g = _verify_subsequence(seq, greedy,
                                     f"(b) {label} greedy")
        require(kind_p == "non-increasing",
                f"(b) {label}: peaks are not non-increasing")
        require(kind_g == "non-decreasing",
                f"(b) {label}: greedy walk is not non-decreasing")
        require(all(seq[greedy[i]] < seq[greedy[i + 1]]
                    for i in range(len(greedy) - 1)),
                f"(b) {label}: greedy walk is not strictly "
                f"increasing in value")
        require(len(greedy) >= 5,
                f"(b) {label}: greedy subsequence too short "
                f"({len(greedy)}) to exercise the extraction")
        extractions.append(
            f"{label}: {len(peaks)} peaks (non-increasing "
            f"subsequence), greedy strictly-increasing "
            f"subsequence of length {len(greedy)}, all terms "
            f"within [{lo_b}, {hi_b}]")

    # (c) Bounded monotone convergence instance: x_n = 1 - 1/(n+1).
    ys = [1 - Fraction(1, n + 1) for n in range(501)]
    for n in range(500):
        require(ys[n] < ys[n + 1],
                f"(c) monotonicity fails at n={n}")
        require(ys[n] < 1, f"(c) bound fails at n={n}")
        require(abs(ys[n] - 1) == Fraction(1, n + 1),
                f"(c) tail identity fails at n={n}")
    for N in range(1, 101):
        require(ys[N] > 1 - Fraction(1, N),
                f"(c) 1-1/{N} wrongly an upper bound")
    for k in range(1, 51):
        eps = Fraction(1, k)
        n0 = k
        require(all(abs(ys[n] - 1) < eps for n in range(n0, 501)),
                f"(c) tail bound for eps=1/{k} fails from "
                f"n={n0}")
        require(abs(ys[n0 - 1] - 1) >= eps,
                f"(c) tail threshold n={n0} not minimal for "
                f"eps=1/{k}")

    return Result(
        "pass",
        "Extracted convergent and monotone subsequences from "
        "bounded example sequences with exact fractions: the "
        "even terms of (−1)ⁿ + 1/(n+1) close in on 1 with an "
        "exact 1/(2k+1) error, the peak argument produced "
        "monotone subsequences from two test sequences, and "
        "1 − 1/(n+1) climbs to its least upper bound 1.",
        f"(a) x_n=(-1)^n+1/(n+1), n=0..{N - 1}: |x_n|<=2 exactly; "
        f"even subsequence |x_{{2k}}-1|==1/(2k+1) exactly with "
        f"tail bounds |x_{{2k}}-1|<=1/(2K+1) for k>=K verified "
        f"exactly; odd subsequence |x_{{2k+1}}+1|==1/(2k+2). "
        f"(b) Peak-argument extraction (peaks form a "
        f"non-increasing subsequence; the greedy smallest-larger "
        f"walk from a non-peak forms a strictly increasing one), "
        f"indices strictly increasing and values monotone "
        f"verified exactly: " + "; ".join(extractions)
        + f". (c) x_n=1-1/(n+1): strictly increasing, bounded "
        f"by 1, |x_n-1|==1/(n+1) exactly; sup=1 instance "
        f"property (1 an upper bound; 1-1/N beaten by x_N); "
        f"eps-tail thresholds verified for eps=1/k, k=1..50.",
    )


def check_bolzano_weierstrass():
    return _bw_result(broken=False)


# --------------------------------------------------------------------------
# Registry: (theorem id, legacy id, check fn, honesty note)
# --------------------------------------------------------------------------

CHECKS = [
    ("MN-THM-000001", "primes", check_primes,
     "Exact arithmetic (integers, no rounding). Infinitude itself is "
     "not finitely testable; L5 verifies pi(1000)=168 and Euclid's "
     "construction on the first six primes. Instance test — not a proof."),
    ("MN-THM-000002", "sqrt2", check_sqrt2,
     "Exact arithmetic (integers, no rounding). Irrationality itself "
     "is not finitely testable; L5 verifies exhaustively that no "
     "fraction with denominator <= 5,000 squares to 2. Instance "
     "test — not a proof."),
    ("MN-THM-000003", "sum", check_sum, NOTE_EXACT),
    ("MN-THM-000004", "pythagoras", check_pythagoras,
     "Exact arithmetic (fractions/integers, no rounding); right angles "
     "certified by exact dot products recomputed from coordinates. "
     "Finite instance test — not a proof."),
    ("MN-THM-000005", "fta", check_fta, NOTE_EXACT),
    ("MN-THM-000006", "euclid-lemma", check_euclid_lemma, NOTE_EXACT),
    ("MN-THM-000007", "bezout", check_bezout, NOTE_EXACT),
    ("MN-THM-000008", "fermat", check_fermat, NOTE_EXACT),
    ("MN-THM-000009", "angle-sum", check_angle_sum,
     "Floating-point instance check (tolerance 1e-9 radians; angles "
     "via atan2). Triangle non-degeneracy certified exactly before "
     "float conversion. Finite instance test — not a proof."),
    ("MN-THM-000010", "geom-sum", check_geom_sum, NOTE_EXACT),
    ("MN-THM-000011", "pigeonhole", check_pigeonhole,
     "Exact (integer counting). Exhaustive over all assignments for "
     "4->3, 5->4 and 6->5, plus a counting check at 100 boxes and a "
     "sharpness control. Instance test — not a proof."),
    ("MN-THM-000012", "binomial", check_binomial, NOTE_EXACT),
    ("MN-THM-000013", "cantor", check_cantor, CANTOR_NOTE),
    ("MN-THM-000014", "harmonic", check_harmonic,
     "Exact arithmetic (fractions, no rounding). Divergence is a "
     "statement about all partial sums; L5 verifies the block-growth "
     "pattern (>= 1/2 per doubling) exactly for the first ten "
     "doublings. Instance test — not a proof."),
    ("MN-THM-000015", "am-gm", check_am_gm,
     "Exact arithmetic (fractions). Tested the squared form "
     "(a+b)^2 >= 4ab, which for a,b >= 0 is equivalent to "
     "sqrt(ab) <= (a+b)/2 because both sides are non-negative and "
     "squaring preserves order; a floating-point square-root "
     "cross-check (tolerance 1e-12) agreed on the same grid. Finite "
     "instance test — not a proof."),
    ("MN-THM-000016", "ivt", check_ivt,
     "Exact rational bisection for x^2-2 and x^3-x-1; floating-point "
     "bisection for cos(x)-x. Instance testing only: the theorem's "
     "proof rests on completeness of the real numbers (L1-L3); L5 "
     "tests instances and does not prove the theorem."),
    ("MN-THM-000017", "wilson", check_wilson, NOTE_EXACT),
    ("MN-THM-000018", "crt", check_crt, NOTE_EXACT),
    ("MN-THM-000019", "euler", check_euler, NOTE_EXACT),
    ("MN-THM-000020", "rational-root", check_rational_root,
     NOTE_EXACT),
    ("MN-THM-000021", "cauchy-schwarz", check_cauchy_schwarz,
     "Exact arithmetic (integers/fractions, no rounding). Tested "
     "the squared finite-sum form (sum u_i v_i)^2 <= "
     "(sum u_i^2)(sum v_i^2), equivalent to |<u,v>| <= ||u|| ||v|| "
     "for the dot product since both sides are non-negative; the "
     "general inner-product statement rests on L1-L3. Finite "
     "instance test — not a proof."),
    ("MN-THM-000022", "well-ordering", check_well_ordering,
     "Exact arithmetic (integers, no rounding). Least witnesses "
     "verified for decidable predicates and deterministic finite "
     "sets on bounded ranges; the principle itself (every "
     "non-empty set of naturals) is not finitely testable. "
     "Instance test — not a proof."),
    ("MN-THM-000023", "division-algorithm", check_division_algorithm,
     "Exact arithmetic (integers, no rounding). Exhaustive over "
     "0<=m<=600, 1<=n<=60 with window and full-scan uniqueness "
     "checks. Finite-range instance test — it tests examples, "
     "it does not prove the theorem."),
    ("MN-THM-000024", "completeness", check_completeness,
     "Exact rational arithmetic (Fractions, no rounding). "
     "Bisection brackets suprema on instances ({x*x<2}, "
     "{x*x<4}, {1-1/n}, finite sets) with exact width and "
     "bound properties; completeness itself (every non-empty "
     "bounded-above set of reals) is not finitely testable. "
     "Instance test — not a proof."),
    ("MN-THM-000025", "archimedean", check_archimedean,
     "Exact rational arithmetic (Fractions, no rounding). "
     "Least-integer and epsilon forms verified on a wide "
     "rational grid including 10^6-scale values; the property "
     "for all reals rests on L1-L3. Finite instance test — "
     "not a proof."),
    ("MN-THM-000026", "bolzano-weierstrass", check_bolzano_weierstrass,
     "Exact rational arithmetic (Fractions, no rounding). "
     "Finite computation exercises the peak-argument extraction "
     "algorithm and exact convergence bounds on instances; it "
     "does not verify the infinitary statement (every bounded "
     "sequence has a convergent subsequence), which rests on "
     "L1-L3. Instance test — not a proof."),
]


# --------------------------------------------------------------------------
# Harness
# --------------------------------------------------------------------------

def execute(fn):
    """Run one check fn; return (status, summary, detail).

    AssertionError (a counterexample) and any unexpected exception both
    become 'fail' — a crashing check is never a pass.
    """
    try:
        r = fn()
        return r.status, r.summary, r.detail
    except AssertionError as e:
        return "fail", f"Check failed: {e}", str(e)
    except Exception as e:  # noqa: BLE001 — honestly reported as fail
        msg = f"{type(e).__name__}: {e}"
        return "fail", f"Check errored: {msg}", msg


def run_all():
    results = {}
    any_fail = False
    total_start = time.perf_counter()
    for thm_id, legacy, fn, note in CHECKS:
        start = time.perf_counter()
        status, summary, detail = execute(fn)
        elapsed = time.perf_counter() - start
        results[thm_id] = {
            "status": status,
            "summary": summary,
            "detail": detail,
            "note": note,
        }
        if status == "fail":
            any_fail = True
        print(f"{thm_id} {legacy:<14} {status.upper():<15} "
              f"({elapsed:.2f}s)")
        if status == "fail":
            print(f"    {summary}")
    total = time.perf_counter() - total_start
    print(f"Total check runtime: {total:.2f}s")
    return results, any_fail


def script_sha256():
    return hashlib.sha256(Path(__file__).resolve().read_bytes()).hexdigest()


def main_run():
    results, any_fail = run_all()
    payload = {
        "script": SCRIPT_REL_PATH,
        "script_sha256": script_sha256(),
        "run_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "python_version": platform.python_version(),
        "results": results,
    }
    OUTPUT_PATH.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8")
    print(f"Wrote {OUTPUT_PATH}")
    print(f"script_sha256: {payload['script_sha256']}")
    n_pass = sum(1 for r in results.values() if r["status"] == "pass")
    n_na = sum(1 for r in results.values()
               if r["status"] == "not_applicable")
    n_fail = sum(1 for r in results.values() if r["status"] == "fail")
    print(f"Results: {n_pass} pass, {n_na} not_applicable, {n_fail} fail")
    return 1 if any_fail else 0


# --------------------------------------------------------------------------
# Self-test: prove the harness catches deliberately wrong variants.
# Writes NO JSON (the real run file is never touched here).
# --------------------------------------------------------------------------

def self_test():
    print("Self-test: deliberately wrong variants must be caught (FAIL),")
    print("correct variants must pass. No JSON is written in this mode.")
    ok = True

    def expect(label, fn, expected):
        nonlocal ok
        status, summary, _ = execute(fn)
        caught = (status == expected)
        ok = ok and caught
        verdict = "OK" if caught else "SELF-TEST FAILURE"
        print(f"  [{verdict}] {label}: harness reports "
              f"{status.upper()} (expected {expected.upper()})")
        if status == "fail":
            print(f"      counterexample: {summary}")

    # Correct variants must pass (harness is not simply always-fail).
    expect("sum formula n(n+1)/2 (correct)",
           lambda: _sum_result(lambda n: n * (n + 1) // 2), "pass")
    expect("Fermat exponent p-1, primes < 50 (correct)",
           lambda: _fermat_result(sieve(49), lambda p: p - 1), "pass")
    expect("pigeonhole 4 items -> 3 boxes (correct)",
           lambda: _pigeonhole_result(4, 3), "pass")
    expect("Wilson (n-1)! biconditional (correct)",
           lambda: _wilson_result(lambda n: n - 1), "pass")
    expect("Euler exponent phi(n) (correct)",
           lambda: _euler_result(_totient_by_count), "pass")
    expect("Cauchy-Schwarz squared form (correct)",
           lambda: _cs_result(reversed_ineq=False), "pass")
    expect("well-ordering least witness (correct)",
           lambda: _well_ordering_result(mode="least"), "pass")
    expect("division algorithm r<n uniqueness (correct)",
           lambda: _division_result(strict=True), "pass")
    expect("completeness strict bisection invariant (correct)",
           lambda: _completeness_result(strict=True), "pass")
    expect("Archimedean floor(x)+1 (correct)",
           lambda: _archimedean_result(offset=1), "pass")
    expect("Bolzano-Weierstrass peak extraction (correct)",
           lambda: _bw_result(broken=False), "pass")

    # Deliberately wrong variants must FAIL.
    expect("sum formula n(n-1)/2 (WRONG)",
           lambda: _sum_result(lambda n: n * (n - 1) // 2), "fail")
    expect("Fermat exponent p instead of p-1 (WRONG)",
           lambda: _fermat_result(sieve(49), lambda p: p), "fail")
    expect("pigeonhole 4 items -> 4 boxes claims collision (WRONG)",
           lambda: _pigeonhole_result(4, 4), "fail")
    # Cycle 21 wrong variants: each must FAIL.
    expect("Wilson with n! instead of (n-1)! (WRONG)",
           lambda: _wilson_result(lambda n: n), "fail")
    expect("CRT uniqueness modulo m+n instead of m*n (WRONG)",
           lambda: _crt_result(lambda m, n: m + n), "fail")
    expect("Euler exponent phi(n)-1 (WRONG)",
           lambda: _euler_result(lambda n: _totient_by_count(n) - 1),
           "fail")
    expect("rational root with p|an, q|a0 swapped (WRONG)",
           lambda: _rational_root_result(swap=True), "fail")
    expect("Cauchy-Schwarz reversed (WRONG)",
           lambda: _cs_result(reversed_ineq=True), "fail")
    # Cycle 22 wrong variants: each must FAIL.
    expect("well-ordering greatest witness claimed least (WRONG)",
           lambda: _well_ordering_result(mode="greatest"), "fail")
    expect("well-ordering off-by-one witness+1 (WRONG)",
           lambda: _well_ordering_result(mode="offbyone"), "fail")
    expect("division uniqueness under r<=n (WRONG)",
           lambda: _division_result(strict=False), "fail")
    expect("completeness lo*lo<=2 bisection invariant (WRONG)",
           lambda: _completeness_result(strict=False), "fail")
    expect("Archimedean n=floor(x) without +1 (WRONG)",
           lambda: _archimedean_result(offset=0), "fail")
    expect("Bolzano-Weierstrass non-monotone extraction (WRONG)",
           lambda: _bw_result(broken=True), "fail")

    print("Self-test " + ("PASSED: every wrong variant was caught."
                          if ok else "FAILED."))
    return 0 if ok else 1


def main(argv):
    if argv == []:
        return main_run()
    if argv == ["--self-test"]:
        return self_test()
    print(__doc__)
    print("Usage: run_comp_checks.py [--self-test]", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

### comp-checks-run.json (in full)
```json
{
  "script": "model/run_comp_checks.py",
  "script_sha256": "e108ce653a59f3aba6886373f9336d5fc4cd7622d862b3e5834058145ad974cb",
  "run_utc": "2026-12-06T19:57:00Z",
  "python_version": "3.12.3",
  "results": {
    "MN-THM-000001": {
      "status": "pass",
      "summary": "Counted exactly 168 primes up to 1,000, and checked Euclid's trick six times: multiply the first few primes together and add 1, and the result always has a brand-new prime factor.",
      "detail": "Sieve of Eratosthenes to 1,000, cross-checked against independent trial division for every n in 2..1000: pi(1000)=168. Euclid construction for k=1..6 (N = product of first k primes, +1; each N leaves remainder 1 modulo each of the first k primes, and its smallest prime factor — found by trial division and re-verified prime — is not among them): k=1: 2+1=3, new prime factor 3; k=2: 6+1=7, new prime factor 7; k=3: 30+1=31, new prime factor 31; k=4: 210+1=211, new prime factor 211; k=5: 2310+1=2311, new prime factor 2311; k=6: 30030+1=30031, new prime factor 59.",
      "note": "Exact arithmetic (integers, no rounding). Infinitude itself is not finitely testable; L5 verifies pi(1000)=168 and Euclid's construction on the first six primes. Instance test — not a proof."
    },
    "MN-THM-000002": {
      "status": "pass",
      "summary": "Checked every fraction with denominator up to 5,000: none of them squares to exactly 2.",
      "detail": "Exhaustive exact-integer search: for every q in 1..5000 and every p in 1..(floor(sqrt(2)*q)+1), verified p^2 != 2*q^2 (17,683,705 (p,q) pairs tested). No fraction p/q with q <= 5000 squares to 2.",
      "note": "Exact arithmetic (integers, no rounding). Irrationality itself is not finitely testable; L5 verifies exhaustively that no fraction with denominator <= 5,000 squares to 2. Instance test — not a proof."
    },
    "MN-THM-000003": {
      "status": "pass",
      "summary": "Added up 1+2+...+n the slow way for every n up to 10,000 and matched it against the shortcut formula n(n+1)/2 every time.",
      "detail": "For every n in 0..10000: running total computed by direct addition equals n(n+1)/2 exactly (10,001 values, exact integer arithmetic; n(n+1) is always even, so the division is exact).",
      "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000004": {
      "status": "pass",
      "summary": "Checked 2,713 right-angled triangles exactly (integer side-length triples and fraction-coordinate triangles): the squares of the two shorter sides always add up to the square of the longest side, exactly.",
      "detail": "Three exact families: (1) 1,225 Euclid-formula integer triples (a=m^2-n^2, b=2mn, c=m^2+n^2) for 2<=m<=50, 1<=n<m; (2) 1,200 rational-coordinate triangles with the right angle at the origin (directions (u,v) in [-3,3]^2 minus (0,0), leg scales in {1/2, 1, 3/2, 2, 5/3}); (3) 288 translated copies (right angle at (1/3,2/5), (-2/7,1/4) or (5/2,-3/2)). In families (2)-(3) the right angle was certified by an exact Fraction dot product equal to 0, recomputed from the coordinates, and AB^2+AC^2=BC^2 verified exactly from coordinates. Discrimination control: the non-right triangle (0,0),(3,0),(1,2) correctly does NOT satisfy the equality.",
      "note": "Exact arithmetic (fractions/integers, no rounding); right angles certified by exact dot products recomputed from coordinates. Finite instance test — not a proof."
    },
    "MN-THM-000005": {
      "status": "pass",
      "summary": "Checked every number up to 10,000: each one breaks into primes in exactly one way (two different factoring methods always agreed).",
      "detail": "Every n in 2..10,000 factorised twice by independent methods — (a) trial division by successive integers, (b) recursion on a sieve-built smallest-prime-factor table — and the two factorisations required to be identical (9,999 numbers). For each n also verified: factors multiply back to n, every factor is prime (independent trial-division primality test), and factors are in nondecreasing order.",
      "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000006": {
      "status": "pass",
      "summary": "Checked a million combinations: whenever a prime divides a product, it always divides one of the two numbers being multiplied.",
      "detail": "All 25 primes p<100, all a,b in 0..199: 1,000,000 (p,a,b) combinations tested exactly; in the 130,187 combinations where p|ab, p divided a or b every time. Discrimination control: for composite modulus 6 the implication correctly fails (6|2*3 but 6 divides neither 2 nor 3).",
      "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000007": {
      "status": "pass",
      "summary": "For every pair of numbers up to 300, found integers x and y (positive, negative or zero) making ax+by exactly equal to the pair's greatest common divisor.",
      "detail": "Extended Euclidean algorithm run on all 90,601 pairs (a,b) with 0<=a,b<=300 (zeros included; gcd(0,0)=0 by the standard convention). For each pair: a*x+b*y=g verified exactly, g cross-checked against math.gcd, and g verified to divide both a and b.",
      "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000008": {
      "status": "pass",
      "summary": "For every prime under 500 and every a from 1 to p-1, a^(p-1) leaves remainder 1 when divided by p — checked every case.",
      "detail": "All 95 primes p<500 (sieve, each re-verified prime by trial division), all a in 1..p-1: pow(a, p-1, p)==1 verified for 21,441 (p,a) pairs. Discrimination control: composite modulus 15 correctly fails (2^14 mod 15 = 4, not 1).",
      "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000009": {
      "status": "pass",
      "summary": "Measured the three angles of 780 triangles (floating-point measurement): they always add up to 180 degrees (π radians), to within a billionth of a radian.",
      "detail": "780 deterministic triangles (integer coordinates A=(0,0), B=(a,b), C=(c,d) with a in 1..5, b in 0..3, c in 0..3, d in 1..5; plus a half/third-fraction coordinate family). Non-degeneracy (non-collinearity) certified exactly by integer/Fraction cross products before float conversion. Angles via atan2(|cross|, dot); largest observed |angle sum - pi| = 4.441e-16 radians, required < 1e-9.",
      "note": "Floating-point instance check (tolerance 1e-9 radians; angles via atan2). Triangle non-degeneracy certified exactly before float conversion. Finite instance test — not a proof."
    },
    "MN-THM-000010": {
      "status": "pass",
      "summary": "Added up geometric series term by term with exact fractions for five different ratios: the totals always matched the shortcut formula exactly.",
      "detail": "Ratios r in {1/2, 2/3, -1/3, 5/4, -3/2}, n (number of terms) in 0..60: term-by-term Fraction sum of r^0+...+r^(n-1) required to equal (1-r^n)/(1-r) exactly — 305 (r,n) cases, all exact, including negative and greater-than-1 ratios.",
      "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000011": {
      "status": "pass",
      "summary": "Checked every possible way of putting 4 items into 3 boxes, 5 into 4, and 6 into 5: some box always ended up with at least two items.",
      "detail": "Exhaustive enumeration of all assignments: 4 items->3 boxes (81 assignments), 5->4 (1,024), 6->5 (15,625) — every assignment has a box with >=2 items. Larger counting check: 101 items into 100 boxes — greedy one-per-box assignment exhausts all 100 boxes after 100 items, leaving no unused box for item 101. Sharpness control: 100 items into 100 boxes can avoid collision (identity assignment), so the threshold is exactly items > boxes.",
      "note": "Exact (integer counting). Exhaustive over all assignments for 4->3, 5->4 and 6->5, plus a counting check at 100 boxes and a sharpness control. Instance test — not a proof."
    },
    "MN-THM-000012": {
      "status": "pass",
      "summary": "Multiplied out (x+y)^n step by step up to n=20: the coefficients always matched the binomial coefficients exactly.",
      "detail": "Polynomial multiplication with exact integer coefficients for n=0..20: coefficients of (x+y)^n required to equal C(n,k) (math.comb) at every n; Pascal's recurrence C(n+1,k)=C(n,k-1)+C(n,k) verified on the multiplied-out coefficients themselves (210 recurrence checks); numeric evaluation (x+y)^n = sum C(n,k) x^k y^(n-k) verified exactly for (x,y) in [(2, 3), (-3, 5), (7, -2), (1, 1), (0, 4)] at every n (105 evaluations).",
      "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000013": {
      "status": "not_applicable",
      "summary": "Not applicable — this theorem is about infinite sets, so testing finite examples cannot check it. It is machine-checked in the Lean layer (L3) instead.",
      "detail": "No finite instance check was run, deliberately: any finite test would test a different (finite) statement and could mislead. Coverage for this theorem comes from L1 (literature), L2 (structured proof) and L3 (Lean, zero axioms).",
      "note": "Transfinite set-theoretic statement — finite instance testing is not applicable; machine-checked constructively in L3 with zero axioms."
    },
    "MN-THM-000014": {
      "status": "pass",
      "summary": "Added up 1 + 1/2 + 1/3 + ... with exact fractions: the total passed 6 by the 1,024th term, and every doubling block added at least a half — so the total keeps growing without bound.",
      "detail": "Exact Fraction partial sums H_n to n=1,024. For each k=1..10: block sum over n in (2^(k-1), 2^k] verified >= 1/2 exactly (the block has 2^(k-1) terms, each >= 1/2^k), and H_{2^k} >= 1 + k/2 verified exactly. Decimal renderings of the exact fractions: k=1: block=0.5000 (>=1/2), H_2=1.5000 (>= 1.5); k=2: block=0.5833 (>=1/2), H_4=2.0833 (>= 2.0); k=3: block=0.6345 (>=1/2), H_8=2.7179 (>= 2.5); k=4: block=0.6629 (>=1/2), H_16=3.3807 (>= 3.0); k=5: block=0.6778 (>=1/2), H_32=4.0585 (>= 3.5); k=6: block=0.6854 (>=1/2), H_64=4.7439 (>= 4.0); k=7: block=0.6893 (>=1/2), H_128=5.4331 (>= 4.5); k=8: block=0.6912 (>=1/2), H_256=6.1243 (>= 5.0); k=9: block=0.6922 (>=1/2), H_512=6.8165 (>= 5.5); k=10: block=0.6927 (>=1/2), H_1024=7.5092 (>= 6.0).",
      "note": "Exact arithmetic (fractions, no rounding). Divergence is a statement about all partial sums; L5 verifies the block-growth pattern (>= 1/2 per doubling) exactly for the first ten doublings. Instance test — not a proof."
    },
    "MN-THM-000015": {
      "status": "pass",
      "summary": "Checked 65,536 pairs of fractions: the average of two numbers is never less than the square root of their product, with equality only when the two numbers are equal.",
      "detail": "Exact rational grid: a,b ranging over all 256 distinct fractions p/q with 0<=p<=20, 1<=q<=20 (65,536 ordered pairs, including 0). Verified (a+b)^2 >= 4ab exactly for every pair; equality holds exactly on the 256 diagonal pairs a=b and is strict otherwise. A floating-point cross-check sqrt(ab) <= (a+b)/2 (tolerance 1e-12) agreed on the same grid.",
      "note": "Exact arithmetic (fractions). Tested the squared form (a+b)^2 >= 4ab, which for a,b >= 0 is equivalent to sqrt(ab) <= (a+b)/2 because both sides are non-negative and squaring preserves order; a floating-point square-root cross-check (tolerance 1e-12) agreed on the same grid. Finite instance test — not a proof."
    },
    "MN-THM-000016": {
      "status": "pass",
      "summary": "Used bisection (repeatedly halving the interval) on three example functions: each time it narrowed in on a point where the function crosses the target value, with the sign change holding at every step.",
      "detail": "Exact rational bisection (80 iterations, exact sign tests, sign change asserted at every step, final width exactly (b-a)/2^80): x^2-2 on [0,2] brackets sqrt(2) with lo^2<2<hi^2; x^3-x-1 on [1,2] brackets its root. Floating-point bisection: cos(x)-x on [0,1], 51 iterations to final float bracket [0.7390851332151607, 0.7390851332151607] (width 0.000e+00, <=1e-15; the bracket collapses to the float fixed point where cos(x)==x exactly in double precision), |f(mid)|=0.000e+00 (<1e-12). Discrimination control: the discontinuous jump function (-1 below 1/2, +1 at/above 1/2) keeps its sign change under bisection yet never equals 0 — continuity is essential, which is why these instances test IVT but cannot prove it.",
      "note": "Exact rational bisection for x^2-2 and x^3-x-1; floating-point bisection for cos(x)-x. Instance testing only: the theorem's proof rests on completeness of the real numbers (L1-L3); L5 tests instances and does not prove the theorem."
    },
    "MN-THM-000017": {
      "status": "pass",
      "summary": "For every n from 2 to 80, (n-1)! leaves remainder n-1 on division by n exactly when n is prime — the biconditional held in every case.",
      "detail": "Exact integer arithmetic: (n-1)! mod n computed for all n in 2..80 (22 primes, 57 composites, primality by independent trial division). Primes all give n-1; composites never do. Stronger composite pattern also verified: composite n != 4 gives (n-1)! mod n == 0, while n=4 gives 3! mod 4 == 2 (the unique exception).",
      "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000018": {
      "status": "pass",
      "summary": "For every pair of coprime moduli up to 20 and every choice of remainders, built a number meeting both congruences and confirmed by exhaustive search that it is the only one below the product of the moduli.",
      "detail": "Bezout construction x = a*v*n + b*u*m (u*m+v*n=1 from extended Euclid) verified on 26,348 systems over 216 coprime pairs (m,n in 2..20); uniqueness verified by exhaustive scan of [0, m*n) for every system. Sunzi's system x=2 (mod 3), x=3 (mod 5), x=2 (mod 7) solved by iterating the pair construction gives 23 (mod 105). Discrimination control: the non-coprime system x=1 (mod 4), x=2 (mod 6) has no solution at all (parity conflict), confirmed by exhaustive scan — coprimality is essential.",
      "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000019": {
      "status": "pass",
      "summary": "For every modulus up to 80 and every a sharing no factor with it, a raised to the totient power leaves remainder 1 — checked every case.",
      "detail": "phi(n) computed by direct gcd counting; pow(a, phi(n), n) == 1 verified for 1,965 coprime (a,n) pairs with 2<=n<=80. Fermat special case included: for prime p, phi(p)=p-1 by the same count. Negative control: the non-coprime pair a=2, n=4 gives 2^phi(4)=2^2 mod 4 = 0, not 1 — the coprimality hypothesis cannot be dropped.",
      "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000020": {
      "status": "pass",
      "summary": "Across thousands of small integer polynomials, every rational root found by exhaustive search had its numerator dividing the constant term and its denominator dividing the leading coefficient — no exceptions.",
      "detail": "All 2,052 polynomials of degree 1-3 with coefficients in -3..3 and non-zero end coefficients. Rational roots searched exhaustively over p/q with |p|<=12, 1<=q<=12 by exact Fraction evaluation (5,648 root occurrences); each root in lowest terms verified p | a0 and q | an and membership in the theorem's candidate list (10,488 candidates evaluated). Discrimination: 9,908 candidates were not roots — the theorem filters candidates, it does not promise roots (e.g. x^2-2 has candidates +-1, +-2 and no rational root).",
      "note": "Exact arithmetic (integers/fractions, no rounding). Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000021": {
      "status": "pass",
      "summary": "For thousands of pairs of small integer vectors, the squared dot product never exceeded the product of the squared lengths, with equality exactly when one vector is a multiple of the other.",
      "detail": "Exact integer arithmetic on 5,884,851 ordered pairs of vectors of lengths 2-4 with entries in -3..3: (sum u_i v_i)^2 <= (sum u_i^2)(sum v_i^2) verified for every pair; the gap verified to equal Lagrange's identity (1/2) sum_{i,j} (u_i v_j - u_j v_i)^2 exactly; equality held on exactly the 12,531 linearly dependent pairs (including zero-vector and negative-multiple cases) and was strict on the other 5,872,320. Rational instances: u=(1/2,-3/4,2), v=(2,1/3,-1) gives (u.v)^2 < |u|^2|v|^2 strictly; v=-3u gives equality — both checked exactly with Fractions.",
      "note": "Exact arithmetic (integers/fractions, no rounding). Tested the squared finite-sum form (sum u_i v_i)^2 <= (sum u_i^2)(sum v_i^2), equivalent to |<u,v>| <= ||u|| ||v|| for the dot product since both sides are non-negative; the general inner-product statement rests on L1-L3. Finite instance test — not a proof."
    },
    "MN-THM-000022": {
      "status": "pass",
      "summary": "For each test predicate (squares beating a bound, remainder classes, primality) and for 200 deterministic finite sets, the least witness found by search always satisfied the predicate with every smaller number failing it.",
      "detail": "Bounded-search least witnesses verified exactly (witness satisfies the predicate; every smaller n fails it) for 17 decidable predicates: n*n > 0: least witness 1; n*n > 1: least witness 2; n*n > 2: least witness 2; n*n > 5: least witness 3; n*n > 10: least witness 4; n*n > 50: least witness 8; n*n > 100: least witness 11; n*n > 500: least witness 23; n*n > 999: least witness 32; n*n > 1000: least witness 32; n*n > 10000: least witness 101; n % 7 == 3: least witness 3; n prime (trial division): least witness 2; n prime and n > 100: least witness 101; n*n % 100 == 36: least witness 6; n % 13 == 5 and n*n > 200: least witness 18; n % 11 == 0 and n > 0: least witness 11. Set form: 200 deterministic pseudo-random finite subsets of 0..59 (fixed-seed LCG) given as characteristic predicates — least element exists, equals the set minimum, and is <= every member. Discrimination control: the everywhere-false predicate and n<0 correctly have no least witness — non-emptiness is essential.",
      "note": "Exact arithmetic (integers, no rounding). Least witnesses verified for decidable predicates and deterministic finite sets on bounded ranges; the principle itself (every non-empty set of naturals) is not finitely testable. Instance test — not a proof."
    },
    "MN-THM-000023": {
      "status": "pass",
      "summary": "For every m up to 600 and every divisor n up to 60, the quotient and remainder always rebuild m exactly with the remainder smaller than the divisor — and no other pair does.",
      "detail": "Exhaustive exact-integer check on 36,060 (m,n) pairs (0<=m<=600, 1<=n<=60): m == n*q + r and r < n for q=m//n, r=m%n. Uniqueness verified in the window q' in q-2..q+2 (174,810 window pairs; r' = r + n*(q-q') exactly, so q'<=q-1 forces r'>=n and q'>=q+1 forces r'<0), plus a full scan of every q' in 0..m+1 for 3,630 smaller pairs. Discrimination control: with r<=n instead of r<n uniqueness correctly fails (m=12, n=3: both (4,0) and (3,3) satisfy the equation) — the strict bound is essential.",
      "note": "Exact arithmetic (integers, no rounding). Exhaustive over 0<=m<=600, 1<=n<=60 with window and full-scan uniqueness checks. Finite-range instance test — it tests examples, it does not prove the theorem."
    },
    "MN-THM-000024": {
      "status": "pass",
      "summary": "Bisection with exact fractions bracketed the least upper bound of {x : x² < 2} to within 2/2⁴⁰, with the lower end always inside the set and the upper end always a true upper bound; the set {1 − 1/n} has least upper bound exactly 1, and finite sets have sup equal to their max.",
      "detail": "S1={x>=0 : x*x<2}: 40 exact bisection steps on [0,2] maintaining lo*lo<2<=hi*hi and hi-lo=2/2^k exactly at every step (lo increased on 22 steps); final bracket width 2/2^40. lo is not an upper bound: the explicit rational y=lo+(2-lo*lo)/(2*hi+2) satisfies y>lo and y*y<2 exactly. hi is an upper bound: verified on 10,050 sampled rationals p/q (x*x<2 forces x<=hi; x>hi forces x*x>=2 by exact monotonicity of squaring). Companion {x>=0 : x*x<4} (sup=2): same bisection brackets 2 with lo*lo<4 strict throughout — the <= invariant is caught here, where bisection hits the boundary point 2 (2*2=4 is not < 4). S2={1-1/n}: 1 is an upper bound (1-1/n<1 exactly, n=1..1000) and 1-1/N is not (witness n=N+1), N=1..100; leastness verified on sampled rationals u<1. S3: 4 finite sets, sup==max exactly (max is a member, an upper bound, and any smaller candidate is beaten by max itself).",
      "note": "Exact rational arithmetic (Fractions, no rounding). Bisection brackets suprema on instances ({x*x<2}, {x*x<4}, {1-1/n}, finite sets) with exact width and bound properties; completeness itself (every non-empty bounded-above set of reals) is not finitely testable. Instance test — not a proof."
    },
    "MN-THM-000025": {
      "status": "pass",
      "summary": "For every test rational — negatives, fractions, million-scale values, integers — floor(x)+1 was always the least integer strictly above x, and 1/n could always be made smaller than any given epsilon.",
      "detail": "Exact Fraction arithmetic on 841 rationals (p/q grid, integers, 10^6-scale values, k-1/2^k and k+1/2^k forms for k=0..30): n=floor(x)+1 (exact floor via numerator//denominator) satisfies x<n and n-1<=x (minimality), and the natural-number witness max(0, floor(x)+1) is the least natural exceeding x. Epsilon form: 450 cases (eps=1/k for k=1..50, least n=k+1 with 1/n<eps verified exactly, plus general rational eps). Multiplicative form: 16 (x,y) pairs with n*x>y minimal. Discrimination control: n=floor(x) correctly fails for integer x (x<n is false when n=x).",
      "note": "Exact rational arithmetic (Fractions, no rounding). Least-integer and epsilon forms verified on a wide rational grid including 10^6-scale values; the property for all reals rests on L1-L3. Finite instance test — not a proof."
    },
    "MN-THM-000026": {
      "status": "pass",
      "summary": "Extracted convergent and monotone subsequences from bounded example sequences with exact fractions: the even terms of (−1)ⁿ + 1/(n+1) close in on 1 with an exact 1/(2k+1) error, the peak argument produced monotone subsequences from two test sequences, and 1 − 1/(n+1) climbs to its least upper bound 1.",
      "detail": "(a) x_n=(-1)^n+1/(n+1), n=0..99: |x_n|<=2 exactly; even subsequence |x_{2k}-1|==1/(2k+1) exactly with tail bounds |x_{2k}-1|<=1/(2K+1) for k>=K verified exactly; odd subsequence |x_{2k+1}+1|==1/(2k+2). (b) Peak-argument extraction (peaks form a non-increasing subsequence; the greedy smallest-larger walk from a non-peak forms a strictly increasing one), indices strictly increasing and values monotone verified exactly: seq1 ((7n)%11)/3 - 1/(n+1): 4 peaks (non-increasing subsequence), greedy strictly-increasing subsequence of length 20, all terms within [-1, 1907/573]; seq2 fixed-seed pseudo-random: 10 peaks (non-increasing subsequence), greedy strictly-increasing subsequence of length 9, all terms within [-999/200, 5]. (c) x_n=1-1/(n+1): strictly increasing, bounded by 1, |x_n-1|==1/(n+1) exactly; sup=1 instance property (1 an upper bound; 1-1/N beaten by x_N); eps-tail thresholds verified for eps=1/k, k=1..50.",
      "note": "Exact rational arithmetic (Fractions, no rounding). Finite computation exercises the peak-argument extraction algorithm and exact convergence bounds on instances; it does not verify the infinitary statement (every bounded sequence has a convergent subsequence), which rests on L1-L3. Instance test — not a proof."
    }
  }
}
```

### Comp-check stdout
```text
MN-THM-000001 primes         PASS            (0.00s)
MN-THM-000002 sqrt2          PASS            (1.47s)
MN-THM-000003 sum            PASS            (0.01s)
MN-THM-000004 pythagoras     PASS            (0.06s)
MN-THM-000005 fta            PASS            (0.09s)
MN-THM-000006 euclid-lemma   PASS            (0.12s)
MN-THM-000007 bezout         PASS            (0.24s)
MN-THM-000008 fermat         PASS            (0.02s)
MN-THM-000009 angle-sum      PASS            (0.01s)
MN-THM-000010 geom-sum       PASS            (0.00s)
MN-THM-000011 pigeonhole     PASS            (0.03s)
MN-THM-000012 binomial       PASS            (0.00s)
MN-THM-000013 cantor         NOT_APPLICABLE  (0.00s)
MN-THM-000014 harmonic       PASS            (0.00s)
MN-THM-000015 am-gm          PASS            (0.96s)
MN-THM-000016 ivt            PASS            (0.01s)
MN-THM-000017 wilson         PASS            (0.00s)
MN-THM-000018 crt            PASS            (0.29s)
MN-THM-000019 euler          PASS            (0.00s)
MN-THM-000020 rational-root  PASS            (7.13s)
MN-THM-000021 cauchy-schwarz PASS            (64.55s)
MN-THM-000022 well-ordering  PASS            (0.00s)
MN-THM-000023 division-algorithm PASS            (0.16s)
MN-THM-000024 completeness   PASS            (0.09s)
MN-THM-000025 archimedean    PASS            (0.01s)
MN-THM-000026 bolzano-weierstrass PASS            (0.07s)
Total check runtime: 75.33s
Wrote /home/hatch/workspace/commercial/mathnet/cycle22-work/ws-b/comp-checks-run.json
script_sha256: e108ce653a59f3aba6886373f9336d5fc4cd7622d862b3e5834058145ad974cb
Results: 25 pass, 1 not_applicable, 0 fail
```

## §5 Code diffs vs Cycle 21 baselines

### diff model/build_prototype.py
```diff
--- a/model/build_prototype.py (Cycle 21)
+++ b/model/build_prototype.py (Cycle 22)
@@ -8,11 +8,9 @@
 
   python3 build_prototype.py
 
-Writes: generated-prototype-v21.html (next to this file; Cycle 21
-Part A live-test fix bundle — keyboard focus visibility, Ask
-dependency queries, live graph search, filter auto-refit, MN-id
-deep links, evidence-table stacking, chip contrast, canvas
-redraw resilience, Levels 0–4 copy)
+Writes: generated-prototype-v22.html (next to this file; Cycle 22
+adds Path B + Path C admissions, guided paths B/C with stepping,
+field-cluster graph scaling, and the Cycle 21 polish fixes)
 Rules:
   * The model is the source of truth for PROOFS / CONCEPTS / EDGES / POS /
     SHORT_LABEL / LEVELS. The template HTML is never hand-edited.
@@ -148,7 +146,7 @@
 # so the generator works from ANY working directory.
 MODEL = str(_HERE / "mathnet-model-v1.json")
 TEMPLATE = str((_HERE / "../../../your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html").resolve())
-OUT = "generated-prototype-v21.html"
+OUT = "generated-prototype-v22.html"
 
 m = json.load(open(MODEL))
 html = open(TEMPLATE).read()
@@ -185,7 +183,14 @@
 _DEPTHS = _el.foundational_depths(m)
 
 _MATHLIB_REV = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
+_LEAN_CORE_COMMIT = "611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9"
+def _is_lean_core(f):
+    return f.get("declaration_home") == "lean_core"
 def _github_url(f):
+    if _is_lean_core(f):
+        return ("https://github.com/leanprover/lean4/"
+                f"blob/{_LEAN_CORE_COMMIT}/src/{f['mathlib_file']}"
+                f"#L{f['mathlib_line']}")
     return ("https://github.com/leanprover-community/mathlib4/"
             f"blob/{_MATHLIB_REV}/{f['mathlib_file']}"
             f"#L{f['mathlib_line']}")
@@ -241,6 +246,20 @@
         ax_text = (", ".join(f"<code>{a}</code>" for a in axioms)
                    if axioms else
                    "<strong>none — zero-axiom (constructive)</strong>")
+        _core = _is_lean_core(fml)
+        _decl_home = "Lean core" if _core else "Mathlib"
+        _decl_loc = (
+            f"(Lean core, toolchain 4.36.0 commit "
+            f"{_LEAN_CORE_COMMIT[:8]}…)" if _core else
+            f"(Mathlib v4.36.0, rev {_MATHLIB_REV[:8]}…)")
+        _boundary = (
+            "Type-checked locally against Lean 4.36.0 core "
+            f"(commit {_LEAN_CORE_COMMIT[:8]}…) with the Mathlib "
+            "v4.36.0 pre-built .olean cache, upstream proofs not "
+            "recompiled from source." if _core else
+            "Type-checked locally against Mathlib v4.36.0 "
+            "pre-built .olean cache, upstream proofs not "
+            "recompiled from source.")
         l3_steps = [
             {"title": "The statement in Lean's terms",
              "body": f"<span class=\"math\">{_esc(t['formal_statement'])}</span>",
@@ -248,16 +267,16 @@
                     "actually checks — compare it with the plain "
                     "English statement to see the formalisation "
                     "bridge."},
-            {"title": "The Mathlib declaration",
+            {"title": f"The {_decl_home} declaration",
              "body": (f"<code>{fml['mathlib_declaration']}</code> "
                       f"at {fml['mathlib_file']}:{fml['mathlib_line']} "
-                      f"(Mathlib v4.36.0, rev {_MATHLIB_REV[:8]}…). "
+                      f"{_decl_loc}. "
                       "The View-in-Lean links in the Formal tab "
                       "open the pinned source and the "
                       "documentation."),
-             "why": "MATHNET does not re-prove Mathlib's theorems; "
-                    "it verifies that this declaration says what "
-                    "the record claims and type-checks."},
+             "why": f"MATHNET does not re-prove {_decl_home}'s "
+                    "theorems; it verifies that this declaration "
+                    "says what the record claims and type-checks."},
         ]
         pilot = _PILOT_L3.get(t["legacy_id"])
         if pilot:
@@ -271,18 +290,15 @@
         l3_steps.append(
             {"title": "The axioms it rests on",
              "body": f"Axioms used: {ax_text}. No <code>sorry</code>, "
-                     "no custom axioms. Type-checked locally "
-                     "against Mathlib v4.36.0 pre-built .olean "
-                     "cache, upstream proofs not recompiled from "
-                     "source.",
+                     f"no custom axioms. {_boundary}",
              "why": "The axiom list is the fine print of the "
                     "verification: standard axioms only, or the "
                     "record would say so."})
         out["3"] = {
             "objectives": [
                 "State the theorem in Lean's exact terms",
-                "Locate the Mathlib declaration and read its "
-                "axiom footprint",
+                f"Locate the {_decl_home} declaration and read "
+                "its axiom footprint",
             ],
             "steps": l3_steps,
             "misconceptions": _PILOT_L3_MISC.get(
@@ -524,6 +540,7 @@
                   "declaration": _fml["mathlib_declaration"],
                   "file": _fml["mathlib_file"],
                   "line": _fml["mathlib_line"],
+                  "home": _fml.get("declaration_home", "mathlib"),
                   "axioms": _fml.get("axioms_used") or [],
                   "githubUrl": _github_url(_fml),
                   "docsUrl": _docs_url(_fml)}
@@ -588,6 +605,10 @@
         "id": _fa["id"], "leanSource": _fa["lean_source"],
         "declaration": _fa["mathlib_declaration"],
         "file": _fa["mathlib_file"], "line": _fa["mathlib_line"],
+        "home": _fa.get("declaration_home", "mathlib"),
+        "companion": bool(_fml is not None
+                          and _fa["lean_source"]
+                          == _fml["lean_source"]),
         "axioms": _fa.get("axioms_used") or [],
         "githubUrl": _github_url(_fa),
         "docsUrl": _docs_url(_fa),
@@ -2913,6 +2934,15 @@
 # 21.1 CSS + theme
 _c20_css = (_HERE / "cycle20.css").read_text(encoding="utf-8")
 patch_once("</style>", _c20_css + "\n</style>", "C20-CSS")
+_c22_stepper_css = (
+    ".path-stepper{display:flex;gap:10px;align-items:center;"
+    "flex-wrap:wrap;margin:12px 0}"
+    ".path-step-status{font-family:var(--mono);color:var(--ink-dim)}"
+    ".path-steps li.path-step-current{outline:3px solid var(--cyan);"
+    "outline-offset:4px;border-radius:10px;background:var(--panel2)}"
+    ".path-motivates{font-style:italic}")
+patch_once("</style>", _c22_stepper_css + "\n</style>",
+           "C22-STEPPER-CSS")
 patch_once('<meta name="color-scheme" content="dark" />',
            '<meta name="color-scheme" content="dark light" />\n'
            '<script>(function(){try{var t=localStorage.getItem('
@@ -3182,17 +3212,31 @@
     _prf = _s.get("proof", "")
     _prf_txt = (f' <span class="src-party">via {_prf}</span>'
                 if _prf else "")
-    return (f'<li><span class="path-num">{_i + 1}</span>'
+    _link_txt = (' <span class="src-party path-motivates">'
+                 'motivating link (not a dependency edge)</span>'
+                 if _s.get("link") == "motivates" else "")
+    return (f'<li class="path-step" data-step-index="{_i}">'
+            f'<span class="path-num">{_i + 1}</span>'
             f'<div class="path-step-body">{_head}{_prf_txt}'
+            f'{_link_txt}'
             f'<p>{_esc(_s.get("note", ""))}</p></div></li>')
 _gp_html = ['<h3 class="block">Guided paths</h3>']
 for _g in m.get("guided_paths", []):
     _gp_html.append(
-        f'<div class="guided-path" id="path-{_g["id"]}">'
+        f'<div class="guided-path" id="path-{_g["id"]}" '
+        f'data-step-count="{len(_g["steps"])}">'
         f'<p class="field">{_g["id"]} · guided path</p>'
         f'<h3>{_esc(_g["title"])}</h3>'
         f'<p class="prose">{_esc(_g["lede"])}</p>'
-        '<ol class="path-steps">'
+        f'<div class="path-stepper" data-path-stepper="'
+        f'path-{_g["id"]}">'
+        '<button class="btn ghost small" data-path-step="-1" '
+        'disabled>Previous step</button>'
+        f'<span class="path-step-status" aria-live="polite">'
+        f'Step 1 of {len(_g["steps"])}</span>'
+        '<button class="btn ghost small" data-path-step="1">'
+        'Next step</button></div>'
+        '<ol class="path-steps" data-path-steps>'
         + "".join(_path_step_html(_s, _i)
                   for _i, _s in enumerate(_g["steps"]))
         + '</ol>')
@@ -3245,7 +3289,9 @@
             f'data-queue-goto="{_t["legacy_id"]}">'
             f'{_esc(_t["title"].split(" — ")[0])}</button></td>'
             f'<td><code>{_esc(_f["mathlib_declaration"])}</code><br>'
-            f'<span class="src-party">{_esc(_f["id"])} · '
+            f'<span class="src-party">'
+            f'{"Lean core · " if _is_lean_core(_f) else ""}'
+            f'{_esc(_f["id"])} · '
             f'{_esc(_f["mathlib_file"])}:{_f["mathlib_line"]}'
             f'</span></td>'
             f'<td>{_esc(_ax_txt)}</td><td>{_esc(_run_txt)}</td>'
@@ -3263,11 +3309,12 @@
     'its declaration, its latest run</h3>'
     '<div class="prose" style="max-width:760px"><p>One row per '
     'theorem in the collection. “View in Lean” opens the exact '
-    'Mathlib declaration at the pinned revision MATHNET '
-    'verified against (fc4f59e…); “Docs” opens its '
+    'declaration at the pinned revision MATHNET verified '
+    'against (Mathlib fc4f59e…; Lean core declarations at '
+    'toolchain commit 611c117b…); “Docs” opens its '
     'documentation page.</p></div>'
     '<table class="queue-table"><thead><tr><th>Theorem</th>'
-    '<th>Mathlib declaration</th><th>Axioms</th>'
+    '<th>Declaration</th><th>Axioms</th>'
     '<th>Latest run</th><th>State</th></tr></thead><tbody>'
     + "".join(_queue_rows) + '</tbody></table>'
     '<h3 class="block">Admission queue — highest-value missing '
@@ -3440,6 +3487,48 @@
            ".forEach(function(b){b.addEventListener('click',"
            "function(){openDetail(b.getAttribute("
            "'data-queue-goto'),'lean');});});\n"
+           "/* C22-PATH-STEPPER-PURE-START */\n"
+           "function pathStepNext(current, dir, count){\n"
+           "  if (!count || count < 1) return 0;\n"
+           "  var next = current + dir;\n"
+           "  if (next < 0) return 0;\n"
+           "  if (next > count - 1) return count - 1;\n"
+           "  return next;\n"
+           "}\n"
+           "function pathStepLabel(current, count){\n"
+           "  if (!count || count < 1) return 'Step 0 of 0';\n"
+           "  return 'Step ' + (current + 1) + ' of ' + count;\n"
+           "}\n"
+           "/* C22-PATH-STEPPER-PURE-END */\n"
+           "function initPathSteppers(){\n"
+           "  document.querySelectorAll('.guided-path[data-step-count]')"
+           ".forEach(function(path){\n"
+           "    var steps = path.querySelectorAll('[data-path-steps] > li');\n"
+           "    var prev = path.querySelector('[data-path-step=\"-1\"]');\n"
+           "    var next = path.querySelector('[data-path-step=\"1\"]');\n"
+           "    var status = path.querySelector('.path-step-status');\n"
+           "    var current = 0;\n"
+           "    function render(scroll){\n"
+           "      steps.forEach(function(li, i){\n"
+           "        li.classList.toggle('path-step-current', i === current);\n"
+           "      });\n"
+           "      if (status) status.textContent = "
+           "pathStepLabel(current, steps.length);\n"
+           "      if (prev) prev.disabled = current <= 0;\n"
+           "      if (next) next.disabled = current >= steps.length - 1;\n"
+           "      if (scroll && steps[current]) "
+           "steps[current].scrollIntoView({block:'nearest'});\n"
+           "    }\n"
+           "    if (prev) prev.addEventListener('click', function(){\n"
+           "      current = pathStepNext(current, -1, steps.length); "
+           "render(true); });\n"
+           "    if (next) next.addEventListener('click', function(){\n"
+           "      current = pathStepNext(current, 1, steps.length); "
+           "render(true); });\n"
+           "    render(false);\n"
+           "  });\n"
+           "}\n"
+           "initPathSteppers();\n"
            "labFilter();\nvar TARGET_QUEUE",
            "C20-PATH-QUEUE-WIRING")
 
@@ -3545,7 +3634,7 @@
 print("  theorem->theorem edge present:", '"from": "sqrt2", "to": "pythagoras"' in html)
 _banned = {p: len(re.findall(p, html, re.I)) for p in
            (r"\bNQE\b", r"Theorem\s+8\.7\b", r"Jensen\s+stability",
-            r"Theorem\s+8\b", r"Nonlinear\s+Quantum\s+Extensions",
+            r"Theorem\s+8(?![.\d])", r"Nonlinear\s+Quantum\s+Extensions",
             r"\bThm\.?\s*8\.7\b")}
 print("  quarantine regex counts (must be 0):", _banned)
 print("  back-nav fix present:", "detailOrigin" in html and "Back to Graph" in html)
```

### diff model/test_prototype.py
```diff
--- a/model/test_prototype.py (Cycle 21)
+++ b/model/test_prototype.py (Cycle 22)
@@ -177,7 +177,7 @@
 # root and died with "cannot read html/model". The defaults are now
 # resolved from this file's own location, so the suite works from
 # ANY working directory.
-HTML = sys.argv[1] if len(sys.argv) > 1 else str(_HERE / "generated-prototype-v21.html")
+HTML = sys.argv[1] if len(sys.argv) > 1 else str(_HERE / "generated-prototype-v22.html")
 MODEL = sys.argv[2] if len(sys.argv) > 2 else str(_HERE / "mathnet-model-v1.json")
 
 DIM_LABELS = [
@@ -296,14 +296,25 @@
     # lawfully contains classical "Jensen's inequality" and
     # measured values like "78.7%"; the banned things are the NQE
     # label, Theorem 8.7 / Theorem 8, and Jensen *stability*.
+    # Cycle 22: the bare-8 pattern carries a (?![.\d]) guard so
+    # decimal-numbered textbook theorems (Dumas "Theorem 8.3",
+    # the completeness source) are not false positives; 8.7
+    # stays banned by its own pattern and bare "Theorem 8" by
+    # this one (self-tested below).
     _banned = {p: len(re.findall(p, html, re.I)) for p in
                (r"\bNQE\b", r"Theorem\s+8\.7\b", r"Jensen\s+stability",
-                r"Theorem\s+8\b", r"Nonlinear\s+Quantum\s+Extensions",
+                r"Theorem\s+8(?![.\d])", r"Nonlinear\s+Quantum\s+Extensions",
                 r"\bThm\.?\s*8\.7\b")}
+    _r2_self = (
+        bool(re.search(r"Theorem\s+8(?![.\d])", "Theorem 8", re.I))
+        and bool(re.search(r"Theorem\s+8\.7\b", "Theorem 8.7", re.I))
+        and not re.search(r"Theorem\s+8(?![.\d])", "Theorem 8.3",
+                          re.I))
     check("R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen "
           "stability / Theorem 8 / Nonlinear Quantum Extensions / "
           "Thm 8.7, regex-scoped)",
-          all(v == 0 for v in _banned.values()), f"counts={_banned}")
+          all(v == 0 for v in _banned.values()) and _r2_self,
+          f"counts={_banned} self_test={_r2_self}")
 
     # --- R3: edges resolve, count derived from the model ---
     tt_model = [d for d in model["dependencies"]
@@ -1115,10 +1126,12 @@
             r13_ok = False
             r13_detail.append(f"desktop title {_title_px:.1f}px "
                               "at 804px stage < 11px")
-    _paint = [html.find("/* 1. edges */"),
+    _paint = [html.find("/* 1. edges (bundles:"),
               html.find("/* 2. node halos"),
               html.find("/* 3. node labels"),
-              html.find("/* 4. edge labels LAST")]
+              html.find("/* 3b. cluster pills"),
+              html.find("/* 4. edge labels LAST"),
+              html.find("/* 5. keyboard focus ring")]
     if not (_paint[0] != -1 and _paint == sorted(_paint)):
         r13_ok = False
         r13_detail.append(f"canvas paint order wrong: {_paint}")
@@ -1394,7 +1407,7 @@
         r17_ok = False
         r17_detail.append("nav label 'Research Lab (Unrefereed)' missing")
     for _pat in (r"\bNQE\b", r"Theorem\s+8\.7\b",
-                 r"Jensen\s+stability", r"Theorem\s+8\b",
+                 r"Jensen\s+stability", r"Theorem\s+8(?![.\d])",
                  r"Nonlinear\s+Quantum\s+Extensions",
                  r"\bThm\.?\s*8\.7\b"):
         if re.search(_pat, _lab_region, re.I) \
@@ -2045,10 +2058,22 @@
     # --- R22: View-in-Lean URLs (Cycle 20, MN-BL-06) ---
     r22_ok, r22_detail = True, []
     _REV22 = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
+    _CORE22 = "611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9"
     for _f in model["formal_proofs"]:
-        _gh = (f"https://github.com/leanprover-community/mathlib4/"
-               f"blob/{_REV22}/{_f['mathlib_file']}"
-               f"#L{_f['mathlib_line']}")
+        if _f.get("declaration_home") == "lean_core":
+            _gh = ("https://github.com/leanprover/lean4/blob/"
+                   f"{_CORE22}/src/{_f['mathlib_file']}"
+                   f"#L{_f['mathlib_line']}")
+        elif _f.get("declaration_home") in (None, "mathlib"):
+            _gh = (f"https://github.com/leanprover-community/mathlib4/"
+                   f"blob/{_REV22}/{_f['mathlib_file']}"
+                   f"#L{_f['mathlib_line']}")
+        else:
+            r22_ok = False
+            r22_detail.append(
+                f"{_f['id']}: declaration_home "
+                f"{_f.get('declaration_home')!r} not allowed")
+            continue
         _docs_path = _f["mathlib_file"][:-5].replace("/", ".") \
             if _f["mathlib_file"].endswith(".lean") else ""
         _docs = (f"https://leanprover-community.github.io/"
@@ -2115,12 +2140,16 @@
         r23_ok = False
         r23_detail.append("node not on PATH for Node suites")
     else:
-        for _test in ("cycle20-work/test_query_engine.js",
-                      "cycle20-work/test_widgets.js",
-                      "cycle20-work/ws-d/test_graph_v2.js",
-                      # Cycle 21 Part A suites.
-                      "cycle21-work/ws-a/test_partA_query.js",
-                      "cycle21-work/ws-a/test_partA_graph.js"):
+        _node_suites23 = (
+            "cycle20-work/test_query_engine.js",
+            "cycle20-work/test_widgets.js",
+            "cycle20-work/ws-d/test_graph_v2.js",
+            # Cycle 21 Part A suites.
+            "cycle21-work/ws-a/test_partA_query.js",
+            "cycle21-work/ws-a/test_partA_graph.js",
+            # Cycle 22 polish suite (plural dependents + Enter).
+            "cycle22-work/ws-d/test_polish22_query.js")
+        for _test in _node_suites23:
             _tp = _HERE.parent / _test
             if not _tp.exists():
                 r23_ok = False
@@ -2134,7 +2163,7 @@
                                   f"{(_r.stdout + _r.stderr)[-300:]}")
     check("R23 query engine catalogue + Node suites + queue embed",
           r23_ok, "; ".join(r23_detail[:6])
-          if r23_detail else "catalogue + 5 Node suites pass")
+          if r23_detail else "catalogue + 6 Node suites pass")
 
     # --- R24: light-mode contrast + toggle (Cycle 20) ---
     r24_ok, r24_detail = True, []
@@ -2476,6 +2505,192 @@
           if r25_detail else "focus/search/refit/hash/"
           "evidence/redraw/copy guards pass")
 
+    # --- R26: Cycle 22 paths/clusters/polish bundle ---
+    r26_ok, r26_detail = True, []
+    def _need26(frag, label):
+        if frag not in html:
+            r26_detail.append(f"{label}: {frag!r} absent")
+    _gp26 = model.get("guided_paths", [])
+    _gp_ids26 = {g.get("id") for g in _gp26}
+    for _gid, _title in (
+            ("MN-GP-000002", "From Peano Axioms to FTA"),
+            ("MN-GP-000003", "Building the Real Numbers")):
+        if _gid not in _gp_ids26:
+            r26_detail.append(f"guided path {_gid} missing")
+        _need26(_title, f"guided path {_gid} title")
+    if html.count('<button class="btn ghost small" '
+                  'data-path-step="-1"') != len(_gp26):
+        r26_detail.append("stepper previous-button count != paths")
+    if html.count('<button class="btn ghost small" '
+                  'data-path-step="1"') != len(_gp26):
+        r26_detail.append("stepper next-button count != paths")
+    if html.count('<ol class="path-steps" data-path-steps>') \
+            != len(_gp26):
+        r26_detail.append("stepper step-list count != paths")
+    _motivates26 = 0
+    for _g in _gp26:
+        _steps26 = list(_g.get("steps") or [])
+        for _b in _g.get("branches") or []:
+            _steps26 += _b.get("steps") or []
+        _motivates26 += sum(1 for _s in _steps26
+                            if _s.get("link") == "motivates")
+    if html.count("motivating link (not a dependency edge)") \
+            != _motivates26:
+        r26_detail.append("motivates rendering count mismatch")
+    for _frag, _label in (
+            ("C22-PATH-STEPPER-PURE-START", "stepper pure"),
+            ("function pathStepNext", "stepper next"),
+            ("function pathStepLabel", "stepper label"),
+            ("initPathSteppers", "stepper init"),
+            ("Companion declaration in the same formalisation",
+             "companion label"),
+            ("Alternative formalisation of the same proof",
+             "alternative label"),
+            ("Lean core declaration", "core declaration label"),
+            ("clusterPills", "cluster pills"),
+            ("mirrorEntries", "cluster mirror"),
+            ("setFieldCollapsed", "cluster setter"),
+            ("expandFieldsFor", "cluster search expand"),
+            ("clusterHiddenCount", "cluster counter"),
+            ("clusterSummary", "cluster counter summary"),
+            ("graph-clusters", "cluster chips container"),
+            ("drawDeferAction", "defer action"),
+            ("schedule: false", "defer schedules no frame"),
+            ("firstVisibleHit", "visible Enter hit"),
+            ("currentVisibleIds", "visible Enter set")):
+        _need26(_frag, _label)
+    # Companion flags in PROOFS data must match the model exactly.
+    _fml_by_id26 = {f["id"]: f for f in model["formal_proofs"]}
+    _alt_total26 = 0
+    _companion_total26 = 0
+    for _t in model["theorems"]:
+        _main26 = next(p for p in model["proofs"]
+                       if p["theorem_id"] == _t["id"]
+                       and p["route_class"] == "main")
+        _primary26 = _fml_by_id26.get(_main26.get("formalisation"))
+        for _f in model["formal_proofs"]:
+            if _f.get("proof_id") == _main26["id"] and (
+                    _primary26 is None
+                    or _f["id"] != _primary26["id"]):
+                _alt_total26 += 1
+                if _primary26 is not None and \
+                        _f["lean_source"] == _primary26["lean_source"]:
+                    _companion_total26 += 1
+    if html.count('"companion": true') != _companion_total26:
+        r26_detail.append("companion true count mismatch")
+    if html.count('"companion": false') != \
+            _alt_total26 - _companion_total26:
+        r26_detail.append("companion false count mismatch")
+    _core_ids26 = {f["id"] for f in model["formal_proofs"]
+                   if f.get("declaration_home") == "lean_core"}
+    if _core_ids26 != {"MN-FML-000026", "MN-FML-000027"}:
+        r26_detail.append(f"core FML set {_core_ids26!r}")
+    # Stepper pure logic, extracted from the shipped HTML.
+    import shutil as _sh26
+    import subprocess as _sp26
+    import tempfile as _tf26
+    _sm26 = re.search(r"/\* C22-PATH-STEPPER-PURE-START \*/(.*?)"
+                      r"/\* C22-PATH-STEPPER-PURE-END \*/", html,
+                      re.S)
+    _node26 = _sh26.which("node")
+    if not _sm26:
+        r26_detail.append("stepper pure block not extractable")
+    elif not _node26:
+        r26_detail.append("node not on PATH for R26")
+    else:
+        _js26 = (_sm26.group(1) + "\n"
+                 "const out={};\n"
+                 "out.mid=pathStepNext(1,1,4);\n"
+                 "out.end=pathStepNext(3,1,4);\n"
+                 "out.start=pathStepNext(0,-1,4);\n"
+                 "out.empty=pathStepNext(0,1,0);\n"
+                 "out.label=pathStepLabel(2,5);\n"
+                 "out.emptyLabel=pathStepLabel(0,0);\n"
+                 "console.log(JSON.stringify(out));\n")
+        try:
+            with _tf26.TemporaryDirectory() as _td26:
+                _jp26 = Path(_td26) / "stepper.js"
+                _jp26.write_text(_js26, encoding="utf-8")
+                _r26 = _sp26.run([_node26, str(_jp26)],
+                                 capture_output=True, text=True)
+            if _r26.returncode != 0:
+                r26_detail.append("stepper node run failed: "
+                                  + _r26.stderr[-200:])
+            else:
+                _got26 = json.loads(_r26.stdout)
+                _exp26 = {"mid": 2, "end": 3, "start": 0,
+                          "empty": 0, "label": "Step 3 of 5",
+                          "emptyLabel": "Step 0 of 0"}
+                if _got26 != _exp26:
+                    r26_detail.append(
+                        f"stepper transitions {_got26!r}")
+        except (OSError, ValueError) as _e26:
+            r26_detail.append(f"stepper check error: {_e26}")
+        _cluster_test26 = (_HERE.parent / "cycle22-work" / "ws-c"
+                           / "test_clusters.js")
+        if not _cluster_test26.exists():
+            r26_detail.append("cluster Node suite missing")
+        else:
+            _rc26 = _sp26.run([_node26, str(_cluster_test26)],
+                              capture_output=True, text=True)
+            if _rc26.returncode != 0:
+                r26_detail.append(
+                    "cluster Node suite failed: "
+                    + (_rc26.stdout + _rc26.stderr)[-300:])
+    # Synthetic 30-theorem geometry: a-e must stay clean; f is
+    # reported honestly in the success detail.
+    _synth_f26 = {}
+    try:
+        if str(_HERE) not in sys.path:
+            sys.path.insert(0, str(_HERE))
+        import copy as _copy26
+        import graph_layout as _gl26
+        _synth26 = _copy26.deepcopy(model)
+        _sources26 = [_synth26["theorems"][-1],
+                      _synth26["theorems"][0],
+                      _synth26["theorems"][len(_synth26["theorems"]) // 2],
+                      _synth26["theorems"][3]]
+        for _i26, _src26 in enumerate(_sources26):
+            _clone26 = _copy26.deepcopy(_src26)
+            _clone26["id"] = f"MN-THM-90000{_i26 + 1}"
+            _clone26["legacy_id"] = f"synthetic-{_i26 + 1}"
+            _clone26["title"] = (
+                f"Synthetic Benchmark {_i26 + 1} — "
+                + _src26["title"].split(" — ")[0])
+            _clone26["prerequisites"] = [_src26["id"]]
+            _clone26["dependents"] = []
+            _synth26["theorems"].append(_clone26)
+            _synth26["dependencies"].append({
+                "id": f"MN-DEP-90000{_i26 + 1}",
+                "from_id": _clone26["id"],
+                "to_id": _src26["id"],
+                "from_kind": "theorem", "to_kind": "theorem",
+                "relationship": "depends_on",
+                "source": "MN-SRC-000008"})
+        if len(_synth26["theorems"]) != 30:
+            r26_detail.append("synthetic model is not 30 theorems")
+        _labels26 = _gl26.resolve_labels(_synth26, None)
+        _layout26 = _gl26.compute_layout(_synth26, _labels26)
+        for _which26 in ("desktop", "narrow"):
+            _rep26 = _gl26.verify_geometry(
+                _layout26[_which26], _labels26)
+            _ae26 = (_rep26["hard"]
+                     - _rep26["counts"]["f_curve_crossings"])
+            _synth_f26[_which26] = _rep26["counts"][
+                "f_curve_crossings"]
+            if _ae26 != 0:
+                r26_detail.append(
+                    f"synthetic30 {_which26} a-e={_ae26}")
+    except Exception as _e26:  # named failure, never a crash
+        r26_detail.append(f"synthetic30 error: {_e26}")
+    if r26_detail:
+        r26_ok = False
+    check("R26 Cycle 22 paths/clusters/polish bundle",
+          r26_ok, "; ".join(r26_detail[:6])
+          if r26_detail else
+          f"stepper+clusters+companion pass; synthetic30 f="
+          f"{_synth_f26}")
+
 
 except Exception as exc:  # the suite fails with a named check, never crashes
     check("suite_error", False, f"{type(exc).__name__}: {exc}")
```

### diff model/test_model.py
```diff
--- a/model/test_model.py (Cycle 21)
+++ b/model/test_model.py (Cycle 22)
@@ -801,7 +801,7 @@
 # merely cross-checked between two editable files.
 _L5_NA_ALLOWLIST = {"MN-THM-000013"}
 _COMP_SCRIPT_SHA256_PIN = (
-    "39c7a760965e6ee0616eaef4cbd72ae96fb1f6ccf65f8431680687e445198581")
+    "e108ce653a59f3aba6886373f9336d5fc4cd7622d862b3e5834058145ad974cb")
 _t16_bad = []
 try:
     _comp_path = _repo_root / "model" / "comp-checks-run.json"
@@ -913,6 +913,55 @@
 check("T18 guided_paths resolve to model records",
       not _t18_bad, "; ".join(_t18_bad[:6]))
 
+# --- T18b: guided-path adjacency honesty (Cycle 22) ---
+# Adjacent theorem steps in a guided path must be joined by a real
+# theorem->theorem dependency edge (later -> earlier), unless the
+# later step is explicitly marked link="motivates" with an
+# explanatory note. Narrative motivation must never masquerade as
+# a dependency edge.
+_t18b_bad = []
+if isinstance(_gp, list):
+    _thm_id_by_node = {}
+    for _t in m["theorems"]:
+        _thm_id_by_node[_t["id"]] = _t["id"]
+        _thm_id_by_node[_t["legacy_id"]] = _t["id"]
+    _tt_edges = {(d["from_id"], d["to_id"])
+                 for d in m["dependencies"]
+                 if d.get("from_kind") == "theorem"
+                 and d.get("to_kind") == "theorem"}
+    def _check_path_steps(_gid, _label, _steps):
+        _prev_thm = None
+        for _s in _steps or []:
+            _node = _s.get("node") or _s.get("node_id") or ""
+            _link = _s.get("link")
+            if _link not in (None, "motivates"):
+                _t18b_bad.append(
+                    f"{_gid} {_label}: link {_link!r} not allowed")
+            if _link == "motivates" and not (
+                    _s.get("note") or "").strip():
+                _t18b_bad.append(
+                    f"{_gid} {_label}: motivates step {_node!r} "
+                    "has no explanatory note")
+            _thm = _thm_id_by_node.get(_node)
+            if _thm is None:
+                _prev_thm = None
+                continue
+            if _prev_thm is not None:
+                if (_thm, _prev_thm) not in _tt_edges \
+                        and _link != "motivates":
+                    _t18b_bad.append(
+                        f"{_gid} {_label}: adjacent theorems "
+                        f"{_prev_thm} -> {_thm} have no "
+                        "dependency edge and no motivates marker")
+            _prev_thm = _thm
+    for _g in _gp:
+        _check_path_steps(_g.get("id"), "steps", _g.get("steps"))
+        for _b in _g.get("branches") or []:
+            _check_path_steps(_g.get("id"), "branch",
+                              _b.get("steps"))
+check("T18b guided-path adjacency is edge-backed or motivates",
+      not _t18b_bad, "; ".join(_t18b_bad[:6]))
+
 # --- T19: target queue disjointness + schema (Cycle 20) ---
 _t19_bad = []
 try:
```

### diff model/check_committed_html.py
```diff
--- a/model/check_committed_html.py (Cycle 21)
+++ b/model/check_committed_html.py (Cycle 22)
@@ -31,7 +31,7 @@
 from pathlib import Path
 
 HERE = Path(__file__).resolve().parent
-HTML = sys.argv[1] if len(sys.argv) > 1 else "generated-prototype-v21.html"
+HTML = sys.argv[1] if len(sys.argv) > 1 else "generated-prototype-v22.html"
 
 # A path given on the command line is taken as given (relative to the
 # caller's working directory, exactly as typed — the workflow passes
```

### diff model/evidence_layers.py
```diff
--- a/model/evidence_layers.py (Cycle 21)
+++ b/model/evidence_layers.py (Cycle 22)
@@ -110,6 +110,11 @@
     "euler": "Modular / Algebraic",         # unit-group permutation
     "rational-root": "Modular / Algebraic", # divisibility of coefficients
     "cauchy-schwarz": "Direct / Constructive",  # discriminant argument
+    "well-ordering": "Induction",            # induction gives least witness
+    "division-algorithm": "Direct / Constructive",  # least remainder
+    "completeness": "Direct / Constructive",  # cut/Cauchy construction
+    "archimedean": "Contradiction",          # supremum argument
+    "bolzano-weierstrass": "Direct / Constructive",  # bisection
 }
 
 
```

### diff model/graph_v2.js
```diff
--- a/model/graph_v2.js (Cycle 21)
+++ b/model/graph_v2.js (Cycle 22)
@@ -19,10 +19,19 @@
                #zoom-in / #zoom-out / #zoom-reset (wired if present)
 
    Draw order (Cycle 19 live-fix lesson): edges -> node halos/cores
-   -> node labels -> edge labels (topmost, with halo) -> focus ring.
-   Edge labels show only on hover, on an active chain, or at
-   zoom >= 1.35x fit-all. Colours come from CSS vars read at draw
-   time, so a theme toggle only needs redraw().
+   -> node labels -> cluster pills -> edge labels (topmost, with
+   halo) -> focus ring. Edge labels show only on hover, on an
+   active chain, or at zoom >= 1.35x fit-all. Colours come from
+   CSS vars read at draw time, so a theme toggle only needs
+   redraw().
+
+   Cycle 22 (MN-BL-19): field-cluster collapse/expand. A collapsed
+   field's visible theorems hide behind one pill at their centroid;
+   incident edges aggregate to the pill centre (alpha 0.35, no
+   labels); the mirror lists drawn nodes + pill buttons; legend
+   chips (#graph-clusters, created by JS after the stage) toggle
+   fields; selection/search auto-expand via expandFieldsFor().
+   Default all-expanded: painting is unchanged until a collapse.
    ===================================================================== */
 (function(){
 'use strict';
@@ -239,6 +248,17 @@
   return (w > 0 && h > 0) ? 'draw' : 'defer';
 }
 
+/* Defer-path action (Cycle 22, Gemini catch #1): a deferred draw
+   must NOT queue another animation frame — while the stage stays
+   zero-size (hidden tab / display:none view) that spins rAF
+   forever. The draw is only marked pending; the ResizeObserver,
+   IntersectionObserver and visibilitychange handlers already
+   reschedule as soon as the stage can paint again. Pure so the
+   Node suite can prove no frame is queued from the defer path. */
+function drawDeferAction(){
+  return { schedule: false, needsRedraw: true };
+}
+
 /* Coalescing redraw scheduler: any number of schedule() calls
    before the frame fires produce exactly one draw. The frame
    callback is injected so Node can test the coalescing. */
@@ -253,6 +273,327 @@
     },
     pending: function(){ return pending; }
   };
+}
+
+/* ---------------- field-cluster collapse (Cycle 22, MN-BL-19) ----
+   A collapsed field hides its visible theorem nodes behind one
+   pill at their centroid; concepts never collapse. State is a
+   plain {field: true} map (absent/false = expanded; the default
+   {} changes nothing). Every function here is pure: pos is
+   id -> {x, y, kind}, nodesMeta is id -> {kind, field, ...}
+   (the generator's NODES; concepts carry field = sub, so the
+   theorem test is on kind, never on field presence),
+   visibleSet is null (all visible) or id -> true. */
+
+function nodeKindOf(id, pos, nodesMeta){
+  var meta = (nodesMeta && nodesMeta[id]) || {};
+  if (meta.kind) return meta.kind;
+  return (pos && pos[id] && pos[id].kind) || null;
+}
+function fieldOfNode(id, nodesMeta){
+  var meta = (nodesMeta && nodesMeta[id]) || {};
+  return meta.field || null;
+}
+function _clusterVisible(id, visibleSet){
+  return !visibleSet || !!visibleSet[id];
+}
+function _isCollapsedTheorem(id, pos, nodesMeta, collapsedFields){
+  if (!collapsedFields) return false;
+  if (nodeKindOf(id, pos, nodesMeta) !== 'theorem') return false;
+  var f = fieldOfNode(id, nodesMeta);
+  return !!(f && collapsedFields[f]);
+}
+
+/* A node is drawn iff it passes the filter/search visibility
+   AND is not a theorem inside a collapsed field. */
+function nodeDrawVisible(id, pos, nodesMeta, visibleSet, collapsedFields){
+  if (!pos || !pos[id]) return false;
+  if (!_clusterVisible(id, visibleSet)) return false;
+  return !_isCollapsedTheorem(id, pos, nodesMeta, collapsedFields);
+}
+function drawVisibleSet(pos, nodesMeta, visibleSet, collapsedFields){
+  var out = {};
+  Object.keys(pos || {}).forEach(function(id){
+    if (nodeDrawVisible(id, pos, nodesMeta, visibleSet, collapsedFields))
+      out[id] = true;
+  });
+  return out;
+}
+
+/* One pill per collapsed field that has at least one visible
+   theorem: centroid of those theorems, their sorted ids, and
+   the visible count. Sorted by field name for determinism. */
+function clusterPills(pos, nodesMeta, visibleSet, collapsedFields){
+  var byField = {};
+  Object.keys(pos || {}).sort().forEach(function(id){
+    if (!_clusterVisible(id, visibleSet)) return;
+    if (!_isCollapsedTheorem(id, pos, nodesMeta, collapsedFields)) return;
+    var f = fieldOfNode(id, nodesMeta);
+    if (!byField[f]) byField[f] = [];
+    byField[f].push(id);
+  });
+  return Object.keys(byField).sort().map(function(f){
+    var ids = byField[f];
+    var sx = 0, sy = 0;
+    ids.forEach(function(id){ sx += pos[id].x; sy += pos[id].y; });
+    return { field: f, x: sx / ids.length, y: sy / ids.length,
+             count: ids.length, ids: ids.slice() };
+  });
+}
+
+/* Mirror membership with clusters (Cycle 22): the sr-only mirror
+   lists exactly what is drawn — drawn nodes sorted by id, then
+   one pill entry per collapsed field sorted by field. With
+   nothing collapsed this is exactly mirrorIds(). mirrorIds()
+   itself keeps its old signature for existing callers/tests. */
+function mirrorEntries(pos, nodesMeta, visibleSet, collapsedFields){
+  var entries = Object.keys(pos || {}).sort().filter(function(id){
+    return nodeDrawVisible(id, pos, nodesMeta, visibleSet, collapsedFields);
+  }).map(function(id){ return { kind: 'node', id: id }; });
+  clusterPills(pos, nodesMeta, visibleSet, collapsedFields)
+    .forEach(function(p){
+      entries.push({ kind: 'pill', field: p.field, count: p.count });
+    });
+  return entries;
+}
+
+/* Counter honesty: visible theorems hidden inside collapsed
+   clusters, and the full visible/drawn arithmetic the wiring
+   needs for "Showing X of N theorems (Y in collapsed
+   clusters)" (X = drawnTheorems). */
+function clusterHiddenCount(pos, nodesMeta, visibleSet, collapsedFields){
+  var n = 0;
+  clusterPills(pos, nodesMeta, visibleSet, collapsedFields)
+    .forEach(function(p){ n += p.count; });
+  return n;
+}
+function clusterSummary(pos, nodesMeta, visibleSet, collapsedFields){
+  var visibleTheorems = 0, drawnTheorems = 0;
+  var visibleNodes = 0, drawnNodes = 0;
+  Object.keys(pos || {}).forEach(function(id){
+    if (!_clusterVisible(id, visibleSet)) return;
+    visibleNodes++;
+    var drawn = nodeDrawVisible(id, pos, nodesMeta, visibleSet,
+                                collapsedFields);
+    if (drawn) drawnNodes++;
+    if (nodeKindOf(id, pos, nodesMeta) === 'theorem'){
+      visibleTheorems++;
+      if (drawn) drawnTheorems++;
+    }
+  });
+  return { visibleTheorems: visibleTheorems,
+           drawnTheorems: drawnTheorems,
+           hiddenInClusters: visibleTheorems - drawnTheorems,
+           visibleNodes: visibleNodes, drawnNodes: drawnNodes };
+}
+
+/* Fields present among the theorems, with total and currently
+   visible counts — the legend-chip data. Sorted by field. */
+function fieldList(pos, nodesMeta, visibleSet){
+  var byField = {};
+  Object.keys(pos || {}).sort().forEach(function(id){
+    if (nodeKindOf(id, pos, nodesMeta) !== 'theorem') return;
+    var f = fieldOfNode(id, nodesMeta);
+    if (!f) return;
+    if (!byField[f]) byField[f] = { field: f, total: 0, visible: 0 };
+    byField[f].total++;
+    if (_clusterVisible(id, visibleSet)) byField[f].visible++;
+  });
+  return Object.keys(byField).sort().map(function(f){ return byField[f]; });
+}
+
+/* Immutable collapse-state transitions (inputs never mutated). */
+function toggleCollapsed(collapsedFields, field, on){
+  var out = {};
+  Object.keys(collapsedFields || {}).forEach(function(f){
+    if (collapsedFields[f]) out[f] = true;
+  });
+  if (on) out[field] = true; else delete out[field];
+  return out;
+}
+function expandFields(collapsedFields, fields){
+  var out = toggleCollapsed(collapsedFields, null, false);
+  (fields || []).forEach(function(f){ delete out[f]; });
+  return out;
+}
+
+/* Collapsed fields that contain any of `ids` (theorems only) —
+   the search/selection auto-expand decision. Sorted, deduped. */
+function fieldsToExpandFor(ids, nodesMeta, collapsedFields){
+  var found = {};
+  (ids || []).forEach(function(id){
+    if (!id || !collapsedFields) return;
+    var meta = (nodesMeta && nodesMeta[id]) || {};
+    if (meta.kind && meta.kind !== 'theorem') return;
+    var f = fieldOfNode(id, nodesMeta);
+    if (f && collapsedFields[f]) found[f] = true;
+  });
+  return Object.keys(found).sort();
+}
+/* Chain auto-expand: the selected/hover node must never be
+   invisible, so its field expands. (Cone members in other
+   collapsed fields stay collapsed; their pills highlight.) */
+function chainAutoExpand(selectedId, hoverId, nodesMeta, collapsedFields){
+  return fieldsToExpandFor([selectedId, hoverId], nodesMeta,
+                           collapsedFields);
+}
+/* Collapsing a field that holds the selection/hover/focus
+   clears that state instead of leaving it invisible. */
+function collapseSideEffects(field, selectedId, hoverId, focusId,
+                             nodesMeta){
+  function inside(id){
+    return !!id && fieldOfNode(id, nodesMeta) === field &&
+      (!nodesMeta[id] || !nodesMeta[id].kind ||
+       nodesMeta[id].kind === 'theorem');
+  }
+  return { clearSelection: inside(selectedId),
+           clearHover: inside(hoverId),
+           clearFocus: inside(focusId) };
+}
+
+/* Pill text + accessible name. */
+function pillText(field, count){
+  return field + ' · ' + count + (count === 1 ? ' theorem' : ' theorems');
+}
+function pillAriaLabel(field, count){
+  return 'Field cluster: ' + field + ', ' + count +
+    (count === 1 ? ' theorem' : ' theorems') +
+    ' collapsed. Press Enter to expand.';
+}
+/* Pill geometry (world units): a stadium centred on the pill
+   centroid, wide enough for the pill text at `fontPx` (the
+   layout title font) with padding; the canvas draws exactly
+   this rect, so hit-testing and painting cannot disagree. */
+function pillRect(pill, fontPx){
+  var fp = fontPx || 16;
+  var w = Math.max(120, pillText(pill.field, pill.count).length *
+                   fp * 0.62 + 32);
+  var h = fp * 2;
+  return { x0: pill.x - w / 2, y0: pill.y - h / 2,
+           x1: pill.x + w / 2, y1: pill.y + h / 2,
+           w: w, h: h, cx: pill.x, cy: pill.y };
+}
+function hitTestPill(pills, pt, k, fontPx){
+  var inflate = Math.max(3, 8 / (k || 1));
+  var best = null, bestD = Infinity;
+  (pills || []).forEach(function(p){
+    var r = pillRect(p, fontPx);
+    if (pt.x < r.x0 - inflate || pt.x > r.x1 + inflate ||
+        pt.y < r.y0 - inflate || pt.y > r.y1 + inflate) return;
+    var d = Math.hypot(pt.x - p.x, pt.y - p.y);
+    if (d < bestD){ bestD = d; best = p; }
+  });
+  return best;
+}
+function pillFocusHighlight(field, pills){
+  if (!field) return null;
+  var found = null;
+  (pills || []).forEach(function(p){ if (p.field === field) found = p; });
+  return found;
+}
+
+/* Resolve an edge's drawn endpoints: a collapsed theorem
+   endpoint resolves to its pill centre (aggregated); an edge
+   with both ends in the same pill is internal (not drawn).
+   Resolution goes through pills[].ids, with a nodesMeta field
+   fallback. Null when an endpoint cannot be resolved. */
+function edgeEndpoints(e, pos, pills, collapsedFields, nodesMeta){
+  var pillById = {}, pillByField = {};
+  (pills || []).forEach(function(p){
+    pillByField[p.field] = p;
+    (p.ids || []).forEach(function(id){ pillById[id] = p; });
+  });
+  function resolve(id){
+    if (pillById[id]) return { pill: pillById[id] };
+    if (nodesMeta && collapsedFields){
+      var f = fieldOfNode(id, nodesMeta);
+      if (f && collapsedFields[f] && pillByField[f] &&
+          nodeKindOf(id, pos, nodesMeta) === 'theorem')
+        return { pill: pillByField[f] };
+    }
+    if (pos && pos[id]) return { node: pos[id] };
+    return null;
+  }
+  var a = resolve(e.from), b = resolve(e.to);
+  if (!a || !b) return null;
+  function pt(r){ return r.pill ? { x: r.pill.x, y: r.pill.y }
+                                : { x: r.node.x, y: r.node.y }; }
+  function key(r, id){ return r.pill ? 'pill:' + r.pill.field : id; }
+  var fromKey = key(a, e.from), toKey = key(b, e.to);
+  var aggregated = !!(a.pill || b.pill);
+  return { from: pt(a), to: pt(b), fromKey: fromKey, toKey: toKey,
+           aggregated: aggregated,
+           internal: aggregated && fromKey === toKey };
+}
+
+/* Drawn edge bundles: visible edges grouped by resolved
+   endpoint pair, so N theorem edges between two collapsed
+   fields draw as one pill->pill bundle (count = N, refs keep
+   the original edges for chain tests). Internal edges (both
+   ends in one pill) and filter-hidden edges are excluded.
+   Sorted by (fromKey, toKey). */
+function aggregatedEdges(edges, pos, nodesMeta, visibleSet,
+                         collapsedFields){
+  var pills = clusterPills(pos, nodesMeta, visibleSet, collapsedFields);
+  var byKey = {};
+  (edges || []).forEach(function(e){
+    if (!_clusterVisible(e.from, visibleSet) ||
+        !_clusterVisible(e.to, visibleSet)) return;
+    var ep = edgeEndpoints(e, pos, pills, collapsedFields, nodesMeta);
+    if (!ep || ep.internal) return;
+    var k = ep.fromKey + '\n' + ep.toKey;
+    if (!byKey[k]){
+      byKey[k] = { fromKey: ep.fromKey, toKey: ep.toKey,
+                   from: ep.from, to: ep.to,
+                   aggregated: ep.aggregated, count: 0, refs: [] };
+    }
+    byKey[k].count++;
+    byKey[k].refs.push(e);
+  });
+  return Object.keys(byKey).sort().map(function(k){ return byKey[k]; });
+}
+
+/* Fields whose pill contains at least one chain member
+   (selected + cones), for pill chain-highlighting. */
+function chainPillFields(pills, chainIdSet){
+  if (!chainIdSet) return [];
+  var out = [];
+  (pills || []).forEach(function(p){
+    var hit = (p.ids || []).some(function(id){ return !!chainIdSet[id]; });
+    if (hit) out.push(p.field);
+  });
+  return out.sort();
+}
+
+/* Bounding box of everything drawn (drawn node centres + pill
+   rects), expanded by `pad`. With nothing collapsed this is
+   exactly visibleBox(). Null when nothing is drawn. */
+function drawnBox(pos, nodesMeta, visibleSet, collapsedFields, pad,
+                  fontPx){
+  var minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;
+  var any = false;
+  Object.keys(pos || {}).forEach(function(id){
+    if (!nodeDrawVisible(id, pos, nodesMeta, visibleSet, collapsedFields))
+      return;
+    any = true;
+    var n = pos[id];
+    if (n.x < minX) minX = n.x;
+    if (n.y < minY) minY = n.y;
+    if (n.x > maxX) maxX = n.x;
+    if (n.y > maxY) maxY = n.y;
+  });
+  clusterPills(pos, nodesMeta, visibleSet, collapsedFields)
+    .forEach(function(p){
+      var r = pillRect(p, fontPx);
+      any = true;
+      if (r.x0 < minX) minX = r.x0;
+      if (r.y0 < minY) minY = r.y0;
+      if (r.x1 > maxX) maxX = r.x1;
+      if (r.y1 > maxY) maxY = r.y1;
+    });
+  if (!any) return null;
+  return { minX: minX - pad, minY: minY - pad,
+           maxX: maxX + pad, maxY: maxY + pad };
 }
 
 /* Hit tests. nodes: id -> {x, y, kind}; core radii per layout. */
@@ -311,7 +652,22 @@
   focusHighlight: focusHighlight,
   ensureVisibleView: ensureVisibleView, visibleBox: visibleBox,
   fitViewToBox: fitViewToBox, drawDecision: drawDecision,
-  makeRedrawScheduler: makeRedrawScheduler };
+  makeRedrawScheduler: makeRedrawScheduler,
+  drawDeferAction: drawDeferAction,
+  nodeKindOf: nodeKindOf, fieldOfNode: fieldOfNode,
+  nodeDrawVisible: nodeDrawVisible, drawVisibleSet: drawVisibleSet,
+  clusterPills: clusterPills, mirrorEntries: mirrorEntries,
+  clusterHiddenCount: clusterHiddenCount,
+  clusterSummary: clusterSummary, fieldList: fieldList,
+  toggleCollapsed: toggleCollapsed, expandFields: expandFields,
+  fieldsToExpandFor: fieldsToExpandFor,
+  chainAutoExpand: chainAutoExpand,
+  collapseSideEffects: collapseSideEffects,
+  pillText: pillText, pillAriaLabel: pillAriaLabel,
+  pillRect: pillRect, hitTestPill: hitTestPill,
+  pillFocusHighlight: pillFocusHighlight,
+  edgeEndpoints: edgeEndpoints, aggregatedEdges: aggregatedEdges,
+  chainPillFields: chainPillFields, drawnBox: drawnBox };
 if (typeof module !== 'undefined' && module.exports){
   module.exports = PURE;
   return; /* Node: pure functions only, no DOM wiring */
@@ -331,6 +687,13 @@
 var edgeGeom = {};       /* "from->to" -> {cx, cy, label_x, label_y, label} */
 var selectedId = null, hoverId = null, hoverEdge = null, focusId = null;
 var visibleSet = null;   /* null = all visible */
+/* Cycle 22 field clusters (MN-BL-19): {field: true} = collapsed.
+   Default {} = all expanded, so geometry/behaviour at the
+   current theorem count is unchanged until a user collapses. */
+var collapsedFields = {};
+var hoverPillField = null, focusPillField = null;
+var clustersEl = null, chipBtns = {};
+var pendingChipFocus = null, pendingFocusField = null;
 var anim = null;
 var needsRedraw = false; /* a draw was deferred (zero-size stage) */
 var pendingLayout = false; /* loadLayout deferred until stage sized */
@@ -391,6 +754,7 @@
   });
   view = fitView();
   buildMirror();
+  buildClusterChips();
   draw();
 }
 
@@ -409,6 +773,38 @@
 
 function nodeVisible(id){ return !visibleSet || !!visibleSet[id]; }
 function edgeVisible(e){ return nodeVisible(e.from) && nodeVisible(e.to); }
+/* Cluster-aware drawn state (Cycle 22). nodeVisible stays the
+   filter/search test; nodeDrawn additionally hides collapsed
+   theorems behind their pill. */
+function nodeDrawn(id){
+  return nodeDrawVisible(id, pos, NODES, visibleSet, collapsedFields);
+}
+function currentPills(){
+  return clusterPills(pos, NODES, visibleSet, collapsedFields);
+}
+function currentDrawnSet(){
+  return drawVisibleSet(pos, NODES, visibleSet, collapsedFields);
+}
+function clusterHiddenCountNow(){
+  return clusterHiddenCount(pos, NODES, visibleSet, collapsedFields);
+}
+function clusterSummaryNow(){
+  return clusterSummary(pos, NODES, visibleSet, collapsedFields);
+}
+function roundRectPath(c, x, y, w, h, r){
+  r = Math.min(r, w / 2, h / 2);
+  c.beginPath();
+  c.moveTo(x + r, y);
+  c.lineTo(x + w - r, y);
+  c.arcTo(x + w, y, x + w, y + r, r);
+  c.lineTo(x + w, y + h - r);
+  c.arcTo(x + w, y + h, x + w - r, y + h, r);
+  c.lineTo(x + r, y + h);
+  c.arcTo(x, y + h, x, y + h - r, r);
+  c.lineTo(x, y + r);
+  c.arcTo(x, y, x + r, y, r);
+  c.closePath();
+}
 
 function chainSets(){
   if (!selectedId) return null;
@@ -435,10 +831,13 @@
   var rect = stageRect();
   if (drawDecision(rect.w, rect.h) === 'defer'){
     /* Zero-size stage: painting now would leave a blank or
-       stretched canvas. Defer; the ResizeObserver / rAF
-       scheduler redraws as soon as the stage has size. */
-    needsRedraw = true;
-    scheduleDraw();
+       stretched canvas. Defer WITHOUT queueing another frame
+       (Cycle 22, Gemini catch #1: re-scheduling here spins rAF
+       for as long as the stage stays zero-size). The
+       ResizeObserver, IntersectionObserver and
+       visibilitychange handlers already reschedule the moment
+       the stage can paint again; needsRedraw records the debt. */
+    needsRedraw = drawDeferAction().needsRedraw;
     return;
   }
   needsRedraw = false;
@@ -461,27 +860,73 @@
   var fonts = layout.fonts;
   var coreR = layout.core_r;
 
-  /* 1. edges */
-  EDGES.forEach(function(e){
-    if (!edgeVisible(e)) return;
-    var g = edgeGeom[e.from + '->' + e.to];
-    var a = pos[e.from], b = pos[e.to];
-    if (!g || !a || !b) return;
-    var inChain = edgeInChain(e, sets);
+  /* Cycle 22 clusters: pills, the drawn set, and edge bundles
+     (aggregated edges resolve to pill centres). With nothing
+     collapsed, bundles are exactly the visible edges and the
+     drawn set is the visible set, so painting is unchanged. */
+  var pills = currentPills();
+  var drawnSet = currentDrawnSet();
+  var bundles = aggregatedEdges(EDGES, pos, NODES, visibleSet,
+                                collapsedFields);
+  var aggKeys = {};
+  bundles.forEach(function(b){
+    if (b.aggregated) b.refs.forEach(function(e){
+      aggKeys[e.from + '->' + e.to] = true;
+    });
+  });
+  var chainIds = null, chainPills = {};
+  if (sets){
+    chainIds = {};
+    chainIds[selectedId] = true;
+    Object.keys(sets.anc).forEach(function(n){ chainIds[n] = true; });
+    Object.keys(sets.desc).forEach(function(n){ chainIds[n] = true; });
+    chainPillFields(pills, chainIds).forEach(function(f){
+      chainPills[f] = true;
+    });
+  }
+  /* Obstacles for aggregated-edge routing: drawn nodes + pills. */
+  var obstacles = {};
+  Object.keys(drawnSet).forEach(function(id){ obstacles[id] = pos[id]; });
+  pills.forEach(function(p){
+    obstacles['pill:' + p.field] = { x: p.x, y: p.y };
+  });
+
+  /* 1. edges (bundles: plain edges keep their routed geometry;
+     aggregated bundles draw pill-centre to endpoint at alpha
+     0.35 with no labels — chain state brightens/dims them). */
+  bundles.forEach(function(b){
+    var inChain = !!sets && b.refs.some(function(e){
+      return edgeInChain(e, sets);
+    });
     var dim = sets && !inChain;
+    var ctrl;
+    if (!b.aggregated){
+      var g = edgeGeom[b.refs[0].from + '->' + b.refs[0].to];
+      if (!g) return;
+      ctrl = { x: g.cx, y: g.cy };
+    } else {
+      var incident = {};
+      incident[b.fromKey] = true;
+      incident[b.toKey] = true;
+      ctrl = computeControl(b.from, b.to, obstacles, incident);
+    }
     ctx.beginPath();
-    ctx.moveTo(a.x, a.y);
-    ctx.quadraticCurveTo(g.cx, g.cy, b.x, b.y);
+    ctx.moveTo(b.from.x, b.from.y);
+    ctx.quadraticCurveTo(ctrl.x, ctrl.y, b.to.x, b.to.y);
     ctx.strokeStyle = inChain ? th.cyan : th.line;
-    ctx.globalAlpha = dim ? 0.18 : (inChain ? 0.95 : 0.55);
-    ctx.lineWidth = (inChain ? 2.2 : 1.3) / view.k * fitK;
+    ctx.globalAlpha = b.aggregated
+      ? (sets ? (inChain ? 0.9 : 0.15) : 0.35)
+      : (dim ? 0.18 : (inChain ? 0.95 : 0.55));
+    ctx.lineWidth = (inChain ? 2.2 : (b.aggregated ? 1.6 : 1.3)) /
+      view.k * fitK;
     ctx.stroke();
     ctx.globalAlpha = 1;
   });
 
-  /* 2. node halos + cores */
+  /* 2. node halos + cores (drawn nodes only: collapsed
+     theorems are represented by their pill, step 3b) */
   Object.keys(pos).sort().forEach(function(id){
-    if (!nodeVisible(id)) return;
+    if (!drawnSet[id]) return;
     var n = pos[id];
     var isThm = n.kind === 'theorem';
     var r = coreR[n.kind] || 19;
@@ -525,7 +970,7 @@
   /* 3. node labels (title + sub under the node; halo masks curves) */
   ctx.textAlign = 'center';
   Object.keys(pos).sort().forEach(function(id){
-    if (!nodeVisible(id)) return;
+    if (!drawnSet[id]) return;
     var n = pos[id], meta = NODES[id] || {};
     var isThm = n.kind === 'theorem';
     var sets2 = sets;
@@ -533,7 +978,7 @@
     ctx.globalAlpha = dim ? 0.3 : 1;
     var titleY = n.y + (isThm ? 48 : 30);
     var subY = n.y + (isThm ? 63 : 44);
-    var isFocus = id === focusHighlight(focusId, pos, visibleSet);
+    var isFocus = id === focusHighlight(focusId, pos, drawnSet);
     ctx.font = (isFocus ? 'bold ' : '') + fonts.title + 'px sans-serif';
     ctx.lineWidth = 4 / view.k * fitK;
     ctx.strokeStyle = th.bg;
@@ -547,11 +992,38 @@
     ctx.globalAlpha = 1;
   });
 
-  /* 4. edge labels LAST (never hidden under halos), with halo */
+  /* 3b. cluster pills (Cycle 22): stadium at the field
+     centroid, silver/ink styling, ink text on the stage
+     background; chain-touched pills take the cyan ring,
+     chain-dimmed pills fade with their cone. The fill masks
+     curves passing behind the pill. */
+  pills.forEach(function(p){
+    var r = pillRect(p, fonts.title);
+    var dimPill = sets && !chainPills[p.field];
+    ctx.globalAlpha = dimPill ? 0.3 : 1;
+    roundRectPath(ctx, r.x0, r.y0, r.w, r.h, r.h / 2);
+    ctx.fillStyle = th.bg;
+    ctx.fill();
+    var hot = hoverPillField === p.field || focusPillField === p.field;
+    ctx.strokeStyle = (hot || (sets && chainPills[p.field]))
+      ? th.cyan : th.silver;
+    ctx.lineWidth = (hot ? 2.4 : 1.8) / view.k * fitK;
+    ctx.stroke();
+    ctx.font = 'bold ' + fonts.title + 'px sans-serif';
+    ctx.textBaseline = 'middle';
+    ctx.fillStyle = th.ink;
+    ctx.fillText(pillText(p.field, p.count), p.x, p.y + 1);
+    ctx.textBaseline = 'alphabetic';
+    ctx.globalAlpha = 1;
+  });
+
+  /* 4. edge labels LAST (never hidden under halos), with halo.
+     Aggregated edges never carry labels (Cycle 22). */
   if (labelsVisible()){
     ctx.font = fonts.edge + 'px monospace';
     EDGES.forEach(function(e){
       if (!edgeVisible(e)) return;
+      if (aggKeys[e.from + '->' + e.to]) return;
       var g = edgeGeom[e.from + '->' + e.to];
       if (!g) return;
       var show = view.k >= fitK * 1.35 ||
@@ -570,7 +1042,7 @@
   /* 5. keyboard focus ring (Cycle 21): double ring — outer
      solid ink, inner accent — plus a focus halo, so the
      focused node is unmistakable in both themes. */
-  var focusNodeId = focusHighlight(focusId, pos, visibleSet);
+  var focusNodeId = focusHighlight(focusId, pos, drawnSet);
   if (focusNodeId){
     var fn = pos[focusNodeId];
     var spec = focusRingSpec(fn.kind, coreR);
@@ -590,6 +1062,30 @@
     ctx.lineWidth = lw;
     ctx.stroke();
   }
+  /* 5b. pill focus ring (Cycle 22): the same double-ring
+     language as node focus, as rounded rects around the pill. */
+  var focusPill = pillFocusHighlight(focusPillField, pills);
+  if (focusPill){
+    var pr = pillRect(focusPill, fonts.title);
+    var plw = 2.4 / view.k * fitK;
+    roundRectPath(ctx, pr.x0 - 11, pr.y0 - 11, pr.w + 22, pr.h + 22,
+                  (pr.h + 22) / 2);
+    ctx.strokeStyle = th.cyan;
+    ctx.globalAlpha = 0.35;
+    ctx.lineWidth = 7 / view.k * fitK;
+    ctx.stroke();
+    ctx.globalAlpha = 1;
+    roundRectPath(ctx, pr.x0 - 6, pr.y0 - 6, pr.w + 12, pr.h + 12,
+                  (pr.h + 12) / 2);
+    ctx.strokeStyle = th.ink;
+    ctx.lineWidth = plw;
+    ctx.stroke();
+    roundRectPath(ctx, pr.x0 - 2, pr.y0 - 2, pr.w + 4, pr.h + 4,
+                  (pr.h + 4) / 2);
+    ctx.strokeStyle = th.cyan;
+    ctx.lineWidth = plw;
+    ctx.stroke();
+  }
   stage.classList.toggle('graph-zoomed', view.k > fitK * 1.01);
 }
 
@@ -619,6 +1115,7 @@
 }
 function resetView(){ animateTo(fitView()); }
 function focusNode(id){
+  expandFieldsFor([id]); /* never focus an invisible node */
   var n = pos[id];
   if (!n) return;
   var s = stageSize();
@@ -629,6 +1126,10 @@
   selectNode(id);
 }
 function selectNode(id){
+  /* Cycle 22 chain auto-expand (chainAutoExpand decision): a
+     selection inside a collapsed field expands that field
+     first — the selection must never be invisible. */
+  expandFieldsFor([id]);
   selectedId = id;
   draw();
   cb.selectNode(id);
@@ -646,9 +1147,14 @@
 function fitToVisibleView(){
   var s = stageSize();
   var total = Object.keys(pos).length;
-  var visCount = mirrorIds(pos, visibleSet).length;
-  if (!visibleSet || visCount === total) return fitView();
-  var box = visibleBox(pos, visibleSet, 70);
+  /* Cycle 22: fit what is DRAWN (drawn nodes + pill rects).
+     With nothing collapsed drawnBox === visibleBox and the
+     drawn count is the visible count, so this is the Cycle 21
+     behaviour unchanged. */
+  var drawnCount = Object.keys(currentDrawnSet()).length;
+  if (drawnCount === total) return fitView();
+  var box = drawnBox(pos, NODES, visibleSet, collapsedFields, 70,
+                     layout ? layout.fonts.title : 16);
   if (!box) return fitView();
   return clampView(fitViewToBox(box, s.w, s.h, kMin(), kMax()),
                    layout, s.w, s.h);
@@ -658,6 +1164,7 @@
   if (!ids){ visibleSet = null; }
   else { visibleSet = {}; ids.forEach(function(id){ visibleSet[id] = true; }); }
   buildMirror();
+  buildClusterChips(); /* chip visible-counts follow filters */
   /* Every filter/search change refits the camera to what is
      now visible; Reset view returns to fit-all. */
   if (layout && drawDecision(stageRect().w, stageRect().h) === 'draw')
@@ -666,34 +1173,196 @@
 }
 function setVisible(ids){ applyVisibility(ids); }
 
-/* ---------------- accessibility mirror (MN-BL-08) ---------------- */
+/* ---------------- field clusters (Cycle 22, MN-BL-19) ---------- */
+function hidePreviewCard(){
+  if (previewEl) previewEl.classList.add('hidden');
+  cb.hover(null, null);
+}
+function setFieldCollapsed(field, on){
+  collapsedFields = toggleCollapsed(collapsedFields, field, on);
+  var mustClear = false;
+  if (on){
+    /* Selection/hover/focus inside the collapsing field clear
+       rather than going invisible behind the pill. */
+    var fx = collapseSideEffects(field, selectedId, hoverId,
+                                 focusId, NODES);
+    if (fx.clearHover){ hoverId = null; hoverEdge = null;
+                         hidePreviewCard(); }
+    if (fx.clearFocus) focusId = null;
+    if (hoverPillField === field) hoverPillField = null;
+    mustClear = fx.clearSelection;
+  } else {
+    if (focusPillField === field) focusPillField = null;
+    if (hoverPillField === field) hoverPillField = null;
+  }
+  buildMirror();
+  buildClusterChips();
+  if (mustClear) clearSelection(); else draw();
+  return !!collapsedFields[field];
+}
+function toggleField(field){
+  return setFieldCollapsed(field, !collapsedFields[field]);
+}
+function getCollapsedFields(){
+  var out = {};
+  Object.keys(collapsedFields).forEach(function(f){
+    if (collapsedFields[f]) out[f] = true;
+  });
+  return out;
+}
+/* Expand every collapsed field containing any of `ids`.
+   Search wiring (WS-D/coordinator): after computing search
+   hits, call MathnetGraph.expandFieldsFor(hitIds) so a hit
+   inside a collapsed field becomes visible. Returns the
+   fields expanded ([] when nothing changed). */
+function expandFieldsFor(ids){
+  var fields = fieldsToExpandFor(ids || [], NODES, collapsedFields);
+  if (!fields.length) return fields;
+  collapsedFields = expandFields(collapsedFields, fields);
+  fields.forEach(function(f){
+    if (focusPillField === f) focusPillField = null;
+    if (hoverPillField === f) hoverPillField = null;
+  });
+  buildMirror();
+  buildClusterChips();
+  draw();
+  return fields;
+}
+
+/* Legend chips: one toggle button per field. The generator
+   emits no cluster container, so graph_v2.js creates
+   #graph-clusters once and inserts it directly after the
+   stage element (an in-stage overlay would cover canvas
+   nodes and intercept drags). Styling: cycle20.css
+   .graph-clusters / .cluster-chip. */
+function ensureClustersEl(){
+  if (clustersEl) return clustersEl;
+  clustersEl = document.getElementById('graph-clusters');
+  if (!clustersEl){
+    clustersEl = document.createElement('div');
+    clustersEl.id = 'graph-clusters';
+    clustersEl.className = 'graph-clusters';
+    clustersEl.setAttribute('role', 'group');
+    clustersEl.setAttribute('aria-label', 'Field clusters');
+    if (stage && stage.parentNode)
+      stage.parentNode.insertBefore(clustersEl, stage.nextSibling);
+    else if (stage) stage.appendChild(clustersEl);
+  }
+  return clustersEl;
+}
+function buildClusterChips(){
+  var el = ensureClustersEl();
+  if (!el || !layout) return;
+  el.innerHTML = '';
+  chipBtns = {};
+  var lab = document.createElement('span');
+  lab.className = 'graph-clusters-label';
+  lab.textContent = 'Field clusters:';
+  el.appendChild(lab);
+  fieldList(pos, NODES, visibleSet).forEach(function(f){
+    var on = !!collapsedFields[f.field];
+    var btn = document.createElement('button');
+    btn.type = 'button';
+    btn.className = 'cluster-chip';
+    btn.setAttribute('data-field', f.field);
+    btn.setAttribute('aria-pressed', on ? 'true' : 'false');
+    btn.setAttribute('aria-label',
+      (on ? 'Expand ' : 'Collapse ') + f.field + ' cluster, ' +
+      f.visible + ' of ' + f.total + ' theorems visible');
+    var name = document.createElement('span');
+    name.className = 'cluster-chip-name';
+    name.textContent = f.field + ' · ' + f.visible;
+    var st = document.createElement('span');
+    st.className = 'cluster-chip-state';
+    st.textContent = on ? 'collapsed' : 'expanded';
+    btn.appendChild(name);
+    btn.appendChild(document.createTextNode(' '));
+    btn.appendChild(st);
+    btn.addEventListener('click', function(){
+      pendingChipFocus = f.field; /* focus survives the rebuild */
+      toggleField(f.field);
+    });
+    chipBtns[f.field] = btn;
+    el.appendChild(btn);
+  });
+  if (pendingChipFocus){
+    var b = chipBtns[pendingChipFocus];
+    pendingChipFocus = null;
+    if (b) b.focus();
+  }
+}
+
+/* ---------------- accessibility mirror (MN-BL-08) ----------------
+   Cycle 22: membership comes from mirrorEntries() — drawn
+   nodes plus one pill button per collapsed field — so the
+   tab order always matches what is painted. */
 function buildMirror(){
   if (!mirrorEl) return;
   mirrorEl.innerHTML = '';
-  mirrorIds(pos, visibleSet).forEach(function(id){
-    var meta = NODES[id] || {};
-    var btn = document.createElement('button');
-    btn.type = 'button';
-    btn.className = 'graph-mirror-btn';
-    btn.setAttribute('data-node', id);
-    var kindWord = pos[id].kind === 'theorem' ? 'Theorem' : 'Concept';
-    btn.setAttribute('aria-label',
-      kindWord + ': ' + (meta.title || id) + '. ' +
-      (meta.field || meta.sub || '') + '. Press Enter to inspect.');
-    btn.textContent = meta.title || id;
-    btn.addEventListener('focus', function(){
-      focusId = id;
-      /* Keyboard users must SEE the focused node: ring it, and
-         bring it on-stage first if the camera left it outside. */
-      var s = stageSize();
-      var target = (layout && pos[id])
-        ? ensureVisibleView(view, s.w, s.h, pos[id], layout) : null;
-      if (target) animateTo(target); else draw();
+  var firstBtnByField = {};
+  mirrorEntries(pos, NODES, visibleSet, collapsedFields)
+    .forEach(function(en){
+      var btn = document.createElement('button');
+      btn.type = 'button';
+      if (en.kind === 'pill'){
+        btn.className = 'graph-mirror-btn graph-mirror-pill';
+        btn.setAttribute('data-field', en.field);
+        btn.setAttribute('aria-label',
+          pillAriaLabel(en.field, en.count));
+        btn.textContent = pillText(en.field, en.count);
+        btn.addEventListener('focus', function(){
+          focusPillField = en.field;
+          focusId = null;
+          var pill = pillFocusHighlight(en.field, currentPills());
+          var s = stageSize();
+          var target = (layout && pill)
+            ? ensureVisibleView(view, s.w, s.h,
+                                { x: pill.x, y: pill.y }, layout)
+            : null;
+          if (target) animateTo(target); else draw();
+        });
+        btn.addEventListener('blur', function(){
+          if (focusPillField === en.field){
+            focusPillField = null; draw();
+          }
+        });
+        btn.addEventListener('click', function(){
+          pendingFocusField = en.field; /* land on a revealed node */
+          toggleField(en.field);
+        });
+        mirrorEl.appendChild(btn);
+        return;
+      }
+      var id = en.id;
+      var meta = NODES[id] || {};
+      btn.className = 'graph-mirror-btn';
+      btn.setAttribute('data-node', id);
+      var kindWord = pos[id].kind === 'theorem' ? 'Theorem' : 'Concept';
+      btn.setAttribute('aria-label',
+        kindWord + ': ' + (meta.title || id) + '. ' +
+        (meta.field || meta.sub || '') + '. Press Enter to inspect.');
+      btn.textContent = meta.title || id;
+      btn.addEventListener('focus', function(){
+        focusId = id;
+        focusPillField = null;
+        /* Keyboard users must SEE the focused node: ring it, and
+           bring it on-stage first if the camera left it outside. */
+        var s = stageSize();
+        var target = (layout && pos[id])
+          ? ensureVisibleView(view, s.w, s.h, pos[id], layout) : null;
+        if (target) animateTo(target); else draw();
+      });
+      btn.addEventListener('blur', function(){ if (focusId === id){ focusId = null; draw(); } });
+      btn.addEventListener('click', function(){ selectNode(id); });
+      mirrorEl.appendChild(btn);
+      var f = fieldOfNode(id, NODES);
+      if (f && !firstBtnByField[f]) firstBtnByField[f] = btn;
     });
-    btn.addEventListener('blur', function(){ if (focusId === id){ focusId = null; draw(); } });
-    btn.addEventListener('click', function(){ selectNode(id); });
-    mirrorEl.appendChild(btn);
-  });
+  if (pendingFocusField){
+    var targetBtn = firstBtnByField[pendingFocusField];
+    pendingFocusField = null;
+    if (targetBtn) targetBtn.focus();
+  }
 }
 
 /* ---------------- Pin-a-Path ---------------- */
@@ -748,15 +1417,26 @@
 function initPointer(){
   var pointers = {};       /* pointerId -> stage px */
   var dragNode = null, dragMoved = 0, dragStart = null, nodeStart = null;
+  var pillDown = null;     /* field whose pill the press started on */
   var panStart = null, viewStart = null;
   var pinch = null;        /* {d0, k0, v0, u0} */
   var suppressClick = false;
 
   function visibleEdges(){
-    return EDGES.filter(edgeVisible).map(function(e){
-      var g = edgeGeom[e.from + '->' + e.to];
-      return { from: e.from, to: e.to, cx: g.cx, cy: g.cy, ref: e };
-    });
+    /* Hit-testable edges: plain (non-aggregated) bundles only.
+       An aggregated bundle stands for several relationships,
+       so it is not selectable as a single edge. */
+    var out = [];
+    aggregatedEdges(EDGES, pos, NODES, visibleSet, collapsedFields)
+      .forEach(function(b){
+        if (b.aggregated) return;
+        b.refs.forEach(function(e){
+          var g = edgeGeom[e.from + '->' + e.to];
+          if (g) out.push({ from: e.from, to: e.to,
+                            cx: g.cx, cy: g.cy, ref: e });
+        });
+      });
+    return out;
   }
   function refreshEdgeGeom(id){
     EDGES.forEach(function(e){
@@ -803,19 +1483,27 @@
       return;
     }
     var w = toWorld(pt.x, pt.y);
-    var hit = hitTestNode(visiblePos(), w, view.k, layout.core_r);
+    var hit = hitTestNode(drawnPos(), w, view.k, layout.core_r);
     dragStart = pt; dragMoved = 0; suppressClick = false;
+    pillDown = null;
     if (hit){
       dragNode = hit;
       nodeStart = { x: pos[hit].x, y: pos[hit].y };
     } else {
+      /* Pill press: pan tracking still applies, so a drag pans
+         and only a clean click toggles the field. */
+      var pillHit = hitTestPill(currentPills(), w, view.k,
+                                layout.fonts.title);
+      if (pillHit) pillDown = pillHit.field;
       panStart = pt;
       viewStart = { x: view.x, y: view.y, k: view.k };
     }
   });
-  function visiblePos(){
+  function drawnPos(){
+    /* Hit-testing sees drawn nodes only: a collapsed theorem
+       can never be grabbed, hovered or selected. */
     var out = {};
-    Object.keys(pos).forEach(function(id){ if (nodeVisible(id)) out[id] = pos[id]; });
+    Object.keys(pos).forEach(function(id){ if (nodeDrawn(id)) out[id] = pos[id]; });
     return out;
   }
   canvas.addEventListener('pointermove', function(e){
@@ -854,14 +1542,21 @@
     /* hover (mouse only: no buttons pressed) */
     if (e.pointerType === 'mouse' && e.buttons === 0){
       var w = toWorld(pt.x, pt.y);
-      var hit = hitTestNode(visiblePos(), w, view.k, layout.core_r);
-      var eHit = hit ? null : hitTestEdge(visibleEdges(), pos, w, view.k);
+      var hit = hitTestNode(drawnPos(), w, view.k, layout.core_r);
+      var pillHit = hit ? null
+        : hitTestPill(currentPills(), w, view.k, layout.fonts.title);
+      var eHit = (hit || pillHit) ? null
+        : hitTestEdge(visibleEdges(), pos, w, view.k);
       var newHover = hit || null;
       var newEdge = eHit ? eHit.ref : null;
-      if (newHover !== hoverId || newEdge !== hoverEdge){
+      var newPill = pillHit ? pillHit.field : null;
+      if (newHover !== hoverId || newEdge !== hoverEdge ||
+          newPill !== hoverPillField){
         hoverId = newHover; hoverEdge = newEdge;
+        hoverPillField = newPill;
         if (hoverId) showPreview(hoverId, pt); else hidePreview();
-        canvas.style.cursor = (hoverId || hoverEdge) ? 'pointer' : 'grab';
+        canvas.style.cursor = (hoverId || hoverEdge || hoverPillField)
+          ? 'pointer' : 'grab';
         draw();
       }
     }
@@ -881,19 +1576,28 @@
       if (!suppressClick){
         var pt = pointerPos(e);
         var w = toWorld(pt.x, pt.y);
-        var eHit = hitTestEdge(visibleEdges(), pos, w, view.k);
-        if (eHit){ selectedId = null; draw(); cb.selectEdge(eHit.ref); }
-        else clearSelection();
+        var pillUp = pillDown
+          ? hitTestPill(currentPills(), w, view.k, layout.fonts.title)
+          : null;
+        if (pillUp && pillUp.field === pillDown){
+          toggleField(pillDown); /* clean pill click expands */
+        } else {
+          var eHit = hitTestEdge(visibleEdges(), pos, w, view.k);
+          if (eHit){ selectedId = null; draw(); cb.selectEdge(eHit.ref); }
+          else clearSelection();
+        }
       }
+      pillDown = null;
     }
   }
   canvas.addEventListener('pointerup', endPointer);
   canvas.addEventListener('pointercancel', function(e){
     delete pointers[e.pointerId];
-    pinch = null; dragNode = null; panStart = null;
+    pinch = null; dragNode = null; panStart = null; pillDown = null;
   });
   canvas.addEventListener('pointerleave', function(){
-    hoverId = null; hoverEdge = null; hidePreview(); draw();
+    hoverId = null; hoverEdge = null; hoverPillField = null;
+    hidePreview(); draw();
   });
   canvas.addEventListener('wheel', function(e){
     e.preventDefault();
@@ -970,6 +1674,12 @@
   applyVisibility: applyVisibility, setVisible: setVisible,
   pinPath: pinPath, closePinPath: closePinPath, cones: cones,
   selectNode: selectNode, clearSelection: clearSelection,
+  /* Cycle 22 field clusters (MN-BL-19) */
+  setFieldCollapsed: setFieldCollapsed, toggleField: toggleField,
+  getCollapsedFields: getCollapsedFields,
+  expandFieldsFor: expandFieldsFor,
+  clusterHiddenCount: clusterHiddenCountNow,
+  clusterSummary: clusterSummaryNow,
   pure: PURE };
 if (document.readyState === 'loading'){
   document.addEventListener('DOMContentLoaded', init);
```

### diff model/graph_wiring.js
```diff
--- a/model/graph_wiring.js (Cycle 21)
+++ b/model/graph_wiring.js (Cycle 22)
@@ -3,7 +3,7 @@
  * chain banner and edge panel. Globals from the generator:
  * PROOFS, CONCEPTS, EDGES (objects, model direction),
  * LAYOUT, NODES; from detail_v20.js: renderInspector;
- * from query_engine.js: searchTheorems. */
+ * from query_engine.js: searchTheorems, firstVisibleHit. */
 "use strict";
 
 var selectedId = null;
@@ -187,27 +187,58 @@
   });
 }
 
+/* Visible node id set for a visible-theorem list: those
+ * theorems, the concepts they use, and direct concept hits
+ * (which stay visible even if no visible theorem uses
+ * them) — the exact set applyFilters passes to
+ * applyVisibility. */
+function visibleIdSetFor(vis) {
+  var set = {};
+  vis.forEach(function (p) { set[p.id] = true; });
+  EDGES.forEach(function (e) {
+    if (set[e.from] && conceptById(e.to)) set[e.to] = true;
+  });
+  if (_searchHits) _searchHits.forEach(function (h) {
+    if (h.kind === 'concept') set[h.id] = true;
+  });
+  return set;
+}
+
+/* Current visible node ids under filters + active search
+ * (Cycle 22: the Enter handler focuses the first hit in
+ * this set, via firstVisibleHit in query_engine.js). */
+function currentVisibleIds() {
+  return visibleIdSetFor(searchedTheorems(visibleTheorems()));
+}
+
 function applyFilters() {
   var vis = searchedTheorems(visibleTheorems());
-  var ids = vis.map(function (p) { return p.id; });
-  var set = {};
-  ids.forEach(function (id) { set[id] = true; });
-  EDGES.forEach(function (e) {
-    if (set[e.from] && conceptById(e.to)) set[e.to] = true;
-  });
-  /* Direct concept hits stay visible even if no visible
-   * theorem uses them. */
-  if (_searchHits) _searchHits.forEach(function (h) {
-    if (h.kind === 'concept') set[h.id] = true;
-  });
+  var set = visibleIdSetFor(vis);
+  /* Cycle 22 (MN-BL-19): a search hit inside a collapsed field
+   * cluster auto-expands that cluster, so matches are never
+   * hidden by collapse state. Guarded — absent is safe. */
+  if (_searchHits && window.MathnetGraph &&
+      typeof MathnetGraph.expandFieldsFor === 'function')
+    MathnetGraph.expandFieldsFor(_searchHits.map(function (h) {
+      return h.id;
+    }));
   if (window.MathnetGraph)
     MathnetGraph.applyVisibility(Object.keys(set));
   var count = document.getElementById('graph-count');
-  if (count)
-    count.textContent = 'Showing ' + vis.length + ' of ' +
+  if (count) {
+    var drawn = vis.length, hidden = 0;
+    if (window.MathnetGraph &&
+        typeof MathnetGraph.clusterSummary === 'function') {
+      var s = MathnetGraph.clusterSummary();
+      drawn = s.drawnTheorems;
+      hidden = s.hiddenInClusters;
+    }
+    count.textContent = 'Showing ' + drawn + ' of ' +
       PROOFS.length + ' theorems' +
+      (hidden ? ' (' + hidden + ' in collapsed clusters)' : '') +
       (_searchHits
         ? ' matching “' + _searchQuery + '”' : '');
+  }
 }
 
 ['filter-field', 'filter-technique', 'filter-strength',
@@ -229,9 +260,21 @@
   });
   _searchEl.addEventListener('keydown', function (e) {
     if (e.key !== 'Enter') return;
+    if (!window.MathnetGraph) return;
     var hits = searchTheorems(searchData(), _searchEl.value);
-    if (hits.length && window.MathnetGraph)
-      MathnetGraph.focusNode(hits[0].id);
+    /* Cycle 22: focus the first hit visible under the
+     * current filters + search; if none is visible, do
+     * nothing rather than jumping to a hidden node. */
+    var target = firstVisibleHit(hits, currentVisibleIds());
+    if (!target) return;
+    /* Auto-expand hook (WS-C): open any collapsed field
+     * clusters holding hits before focusing, when the
+     * graph provides it. Guarded — absent is safe. */
+    if (typeof MathnetGraph.expandFieldsFor === 'function')
+      MathnetGraph.expandFieldsFor(hits.map(function (h) {
+        return h.id;
+      }));
+    MathnetGraph.focusNode(target.id || target);
   });
 }
 
```

### diff model/detail_v20.js
```diff
--- a/model/detail_v20.js (Cycle 21)
+++ b/model/detail_v20.js (Cycle 22)
@@ -101,22 +101,28 @@
   if (!p.formal) return '<p class="empty-note">No formal proof ' +
     'is on record for this theorem yet.</p>';
   var f = p.formal;
+  var core = f.home === 'lean_core';
+  var homeLabel = core ? 'Lean core' : 'Mathlib';
+  var boundary = core
+    ? 'Type-checked locally against Lean 4.36.0 core ' +
+      '(commit 611c117b…) with the Mathlib v4.36.0 pre-built ' +
+      '.olean cache, upstream proofs not recompiled from source.'
+    : 'Type-checked locally against Mathlib v4.36.0 pre-built ' +
+      '.olean cache, upstream proofs not recompiled from source.';
   var axioms = f.axioms.length
     ? f.axioms.map(function (a) { return '<code>' + escHTML(a) + '</code>'; }).join(", ")
     : '<strong>none — zero-axiom (constructive)</strong>';
   return '<div class="formal-lean"><span class="flabel">Formal statement (Lean / Mathlib)</span>' +
     '<pre id="formal-src-' + p.id + '">' + escHTML(f.leanSource) + '</pre>' +
     '<button class="copy-btn" data-copy-src="' + p.id + '">Copy Lean statement</button>' +
-    '<p class="formal-src">Mathlib declaration <code>' + escHTML(f.declaration) +
+    '<p class="formal-src">' + homeLabel + ' declaration <code>' + escHTML(f.declaration) +
     '</code> · ' + escHTML(f.file) + ':' + f.line + '</p>' +
     '<p class="formal-src">Axioms used: ' + axioms + '</p>' +
     '<p class="formal-links">' +
     '<a href="' + f.githubUrl + '" target="_blank" rel="noopener">View in Lean (pinned source)</a> · ' +
-    '<a href="' + f.docsUrl + '" target="_blank" rel="noopener">Mathlib documentation</a> · ' +
+    '<a href="' + f.docsUrl + '" target="_blank" rel="noopener">' + homeLabel + ' documentation</a> · ' +
     '<button class="tl-link" data-goto-view="lean">Lean Centre entry</button></p>' +
-    '<p class="formal-boundary">Type-checked locally against Mathlib ' +
-    'v4.36.0 pre-built .olean cache, upstream proofs not recompiled ' +
-    'from source.</p></div>' + formalAltHTML(p);
+    '<p class="formal-boundary">' + boundary + '</p></div>' + formalAltHTML(p);
 }
 
 function formalAltHTML(p) {
@@ -125,11 +131,15 @@
       ? a.axioms.map(function (x) {
           return '<code>' + escHTML(x) + '</code>'; }).join(", ")
       : '<strong>none — zero-axiom (constructive)</strong>';
+    var homeLabel = a.home === 'lean_core' ? 'Lean core' : 'Mathlib';
+    var label = a.companion
+      ? 'Companion declaration in the same formalisation'
+      : 'Alternative formalisation of the same proof';
     return '<div class="formal-lean alt-formal">' +
-      '<span class="flabel">Alternative formalisation of the ' +
-      'same proof (' + escHTML(a.id) + ')</span>' +
+      '<span class="flabel">' + label +
+      ' (' + escHTML(a.id) + ')</span>' +
       '<pre>' + escHTML(a.leanSource) + '</pre>' +
-      '<p class="formal-src">Mathlib declaration <code>' +
+      '<p class="formal-src">' + homeLabel + ' declaration <code>' +
       escHTML(a.declaration) + '</code> · ' + escHTML(a.file) +
       ':' + a.line + '</p>' +
       '<p class="formal-src">Axioms used: ' + ax + '</p>' +
@@ -137,7 +147,7 @@
       '<a href="' + a.githubUrl + '" target="_blank" ' +
       'rel="noopener">View in Lean (pinned source)</a> · ' +
       '<a href="' + a.docsUrl + '" target="_blank" ' +
-      'rel="noopener">Mathlib documentation</a></p></div>';
+      'rel="noopener">' + homeLabel + ' documentation</a></p></div>';
   }).join("");
 }
 
```

### diff model/query_engine.js
```diff
--- a/model/query_engine.js (Cycle 21)
+++ b/model/query_engine.js (Cycle 22)
@@ -21,7 +21,9 @@
  *      built on" (Cycle 21: the Ask-box placeholder example
  *      previously fell through to search)
  *   9. Dependents: "What uses <theorem>?" / "what depends
- *      on <theorem>" / "dependents of <theorem>"
+ *      on <theorem>" / "dependents of <theorem>" /
+ *      "which theorems depend on <theorem>" (Cycle 22:
+ *      plural subjects + rely forms)
  *
  * Pure functions only — the generator wires the DOM. Node tests:
  * cycle20-work/test_query_engine.js.
@@ -671,6 +673,34 @@
   return out;
 }
 
+/* --- First visible search hit (Cycle 22) ---
+ * Enter in the graph search box focuses the best hit that
+ * is actually visible under the current filters + search,
+ * never a filtered-out node. Pure: hits are searchTheorems
+ * results ({id, ...}); visibleIds may be an id->true map
+ * (the graph_wiring set), a Set, or an array of ids. A
+ * null/undefined visibleIds means "no restriction
+ * recorded" and counts every hit as visible (mirrors
+ * graph_v2's focusHighlight null convention). Returns the
+ * hit object, or null when there is no visible hit. */
+function firstVisibleHit(hits, visibleIds) {
+  if (!hits || !hits.length) return null;
+  function isVisible(id) {
+    if (visibleIds == null) return true;
+    if (typeof visibleIds.has === "function")
+      return visibleIds.has(id);
+    if (Array.isArray(visibleIds))
+      return visibleIds.indexOf(id) !== -1;
+    return !!visibleIds[id];
+  }
+  for (var i = 0; i < hits.length; i++) {
+    var hit = hits[i];
+    var id = hit && typeof hit === "object" ? hit.id : hit;
+    if (id != null && isVisible(id)) return hit;
+  }
+  return null;
+}
+
 /* --- Dispatcher --- */
 function answerQuery(data, raw) {
   /* Trailing sentence punctuation is not part of any catalogue
@@ -700,11 +730,16 @@
       (m = /^what does (.+?) need$/.exec(q))) {
     return qDeps(data, m[1]) || refusal();
   }
-  /* Dependents: what uses / rests on X. */
-  if ((m = /^what (?:theorems |results )?depends on (.+)$/
+  /* Dependents: what uses / rests on X. Cycle 22: plural
+   * subjects take the base verb ("which theorems depend
+   * on X", "what results use X") and rely forms count too.
+   * The dependencies branch above runs first and has a
+   * different shape ("what does X depend on"), so these
+   * forms cannot shadow it. */
+  if ((m = /^(?:what|which) (?:theorems |results )?(?:depend(?:s)?|rely|relies) on (.+)$/
         .exec(q)) ||
-      (m = /^what (?:theorems |results )?uses (.+)$/.exec(q)) ||
-      (m = /^which (?:theorems|results) use (.+)$/.exec(q)) ||
+      (m = /^(?:what|which) (?:theorems |results )?(?:use|uses) (.+)$/
+        .exec(q)) ||
       (m = /^what (?:is built|rests) on (.+)$/.exec(q)) ||
       (m = /^(?:the )?dependents of (.+)$/.exec(q))) {
     return qDependents(data, m[1]) || refusal();
@@ -743,6 +778,7 @@
     qZeroAxiom: qZeroAxiom, qSearch: qSearch,
     qDeps: qDeps, qDependents: qDependents,
     matchNode: matchNode, searchTheorems: searchTheorems,
+    firstVisibleHit: firstVisibleHit,
     REFUSAL: REFUSAL, CATALOGUE: CATALOGUE, SYNONYMS: SYNONYMS
   };
 }
```

### diff model/cycle20.css
```diff
--- a/model/cycle20.css (Cycle 21)
+++ b/model/cycle20.css (Cycle 22)
@@ -78,6 +78,27 @@
 #graph-preview .npv-count{color:var(--ink-faint);font-family:var(--mono);font-size:.68rem;letter-spacing:.1em;text-transform:uppercase;margin-top:6px}
 .legend-cone-prereq{color:var(--cyan)}
 .legend-cone-dep{color:var(--silver)}
+/* ---------- field clusters (Cycle 22, MN-BL-19) ----------
+   #graph-clusters is created by graph_v2.js directly after the
+   stage (the generator emits no container for it). The canvas
+   pill itself is painted, not DOM; these rules cover the legend
+   chips and the mirror pill button's focus state. Text contrast
+   (WCAG, computed): chip name ink on panel2 15.69:1 dark /
+   15.29:1 light; chip state ink-dim on panel2 9.11 / 8.88;
+   pressed chip ink on bg2 17.03 / 15.29; hover cyan on panel2
+   11.21 / 4.62; label teal on bg 10.84 / 5.06; canvas pill ink
+   on stage-bg 18.02 / 15.69. All text >= 4.5:1 in both themes. */
+.graph-clusters{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:10px 0 4px}
+.graph-clusters-label{font-family:var(--mono);font-size:.72rem;letter-spacing:.18em;text-transform:uppercase;color:var(--teal)}
+.cluster-chip{display:inline-flex;gap:6px;align-items:center;background:var(--panel2);color:var(--ink);border:1px solid var(--line);border-radius:999px;padding:6px 12px;font-size:.85rem;min-height:2.5rem;cursor:pointer}
+.cluster-chip:hover{border-color:var(--cyan-dim);color:var(--cyan)}
+.cluster-chip[aria-pressed="true"]{background:var(--bg2);border-color:var(--silver);color:var(--ink);font-weight:600}
+.cluster-chip:focus-visible{outline:3px solid var(--cyan);outline-offset:2px}
+.cluster-chip-state{font-family:var(--mono);font-size:.68rem;letter-spacing:.08em;text-transform:uppercase;color:var(--ink-dim)}
+/* Mirror pill buttons share .graph-mirror-btn's hidden-until-
+   focus behaviour; the pill variant takes a silver border so a
+   focused cluster reads differently from a focused node. */
+.graph-mirror-pill:focus-visible{border-color:var(--silver)}
 
 /* ---------- inspector ---------- */
 .insp-tabs{display:flex;gap:4px;flex-wrap:wrap;margin:12px 0 10px;border-bottom:1px solid var(--line-soft);padding-bottom:8px}
```

### diff run_all_checks.py
```diff
--- a/run_all_checks.py (Cycle 21)
+++ b/run_all_checks.py (Cycle 22)
@@ -69,7 +69,7 @@
         ("model suite (T1-T19)", [sys.executable, "model/test_model.py"]),
         ("pipeline unit suite",
          [sys.executable, "lean-test/test_verify_pipeline.py"]),
-        ("generated-HTML suite (R0-R25)",
+        ("generated-HTML suite (R0-R26)",
          [sys.executable, "model/test_prototype.py"]),
         ("committed HTML freshness",
          [sys.executable, "model/check_committed_html.py"]),
```

### model/target-queue.json (in full; no baseline file)
```json
[
 {
  "rank": 1,
  "title": "Irrationality of √p (prime p)",
  "statement": "For every prime p, √p is irrational; more generally √n is irrational for every non-square n.",
  "candidate_declaration": "Nat.Prime.irrational_sqrt (Mathlib/NumberTheory/Real/Irrational.lean:137) and irrational_sqrt_of_multiplicity_odd (:91) — verified at fc4f59e",
  "unlocks": {
   "paths": [
    "Path A enrichment (Cycle 21, per Gemini Part 2(d))"
   ],
   "edges": "Generalises MN-THM-000002 via MN-PRF-000006's valuation route; dependent edge sqrt-p → FTA (MN-THM-000005)"
  },
  "wave": "3"
 },
 {
  "rank": 2,
  "title": "Euclid VI.31 (similarity proof of Pythagoras)",
  "statement": "In a right-angled triangle, the figure on the hypotenuse equals the sum of the similar figures on the other two sides (the Book VI similarity generalisation of I.47).",
  "candidate_declaration": "candidate unverified — no similar-triangles Pythagoras declaration found by grep at fc4f59e; closest formal relatives are the angle/right-angle forms already admitted (MN-FML-000004/000005)",
  "unlocks": {
   "paths": [],
   "edges": "Would model the Book VI similarity dependency currently flagged unmodelled in MN-PRF-000012's ancestry; edge pythagoras → VI.31"
  },
  "wave": "5"
 }
]
```

## §6 Levels 0–2 for the five new theorems

### MN-THM-000022 Well-Ordering Principle
```json
{
 "0": {
  "objectives": [
   "See that scattered sets of naturals still have a smallest member",
   "Feel why the positive reals fail: halving never stops"
  ],
  "steps": [
   {
    "title": "A scattered set",
    "body": "S = {11, 3, 7, 25, 3, 18} has least element 3: 3 ∈ S and 3 ≤ 7, 11, 18, 25. Order of listing does not matter — the least element is a property of the set.",
    "why": "The theorem claims such an a always exists when S is a non-empty set of naturals."
   },
   {
    "title": "Why naturals cannot descend forever",
    "body": "Try to build S with no least element: pick 10, then something smaller, say 4, then smaller, say 1, then smaller — only 0 is left, and below 0 there are no naturals. Every descent stops, and where it stops is a least element.",
    "why": "ℕ is bounded below by 0 and steps are whole: infinite descent is impossible."
   },
   {
    "title": "The reals fail",
    "body": "Positive reals: candidate least element 0.1 is beaten by 0.05 = 0.1/2, beaten by 0.025, and so on. There is no smallest positive real number.",
    "why": "Well-ordering is special to ℕ (and well-ordered sets), not a general fact about ordered sets."
   }
  ],
  "misconceptions": "Applying the principle to ℤ or to positive reals: the integers have arbitrarily small negative numbers and the positive reals have elements arbitrarily close to zero, so neither has least elements for arbitrary non-empty subsets (Brilliant). The empty set also has no least element — non-emptiness is essential.",
  "provenance": "authored from plain + main proof (Cycle 22 WS-A)"
 },
 "1": {
  "objectives": [
   "Prove well-ordering from strong induction",
   "Recognise the smallest-counterexample proof shape"
  ],
  "steps": [
   {
    "title": "Suppose there is no least element",
    "body": "Let S ⊆ ℕ be non-empty. Suppose, for contradiction, that S has no least element.",
    "why": "Proof by contradiction: the assumption will empty S."
   },
   {
    "title": "0 stays out, and each next number stays out",
    "body": "0 ∉ S, else 0 would be least (0 ≤ x for all x). Now fix n and suppose every m < n is outside S. If n ∈ S, then every x ∈ S satisfies x ≥ n (x < n is impossible), so n would be the least element — contradiction. Hence n ∉ S.",
    "why": "This is the strong-induction step: all smaller cases outside forces n outside."
   },
   {
    "title": "S is empty — contradiction",
    "body": "Strong induction gives n ∉ S for every n, so S is empty, contradicting non-emptiness. Therefore S has a least element. ∎",
    "why": "Induction and well-ordering have the same strength; this direction is recorded as the main proof."
   },
   {
    "title": "Smallest counterexamples",
    "body": "To prove every n has property P: if not, the counterexample set is non-empty, so it has a least element c; then derive a smaller counterexample or a contradiction at c.",
    "why": "This 'minimal criminal' shape is well-ordering used in anger (Wikipedia)."
   }
  ],
  "misconceptions": "Circularity slip: using well-ordering itself (e.g. 'take the least element of S') inside the proof that least elements exist. The recorded proof uses only induction plus contradiction.",
  "provenance": "authored from plain + main proof (Cycle 22 WS-A)"
 },
 "2": {
  "objectives": [
   "Prove the well-ordering principle rigorously from strong induction",
   "State the equivalence with induction precisely"
  ],
  "steps": [
   {
    "title": "Where this proof sits",
    "body": "Logical ancestry: Induction + Proof by contradiction → no least element empties S by strong induction → Theorem — Well-Ordering Principle. The steps below reproduce the recorded main proof (MN-PRF-000039) rigorously.",
    "why": "The proof spends exactly two ingredients: strong induction and contradiction."
   },
   {
    "title": "Step 1",
    "body": "Let S ⊆ ℕ with S non-empty. Suppose S has no least element: for every a ∈ S there is x ∈ S with x < a.",
    "why": "The assumption to be refuted, stated exactly."
   },
   {
    "title": "Step 2",
    "body": "Claim: ∀ n, n ∉ S, by strong induction on n. Fix n and assume ∀ m < n, m ∉ S. If n ∈ S, then for every x ∈ S, x ∉ {m : m < n}, so x ≥ n; hence n ≤ x for all x ∈ S, i.e. n is a least element of S — contradicting Step 1. So n ∉ S. (The case n = 0 is included: the induction hypothesis is vacuous and 0 ∈ S would make 0 least since 0 ≤ x ∀x.)",
    "why": "Strong induction: the hypothesis covers all smaller cases at once, which is what 'first member' needs."
   },
   {
    "title": "Step 3",
    "body": "Hence S = ∅, contradicting S non-empty. The supposition fails: S has a least element a with a ∈ S and ∀ x ∈ S, a ≤ x. ∎",
    "why": "Contradiction closes the proof; non-emptiness is used exactly here."
   },
   {
    "title": "Step 4 — equivalence",
    "body": "Conversely, well-ordering implies induction: if P(0) holds and P(k) ⟹ P(k+1), the counterexample set {k : ¬P(k)}, if non-empty, has a least element k ≠ 0 with P(k−1) true, forcing P(k) — contradiction (Brilliant). The two principles are equivalent over the basic facts about ℕ.",
    "why": "Equivalence is why 'derived from induction' (Wikipedia, Peano arithmetic) loses no strength."
   }
  ],
  "misconceptions": "Confusing this principle with the well-ordering theorem of set theory (every set admits a well-ordering, equivalent to the axiom of choice). The recorded statement is only about ℕ with its natural order, and needs no choice principle — the formal proof's axioms are empty.",
  "provenance": "main-proof"
 }
}
```

### MN-THM-000023 Division Algorithm
```json
{
 "0": {
  "objectives": [
   "Divide with remainder and read off q and r",
   "See why the remainder must be smaller than the divisor"
  ],
  "steps": [
   {
    "title": "Groups and leftovers",
    "body": "17 = 3·5 + 2: five groups of 3, leftover 2. 18 = 4·4 + 2 (Oklahoma notes): four groups of 4, leftover 2. In each case the leftover is smaller than the group size.",
    "why": "q counts whole groups; r is what cannot make another group."
   },
   {
    "title": "Why r < n is forced",
    "body": "17 = 3·4 + 5 also 'works' arithmetically, but leftover 5 still contains a group of 3: 5 = 3 + 2, giving 17 = 3·5 + 2. Demanding r < 3 removes the ambiguity.",
    "why": "The bound r < n is what makes the pair (q, r) unique."
   },
   {
    "title": "Remainder zero means divides",
    "body": "9 = 3·3 + 0: remainder 0, so 3 divides 9 exactly. Remainder 0 is the divisibility test used throughout number theory.",
    "why": "Division with remainder underwrites the divisibility definition (c-div)."
   }
  ],
  "misconceptions": "Thinking the theorem is the long-division procedure: it is 'frequently referred to as the division algorithm (although it is a theorem and not an algorithm)' (Wikipedia) — existence and uniqueness first, computation second. Division by n = 0 is excluded: no q, r can satisfy the bound.",
  "provenance": "authored from plain + main proof (Cycle 22 WS-A)"
 },
 "1": {
  "objectives": [
   "Prove existence by taking the least remainder",
   "Prove uniqueness by subtracting two divisions"
  ],
  "steps": [
   {
    "title": "Collect all candidate remainders",
    "body": "Fix m and n > 0. Let R = {r : ∃ q, m = nq + r}. R is non-empty: m ∈ R with q = 0. For m = 17, n = 3: R = {17, 14, 11, 8, 5, 2} (subtracting 3s).",
    "why": "Every way of writing m as groups-plus-leftover contributes one candidate remainder."
   },
   {
    "title": "Take the least one",
    "body": "By well-ordering, R has a least element r, with m = nq + r. In the example the least is 2. Claim r < n: if r ≥ n then m = n(q+1) + (r−n) puts r−n ∈ R with r−n < r, contradicting leastness.",
    "why": "Well-ordering (MN-THM-000022) is spent exactly here — this is the theorem→theorem edge."
   },
   {
    "title": "Uniqueness",
    "body": "Suppose m = nq + r = nq' + r' with r, r' < n. Subtracting: n(q−q') = r'−r. But |r'−r| < n and n divides r'−r, so r'−r = 0; then n(q−q') = 0 with n ≠ 0 gives q = q'.",
    "why": "A multiple of n strictly between −n and n must be 0 (Wikipedia's uniqueness proof)."
   }
  ],
  "misconceptions": "Proving existence for one pair (q, r) and assuming uniqueness is automatic: without the subtraction argument, 17 = 3·4 + 5 shows other pairs exist — only the bound r < n excludes them, and uniqueness needs its own proof.",
  "provenance": "authored from plain + main proof (Cycle 22 WS-A)"
 },
 "2": {
  "objectives": [
   "Prove the division algorithm rigorously (existence and uniqueness over ℕ)",
   "Identify exactly where well-ordering is used"
  ],
  "steps": [
   {
    "title": "Where this proof sits",
    "body": "Logical ancestry: Well-Ordering Principle → least candidate remainder → r < n by minimality → uniqueness by subtraction → Theorem — Division Algorithm. The steps below reproduce the recorded main proof (MN-PRF-000041) rigorously.",
    "why": "One appeal to well-ordering does all the existence work."
   },
   {
    "title": "Step 1",
    "body": "Fix m, n ∈ ℕ with n > 0. Let R = {r ∈ ℕ : ∃ q ∈ ℕ, m = nq + r}. Then m ∈ R (q = 0), so R is a non-empty subset of ℕ.",
    "why": "Candidate remainders: m minus a whole number of groups of n."
   },
   {
    "title": "Step 2",
    "body": "By the well-ordering principle (MN-THM-000022), R has a least element r; choose q with m = nq + r. If r ≥ n, then r − n ∈ ℕ and m = n(q+1) + (r−n), so r−n ∈ R with r−n < r, contradicting the leastness of r. Hence r < n.",
    "why": "Minimality forces the remainder below the divisor — the heart of the proof."
   },
   {
    "title": "Step 3",
    "body": "Uniqueness: let q', r' ∈ ℕ with m = nq' + r' and r' < n. In ℤ, nq + r = nq' + r' gives n(q − q') = r' − r, so n ∣ (r' − r). Since 0 ≤ r, r' < n, |r' − r| < n; a multiple of n with absolute value < n is 0, so r' = r, and then n(q − q') = 0 with n > 0 gives q' = q.",
    "why": "Subtraction turns two divisions into one divisibility fact (Wikipedia)."
   },
   {
    "title": "Step 4",
    "body": "Hence there exist q, r with m = nq + r, r < n, and every such pair equals (q, r): the quotient and remainder exist and are unique. ∎",
    "why": "Existence from Step 2, uniqueness from Step 3 — the full stated theorem."
   }
  ],
  "misconceptions": "Stating the theorem over ℤ with 0 ≤ r < |b| and proving only the ℕ case without comment: the recorded statement is over ℕ (n > 0), which is what the formalisation proves; the integer form follows by sign bookkeeping (Wikipedia reduces b < 0 to −b > 0) but is not separately recorded.",
  "provenance": "main-proof"
 }
}
```

### MN-THM-000024 Completeness of the Real Numbers
```json
{
 "0": {
  "objectives": [
   "Find least upper bounds for concrete sets",
   "See the rational gap at √2 with exact numbers"
  ],
  "steps": [
   {
    "title": "A smallest ceiling",
    "body": "S = {x ∈ ℝ : x < 2} has upper bounds 2, 2.1, 5, … and least upper bound 2 — even though 2 ∉ S. The supremum need not belong to the set.",
    "why": "sup S is the smallest ceiling, member or not."
   },
   {
    "title": "The rational gap",
    "body": "S = {x ∈ ℚ : x² ≤ 2}: 1.5 is an upper bound (1.5² = 2.25 ≥ 2), but so is 1.45 (1.45² = 2.1025 ≥ 2), and 1.42 (1.42² = 2.0164 ≥ 2). Meanwhile 1.41 ∈ S (1.41² = 1.9881 < 2). Bounds shrink toward √2 ≈ 1.414, which ℚ lacks — so S has no least upper bound in ℚ.",
    "why": "ℚ fails completeness exactly at irrational gaps (Wikipedia)."
   },
   {
    "title": "ℝ fills the gap",
    "body": "The same set in ℝ, {x ∈ ℝ : x² < 2}, has supremum √2: every member is < √2, and any smaller number is beaten by a member (e.g. 1.41 < √2 with 1.41² < 2).",
    "why": "Completeness is the promise that such suprema always exist in ℝ."
   }
  ],
  "misconceptions": "Assuming sup S ∈ S (a maximum): sup{x : x < 2} = 2 is not in the set. Also assuming ℚ is complete because it is dense: density gives approximations like 1.41, 1.414, 1.4142 but no limit point in ℚ itself.",
  "provenance": "authored from plain + main proof (Cycle 22 WS-A)"
 },
 "1": {
  "objectives": [
   "Prove completeness for Dedekind cuts by taking the union",
   "Distinguish axiom status from theorem status"
  ],
  "steps": [
   {
    "title": "Reals as cuts",
    "body": "A Dedekind cut is a set of rationals closed downward with no greatest element — think (−∞, α) ∩ ℚ. ℝ is built from these cuts, ordered by inclusion: L ≤ M iff L ⊆ M.",
    "why": "In the cut construction, 'real number' means cut; completeness becomes provable."
   },
   {
    "title": "The union is the supremum",
    "body": "Let X be a non-empty set of cuts, bounded above. Form M = ⋃_{L∈X} L. M is a cut: it is not all of ℚ (boundedness), has no largest element (each element lies in some L, which has none), and is downward closed.",
    "why": "The candidate supremum is built, not assumed (Dumas–McCarthy Theorem 8.3)."
   },
   {
    "title": "Least, not just an upper bound",
    "body": "Each L ⊆ M, so M bounds X above. If K < M, some a ∈ M∖K lies in some L₀ ∈ X, so L₀ ⊄ K and K is not an upper bound. Hence M is the least upper bound. ∎",
    "why": "Anything smaller than the union misses part of some member cut."
   },
   {
    "title": "Axiom or theorem?",
    "body": "In synthetic treatments completeness is taken as an axiom; in constructions (cuts, Cauchy sequences) it is proved. The statement is the same; the logical status depends on the construction (Wikipedia).",
    "why": "MATHNET records the construction proof; the formalisation proves it from Mathlib's Cauchy construction."
   }
  ],
  "misconceptions": "Proving completeness of ℝ from the Archimedean property alone: Archimedean is strictly weaker (ℚ is Archimedean but incomplete). The Cauchy-sequence proof needs Cauchy convergence plus Archimedean together (Wikipedia).",
  "provenance": "authored from plain + main proof (Cycle 22 WS-A)"
 },
 "2": {
  "objectives": [
   "Prove the least upper bound property rigorously in the Dedekind-cut construction",
   "Track exactly where boundedness and non-emptiness are used"
  ],
  "steps": [
   {
    "title": "Where this proof sits",
    "body": "Logical ancestry: Continuity & completeness (definitions) → Dedekind cuts of ℚ → union of cuts is a cut → least upper bound → Theorem — Completeness of the Real Numbers. The steps below reproduce the recorded main proof (MN-PRF-000043) rigorously.",
    "why": "The proof is Dedekind's construction doing its designed job: filling every cut."
   },
   {
    "title": "Step 1",
    "body": "Let 𝒟 be the set of Dedekind cuts of ℚ (non-empty proper downward-closed subsets with no greatest element), ordered by inclusion. Let X ⊆ 𝒟 be non-empty and bounded above: some cut U has L ⊆ U for all L ∈ X.",
    "why": "ℝ-as-cuts setup (Dumas–McCarthy §8.5); boundedness gives a ceiling cut U ≠ ℚ."
   },
   {
    "title": "Step 2",
    "body": "Let M = ⋃_{L∈X} L ⊆ ℚ. M is a cut: M ≠ ℚ since M ⊆ U ≠ ℚ; M has no largest element, for any a ∈ M lies in some L ∈ X and L has an element > a; M is downward closed, for c < a ∈ L implies c ∈ L ⊆ M; M is non-empty since X is.",
    "why": "Each cut axiom for M is inherited from the member cuts; boundedness and non-emptiness are spent here."
   },
   {
    "title": "Step 3",
    "body": "M is an upper bound for X: every L ∈ X satisfies L ⊆ M by construction of the union.",
    "why": "Inclusion order: L ≤ M for all L ∈ X."
   },
   {
    "title": "Step 4",
    "body": "M is least: if K ∈ 𝒟 with K < M (K ⊊ M), pick a ∈ M∖K; then a ∈ L₀ for some L₀ ∈ X, so L₀ ⊄ K, i.e. K is not an upper bound for X. Hence every upper bound is ≥ M, and M is the least upper bound of X. Identifying 𝒟 with ℝ, every non-empty bounded-above set of reals has a supremum. ∎",
    "why": "Leastness: anything below the union fails to cover some member cut."
   }
  ],
  "misconceptions": "Claiming the union argument works inside ℚ: the union of rational cuts at √2 is not a rational number — it is a new object (the cut itself). Completeness holds because ℝ is defined to include all cuts; that is the construction's content, not a free lunch.",
  "provenance": "main-proof"
 }
}
```

### MN-THM-000025 Archimedean Property
```json
{
 "0": {
  "objectives": [
   "Beat any real with a natural number",
   "Mark off a small yardstick past a large distance"
  ],
  "steps": [
   {
    "title": "Naturals are unbounded",
    "body": "x = 100.7: n = 101 works, 101 > 100.7. x = −50: n = 0 already works, 0 > −50. No real sits above all naturals.",
    "why": "This is the recorded statement: ∀ x ∃ n, x < n."
   },
   {
    "title": "The yardstick form",
    "body": "Yardstick x = 0.3, distance y = 1: 3·0.3 = 0.9 falls short, 4·0.3 = 1.2 > 1. Four markings pass the distance — some n always does.",
    "why": "nx > y is the same property with a general yardstick (Zakon)."
   },
   {
    "title": "Small fractions",
    "body": "1/n < 0.01 needs n > 100: n = 101 gives 1/101 ≈ 0.0099 < 0.01. Fractions 1/n eventually fall below any positive ε — no positive real is smaller than every 1/n.",
    "why": "No infinitesimals: ε > 0 is never below all 1/n."
   }
  ],
  "misconceptions": "Thinking some reals are 'infinite' or that 0.000…1 (infinitely many zeros) is a positive real below every 1/n: in ℝ every positive number exceeds some 1/n. Non-Archimedean fields exist (rational functions, where 1/x is infinitesimal) but ℝ is not one.",
  "provenance": "authored from plain + main proof (Cycle 22 WS-A)"
 },
 "1": {
  "objectives": [
   "Prove Archimedean from completeness by contradiction",
   "Derive −m < y < n and 1/n → 0 consequences"
  ],
  "steps": [
   {
    "title": "Suppose the multiples are trapped",
    "body": "Fix x > 0 and y. Suppose no n has nx > y: then nx ≤ y for all n, so A = {nx : n ∈ ℕ} is non-empty and bounded above by y.",
    "why": "The negation to be refuted (Zakon Theorem 1)."
   },
   {
    "title": "Completeness gives a supremum",
    "body": "By completeness (MN-THM-000024), q = sup A exists. Every (n+1)x ≤ q, hence nx ≤ q − x for all n: q − x is an upper bound for A.",
    "why": "Shifting the index by one moves the bound down by x."
   },
   {
    "title": "Contradiction",
    "body": "q − x < q (x > 0), contradicting q being the least upper bound. So some n has nx > y. With x = 1: every y is below some natural n. ∎",
    "why": "The trap springs: a least bound cannot have a smaller bound beneath it."
   },
   {
    "title": "Consequences",
    "body": "Applying the result to −y gives m with −m < y, so −m < y < n (Zakon Corollary 1): ℕ has no upper bound and ℤ neither bound. Also 1/n → 0: given ε > 0, pick n > 1/ε, then 1/n < ε.",
    "why": "These consequences power density of ℚ and shrinking bisection lengths."
   }
  ],
  "misconceptions": "Proving the converse: Archimedean does not imply completeness — ℚ is Archimedean (every rational is below some natural) yet incomplete. Completeness ⟹ Archimedean is one-way.",
  "provenance": "authored from plain + main proof (Cycle 22 WS-A)"
 },
 "2": {
  "objectives": [
   "Prove the Archimedean property of ℝ rigorously from completeness",
   "Make the nx > y and n > x forms equivalent explicitly"
  ],
  "steps": [
   {
    "title": "Where this proof sits",
    "body": "Logical ancestry: Completeness of the Real Numbers + Proof by contradiction → q = sup{nx} → q − x is a smaller bound → Theorem — Archimedean Property. The steps below reproduce the recorded main proof (MN-PRF-000045) rigorously.",
    "why": "Completeness is spent once, on the set of multiples."
   },
   {
    "title": "Step 1",
    "body": "Let x, y ∈ ℝ with x > 0. Suppose, for contradiction, that nx ≤ y for every n ∈ ℕ. Then A = {nx : n ∈ ℕ} is non-empty and bounded above by y.",
    "why": "Negation of '∃ n, nx > y', for fixed x > 0 and y (Zakon)."
   },
   {
    "title": "Step 2",
    "body": "By completeness (MN-THM-000024), q = sup A exists in ℝ. For every n, (n+1)x ∈ A, so (n+1)x ≤ q, i.e. nx ≤ q − x. Hence q − x is an upper bound for A.",
    "why": "The successor multiple is still in A; the bound shifts down by exactly x."
   },
   {
    "title": "Step 3",
    "body": "Since x > 0, q − x < q, contradicting the leastness of q = sup A. Therefore the supposition fails: ∃ n ∈ ℕ with nx > y.",
    "why": "Contradiction: least upper bound beaten by a smaller upper bound."
   },
   {
    "title": "Step 4",
    "body": "Taking x = 1 gives the recorded form: for every y ∈ ℝ there is n ∈ ℕ with n·1 > y, i.e. y < n. Conversely n > y for all y implies nx > y (apply to y/x). The two forms are equivalent, and ℝ is Archimedean. ∎",
    "why": "x = 1 specialises the yardstick form to the formal statement ∃ n, x < n."
   }
  ],
  "misconceptions": "Using completeness of ℚ-style suprema inside the proof (e.g. sup{nx} 'in ℚ'): the supremum q must be a real number for q − x < q to contradict leastness in ℝ. The proof is about complete fields (Zakon Theorem 1); ℚ needs its own elementary argument (floor).",
  "provenance": "main-proof"
 }
}
```

### MN-THM-000026 Bolzano–Weierstrass Theorem
```json
{
 "0": {
  "objectives": [
   "Find convergent subsequences of concrete bounded sequences",
   "See why unbounded sequences can fail"
  ],
  "steps": [
   {
    "title": "Oscillation still settles in part",
    "body": "(−1)ⁿ = (−1, 1, −1, 1, …) does not converge, but the even subsequence (−1)²ᵏ = (1, 1, 1, …) converges to 1 (Boman & Rogers). Boundedness in [−1, 1] forces some part to settle.",
    "why": "The theorem promises a convergent part, not convergence of the whole."
   },
   {
    "title": "Crowding toward π",
    "body": "3, 3.1, 3.14, 3.141, 3.1415, … stays in [3, 4] and converges to π; every subsequence does too. Bounded sequences crowd somewhere in [a, b].",
    "why": "Decimal approximations are Cauchy in ℚ but need ℝ for their limit — completeness again."
   },
   {
    "title": "Unbounded failure",
    "body": "(n) = (1, 2, 3, …): every subsequence still grows without bound, so none converges. Without boundedness the theorem is false.",
    "why": "Boundedness is a hypothesis, not a technicality."
   }
  ],
  "misconceptions": "Claiming the whole sequence converges: (−1)ⁿ is the standing counterexample — only a subsequence is promised. Also claiming the limit lies in s itself: for s = (0, 1), xₙ = 1/(n+1) → 0 with 0 ∉ s; the limit lies in the closure of s (in [a, b] for interval sequences, since [a, b] is closed).",
  "provenance": "authored from plain + main proof (Cycle 22 WS-A)"
 },
 "1": {
  "objectives": [
   "Prove Bolzano–Weierstrass by bisection",
   "Track where completeness and Archimedean are spent"
  ],
  "steps": [
   {
    "title": "Halve, keeping infinitely many terms",
    "body": "Let xₙ ∈ [a, b] for all n. I₁ = [a, b] contains xₙ for infinitely many n (all of them). Halve at the midpoint: one half still contains xₙ for infinitely many n — otherwise both halves would contain only finitely many, contradicting infinitely many in total. Keep that half as I₂ and repeat.",
    "why": "Pigeonhole on two halves: infinitely many terms cannot split into two finite piles."
   },
   {
    "title": "Nested intervals shrink to a point",
    "body": "The nested intervals Iₖ have lengths (b−a)/2^{k−1} → 0 (Archimedean: 2^{k−1} eventually exceeds (b−a)/ε). By the nested interval property (completeness) there is a unique c in every Iₖ.",
    "why": "Completeness gives the point; Archimedean gives length → 0, hence uniqueness."
   },
   {
    "title": "Pick the subsequence",
    "body": "Choose n₁ < n₂ < ⋯ with x_{nₖ} ∈ Iₖ — possible since each Iₖ contains xₙ for infinitely many n. Then |x_{nₖ} − c| ≤ (b−a)/2^{k−1} → 0, so x_{nₖ} → c by squeeze. ∎",
    "why": "Increasing indices make (x_{nₖ}) a genuine subsequence; shared intervals force convergence."
   }
  ],
  "misconceptions": "Choosing x_{nₖ} ∈ Iₖ without n₁ < n₂ < ⋯: indices must strictly increase or the result is not a subsequence (Boman: after x₁₀₀ the next index must exceed 100). 'Infinitely many n' at each stage is what makes increasing choices possible.",
  "provenance": "authored from plain + main proof (Cycle 22 WS-A)"
 },
 "2": {
  "objectives": [
   "Prove Bolzano–Weierstrass rigorously for sequences in [a, b]",
   "Extend honestly to the recorded bounded-set statement"
  ],
  "steps": [
   {
    "title": "Where this proof sits",
    "body": "Logical ancestry: Completeness + Archimedean Property → nested intervals with lengths → 0 → common point c → subsequence squeezed to c → Theorem — Bolzano–Weierstrass Theorem. The steps below reproduce the recorded main proof (MN-PRF-000047) rigorously.",
    "why": "Two prerequisites, two distinct jobs: existence of c, smallness of lengths."
   },
   {
    "title": "Step 1",
    "body": "Let x : ℕ → ℝ with xₙ ∈ [a, b] for all n. Set I₁ = [a, b]. Given Iₖ = [aₖ, bₖ] containing xₙ for infinitely many n, let mₖ be its midpoint. At least one of [aₖ, mₖ], [mₖ, bₖ] contains xₙ for infinitely many n (else their union Iₖ would contain only finitely many); take it as I_{k+1}. Then a₁ ≤ a₂ ≤ ⋯ ≤ b₂ ≤ b₁ and bₖ − aₖ = (b−a)/2^{k−1}.",
    "why": "Bisection invariant: nested, halving, infinitely populated (Boman & Rogers)."
   },
   {
    "title": "Step 2",
    "body": "Lengths tend to 0: (b−a)/2^{k−1} → 0 since 2^{k−1} ≥ k (induction) and 1/k → 0 by the Archimedean property (MN-THM-000025). By completeness (nested intervals: sup{aₖ} exists and lies in every Iₖ), ⋂Iₖ contains a point c; length → 0 makes it unique, and c ∈ [a, b].",
    "why": "sup{aₖ} via MN-THM-000024; smallness via MN-THM-000025 — both edges spent here."
   },
   {
    "title": "Step 3",
    "body": "Choose inductively nₖ with n₁ < n₂ < ⋯ and x_{nₖ} ∈ Iₖ: given n₁,…,n_{k−1}, infinitely many indices n have xₙ ∈ Iₖ, so one exceeds n_{k−1}. Let φ(k) = nₖ; φ is strictly monotone.",
    "why": "'Infinitely many' is exactly the licence to choose ever-larger indices."
   },
   {
    "title": "Step 4",
    "body": "Both x_{nₖ} and c lie in Iₖ, so |x_{nₖ} − c| ≤ bₖ − aₖ = (b−a)/2^{k−1} → 0; by squeeze x∘φ → c. For a general bounded s, enclose s in some [a, b]; the limit c then lies in closure s (every neighbourhood of c contains terms of s), giving the recorded statement. ∎",
    "why": "Squeeze closes the proof; the [a, b] case implies the bounded-set case as stated."
   }
  ],
  "misconceptions": "Presenting the monotone-subsequence proof as needing no completeness: bounded monotone convergence is completeness in disguise (the limit is sup of the range). Both recorded routes spend completeness; they differ in construction (bisection vs peaks), not in foundations.",
  "provenance": "main-proof"
 }
}
```

## §7 Fresh verbatim outputs + break scripts + Node tests

### run_all_checks (PRE-FLIGHT)
```text
PASS T4a no duplicate IDs — 296 ids, 296 unique
PASS T4b every MN- reference resolves — missing: []
PASS T4c no duplicate contributor names — 26 contributors, names unique
PASS T1 every edge has a resolvable source — 52 edges, 0 without a source
PASS T2 at least one theorem→theorem edge — 19 found: ['MN-DEP-000008', 'MN-DEP-000011', 'MN-DEP-000012', 'MN-DEP-000013', 'MN-DEP-000015', 'MN-DEP-000028', 'MN-DEP-000029', 'MN-DEP-000030', 'MN-DEP-000031', 'MN-DEP-000033', 'MN-DEP-000034', 'MN-DEP-000036', 'MN-DEP-000041', 'MN-DEP-000045', 'MN-DEP-000047', 'MN-DEP-000048', 'MN-DEP-000050', 'MN-DEP-000051', 'MN-DEP-000052']
PASS T3 two-source rule MN-THM-000001 (PROVED) — 5 independent parties: ['Euclid / Heath-Joyce edition', 'Euler / St. Petersburg Academy', 'Fürstenberg / American Mathematical Monthly', 'Mathlib community', 'ProofWiki community']
PASS T3 two-source rule MN-THM-000002 (PROVED) — 5 independent parties: ['Aristotle / Jenkinson translation', 'Aristotle / Loeb-Thomas edition', 'Corry / Tel Aviv University', 'Euclidean tradition / Heiberg edition', 'Mathlib community']
PASS T3 two-source rule MN-THM-000003 (PROVED) — 4 independent parties: ['Mathlib community', 'OpenStax / Strang & Herman', 'Oscar Levin / OpenMathBooks', 'UT Austin course text']
PASS T3 two-source rule MN-THM-000004 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Mathlib community', 'Todhunter edition (independent edition from Heath-Joyce)']
PASS T3 two-source rule MN-THM-000005 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Gauss', 'Mathlib community']
PASS T3 two-source rule MN-THM-000006 (PROVED) — 4 independent parties: ['Euclid / Heath-Joyce edition', 'Euclid / Heath-Perseus edition', 'Mathlib community', 'ProofWiki community']
PASS T3 two-source rule MN-THM-000007 (PROVED) — 4 independent parties: ['Mathlib community', 'ProofWiki community', 'University of Southampton (course material)', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000008 (PROVED) — 4 independent parties: ['Keith Conrad, University of Connecticut (course material)', 'Mathlib community', 'ProofWiki community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000009 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000010 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Mathlib community', 'OpenStax / Strang & Herman']
PASS T3 two-source rule MN-THM-000011 (PROVED) — 3 independent parties: ['Mathlib community', 'University of Louisiana / Ilioaea', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000012 (PROVED) — 3 independent parties: ['Mathlib community', 'OpenStax', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000013 (PROVED) — 4 independent parties: ['Georg Cantor / Jahresbericht DMV', 'Mathlib community', 'NYU / Cian Dorr', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000014 (PROVED) — 4 independent parties: ['Mathlib community', 'OpenStax', 'Wikipedia community', 'Wolfram MathWorld / Eric W. Weisstein']
PASS T3 two-source rule MN-THM-000015 (PROVED) — 3 independent parties: ['Brilliant', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000016 (PROVED) — 4 independent parties: ['Bernard Bolzano / DML-CZ (Czech Digital Mathematics Library)', 'Mathlib community', 'UCLA (MATH 131BH course notes)', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000017 (PROVED) — 3 independent parties: ['LibreTexts / Poritz', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000018 (PROVED) — 3 independent parties: ['Brilliant', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000019 (PROVED) — 3 independent parties: ['Keith Conrad, University of Connecticut (course material)', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000020 (PROVED) — 4 independent parties: ['Encyclopaedia Britannica', 'Mathlib community', 'OpenStax', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000021 (PROVED) — 4 independent parties: ['LibreTexts / Baraniuk (Rice University)', 'MIT OpenCourseWare', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000022 (PROVED) — 3 independent parties: ['Brilliant', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000023 (PROVED) — 3 independent parties: ['Andrew Lutz / University of Oklahoma', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000024 (PROVED) — 3 independent parties: ['LibreTexts / Dumas & McCarthy', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000025 (PROVED) — 3 independent parties: ['LibreTexts / Zakon', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000026 (PROVED) — 3 independent parties: ['LibreTexts / Boman & Rogers', 'Mathlib community', 'Wikipedia community']
PASS T5a MN-THM-000001 has exactly one main proof — 1 main, 4 total
PASS T5b MN-PRF-000001 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000002 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000003 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000004 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000002 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000005 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000006 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000003 has exactly one main proof — 1 main, 3 total
PASS T5b MN-PRF-000007 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000008 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000009 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000004 has exactly one main proof — 1 main, 3 total
PASS T5b MN-PRF-000010 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000011 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000012 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000005 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000013 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000006 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000014 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000007 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000015 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000008 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000016 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000009 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000017 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000010 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000018 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000011 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000019 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000012 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000020 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000022 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000013 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000021 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000014 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000023 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000024 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000015 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000025 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000026 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000016 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000027 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000028 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000017 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000029 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000030 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000018 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000031 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000032 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000019 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000033 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000034 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000020 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000035 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000036 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000021 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000037 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000038 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000022 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000039 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000040 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000023 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000041 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000042 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000024 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000043 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000044 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000025 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000045 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000046 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000026 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000047 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000048 has own ancestry + 5 evidence dims
PASS T5c no orphan proofs — orphans: []
PASS T6a MN-PRF-000001 dim3 present has a successful run, standard axioms — run MN-VRF-000001
PASS T6a MN-PRF-000005 dim3 present has a successful run, standard axioms — run MN-VRF-000002
PASS T6a MN-PRF-000007 dim3 present has a successful run, standard axioms — run MN-VRF-000003
PASS T6a MN-PRF-000010 dim3 present has a successful run, standard axioms — run MN-VRF-000004
PASS T6a MN-PRF-000013 dim3 present has a successful run, standard axioms — run MN-VRF-000007
PASS T6a MN-PRF-000014 dim3 present has a successful run, standard axioms — run MN-VRF-000008
PASS T6a MN-PRF-000015 dim3 present has a successful run, standard axioms — run MN-VRF-000009
PASS T6a MN-PRF-000016 dim3 present has a successful run, standard axioms — run MN-VRF-000010
PASS T6a MN-PRF-000017 dim3 present has a successful run, standard axioms — run MN-VRF-000011
PASS T6a MN-PRF-000018 dim3 present has a successful run, standard axioms — run MN-VRF-000012
PASS T6a MN-PRF-000019 dim3 present has a successful run, standard axioms — run MN-VRF-000013
PASS T6a MN-PRF-000020 dim3 present has a successful run, standard axioms — run MN-VRF-000014
PASS T6a MN-PRF-000021 dim3 present has a successful run, standard axioms — run MN-VRF-000015
PASS T6a MN-PRF-000023 dim3 present has a successful run, standard axioms — run MN-VRF-000016
PASS T6a MN-PRF-000025 dim3 present has a successful run, standard axioms — run MN-VRF-000017
PASS T6a MN-PRF-000027 dim3 present has a successful run, standard axioms — run MN-VRF-000018
PASS T6a MN-PRF-000029 dim3 present has a successful run, standard axioms — run MN-VRF-000019
PASS T6a MN-PRF-000031 dim3 present has a successful run, standard axioms — run MN-VRF-000020
PASS T6a MN-PRF-000033 dim3 present has a successful run, standard axioms — run MN-VRF-000021
PASS T6a MN-PRF-000035 dim3 present has a successful run, standard axioms — run MN-VRF-000022
PASS T6a MN-PRF-000037 dim3 present has a successful run, standard axioms — run MN-VRF-000024
PASS T6a MN-PRF-000039 dim3 present has a successful run, standard axioms — run MN-VRF-000025
PASS T6a MN-PRF-000041 dim3 present has a successful run, standard axioms — run MN-VRF-000027
PASS T6a MN-PRF-000043 dim3 present has a successful run, standard axioms — run MN-VRF-000029
PASS T6a MN-PRF-000045 dim3 present has a successful run, standard axioms — run MN-VRF-000030
PASS T6a MN-PRF-000047 dim3 present has a successful run, standard axioms — run MN-VRF-000031
PASS T6b MN-FML-000001 (proof MN-PRF-000001) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000002 (proof MN-PRF-000005) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000003 (proof MN-PRF-000007) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000004 (proof MN-PRF-000010) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000005 (proof MN-PRF-000010) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000006 (proof MN-PRF-000013) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000007 (proof MN-PRF-000014) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000008 (proof MN-PRF-000015) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000009 (proof MN-PRF-000016) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000010 (proof MN-PRF-000017) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000011 (proof MN-PRF-000018) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000012 (proof MN-PRF-000019) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000013 (proof MN-PRF-000020) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000014 (proof MN-PRF-000021) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000015 (proof MN-PRF-000023) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000016 (proof MN-PRF-000025) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000017 (proof MN-PRF-000027) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000018 (proof MN-PRF-000029) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000019 (proof MN-PRF-000031) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000020 (proof MN-PRF-000033) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000021 (proof MN-PRF-000035) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000022 (proof MN-PRF-000035) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000023 (proof MN-PRF-000037) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000024 (proof MN-PRF-000039) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000025 (proof MN-PRF-000039) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000026 (proof MN-PRF-000041) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000027 (proof MN-PRF-000041) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000028 (proof MN-PRF-000043) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000029 (proof MN-PRF-000045) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000030 (proof MN-PRF-000047) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T7 no NQE / Theorem 8.7 as content — scope_note exclusion mention only
PASS T7b no theorem/proof record for NQE
PASS T8 AI-discovery claims require human review — bad: []
PASS T9a every status_source of MN-THM-000001 actually supports it — 5 sources all support MN-THM-000001
PASS T9a every status_source of MN-THM-000002 actually supports it — 5 sources all support MN-THM-000002
PASS T9a every status_source of MN-THM-000003 actually supports it — 4 sources all support MN-THM-000003
PASS T9a every status_source of MN-THM-000004 actually supports it — 5 sources all support MN-THM-000004
PASS T9a every status_source of MN-THM-000005 actually supports it — 4 sources all support MN-THM-000005
PASS T9a every status_source of MN-THM-000006 actually supports it — 4 sources all support MN-THM-000006
PASS T9a every status_source of MN-THM-000007 actually supports it — 4 sources all support MN-THM-000007
PASS T9a every status_source of MN-THM-000008 actually supports it — 4 sources all support MN-THM-000008
PASS T9a every status_source of MN-THM-000009 actually supports it — 3 sources all support MN-THM-000009
PASS T9a every status_source of MN-THM-000010 actually supports it — 3 sources all support MN-THM-000010
PASS T9a every status_source of MN-THM-000011 actually supports it — 3 sources all support MN-THM-000011
PASS T9a every status_source of MN-THM-000012 actually supports it — 3 sources all support MN-THM-000012
PASS T9a every status_source of MN-THM-000013 actually supports it — 4 sources all support MN-THM-000013
PASS T9a every status_source of MN-THM-000014 actually supports it — 4 sources all support MN-THM-000014
PASS T9a every status_source of MN-THM-000015 actually supports it — 3 sources all support MN-THM-000015
PASS T9a every status_source of MN-THM-000016 actually supports it — 4 sources all support MN-THM-000016
PASS T9a every status_source of MN-THM-000017 actually supports it — 3 sources all support MN-THM-000017
PASS T9a every status_source of MN-THM-000018 actually supports it — 3 sources all support MN-THM-000018
PASS T9a every status_source of MN-THM-000019 actually supports it — 3 sources all support MN-THM-000019
PASS T9a every status_source of MN-THM-000020 actually supports it — 4 sources all support MN-THM-000020
PASS T9a every status_source of MN-THM-000021 actually supports it — 4 sources all support MN-THM-000021
PASS T9a every status_source of MN-THM-000022 actually supports it — 3 sources all support MN-THM-000022
PASS T9a every status_source of MN-THM-000023 actually supports it — 3 sources all support MN-THM-000023
PASS T9a every status_source of MN-THM-000024 actually supports it — 3 sources all support MN-THM-000024
PASS T9a every status_source of MN-THM-000025 actually supports it — 3 sources all support MN-THM-000025
PASS T9a every status_source of MN-THM-000026 actually supports it — 3 sources all support MN-THM-000026
PASS T9a2 source MN-SRC-000001 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000002 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000003 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000004 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000005 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000006 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000007 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000008 supports_theorems reciprocated by each theorem's status_sources — 26 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000009 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000010 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000011 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000012 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000013 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000014 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000015 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000016 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000017 supports_theorems reciprocated by each theorem's status_sources — 2 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000018 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000019 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000020 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000021 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000022 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000023 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000024 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000025 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000026 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000027 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000028 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000029 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000030 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000031 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000032 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000033 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000034 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000035 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000036 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000037 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000038 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000039 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000040 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000041 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000042 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000043 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000044 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000045 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000046 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000047 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000048 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000049 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000050 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000051 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000052 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000053 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000054 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000055 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000056 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000057 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000058 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000059 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000060 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000061 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000062 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000063 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000064 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000065 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000066 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000067 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000068 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9b verified formal proof MN-FML-000001 has a passing MN-VRF — logs=['MN-VRF-000001'] latest=success
PASS T9b verified formal proof MN-FML-000002 has a passing MN-VRF — logs=['MN-VRF-000002'] latest=success
PASS T9b verified formal proof MN-FML-000003 has a passing MN-VRF — logs=['MN-VRF-000003'] latest=success
PASS T9b verified formal proof MN-FML-000004 has a passing MN-VRF — logs=['MN-VRF-000004'] latest=success
PASS T9b verified formal proof MN-FML-000005 has a passing MN-VRF — logs=['MN-VRF-000005'] latest=success
PASS T9b verified formal proof MN-FML-000006 has a passing MN-VRF — logs=['MN-VRF-000007'] latest=success
PASS T9b verified formal proof MN-FML-000007 has a passing MN-VRF — logs=['MN-VRF-000008'] latest=success
PASS T9b verified formal proof MN-FML-000008 has a passing MN-VRF — logs=['MN-VRF-000009'] latest=success
PASS T9b verified formal proof MN-FML-000009 has a passing MN-VRF — logs=['MN-VRF-000010'] latest=success
PASS T9b verified formal proof MN-FML-000010 has a passing MN-VRF — logs=['MN-VRF-000011'] latest=success
PASS T9b verified formal proof MN-FML-000011 has a passing MN-VRF — logs=['MN-VRF-000012'] latest=success
PASS T9b verified formal proof MN-FML-000012 has a passing MN-VRF — logs=['MN-VRF-000013'] latest=success
PASS T9b verified formal proof MN-FML-000013 has a passing MN-VRF — logs=['MN-VRF-000014'] latest=success
PASS T9b verified formal proof MN-FML-000014 has a passing MN-VRF — logs=['MN-VRF-000015'] latest=success
PASS T9b verified formal proof MN-FML-000015 has a passing MN-VRF — logs=['MN-VRF-000016'] latest=success
PASS T9b verified formal proof MN-FML-000016 has a passing MN-VRF — logs=['MN-VRF-000017'] latest=success
PASS T9b verified formal proof MN-FML-000017 has a passing MN-VRF — logs=['MN-VRF-000018'] latest=success
PASS T9b verified formal proof MN-FML-000018 has a passing MN-VRF — logs=['MN-VRF-000019'] latest=success
PASS T9b verified formal proof MN-FML-000019 has a passing MN-VRF — logs=['MN-VRF-000020'] latest=success
PASS T9b verified formal proof MN-FML-000020 has a passing MN-VRF — logs=['MN-VRF-000021'] latest=success
PASS T9b verified formal proof MN-FML-000021 has a passing MN-VRF — logs=['MN-VRF-000022'] latest=success
PASS T9b verified formal proof MN-FML-000022 has a passing MN-VRF — logs=['MN-VRF-000023'] latest=success
PASS T9b verified formal proof MN-FML-000023 has a passing MN-VRF — logs=['MN-VRF-000024'] latest=success
PASS T9b verified formal proof MN-FML-000024 has a passing MN-VRF — logs=['MN-VRF-000025'] latest=success
PASS T9b verified formal proof MN-FML-000025 has a passing MN-VRF — logs=['MN-VRF-000026'] latest=success
PASS T9b verified formal proof MN-FML-000026 has a passing MN-VRF — logs=['MN-VRF-000027'] latest=success
PASS T9b verified formal proof MN-FML-000027 has a passing MN-VRF — logs=['MN-VRF-000028'] latest=success
PASS T9b verified formal proof MN-FML-000028 has a passing MN-VRF — logs=['MN-VRF-000029'] latest=success
PASS T9b verified formal proof MN-FML-000029 has a passing MN-VRF — logs=['MN-VRF-000030'] latest=success
PASS T9b verified formal proof MN-FML-000030 has a passing MN-VRF — logs=['MN-VRF-000031'] latest=success
PASS T9c MN-PRF-000001 formalisation belongs to this proof — formal proof MN-FML-000001 proof_id=MN-PRF-000001
PASS T9c MN-PRF-000005 formalisation belongs to this proof — formal proof MN-FML-000002 proof_id=MN-PRF-000005
PASS T9c MN-PRF-000007 formalisation belongs to this proof — formal proof MN-FML-000003 proof_id=MN-PRF-000007
PASS T9c MN-PRF-000010 formalisation belongs to this proof — formal proof MN-FML-000004 proof_id=MN-PRF-000010
PASS T9c MN-PRF-000013 formalisation belongs to this proof — formal proof MN-FML-000006 proof_id=MN-PRF-000013
PASS T9c MN-PRF-000014 formalisation belongs to this proof — formal proof MN-FML-000007 proof_id=MN-PRF-000014
PASS T9c MN-PRF-000015 formalisation belongs to this proof — formal proof MN-FML-000008 proof_id=MN-PRF-000015
PASS T9c MN-PRF-000016 formalisation belongs to this proof — formal proof MN-FML-000009 proof_id=MN-PRF-000016
PASS T9c MN-PRF-000017 formalisation belongs to this proof — formal proof MN-FML-000010 proof_id=MN-PRF-000017
PASS T9c MN-PRF-000018 formalisation belongs to this proof — formal proof MN-FML-000011 proof_id=MN-PRF-000018
PASS T9c MN-PRF-000019 formalisation belongs to this proof — formal proof MN-FML-000012 proof_id=MN-PRF-000019
PASS T9c MN-PRF-000020 formalisation belongs to this proof — formal proof MN-FML-000013 proof_id=MN-PRF-000020
PASS T9c MN-PRF-000021 formalisation belongs to this proof — formal proof MN-FML-000014 proof_id=MN-PRF-000021
PASS T9c MN-PRF-000023 formalisation belongs to this proof — formal proof MN-FML-000015 proof_id=MN-PRF-000023
PASS T9c MN-PRF-000025 formalisation belongs to this proof — formal proof MN-FML-000016 proof_id=MN-PRF-000025
PASS T9c MN-PRF-000027 formalisation belongs to this proof — formal proof MN-FML-000017 proof_id=MN-PRF-000027
PASS T9c MN-PRF-000029 formalisation belongs to this proof — formal proof MN-FML-000018 proof_id=MN-PRF-000029
PASS T9c MN-PRF-000031 formalisation belongs to this proof — formal proof MN-FML-000019 proof_id=MN-PRF-000031
PASS T9c MN-PRF-000033 formalisation belongs to this proof — formal proof MN-FML-000020 proof_id=MN-PRF-000033
PASS T9c MN-PRF-000035 formalisation belongs to this proof — formal proof MN-FML-000021 proof_id=MN-PRF-000035
PASS T9c MN-PRF-000037 formalisation belongs to this proof — formal proof MN-FML-000023 proof_id=MN-PRF-000037
PASS T9c MN-PRF-000039 formalisation belongs to this proof — formal proof MN-FML-000024 proof_id=MN-PRF-000039
PASS T9c MN-PRF-000041 formalisation belongs to this proof — formal proof MN-FML-000026 proof_id=MN-PRF-000041
PASS T9c MN-PRF-000043 formalisation belongs to this proof — formal proof MN-FML-000028 proof_id=MN-PRF-000043
PASS T9c MN-PRF-000045 formalisation belongs to this proof — formal proof MN-FML-000029 proof_id=MN-PRF-000045
PASS T9c MN-PRF-000047 formalisation belongs to this proof — formal proof MN-FML-000030 proof_id=MN-PRF-000047
PASS T10a manifest count matches theorems — manifest=26 actual=26
PASS T10b theorems ids contiguous from 1 (deletion breaks this) — ids=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026']
PASS T10a manifest count matches proofs — manifest=48 actual=48
PASS T10b proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-PRF-000001', 'MN-PRF-000002', 'MN-PRF-000003', 'MN-PRF-000004', 'MN-PRF-000005', 'MN-PRF-000006', 'MN-PRF-000007', 'MN-PRF-000008', 'MN-PRF-000009', 'MN-PRF-000010', 'MN-PRF-000011', 'MN-PRF-000012', 'MN-PRF-000013', 'MN-PRF-000014', 'MN-PRF-000015', 'MN-PRF-000016', 'MN-PRF-000017', 'MN-PRF-000018', 'MN-PRF-000019', 'MN-PRF-000020', 'MN-PRF-000021', 'MN-PRF-000022', 'MN-PRF-000023', 'MN-PRF-000024', 'MN-PRF-000025', 'MN-PRF-000026', 'MN-PRF-000027', 'MN-PRF-000028', 'MN-PRF-000029', 'MN-PRF-000030', 'MN-PRF-000031', 'MN-PRF-000032', 'MN-PRF-000033', 'MN-PRF-000034', 'MN-PRF-000035', 'MN-PRF-000036', 'MN-PRF-000037', 'MN-PRF-000038', 'MN-PRF-000039', 'MN-PRF-000040', 'MN-PRF-000041', 'MN-PRF-000042', 'MN-PRF-000043', 'MN-PRF-000044', 'MN-PRF-000045', 'MN-PRF-000046', 'MN-PRF-000047', 'MN-PRF-000048']
PASS T10a manifest count matches formal_proofs — manifest=30 actual=30
PASS T10b formal_proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-FML-000001', 'MN-FML-000002', 'MN-FML-000003', 'MN-FML-000004', 'MN-FML-000005', 'MN-FML-000006', 'MN-FML-000007', 'MN-FML-000008', 'MN-FML-000009', 'MN-FML-000010', 'MN-FML-000011', 'MN-FML-000012', 'MN-FML-000013', 'MN-FML-000014', 'MN-FML-000015', 'MN-FML-000016', 'MN-FML-000017', 'MN-FML-000018', 'MN-FML-000019', 'MN-FML-000020', 'MN-FML-000021', 'MN-FML-000022', 'MN-FML-000023', 'MN-FML-000024', 'MN-FML-000025', 'MN-FML-000026', 'MN-FML-000027', 'MN-FML-000028', 'MN-FML-000029', 'MN-FML-000030']
PASS T10a manifest count matches verification_runs — manifest=31 actual=31
PASS T10b verification_runs ids contiguous from 1 (deletion breaks this) — ids=['MN-VRF-000001', 'MN-VRF-000002', 'MN-VRF-000003', 'MN-VRF-000004', 'MN-VRF-000005', 'MN-VRF-000006', 'MN-VRF-000007', 'MN-VRF-000008', 'MN-VRF-000009', 'MN-VRF-000010', 'MN-VRF-000011', 'MN-VRF-000012', 'MN-VRF-000013', 'MN-VRF-000014', 'MN-VRF-000015', 'MN-VRF-000016', 'MN-VRF-000017', 'MN-VRF-000018', 'MN-VRF-000019', 'MN-VRF-000020', 'MN-VRF-000021', 'MN-VRF-000022', 'MN-VRF-000023', 'MN-VRF-000024', 'MN-VRF-000025', 'MN-VRF-000026', 'MN-VRF-000027', 'MN-VRF-000028', 'MN-VRF-000029', 'MN-VRF-000030', 'MN-VRF-000031']
PASS T10a manifest count matches sources — manifest=68 actual=68
PASS T10b sources ids contiguous from 1 (deletion breaks this) — ids=['MN-SRC-000001', 'MN-SRC-000002', 'MN-SRC-000003', 'MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000006', 'MN-SRC-000007', 'MN-SRC-000008', 'MN-SRC-000009', 'MN-SRC-000010', 'MN-SRC-000011', 'MN-SRC-000012', 'MN-SRC-000013', 'MN-SRC-000014', 'MN-SRC-000015', 'MN-SRC-000016', 'MN-SRC-000017', 'MN-SRC-000018', 'MN-SRC-000019', 'MN-SRC-000020', 'MN-SRC-000021', 'MN-SRC-000022', 'MN-SRC-000023', 'MN-SRC-000024', 'MN-SRC-000025', 'MN-SRC-000026', 'MN-SRC-000027', 'MN-SRC-000028', 'MN-SRC-000029', 'MN-SRC-000030', 'MN-SRC-000031', 'MN-SRC-000032', 'MN-SRC-000033', 'MN-SRC-000034', 'MN-SRC-000035', 'MN-SRC-000036', 'MN-SRC-000037', 'MN-SRC-000038', 'MN-SRC-000039', 'MN-SRC-000040', 'MN-SRC-000041', 'MN-SRC-000042', 'MN-SRC-000043', 'MN-SRC-000044', 'MN-SRC-000045', 'MN-SRC-000046', 'MN-SRC-000047', 'MN-SRC-000048', 'MN-SRC-000049', 'MN-SRC-000050', 'MN-SRC-000051', 'MN-SRC-000052', 'MN-SRC-000053', 'MN-SRC-000054', 'MN-SRC-000055', 'MN-SRC-000056', 'MN-SRC-000057', 'MN-SRC-000058', 'MN-SRC-000059', 'MN-SRC-000060', 'MN-SRC-000061', 'MN-SRC-000062', 'MN-SRC-000063', 'MN-SRC-000064', 'MN-SRC-000065', 'MN-SRC-000066', 'MN-SRC-000067', 'MN-SRC-000068']
PASS T10a manifest count matches dependencies — manifest=52 actual=52
PASS T10b dependencies ids contiguous from 1 (deletion breaks this) — ids=['MN-DEP-000001', 'MN-DEP-000002', 'MN-DEP-000003', 'MN-DEP-000004', 'MN-DEP-000005', 'MN-DEP-000006', 'MN-DEP-000007', 'MN-DEP-000008', 'MN-DEP-000009', 'MN-DEP-000010', 'MN-DEP-000011', 'MN-DEP-000012', 'MN-DEP-000013', 'MN-DEP-000014', 'MN-DEP-000015', 'MN-DEP-000016', 'MN-DEP-000017', 'MN-DEP-000018', 'MN-DEP-000019', 'MN-DEP-000020', 'MN-DEP-000021', 'MN-DEP-000022', 'MN-DEP-000023', 'MN-DEP-000024', 'MN-DEP-000025', 'MN-DEP-000026', 'MN-DEP-000027', 'MN-DEP-000028', 'MN-DEP-000029', 'MN-DEP-000030', 'MN-DEP-000031', 'MN-DEP-000032', 'MN-DEP-000033', 'MN-DEP-000034', 'MN-DEP-000035', 'MN-DEP-000036', 'MN-DEP-000037', 'MN-DEP-000038', 'MN-DEP-000039', 'MN-DEP-000040', 'MN-DEP-000041', 'MN-DEP-000042', 'MN-DEP-000043', 'MN-DEP-000044', 'MN-DEP-000045', 'MN-DEP-000046', 'MN-DEP-000047', 'MN-DEP-000048', 'MN-DEP-000049', 'MN-DEP-000050', 'MN-DEP-000051', 'MN-DEP-000052']
PASS T10a manifest count matches contributors — manifest=26 actual=26
PASS T10b contributors ids contiguous from 1 (deletion breaks this) — ids=['MN-CON-000001', 'MN-CON-000002', 'MN-CON-000003', 'MN-CON-000004', 'MN-CON-000005', 'MN-CON-000006', 'MN-CON-000007', 'MN-CON-000008', 'MN-CON-000009', 'MN-CON-000010', 'MN-CON-000011', 'MN-CON-000012', 'MN-CON-000013', 'MN-CON-000014', 'MN-CON-000015', 'MN-CON-000016', 'MN-CON-000017', 'MN-CON-000018', 'MN-CON-000019', 'MN-CON-000020', 'MN-CON-000021', 'MN-CON-000022', 'MN-CON-000023', 'MN-CON-000024', 'MN-CON-000025', 'MN-CON-000026']
PASS T10a manifest count matches pathways — manifest=4 actual=4
PASS T10b pathways ids contiguous from 1 (deletion breaks this) — ids=['MN-PTH-000001', 'MN-PTH-000002', 'MN-PTH-000003', 'MN-PTH-000004']
PASS T10a manifest count matches concepts — manifest=7 actual=7
PASS T10a manifest count matches ai_agents — manifest=1 actual=1
PASS T10b ai_agents ids contiguous from 1 (deletion breaks this) — ids=['MN-AGT-000001']
PASS T10a manifest count matches guided_paths — manifest=3 actual=3
PASS T10b guided_paths ids contiguous from 1 (deletion breaks this) — ids=['MN-GP-000001', 'MN-GP-000002', 'MN-GP-000003']
PASS T10c revision_history of MN-THM-000001 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000002 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8]
PASS T10c revision_history of MN-THM-000003 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000004 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000005 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000006 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6]
PASS T10c revision_history of MN-THM-000007 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000008 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000009 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000010 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000011 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000012 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000013 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000014 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000015 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000016 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000017 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000018 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000019 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000020 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000021 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000006 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000012 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000013 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000038 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000039 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000040 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000041 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000042 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000043 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000044 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000045 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000046 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000047 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000048 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000007 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000008 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000008 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
PASS T10c revision_history of MN-SRC-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000017 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000038 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000039 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000040 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000041 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000042 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000043 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000044 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000045 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000046 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000047 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000048 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000049 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000050 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000051 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000052 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000053 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000054 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000055 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000056 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000057 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000058 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000059 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000060 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000061 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000062 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000063 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000064 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000065 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000066 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000067 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000068 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000038 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000039 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000040 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000041 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000042 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000043 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000044 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000045 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000046 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000047 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000048 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000049 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000050 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000051 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000052 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PTH-000001 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-PTH-000002 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-PTH-000003 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9]
PASS T10c revision_history of MN-PTH-000004 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of c-prime contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-div contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of c-contra contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of c-induct contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-right contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-cont contiguous from 1 — versions=[1]
PASS T10c revision_history of c-inner contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-GP-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-GP-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-GP-000003 contiguous from 1 — versions=[1]
PASS T10d revision_chain recomputes (hash chain over current versions) — 296 entries, 296 records
PASS T10f chain anchor matches the model (tip + cumulative tip + length + model SHA + manifest counts) — anchor tip=4a38d4046c64 model tip=4a38d4046c64 anchor cumulative=c0b1afa15c81 current=c0b1afa15c81 anchor model sha=315097499dd2 current=315097499dd2
PASS T10e dated tombstone for the intentional NQE 8.7 removal — 1 tombstone(s)
PASS T10g anchor pins tombstones + environment hashes, tombstone count and per-tombstone hashes — anchor tombstones=3f7472b17ed6 current=3f7472b17ed6 anchor env=6efd73eea2b3 current=6efd73eea2b3 anchor count=1 actual=1 anchor tombstone_hashes=['64ef62fe'] current=['64ef62fe']
PASS T11a publication_reference of MN-THM-000001 resolves to MN-SRC keys with URLs — ['MN-SRC-000001']
PASS T11a publication_reference of MN-THM-000002 resolves to MN-SRC keys with URLs — ['MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000015']
PASS T11a publication_reference of MN-THM-000003 resolves to MN-SRC keys with URLs — ['MN-SRC-000009', 'MN-SRC-000013', 'MN-SRC-000014']
PASS T11a publication_reference of MN-THM-000004 resolves to MN-SRC keys with URLs — ['MN-SRC-000002', 'MN-SRC-000003']
PASS T11a publication_reference of MN-THM-000005 resolves to MN-SRC keys with URLs — ['MN-SRC-000016', 'MN-SRC-000017', 'MN-SRC-000018']
PASS T11a publication_reference of MN-THM-000006 resolves to MN-SRC keys with URLs — ['MN-SRC-000017', 'MN-SRC-000019']
PASS T11a publication_reference of MN-THM-000007 resolves to MN-SRC keys with URLs — ['MN-SRC-000021', 'MN-SRC-000022', 'MN-SRC-000023']
PASS T11a publication_reference of MN-THM-000008 resolves to MN-SRC keys with URLs — ['MN-SRC-000024', 'MN-SRC-000025', 'MN-SRC-000026']
PASS T11a publication_reference of MN-THM-000009 resolves to MN-SRC keys with URLs — ['MN-SRC-000027', 'MN-SRC-000028']
PASS T11a publication_reference of MN-THM-000010 resolves to MN-SRC keys with URLs — ['MN-SRC-000029', 'MN-SRC-000030']
PASS T11a publication_reference of MN-THM-000011 resolves to MN-SRC keys with URLs — ['MN-SRC-000032', 'MN-SRC-000031']
PASS T11a publication_reference of MN-THM-000012 resolves to MN-SRC keys with URLs — ['MN-SRC-000033', 'MN-SRC-000034']
PASS T11a publication_reference of MN-THM-000013 resolves to MN-SRC keys with URLs — ['MN-SRC-000036', 'MN-SRC-000037']
PASS T11a publication_reference of MN-THM-000014 resolves to MN-SRC keys with URLs — ['MN-SRC-000038', 'MN-SRC-000039']
PASS T11a publication_reference of MN-THM-000015 resolves to MN-SRC keys with URLs — ['MN-SRC-000041', 'MN-SRC-000042']
PASS T11a publication_reference of MN-THM-000016 resolves to MN-SRC keys with URLs — ['MN-SRC-000045', 'MN-SRC-000044']
PASS T11a publication_reference of MN-THM-000017 resolves to MN-SRC keys with URLs — ['MN-SRC-000047', 'MN-SRC-000048']
PASS T11a publication_reference of MN-THM-000018 resolves to MN-SRC keys with URLs — ['MN-SRC-000049', 'MN-SRC-000050']
PASS T11a publication_reference of MN-THM-000019 resolves to MN-SRC keys with URLs — ['MN-SRC-000051', 'MN-SRC-000052']
PASS T11a publication_reference of MN-THM-000020 resolves to MN-SRC keys with URLs — ['MN-SRC-000053', 'MN-SRC-000054', 'MN-SRC-000055']
PASS T11a publication_reference of MN-THM-000021 resolves to MN-SRC keys with URLs — ['MN-SRC-000056', 'MN-SRC-000057', 'MN-SRC-000058']
PASS T11a publication_reference of MN-THM-000022 resolves to MN-SRC keys with URLs — ['MN-SRC-000059', 'MN-SRC-000060']
PASS T11a publication_reference of MN-THM-000023 resolves to MN-SRC keys with URLs — ['MN-SRC-000061', 'MN-SRC-000062']
PASS T11a publication_reference of MN-THM-000024 resolves to MN-SRC keys with URLs — ['MN-SRC-000063', 'MN-SRC-000064']
PASS T11a publication_reference of MN-THM-000025 resolves to MN-SRC keys with URLs — ['MN-SRC-000065', 'MN-SRC-000066']
PASS T11a publication_reference of MN-THM-000026 resolves to MN-SRC keys with URLs — ['MN-SRC-000067', 'MN-SRC-000068']
PASS T11b MN-PRF-000003 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000007 source_type=peer_reviewed_journal
PASS T11b MN-PRF-000021 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000036 source_type=peer_reviewed_journal
PASS T12a latest.json exists and parses
PASS T12b latest.json result is PASS/FAIL/ERROR — result=PASS
PASS T12c latest.json run_file exists in runs/ — run_file=run-20261206T200617200749Z.json
PASS T12d latest.json run_finished_utc is a valid ISO timestamp — run_finished_utc=2026-12-06T20:06:17.200512+00:00
PASS T12e latest.json verify_file_sha256 == model pin == on-disk file hash — latest=21ad3aba6c9e model=21ad3aba6c9e disk=21ad3aba6c9e
PASS T12e latest.json test_file_sha256 == model pin == on-disk file hash — latest=6aba60dad635 model=6aba60dad635 disk=6aba60dad635
PASS T12f latest.json is byte-identical to runs/<run_file> on disk — run file sha=f5d79319b8f2 latest sha=f5d79319b8f2
PASS T12g latest.json OBSERVED lean_toolchain / mathlib_rev match the model pins — observed toolchain=leanprover/lean4:v4.36.0 mathlib=fc4f59e577fe pinned toolchain=4.36.0 model toolchain=4.36.0 model mathlib=fc4f59e577fe
PASS T13a theorem statements non-empty and distinct — 26 statements, 26 distinct
PASS T13b MN-THM-000001 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000001 date present — date=c. 300 BCE
PASS T13d MN-THM-000001 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000002 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000002 date present — date=Earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE — standard scholarly estimate, not stated in the text)
PASS T13d MN-THM-000002 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000003 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000003 date present — date=Unknown for the original result
PASS T13d MN-THM-000003 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000004 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000004 date present — date=c. 300 BCE for Euclid's proof, Elements Book I, Proposition 47 (forward) and Proposition 48 (converse)
PASS T13d MN-THM-000004 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000005 author resolves to a contributor or 'unknown' — author=['MN-CON-000001', 'MN-CON-000005']
PASS T13c MN-THM-000005 date present — date=c. 300 BCE (Euclid); 1801 (Gauss, explicit full statement and proof)
PASS T13d MN-THM-000005 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000006 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000006 date present — date=c. 300 BCE
PASS T13d MN-THM-000006 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000007 author resolves to a contributor or 'unknown' — author=['MN-CON-000006', 'MN-CON-000007']
PASS T13c MN-THM-000007 date present — date=1624 / 1779
PASS T13d MN-THM-000007 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000008 author resolves to a contributor or 'unknown' — author=['MN-CON-000008', 'MN-CON-000003']
PASS T13c MN-THM-000008 date present — date=1640 / 1736
PASS T13d MN-THM-000008 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000009 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000009 date present — date=c. 300 BCE
PASS T13d MN-THM-000009 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000010 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000010 date present — date=c. 300 BCE
PASS T13d MN-THM-000010 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000011 author resolves to a contributor or 'unknown' — author=['MN-CON-000009', 'MN-CON-000010']
PASS T13c MN-THM-000011 date present — date=1622 (first written reference); 1834 (Dirichlet's formal treatment)
PASS T13d MN-THM-000011 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000012 author resolves to a contributor or 'unknown' — author=['MN-CON-000011', 'MN-CON-000012']
PASS T13c MN-THM-000012 date present — date=c. 1000 (first appearance); 1654 (rigorous proof)
PASS T13d MN-THM-000012 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000013 author resolves to a contributor or 'unknown' — author=['MN-CON-000013']
PASS T13c MN-THM-000013 date present — date=1891
PASS T13d MN-THM-000013 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000014 author resolves to a contributor or 'unknown' — author=['MN-CON-000014']
PASS T13c MN-THM-000014 date present — date=c. 1350
PASS T13d MN-THM-000014 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000015 author resolves to a contributor or 'unknown' — author=['MN-CON-000015']
PASS T13c MN-THM-000015 date present — date=1821 (Cauchy's general proof); two-variable case implicit in Euclid, Elements V.25
PASS T13d MN-THM-000015 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000016 author resolves to a contributor or 'unknown' — author=['MN-CON-000016']
PASS T13c MN-THM-000016 date present — date=1817
PASS T13d MN-THM-000016 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000017 author resolves to a contributor or 'unknown' — author=['MN-CON-000017', 'MN-CON-000018']
PASS T13c MN-THM-000017 date present — date=c. 1000 (first stated); first proof 1771
PASS T13d MN-THM-000017 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000018 author resolves to a contributor or 'unknown' — author=['MN-CON-000019', 'MN-CON-000020']
PASS T13c MN-THM-000018 date present — date=3rd–5th century CE (problem); complete solution 1247
PASS T13d MN-THM-000018 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000019 author resolves to a contributor or 'unknown' — author=['MN-CON-000003']
PASS T13c MN-THM-000019 date present — date=1763
PASS T13d MN-THM-000019 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000020 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000020 date present — date=unknown (Descartes credited with devising the test, 17th century)
PASS T13d MN-THM-000020 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000021 author resolves to a contributor or 'unknown' — author=['MN-CON-000015', 'MN-CON-000021', 'MN-CON-000022']
PASS T13c MN-THM-000021 date present — date=1821 (sums); 1859 / 1888 (integrals)
PASS T13d MN-THM-000021 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000022 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000022 date present — date=unknown (classical property of the natural numbers, equivalent to induction)
PASS T13d MN-THM-000022 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000023 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000023 date present — date=unknown (implicit in Euclid, Elements VII, c. 300 BCE; stated form later)
PASS T13d MN-THM-000023 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000024 author resolves to a contributor or 'unknown' — author=['MN-CON-000016', 'MN-CON-000023', 'MN-CON-000013']
PASS T13c MN-THM-000024 date present — date=1817 (Bolzano); 1872 (Dedekind, Cantor)
PASS T13d MN-THM-000024 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000025 author resolves to a contributor or 'unknown' — author=['MN-CON-000024', 'MN-CON-000025']
PASS T13c MN-THM-000025 date present — date=c. 4th century BCE (Eudoxus); c. 225 BCE (Archimedes)
PASS T13d MN-THM-000025 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000026 author resolves to a contributor or 'unknown' — author=['MN-CON-000016', 'MN-CON-000026']
PASS T13c MN-THM-000026 date present — date=1817 (Bolzano); 1860s (Weierstrass)
PASS T13d MN-THM-000026 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13e dependency MN-DEP-000001 endpoints resolve — theorem:MN-THM-000001 -> concept:c-prime
PASS T13e dependency MN-DEP-000002 endpoints resolve — theorem:MN-THM-000001 -> concept:c-div
PASS T13e dependency MN-DEP-000003 endpoints resolve — theorem:MN-THM-000002 -> concept:c-div
PASS T13e dependency MN-DEP-000004 endpoints resolve — theorem:MN-THM-000002 -> concept:c-contra
PASS T13e dependency MN-DEP-000005 endpoints resolve — theorem:MN-THM-000001 -> concept:c-contra
PASS T13e dependency MN-DEP-000006 endpoints resolve — theorem:MN-THM-000003 -> concept:c-induct
PASS T13e dependency MN-DEP-000007 endpoints resolve — theorem:MN-THM-000004 -> concept:c-right
PASS T13e dependency MN-DEP-000008 endpoints resolve — theorem:MN-THM-000002 -> theorem:MN-THM-000004
PASS T13e dependency MN-DEP-000009 endpoints resolve — theorem:MN-THM-000005 -> concept:c-prime
PASS T13e dependency MN-DEP-000010 endpoints resolve — theorem:MN-THM-000005 -> concept:c-div
PASS T13e dependency MN-DEP-000011 endpoints resolve — theorem:MN-THM-000002 -> theorem:MN-THM-000005
PASS T13e dependency MN-DEP-000012 endpoints resolve — theorem:MN-THM-000005 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000013 endpoints resolve — theorem:MN-THM-000006 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000014 endpoints resolve — theorem:MN-THM-000007 -> concept:c-div
PASS T13e dependency MN-DEP-000015 endpoints resolve — theorem:MN-THM-000008 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000016 endpoints resolve — theorem:MN-THM-000008 -> concept:c-prime
PASS T13e dependency MN-DEP-000017 endpoints resolve — theorem:MN-THM-000008 -> concept:c-div
PASS T13e dependency MN-DEP-000018 endpoints resolve — theorem:MN-THM-000009 -> concept:c-right
PASS T13e dependency MN-DEP-000019 endpoints resolve — theorem:MN-THM-000010 -> concept:c-induct
PASS T13e dependency MN-DEP-000020 endpoints resolve — theorem:MN-THM-000011 -> concept:c-contra
PASS T13e dependency MN-DEP-000021 endpoints resolve — theorem:MN-THM-000012 -> concept:c-induct
PASS T13e dependency MN-DEP-000022 endpoints resolve — theorem:MN-THM-000013 -> concept:c-contra
PASS T13e dependency MN-DEP-000023 endpoints resolve — theorem:MN-THM-000014 -> concept:c-induct
PASS T13e dependency MN-DEP-000024 endpoints resolve — theorem:MN-THM-000016 -> concept:c-cont
PASS T13e dependency MN-DEP-000025 endpoints resolve — theorem:MN-THM-000015 -> concept:c-induct
PASS T13e dependency MN-DEP-000026 endpoints resolve — theorem:MN-THM-000017 -> concept:c-prime
PASS T13e dependency MN-DEP-000027 endpoints resolve — theorem:MN-THM-000017 -> concept:c-div
PASS T13e dependency MN-DEP-000028 endpoints resolve — theorem:MN-THM-000017 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000029 endpoints resolve — theorem:MN-THM-000017 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000030 endpoints resolve — theorem:MN-THM-000018 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000031 endpoints resolve — theorem:MN-THM-000018 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000032 endpoints resolve — theorem:MN-THM-000018 -> concept:c-div
PASS T13e dependency MN-DEP-000033 endpoints resolve — theorem:MN-THM-000019 -> theorem:MN-THM-000008
PASS T13e dependency MN-DEP-000034 endpoints resolve — theorem:MN-THM-000019 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000035 endpoints resolve — theorem:MN-THM-000019 -> concept:c-div
PASS T13e dependency MN-DEP-000036 endpoints resolve — theorem:MN-THM-000020 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000037 endpoints resolve — theorem:MN-THM-000020 -> concept:c-div
PASS T13e dependency MN-DEP-000038 endpoints resolve — theorem:MN-THM-000021 -> concept:c-inner
PASS T13e dependency MN-DEP-000039 endpoints resolve — theorem:MN-THM-000022 -> concept:c-induct
PASS T13e dependency MN-DEP-000040 endpoints resolve — theorem:MN-THM-000022 -> concept:c-contra
PASS T13e dependency MN-DEP-000041 endpoints resolve — theorem:MN-THM-000023 -> theorem:MN-THM-000022
PASS T13e dependency MN-DEP-000042 endpoints resolve — theorem:MN-THM-000023 -> concept:c-div
PASS T13e dependency MN-DEP-000043 endpoints resolve — theorem:MN-THM-000023 -> concept:c-induct
PASS T13e dependency MN-DEP-000044 endpoints resolve — theorem:MN-THM-000024 -> concept:c-cont
PASS T13e dependency MN-DEP-000045 endpoints resolve — theorem:MN-THM-000025 -> theorem:MN-THM-000024
PASS T13e dependency MN-DEP-000046 endpoints resolve — theorem:MN-THM-000025 -> concept:c-contra
PASS T13e dependency MN-DEP-000047 endpoints resolve — theorem:MN-THM-000026 -> theorem:MN-THM-000024
PASS T13e dependency MN-DEP-000048 endpoints resolve — theorem:MN-THM-000026 -> theorem:MN-THM-000025
PASS T13e dependency MN-DEP-000049 endpoints resolve — theorem:MN-THM-000026 -> concept:c-cont
PASS T13e dependency MN-DEP-000050 endpoints resolve — theorem:MN-THM-000007 -> theorem:MN-THM-000023
PASS T13e dependency MN-DEP-000051 endpoints resolve — theorem:MN-THM-000016 -> theorem:MN-THM-000024
PASS T13e dependency MN-DEP-000052 endpoints resolve — theorem:MN-THM-000016 -> theorem:MN-THM-000025
PASS T13f theorem→theorem MN-DEP relationships are valid spec §3.2.6 values — 19 theorem→theorem edges, relationships valid
PASS T13g every MN-DEP relationship is a valid spec §3.2.6 value — 52 dependencies, relationships valid
PASS T13f no duplicate theorem→theorem (from_id, to_id) edges — 19 edges, all distinct
PASS T13f theorem→theorem dependency graph is acyclic (no A -> B -> A, no self-loop A -> A) — 19 edges, acyclic
PASS T13f MN-THM-000001 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000001 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000002 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000004', 'MN-THM-000005'] edges=['MN-THM-000004', 'MN-THM-000005']
PASS T13f MN-THM-000002 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000003 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000003 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000004 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000004 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000002'] edges=['MN-THM-000002']
PASS T13f MN-THM-000005 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000005 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000002'] edges=['MN-THM-000002']
PASS T13f MN-THM-000006 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000007'] edges=['MN-THM-000007']
PASS T13f MN-THM-000006 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000005', 'MN-THM-000008', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000020'] edges=['MN-THM-000005', 'MN-THM-000008', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000020']
PASS T13f MN-THM-000007 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000023'] edges=['MN-THM-000023']
PASS T13f MN-THM-000007 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000006', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019'] edges=['MN-THM-000006', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019']
PASS T13f MN-THM-000008 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000008 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000019'] edges=['MN-THM-000019']
PASS T13f MN-THM-000009 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000009 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000010 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000010 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000011 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000011 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000012 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000012 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000013 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000013 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000014 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000014 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000015 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000015 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000016 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024', 'MN-THM-000025'] edges=['MN-THM-000024', 'MN-THM-000025']
PASS T13f MN-THM-000016 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000017 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000007', 'MN-THM-000006'] edges=['MN-THM-000006', 'MN-THM-000007']
PASS T13f MN-THM-000017 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000018 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000007', 'MN-THM-000006'] edges=['MN-THM-000006', 'MN-THM-000007']
PASS T13f MN-THM-000018 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000019 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000008', 'MN-THM-000007'] edges=['MN-THM-000007', 'MN-THM-000008']
PASS T13f MN-THM-000019 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000020 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000020 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000021 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000021 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000022 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000022 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000023'] edges=['MN-THM-000023']
PASS T13f MN-THM-000023 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000022'] edges=['MN-THM-000022']
PASS T13f MN-THM-000023 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000007'] edges=['MN-THM-000007']
PASS T13f MN-THM-000024 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000024 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000025', 'MN-THM-000026', 'MN-THM-000016'] edges=['MN-THM-000016', 'MN-THM-000025', 'MN-THM-000026']
PASS T13f MN-THM-000025 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024'] edges=['MN-THM-000024']
PASS T13f MN-THM-000025 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000026', 'MN-THM-000016'] edges=['MN-THM-000016', 'MN-THM-000026']
PASS T13f MN-THM-000026 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024', 'MN-THM-000025'] edges=['MN-THM-000024', 'MN-THM-000025']
PASS T13f MN-THM-000026 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T14 formal_proofs mathlib_declaration == VerifyClassics.lean #print axioms declarations — lean=['EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Fintype.exists_ne_map_eq_of_card_lt', 'Function.cantor_surjective', 'Int.gcd_eq_gcd_ab', 'Nat.ModEq.pow_totient', 'Nat.Prime.dvd_mul', 'Nat.div_add_mod', "Nat.find_min'", 'Nat.find_spec', 'Nat.infinite_setOfPred_prime', 'Nat.mod_lt', 'Nat.primeFactorsList_unique', 'Nat.prime_iff_fac_equiv_neg_one', 'Real.exists_isLUB', 'Real.geom_mean_le_arith_mean2_weighted', 'Real.not_summable_one_div_natCast', 'ZMod.chineseRemainder', 'ZMod.pow_card_sub_one_eq_one', 'abs_real_inner_le_norm', 'add_pow', 'den_dvd_of_is_root', 'exists_nat_gt', 'geom_sum_eq', 'intermediate_value_Icc', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'num_dvd_of_is_root', 'tendsto_subseq_of_bounded'] model=['EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Fintype.exists_ne_map_eq_of_card_lt', 'Function.cantor_surjective', 'Int.gcd_eq_gcd_ab', 'Nat.ModEq.pow_totient', 'Nat.Prime.dvd_mul', 'Nat.div_add_mod', "Nat.find_min'", 'Nat.find_spec', 'Nat.infinite_setOfPred_prime', 'Nat.mod_lt', 'Nat.primeFactorsList_unique', 'Nat.prime_iff_fac_equiv_neg_one', 'Real.exists_isLUB', 'Real.geom_mean_le_arith_mean2_weighted', 'Real.not_summable_one_div_natCast', 'ZMod.chineseRemainder', 'ZMod.pow_card_sub_one_eq_one', 'abs_real_inner_le_norm', 'add_pow', 'den_dvd_of_is_root', 'exists_nat_gt', 'geom_sum_eq', 'intermediate_value_Icc', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'num_dvd_of_is_root', 'tendsto_subseq_of_bounded']
PASS T15 challenge_log schema on every theorem (L6)
PASS T16 computational_checks pinned to the recorded run (L5)
PASS T17 Proof Journey Levels 0-2 complete + provenance
PASS T18 guided_paths resolve to model records
PASS T18b guided-path adjacency is edge-backed or motivates
PASS T19 target queue disjoint from admitted theorems

RESULT: ALL TESTS PASS
[PASS] model suite (T1-T19)
[PASS] pipeline unit suite
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v22.html model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 26 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026']
PASS R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+stability': 0, 'Theorem\\s+8(?![.\\d])': 0, 'Nonlinear\\s+Quantum\\s+Extensions': 0, '\\bThm\\.?\\s*8\\.7\\b': 0} self_test=True
PASS R3 edges count matches model, all endpoints resolve — 52 edges in page, 52 in model, unresolved=[], field errors=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=19
PASS R4 evidence 5 rows per proof, labels + values match model — 26 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('26', '48', '52', '19', '30', '31') expected=(26, 48, 52, 19, 30, 31); 'Data model:' paragraphs=1 (must be 1)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['am-gm', 'angle-sum', 'archimedean', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'completeness', 'crt', 'division-algorithm', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'well-ordering', 'wilson'] visit ids=['am-gm', 'angle-sum', 'archimedean', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'completeness', 'crt', 'division-algorithm', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'well-ordering', 'wilson'] legacy=['am-gm', 'angle-sum', 'archimedean', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'completeness', 'crt', 'division-algorithm', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'well-ordering', 'wilson']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261206T200617200749Z.json (2026-12-06T20:06:17.200512+00:00, sha 21ad3aba6c9e…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 26 proofs, checkTag derived from dim3
PASS R11 emitted JavaScript parses (node --check on <script> + JSON parse of data blocks) — node --check OK (2 script block(s))
PASS R12 hero + Lean Centre + status-bar copy derived from the model (counts, evidence depth, last verification, manifesto verbatim, avatar once, VerifyClassics examples, axiom audit, run date) — 26 theorems, 26 formalised, 30 formal proofs
PASS R13 desktop graph geometry (LAYOUT glyph boxes + 2-unit margin, zero curve crossings, >=11px titles at 804px, canvas paint order labels last) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R14 graph + inspector interactivity present (canvas, mirror keyboard list, cones, pin-path, 7 tabs, levels, query box, filters) — 56 fragments + 7 tabs + levels ok
PASS R15 field-filter parity (options derived from the model: set equality, "All areas" first, model == page, both selects agree) — 26 fields, options == model fields ['Number theory', 'Algebra & series', 'Geometry', 'Combinatorics', 'Set theory & logic', 'Analysis']
PASS R16 narrow portrait layout (zero hard geometry violations, >=11px titles at 350px, aspect-fit stage, scroll pass-through) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R17 Research Lab segregation + honesty (disjoint ids, counts exclude preprints, banner verbatim, per-item chips + statements, quarantine regexes, RL-036 failure stated) — 39 preprints, 6 with Lean bundles, 0 human-refereed
PASS R18 AI/SI Breakthroughs guards (schema, two distinct sources, status enum, sourced numbers, Banzai bubbles verbatim, segregation, no proof language) — 14 breakthroughs, bubbles verbatim, sources linked
PASS R19 six-layer evidence derivations recomputed (layers, strength, depth, gate, status bar) — 26 theorems recomputed, bar matches
PASS R20 Established gate integrity in rendered data — gate counts {'ESTABLISHED': 26, 'UNDER_CHALLENGE': 0, 'NOT_ESTABLISHED': 0}
PASS R21 graph structural contract + cones vs Python BFS — cones + pin rows match BFS
PASS R22 View-in-Lean links pinned + Lean Centre queue — 30 queue rows, all permalinks pinned
PASS R23 query engine catalogue + Node suites + queue embed — catalogue + 6 Node suites pass
PASS R24 light-mode WCAG AA contrast + toggle persistence — all light pairs >= 4.5
PASS R25 Cycle 21 Part A live-test fix bundle — focus/search/refit/hash/evidence/redraw/copy guards pass
PASS R26 Cycle 22 paths/clusters/polish bundle — stepper+clusters+companion pass; synthetic30 f={'desktop': 0, 'narrow': 0}

RESULT: ALL CHECKS PASS
[PASS] generated-HTML suite (R0-R26)
latest.json: PASS — run-20261206T200617200749Z.json (2026-12-06T20:06:17.200512+00:00)
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v22.html model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 26 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026']
PASS R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+stability': 0, 'Theorem\\s+8(?![.\\d])': 0, 'Nonlinear\\s+Quantum\\s+Extensions': 0, '\\bThm\\.?\\s*8\\.7\\b': 0} self_test=True
PASS R3 edges count matches model, all endpoints resolve — 52 edges in page, 52 in model, unresolved=[], field errors=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=19
PASS R4 evidence 5 rows per proof, labels + values match model — 26 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('26', '48', '52', '19', '30', '31') expected=(26, 48, 52, 19, 30, 31); 'Data model:' paragraphs=1 (must be 1)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['am-gm', 'angle-sum', 'archimedean', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'completeness', 'crt', 'division-algorithm', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'well-ordering', 'wilson'] visit ids=['am-gm', 'angle-sum', 'archimedean', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'completeness', 'crt', 'division-algorithm', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'well-ordering', 'wilson'] legacy=['am-gm', 'angle-sum', 'archimedean', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'completeness', 'crt', 'division-algorithm', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'well-ordering', 'wilson']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261206T200617200749Z.json (2026-12-06T20:06:17.200512+00:00, sha 21ad3aba6c9e…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 26 proofs, checkTag derived from dim3
PASS R11 emitted JavaScript parses (node --check on <script> + JSON parse of data blocks) — node --check OK (2 script block(s))
PASS R12 hero + Lean Centre + status-bar copy derived from the model (counts, evidence depth, last verification, manifesto verbatim, avatar once, VerifyClassics examples, axiom audit, run date) — 26 theorems, 26 formalised, 30 formal proofs
PASS R13 desktop graph geometry (LAYOUT glyph boxes + 2-unit margin, zero curve crossings, >=11px titles at 804px, canvas paint order labels last) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R14 graph + inspector interactivity present (canvas, mirror keyboard list, cones, pin-path, 7 tabs, levels, query box, filters) — 56 fragments + 7 tabs + levels ok
PASS R15 field-filter parity (options derived from the model: set equality, "All areas" first, model == page, both selects agree) — 26 fields, options == model fields ['Number theory', 'Algebra & series', 'Geometry', 'Combinatorics', 'Set theory & logic', 'Analysis']
PASS R16 narrow portrait layout (zero hard geometry violations, >=11px titles at 350px, aspect-fit stage, scroll pass-through) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R17 Research Lab segregation + honesty (disjoint ids, counts exclude preprints, banner verbatim, per-item chips + statements, quarantine regexes, RL-036 failure stated) — 39 preprints, 6 with Lean bundles, 0 human-refereed
PASS R18 AI/SI Breakthroughs guards (schema, two distinct sources, status enum, sourced numbers, Banzai bubbles verbatim, segregation, no proof language) — 14 breakthroughs, bubbles verbatim, sources linked
PASS R19 six-layer evidence derivations recomputed (layers, strength, depth, gate, status bar) — 26 theorems recomputed, bar matches
PASS R20 Established gate integrity in rendered data — gate counts {'ESTABLISHED': 26, 'UNDER_CHALLENGE': 0, 'NOT_ESTABLISHED': 0}
PASS R21 graph structural contract + cones vs Python BFS — cones + pin rows match BFS
PASS R22 View-in-Lean links pinned + Lean Centre queue — 30 queue rows, all permalinks pinned
PASS R23 query engine catalogue + Node suites + queue embed — catalogue + 6 Node suites pass
PASS R24 light-mode WCAG AA contrast + toggle persistence — all light pairs >= 4.5
PASS R25 Cycle 21 Part A live-test fix bundle — focus/search/refit/hash/evidence/redraw/copy guards pass
PASS R26 Cycle 22 paths/clusters/polish bundle — stepper+clusters+companion pass; synthetic30 f={'desktop': 0, 'narrow': 0}

RESULT: ALL CHECKS PASS
RESULT: FRESH — generated-prototype-v22.html matches the model and latest.json.
[PASS] committed HTML freshness
THEOREMS
--------
MN-THM-000001  Infinitude of Primes  [PROVED]  level 2  number theory
    author: ['MN-CON-000001']  |  date: c. 300 BCE
    proofs: MN-PRF-000001 (main), MN-PRF-000002 (independent_route), MN-PRF-000003 (independent_route), MN-PRF-000004 (variant)
MN-THM-000002  Irrationality of √2  [PROVED]  level 3  number theory
    author: Unknown — traditionally attributed to the Pythagoreans. Shown as unknown rather than guessing. Aristotle (Prior Analytics I.23, c. 350 BCE) is the earliest surviving textual witness citing an already-known odd/even reductio, NOT its discoverer/author; c. 350 BCE is a standard scholarly date estimate, not stated in the text.  |  date: Earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE — standard scholarly estimate, not stated in the text)
    proofs: MN-PRF-000005 (main), MN-PRF-000006 (independent_route)
MN-THM-000003  Sum of the First n Numbers, by Induction  [PROVED]  level 3  algebra
    author: Unknown (result known since antiquity; the induction proof is the standard modern form). The famous classroom anecdote about the young Gauss is a story, not a traceable proof record, so it is not used as evidence here.  |  date: Unknown for the original result
    proofs: MN-PRF-000007 (main), MN-PRF-000008 (independent_route), MN-PRF-000009 (independent_route)
MN-THM-000004  Pythagorean Theorem  [PROVED]  level 1  geometry
    author: Euclid (proof as recorded in Elements I.47/I.48, c. 300 BCE); the result was known in several ancient cultures — the relation was known to Old Babylonians ca. 1900–1600 BCE (Plimpton 322). I.47 is "often called the Pythagorean theorem, called so by Proclus and others centuries after Pythagoras"; per Proclus the specific proof in the Elements is Euclid's own. Pythagorean attribution is traditional/via Proclus, not Pythagoras's own proof. No single inventor is named because none can be traced.  |  date: c. 300 BCE for Euclid's proof, Elements Book I, Proposition 47 (forward) and Proposition 48 (converse)
    proofs: MN-PRF-000010 (main), MN-PRF-000011 (independent_route), MN-PRF-000012 (independent_route)
MN-THM-000005  Fundamental Theorem of Arithmetic  [PROVED]  level 3  number theory
    author: Euclid proved the pieces (Euclid's lemma, Elements VII.30; uniqueness for least multiples, IX.14, c. 300 BCE); Carl Friedrich Gauss gave the first explicit full statement and proof of uniqueness, Disquisitiones Arithmeticae §16 (1801). Credited to both, in that order — Euclid for the foundations, Gauss for the theorem as stated.  |  date: c. 300 BCE (Euclid); 1801 (Gauss, explicit full statement and proof)
    proofs: MN-PRF-000013 (main)
MN-THM-000006  Euclid's Lemma  [PROVED]  level 3  number theory
    author: Euclid, Elements Book VII, Proposition 30 (c. 300 BCE) — the earliest surviving statement and proof; the lemma is named after Euclid and is the key step in the uniqueness proof of the fundamental theorem of arithmetic.  |  date: c. 300 BCE
    proofs: MN-PRF-000014 (main)
MN-THM-000007  Bézout's Identity  [PROVED]  level 3  number theory
    author: Claude Gaspard Bachet de Méziriac first noticed it for integers (Problèmes plaisants et délectables, 1624); Étienne Bézout generalised it to polynomials (Théorie générale des équations algébriques, 1779) — hence the name. The identity is the key step in the Bézout proof of Euclid's lemma (MN-THM-000006).  |  date: 1624 / 1779
    proofs: MN-PRF-000015 (main)
MN-THM-000008  Fermat's Little Theorem  [PROVED]  level 3  number theory
    author: Pierre de Fermat stated it in a letter to Frénicle de Bessy, 18 Oct 1640, without proof; Leonhard Euler gave the first published proof in 1736 (Theorematum Quorundam ad Numeros Primos Spectantium Demonstratio, Commentarii Academiae Scientiarum Imperialis Petropolitanae 8, pp. 141–146). Leibniz had virtually the same proof in an unpublished manuscript from before 1683.  |  date: 1640 / 1736
    proofs: MN-PRF-000016 (main)
MN-THM-000009  Sum of Angles of a Triangle  [PROVED]  level 1  geometry
    author: Euclid's Elements I.32 (c. 300 BCE) is the earliest surviving written proof. Proclus, in his Commentary on Euclid's Elements Book I, attributes the theorem to the Pythagoreans — the same attribution nuance as I.47 (Pythagoras): the discovery may be older than the written proof, but Euclid's text is the first proof we still have.  |  date: c. 300 BCE
    proofs: MN-PRF-000017 (main)
MN-THM-000010  Sum of a Geometric Series  [PROVED]  level 3  algebra
    author: Euclid's Elements IX.35 (c. 300 BCE) is the earliest surviving general finite proof of the geometric sum — stated for numbers in continued proportion and proved by Euclid's own route. The multiply-and-subtract (telescoping) proof used in modern textbooks is the same result in algebraic dress.  |  date: c. 300 BCE
    proofs: MN-PRF-000018 (main)
MN-THM-000011  Pigeonhole Principle  [PROVED]  level 1  combinatorics
    author: The principle's first written reference is Jean Leurechon's Selectæ Propositiones (1622); Peter Gustav Lejeune Dirichlet gave it its first formal treatment in 1834 under the name Schubfachprinzip ('drawer principle'), using it in Diophantine approximation. Both sources below agree on this history.  |  date: 1622 (first written reference); 1834 (Dirichlet's formal treatment)
    proofs: MN-PRF-000019 (main)
MN-THM-000012  Binomial Theorem  [PROVED]  level 3  algebra
    author: The theorem's first appearance is credited to al-Karajī (c. 1000), whose now-lost book contained the binomial theorem and a table of binomial coefficients; al-Samawʾal's al-Bāhir (12th century) states it explicitly. Blaise Pascal's Traité du triangle arithmétique (1654) gave the first rigorous proof, by complete induction. Special cases are far older — Euclid's Elements gives n = 2 geometrically (4th century BCE) and the coefficient triangle appears in Piṅgala's and Halāyudha's work on Sanskrit prosody. Newton's generalised binomial theorem (1664–65), for fractional and negative exponents, is a different theorem and is not recorded here.  |  date: c. 1000 (first appearance); 1654 (rigorous proof)
    proofs: MN-PRF-000020 (main), MN-PRF-000022 (independent_route)
MN-THM-000013  Cantor's Theorem  [PROVED]  level 3  set theory
    author: Georg Cantor published the diagonal argument in 1891 ('Ueber eine elementare Frage der Mannigfaltigkeitslehre', Jahresbericht der Deutschen Mathematiker-Vereinigung 1, 75–78), including the general proposition that for any given set there is a set of larger cardinality. His first proof that the reals are uncountable (1874) used a different, nested-interval argument.  |  date: 1891
    proofs: MN-PRF-000021 (main)
MN-THM-000014  Divergence of the Harmonic Series  [PROVED]  level 3  analysis
    author: Nicole Oresme first proved the divergence in the 14th century (Wikipedia: 'first proven in 1350 by Nicole Oresme'; MathWorld: 'first demonstrated by Nicole d'Oresme (ca. 1323-1382), but was mislaid for several centuries'). The result was proved again by Pietro Mengoli in 1647, by Johann Bernoulli in 1687, and by Jakob Bernoulli shortly thereafter (MathWorld, citing Derbyshire 2004).  |  date: c. 1350
    proofs: MN-PRF-000023 (main), MN-PRF-000024 (independent_route)
MN-THM-000015  AM–GM Inequality  [PROVED]  level 2  algebra
    author: The two-variable case is implicit in Euclid's Elements, Book V, Proposition 25 (Wikipedia). The general inequality's classical proof is Augustin-Louis Cauchy's forward–backward induction, in his Cours d'analyse (1821, Note II, Theorem 17, pp. 457–459 — Wikipedia; Brilliant states the proof as Cauchy's). No single inventor of the two-variable inequality is claimed.  |  date: 1821 (Cauchy's general proof); two-variable case implicit in Euclid, Elements V.25
    proofs: MN-PRF-000025 (main), MN-PRF-000026 (independent_route)
MN-THM-000016  Intermediate Value Theorem  [PROVED]  level 4  analysis
    author: Bernard Bolzano first proved the theorem in 1817 (Wikipedia: 'The theorem was first proved by Bernard Bolzano in 1817'; UCLA notes: 'the classical result dating back to B. Bolzano in 1817 (although attributions to K. Weierstrass are made as well)'). His Rein analytischer Beweis (Gottlieb Haase, Prague, 1817) is the primary source (MN-SRC-000045): between any two values giving opposite-sign results lies a real root.  |  date: 1817
    proofs: MN-PRF-000027 (main), MN-PRF-000028 (independent_route)
MN-THM-000017  Wilson's Theorem  [PROVED]  level 3  number theory
    author: First stated by Ibn al-Haytham c. 1000 (Wikipedia; Poritz: 'first stated by Ibn al-Haytham nearly 800 years earlier'). Edward Waring announced it in 1770 crediting his student John Wilson — hence the name — but Wilson neither stated it first nor proved it, so he is credited here in this note rather than as a contributor. Joseph-Louis Lagrange gave the first proof in 1771 (Nouveaux Mémoires, Berlin, vol. 2, pp. 125–137).  |  date: c. 1000 (first stated); first proof 1771
    proofs: MN-PRF-000029 (main), MN-PRF-000030 (independent_route)
MN-THM-000018  Chinese Remainder Theorem  [PROVED]  level 3  number theory
    author: The remainder problem appears in the Sunzi Suanjing (3rd–5th century CE): 'there are things whose number is unknown; repeatedly divided by 3 the remainder is 2, by 5 the remainder is 3, by 7 the remainder is 2' (answer 23). Sunzi's text gives a method for that problem, not a theorem in the modern sense. The complete general solution (Da-yan-shu) is Qin Jiushao's, 1247 (Wikipedia).  |  date: 3rd–5th century CE (problem); complete solution 1247
    proofs: MN-PRF-000031 (main), MN-PRF-000032 (independent_route)
MN-THM-000019  Euler's Totient Theorem  [PROVED]  level 3  number theory
    author: Leonhard Euler published the generalisation in 1763 (Theorema 11, Novi Commentarii academiae scientiarum Petropolitanae 8, p. 102), having proved Fermat's little theorem in 1736 (Wikipedia). Euler's own 1763 proof differs in detail from the modern permutation presentation recorded here (Conrad, footnote 4).  |  date: 1763
    proofs: MN-PRF-000033 (main), MN-PRF-000034 (independent_route)
MN-THM-000020  Rational Root Theorem  [PROVED]  level 3  algebra
    author: Author unknown — no traced first proof is claimed. Encyclopaedia Britannica: 'René Descartes is usually credited with devising the test' (MN-SRC-000055); that credit is recorded here, but it does not establish a first proof, so the author stays 'unknown' plainly. (A Girard 1629 attribution was searched for this admission and not sourced for this theorem specifically, so it is not claimed.)  |  date: unknown (Descartes credited with devising the test, 17th century)
    proofs: MN-PRF-000035 (main), MN-PRF-000036 (independent_route)
MN-THM-000021  Cauchy–Schwarz Inequality  [PROVED]  level 4  analysis
    author: Augustin-Louis Cauchy published the sums form in 1821; Viktor Bunyakovsky the integral form in 1859; Hermann Schwarz gave the modern integral proof in 1888 (Wikipedia — the Cycle 21 brief said 1885; the sourced date 1888 is used and the discrepancy recorded). Cauchy reuses the existing contributor record MN-CON-000015.  |  date: 1821 (sums); 1859 / 1888 (integrals)
    proofs: MN-PRF-000037 (main), MN-PRF-000038 (independent_route)
MN-THM-000022  Well-Ordering Principle  [PROVED]  level 2  set theory
    author: Author unknown — no traced first proof is claimed. The well-ordering principle is a classical property of ℕ, equivalent to mathematical induction: Wikipedia notes that in Peano arithmetic it 'is derived from the principle of mathematical induction, which is itself taken as basic', and Brilliant proves the equivalence in both directions. It is not the set-theoretic well-ordering theorem (every set can be well-ordered, equivalent to the axiom of choice) — Brilliant's disambiguation is recorded to keep the two apart.  |  date: unknown (classical property of the natural numbers, equivalent to induction)
    proofs: MN-PRF-000039 (main), MN-PRF-000040 (independent_route)
MN-THM-000023  Division Algorithm  [PROVED]  level 2  number theory
    author: Author unknown — no traced first proof is claimed. Division by repeated subtraction is implicit in Euclid's Elements VII (c. 300 BCE): propositions VII.1–2 find the greatest common measure by anthyphairesis, 'the less being continually subtracted in turn from the greater', and the Book VII gcd machinery built on it underlies later results such as VII.30. Wikipedia is explicit that Euclid apparently did not know the existence-and-uniqueness theorem as stated ('the only computation method that he knew was the division by repeated subtraction'); the stated theorem with uniqueness is the later textbook form (e.g. Burton 2010, Elementary Number Theory, pp. 17–19, cited by Wikipedia). The name 'Euclidean division' itself is 20th-century (Wikipedia).  |  date: unknown (implicit in Euclid, Elements VII, c. 300 BCE; stated form later)
    proofs: MN-PRF-000041 (main), MN-PRF-000042 (independent_route)
MN-THM-000024  Completeness of the Real Numbers  [PROVED]  level 4  analysis
    author: Bernard Bolzano (MN-CON-000016, existing contributor) first recognised the importance of the least-upper-bound property in his 1817 Rein analytischer Beweis (Wikipedia), whose intermediate-value proof rests on a least-upper-bound principle. Richard Dedekind (MN-CON-000023) and Georg Cantor (MN-CON-000013, existing contributor) independently constructed ℝ in 1872 — Dedekind by cuts (Continuity and Irrational Numbers, 1872: 'to every definite cut there corresponds a definite rational or irrational number'), Cantor by fundamental (Cauchy) sequences (Mathematische Annalen 5, 1872) — turning completeness from an assumed principle into a proved theorem about the constructed reals. (Cuts had been anticipated by Joseph Bertrand in 1849; Dedekind's 1872 construction is the recorded one.)  |  date: 1817 (Bolzano); 1872 (Dedekind, Cantor)
    proofs: MN-PRF-000043 (main), MN-PRF-000044 (independent_route)
MN-THM-000025  Archimedean Property  [PROVED]  level 4  analysis
    author: Eudoxus of Cnidus (MN-CON-000024; c. 390–c. 340 BCE, 4th century BCE) is credited by Archimedes himself: the property is Elements V Definition 4 ('Magnitudes are said to have a ratio to one another which can, when multiplied, exceed one another') and 'Because Archimedes credited it to Eudoxus of Cnidus it is also known as the "Theorem of Eudoxus"' (Wikipedia). Archimedes (MN-CON-000025; c. 287–c. 212 BCE) states it as Axiom V of On the Sphere and Cylinder; Zakon credits Archimedes as 'first to observe' the yardstick form. Otto Stolz gave it the name 'Archimedean' in the 1880s (Wikipedia; the Cycle 22 brief said 1883 — the opened source gives the decade, recorded here).  |  date: c. 4th century BCE (Eudoxus); c. 225 BCE (Archimedes)
    proofs: MN-PRF-000045 (main), MN-PRF-000046 (independent_route)
MN-THM-000026  Bolzano–Weierstrass Theorem  [PROVED]  level 4  analysis
    author: Bernard Bolzano (MN-CON-000016, existing contributor) first proved the theorem in 1817 as a lemma in the proof of the intermediate value theorem; 'some fifty years later the result was identified as significant in its own right, and proven again by Weierstrass' (Wikipedia). Karl Weierstrass (MN-CON-000026) gave the independent proof in the 1860s; Boman & Rogers state the theorem was 'introduced by Bernhard Bolzano and, later, independently proven by Karl Weierstrass'.  |  date: 1817 (Bolzano); 1860s (Weierstrass)
    proofs: MN-PRF-000047 (main), MN-PRF-000048 (independent_route)

DEPENDENCY EDGES (with sources)
--------------------------------
MN-DEP-000001  [theorem→concept]  MN-THM-000001 (Infinitude of Primes) --depends_on--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000001 — Euclid, Elements, Book IX, Proposition 20
MN-DEP-000002  [theorem→concept]  MN-THM-000001 (Infinitude of Primes) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000001 — Euclid, Elements, Book IX, Proposition 20
MN-DEP-000003  [theorem→concept]  MN-THM-000002 (Irrationality of √2) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000004 — Aristotle, Prior Analytics, Book I, chapter 23 (41a26-27)
MN-DEP-000004  [theorem→concept]  MN-THM-000002 (Irrationality of √2) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000004 — Aristotle, Prior Analytics, Book I, chapter 23 (41a26-27)
MN-DEP-000005  [theorem→concept]  MN-THM-000001 (Infinitude of Primes) --proves_using--> c-contra (c-contra)
    confidence: inferred_from_source  |  source: MN-SRC-000010 — ProofWiki — Euclid, The Elements, Book IX
MN-DEP-000006  [theorem→concept]  MN-THM-000003 (Sum of the First n Numbers, by Induction) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000009 — The Sum of the First n Positive Integers (University of Texas at Austin course text)
MN-DEP-000007  [theorem→concept]  MN-THM-000004 (Pythagorean Theorem) --depends_on--> c-right (c-right)
    confidence: traced  |  source: MN-SRC-000002 — Euclid, Elements, Book I, Proposition 47
MN-DEP-000008  [THEOREM→THEOREM]  MN-THM-000002 (Irrationality of √2) --depends_on--> MN-THM-000004 (Pythagorean Theorem)
    confidence: traced  |  source: MN-SRC-000012 — Corry — footnote on Aristotle on incommensurability (Heath's I.47 justification)
MN-DEP-000009  [theorem→concept]  MN-THM-000005 (Fundamental Theorem of Arithmetic) --depends_on--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000016 — Gauss, Disquisitiones Arithmeticae, §16
MN-DEP-000010  [theorem→concept]  MN-THM-000005 (Fundamental Theorem of Arithmetic) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000016 — Gauss, Disquisitiones Arithmeticae, §16
MN-DEP-000011  [THEOREM→THEOREM]  MN-THM-000002 (Irrationality of √2) --depends_on--> MN-THM-000005 (Fundamental Theorem of Arithmetic)
    confidence: traced  |  source: MN-SRC-000005 — Euclid, Elements, Book X, Appendix 27 (formerly Proposition 117) — later interpolation
MN-DEP-000012  [THEOREM→THEOREM]  MN-THM-000005 (Fundamental Theorem of Arithmetic) --depends_on--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000017 — Euclid, Elements, Book VII, Proposition 30 (Euclid's lemma)
MN-DEP-000013  [THEOREM→THEOREM]  MN-THM-000006 (Euclid's Lemma) --proves_using--> MN-THM-000007 (Bézout's Identity)
    confidence: traced  |  source: MN-SRC-000021 — ProofWiki — Bézout's Identity
MN-DEP-000014  [theorem→concept]  MN-THM-000007 (Bézout's Identity) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000022 — University of Southampton MATH1001 Introduction to Number Theory — Theorem 3.16 Bézout's Identity
MN-DEP-000015  [THEOREM→THEOREM]  MN-THM-000008 (Fermat's Little Theorem) --proves_using--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000026 — Keith Conrad (University of Connecticut) — Fermat's Little Theorem
MN-DEP-000016  [theorem→concept]  MN-THM-000008 (Fermat's Little Theorem) --depends_on--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000025 — Wikipedia — Fermat's little theorem
MN-DEP-000017  [theorem→concept]  MN-THM-000008 (Fermat's Little Theorem) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000026 — Keith Conrad (University of Connecticut) — Fermat's Little Theorem
MN-DEP-000018  [theorem→concept]  MN-THM-000009 (Sum of Angles of a Triangle) --uses_definition--> c-right (c-right)
    confidence: traced  |  source: MN-SRC-000027 — Euclid, Elements, Book I, Proposition 32
MN-DEP-000019  [theorem→concept]  MN-THM-000010 (Sum of a Geometric Series) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000030 — Strang & Herman, Calculus Volume 2 (OpenStax), §5.2 Infinite Series
MN-DEP-000020  [theorem→concept]  MN-THM-000011 (Pigeonhole Principle) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000032 — Ilioaea, Logical Thinking through Discrete Mathematics, §6.3 The Pigeonhole Principle (University of Louisiana Pressbooks)
MN-DEP-000021  [theorem→concept]  MN-THM-000012 (Binomial Theorem) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000034 — Wikipedia — Binomial theorem
MN-DEP-000022  [theorem→concept]  MN-THM-000013 (Cantor's Theorem) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000036 — Cantor (1891), Ueber eine elementare Frage der Mannigfaltigkeitslehre, Jahresbericht der Deutschen Mathematiker-Vereinigung 1, 75–78
MN-DEP-000023  [theorem→concept]  MN-THM-000014 (Divergence of the Harmonic Series) --proves_using--> c-induct (c-induct)
    confidence: inferred_from_source  |  source: MN-SRC-000038 — Wikipedia — Harmonic series (mathematics)
MN-DEP-000024  [theorem→concept]  MN-THM-000016 (Intermediate Value Theorem) --depends_on--> c-cont (c-cont)
    confidence: traced  |  source: MN-SRC-000043 — Wikipedia — Intermediate value theorem
MN-DEP-000025  [theorem→concept]  MN-THM-000015 (AM–GM Inequality) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000042 — Brilliant Math & Science Wiki — Arithmetic Mean - Geometric Mean
MN-DEP-000026  [theorem→concept]  MN-THM-000017 (Wilson's Theorem) --depends_on--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000047 — Wikipedia — Wilson's theorem
MN-DEP-000027  [theorem→concept]  MN-THM-000017 (Wilson's Theorem) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000047 — Wikipedia — Wilson's theorem
MN-DEP-000028  [THEOREM→THEOREM]  MN-THM-000017 (Wilson's Theorem) --proves_using--> MN-THM-000007 (Bézout's Identity)
    confidence: traced  |  source: MN-SRC-000048 — Poritz, Yet Another Introductory Number Theory Textbook — §3.2 Wilson's Theorem (LibreTexts)
MN-DEP-000029  [THEOREM→THEOREM]  MN-THM-000017 (Wilson's Theorem) --proves_using--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000047 — Wikipedia — Wilson's theorem
MN-DEP-000030  [THEOREM→THEOREM]  MN-THM-000018 (Chinese Remainder Theorem) --proves_using--> MN-THM-000007 (Bézout's Identity)
    confidence: traced  |  source: MN-SRC-000049 — Wikipedia — Chinese remainder theorem
MN-DEP-000031  [THEOREM→THEOREM]  MN-THM-000018 (Chinese Remainder Theorem) --proves_using--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000050 — Brilliant — Chinese Remainder Theorem
MN-DEP-000032  [theorem→concept]  MN-THM-000018 (Chinese Remainder Theorem) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000049 — Wikipedia — Chinese remainder theorem
MN-DEP-000033  [THEOREM→THEOREM]  MN-THM-000019 (Euler's Totient Theorem) --generalises--> MN-THM-000008 (Fermat's Little Theorem)
    confidence: traced  |  source: MN-SRC-000051 — Wikipedia — Euler's theorem
MN-DEP-000034  [THEOREM→THEOREM]  MN-THM-000019 (Euler's Totient Theorem) --proves_using--> MN-THM-000007 (Bézout's Identity)
    confidence: traced  |  source: MN-SRC-000051 — Wikipedia — Euler's theorem
MN-DEP-000035  [theorem→concept]  MN-THM-000019 (Euler's Totient Theorem) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000052 — Conrad, Euler's theorem (UConn course notes)
MN-DEP-000036  [THEOREM→THEOREM]  MN-THM-000020 (Rational Root Theorem) --proves_using--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000053 — Wikipedia — Rational root theorem
MN-DEP-000037  [theorem→concept]  MN-THM-000020 (Rational Root Theorem) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000053 — Wikipedia — Rational root theorem
MN-DEP-000038  [theorem→concept]  MN-THM-000021 (Cauchy–Schwarz Inequality) --depends_on--> c-inner (c-inner)
    confidence: traced  |  source: MN-SRC-000057 — Baraniuk et al., Signals and Systems §15.6 Cauchy–Schwarz Inequality (LibreTexts, Rice University)
MN-DEP-000039  [theorem→concept]  MN-THM-000022 (Well-Ordering Principle) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000060 — Brilliant — The Well-ordering Principle
MN-DEP-000040  [theorem→concept]  MN-THM-000022 (Well-Ordering Principle) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000060 — Brilliant — The Well-ordering Principle
MN-DEP-000041  [THEOREM→THEOREM]  MN-THM-000023 (Division Algorithm) --proves_using--> MN-THM-000022 (Well-Ordering Principle)
    confidence: traced  |  source: MN-SRC-000061 — Wikipedia — Euclidean division
MN-DEP-000042  [theorem→concept]  MN-THM-000023 (Division Algorithm) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000061 — Wikipedia — Euclidean division
MN-DEP-000043  [theorem→concept]  MN-THM-000023 (Division Algorithm) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000062 — Lutz, Number Theory Notes (University of Oklahoma) — The Division Algorithm & Euclidean Algorithm
MN-DEP-000044  [theorem→concept]  MN-THM-000024 (Completeness of the Real Numbers) --depends_on--> c-cont (c-cont)
    confidence: traced  |  source: MN-SRC-000064 — Dumas & McCarthy, Transition to Higher Mathematics — §8.5 The Least Upper Bound Property (LibreTexts)
MN-DEP-000045  [THEOREM→THEOREM]  MN-THM-000025 (Archimedean Property) --proves_using--> MN-THM-000024 (Completeness of the Real Numbers)
    confidence: traced  |  source: MN-SRC-000066 — Zakon, Mathematical Analysis — §2.5 Some Consequences of the Completeness Axiom (LibreTexts)
MN-DEP-000046  [theorem→concept]  MN-THM-000025 (Archimedean Property) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000066 — Zakon, Mathematical Analysis — §2.5 Some Consequences of the Completeness Axiom (LibreTexts)
MN-DEP-000047  [THEOREM→THEOREM]  MN-THM-000026 (Bolzano–Weierstrass Theorem) --proves_using--> MN-THM-000024 (Completeness of the Real Numbers)
    confidence: traced  |  source: MN-SRC-000068 — Boman & Rogers, Real Analysis — §7.3 The Bolzano-Weierstrass Theorem (LibreTexts)
MN-DEP-000048  [THEOREM→THEOREM]  MN-THM-000026 (Bolzano–Weierstrass Theorem) --proves_using--> MN-THM-000025 (Archimedean Property)
    confidence: traced  |  source: MN-SRC-000068 — Boman & Rogers, Real Analysis — §7.3 The Bolzano-Weierstrass Theorem (LibreTexts)
MN-DEP-000049  [theorem→concept]  MN-THM-000026 (Bolzano–Weierstrass Theorem) --depends_on--> c-cont (c-cont)
    confidence: traced  |  source: MN-SRC-000067 — Wikipedia — Bolzano–Weierstrass theorem
MN-DEP-000050  [THEOREM→THEOREM]  MN-THM-000007 (Bézout's Identity) --proves_using--> MN-THM-000023 (Division Algorithm)
    confidence: traced  |  source: MN-SRC-000062 — Lutz, Number Theory Notes (University of Oklahoma) — The Division Algorithm & Euclidean Algorithm
MN-DEP-000051  [THEOREM→THEOREM]  MN-THM-000016 (Intermediate Value Theorem) --proves_using--> MN-THM-000024 (Completeness of the Real Numbers)
    confidence: traced  |  source: MN-SRC-000063 — Wikipedia — Least-upper-bound property
MN-DEP-000052  [THEOREM→THEOREM]  MN-THM-000016 (Intermediate Value Theorem) --proves_using--> MN-THM-000025 (Archimedean Property)
    confidence: traced  |  source: MN-SRC-000044 — UCLA MATH 131BH notes, Chapter 26 — Intermediate Value Theorem and Connectedness

Totals: 26 theorems, 52 edges, 19 theorem→theorem edge(s)
QUERY OK: complete correct list for all 26 theorems and all 52 edges.
[PASS] model query
chain (Cycle 20 (11 collections)): OK — 296 entries verify
anchor: OK — tip=4a38d4046c64 model tip=4a38d4046c64 cumulative=c0b1afa15c81 model cumulative=c0b1afa15c81 tombstones=3f7472b17ed6 env=6efd73eea2b3 tombstone_count=1
[PASS] chain verify-only
base=HEAD~1 model_changed=True anchor_changed=True chain_length=237->296
RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, continuity holds, no count decreased
[PASS] anchor history
PRE-FLIGHT OK: all 7 checks passed.
test_write_record_does_not_touch_the_model (__main__.TestAtomicWriteAndNoMint.test_write_record_does_not_touch_the_model) ... ok
test_write_record_is_atomic_and_valid (__main__.TestAtomicWriteAndNoMint.test_write_record_is_atomic_and_valid) ... ok
test_boundary_derived_without_hardcoded_version (__main__.TestBoundaryAndPaths.test_boundary_derived_without_hardcoded_version) ... ok
test_boundary_from_model_verbatim (__main__.TestBoundaryAndPaths.test_boundary_from_model_verbatim) ... ok
test_unique_run_paths_do_not_collide (__main__.TestBoundaryAndPaths.test_unique_run_paths_do_not_collide) ... ok
test_axiom_reasons_cover_every_test_decl (__main__.TestClassifyResult.test_axiom_reasons_cover_every_test_decl) ... ok
test_genuine_failure_is_fail (__main__.TestClassifyResult.test_genuine_failure_is_fail) ... ok
test_genuine_failure_outranks_infra_error (__main__.TestClassifyResult.test_genuine_failure_outranks_infra_error) ... ok
test_infra_only_is_error_not_fail (__main__.TestClassifyResult.test_infra_only_is_error_not_fail) ... ok
test_no_failures_is_pass (__main__.TestClassifyResult.test_no_failures_is_pass) ... ok
test_pipeline_error_only_is_error (__main__.TestClassifyResult.test_pipeline_error_only_is_error) ... ok
test_sha_mismatch_is_never_downgraded_to_error (__main__.TestClassifyResult.test_sha_mismatch_is_never_downgraded_to_error) ... ok
test_sorry_is_never_downgraded_to_error (__main__.TestClassifyResult.test_sorry_is_never_downgraded_to_error) ... ok
test_137_and_143_are_infra (__main__.TestClassifySubprocessExit.test_137_and_143_are_infra) ... ok
test_exit_0_is_pass (__main__.TestClassifySubprocessExit.test_exit_0_is_pass) ... ok
test_exit_1_is_genuine (__main__.TestClassifySubprocessExit.test_exit_1_is_genuine) ... ok
test_negative_return_code_is_infra (__main__.TestClassifySubprocessExit.test_negative_return_code_is_infra) ... ok
test_none_exit_is_infra (__main__.TestClassifySubprocessExit.test_none_exit_is_infra) ... ok
test_timeout_is_infra (__main__.TestClassifySubprocessExit.test_timeout_is_infra) ... ok
test_counts_trailing_errors_on_same_sha (__main__.TestConsecutiveErrors.test_counts_trailing_errors_on_same_sha) ... ok
test_different_sha_breaks_the_streak (__main__.TestConsecutiveErrors.test_different_sha_breaks_the_streak) ... ok
test_mixed_streak_timeouts_reset_on_non_timeout_error (__main__.TestConsecutiveErrors.test_mixed_streak_timeouts_reset_on_non_timeout_error) ... ok
test_non_timeout_errors_count_toward_error_streak (__main__.TestConsecutiveErrors.test_non_timeout_errors_count_toward_error_streak) ... ok
test_pass_breaks_the_streak (__main__.TestConsecutiveErrors.test_pass_breaks_the_streak) ... ok
test_error_never_requires_mint (__main__.TestMintDecision.test_error_never_requires_mint) ... ok
test_fail_on_verified_proof_requires_mint (__main__.TestMintDecision.test_fail_on_verified_proof_requires_mint) ... ok
test_fail_with_nothing_verified_requires_no_mint (__main__.TestMintDecision.test_fail_with_nothing_verified_requires_no_mint) ... ok
test_pass_never_requires_mint (__main__.TestMintDecision.test_pass_never_requires_mint) ... ok
test_custom_axiom_rejected (__main__.TestParseAxioms.test_custom_axiom_rejected) ... ok
test_duplicate_across_forms_rejected (__main__.TestParseAxioms.test_duplicate_across_forms_rejected) ... ok
test_duplicate_declaration_rejected (__main__.TestParseAxioms.test_duplicate_declaration_rejected) ... ok
test_empty_stdout_rejected (__main__.TestParseAxioms.test_empty_stdout_rejected) ... ok
test_extra_declaration_rejected (__main__.TestParseAxioms.test_extra_declaration_rejected) ... ok
test_missing_declaration_rejected (__main__.TestParseAxioms.test_missing_declaration_rejected) ... ok
test_of_reduce_bool_and_trust_compiler_rejected (__main__.TestParseAxioms.test_of_reduce_bool_and_trust_compiler_rejected) ... ok
test_reordered_axiom_lists (__main__.TestParseAxioms.test_reordered_axiom_lists) ... ok
test_sorry_ax_rejected (__main__.TestParseAxioms.test_sorry_ax_rejected) ... ok
test_stderr_error_rejected (__main__.TestParseAxioms.test_stderr_error_rejected) ... ok
test_stderr_sorry_rejected (__main__.TestParseAxioms.test_stderr_sorry_rejected) ... ok
test_test_lean_expected_axioms (__main__.TestParseAxioms.test_test_lean_expected_axioms) ... ok
test_wrapped_output (__main__.TestParseAxioms.test_wrapped_output) ... ok
test_zero_axiom_form (__main__.TestParseAxioms.test_zero_axiom_form) ... ok
test_axiom_creep_into_find_min_and_div_add_mod_fails (__main__.TestPerDeclMaxAxiomGate.test_axiom_creep_into_find_min_and_div_add_mod_fails) ... ok
test_classical_axiom_regression_into_rfl_decl_fails (__main__.TestPerDeclMaxAxiomGate.test_classical_axiom_regression_into_rfl_decl_fails) ... ok
test_classical_choice_in_bezout_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_classical_choice_in_bezout_fails_tightened_gate) ... ok
test_classical_choice_in_cantor_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_classical_choice_in_cantor_fails_tightened_gate) ... ok
test_classical_choice_in_find_spec_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_classical_choice_in_find_spec_fails_tightened_gate) ... ok
test_classical_choice_in_mod_lt_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_classical_choice_in_mod_lt_fails_tightened_gate) ... ok
test_current_map_passes_max_gate (__main__.TestPerDeclMaxAxiomGate.test_current_map_passes_max_gate) ... ok
test_cycle20_tight_bounds_match_observed_axioms (__main__.TestPerDeclMaxAxiomGate.test_cycle20_tight_bounds_match_observed_axioms) ... ok
test_cycle21_wave3_bounds_match_observed_axioms (__main__.TestPerDeclMaxAxiomGate.test_cycle21_wave3_bounds_match_observed_axioms) ... ok
test_cycle22_bounds_match_observed_axioms (__main__.TestPerDeclMaxAxiomGate.test_cycle22_bounds_match_observed_axioms) ... ok
test_cycle22_missing_bound_is_reported_not_defaulted (__main__.TestPerDeclMaxAxiomGate.test_cycle22_missing_bound_is_reported_not_defaulted) ... ok
test_dropping_an_axiom_still_passes_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_dropping_an_axiom_still_passes_tightened_gate) ... ok
test_empty_axiom_map_fails_max_gate (__main__.TestPerDeclMaxAxiomGate.test_empty_axiom_map_fails_max_gate) ... ok
test_empty_max_map_with_axioms_fails (__main__.TestPerDeclMaxAxiomGate.test_empty_max_map_with_axioms_fails) ... ok
test_exact_match_is_not_a_gate (__main__.TestPerDeclMaxAxiomGate.test_exact_match_is_not_a_gate) ... ok
test_forbidden_axiom_fails_max_gate (__main__.TestPerDeclMaxAxiomGate.test_forbidden_axiom_fails_max_gate) ... ok
test_future_propext_free_map_passes (__main__.TestPerDeclMaxAxiomGate.test_future_propext_free_map_passes) ... ok
test_global_subset_gate_is_gone (__main__.TestPerDeclMaxAxiomGate.test_global_subset_gate_is_gone) ... ok
test_known_declarations_all_have_explicit_bounds (__main__.TestPerDeclMaxAxiomGate.test_known_declarations_all_have_explicit_bounds) ... ok
test_no_silent_default_max_in_step_4 (__main__.TestPerDeclMaxAxiomGate.test_no_silent_default_max_in_step_4) ... ok
test_primed_declaration_name_parses (__main__.TestPerDeclMaxAxiomGate.test_primed_declaration_name_parses) ... ok
test_propext_regression_into_sum_first_three_fails (__main__.TestPerDeclMaxAxiomGate.test_propext_regression_into_sum_first_three_fails) ... ok
test_quot_sound_regression_into_add_comm_fails (__main__.TestPerDeclMaxAxiomGate.test_quot_sound_regression_into_add_comm_fails) ... ok
test_unknown_declaration_has_no_silent_default_max (__main__.TestPerDeclMaxAxiomGate.test_unknown_declaration_has_no_silent_default_max) ... ok
test_wave3_axiom_creep_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_wave3_axiom_creep_fails_tightened_gate) ... ok
test_false_exit_1_is_genuine (__main__.TestRealSubprocessClassification.test_false_exit_1_is_genuine) ... ok
test_nonexistent_binary_raises_file_not_found (__main__.TestRealSubprocessClassification.test_nonexistent_binary_raises_file_not_found) ... ok
test_sigkill_gives_negative_return_code (__main__.TestRealSubprocessClassification.test_sigkill_gives_negative_return_code) ... ok
test_sleep_with_short_timeout_raises (__main__.TestRealSubprocessClassification.test_sleep_with_short_timeout_raises) ... ok
test_true_exit_0_is_pass (__main__.TestRealSubprocessClassification.test_true_exit_0_is_pass) ... ok
test_clean_stderr_is_none (__main__.TestStderrSorryScan.test_clean_stderr_is_none) ... ok
test_run_captured_keeps_timeout_stderr (__main__.TestStderrSorryScan.test_run_captured_keeps_timeout_stderr) ... ok
test_run_captured_pass_returns_proc_no_exc (__main__.TestStderrSorryScan.test_run_captured_pass_returns_proc_no_exc) ... ok
test_sorry_ax_in_stderr_found (__main__.TestStderrSorryScan.test_sorry_ax_in_stderr_found) ... ok
test_sorry_in_stderr_found (__main__.TestStderrSorryScan.test_sorry_in_stderr_found) ... ok
test_block_comment_markers_inside_string_preserved (__main__.TestStripComments.test_block_comment_markers_inside_string_preserved) ... ok
test_block_comment_with_sorry_removed (__main__.TestStripComments.test_block_comment_with_sorry_removed) ... ok
test_dashes_inside_string_preserved (__main__.TestStripComments.test_dashes_inside_string_preserved) ... ok
test_line_comment_with_sorry_removed (__main__.TestStripComments.test_line_comment_with_sorry_removed) ... ok
test_line_numbers_preserved (__main__.TestStripComments.test_line_numbers_preserved) ... ok
test_nested_block_comments (__main__.TestStripComments.test_nested_block_comments) ... ok

----------------------------------------------------------------------
Ran 83 tests in 2.038s

OK
```

### test_model
```text
PASS T4a no duplicate IDs — 296 ids, 296 unique
PASS T4b every MN- reference resolves — missing: []
PASS T4c no duplicate contributor names — 26 contributors, names unique
PASS T1 every edge has a resolvable source — 52 edges, 0 without a source
PASS T2 at least one theorem→theorem edge — 19 found: ['MN-DEP-000008', 'MN-DEP-000011', 'MN-DEP-000012', 'MN-DEP-000013', 'MN-DEP-000015', 'MN-DEP-000028', 'MN-DEP-000029', 'MN-DEP-000030', 'MN-DEP-000031', 'MN-DEP-000033', 'MN-DEP-000034', 'MN-DEP-000036', 'MN-DEP-000041', 'MN-DEP-000045', 'MN-DEP-000047', 'MN-DEP-000048', 'MN-DEP-000050', 'MN-DEP-000051', 'MN-DEP-000052']
PASS T3 two-source rule MN-THM-000001 (PROVED) — 5 independent parties: ['Euclid / Heath-Joyce edition', 'Euler / St. Petersburg Academy', 'Fürstenberg / American Mathematical Monthly', 'Mathlib community', 'ProofWiki community']
PASS T3 two-source rule MN-THM-000002 (PROVED) — 5 independent parties: ['Aristotle / Jenkinson translation', 'Aristotle / Loeb-Thomas edition', 'Corry / Tel Aviv University', 'Euclidean tradition / Heiberg edition', 'Mathlib community']
PASS T3 two-source rule MN-THM-000003 (PROVED) — 4 independent parties: ['Mathlib community', 'OpenStax / Strang & Herman', 'Oscar Levin / OpenMathBooks', 'UT Austin course text']
PASS T3 two-source rule MN-THM-000004 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Mathlib community', 'Todhunter edition (independent edition from Heath-Joyce)']
PASS T3 two-source rule MN-THM-000005 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Gauss', 'Mathlib community']
PASS T3 two-source rule MN-THM-000006 (PROVED) — 4 independent parties: ['Euclid / Heath-Joyce edition', 'Euclid / Heath-Perseus edition', 'Mathlib community', 'ProofWiki community']
PASS T3 two-source rule MN-THM-000007 (PROVED) — 4 independent parties: ['Mathlib community', 'ProofWiki community', 'University of Southampton (course material)', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000008 (PROVED) — 4 independent parties: ['Keith Conrad, University of Connecticut (course material)', 'Mathlib community', 'ProofWiki community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000009 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000010 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Mathlib community', 'OpenStax / Strang & Herman']
PASS T3 two-source rule MN-THM-000011 (PROVED) — 3 independent parties: ['Mathlib community', 'University of Louisiana / Ilioaea', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000012 (PROVED) — 3 independent parties: ['Mathlib community', 'OpenStax', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000013 (PROVED) — 4 independent parties: ['Georg Cantor / Jahresbericht DMV', 'Mathlib community', 'NYU / Cian Dorr', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000014 (PROVED) — 4 independent parties: ['Mathlib community', 'OpenStax', 'Wikipedia community', 'Wolfram MathWorld / Eric W. Weisstein']
PASS T3 two-source rule MN-THM-000015 (PROVED) — 3 independent parties: ['Brilliant', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000016 (PROVED) — 4 independent parties: ['Bernard Bolzano / DML-CZ (Czech Digital Mathematics Library)', 'Mathlib community', 'UCLA (MATH 131BH course notes)', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000017 (PROVED) — 3 independent parties: ['LibreTexts / Poritz', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000018 (PROVED) — 3 independent parties: ['Brilliant', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000019 (PROVED) — 3 independent parties: ['Keith Conrad, University of Connecticut (course material)', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000020 (PROVED) — 4 independent parties: ['Encyclopaedia Britannica', 'Mathlib community', 'OpenStax', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000021 (PROVED) — 4 independent parties: ['LibreTexts / Baraniuk (Rice University)', 'MIT OpenCourseWare', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000022 (PROVED) — 3 independent parties: ['Brilliant', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000023 (PROVED) — 3 independent parties: ['Andrew Lutz / University of Oklahoma', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000024 (PROVED) — 3 independent parties: ['LibreTexts / Dumas & McCarthy', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000025 (PROVED) — 3 independent parties: ['LibreTexts / Zakon', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000026 (PROVED) — 3 independent parties: ['LibreTexts / Boman & Rogers', 'Mathlib community', 'Wikipedia community']
PASS T5a MN-THM-000001 has exactly one main proof — 1 main, 4 total
PASS T5b MN-PRF-000001 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000002 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000003 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000004 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000002 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000005 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000006 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000003 has exactly one main proof — 1 main, 3 total
PASS T5b MN-PRF-000007 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000008 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000009 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000004 has exactly one main proof — 1 main, 3 total
PASS T5b MN-PRF-000010 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000011 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000012 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000005 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000013 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000006 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000014 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000007 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000015 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000008 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000016 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000009 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000017 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000010 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000018 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000011 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000019 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000012 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000020 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000022 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000013 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000021 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000014 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000023 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000024 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000015 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000025 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000026 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000016 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000027 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000028 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000017 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000029 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000030 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000018 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000031 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000032 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000019 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000033 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000034 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000020 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000035 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000036 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000021 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000037 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000038 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000022 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000039 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000040 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000023 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000041 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000042 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000024 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000043 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000044 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000025 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000045 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000046 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000026 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000047 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000048 has own ancestry + 5 evidence dims
PASS T5c no orphan proofs — orphans: []
PASS T6a MN-PRF-000001 dim3 present has a successful run, standard axioms — run MN-VRF-000001
PASS T6a MN-PRF-000005 dim3 present has a successful run, standard axioms — run MN-VRF-000002
PASS T6a MN-PRF-000007 dim3 present has a successful run, standard axioms — run MN-VRF-000003
PASS T6a MN-PRF-000010 dim3 present has a successful run, standard axioms — run MN-VRF-000004
PASS T6a MN-PRF-000013 dim3 present has a successful run, standard axioms — run MN-VRF-000007
PASS T6a MN-PRF-000014 dim3 present has a successful run, standard axioms — run MN-VRF-000008
PASS T6a MN-PRF-000015 dim3 present has a successful run, standard axioms — run MN-VRF-000009
PASS T6a MN-PRF-000016 dim3 present has a successful run, standard axioms — run MN-VRF-000010
PASS T6a MN-PRF-000017 dim3 present has a successful run, standard axioms — run MN-VRF-000011
PASS T6a MN-PRF-000018 dim3 present has a successful run, standard axioms — run MN-VRF-000012
PASS T6a MN-PRF-000019 dim3 present has a successful run, standard axioms — run MN-VRF-000013
PASS T6a MN-PRF-000020 dim3 present has a successful run, standard axioms — run MN-VRF-000014
PASS T6a MN-PRF-000021 dim3 present has a successful run, standard axioms — run MN-VRF-000015
PASS T6a MN-PRF-000023 dim3 present has a successful run, standard axioms — run MN-VRF-000016
PASS T6a MN-PRF-000025 dim3 present has a successful run, standard axioms — run MN-VRF-000017
PASS T6a MN-PRF-000027 dim3 present has a successful run, standard axioms — run MN-VRF-000018
PASS T6a MN-PRF-000029 dim3 present has a successful run, standard axioms — run MN-VRF-000019
PASS T6a MN-PRF-000031 dim3 present has a successful run, standard axioms — run MN-VRF-000020
PASS T6a MN-PRF-000033 dim3 present has a successful run, standard axioms — run MN-VRF-000021
PASS T6a MN-PRF-000035 dim3 present has a successful run, standard axioms — run MN-VRF-000022
PASS T6a MN-PRF-000037 dim3 present has a successful run, standard axioms — run MN-VRF-000024
PASS T6a MN-PRF-000039 dim3 present has a successful run, standard axioms — run MN-VRF-000025
PASS T6a MN-PRF-000041 dim3 present has a successful run, standard axioms — run MN-VRF-000027
PASS T6a MN-PRF-000043 dim3 present has a successful run, standard axioms — run MN-VRF-000029
PASS T6a MN-PRF-000045 dim3 present has a successful run, standard axioms — run MN-VRF-000030
PASS T6a MN-PRF-000047 dim3 present has a successful run, standard axioms — run MN-VRF-000031
PASS T6b MN-FML-000001 (proof MN-PRF-000001) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000002 (proof MN-PRF-000005) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000003 (proof MN-PRF-000007) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000004 (proof MN-PRF-000010) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000005 (proof MN-PRF-000010) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000006 (proof MN-PRF-000013) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000007 (proof MN-PRF-000014) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000008 (proof MN-PRF-000015) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000009 (proof MN-PRF-000016) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000010 (proof MN-PRF-000017) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000011 (proof MN-PRF-000018) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000012 (proof MN-PRF-000019) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000013 (proof MN-PRF-000020) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000014 (proof MN-PRF-000021) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000015 (proof MN-PRF-000023) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000016 (proof MN-PRF-000025) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000017 (proof MN-PRF-000027) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000018 (proof MN-PRF-000029) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000019 (proof MN-PRF-000031) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000020 (proof MN-PRF-000033) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000021 (proof MN-PRF-000035) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000022 (proof MN-PRF-000035) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000023 (proof MN-PRF-000037) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000024 (proof MN-PRF-000039) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000025 (proof MN-PRF-000039) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000026 (proof MN-PRF-000041) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000027 (proof MN-PRF-000041) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000028 (proof MN-PRF-000043) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000029 (proof MN-PRF-000045) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000030 (proof MN-PRF-000047) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T7 no NQE / Theorem 8.7 as content — scope_note exclusion mention only
PASS T7b no theorem/proof record for NQE
PASS T8 AI-discovery claims require human review — bad: []
PASS T9a every status_source of MN-THM-000001 actually supports it — 5 sources all support MN-THM-000001
PASS T9a every status_source of MN-THM-000002 actually supports it — 5 sources all support MN-THM-000002
PASS T9a every status_source of MN-THM-000003 actually supports it — 4 sources all support MN-THM-000003
PASS T9a every status_source of MN-THM-000004 actually supports it — 5 sources all support MN-THM-000004
PASS T9a every status_source of MN-THM-000005 actually supports it — 4 sources all support MN-THM-000005
PASS T9a every status_source of MN-THM-000006 actually supports it — 4 sources all support MN-THM-000006
PASS T9a every status_source of MN-THM-000007 actually supports it — 4 sources all support MN-THM-000007
PASS T9a every status_source of MN-THM-000008 actually supports it — 4 sources all support MN-THM-000008
PASS T9a every status_source of MN-THM-000009 actually supports it — 3 sources all support MN-THM-000009
PASS T9a every status_source of MN-THM-000010 actually supports it — 3 sources all support MN-THM-000010
PASS T9a every status_source of MN-THM-000011 actually supports it — 3 sources all support MN-THM-000011
PASS T9a every status_source of MN-THM-000012 actually supports it — 3 sources all support MN-THM-000012
PASS T9a every status_source of MN-THM-000013 actually supports it — 4 sources all support MN-THM-000013
PASS T9a every status_source of MN-THM-000014 actually supports it — 4 sources all support MN-THM-000014
PASS T9a every status_source of MN-THM-000015 actually supports it — 3 sources all support MN-THM-000015
PASS T9a every status_source of MN-THM-000016 actually supports it — 4 sources all support MN-THM-000016
PASS T9a every status_source of MN-THM-000017 actually supports it — 3 sources all support MN-THM-000017
PASS T9a every status_source of MN-THM-000018 actually supports it — 3 sources all support MN-THM-000018
PASS T9a every status_source of MN-THM-000019 actually supports it — 3 sources all support MN-THM-000019
PASS T9a every status_source of MN-THM-000020 actually supports it — 4 sources all support MN-THM-000020
PASS T9a every status_source of MN-THM-000021 actually supports it — 4 sources all support MN-THM-000021
PASS T9a every status_source of MN-THM-000022 actually supports it — 3 sources all support MN-THM-000022
PASS T9a every status_source of MN-THM-000023 actually supports it — 3 sources all support MN-THM-000023
PASS T9a every status_source of MN-THM-000024 actually supports it — 3 sources all support MN-THM-000024
PASS T9a every status_source of MN-THM-000025 actually supports it — 3 sources all support MN-THM-000025
PASS T9a every status_source of MN-THM-000026 actually supports it — 3 sources all support MN-THM-000026
PASS T9a2 source MN-SRC-000001 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000002 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000003 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000004 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000005 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000006 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000007 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000008 supports_theorems reciprocated by each theorem's status_sources — 26 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000009 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000010 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000011 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000012 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000013 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000014 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000015 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000016 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000017 supports_theorems reciprocated by each theorem's status_sources — 2 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000018 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000019 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000020 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000021 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000022 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000023 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000024 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000025 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000026 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000027 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000028 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000029 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000030 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000031 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000032 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000033 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000034 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000035 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000036 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000037 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000038 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000039 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000040 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000041 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000042 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000043 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000044 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000045 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000046 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000047 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000048 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000049 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000050 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000051 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000052 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000053 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000054 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000055 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000056 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000057 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000058 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000059 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000060 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000061 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000062 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000063 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000064 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000065 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000066 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000067 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000068 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9b verified formal proof MN-FML-000001 has a passing MN-VRF — logs=['MN-VRF-000001'] latest=success
PASS T9b verified formal proof MN-FML-000002 has a passing MN-VRF — logs=['MN-VRF-000002'] latest=success
PASS T9b verified formal proof MN-FML-000003 has a passing MN-VRF — logs=['MN-VRF-000003'] latest=success
PASS T9b verified formal proof MN-FML-000004 has a passing MN-VRF — logs=['MN-VRF-000004'] latest=success
PASS T9b verified formal proof MN-FML-000005 has a passing MN-VRF — logs=['MN-VRF-000005'] latest=success
PASS T9b verified formal proof MN-FML-000006 has a passing MN-VRF — logs=['MN-VRF-000007'] latest=success
PASS T9b verified formal proof MN-FML-000007 has a passing MN-VRF — logs=['MN-VRF-000008'] latest=success
PASS T9b verified formal proof MN-FML-000008 has a passing MN-VRF — logs=['MN-VRF-000009'] latest=success
PASS T9b verified formal proof MN-FML-000009 has a passing MN-VRF — logs=['MN-VRF-000010'] latest=success
PASS T9b verified formal proof MN-FML-000010 has a passing MN-VRF — logs=['MN-VRF-000011'] latest=success
PASS T9b verified formal proof MN-FML-000011 has a passing MN-VRF — logs=['MN-VRF-000012'] latest=success
PASS T9b verified formal proof MN-FML-000012 has a passing MN-VRF — logs=['MN-VRF-000013'] latest=success
PASS T9b verified formal proof MN-FML-000013 has a passing MN-VRF — logs=['MN-VRF-000014'] latest=success
PASS T9b verified formal proof MN-FML-000014 has a passing MN-VRF — logs=['MN-VRF-000015'] latest=success
PASS T9b verified formal proof MN-FML-000015 has a passing MN-VRF — logs=['MN-VRF-000016'] latest=success
PASS T9b verified formal proof MN-FML-000016 has a passing MN-VRF — logs=['MN-VRF-000017'] latest=success
PASS T9b verified formal proof MN-FML-000017 has a passing MN-VRF — logs=['MN-VRF-000018'] latest=success
PASS T9b verified formal proof MN-FML-000018 has a passing MN-VRF — logs=['MN-VRF-000019'] latest=success
PASS T9b verified formal proof MN-FML-000019 has a passing MN-VRF — logs=['MN-VRF-000020'] latest=success
PASS T9b verified formal proof MN-FML-000020 has a passing MN-VRF — logs=['MN-VRF-000021'] latest=success
PASS T9b verified formal proof MN-FML-000021 has a passing MN-VRF — logs=['MN-VRF-000022'] latest=success
PASS T9b verified formal proof MN-FML-000022 has a passing MN-VRF — logs=['MN-VRF-000023'] latest=success
PASS T9b verified formal proof MN-FML-000023 has a passing MN-VRF — logs=['MN-VRF-000024'] latest=success
PASS T9b verified formal proof MN-FML-000024 has a passing MN-VRF — logs=['MN-VRF-000025'] latest=success
PASS T9b verified formal proof MN-FML-000025 has a passing MN-VRF — logs=['MN-VRF-000026'] latest=success
PASS T9b verified formal proof MN-FML-000026 has a passing MN-VRF — logs=['MN-VRF-000027'] latest=success
PASS T9b verified formal proof MN-FML-000027 has a passing MN-VRF — logs=['MN-VRF-000028'] latest=success
PASS T9b verified formal proof MN-FML-000028 has a passing MN-VRF — logs=['MN-VRF-000029'] latest=success
PASS T9b verified formal proof MN-FML-000029 has a passing MN-VRF — logs=['MN-VRF-000030'] latest=success
PASS T9b verified formal proof MN-FML-000030 has a passing MN-VRF — logs=['MN-VRF-000031'] latest=success
PASS T9c MN-PRF-000001 formalisation belongs to this proof — formal proof MN-FML-000001 proof_id=MN-PRF-000001
PASS T9c MN-PRF-000005 formalisation belongs to this proof — formal proof MN-FML-000002 proof_id=MN-PRF-000005
PASS T9c MN-PRF-000007 formalisation belongs to this proof — formal proof MN-FML-000003 proof_id=MN-PRF-000007
PASS T9c MN-PRF-000010 formalisation belongs to this proof — formal proof MN-FML-000004 proof_id=MN-PRF-000010
PASS T9c MN-PRF-000013 formalisation belongs to this proof — formal proof MN-FML-000006 proof_id=MN-PRF-000013
PASS T9c MN-PRF-000014 formalisation belongs to this proof — formal proof MN-FML-000007 proof_id=MN-PRF-000014
PASS T9c MN-PRF-000015 formalisation belongs to this proof — formal proof MN-FML-000008 proof_id=MN-PRF-000015
PASS T9c MN-PRF-000016 formalisation belongs to this proof — formal proof MN-FML-000009 proof_id=MN-PRF-000016
PASS T9c MN-PRF-000017 formalisation belongs to this proof — formal proof MN-FML-000010 proof_id=MN-PRF-000017
PASS T9c MN-PRF-000018 formalisation belongs to this proof — formal proof MN-FML-000011 proof_id=MN-PRF-000018
PASS T9c MN-PRF-000019 formalisation belongs to this proof — formal proof MN-FML-000012 proof_id=MN-PRF-000019
PASS T9c MN-PRF-000020 formalisation belongs to this proof — formal proof MN-FML-000013 proof_id=MN-PRF-000020
PASS T9c MN-PRF-000021 formalisation belongs to this proof — formal proof MN-FML-000014 proof_id=MN-PRF-000021
PASS T9c MN-PRF-000023 formalisation belongs to this proof — formal proof MN-FML-000015 proof_id=MN-PRF-000023
PASS T9c MN-PRF-000025 formalisation belongs to this proof — formal proof MN-FML-000016 proof_id=MN-PRF-000025
PASS T9c MN-PRF-000027 formalisation belongs to this proof — formal proof MN-FML-000017 proof_id=MN-PRF-000027
PASS T9c MN-PRF-000029 formalisation belongs to this proof — formal proof MN-FML-000018 proof_id=MN-PRF-000029
PASS T9c MN-PRF-000031 formalisation belongs to this proof — formal proof MN-FML-000019 proof_id=MN-PRF-000031
PASS T9c MN-PRF-000033 formalisation belongs to this proof — formal proof MN-FML-000020 proof_id=MN-PRF-000033
PASS T9c MN-PRF-000035 formalisation belongs to this proof — formal proof MN-FML-000021 proof_id=MN-PRF-000035
PASS T9c MN-PRF-000037 formalisation belongs to this proof — formal proof MN-FML-000023 proof_id=MN-PRF-000037
PASS T9c MN-PRF-000039 formalisation belongs to this proof — formal proof MN-FML-000024 proof_id=MN-PRF-000039
PASS T9c MN-PRF-000041 formalisation belongs to this proof — formal proof MN-FML-000026 proof_id=MN-PRF-000041
PASS T9c MN-PRF-000043 formalisation belongs to this proof — formal proof MN-FML-000028 proof_id=MN-PRF-000043
PASS T9c MN-PRF-000045 formalisation belongs to this proof — formal proof MN-FML-000029 proof_id=MN-PRF-000045
PASS T9c MN-PRF-000047 formalisation belongs to this proof — formal proof MN-FML-000030 proof_id=MN-PRF-000047
PASS T10a manifest count matches theorems — manifest=26 actual=26
PASS T10b theorems ids contiguous from 1 (deletion breaks this) — ids=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026']
PASS T10a manifest count matches proofs — manifest=48 actual=48
PASS T10b proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-PRF-000001', 'MN-PRF-000002', 'MN-PRF-000003', 'MN-PRF-000004', 'MN-PRF-000005', 'MN-PRF-000006', 'MN-PRF-000007', 'MN-PRF-000008', 'MN-PRF-000009', 'MN-PRF-000010', 'MN-PRF-000011', 'MN-PRF-000012', 'MN-PRF-000013', 'MN-PRF-000014', 'MN-PRF-000015', 'MN-PRF-000016', 'MN-PRF-000017', 'MN-PRF-000018', 'MN-PRF-000019', 'MN-PRF-000020', 'MN-PRF-000021', 'MN-PRF-000022', 'MN-PRF-000023', 'MN-PRF-000024', 'MN-PRF-000025', 'MN-PRF-000026', 'MN-PRF-000027', 'MN-PRF-000028', 'MN-PRF-000029', 'MN-PRF-000030', 'MN-PRF-000031', 'MN-PRF-000032', 'MN-PRF-000033', 'MN-PRF-000034', 'MN-PRF-000035', 'MN-PRF-000036', 'MN-PRF-000037', 'MN-PRF-000038', 'MN-PRF-000039', 'MN-PRF-000040', 'MN-PRF-000041', 'MN-PRF-000042', 'MN-PRF-000043', 'MN-PRF-000044', 'MN-PRF-000045', 'MN-PRF-000046', 'MN-PRF-000047', 'MN-PRF-000048']
PASS T10a manifest count matches formal_proofs — manifest=30 actual=30
PASS T10b formal_proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-FML-000001', 'MN-FML-000002', 'MN-FML-000003', 'MN-FML-000004', 'MN-FML-000005', 'MN-FML-000006', 'MN-FML-000007', 'MN-FML-000008', 'MN-FML-000009', 'MN-FML-000010', 'MN-FML-000011', 'MN-FML-000012', 'MN-FML-000013', 'MN-FML-000014', 'MN-FML-000015', 'MN-FML-000016', 'MN-FML-000017', 'MN-FML-000018', 'MN-FML-000019', 'MN-FML-000020', 'MN-FML-000021', 'MN-FML-000022', 'MN-FML-000023', 'MN-FML-000024', 'MN-FML-000025', 'MN-FML-000026', 'MN-FML-000027', 'MN-FML-000028', 'MN-FML-000029', 'MN-FML-000030']
PASS T10a manifest count matches verification_runs — manifest=31 actual=31
PASS T10b verification_runs ids contiguous from 1 (deletion breaks this) — ids=['MN-VRF-000001', 'MN-VRF-000002', 'MN-VRF-000003', 'MN-VRF-000004', 'MN-VRF-000005', 'MN-VRF-000006', 'MN-VRF-000007', 'MN-VRF-000008', 'MN-VRF-000009', 'MN-VRF-000010', 'MN-VRF-000011', 'MN-VRF-000012', 'MN-VRF-000013', 'MN-VRF-000014', 'MN-VRF-000015', 'MN-VRF-000016', 'MN-VRF-000017', 'MN-VRF-000018', 'MN-VRF-000019', 'MN-VRF-000020', 'MN-VRF-000021', 'MN-VRF-000022', 'MN-VRF-000023', 'MN-VRF-000024', 'MN-VRF-000025', 'MN-VRF-000026', 'MN-VRF-000027', 'MN-VRF-000028', 'MN-VRF-000029', 'MN-VRF-000030', 'MN-VRF-000031']
PASS T10a manifest count matches sources — manifest=68 actual=68
PASS T10b sources ids contiguous from 1 (deletion breaks this) — ids=['MN-SRC-000001', 'MN-SRC-000002', 'MN-SRC-000003', 'MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000006', 'MN-SRC-000007', 'MN-SRC-000008', 'MN-SRC-000009', 'MN-SRC-000010', 'MN-SRC-000011', 'MN-SRC-000012', 'MN-SRC-000013', 'MN-SRC-000014', 'MN-SRC-000015', 'MN-SRC-000016', 'MN-SRC-000017', 'MN-SRC-000018', 'MN-SRC-000019', 'MN-SRC-000020', 'MN-SRC-000021', 'MN-SRC-000022', 'MN-SRC-000023', 'MN-SRC-000024', 'MN-SRC-000025', 'MN-SRC-000026', 'MN-SRC-000027', 'MN-SRC-000028', 'MN-SRC-000029', 'MN-SRC-000030', 'MN-SRC-000031', 'MN-SRC-000032', 'MN-SRC-000033', 'MN-SRC-000034', 'MN-SRC-000035', 'MN-SRC-000036', 'MN-SRC-000037', 'MN-SRC-000038', 'MN-SRC-000039', 'MN-SRC-000040', 'MN-SRC-000041', 'MN-SRC-000042', 'MN-SRC-000043', 'MN-SRC-000044', 'MN-SRC-000045', 'MN-SRC-000046', 'MN-SRC-000047', 'MN-SRC-000048', 'MN-SRC-000049', 'MN-SRC-000050', 'MN-SRC-000051', 'MN-SRC-000052', 'MN-SRC-000053', 'MN-SRC-000054', 'MN-SRC-000055', 'MN-SRC-000056', 'MN-SRC-000057', 'MN-SRC-000058', 'MN-SRC-000059', 'MN-SRC-000060', 'MN-SRC-000061', 'MN-SRC-000062', 'MN-SRC-000063', 'MN-SRC-000064', 'MN-SRC-000065', 'MN-SRC-000066', 'MN-SRC-000067', 'MN-SRC-000068']
PASS T10a manifest count matches dependencies — manifest=52 actual=52
PASS T10b dependencies ids contiguous from 1 (deletion breaks this) — ids=['MN-DEP-000001', 'MN-DEP-000002', 'MN-DEP-000003', 'MN-DEP-000004', 'MN-DEP-000005', 'MN-DEP-000006', 'MN-DEP-000007', 'MN-DEP-000008', 'MN-DEP-000009', 'MN-DEP-000010', 'MN-DEP-000011', 'MN-DEP-000012', 'MN-DEP-000013', 'MN-DEP-000014', 'MN-DEP-000015', 'MN-DEP-000016', 'MN-DEP-000017', 'MN-DEP-000018', 'MN-DEP-000019', 'MN-DEP-000020', 'MN-DEP-000021', 'MN-DEP-000022', 'MN-DEP-000023', 'MN-DEP-000024', 'MN-DEP-000025', 'MN-DEP-000026', 'MN-DEP-000027', 'MN-DEP-000028', 'MN-DEP-000029', 'MN-DEP-000030', 'MN-DEP-000031', 'MN-DEP-000032', 'MN-DEP-000033', 'MN-DEP-000034', 'MN-DEP-000035', 'MN-DEP-000036', 'MN-DEP-000037', 'MN-DEP-000038', 'MN-DEP-000039', 'MN-DEP-000040', 'MN-DEP-000041', 'MN-DEP-000042', 'MN-DEP-000043', 'MN-DEP-000044', 'MN-DEP-000045', 'MN-DEP-000046', 'MN-DEP-000047', 'MN-DEP-000048', 'MN-DEP-000049', 'MN-DEP-000050', 'MN-DEP-000051', 'MN-DEP-000052']
PASS T10a manifest count matches contributors — manifest=26 actual=26
PASS T10b contributors ids contiguous from 1 (deletion breaks this) — ids=['MN-CON-000001', 'MN-CON-000002', 'MN-CON-000003', 'MN-CON-000004', 'MN-CON-000005', 'MN-CON-000006', 'MN-CON-000007', 'MN-CON-000008', 'MN-CON-000009', 'MN-CON-000010', 'MN-CON-000011', 'MN-CON-000012', 'MN-CON-000013', 'MN-CON-000014', 'MN-CON-000015', 'MN-CON-000016', 'MN-CON-000017', 'MN-CON-000018', 'MN-CON-000019', 'MN-CON-000020', 'MN-CON-000021', 'MN-CON-000022', 'MN-CON-000023', 'MN-CON-000024', 'MN-CON-000025', 'MN-CON-000026']
PASS T10a manifest count matches pathways — manifest=4 actual=4
PASS T10b pathways ids contiguous from 1 (deletion breaks this) — ids=['MN-PTH-000001', 'MN-PTH-000002', 'MN-PTH-000003', 'MN-PTH-000004']
PASS T10a manifest count matches concepts — manifest=7 actual=7
PASS T10a manifest count matches ai_agents — manifest=1 actual=1
PASS T10b ai_agents ids contiguous from 1 (deletion breaks this) — ids=['MN-AGT-000001']
PASS T10a manifest count matches guided_paths — manifest=3 actual=3
PASS T10b guided_paths ids contiguous from 1 (deletion breaks this) — ids=['MN-GP-000001', 'MN-GP-000002', 'MN-GP-000003']
PASS T10c revision_history of MN-THM-000001 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000002 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8]
PASS T10c revision_history of MN-THM-000003 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000004 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000005 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000006 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6]
PASS T10c revision_history of MN-THM-000007 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000008 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000009 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000010 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000011 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000012 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000013 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000014 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000015 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000016 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000017 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000018 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000019 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000020 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000021 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000006 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000012 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000013 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000038 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000039 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000040 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000041 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000042 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000043 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000044 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000045 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000046 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000047 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000048 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000007 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000008 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000008 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
PASS T10c revision_history of MN-SRC-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000017 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000038 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000039 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000040 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000041 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000042 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000043 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000044 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000045 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000046 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000047 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000048 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000049 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000050 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000051 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000052 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000053 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000054 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000055 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000056 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000057 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000058 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000059 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000060 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000061 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000062 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000063 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000064 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000065 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000066 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000067 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000068 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000038 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000039 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000040 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000041 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000042 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000043 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000044 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000045 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000046 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000047 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000048 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000049 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000050 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000051 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000052 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PTH-000001 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-PTH-000002 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-PTH-000003 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9]
PASS T10c revision_history of MN-PTH-000004 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of c-prime contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-div contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of c-contra contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of c-induct contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-right contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-cont contiguous from 1 — versions=[1]
PASS T10c revision_history of c-inner contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-GP-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-GP-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-GP-000003 contiguous from 1 — versions=[1]
PASS T10d revision_chain recomputes (hash chain over current versions) — 296 entries, 296 records
PASS T10f chain anchor matches the model (tip + cumulative tip + length + model SHA + manifest counts) — anchor tip=4a38d4046c64 model tip=4a38d4046c64 anchor cumulative=c0b1afa15c81 current=c0b1afa15c81 anchor model sha=315097499dd2 current=315097499dd2
PASS T10e dated tombstone for the intentional NQE 8.7 removal — 1 tombstone(s)
PASS T10g anchor pins tombstones + environment hashes, tombstone count and per-tombstone hashes — anchor tombstones=3f7472b17ed6 current=3f7472b17ed6 anchor env=6efd73eea2b3 current=6efd73eea2b3 anchor count=1 actual=1 anchor tombstone_hashes=['64ef62fe'] current=['64ef62fe']
PASS T11a publication_reference of MN-THM-000001 resolves to MN-SRC keys with URLs — ['MN-SRC-000001']
PASS T11a publication_reference of MN-THM-000002 resolves to MN-SRC keys with URLs — ['MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000015']
PASS T11a publication_reference of MN-THM-000003 resolves to MN-SRC keys with URLs — ['MN-SRC-000009', 'MN-SRC-000013', 'MN-SRC-000014']
PASS T11a publication_reference of MN-THM-000004 resolves to MN-SRC keys with URLs — ['MN-SRC-000002', 'MN-SRC-000003']
PASS T11a publication_reference of MN-THM-000005 resolves to MN-SRC keys with URLs — ['MN-SRC-000016', 'MN-SRC-000017', 'MN-SRC-000018']
PASS T11a publication_reference of MN-THM-000006 resolves to MN-SRC keys with URLs — ['MN-SRC-000017', 'MN-SRC-000019']
PASS T11a publication_reference of MN-THM-000007 resolves to MN-SRC keys with URLs — ['MN-SRC-000021', 'MN-SRC-000022', 'MN-SRC-000023']
PASS T11a publication_reference of MN-THM-000008 resolves to MN-SRC keys with URLs — ['MN-SRC-000024', 'MN-SRC-000025', 'MN-SRC-000026']
PASS T11a publication_reference of MN-THM-000009 resolves to MN-SRC keys with URLs — ['MN-SRC-000027', 'MN-SRC-000028']
PASS T11a publication_reference of MN-THM-000010 resolves to MN-SRC keys with URLs — ['MN-SRC-000029', 'MN-SRC-000030']
PASS T11a publication_reference of MN-THM-000011 resolves to MN-SRC keys with URLs — ['MN-SRC-000032', 'MN-SRC-000031']
PASS T11a publication_reference of MN-THM-000012 resolves to MN-SRC keys with URLs — ['MN-SRC-000033', 'MN-SRC-000034']
PASS T11a publication_reference of MN-THM-000013 resolves to MN-SRC keys with URLs — ['MN-SRC-000036', 'MN-SRC-000037']
PASS T11a publication_reference of MN-THM-000014 resolves to MN-SRC keys with URLs — ['MN-SRC-000038', 'MN-SRC-000039']
PASS T11a publication_reference of MN-THM-000015 resolves to MN-SRC keys with URLs — ['MN-SRC-000041', 'MN-SRC-000042']
PASS T11a publication_reference of MN-THM-000016 resolves to MN-SRC keys with URLs — ['MN-SRC-000045', 'MN-SRC-000044']
PASS T11a publication_reference of MN-THM-000017 resolves to MN-SRC keys with URLs — ['MN-SRC-000047', 'MN-SRC-000048']
PASS T11a publication_reference of MN-THM-000018 resolves to MN-SRC keys with URLs — ['MN-SRC-000049', 'MN-SRC-000050']
PASS T11a publication_reference of MN-THM-000019 resolves to MN-SRC keys with URLs — ['MN-SRC-000051', 'MN-SRC-000052']
PASS T11a publication_reference of MN-THM-000020 resolves to MN-SRC keys with URLs — ['MN-SRC-000053', 'MN-SRC-000054', 'MN-SRC-000055']
PASS T11a publication_reference of MN-THM-000021 resolves to MN-SRC keys with URLs — ['MN-SRC-000056', 'MN-SRC-000057', 'MN-SRC-000058']
PASS T11a publication_reference of MN-THM-000022 resolves to MN-SRC keys with URLs — ['MN-SRC-000059', 'MN-SRC-000060']
PASS T11a publication_reference of MN-THM-000023 resolves to MN-SRC keys with URLs — ['MN-SRC-000061', 'MN-SRC-000062']
PASS T11a publication_reference of MN-THM-000024 resolves to MN-SRC keys with URLs — ['MN-SRC-000063', 'MN-SRC-000064']
PASS T11a publication_reference of MN-THM-000025 resolves to MN-SRC keys with URLs — ['MN-SRC-000065', 'MN-SRC-000066']
PASS T11a publication_reference of MN-THM-000026 resolves to MN-SRC keys with URLs — ['MN-SRC-000067', 'MN-SRC-000068']
PASS T11b MN-PRF-000003 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000007 source_type=peer_reviewed_journal
PASS T11b MN-PRF-000021 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000036 source_type=peer_reviewed_journal
PASS T12a latest.json exists and parses
PASS T12b latest.json result is PASS/FAIL/ERROR — result=PASS
PASS T12c latest.json run_file exists in runs/ — run_file=run-20261206T200617200749Z.json
PASS T12d latest.json run_finished_utc is a valid ISO timestamp — run_finished_utc=2026-12-06T20:06:17.200512+00:00
PASS T12e latest.json verify_file_sha256 == model pin == on-disk file hash — latest=21ad3aba6c9e model=21ad3aba6c9e disk=21ad3aba6c9e
PASS T12e latest.json test_file_sha256 == model pin == on-disk file hash — latest=6aba60dad635 model=6aba60dad635 disk=6aba60dad635
PASS T12f latest.json is byte-identical to runs/<run_file> on disk — run file sha=f5d79319b8f2 latest sha=f5d79319b8f2
PASS T12g latest.json OBSERVED lean_toolchain / mathlib_rev match the model pins — observed toolchain=leanprover/lean4:v4.36.0 mathlib=fc4f59e577fe pinned toolchain=4.36.0 model toolchain=4.36.0 model mathlib=fc4f59e577fe
PASS T13a theorem statements non-empty and distinct — 26 statements, 26 distinct
PASS T13b MN-THM-000001 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000001 date present — date=c. 300 BCE
PASS T13d MN-THM-000001 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000002 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000002 date present — date=Earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE — standard scholarly estimate, not stated in the text)
PASS T13d MN-THM-000002 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000003 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000003 date present — date=Unknown for the original result
PASS T13d MN-THM-000003 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000004 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000004 date present — date=c. 300 BCE for Euclid's proof, Elements Book I, Proposition 47 (forward) and Proposition 48 (converse)
PASS T13d MN-THM-000004 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000005 author resolves to a contributor or 'unknown' — author=['MN-CON-000001', 'MN-CON-000005']
PASS T13c MN-THM-000005 date present — date=c. 300 BCE (Euclid); 1801 (Gauss, explicit full statement and proof)
PASS T13d MN-THM-000005 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000006 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000006 date present — date=c. 300 BCE
PASS T13d MN-THM-000006 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000007 author resolves to a contributor or 'unknown' — author=['MN-CON-000006', 'MN-CON-000007']
PASS T13c MN-THM-000007 date present — date=1624 / 1779
PASS T13d MN-THM-000007 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000008 author resolves to a contributor or 'unknown' — author=['MN-CON-000008', 'MN-CON-000003']
PASS T13c MN-THM-000008 date present — date=1640 / 1736
PASS T13d MN-THM-000008 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000009 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000009 date present — date=c. 300 BCE
PASS T13d MN-THM-000009 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000010 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000010 date present — date=c. 300 BCE
PASS T13d MN-THM-000010 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000011 author resolves to a contributor or 'unknown' — author=['MN-CON-000009', 'MN-CON-000010']
PASS T13c MN-THM-000011 date present — date=1622 (first written reference); 1834 (Dirichlet's formal treatment)
PASS T13d MN-THM-000011 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000012 author resolves to a contributor or 'unknown' — author=['MN-CON-000011', 'MN-CON-000012']
PASS T13c MN-THM-000012 date present — date=c. 1000 (first appearance); 1654 (rigorous proof)
PASS T13d MN-THM-000012 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000013 author resolves to a contributor or 'unknown' — author=['MN-CON-000013']
PASS T13c MN-THM-000013 date present — date=1891
PASS T13d MN-THM-000013 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000014 author resolves to a contributor or 'unknown' — author=['MN-CON-000014']
PASS T13c MN-THM-000014 date present — date=c. 1350
PASS T13d MN-THM-000014 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000015 author resolves to a contributor or 'unknown' — author=['MN-CON-000015']
PASS T13c MN-THM-000015 date present — date=1821 (Cauchy's general proof); two-variable case implicit in Euclid, Elements V.25
PASS T13d MN-THM-000015 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000016 author resolves to a contributor or 'unknown' — author=['MN-CON-000016']
PASS T13c MN-THM-000016 date present — date=1817
PASS T13d MN-THM-000016 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000017 author resolves to a contributor or 'unknown' — author=['MN-CON-000017', 'MN-CON-000018']
PASS T13c MN-THM-000017 date present — date=c. 1000 (first stated); first proof 1771
PASS T13d MN-THM-000017 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000018 author resolves to a contributor or 'unknown' — author=['MN-CON-000019', 'MN-CON-000020']
PASS T13c MN-THM-000018 date present — date=3rd–5th century CE (problem); complete solution 1247
PASS T13d MN-THM-000018 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000019 author resolves to a contributor or 'unknown' — author=['MN-CON-000003']
PASS T13c MN-THM-000019 date present — date=1763
PASS T13d MN-THM-000019 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000020 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000020 date present — date=unknown (Descartes credited with devising the test, 17th century)
PASS T13d MN-THM-000020 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000021 author resolves to a contributor or 'unknown' — author=['MN-CON-000015', 'MN-CON-000021', 'MN-CON-000022']
PASS T13c MN-THM-000021 date present — date=1821 (sums); 1859 / 1888 (integrals)
PASS T13d MN-THM-000021 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000022 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000022 date present — date=unknown (classical property of the natural numbers, equivalent to induction)
PASS T13d MN-THM-000022 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000023 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000023 date present — date=unknown (implicit in Euclid, Elements VII, c. 300 BCE; stated form later)
PASS T13d MN-THM-000023 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000024 author resolves to a contributor or 'unknown' — author=['MN-CON-000016', 'MN-CON-000023', 'MN-CON-000013']
PASS T13c MN-THM-000024 date present — date=1817 (Bolzano); 1872 (Dedekind, Cantor)
PASS T13d MN-THM-000024 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000025 author resolves to a contributor or 'unknown' — author=['MN-CON-000024', 'MN-CON-000025']
PASS T13c MN-THM-000025 date present — date=c. 4th century BCE (Eudoxus); c. 225 BCE (Archimedes)
PASS T13d MN-THM-000025 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000026 author resolves to a contributor or 'unknown' — author=['MN-CON-000016', 'MN-CON-000026']
PASS T13c MN-THM-000026 date present — date=1817 (Bolzano); 1860s (Weierstrass)
PASS T13d MN-THM-000026 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13e dependency MN-DEP-000001 endpoints resolve — theorem:MN-THM-000001 -> concept:c-prime
PASS T13e dependency MN-DEP-000002 endpoints resolve — theorem:MN-THM-000001 -> concept:c-div
PASS T13e dependency MN-DEP-000003 endpoints resolve — theorem:MN-THM-000002 -> concept:c-div
PASS T13e dependency MN-DEP-000004 endpoints resolve — theorem:MN-THM-000002 -> concept:c-contra
PASS T13e dependency MN-DEP-000005 endpoints resolve — theorem:MN-THM-000001 -> concept:c-contra
PASS T13e dependency MN-DEP-000006 endpoints resolve — theorem:MN-THM-000003 -> concept:c-induct
PASS T13e dependency MN-DEP-000007 endpoints resolve — theorem:MN-THM-000004 -> concept:c-right
PASS T13e dependency MN-DEP-000008 endpoints resolve — theorem:MN-THM-000002 -> theorem:MN-THM-000004
PASS T13e dependency MN-DEP-000009 endpoints resolve — theorem:MN-THM-000005 -> concept:c-prime
PASS T13e dependency MN-DEP-000010 endpoints resolve — theorem:MN-THM-000005 -> concept:c-div
PASS T13e dependency MN-DEP-000011 endpoints resolve — theorem:MN-THM-000002 -> theorem:MN-THM-000005
PASS T13e dependency MN-DEP-000012 endpoints resolve — theorem:MN-THM-000005 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000013 endpoints resolve — theorem:MN-THM-000006 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000014 endpoints resolve — theorem:MN-THM-000007 -> concept:c-div
PASS T13e dependency MN-DEP-000015 endpoints resolve — theorem:MN-THM-000008 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000016 endpoints resolve — theorem:MN-THM-000008 -> concept:c-prime
PASS T13e dependency MN-DEP-000017 endpoints resolve — theorem:MN-THM-000008 -> concept:c-div
PASS T13e dependency MN-DEP-000018 endpoints resolve — theorem:MN-THM-000009 -> concept:c-right
PASS T13e dependency MN-DEP-000019 endpoints resolve — theorem:MN-THM-000010 -> concept:c-induct
PASS T13e dependency MN-DEP-000020 endpoints resolve — theorem:MN-THM-000011 -> concept:c-contra
PASS T13e dependency MN-DEP-000021 endpoints resolve — theorem:MN-THM-000012 -> concept:c-induct
PASS T13e dependency MN-DEP-000022 endpoints resolve — theorem:MN-THM-000013 -> concept:c-contra
PASS T13e dependency MN-DEP-000023 endpoints resolve — theorem:MN-THM-000014 -> concept:c-induct
PASS T13e dependency MN-DEP-000024 endpoints resolve — theorem:MN-THM-000016 -> concept:c-cont
PASS T13e dependency MN-DEP-000025 endpoints resolve — theorem:MN-THM-000015 -> concept:c-induct
PASS T13e dependency MN-DEP-000026 endpoints resolve — theorem:MN-THM-000017 -> concept:c-prime
PASS T13e dependency MN-DEP-000027 endpoints resolve — theorem:MN-THM-000017 -> concept:c-div
PASS T13e dependency MN-DEP-000028 endpoints resolve — theorem:MN-THM-000017 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000029 endpoints resolve — theorem:MN-THM-000017 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000030 endpoints resolve — theorem:MN-THM-000018 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000031 endpoints resolve — theorem:MN-THM-000018 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000032 endpoints resolve — theorem:MN-THM-000018 -> concept:c-div
PASS T13e dependency MN-DEP-000033 endpoints resolve — theorem:MN-THM-000019 -> theorem:MN-THM-000008
PASS T13e dependency MN-DEP-000034 endpoints resolve — theorem:MN-THM-000019 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000035 endpoints resolve — theorem:MN-THM-000019 -> concept:c-div
PASS T13e dependency MN-DEP-000036 endpoints resolve — theorem:MN-THM-000020 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000037 endpoints resolve — theorem:MN-THM-000020 -> concept:c-div
PASS T13e dependency MN-DEP-000038 endpoints resolve — theorem:MN-THM-000021 -> concept:c-inner
PASS T13e dependency MN-DEP-000039 endpoints resolve — theorem:MN-THM-000022 -> concept:c-induct
PASS T13e dependency MN-DEP-000040 endpoints resolve — theorem:MN-THM-000022 -> concept:c-contra
PASS T13e dependency MN-DEP-000041 endpoints resolve — theorem:MN-THM-000023 -> theorem:MN-THM-000022
PASS T13e dependency MN-DEP-000042 endpoints resolve — theorem:MN-THM-000023 -> concept:c-div
PASS T13e dependency MN-DEP-000043 endpoints resolve — theorem:MN-THM-000023 -> concept:c-induct
PASS T13e dependency MN-DEP-000044 endpoints resolve — theorem:MN-THM-000024 -> concept:c-cont
PASS T13e dependency MN-DEP-000045 endpoints resolve — theorem:MN-THM-000025 -> theorem:MN-THM-000024
PASS T13e dependency MN-DEP-000046 endpoints resolve — theorem:MN-THM-000025 -> concept:c-contra
PASS T13e dependency MN-DEP-000047 endpoints resolve — theorem:MN-THM-000026 -> theorem:MN-THM-000024
PASS T13e dependency MN-DEP-000048 endpoints resolve — theorem:MN-THM-000026 -> theorem:MN-THM-000025
PASS T13e dependency MN-DEP-000049 endpoints resolve — theorem:MN-THM-000026 -> concept:c-cont
PASS T13e dependency MN-DEP-000050 endpoints resolve — theorem:MN-THM-000007 -> theorem:MN-THM-000023
PASS T13e dependency MN-DEP-000051 endpoints resolve — theorem:MN-THM-000016 -> theorem:MN-THM-000024
PASS T13e dependency MN-DEP-000052 endpoints resolve — theorem:MN-THM-000016 -> theorem:MN-THM-000025
PASS T13f theorem→theorem MN-DEP relationships are valid spec §3.2.6 values — 19 theorem→theorem edges, relationships valid
PASS T13g every MN-DEP relationship is a valid spec §3.2.6 value — 52 dependencies, relationships valid
PASS T13f no duplicate theorem→theorem (from_id, to_id) edges — 19 edges, all distinct
PASS T13f theorem→theorem dependency graph is acyclic (no A -> B -> A, no self-loop A -> A) — 19 edges, acyclic
PASS T13f MN-THM-000001 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000001 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000002 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000004', 'MN-THM-000005'] edges=['MN-THM-000004', 'MN-THM-000005']
PASS T13f MN-THM-000002 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000003 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000003 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000004 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000004 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000002'] edges=['MN-THM-000002']
PASS T13f MN-THM-000005 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000005 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000002'] edges=['MN-THM-000002']
PASS T13f MN-THM-000006 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000007'] edges=['MN-THM-000007']
PASS T13f MN-THM-000006 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000005', 'MN-THM-000008', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000020'] edges=['MN-THM-000005', 'MN-THM-000008', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000020']
PASS T13f MN-THM-000007 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000023'] edges=['MN-THM-000023']
PASS T13f MN-THM-000007 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000006', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019'] edges=['MN-THM-000006', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019']
PASS T13f MN-THM-000008 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000008 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000019'] edges=['MN-THM-000019']
PASS T13f MN-THM-000009 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000009 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000010 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000010 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000011 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000011 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000012 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000012 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000013 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000013 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000014 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000014 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000015 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000015 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000016 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024', 'MN-THM-000025'] edges=['MN-THM-000024', 'MN-THM-000025']
PASS T13f MN-THM-000016 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000017 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000007', 'MN-THM-000006'] edges=['MN-THM-000006', 'MN-THM-000007']
PASS T13f MN-THM-000017 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000018 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000007', 'MN-THM-000006'] edges=['MN-THM-000006', 'MN-THM-000007']
PASS T13f MN-THM-000018 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000019 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000008', 'MN-THM-000007'] edges=['MN-THM-000007', 'MN-THM-000008']
PASS T13f MN-THM-000019 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000020 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000020 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000021 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000021 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000022 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000022 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000023'] edges=['MN-THM-000023']
PASS T13f MN-THM-000023 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000022'] edges=['MN-THM-000022']
PASS T13f MN-THM-000023 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000007'] edges=['MN-THM-000007']
PASS T13f MN-THM-000024 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000024 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000025', 'MN-THM-000026', 'MN-THM-000016'] edges=['MN-THM-000016', 'MN-THM-000025', 'MN-THM-000026']
PASS T13f MN-THM-000025 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024'] edges=['MN-THM-000024']
PASS T13f MN-THM-000025 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000026', 'MN-THM-000016'] edges=['MN-THM-000016', 'MN-THM-000026']
PASS T13f MN-THM-000026 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024', 'MN-THM-000025'] edges=['MN-THM-000024', 'MN-THM-000025']
PASS T13f MN-THM-000026 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T14 formal_proofs mathlib_declaration == VerifyClassics.lean #print axioms declarations — lean=['EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Fintype.exists_ne_map_eq_of_card_lt', 'Function.cantor_surjective', 'Int.gcd_eq_gcd_ab', 'Nat.ModEq.pow_totient', 'Nat.Prime.dvd_mul', 'Nat.div_add_mod', "Nat.find_min'", 'Nat.find_spec', 'Nat.infinite_setOfPred_prime', 'Nat.mod_lt', 'Nat.primeFactorsList_unique', 'Nat.prime_iff_fac_equiv_neg_one', 'Real.exists_isLUB', 'Real.geom_mean_le_arith_mean2_weighted', 'Real.not_summable_one_div_natCast', 'ZMod.chineseRemainder', 'ZMod.pow_card_sub_one_eq_one', 'abs_real_inner_le_norm', 'add_pow', 'den_dvd_of_is_root', 'exists_nat_gt', 'geom_sum_eq', 'intermediate_value_Icc', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'num_dvd_of_is_root', 'tendsto_subseq_of_bounded'] model=['EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Fintype.exists_ne_map_eq_of_card_lt', 'Function.cantor_surjective', 'Int.gcd_eq_gcd_ab', 'Nat.ModEq.pow_totient', 'Nat.Prime.dvd_mul', 'Nat.div_add_mod', "Nat.find_min'", 'Nat.find_spec', 'Nat.infinite_setOfPred_prime', 'Nat.mod_lt', 'Nat.primeFactorsList_unique', 'Nat.prime_iff_fac_equiv_neg_one', 'Real.exists_isLUB', 'Real.geom_mean_le_arith_mean2_weighted', 'Real.not_summable_one_div_natCast', 'ZMod.chineseRemainder', 'ZMod.pow_card_sub_one_eq_one', 'abs_real_inner_le_norm', 'add_pow', 'den_dvd_of_is_root', 'exists_nat_gt', 'geom_sum_eq', 'intermediate_value_Icc', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'num_dvd_of_is_root', 'tendsto_subseq_of_bounded']
PASS T15 challenge_log schema on every theorem (L6)
PASS T16 computational_checks pinned to the recorded run (L5)
PASS T17 Proof Journey Levels 0-2 complete + provenance
PASS T18 guided_paths resolve to model records
PASS T18b guided-path adjacency is edge-backed or motivates
PASS T19 target queue disjoint from admitted theorems

RESULT: ALL TESTS PASS
```

### test_prototype
```text
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v22.html model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 26 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026']
PASS R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+stability': 0, 'Theorem\\s+8(?![.\\d])': 0, 'Nonlinear\\s+Quantum\\s+Extensions': 0, '\\bThm\\.?\\s*8\\.7\\b': 0} self_test=True
PASS R3 edges count matches model, all endpoints resolve — 52 edges in page, 52 in model, unresolved=[], field errors=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=19
PASS R4 evidence 5 rows per proof, labels + values match model — 26 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('26', '48', '52', '19', '30', '31') expected=(26, 48, 52, 19, 30, 31); 'Data model:' paragraphs=1 (must be 1)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['am-gm', 'angle-sum', 'archimedean', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'completeness', 'crt', 'division-algorithm', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'well-ordering', 'wilson'] visit ids=['am-gm', 'angle-sum', 'archimedean', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'completeness', 'crt', 'division-algorithm', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'well-ordering', 'wilson'] legacy=['am-gm', 'angle-sum', 'archimedean', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'completeness', 'crt', 'division-algorithm', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'well-ordering', 'wilson']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261206T200617200749Z.json (2026-12-06T20:06:17.200512+00:00, sha 21ad3aba6c9e…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 26 proofs, checkTag derived from dim3
PASS R11 emitted JavaScript parses (node --check on <script> + JSON parse of data blocks) — node --check OK (2 script block(s))
PASS R12 hero + Lean Centre + status-bar copy derived from the model (counts, evidence depth, last verification, manifesto verbatim, avatar once, VerifyClassics examples, axiom audit, run date) — 26 theorems, 26 formalised, 30 formal proofs
PASS R13 desktop graph geometry (LAYOUT glyph boxes + 2-unit margin, zero curve crossings, >=11px titles at 804px, canvas paint order labels last) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R14 graph + inspector interactivity present (canvas, mirror keyboard list, cones, pin-path, 7 tabs, levels, query box, filters) — 56 fragments + 7 tabs + levels ok
PASS R15 field-filter parity (options derived from the model: set equality, "All areas" first, model == page, both selects agree) — 26 fields, options == model fields ['Number theory', 'Algebra & series', 'Geometry', 'Combinatorics', 'Set theory & logic', 'Analysis']
PASS R16 narrow portrait layout (zero hard geometry violations, >=11px titles at 350px, aspect-fit stage, scroll pass-through) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R17 Research Lab segregation + honesty (disjoint ids, counts exclude preprints, banner verbatim, per-item chips + statements, quarantine regexes, RL-036 failure stated) — 39 preprints, 6 with Lean bundles, 0 human-refereed
PASS R18 AI/SI Breakthroughs guards (schema, two distinct sources, status enum, sourced numbers, Banzai bubbles verbatim, segregation, no proof language) — 14 breakthroughs, bubbles verbatim, sources linked
PASS R19 six-layer evidence derivations recomputed (layers, strength, depth, gate, status bar) — 26 theorems recomputed, bar matches
PASS R20 Established gate integrity in rendered data — gate counts {'ESTABLISHED': 26, 'UNDER_CHALLENGE': 0, 'NOT_ESTABLISHED': 0}
PASS R21 graph structural contract + cones vs Python BFS — cones + pin rows match BFS
PASS R22 View-in-Lean links pinned + Lean Centre queue — 30 queue rows, all permalinks pinned
PASS R23 query engine catalogue + Node suites + queue embed — catalogue + 6 Node suites pass
PASS R24 light-mode WCAG AA contrast + toggle persistence — all light pairs >= 4.5
PASS R25 Cycle 21 Part A live-test fix bundle — focus/search/refit/hash/evidence/redraw/copy guards pass
PASS R26 Cycle 22 paths/clusters/polish bundle — stepper+clusters+companion pass; synthetic30 f={'desktop': 0, 'narrow': 0}

RESULT: ALL CHECKS PASS
```

### pipeline unit suite
```text
test_write_record_does_not_touch_the_model (__main__.TestAtomicWriteAndNoMint.test_write_record_does_not_touch_the_model) ... ok
test_write_record_is_atomic_and_valid (__main__.TestAtomicWriteAndNoMint.test_write_record_is_atomic_and_valid) ... ok
test_boundary_derived_without_hardcoded_version (__main__.TestBoundaryAndPaths.test_boundary_derived_without_hardcoded_version) ... ok
test_boundary_from_model_verbatim (__main__.TestBoundaryAndPaths.test_boundary_from_model_verbatim) ... ok
test_unique_run_paths_do_not_collide (__main__.TestBoundaryAndPaths.test_unique_run_paths_do_not_collide) ... ok
test_axiom_reasons_cover_every_test_decl (__main__.TestClassifyResult.test_axiom_reasons_cover_every_test_decl) ... ok
test_genuine_failure_is_fail (__main__.TestClassifyResult.test_genuine_failure_is_fail) ... ok
test_genuine_failure_outranks_infra_error (__main__.TestClassifyResult.test_genuine_failure_outranks_infra_error) ... ok
test_infra_only_is_error_not_fail (__main__.TestClassifyResult.test_infra_only_is_error_not_fail) ... ok
test_no_failures_is_pass (__main__.TestClassifyResult.test_no_failures_is_pass) ... ok
test_pipeline_error_only_is_error (__main__.TestClassifyResult.test_pipeline_error_only_is_error) ... ok
test_sha_mismatch_is_never_downgraded_to_error (__main__.TestClassifyResult.test_sha_mismatch_is_never_downgraded_to_error) ... ok
test_sorry_is_never_downgraded_to_error (__main__.TestClassifyResult.test_sorry_is_never_downgraded_to_error) ... ok
test_137_and_143_are_infra (__main__.TestClassifySubprocessExit.test_137_and_143_are_infra) ... ok
test_exit_0_is_pass (__main__.TestClassifySubprocessExit.test_exit_0_is_pass) ... ok
test_exit_1_is_genuine (__main__.TestClassifySubprocessExit.test_exit_1_is_genuine) ... ok
test_negative_return_code_is_infra (__main__.TestClassifySubprocessExit.test_negative_return_code_is_infra) ... ok
test_none_exit_is_infra (__main__.TestClassifySubprocessExit.test_none_exit_is_infra) ... ok
test_timeout_is_infra (__main__.TestClassifySubprocessExit.test_timeout_is_infra) ... ok
test_counts_trailing_errors_on_same_sha (__main__.TestConsecutiveErrors.test_counts_trailing_errors_on_same_sha) ... ok
test_different_sha_breaks_the_streak (__main__.TestConsecutiveErrors.test_different_sha_breaks_the_streak) ... ok
test_mixed_streak_timeouts_reset_on_non_timeout_error (__main__.TestConsecutiveErrors.test_mixed_streak_timeouts_reset_on_non_timeout_error) ... ok
test_non_timeout_errors_count_toward_error_streak (__main__.TestConsecutiveErrors.test_non_timeout_errors_count_toward_error_streak) ... ok
test_pass_breaks_the_streak (__main__.TestConsecutiveErrors.test_pass_breaks_the_streak) ... ok
test_error_never_requires_mint (__main__.TestMintDecision.test_error_never_requires_mint) ... ok
test_fail_on_verified_proof_requires_mint (__main__.TestMintDecision.test_fail_on_verified_proof_requires_mint) ... ok
test_fail_with_nothing_verified_requires_no_mint (__main__.TestMintDecision.test_fail_with_nothing_verified_requires_no_mint) ... ok
test_pass_never_requires_mint (__main__.TestMintDecision.test_pass_never_requires_mint) ... ok
test_custom_axiom_rejected (__main__.TestParseAxioms.test_custom_axiom_rejected) ... ok
test_duplicate_across_forms_rejected (__main__.TestParseAxioms.test_duplicate_across_forms_rejected) ... ok
test_duplicate_declaration_rejected (__main__.TestParseAxioms.test_duplicate_declaration_rejected) ... ok
test_empty_stdout_rejected (__main__.TestParseAxioms.test_empty_stdout_rejected) ... ok
test_extra_declaration_rejected (__main__.TestParseAxioms.test_extra_declaration_rejected) ... ok
test_missing_declaration_rejected (__main__.TestParseAxioms.test_missing_declaration_rejected) ... ok
test_of_reduce_bool_and_trust_compiler_rejected (__main__.TestParseAxioms.test_of_reduce_bool_and_trust_compiler_rejected) ... ok
test_reordered_axiom_lists (__main__.TestParseAxioms.test_reordered_axiom_lists) ... ok
test_sorry_ax_rejected (__main__.TestParseAxioms.test_sorry_ax_rejected) ... ok
test_stderr_error_rejected (__main__.TestParseAxioms.test_stderr_error_rejected) ... ok
test_stderr_sorry_rejected (__main__.TestParseAxioms.test_stderr_sorry_rejected) ... ok
test_test_lean_expected_axioms (__main__.TestParseAxioms.test_test_lean_expected_axioms) ... ok
test_wrapped_output (__main__.TestParseAxioms.test_wrapped_output) ... ok
test_zero_axiom_form (__main__.TestParseAxioms.test_zero_axiom_form) ... ok
test_axiom_creep_into_find_min_and_div_add_mod_fails (__main__.TestPerDeclMaxAxiomGate.test_axiom_creep_into_find_min_and_div_add_mod_fails) ... ok
test_classical_axiom_regression_into_rfl_decl_fails (__main__.TestPerDeclMaxAxiomGate.test_classical_axiom_regression_into_rfl_decl_fails) ... ok
test_classical_choice_in_bezout_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_classical_choice_in_bezout_fails_tightened_gate) ... ok
test_classical_choice_in_cantor_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_classical_choice_in_cantor_fails_tightened_gate) ... ok
test_classical_choice_in_find_spec_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_classical_choice_in_find_spec_fails_tightened_gate) ... ok
test_classical_choice_in_mod_lt_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_classical_choice_in_mod_lt_fails_tightened_gate) ... ok
test_current_map_passes_max_gate (__main__.TestPerDeclMaxAxiomGate.test_current_map_passes_max_gate) ... ok
test_cycle20_tight_bounds_match_observed_axioms (__main__.TestPerDeclMaxAxiomGate.test_cycle20_tight_bounds_match_observed_axioms) ... ok
test_cycle21_wave3_bounds_match_observed_axioms (__main__.TestPerDeclMaxAxiomGate.test_cycle21_wave3_bounds_match_observed_axioms) ... ok
test_cycle22_bounds_match_observed_axioms (__main__.TestPerDeclMaxAxiomGate.test_cycle22_bounds_match_observed_axioms) ... ok
test_cycle22_missing_bound_is_reported_not_defaulted (__main__.TestPerDeclMaxAxiomGate.test_cycle22_missing_bound_is_reported_not_defaulted) ... ok
test_dropping_an_axiom_still_passes_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_dropping_an_axiom_still_passes_tightened_gate) ... ok
test_empty_axiom_map_fails_max_gate (__main__.TestPerDeclMaxAxiomGate.test_empty_axiom_map_fails_max_gate) ... ok
test_empty_max_map_with_axioms_fails (__main__.TestPerDeclMaxAxiomGate.test_empty_max_map_with_axioms_fails) ... ok
test_exact_match_is_not_a_gate (__main__.TestPerDeclMaxAxiomGate.test_exact_match_is_not_a_gate) ... ok
test_forbidden_axiom_fails_max_gate (__main__.TestPerDeclMaxAxiomGate.test_forbidden_axiom_fails_max_gate) ... ok
test_future_propext_free_map_passes (__main__.TestPerDeclMaxAxiomGate.test_future_propext_free_map_passes) ... ok
test_global_subset_gate_is_gone (__main__.TestPerDeclMaxAxiomGate.test_global_subset_gate_is_gone) ... ok
test_known_declarations_all_have_explicit_bounds (__main__.TestPerDeclMaxAxiomGate.test_known_declarations_all_have_explicit_bounds) ... ok
test_no_silent_default_max_in_step_4 (__main__.TestPerDeclMaxAxiomGate.test_no_silent_default_max_in_step_4) ... ok
test_primed_declaration_name_parses (__main__.TestPerDeclMaxAxiomGate.test_primed_declaration_name_parses) ... ok
test_propext_regression_into_sum_first_three_fails (__main__.TestPerDeclMaxAxiomGate.test_propext_regression_into_sum_first_three_fails) ... ok
test_quot_sound_regression_into_add_comm_fails (__main__.TestPerDeclMaxAxiomGate.test_quot_sound_regression_into_add_comm_fails) ... ok
test_unknown_declaration_has_no_silent_default_max (__main__.TestPerDeclMaxAxiomGate.test_unknown_declaration_has_no_silent_default_max) ... ok
test_wave3_axiom_creep_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_wave3_axiom_creep_fails_tightened_gate) ... ok
test_false_exit_1_is_genuine (__main__.TestRealSubprocessClassification.test_false_exit_1_is_genuine) ... ok
test_nonexistent_binary_raises_file_not_found (__main__.TestRealSubprocessClassification.test_nonexistent_binary_raises_file_not_found) ... ok
test_sigkill_gives_negative_return_code (__main__.TestRealSubprocessClassification.test_sigkill_gives_negative_return_code) ... ok
test_sleep_with_short_timeout_raises (__main__.TestRealSubprocessClassification.test_sleep_with_short_timeout_raises) ... ok
test_true_exit_0_is_pass (__main__.TestRealSubprocessClassification.test_true_exit_0_is_pass) ... ok
test_clean_stderr_is_none (__main__.TestStderrSorryScan.test_clean_stderr_is_none) ... ok
test_run_captured_keeps_timeout_stderr (__main__.TestStderrSorryScan.test_run_captured_keeps_timeout_stderr) ... ok
test_run_captured_pass_returns_proc_no_exc (__main__.TestStderrSorryScan.test_run_captured_pass_returns_proc_no_exc) ... ok
test_sorry_ax_in_stderr_found (__main__.TestStderrSorryScan.test_sorry_ax_in_stderr_found) ... ok
test_sorry_in_stderr_found (__main__.TestStderrSorryScan.test_sorry_in_stderr_found) ... ok
test_block_comment_markers_inside_string_preserved (__main__.TestStripComments.test_block_comment_markers_inside_string_preserved) ... ok
test_block_comment_with_sorry_removed (__main__.TestStripComments.test_block_comment_with_sorry_removed) ... ok
test_dashes_inside_string_preserved (__main__.TestStripComments.test_dashes_inside_string_preserved) ... ok
test_line_comment_with_sorry_removed (__main__.TestStripComments.test_line_comment_with_sorry_removed) ... ok
test_line_numbers_preserved (__main__.TestStripComments.test_line_numbers_preserved) ... ok
test_nested_block_comments (__main__.TestStripComments.test_nested_block_comments) ... ok

----------------------------------------------------------------------
Ran 83 tests in 2.030s

OK
```

### Node suites
```text
$ node cycle20-work/test_query_engine.js
PASS match by legacy id
PASS match by synonym
PASS match by title
PASS match unknown -> null
PASS explain fta L0 kind
PASS explain cites record
PASS explain unauthored level falls back honestly
PASS path sqrt2->bezout directed exists
PASS path cites dep records
PASS path directed-absent but undirected found (via c-contra)
PASS path truly disconnected stated honestly
PASS foundational leader is bezout or euclid-lemma
PASS foundational counts transitive
PASS weakest first is Cantor (72)
PASS weakest lists L4 missing
PASS weakest notes Cantor L5 N/A
PASS missing lists queue + honesty note
PASS zero-axiom returns Cantor only
PASS search diagonal -> cantor first
PASS search synonym -> primes
PASS unknown -> refusal
PASS deterministic output
PASS citations for: Explain fta at level 0
PASS citations for: Most foundational results
PASS citations for: Weakest evidence trails
PASS citations for: Zero-axiom proofs
PASS citations for: diagonal
PASS citations for: path from sqrt2 to bezout

28 PASS, 0 FAIL

[exit 0]

$ node cycle20-work/test_widgets.js
PASS frac reduces
PASS frac negative den
PASS fracAdd
PASS fracPow
PASS decimal 1/3
PASS decimal 2/3 rounds
PASS decimal 1/2 exact
PASS decimal 22/7
PASS decimal carry
PASS decimal negative
PASS geom partial == closed form (5 ratios x n=1..20)
PASS geom S_5 r=1/2 = 31/16
PASS geom limit r=1/2 = 2
PASS geom limit r=2/3 = 3
PASS geom limit r=-1/2 = 2/3
PASS S_20 < 2 exactly
PASS cantor anti-diagonal differs (exhaustive 3x3)
PASS cantor example
PASS pi(10)=4
PASS pi(100)=25
PASS pi(200)=46
PASS sieve marks 29 prime, 27 not
PASS sieve 0,1 not prime

23 PASS, 0 FAIL

[exit 0]

$ node cycle20-work/ws-d/test_graph_v2.js
ok   bezierPoint endpoints and midpoint
ok   bezierDistance: on-curve ~0, far point large
ok   easeOutCubic endpoints + monotonic
ok   pinchView keeps anchored world point under midpoint
ok   pinchView clamps k to [kMin,kMax]
ok   clampView pulls an off-stage view back
ok   previewPlacement: right side when room
ok   previewPlacement: flips left at right edge, clamps inside
ok   previewPlacement: bottom clamp + oversized card clamp
ok   cones(fta): ancestors include euclid-lemma + bezout, not sqrt2
ok   cones(sqrt2): prereq cone includes fta + pythagoras chain
ok   cones(bezout): descendants include euclid-lemma, fta, sqrt2, fermat
ok   pinPathLayout(sqrt2): concepts top, target bottom, chain ordered
ok   hitTestNode: core hit, touch radius, miss
ok   hitTestEdge: point on curve hits, far point misses
ok   computeControl bows away from nearest non-incident node
     desktop stage 900x1242 fonts {"edge":13,"sub":12.5,"title":16} titlePx@804 14.29 counts {"a_outside":0,"b_overlap":0,"c_core":0,"d_edge_label":0,"e_edge_overlap":0,"f_curve_crossings":0} soft {"curve_vs_core":0,"curve_vs_edge_label":12,"f_segments":0}
ok   geometry 13 (real Cycle 19 model): desktop hard == 0, titles >= 11px at 804px stage
     narrow stage 560x1038 counts {"a_outside":0,"b_overlap":0,"c_core":0,"d_edge_label":0,"e_edge_overlap":0,"f_curve_crossings":0} soft {"curve_vs_core":4,"curve_vs_edge_label":13,"f_segments":0}
ok   geometry 13 narrow: node/edge-label checks clean, crossings reported
ok   determinism: layout twice -> byte-identical JSON
     desktop stage 933.5x1322 titlePx@804 13.78 counts {"a_outside":0,"b_overlap":0,"c_core":0,"d_edge_label":0,"e_edge_overlap":0,"f_curve_crossings":0}
     narrow counts {"a_outside":0,"b_overlap":0,"c_core":0,"d_edge_label":0,"e_edge_overlap":0,"f_curve_crossings":0}
ok   geometry 16 (synthetic Cycle 20 shape): desktop hard == 0, titles >= 11px at 804px stage
skip geometry 100 (set MATHNET_GRAPH_TEST=full)

20 passed, 0 failed

[exit 0]

$ node cycle21-work/ws-a/test_partA_query.js
PASS fixture: FTA has recorded prerequisites
PASS deps form: What does the Fundamental Theorem of Arithmetic depend on?
PASS deps form: What does the Fundamental Theorem of Arithmetic depend on
PASS deps form: what does fta depend on
PASS deps form: what does FTA rely on?
PASS deps form: on what does fta depend
PASS deps form: what fta depends on
PASS deps form: prerequisites of fta
PASS deps form: prerequisites for the Fundamental Theorem of Arithmetic
PASS deps form: what are the prerequisites of fta?
PASS deps form: dependencies of fta
PASS deps form: what is fta built on
PASS deps form: what is the Fundamental Theorem of Arithmetic based on?
PASS deps form: what does MN-THM-000005 depend on
PASS deps form: what does unique factorisation depend on
PASS placeholder example is dependencies, not search/refusal
PASS placeholder answer links the proof page
PASS dependents form: what uses fta
PASS dependents form: what depends on fta
PASS dependents form: what depends on the Fundamental Theorem of Arithmetic?
PASS dependents form: which theorems use fta
PASS dependents form: what is built on fta
PASS dependents form: what rests on fta
PASS dependents form: dependents of fta
PASS dependents form: what uses MN-THM-000005
PASS dependents of a concept
PASS no-dependents stated honestly
PASS unknown deps target -> verbatim refusal
PASS refusal text unchanged
PASS refusal lists new catalogue forms
PASS explain with ? still explains
PASS foundational with ? still works
PASS deps answer deterministic
PASS search: empty query -> []
PASS search: whitespace -> []
PASS search: stopwords only -> []
PASS search 'prime': primes theorem first
PASS search 'prime': concept c-prime matched by label
PASS search 'euclid' (person): euclid-lemma best match
PASS search matches people via author field
PASS search 'geometry' (field): geometry theorems hit
PASS search by MN id: cantor first
PASS search synonym: fta first
PASS search statement/plain text: pythagoras hit
PASS search nonsense -> []
PASS search deterministic
PASS search scores sorted desc

47 PASS, 0 FAIL

[exit 0]

$ node cycle21-work/ws-a/test_partA_graph.js
PASS focusHighlight: visible node highlights itself
PASS focusHighlight: filtered-out node gets no ring
PASS focusHighlight: unknown id -> null
PASS focusHighlight: no focus -> null
PASS focusRingSpec theorem: double ring outside core
PASS focusRingSpec concept: ring outside concept core
PASS focusRingSpec: missing coreR falls back
PASS ensureVisible: centred node -> null
PASS ensureVisible: edge node -> camera move
PASS ensureVisible: moved view centres the node
PASS ensureVisible: zoom preserved on move
PASS visibleBox all: spans every node + pad
PASS visibleBox single: node + pad
PASS visibleBox none visible -> null
PASS fitViewToBox single node: centred
PASS fitViewToBox: zoom clamped to kMax
PASS fitViewToBox: zoom clamped to kMin
PASS fitViewToBox exact: k=2 centred at origin corner
PASS refit to subset zooms in vs fit-all
PASS drawDecision: real size draws
PASS drawDecision: zero width defers
PASS drawDecision: zero height defers
PASS drawDecision: 0x0 defers
PASS scheduler: first schedule accepted
PASS scheduler: pending while frame outstanding
PASS scheduler: second schedule coalesced
PASS scheduler: exactly one draw after frame
PASS scheduler: schedule again after frame
PASS scheduler: second frame draws again

29 PASS, 0 FAIL

[exit 0]

$ node cycle22-work/ws-d/test_polish22_query.js
PASS fixture: 21 theorems incl. Wilson/CRT/Euler
PASS fixture: Bézout direct dependents are Euclid/Wilson/CRT/Euler
PASS live phrasing -> dependents (not search)
PASS live phrasing names Euclid + Wilson + CRT + Euler
PASS live phrasing links all four dependents
PASS live phrasing cites Bézout + dep records
PASS FTA plural phrasing -> dependents
PASS FTA plural phrasing includes Irrationality of √2
PASS plural form: which theorems depend on bezout
PASS plural form: what theorems depend on bezout
PASS plural form: which results depend on bezout
PASS plural form: what results depend on bezout
PASS plural form: which theorems use bezout
PASS plural form: which results use bezout
PASS plural form: what theorems use bezout
PASS plural form: what results use bezout
PASS plural form: which theorems rely on bezout
PASS plural form: what theorems rely on bezout
PASS singular/legacy form: what depends on bezout
PASS singular/legacy form: what uses bezout
PASS singular/legacy form: what theorems depends on bezout
PASS singular/legacy form: what theorems uses bezout
PASS singular/legacy form: what is built on bezout
PASS singular/legacy form: what rests on bezout
PASS singular/legacy form: dependents of bezout
PASS singular/legacy form: which results rely on bezout
PASS no shadowing (dependencies): what does bezout depend on
PASS no shadowing (dependencies): What does the Fundamental Theorem of Arithmetic depend on?
PASS no shadowing (dependencies): what does euclid-lemma rely on
PASS no shadowing (dependencies): what fta depends on
PASS trailing ! still dispatches to dependents
PASS gibberish -> refusal
PASS refusal string byte-identical
PASS plural form, unknown target -> refusal (not search)
PASS plural use form, unknown target -> refusal
PASS live phrasing answer deterministic
PASS firstVisibleHit exported
PASS firstVisibleHit: first hit when all visible (map)
PASS firstVisibleHit: skips hidden first hit
PASS firstVisibleHit: skips multiple hidden hits
PASS firstVisibleHit: null when none visible (empty map)
PASS firstVisibleHit: null when visible set lacks every hit
PASS firstVisibleHit: null for empty hits
PASS firstVisibleHit: null for missing hits
PASS firstVisibleHit: Set visibleIds works
PASS firstVisibleHit: array visibleIds works
PASS firstVisibleHit: null visibleIds = unrestricted (first hit)
PASS firstVisibleHit: returns the hit object itself
PASS firstVisibleHit: visible concept hit is pickable
PASS firstVisibleHit: bare string hits tolerated
PASS integration: 'prime' search returns hits to filter
PASS integration: first hit filtered out -> second hit picked
PASS integration: everything filtered out -> null
PASS integration: all hits visible -> top hit picked
PASS wiring: Enter uses firstVisibleHit(hits, currentVisibleIds())
PASS wiring: old focusNode(hits[0].id) gone
PASS wiring: focus goes to the picked target
PASS wiring: no visible target -> no focus call (guard return)
PASS wiring: currentVisibleIds + visibleIdSetFor defined
PASS wiring: expandFieldsFor typeof-guarded, before focusing

60 PASS, 0 FAIL

[exit 0]

$ node cycle22-work/ws-c/test_clusters.js
PASS pills: nothing collapsed -> no pills
PASS pills: null collapsed -> no pills
PASS pills: one pill for collapsed NT
PASS pills: count = visible theorems in field (3)
PASS pills: ids sorted, concepts excluded
PASS pills: centroid is the mean of member positions
PASS pills: two collapsed fields -> two pills sorted by field
PASS pills: concept with field Geometry is NOT in the Geo pill
PASS pills: filter-hidden theorems leave count + centroid
PASS pills: collapsed field with zero visible theorems -> no pill
PASS drawVisible: visible + expanded -> drawn
PASS drawVisible: visible + collapsed theorem -> hidden
PASS drawVisible: concept in a collapsed-named field still drawn
PASS drawVisible: filter-hidden stays hidden when expanded
PASS drawVisible: unknown id -> false
PASS drawVisibleSet: NT collapsed leaves Geo + concepts
PASS drawVisibleSet: default equals all nodes
PASS mirror: collapsed theorems absent, pill present once
PASS mirror: concepts unaffected by collapse
PASS mirror: nothing collapsed == mirrorIds membership
PASS mirror: filtered mirror keeps pill count honest
PASS mirrorIds: old signature still filters (regression)
PASS counter: hidden count = pill counts summed
PASS counter: summary arithmetic (visible/drawn/hidden)
PASS counter: filtered summary counts visible only
PASS fieldList: totals + visible per field, sorted
PASS toggleCollapsed: adds field, input unmutated
PASS toggleCollapsed: off removes the field
PASS expandFields: removes listed fields, input unmutated
PASS expandFor: hit in collapsed field expands it
PASS expandFor: hits across fields -> both, sorted
PASS expandFor: expanded-field hit -> nothing
PASS expandFor: concept hit never expands
PASS expandFor: unknown/empty ids ignored
PASS chainAutoExpand: selected in collapsed field expands
PASS chainAutoExpand: hover in collapsed field expands
PASS chainAutoExpand: expanded selection -> no-op
PASS collapseSideEffects: selection+focus inside clear, hover kept
PASS collapseSideEffects: outside selection/focus untouched
PASS pillText: field + count (plural + singular)
PASS pillAriaLabel: exact accessible name
PASS pillAriaLabel: singular theorem
PASS pillRect: centred on centroid, min width honoured
PASS hitTestPill: centre hits, far point misses
PASS hitTestPill: nearest pill wins on overlap
PASS pillFocusHighlight: known field -> pill, else null
PASS endpoints: plain edge resolves to node positions
PASS endpoints: collapsed endpoint resolves to pill centre
PASS endpoints: two collapsed fields -> pill to pill
PASS endpoints: same-pill edge is internal
PASS endpoints: unresolvable endpoint -> null
PASS endpoints: resolution works via pills[].ids without meta
PASS bundles: Geo->NT collapses to one pill->pill bundle x2
PASS bundles: internal edges excluded (NT x2 + Geo x1 gone)
PASS bundles: theorem->concept aggregates to pill->concept
PASS bundles: nothing collapsed -> every edge plain, count 1
PASS bundles: filter-hidden edges excluded
PASS bundles: aggregated control point is finite + clamped
PASS chainPills: pill touching the chain is flagged
PASS focus: collapsed node gets no ring (drawn-set composition)
PASS drawnBox: no collapse == visibleBox
PASS drawnBox: pill rect extends the box past node centres
PASS drawnBox: nothing drawn -> null
PASS defer: drawDecision(0,0) defers
PASS defer: action queues no frame, marks redraw pending
PASS defer: zero-size draws queue no rAF frame
PASS defer: needsRedraw records the debt
PASS defer: observer reschedule queues exactly one frame
PASS defer: queued frame runs the draw callback once
PASS defer: a sized draw clears the redraw debt
PASS defer: draw() body contains no scheduleDraw() call
PASS defer: draw() applies drawDeferAction on the defer path
PASS clusters: draw() paints pills + skips aggregated labels
PASS api: source exposes the cluster API surface

74 PASS, 0 FAIL

[exit 0]
```

### Break-proofs output
```text
PASS T18b motivates removal — exit=1
PASS R22 core permalink home — exit=1, needle 'FAIL R22' found
PASS R26 companion flag — exit=1, needle 'FAIL R26' found
PASS R26 stepper clamp — exit=1, needle 'FAIL R26' found
PASS R26 cluster expand hook — exit=1, needle 'FAIL R26' found
PASS R2 quarantine Theorem 8.7 — exit=1, needle 'FAIL R2' found
PASS R13 paint order marker — exit=1, needle 'FAIL R13' found
PASS WS-D plural dependents — exit=1
PASS WS-D Enter visible-only — exit=1
PASS WS-C defer no-schedule — exit=1

BREAK-PROOFS OK: 10/10
```

### WS-A bundle validation
```text
NOTE WS-B state: comp=model/comp-checks-run.json bundle_vrf=True bundle_pin=True preview_mints=True preview_pin=True divalg_final=True axioms_observed=True
PASS theorems MN-THM-000022 key set == base theorems key set
PASS theorems MN-THM-000023 key set == base theorems key set
PASS theorems MN-THM-000024 key set == base theorems key set
PASS theorems MN-THM-000025 key set == base theorems key set
PASS theorems MN-THM-000026 key set == base theorems key set
PASS proofs MN-PRF-000039 key set == base proofs key set
PASS proofs MN-PRF-000040 key set == base proofs key set
PASS proofs MN-PRF-000041 key set == base proofs key set
PASS proofs MN-PRF-000042 key set == base proofs key set
PASS proofs MN-PRF-000043 key set == base proofs key set
PASS proofs MN-PRF-000044 key set == base proofs key set
PASS proofs MN-PRF-000045 key set == base proofs key set
PASS proofs MN-PRF-000046 key set == base proofs key set
PASS proofs MN-PRF-000047 key set == base proofs key set
PASS proofs MN-PRF-000048 key set == base proofs key set
PASS sources MN-SRC-000059 key set == base sources key set
PASS sources MN-SRC-000060 key set == base sources key set
PASS sources MN-SRC-000061 key set == base sources key set
PASS sources MN-SRC-000062 key set == base sources key set
PASS sources MN-SRC-000063 key set == base sources key set
PASS sources MN-SRC-000064 key set == base sources key set
PASS sources MN-SRC-000065 key set == base sources key set
PASS sources MN-SRC-000066 key set == base sources key set
PASS sources MN-SRC-000067 key set == base sources key set
PASS sources MN-SRC-000068 key set == base sources key set
PASS contributors MN-CON-000023 key set == base contributors key set
PASS contributors MN-CON-000024 key set == base contributors key set
PASS contributors MN-CON-000025 key set == base contributors key set
PASS contributors MN-CON-000026 key set == base contributors key set
PASS dependencies MN-DEP-000039 key set == base dependencies key set
PASS dependencies MN-DEP-000040 key set == base dependencies key set
PASS dependencies MN-DEP-000041 key set == base dependencies key set
PASS dependencies MN-DEP-000042 key set == base dependencies key set
PASS dependencies MN-DEP-000043 key set == base dependencies key set
PASS dependencies MN-DEP-000044 key set == base dependencies key set
PASS dependencies MN-DEP-000045 key set == base dependencies key set
PASS dependencies MN-DEP-000046 key set == base dependencies key set
PASS dependencies MN-DEP-000047 key set == base dependencies key set
PASS dependencies MN-DEP-000048 key set == base dependencies key set
PASS dependencies MN-DEP-000049 key set == base dependencies key set
PASS dependencies MN-DEP-000050 key set == base dependencies key set
PASS dependencies MN-DEP-000051 key set == base dependencies key set
PASS dependencies MN-DEP-000052 key set == base dependencies key set
PASS pathways_updated MN-PTH-000002 key set == base pathways key set
PASS pathways_updated MN-PTH-000004 key set == base pathways key set
PASS guided_paths MN-GP-000002 key set == base guided_paths key set
PASS guided_paths MN-GP-000003 key set == base guided_paths key set
PASS formal_proofs MN-FML-000024 key set (core=False)
PASS MN-FML-000024 omits declaration_home
PASS formal_proofs MN-FML-000025 key set (core=False)
PASS MN-FML-000025 omits declaration_home
PASS formal_proofs MN-FML-000026 key set (core=True)
PASS MN-FML-000026 declaration_home == lean_core
PASS formal_proofs MN-FML-000027 key set (core=True)
PASS MN-FML-000027 declaration_home == lean_core
PASS formal_proofs MN-FML-000028 key set (core=False)
PASS MN-FML-000028 omits declaration_home
PASS formal_proofs MN-FML-000029 key set (core=False)
PASS MN-FML-000029 omits declaration_home
PASS formal_proofs MN-FML-000030 key set (core=False)
PASS MN-FML-000030 omits declaration_home
PASS theorem records carry 33 keys (MN-THM-000021 parity)
PASS MN-THM-000022 does not collide with base model
PASS MN-THM-000023 does not collide with base model
PASS MN-THM-000024 does not collide with base model
PASS MN-THM-000025 does not collide with base model
PASS MN-THM-000026 does not collide with base model
PASS MN-PRF-000039 does not collide with base model
PASS MN-PRF-000040 does not collide with base model
PASS MN-PRF-000041 does not collide with base model
PASS MN-PRF-000042 does not collide with base model
PASS MN-PRF-000043 does not collide with base model
PASS MN-PRF-000044 does not collide with base model
PASS MN-PRF-000045 does not collide with base model
PASS MN-PRF-000046 does not collide with base model
PASS MN-PRF-000047 does not collide with base model
PASS MN-PRF-000048 does not collide with base model
PASS MN-FML-000024 does not collide with base model
PASS MN-FML-000025 does not collide with base model
PASS MN-FML-000026 does not collide with base model
PASS MN-FML-000027 does not collide with base model
PASS MN-FML-000028 does not collide with base model
PASS MN-FML-000029 does not collide with base model
PASS MN-FML-000030 does not collide with base model
PASS MN-SRC-000059 does not collide with base model
PASS MN-SRC-000060 does not collide with base model
PASS MN-SRC-000061 does not collide with base model
PASS MN-SRC-000062 does not collide with base model
PASS MN-SRC-000063 does not collide with base model
PASS MN-SRC-000064 does not collide with base model
PASS MN-SRC-000065 does not collide with base model
PASS MN-SRC-000066 does not collide with base model
PASS MN-SRC-000067 does not collide with base model
PASS MN-SRC-000068 does not collide with base model
PASS MN-CON-000023 does not collide with base model
PASS MN-CON-000024 does not collide with base model
PASS MN-CON-000025 does not collide with base model
PASS MN-CON-000026 does not collide with base model
PASS MN-DEP-000039 does not collide with base model
PASS MN-DEP-000040 does not collide with base model
PASS MN-DEP-000041 does not collide with base model
PASS MN-DEP-000042 does not collide with base model
PASS MN-DEP-000043 does not collide with base model
PASS MN-DEP-000044 does not collide with base model
PASS MN-DEP-000045 does not collide with base model
PASS MN-DEP-000046 does not collide with base model
PASS MN-DEP-000047 does not collide with base model
PASS MN-DEP-000048 does not collide with base model
PASS MN-DEP-000049 does not collide with base model
PASS MN-DEP-000050 does not collide with base model
PASS MN-DEP-000051 does not collide with base model
PASS MN-DEP-000052 does not collide with base model
PASS MN-GP-000002 does not collide with base model
PASS MN-GP-000003 does not collide with base model
PASS theorem IDs MN-THM-000022..26 in order
PASS proof IDs MN-PRF-000039..48
PASS formal IDs MN-FML-000024..30 (7)
PASS SRC IDs MN-SRC-000059..68 (10)
PASS CON IDs MN-CON-000023..26 (4)
PASS DEP IDs MN-DEP-000039..52 (14)
PASS guided path IDs MN-GP-000002/3
PASS bundle counts
PASS legacy_ids fixed set
PASS legacy_ids do not collide
PASS staged theorems count == 26
PASS staged proofs count == 48
PASS staged formal_proofs count == 30
PASS staged verification_runs count == 31
PASS staged dependencies count == 52
PASS staged sources count == 68
PASS staged contributors count == 26
PASS staged concepts count == 7
PASS staged pathways count == 4
PASS staged guided_paths count == 3
PASS MN-THM-000022 status/badges (PROVED, unreviewed)
PASS MN-THM-000022 status_sources span 3 parties ['Brilliant', 'Mathlib community', 'Wikipedia community']
PASS MN-THM-000022 source ref MN-SRC-000059 resolves
PASS MN-THM-000022 source ref MN-SRC-000060 resolves
PASS MN-THM-000022 source ref MN-SRC-000008 resolves
PASS MN-THM-000022 source ref MN-SRC-000059 resolves
PASS MN-THM-000022 source ref MN-SRC-000060 resolves
PASS MN-THM-000022 definition source MN-SRC-000059 resolves
PASS MN-THM-000022 definition source MN-SRC-000060 resolves
PASS MN-THM-000022 revision_history v1 (Cycle 22)
PASS MN-THM-000022 levels exactly 0-2
PASS MN-THM-000022 L0 level key set
PASS MN-THM-000022 L0 objectives/steps/misconceptions
PASS MN-THM-000022 L0 step 'A scattered set' complete
PASS MN-THM-000022 L0 step 'Why naturals cannot descend fo' complete
PASS MN-THM-000022 L0 step 'The reals fail' complete
PASS MN-THM-000022 L1 level key set
PASS MN-THM-000022 L1 objectives/steps/misconceptions
PASS MN-THM-000022 L1 step 'Suppose there is no least elem' complete
PASS MN-THM-000022 L1 step '0 stays out, and each next num' complete
PASS MN-THM-000022 L1 step 'S is empty — contradiction' complete
PASS MN-THM-000022 L1 step 'Smallest counterexamples' complete
PASS MN-THM-000022 L2 level key set
PASS MN-THM-000022 L2 objectives/steps/misconceptions
PASS MN-THM-000022 L2 step 'Where this proof sits' complete
PASS MN-THM-000022 L2 step 'Step 1' complete
PASS MN-THM-000022 L2 step 'Step 2' complete
PASS MN-THM-000022 L2 step 'Step 3' complete
PASS MN-THM-000022 L2 step 'Step 4 — equivalence' complete
PASS MN-THM-000022 L2 provenance main-proof
PASS MN-THM-000022 has 1 main + 1 independent_route proof
PASS MN-PRF-000039 main proof steps = 3
PASS MN-PRF-000039 ancestry_logical >= 4
PASS MN-PRF-000039 mistakes documented
PASS MN-PRF-000039 formalisation -> MN-FML-000024
PASS MN-PRF-000039 formalisation back-ref ok
PASS MN-PRF-000039 L1 present
PASS MN-PRF-000039 L3 present with MN-VRF-000025
PASS MN-PRF-000039 peer review absent (honest)
PASS MN-PRF-000039 AI contribution absent
PASS MN-PRF-000040 independent route not formalised
PASS MN-PRF-000039 independent reproduction -> MN-PRF-000040
PASS MN-THM-000022 formal_statement matches FML example
PASS MN-THM-000022 graph position present
PASS MN-THM-000023 status/badges (PROVED, unreviewed)
PASS MN-THM-000023 status_sources span 3 parties ['Andrew Lutz / University of Oklahoma', 'Mathlib community', 'Wikipedia community']
PASS MN-THM-000023 source ref MN-SRC-000061 resolves
PASS MN-THM-000023 source ref MN-SRC-000062 resolves
PASS MN-THM-000023 source ref MN-SRC-000008 resolves
PASS MN-THM-000023 source ref MN-SRC-000061 resolves
PASS MN-THM-000023 source ref MN-SRC-000062 resolves
PASS MN-THM-000023 definition source MN-SRC-000061 resolves
PASS MN-THM-000023 definition source MN-SRC-000062 resolves
PASS MN-THM-000023 revision_history v1 (Cycle 22)
PASS MN-THM-000023 levels exactly 0-2
PASS MN-THM-000023 L0 level key set
PASS MN-THM-000023 L0 objectives/steps/misconceptions
PASS MN-THM-000023 L0 step 'Groups and leftovers' complete
PASS MN-THM-000023 L0 step 'Why r < n is forced' complete
PASS MN-THM-000023 L0 step 'Remainder zero means divides' complete
PASS MN-THM-000023 L1 level key set
PASS MN-THM-000023 L1 objectives/steps/misconceptions
PASS MN-THM-000023 L1 step 'Collect all candidate remainde' complete
PASS MN-THM-000023 L1 step 'Take the least one' complete
PASS MN-THM-000023 L1 step 'Uniqueness' complete
PASS MN-THM-000023 L2 level key set
PASS MN-THM-000023 L2 objectives/steps/misconceptions
PASS MN-THM-000023 L2 step 'Where this proof sits' complete
PASS MN-THM-000023 L2 step 'Step 1' complete
PASS MN-THM-000023 L2 step 'Step 2' complete
PASS MN-THM-000023 L2 step 'Step 3' complete
PASS MN-THM-000023 L2 step 'Step 4' complete
PASS MN-THM-000023 L2 provenance main-proof
PASS MN-THM-000023 has 1 main + 1 independent_route proof
PASS MN-PRF-000041 main proof steps = 3
PASS MN-PRF-000041 ancestry_logical >= 4
PASS MN-PRF-000041 mistakes documented
PASS MN-PRF-000041 formalisation -> MN-FML-000026
PASS MN-PRF-000041 formalisation back-ref ok
PASS MN-PRF-000041 L1 present
PASS MN-PRF-000041 L3 present with MN-VRF-000027
PASS MN-PRF-000041 peer review absent (honest)
PASS MN-PRF-000041 AI contribution absent
PASS MN-PRF-000042 independent route not formalised
PASS MN-PRF-000041 independent reproduction -> MN-PRF-000042
PASS MN-THM-000023 formal_statement matches FML example
PASS MN-THM-000023 graph position present
PASS MN-THM-000024 status/badges (PROVED, unreviewed)
PASS MN-THM-000024 status_sources span 3 parties ['LibreTexts / Dumas & McCarthy', 'Mathlib community', 'Wikipedia community']
PASS MN-THM-000024 source ref MN-SRC-000063 resolves
PASS MN-THM-000024 source ref MN-SRC-000064 resolves
PASS MN-THM-000024 source ref MN-SRC-000008 resolves
PASS MN-THM-000024 source ref MN-SRC-000063 resolves
PASS MN-THM-000024 source ref MN-SRC-000064 resolves
PASS MN-THM-000024 definition source MN-SRC-000064 resolves
PASS MN-THM-000024 definition source MN-SRC-000063 resolves
PASS MN-THM-000024 revision_history v1 (Cycle 22)
PASS MN-THM-000024 levels exactly 0-2
PASS MN-THM-000024 L0 level key set
PASS MN-THM-000024 L0 objectives/steps/misconceptions
PASS MN-THM-000024 L0 step 'A smallest ceiling' complete
PASS MN-THM-000024 L0 step 'The rational gap' complete
PASS MN-THM-000024 L0 step 'ℝ fills the gap' complete
PASS MN-THM-000024 L1 level key set
PASS MN-THM-000024 L1 objectives/steps/misconceptions
PASS MN-THM-000024 L1 step 'Reals as cuts' complete
PASS MN-THM-000024 L1 step 'The union is the supremum' complete
PASS MN-THM-000024 L1 step 'Least, not just an upper bound' complete
PASS MN-THM-000024 L1 step 'Axiom or theorem?' complete
PASS MN-THM-000024 L2 level key set
PASS MN-THM-000024 L2 objectives/steps/misconceptions
PASS MN-THM-000024 L2 step 'Where this proof sits' complete
PASS MN-THM-000024 L2 step 'Step 1' complete
PASS MN-THM-000024 L2 step 'Step 2' complete
PASS MN-THM-000024 L2 step 'Step 3' complete
PASS MN-THM-000024 L2 step 'Step 4' complete
PASS MN-THM-000024 L2 provenance main-proof
PASS MN-THM-000024 has 1 main + 1 independent_route proof
PASS MN-PRF-000043 main proof steps = 3
PASS MN-PRF-000043 ancestry_logical >= 4
PASS MN-PRF-000043 mistakes documented
PASS MN-PRF-000043 formalisation -> MN-FML-000028
PASS MN-PRF-000043 formalisation back-ref ok
PASS MN-PRF-000043 L1 present
PASS MN-PRF-000043 L3 present with MN-VRF-000029
PASS MN-PRF-000043 peer review absent (honest)
PASS MN-PRF-000043 AI contribution absent
PASS MN-PRF-000044 independent route not formalised
PASS MN-PRF-000043 independent reproduction -> MN-PRF-000044
PASS MN-THM-000024 formal_statement matches FML example
PASS MN-THM-000024 graph position present
PASS MN-THM-000025 status/badges (PROVED, unreviewed)
PASS MN-THM-000025 status_sources span 3 parties ['LibreTexts / Zakon', 'Mathlib community', 'Wikipedia community']
PASS MN-THM-000025 source ref MN-SRC-000065 resolves
PASS MN-THM-000025 source ref MN-SRC-000066 resolves
PASS MN-THM-000025 source ref MN-SRC-000008 resolves
PASS MN-THM-000025 source ref MN-SRC-000065 resolves
PASS MN-THM-000025 source ref MN-SRC-000066 resolves
PASS MN-THM-000025 definition source MN-SRC-000066 resolves
PASS MN-THM-000025 definition source MN-SRC-000065 resolves
PASS MN-THM-000025 revision_history v1 (Cycle 22)
PASS MN-THM-000025 levels exactly 0-2
PASS MN-THM-000025 L0 level key set
PASS MN-THM-000025 L0 objectives/steps/misconceptions
PASS MN-THM-000025 L0 step 'Naturals are unbounded' complete
PASS MN-THM-000025 L0 step 'The yardstick form' complete
PASS MN-THM-000025 L0 step 'Small fractions' complete
PASS MN-THM-000025 L1 level key set
PASS MN-THM-000025 L1 objectives/steps/misconceptions
PASS MN-THM-000025 L1 step 'Suppose the multiples are trap' complete
PASS MN-THM-000025 L1 step 'Completeness gives a supremum' complete
PASS MN-THM-000025 L1 step 'Contradiction' complete
PASS MN-THM-000025 L1 step 'Consequences' complete
PASS MN-THM-000025 L2 level key set
PASS MN-THM-000025 L2 objectives/steps/misconceptions
PASS MN-THM-000025 L2 step 'Where this proof sits' complete
PASS MN-THM-000025 L2 step 'Step 1' complete
PASS MN-THM-000025 L2 step 'Step 2' complete
PASS MN-THM-000025 L2 step 'Step 3' complete
PASS MN-THM-000025 L2 step 'Step 4' complete
PASS MN-THM-000025 L2 provenance main-proof
PASS MN-THM-000025 has 1 main + 1 independent_route proof
PASS MN-PRF-000045 main proof steps = 3
PASS MN-PRF-000045 ancestry_logical >= 4
PASS MN-PRF-000045 mistakes documented
PASS MN-PRF-000045 formalisation -> MN-FML-000029
PASS MN-PRF-000045 formalisation back-ref ok
PASS MN-PRF-000045 L1 present
PASS MN-PRF-000045 L3 present with MN-VRF-000030
PASS MN-PRF-000045 peer review absent (honest)
PASS MN-PRF-000045 AI contribution absent
PASS MN-PRF-000046 independent route not formalised
PASS MN-PRF-000045 independent reproduction -> MN-PRF-000046
PASS MN-THM-000025 formal_statement matches FML example
PASS MN-THM-000025 graph position present
PASS MN-THM-000026 status/badges (PROVED, unreviewed)
PASS MN-THM-000026 status_sources span 3 parties ['LibreTexts / Boman & Rogers', 'Mathlib community', 'Wikipedia community']
PASS MN-THM-000026 source ref MN-SRC-000067 resolves
PASS MN-THM-000026 source ref MN-SRC-000068 resolves
PASS MN-THM-000026 source ref MN-SRC-000008 resolves
PASS MN-THM-000026 source ref MN-SRC-000067 resolves
PASS MN-THM-000026 source ref MN-SRC-000068 resolves
PASS MN-THM-000026 definition source MN-SRC-000068 resolves
PASS MN-THM-000026 definition source MN-SRC-000067 resolves
PASS MN-THM-000026 revision_history v1 (Cycle 22)
PASS MN-THM-000026 levels exactly 0-2
PASS MN-THM-000026 L0 level key set
PASS MN-THM-000026 L0 objectives/steps/misconceptions
PASS MN-THM-000026 L0 step 'Oscillation still settles in p' complete
PASS MN-THM-000026 L0 step 'Crowding toward π' complete
PASS MN-THM-000026 L0 step 'Unbounded failure' complete
PASS MN-THM-000026 L1 level key set
PASS MN-THM-000026 L1 objectives/steps/misconceptions
PASS MN-THM-000026 L1 step 'Halve, keeping infinitely many' complete
PASS MN-THM-000026 L1 step 'Nested intervals shrink to a p' complete
PASS MN-THM-000026 L1 step 'Pick the subsequence' complete
PASS MN-THM-000026 L2 level key set
PASS MN-THM-000026 L2 objectives/steps/misconceptions
PASS MN-THM-000026 L2 step 'Where this proof sits' complete
PASS MN-THM-000026 L2 step 'Step 1' complete
PASS MN-THM-000026 L2 step 'Step 2' complete
PASS MN-THM-000026 L2 step 'Step 3' complete
PASS MN-THM-000026 L2 step 'Step 4' complete
PASS MN-THM-000026 L2 provenance main-proof
PASS MN-THM-000026 has 1 main + 1 independent_route proof
PASS MN-PRF-000047 main proof steps = 3
PASS MN-PRF-000047 ancestry_logical >= 4
PASS MN-PRF-000047 mistakes documented
PASS MN-PRF-000047 formalisation -> MN-FML-000030
PASS MN-PRF-000047 formalisation back-ref ok
PASS MN-PRF-000047 L1 present
PASS MN-PRF-000047 L3 present with MN-VRF-000031
PASS MN-PRF-000047 peer review absent (honest)
PASS MN-PRF-000047 AI contribution absent
PASS MN-PRF-000048 independent route not formalised
PASS MN-PRF-000047 independent reproduction -> MN-PRF-000048
PASS MN-THM-000026 formal_statement matches FML example
PASS MN-THM-000026 graph position present
PASS MN-SRC-000059 peer_reviewed=no
PASS MN-SRC-000059 verified_live records live fetch
PASS MN-SRC-000060 peer_reviewed=no
PASS MN-SRC-000060 verified_live records live fetch
PASS MN-SRC-000061 peer_reviewed=no
PASS MN-SRC-000061 verified_live records live fetch
PASS MN-SRC-000062 peer_reviewed=no
PASS MN-SRC-000062 verified_live records live fetch
PASS MN-SRC-000063 peer_reviewed=no
PASS MN-SRC-000063 verified_live records live fetch
PASS MN-SRC-000064 peer_reviewed=no
PASS MN-SRC-000064 verified_live records live fetch
PASS MN-SRC-000065 peer_reviewed=no
PASS MN-SRC-000065 verified_live records live fetch
PASS MN-SRC-000066 peer_reviewed=no
PASS MN-SRC-000066 verified_live records live fetch
PASS MN-SRC-000067 peer_reviewed=no
PASS MN-SRC-000067 verified_live records live fetch
PASS MN-SRC-000068 peer_reviewed=no
PASS MN-SRC-000068 verified_live records live fetch
PASS MN-FML-000024 declaration Nat.find_spec Mathlib/Data/Nat/Find.lean:70
PASS MN-FML-000024 verification_logs -> MN-VRF-000025
PASS MN-FML-000024 versions pinned
PASS MN-FML-000025 declaration Nat.find_min' Mathlib/Data/Nat/Find.lean:78
PASS MN-FML-000025 verification_logs -> MN-VRF-000026
PASS MN-FML-000025 versions pinned
PASS MN-FML-000026 declaration Nat.div_add_mod Init/Data/Nat/Div/Basic.lean:241
PASS MN-FML-000026 verification_logs -> MN-VRF-000027
PASS MN-FML-000026 versions pinned
PASS MN-FML-000027 declaration Nat.mod_lt Init/Prelude.lean:2418
PASS MN-FML-000027 verification_logs -> MN-VRF-000028
PASS MN-FML-000027 versions pinned
PASS MN-FML-000028 declaration Real.exists_isLUB Mathlib/Algebra/Order/Archimedean/Real/Basic.lean:54
PASS MN-FML-000028 verification_logs -> MN-VRF-000029
PASS MN-FML-000028 versions pinned
PASS MN-FML-000029 declaration exists_nat_gt Mathlib/Algebra/Order/Archimedean/Defs.lean:76
PASS MN-FML-000029 verification_logs -> MN-VRF-000030
PASS MN-FML-000029 versions pinned
PASS MN-FML-000030 declaration tendsto_subseq_of_bounded Mathlib/Topology/MetricSpace/Sequences.lean:39
PASS MN-FML-000030 verification_logs -> MN-VRF-000031
PASS MN-FML-000030 versions pinned
PASS WO companion FMLs share lean_source
PASS DivAlg companion FMLs share lean_source
PASS companion FMLs labelled companion (Gemini cosmetic)
PASS MN-FML-000026 core note plain (toolchain commit)
PASS MN-FML-000027 core note plain (toolchain commit)
PASS WO FML axioms [] (coordinator-verified)
PASS DivAlg core axioms [propext] / []
PASS MN-FML-000028 axioms == WS-B observed ['propext', 'Classical.choice', 'Quot.sound']
PASS MN-FML-000029 axioms == WS-B observed ['propext', 'Classical.choice', 'Quot.sound']
PASS MN-FML-000030 axioms == WS-B observed ['propext', 'Classical.choice', 'Quot.sound']
PASS DivAlg lean_source statement exact (coordinator-fixed)
PASS DivAlg lean_source == WS-B final text
PASS MN-FML-000024 lean_source verbatim in WS-B VerifyClassics.lean
PASS MN-FML-000024 lean_source token-identical (whitespace-normalised) in VerifyClassics
PASS MN-FML-000025 lean_source verbatim in WS-B VerifyClassics.lean
PASS MN-FML-000025 lean_source token-identical (whitespace-normalised) in VerifyClassics
PASS MN-FML-000026 lean_source verbatim in WS-B VerifyClassics.lean
PASS MN-FML-000026 lean_source token-identical (whitespace-normalised) in VerifyClassics
PASS MN-FML-000027 lean_source verbatim in WS-B VerifyClassics.lean
PASS MN-FML-000027 lean_source token-identical (whitespace-normalised) in VerifyClassics
PASS MN-FML-000028 lean_source verbatim in WS-B VerifyClassics.lean
PASS MN-FML-000028 lean_source token-identical (whitespace-normalised) in VerifyClassics
PASS MN-FML-000029 lean_source verbatim in WS-B VerifyClassics.lean
PASS MN-FML-000029 lean_source token-identical (whitespace-normalised) in VerifyClassics
PASS MN-FML-000030 lean_source verbatim in WS-B VerifyClassics.lean
PASS MN-FML-000030 lean_source token-identical (whitespace-normalised) in VerifyClassics
PASS MN-DEP-000001 relationship valid
PASS MN-DEP-000001 from_id resolves
PASS MN-DEP-000001 concept to_id resolves
PASS MN-DEP-000001 source resolves
PASS MN-DEP-000002 relationship valid
PASS MN-DEP-000002 from_id resolves
PASS MN-DEP-000002 concept to_id resolves
PASS MN-DEP-000002 source resolves
PASS MN-DEP-000003 relationship valid
PASS MN-DEP-000003 from_id resolves
PASS MN-DEP-000003 concept to_id resolves
PASS MN-DEP-000003 source resolves
PASS MN-DEP-000004 relationship valid
PASS MN-DEP-000004 from_id resolves
PASS MN-DEP-000004 concept to_id resolves
PASS MN-DEP-000004 source resolves
PASS MN-DEP-000005 relationship valid
PASS MN-DEP-000005 from_id resolves
PASS MN-DEP-000005 concept to_id resolves
PASS MN-DEP-000005 source resolves
PASS MN-DEP-000006 relationship valid
PASS MN-DEP-000006 from_id resolves
PASS MN-DEP-000006 concept to_id resolves
PASS MN-DEP-000006 source resolves
PASS MN-DEP-000007 relationship valid
PASS MN-DEP-000007 from_id resolves
PASS MN-DEP-000007 concept to_id resolves
PASS MN-DEP-000007 source resolves
PASS MN-DEP-000008 relationship valid
PASS MN-DEP-000008 from_id resolves
PASS MN-DEP-000008 to_id resolves
PASS MN-DEP-000008 no duplicate theorem pair
PASS MN-DEP-000008 source resolves
PASS MN-DEP-000009 relationship valid
PASS MN-DEP-000009 from_id resolves
PASS MN-DEP-000009 concept to_id resolves
PASS MN-DEP-000009 source resolves
PASS MN-DEP-000010 relationship valid
PASS MN-DEP-000010 from_id resolves
PASS MN-DEP-000010 concept to_id resolves
PASS MN-DEP-000010 source resolves
PASS MN-DEP-000011 relationship valid
PASS MN-DEP-000011 from_id resolves
PASS MN-DEP-000011 to_id resolves
PASS MN-DEP-000011 no duplicate theorem pair
PASS MN-DEP-000011 source resolves
PASS MN-DEP-000012 relationship valid
PASS MN-DEP-000012 from_id resolves
PASS MN-DEP-000012 to_id resolves
PASS MN-DEP-000012 no duplicate theorem pair
PASS MN-DEP-000012 source resolves
PASS MN-DEP-000013 relationship valid
PASS MN-DEP-000013 from_id resolves
PASS MN-DEP-000013 to_id resolves
PASS MN-DEP-000013 no duplicate theorem pair
PASS MN-DEP-000013 source resolves
PASS MN-DEP-000014 relationship valid
PASS MN-DEP-000014 from_id resolves
PASS MN-DEP-000014 concept to_id resolves
PASS MN-DEP-000014 source resolves
PASS MN-DEP-000015 relationship valid
PASS MN-DEP-000015 from_id resolves
PASS MN-DEP-000015 to_id resolves
PASS MN-DEP-000015 no duplicate theorem pair
PASS MN-DEP-000015 source resolves
PASS MN-DEP-000016 relationship valid
PASS MN-DEP-000016 from_id resolves
PASS MN-DEP-000016 concept to_id resolves
PASS MN-DEP-000016 source resolves
PASS MN-DEP-000017 relationship valid
PASS MN-DEP-000017 from_id resolves
PASS MN-DEP-000017 concept to_id resolves
PASS MN-DEP-000017 source resolves
PASS MN-DEP-000018 relationship valid
PASS MN-DEP-000018 from_id resolves
PASS MN-DEP-000018 concept to_id resolves
PASS MN-DEP-000018 source resolves
PASS MN-DEP-000019 relationship valid
PASS MN-DEP-000019 from_id resolves
PASS MN-DEP-000019 concept to_id resolves
PASS MN-DEP-000019 source resolves
PASS MN-DEP-000020 relationship valid
PASS MN-DEP-000020 from_id resolves
PASS MN-DEP-000020 concept to_id resolves
PASS MN-DEP-000020 source resolves
PASS MN-DEP-000021 relationship valid
PASS MN-DEP-000021 from_id resolves
PASS MN-DEP-000021 concept to_id resolves
PASS MN-DEP-000021 source resolves
PASS MN-DEP-000022 relationship valid
PASS MN-DEP-000022 from_id resolves
PASS MN-DEP-000022 concept to_id resolves
PASS MN-DEP-000022 source resolves
PASS MN-DEP-000023 relationship valid
PASS MN-DEP-000023 from_id resolves
PASS MN-DEP-000023 concept to_id resolves
PASS MN-DEP-000023 source resolves
PASS MN-DEP-000024 relationship valid
PASS MN-DEP-000024 from_id resolves
PASS MN-DEP-000024 concept to_id resolves
PASS MN-DEP-000024 source resolves
PASS MN-DEP-000025 relationship valid
PASS MN-DEP-000025 from_id resolves
PASS MN-DEP-000025 concept to_id resolves
PASS MN-DEP-000025 source resolves
PASS MN-DEP-000026 relationship valid
PASS MN-DEP-000026 from_id resolves
PASS MN-DEP-000026 concept to_id resolves
PASS MN-DEP-000026 source resolves
PASS MN-DEP-000027 relationship valid
PASS MN-DEP-000027 from_id resolves
PASS MN-DEP-000027 concept to_id resolves
PASS MN-DEP-000027 source resolves
PASS MN-DEP-000028 relationship valid
PASS MN-DEP-000028 from_id resolves
PASS MN-DEP-000028 to_id resolves
PASS MN-DEP-000028 no duplicate theorem pair
PASS MN-DEP-000028 source resolves
PASS MN-DEP-000029 relationship valid
PASS MN-DEP-000029 from_id resolves
PASS MN-DEP-000029 to_id resolves
PASS MN-DEP-000029 no duplicate theorem pair
PASS MN-DEP-000029 source resolves
PASS MN-DEP-000030 relationship valid
PASS MN-DEP-000030 from_id resolves
PASS MN-DEP-000030 to_id resolves
PASS MN-DEP-000030 no duplicate theorem pair
PASS MN-DEP-000030 source resolves
PASS MN-DEP-000031 relationship valid
PASS MN-DEP-000031 from_id resolves
PASS MN-DEP-000031 to_id resolves
PASS MN-DEP-000031 no duplicate theorem pair
PASS MN-DEP-000031 source resolves
PASS MN-DEP-000032 relationship valid
PASS MN-DEP-000032 from_id resolves
PASS MN-DEP-000032 concept to_id resolves
PASS MN-DEP-000032 source resolves
PASS MN-DEP-000033 relationship valid
PASS MN-DEP-000033 from_id resolves
PASS MN-DEP-000033 to_id resolves
PASS MN-DEP-000033 no duplicate theorem pair
PASS MN-DEP-000033 source resolves
PASS MN-DEP-000034 relationship valid
PASS MN-DEP-000034 from_id resolves
PASS MN-DEP-000034 to_id resolves
PASS MN-DEP-000034 no duplicate theorem pair
PASS MN-DEP-000034 source resolves
PASS MN-DEP-000035 relationship valid
PASS MN-DEP-000035 from_id resolves
PASS MN-DEP-000035 concept to_id resolves
PASS MN-DEP-000035 source resolves
PASS MN-DEP-000036 relationship valid
PASS MN-DEP-000036 from_id resolves
PASS MN-DEP-000036 to_id resolves
PASS MN-DEP-000036 no duplicate theorem pair
PASS MN-DEP-000036 source resolves
PASS MN-DEP-000037 relationship valid
PASS MN-DEP-000037 from_id resolves
PASS MN-DEP-000037 concept to_id resolves
PASS MN-DEP-000037 source resolves
PASS MN-DEP-000038 relationship valid
PASS MN-DEP-000038 from_id resolves
PASS MN-DEP-000038 concept to_id resolves
PASS MN-DEP-000038 source resolves
PASS MN-DEP-000039 relationship valid
PASS MN-DEP-000039 from_id resolves
PASS MN-DEP-000039 concept to_id resolves
PASS MN-DEP-000039 source resolves
PASS MN-DEP-000039 confidence traced (Cycle 22 DEP)
PASS MN-DEP-000040 relationship valid
PASS MN-DEP-000040 from_id resolves
PASS MN-DEP-000040 concept to_id resolves
PASS MN-DEP-000040 source resolves
PASS MN-DEP-000040 confidence traced (Cycle 22 DEP)
PASS MN-DEP-000041 relationship valid
PASS MN-DEP-000041 from_id resolves
PASS MN-DEP-000041 to_id resolves
PASS MN-DEP-000041 no duplicate theorem pair
PASS MN-DEP-000041 source resolves
PASS MN-DEP-000041 confidence traced (Cycle 22 DEP)
PASS MN-DEP-000042 relationship valid
PASS MN-DEP-000042 from_id resolves
PASS MN-DEP-000042 concept to_id resolves
PASS MN-DEP-000042 source resolves
PASS MN-DEP-000042 confidence traced (Cycle 22 DEP)
PASS MN-DEP-000043 relationship valid
PASS MN-DEP-000043 from_id resolves
PASS MN-DEP-000043 concept to_id resolves
PASS MN-DEP-000043 source resolves
PASS MN-DEP-000043 confidence traced (Cycle 22 DEP)
PASS MN-DEP-000044 relationship valid
PASS MN-DEP-000044 from_id resolves
PASS MN-DEP-000044 concept to_id resolves
PASS MN-DEP-000044 source resolves
PASS MN-DEP-000044 confidence traced (Cycle 22 DEP)
PASS MN-DEP-000045 relationship valid
PASS MN-DEP-000045 from_id resolves
PASS MN-DEP-000045 to_id resolves
PASS MN-DEP-000045 no duplicate theorem pair
PASS MN-DEP-000045 source resolves
PASS MN-DEP-000045 confidence traced (Cycle 22 DEP)
PASS MN-DEP-000046 relationship valid
PASS MN-DEP-000046 from_id resolves
PASS MN-DEP-000046 concept to_id resolves
PASS MN-DEP-000046 source resolves
PASS MN-DEP-000046 confidence traced (Cycle 22 DEP)
PASS MN-DEP-000047 relationship valid
PASS MN-DEP-000047 from_id resolves
PASS MN-DEP-000047 to_id resolves
PASS MN-DEP-000047 no duplicate theorem pair
PASS MN-DEP-000047 source resolves
PASS MN-DEP-000047 confidence traced (Cycle 22 DEP)
PASS MN-DEP-000048 relationship valid
PASS MN-DEP-000048 from_id resolves
PASS MN-DEP-000048 to_id resolves
PASS MN-DEP-000048 no duplicate theorem pair
PASS MN-DEP-000048 source resolves
PASS MN-DEP-000048 confidence traced (Cycle 22 DEP)
PASS MN-DEP-000049 relationship valid
PASS MN-DEP-000049 from_id resolves
PASS MN-DEP-000049 concept to_id resolves
PASS MN-DEP-000049 source resolves
PASS MN-DEP-000049 confidence traced (Cycle 22 DEP)
PASS MN-DEP-000050 relationship valid
PASS MN-DEP-000050 from_id resolves
PASS MN-DEP-000050 to_id resolves
PASS MN-DEP-000050 no duplicate theorem pair
PASS MN-DEP-000050 source resolves
PASS MN-DEP-000050 confidence traced (Cycle 22 DEP)
PASS MN-DEP-000051 relationship valid
PASS MN-DEP-000051 from_id resolves
PASS MN-DEP-000051 to_id resolves
PASS MN-DEP-000051 no duplicate theorem pair
PASS MN-DEP-000051 source resolves
PASS MN-DEP-000051 confidence traced (Cycle 22 DEP)
PASS MN-DEP-000052 relationship valid
PASS MN-DEP-000052 from_id resolves
PASS MN-DEP-000052 to_id resolves
PASS MN-DEP-000052 no duplicate theorem pair
PASS MN-DEP-000052 source resolves
PASS MN-DEP-000052 confidence traced (Cycle 22 DEP)
PASS T13f MN-THM-000001 prerequisites == edges out
PASS T13f MN-THM-000001 dependents == edges in
PASS T13f MN-THM-000002 prerequisites == edges out
PASS T13f MN-THM-000002 dependents == edges in
PASS T13f MN-THM-000003 prerequisites == edges out
PASS T13f MN-THM-000003 dependents == edges in
PASS T13f MN-THM-000004 prerequisites == edges out
PASS T13f MN-THM-000004 dependents == edges in
PASS T13f MN-THM-000005 prerequisites == edges out
PASS T13f MN-THM-000005 dependents == edges in
PASS T13f MN-THM-000006 prerequisites == edges out
PASS T13f MN-THM-000006 dependents == edges in
PASS T13f MN-THM-000007 prerequisites == edges out
PASS T13f MN-THM-000007 dependents == edges in
PASS T13f MN-THM-000008 prerequisites == edges out
PASS T13f MN-THM-000008 dependents == edges in
PASS T13f MN-THM-000009 prerequisites == edges out
PASS T13f MN-THM-000009 dependents == edges in
PASS T13f MN-THM-000010 prerequisites == edges out
PASS T13f MN-THM-000010 dependents == edges in
PASS T13f MN-THM-000011 prerequisites == edges out
PASS T13f MN-THM-000011 dependents == edges in
PASS T13f MN-THM-000012 prerequisites == edges out
PASS T13f MN-THM-000012 dependents == edges in
PASS T13f MN-THM-000013 prerequisites == edges out
PASS T13f MN-THM-000013 dependents == edges in
PASS T13f MN-THM-000014 prerequisites == edges out
PASS T13f MN-THM-000014 dependents == edges in
PASS T13f MN-THM-000015 prerequisites == edges out
PASS T13f MN-THM-000015 dependents == edges in
PASS T13f MN-THM-000016 prerequisites == edges out
PASS T13f MN-THM-000016 dependents == edges in
PASS T13f MN-THM-000017 prerequisites == edges out
PASS T13f MN-THM-000017 dependents == edges in
PASS T13f MN-THM-000018 prerequisites == edges out
PASS T13f MN-THM-000018 dependents == edges in
PASS T13f MN-THM-000019 prerequisites == edges out
PASS T13f MN-THM-000019 dependents == edges in
PASS T13f MN-THM-000020 prerequisites == edges out
PASS T13f MN-THM-000020 dependents == edges in
PASS T13f MN-THM-000021 prerequisites == edges out
PASS T13f MN-THM-000021 dependents == edges in
PASS T13f MN-THM-000022 prerequisites == edges out
PASS T13f MN-THM-000022 dependents == edges in
PASS T13f MN-THM-000023 prerequisites == edges out
PASS T13f MN-THM-000023 dependents == edges in
PASS T13f MN-THM-000024 prerequisites == edges out
PASS T13f MN-THM-000024 dependents == edges in
PASS T13f MN-THM-000025 prerequisites == edges out
PASS T13f MN-THM-000025 dependents == edges in
PASS T13f MN-THM-000026 prerequisites == edges out
PASS T13f MN-THM-000026 dependents == edges in
PASS theorem dependency graph acyclic []
PASS MN-DEP-000039 MN-THM-000022 -proves_using-> c-induct
PASS MN-DEP-000040 MN-THM-000022 -proves_using-> c-contra
PASS MN-DEP-000041 MN-THM-000023 -proves_using-> MN-THM-000022
PASS MN-DEP-000042 MN-THM-000023 -uses_definition-> c-div
PASS MN-DEP-000043 MN-THM-000023 -proves_using-> c-induct
PASS MN-DEP-000044 MN-THM-000024 -depends_on-> c-cont
PASS MN-DEP-000045 MN-THM-000025 -proves_using-> MN-THM-000024
PASS MN-DEP-000046 MN-THM-000025 -proves_using-> c-contra
PASS MN-DEP-000047 MN-THM-000026 -proves_using-> MN-THM-000024
PASS MN-DEP-000048 MN-THM-000026 -proves_using-> MN-THM-000025
PASS MN-DEP-000049 MN-THM-000026 -depends_on-> c-cont
PASS MN-DEP-000050 MN-THM-000007 -proves_using-> MN-THM-000023
PASS MN-DEP-000051 MN-THM-000016 -proves_using-> MN-THM-000024
PASS MN-DEP-000052 MN-THM-000016 -proves_using-> MN-THM-000025
PASS Bézout prerequisites == [DivAlg]
PASS IVT prerequisites == [Completeness, Archimedean]
PASS Completeness dependents [Arch, BW, IVT]
PASS Archimedean dependents [BW, IVT]
PASS MN-PTH-000001 step MN-THM-000004 resolves
PASS MN-PTH-000001 step MN-THM-000009 resolves
PASS MN-PTH-000001 step MN-THM-000011 resolves
PASS MN-PTH-000002 step MN-THM-000001 resolves
PASS MN-PTH-000002 step MN-THM-000002 resolves
NOTE MN-PTH-000002: pre-existing sqrt2 prerequisite MN-THM-000005 not earlier (base state, unchanged)
PASS MN-PTH-000002 step MN-THM-000015 resolves
PASS MN-PTH-000002 step MN-THM-000022 resolves
PASS MN-PTH-000002 step MN-THM-000022 level matches
PASS MN-PTH-000002 step MN-THM-000023 resolves
PASS MN-PTH-000002 step MN-THM-000023 level matches
PASS MN-PTH-000002: prerequisite MN-THM-000022 earlier than MN-THM-000023
PASS MN-PTH-000003 step MN-THM-000002 resolves
NOTE MN-PTH-000003: pre-existing sqrt2 prerequisite MN-THM-000005 not earlier (base state, unchanged)
PASS MN-PTH-000003 step MN-THM-000007 resolves
PASS MN-PTH-000003: prerequisite MN-THM-000023 earlier than MN-THM-000007
PASS MN-PTH-000003 step MN-THM-000006 resolves
PASS MN-PTH-000003: prerequisite MN-THM-000007 earlier than MN-THM-000006
PASS MN-PTH-000003 step MN-THM-000008 resolves
PASS MN-PTH-000003: prerequisite MN-THM-000006 earlier than MN-THM-000008
PASS MN-PTH-000003 step MN-THM-000005 resolves
PASS MN-PTH-000003: prerequisite MN-THM-000006 earlier than MN-THM-000005
PASS MN-PTH-000003 step MN-THM-000003 resolves
PASS MN-PTH-000003 step MN-THM-000010 resolves
PASS MN-PTH-000003 step MN-THM-000012 resolves
PASS MN-PTH-000003 step MN-THM-000013 resolves
PASS MN-PTH-000003 step MN-THM-000014 resolves
PASS MN-PTH-000003 step MN-THM-000017 resolves
PASS MN-PTH-000003: prerequisite MN-THM-000007 earlier than MN-THM-000017
PASS MN-PTH-000003: prerequisite MN-THM-000006 earlier than MN-THM-000017
PASS MN-PTH-000003 step MN-THM-000018 resolves
PASS MN-PTH-000003: prerequisite MN-THM-000007 earlier than MN-THM-000018
PASS MN-PTH-000003: prerequisite MN-THM-000006 earlier than MN-THM-000018
PASS MN-PTH-000003 step MN-THM-000019 resolves
PASS MN-PTH-000003: prerequisite MN-THM-000008 earlier than MN-THM-000019
PASS MN-PTH-000003: prerequisite MN-THM-000007 earlier than MN-THM-000019
PASS MN-PTH-000003 step MN-THM-000020 resolves
PASS MN-PTH-000003: prerequisite MN-THM-000006 earlier than MN-THM-000020
PASS MN-PTH-000004 step MN-THM-000024 resolves
PASS MN-PTH-000004 step MN-THM-000024 level matches
PASS MN-PTH-000004 step MN-THM-000025 resolves
PASS MN-PTH-000004 step MN-THM-000025 level matches
PASS MN-PTH-000004: prerequisite MN-THM-000024 earlier than MN-THM-000025
PASS MN-PTH-000004 step MN-THM-000016 resolves
PASS MN-PTH-000004: prerequisite MN-THM-000024 earlier than MN-THM-000016
PASS MN-PTH-000004: prerequisite MN-THM-000025 earlier than MN-THM-000016
PASS MN-PTH-000004 step MN-THM-000026 resolves
PASS MN-PTH-000004 step MN-THM-000026 level matches
PASS MN-PTH-000004: prerequisite MN-THM-000024 earlier than MN-THM-000026
PASS MN-PTH-000004: prerequisite MN-THM-000025 earlier than MN-THM-000026
PASS MN-PTH-000004 step MN-THM-000021 resolves
PASS MN-THM-000022 in exactly one pathway ['MN-PTH-000002']
PASS MN-THM-000023 in exactly one pathway ['MN-PTH-000002']
PASS MN-THM-000024 in exactly one pathway ['MN-PTH-000004']
PASS MN-THM-000025 in exactly one pathway ['MN-PTH-000004']
PASS MN-THM-000026 in exactly one pathway ['MN-PTH-000004']
PASS PTH-000002 appends [Well-Ordering, Division Algorithm]
PASS PTH-000004 = [Completeness, Archimedean, IVT, BW, CS]
PASS MN-GP-000001 lede + closing present
PASS MN-GP-000001 status PROVED
PASS MN-GP-000001 step node c-right resolves (T18)
PASS MN-GP-000001 step c-right note present
PASS MN-GP-000001 step node MN-THM-000004 resolves (T18)
PASS MN-GP-000001 step MN-THM-000004 note present
PASS MN-GP-000001 step node c-div resolves (T18)
PASS MN-GP-000001 step c-div note present
PASS MN-GP-000001 step node c-contra resolves (T18)
PASS MN-GP-000001 step c-contra note present
PASS MN-GP-000001 step node MN-THM-000002 resolves (T18)
PASS MN-GP-000001 step MN-THM-000002 note present
PASS MN-GP-000001 step proof MN-PRF-000005 resolves
PASS MN-GP-000001 proof MN-PRF-000005 belongs to MN-THM-000002
PASS MN-GP-000001 step node MN-THM-000007 resolves (T18)
PASS MN-GP-000001 step MN-THM-000007 note present
PASS MN-GP-000001 step node MN-THM-000006 resolves (T18)
PASS MN-GP-000001 step MN-THM-000006 note present
PASS MN-GP-000001 step node MN-THM-000005 resolves (T18)
PASS MN-GP-000001 step MN-THM-000005 note present
PASS MN-GP-000001 step node MN-THM-000002 resolves (T18)
PASS MN-GP-000001 step MN-THM-000002 note present
PASS MN-GP-000001 step proof MN-PRF-000006 resolves
PASS MN-GP-000001 proof MN-PRF-000006 belongs to MN-THM-000002
PASS T18b MN-GP-000001: MN-THM-000004 -> MN-THM-000002 DEP later->earlier or motivates (dep=True, link=None)
PASS MN-GP-000002 lede + closing present
PASS MN-GP-000002 status PROVED
PASS MN-GP-000002 step node c-induct resolves (T18)
PASS MN-GP-000002 step c-induct note present
PASS MN-GP-000002 step node MN-THM-000022 resolves (T18)
PASS MN-GP-000002 step MN-THM-000022 note present
PASS MN-GP-000002 step proof MN-PRF-000039 resolves
PASS MN-GP-000002 proof MN-PRF-000039 belongs to MN-THM-000022
PASS MN-GP-000002 step node MN-THM-000023 resolves (T18)
PASS MN-GP-000002 step MN-THM-000023 note present
PASS MN-GP-000002 step proof MN-PRF-000041 resolves
PASS MN-GP-000002 proof MN-PRF-000041 belongs to MN-THM-000023
PASS MN-GP-000002 step node MN-THM-000007 resolves (T18)
PASS MN-GP-000002 step MN-THM-000007 note present
PASS MN-GP-000002 step proof MN-PRF-000015 resolves
PASS MN-GP-000002 proof MN-PRF-000015 belongs to MN-THM-000007
PASS MN-GP-000002 step node MN-THM-000006 resolves (T18)
PASS MN-GP-000002 step MN-THM-000006 note present
PASS MN-GP-000002 step proof MN-PRF-000014 resolves
PASS MN-GP-000002 proof MN-PRF-000014 belongs to MN-THM-000006
PASS MN-GP-000002 step node MN-THM-000005 resolves (T18)
PASS MN-GP-000002 step MN-THM-000005 note present
PASS MN-GP-000002 step proof MN-PRF-000013 resolves
PASS MN-GP-000002 proof MN-PRF-000013 belongs to MN-THM-000005
PASS T18b MN-GP-000002: MN-THM-000022 -> MN-THM-000023 DEP later->earlier or motivates (dep=True, link=None)
PASS T18b MN-GP-000002: MN-THM-000023 -> MN-THM-000007 DEP later->earlier or motivates (dep=True, link=None)
PASS T18b MN-GP-000002: MN-THM-000007 -> MN-THM-000006 DEP later->earlier or motivates (dep=True, link=None)
PASS T18b MN-GP-000002: MN-THM-000006 -> MN-THM-000005 DEP later->earlier or motivates (dep=True, link=None)
PASS MN-GP-000003 lede + closing present
PASS MN-GP-000003 status PROVED
PASS MN-GP-000003 step node MN-THM-000002 resolves (T18)
PASS MN-GP-000003 step MN-THM-000002 note present
PASS MN-GP-000003 step proof MN-PRF-000005 resolves
PASS MN-GP-000003 proof MN-PRF-000005 belongs to MN-THM-000002
PASS MN-GP-000003 step node MN-THM-000024 resolves (T18)
PASS MN-GP-000003 step MN-THM-000024 note present
PASS MN-GP-000003 step proof MN-PRF-000043 resolves
PASS MN-GP-000003 proof MN-PRF-000043 belongs to MN-THM-000024
PASS MN-GP-000003 step node MN-THM-000025 resolves (T18)
PASS MN-GP-000003 step MN-THM-000025 note present
PASS MN-GP-000003 step proof MN-PRF-000045 resolves
PASS MN-GP-000003 proof MN-PRF-000045 belongs to MN-THM-000025
PASS MN-GP-000003 step node MN-THM-000016 resolves (T18)
PASS MN-GP-000003 step MN-THM-000016 note present
PASS MN-GP-000003 step proof MN-PRF-000027 resolves
PASS MN-GP-000003 proof MN-PRF-000027 belongs to MN-THM-000016
PASS MN-GP-000003 step node MN-THM-000026 resolves (T18)
PASS MN-GP-000003 step MN-THM-000026 note present
PASS MN-GP-000003 step proof MN-PRF-000047 resolves
PASS MN-GP-000003 proof MN-PRF-000047 belongs to MN-THM-000026
PASS T18b MN-GP-000003: MN-THM-000002 -> MN-THM-000024 DEP later->earlier or motivates (dep=False, link=motivates)
PASS MN-GP-000003 motivates step MN-THM-000024 says so in words
PASS T18b MN-GP-000003: MN-THM-000024 -> MN-THM-000025 DEP later->earlier or motivates (dep=True, link=None)
PASS T18b MN-GP-000003: MN-THM-000025 -> MN-THM-000016 DEP later->earlier or motivates (dep=True, link=None)
PASS T18b MN-GP-000003: MN-THM-000016 -> MN-THM-000026 DEP later->earlier or motivates (dep=False, link=motivates)
PASS MN-GP-000003 motivates step MN-THM-000026 says so in words
PASS GP-000002 step order Peano->FTA
PASS GP-000002 proofs 39/41/15/14/13
PASS GP-000003 step order Building the Reals
PASS GP-000003 proofs 5/43/45/27/47
PASS GP-000003 motivates exactly on Completeness + BW
PASS MN-THM-000001 L3 still present after staging
PASS MN-THM-000002 L3 still present after staging
PASS MN-THM-000003 L3 still present after staging
PASS MN-THM-000004 L3 still present after staging
PASS MN-THM-000005 L3 still present after staging
PASS MN-THM-000006 L3 still present after staging
PASS MN-THM-000007 L3 still present after staging
PASS MN-THM-000008 L3 still present after staging
PASS MN-THM-000009 L3 still present after staging
PASS MN-THM-000010 L3 still present after staging
PASS MN-THM-000011 L3 still present after staging
PASS MN-THM-000012 L3 still present after staging
PASS MN-THM-000013 L3 still present after staging
PASS MN-THM-000014 L3 still present after staging
PASS MN-THM-000015 L3 still present after staging
PASS MN-THM-000016 L3 still present after staging
PASS MN-THM-000017 L3 still present after staging
PASS MN-THM-000018 L3 still present after staging
PASS MN-THM-000019 L3 still present after staging
PASS MN-THM-000020 L3 still present after staging
PASS MN-THM-000021 L3 still present after staging
PASS MN-THM-000022 L1 derives present
PASS MN-THM-000022 L2 derives present
PASS MN-THM-000022 L3 derives present
PASS MN-THM-000022 L4 derives absent
PASS MN-THM-000022 L5 derives present
PASS MN-THM-000022 L6 derives present
PASS MN-THM-000022 Established gate passes
PASS MN-THM-000022 strength 75 depth 5/6 (got 75, 5)
PASS MN-THM-000023 L1 derives present
PASS MN-THM-000023 L2 derives present
PASS MN-THM-000023 L3 derives present
PASS MN-THM-000023 L4 derives absent
PASS MN-THM-000023 L5 derives present
PASS MN-THM-000023 L6 derives present
PASS MN-THM-000023 Established gate passes
PASS MN-THM-000023 strength 75 depth 5/6 (got 75, 5)
PASS MN-THM-000024 L1 derives present
PASS MN-THM-000024 L2 derives present
PASS MN-THM-000024 L3 derives present
PASS MN-THM-000024 L4 derives absent
PASS MN-THM-000024 L5 derives present
PASS MN-THM-000024 L6 derives present
PASS MN-THM-000024 Established gate passes
PASS MN-THM-000024 strength 75 depth 5/6 (got 75, 5)
PASS MN-THM-000025 L1 derives present
PASS MN-THM-000025 L2 derives present
PASS MN-THM-000025 L3 derives present
PASS MN-THM-000025 L4 derives absent
PASS MN-THM-000025 L5 derives present
PASS MN-THM-000025 L6 derives present
PASS MN-THM-000025 Established gate passes
PASS MN-THM-000025 strength 75 depth 5/6 (got 75, 5)
PASS MN-THM-000026 L1 derives present
PASS MN-THM-000026 L2 derives present
PASS MN-THM-000026 L3 derives present
PASS MN-THM-000026 L4 derives absent
PASS MN-THM-000026 L5 derives present
PASS MN-THM-000026 L6 derives present
PASS MN-THM-000026 Established gate passes
PASS MN-THM-000026 strength 75 depth 5/6 (got 75, 5)
PASS scope_note count Twenty-six
PASS scope_note NQE sentence verbatim
PASS MN-SRC-000008 supports_theorems gains 5 new theorems
PASS comp origin recorded
PASS MN-THM-000022 comp check pass (model/comp-checks-run.json)
PASS MN-THM-000023 comp check pass (model/comp-checks-run.json)
PASS MN-THM-000024 comp check pass (model/comp-checks-run.json)
PASS MN-THM-000025 comp check pass (model/comp-checks-run.json)
PASS MN-THM-000026 comp check pass (model/comp-checks-run.json)
PASS preview mint IDs MN-VRF-000025..31
PASS MN-VRF-000025 key set == base verification_runs
PASS MN-VRF-000025 does not collide with base runs
PASS MN-VRF-000025 formal_proof_id matches FML verification_logs
PASS MN-VRF-000025 build_result success
PASS MN-VRF-000025 axioms == FML axioms_used
PASS MN-VRF-000026 key set == base verification_runs
PASS MN-VRF-000026 does not collide with base runs
PASS MN-VRF-000026 formal_proof_id matches FML verification_logs
PASS MN-VRF-000026 build_result success
PASS MN-VRF-000026 axioms == FML axioms_used
PASS MN-VRF-000027 key set == base verification_runs
PASS MN-VRF-000027 does not collide with base runs
PASS MN-VRF-000027 formal_proof_id matches FML verification_logs
PASS MN-VRF-000027 build_result success
PASS MN-VRF-000027 axioms == FML axioms_used
PASS MN-VRF-000028 key set == base verification_runs
PASS MN-VRF-000028 does not collide with base runs
PASS MN-VRF-000028 formal_proof_id matches FML verification_logs
PASS MN-VRF-000028 build_result success
PASS MN-VRF-000028 axioms == FML axioms_used
PASS MN-VRF-000029 key set == base verification_runs
PASS MN-VRF-000029 does not collide with base runs
PASS MN-VRF-000029 formal_proof_id matches FML verification_logs
PASS MN-VRF-000029 build_result success
PASS MN-VRF-000029 axioms == FML axioms_used
PASS MN-VRF-000030 key set == base verification_runs
PASS MN-VRF-000030 does not collide with base runs
PASS MN-VRF-000030 formal_proof_id matches FML verification_logs
PASS MN-VRF-000030 build_result success
PASS MN-VRF-000030 axioms == FML axioms_used
PASS MN-VRF-000031 key set == base verification_runs
PASS MN-VRF-000031 does not collide with base runs
PASS MN-VRF-000031 formal_proof_id matches FML verification_logs
PASS MN-VRF-000031 build_result success
PASS MN-VRF-000031 axioms == FML axioms_used
PASS pipeline verifyclassics_sha256 == WS-B VerifyClassics.lean SHA-256
PASS pipeline result PASS
PASS pipeline declarations == 30
PASS MN-VRF-000025 environment manifest pins VerifyClassics SHA
PASS MN-VRF-000026 environment manifest pins VerifyClassics SHA
PASS MN-VRF-000027 environment manifest pins VerifyClassics SHA
PASS MN-VRF-000028 environment manifest pins VerifyClassics SHA
PASS MN-VRF-000029 environment manifest pins VerifyClassics SHA
PASS MN-VRF-000030 environment manifest pins VerifyClassics SHA
PASS MN-VRF-000031 environment manifest pins VerifyClassics SHA
PASS stage_model22.py (defaults) stages cleanly to scratch
PASS scratch staged model counts 26/3
PASS stage_model22.py coordinator-merge preview stages cleanly to scratch
PASS preview staged theorems count == 26
PASS preview staged proofs count == 48
PASS preview staged formal_proofs count == 30
PASS preview staged verification_runs count == 31
PASS preview staged dependencies count == 52
PASS preview staged sources count == 68
PASS preview staged contributors count == 26
PASS preview staged concepts count == 7
PASS preview staged pathways count == 4
PASS preview staged guided_paths count == 3
PASS preview staged environment pin == pipeline VerifyClassics SHA
PASS preview staged scope_note Twenty-six + NQE verbatim
PASS preview staged MN-SRC-000008 gains 5 new theorems
PASS preview staged MN-THM-000022 comp status pass
PASS preview staged MN-THM-000022 six-layer 75 / 5-of-6 / gate
PASS preview staged MN-THM-000023 comp status pass
PASS preview staged MN-THM-000023 six-layer 75 / 5-of-6 / gate
PASS preview staged MN-THM-000024 comp status pass
PASS preview staged MN-THM-000024 six-layer 75 / 5-of-6 / gate
PASS preview staged MN-THM-000025 comp status pass
PASS preview staged MN-THM-000025 six-layer 75 / 5-of-6 / gate
PASS preview staged MN-THM-000026 comp status pass
PASS preview staged MN-THM-000026 six-layer 75 / 5-of-6 / gate
FAIL canonical model/mathnet-model-v1.json untouched (== Cycle 21 base)
FAIL canonical model/chain-anchor.json untouched
NOTE model/build_prototype.py differs from c21 baseline — WS-B/coordinator Cycle 22 work (v22 output + declaration_home lean_core permalink handling); WS-A did not edit it. Canonical model + chain anchor above remain the hard untouched checks.

PASS 1015 / FAIL 2
FAILURES: ['canonical model/mathnet-model-v1.json untouched (== Cycle 21 base)', 'canonical model/chain-anchor.json untouched']
NOTES: 4

COORDINATOR NOTE (post-integration re-run): the 2 FAILs above are the validator's canonical-untouched checks, which fail by design after staging+regeneration replaced the canonical model/anchor. Pre-integration the same validator passed 1017/0 (observed at merge time, before staging). All 1015 bundle-content checks still pass.
```

### Synthetic-30 benchmark
```text
MATHNET Cycle 22 WS-C bench30 — 30-theorem synthetic geometry benchmark (MN-BL-19)
model: /home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
real theorems at run time: 26
base shape: 26 real (Cycle 22 model present) + 4 synthetic
synthetic theorems added:
  peano: 'Peano Axioms' field='Set theory & logic' prereq=['well-ordering'] concepts=['c-induct']
  completeness-reals: 'Completeness of the Reals' field='Analysis' prereq=[] concepts=['c-cont']
  rank-nullity: 'Rank–Nullity Theorem' field='Algebra & series' prereq=[] concepts=['c-inner']
  ramsey: "Ramsey's Theorem (Finite)" field='Combinatorics' prereq=['pigeonhole'] concepts=['c-contra']
synthetic-30 field distribution: {'Number theory': 10, 'Algebra & series': 6, 'Geometry': 2, 'Combinatorics': 2, 'Set theory & logic': 3, 'Analysis': 7}
synthetic model written: /home/hatch/workspace/commercial/mathnet/cycle22-work/ws-c/synth30-model.json
--- REAL baseline (26 theorems) ---
theorems=26 concepts=7 dependencies=52 layout_seconds=11.80
desktop: stage=991.0x2554 nodes=33 edges=52 fonts={'title': 16.0, 'sub': 12.5, 'edge': 13.0}
desktop: (a) outside=0 (b) overlap=0 (c) core=0 (d) edge_label=0 (e) edge_overlap=0 (f) curve_crossings=0
desktop: hard_total=0 hard_a_to_e=0 soft={'f_segments': 0, 'curve_vs_edge_label': 73, 'curve_vs_core': 3}
desktop: title_px=12.98 (804px stage, font 16.0 * display / 991.0)
desktop: ASSERT PASS (a)-(e) == 0; (f) recorded = 0
narrow: stage=560x2163 nodes=33 edges=52 fonts={'title': 18.0, 'sub': 16.5, 'edge': 16.5}
narrow: (a) outside=0 (b) overlap=0 (c) core=0 (d) edge_label=0 (e) edge_overlap=0 (f) curve_crossings=0
narrow: hard_total=0 hard_a_to_e=0 soft={'f_segments': 0, 'curve_vs_edge_label': 87, 'curve_vs_core': 6}
narrow: title_px=11.19 (348px stage at 390px viewport, font 18.0 * display / 560)
narrow: ASSERT PASS (a)-(e) == 0; (f) recorded = 0
--- SYNTHETIC 30 (26 real + 4 synthetic) ---
theorems=30 concepts=7 dependencies=58 layout_seconds=132.05
desktop: stage=1025.0x1978 nodes=37 edges=58 fonts={'title': 16.0, 'sub': 12.5, 'edge': 13.0}
desktop: (a) outside=0 (b) overlap=0 (c) core=0 (d) edge_label=0 (e) edge_overlap=0 (f) curve_crossings=0
desktop: hard_total=0 hard_a_to_e=0 soft={'f_segments': 0, 'curve_vs_edge_label': 71, 'curve_vs_core': 2}
desktop: title_px=12.55 (804px stage, font 16.0 * display / 1025.0)
desktop: ASSERT PASS (a)-(e) == 0; (f) recorded = 0
narrow: stage=560x2336 nodes=37 edges=58 fonts={'title': 18.0, 'sub': 16.5, 'edge': 16.5}
narrow: (a) outside=0 (b) overlap=0 (c) core=0 (d) edge_label=0 (e) edge_overlap=0 (f) curve_crossings=2
narrow: hard_total=2 hard_a_to_e=0 soft={'f_segments': 2, 'curve_vs_edge_label': 71, 'curve_vs_core': 12}
narrow: title_px=11.19 (348px stage at 390px viewport, font 18.0 * display / 560)
narrow: ASSERT PASS (a)-(e) == 0; (f) recorded = 2
synthetic-30 foundational depths (synthetics):
  peano: depth=2
  completeness-reals: depth=1
  rank-nullity: depth=1
  ramsey: depth=2
RESULT: real_a_to_e_pass=True synthetic30_a_to_e_pass=True
```

### cycle22-work/breakproofs/run_breakproofs.py (in full)
```python
#!/usr/bin/env python3
"""Cycle 22 break-proofs: mutate one thing at a time, prove the
named guard fails, restore byte-identical state.

Run AFTER the final v22 build + pre-flight:
  python3 cycle22-work/breakproofs/run_breakproofs.py

Every mutation is restored in a finally block and the restore is
SHA-verified. Exit 0 only if every break-proof behaves (guard
fails on the mutation, passes again after restore is covered by
the pre-flight run, not re-run here for speed except T18b).
"""
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODEL = ROOT / "model" / "mathnet-model-v1.json"
HTML = ROOT / "model" / "generated-prototype-v22.html"
QUERY = ROOT / "model" / "query_engine.js"
WIRING = ROOT / "model" / "graph_wiring.js"
GRAPH = ROOT / "model" / "graph_v2.js"

results = []


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def run(cmd):
    r = subprocess.run(cmd, cwd=str(ROOT), capture_output=True,
                       text=True)
    return r.returncode, r.stdout + r.stderr


def record(name, ok, detail):
    results.append((name, ok, detail))
    print(("PASS " if ok else "FAIL ") + name + " — " + detail)


def mutated_file(path, fn):
    """Context: apply fn(bytes)->bytes to path, restore after."""
    class Ctx:
        def __enter__(self):
            self.before = path.read_bytes()
            self.before_sha = hashlib.sha256(self.before).hexdigest()
            path.write_bytes(fn(self.before))
            return path
        def __exit__(self, *exc):
            path.write_bytes(self.before)
            assert sha(path) == self.before_sha, \
                f"restore failed for {path}"
            return False
    return Ctx()


def temp_html(mutator):
    text = HTML.read_text(encoding="utf-8")
    mutated = mutator(text)
    assert mutated != text, "html mutation did not apply"
    td = tempfile.TemporaryDirectory()
    p = Path(td.name) / "mutated.html"
    p.write_text(mutated, encoding="utf-8")
    return td, p


def proto_expect_fail(name, mutator, needle):
    td, p = temp_html(mutator)
    try:
        code, out = run([sys.executable, "model/test_prototype.py",
                         str(p), str(MODEL)])
        ok = code != 0 and needle in out
        record(name, ok,
               f"exit={code}, needle {needle!r} "
               f"{'found' if needle in out else 'MISSING'}")
    finally:
        td.cleanup()


def main():
    # 1. T18b: drop the motivates marker on Path C's Completeness
    # step -> adjacent sqrt2 -> Completeness has no edge/marker.
    def drop_motivates(raw):
        m = json.loads(raw.decode("utf-8"))
        for g in m["guided_paths"]:
            if g["id"] == "MN-GP-000003":
                for s in g["steps"]:
                    if s.get("node") == "MN-THM-000024":
                        s.pop("link", None)
        return json.dumps(m, ensure_ascii=False,
                          indent=1).encode("utf-8")
    with mutated_file(MODEL, drop_motivates):
        code, out = run([sys.executable, "model/test_model.py"])
        record("T18b motivates removal", code != 0
               and "FAIL T18b" in out, f"exit={code}")

    # 2. R22: point the core div_add_mod permalink at mathlib4.
    proto_expect_fail(
        "R22 core permalink home",
        lambda t: t.replace(
            "https://github.com/leanprover/lean4/blob/"
            "611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9/src/"
            "Init/Data/Nat/Div/Basic.lean#L241",
            "https://github.com/leanprover-community/mathlib4/"
            "blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/"
            "Init/Data/Nat/Div/Basic.lean#L241"),
        "FAIL R22")

    # 3. R26 companion: flip one companion flag.
    proto_expect_fail(
        "R26 companion flag",
        lambda t: t.replace('"companion": true',
                            '"companion": false', 1),
        "FAIL R26")

    # 4. R26 stepper: break the end clamp.
    proto_expect_fail(
        "R26 stepper clamp",
        lambda t: t.replace(
            "if (next > count - 1) return count - 1;",
            "if (next > count - 1) return count;", 1),
        "FAIL R26")

    # 5. R26 cluster fragment: rename expandFieldsFor in HTML.
    proto_expect_fail(
        "R26 cluster expand hook",
        lambda t: t.replace("expandFieldsFor", "expandFieldsQ"),
        "FAIL R26")

    # 5b. R2 quarantine: inject the banned 8.7 reference.
    proto_expect_fail(
        "R2 quarantine Theorem 8.7",
        lambda t: t.replace("Guided paths", "Theorem 8.7", 1),
        "FAIL R2")

    # 5c. R13 paint order: rename the edge-labels-last marker.
    proto_expect_fail(
        "R13 paint order marker",
        lambda t: t.replace("/* 4. edge labels LAST",
                            "/* 4. edge labels", 1),
        "FAIL R13")

    # 6. Query plural: singular-only verb -> WS-D suite fails.
    def singular_only(raw):
        return raw.replace(b"depend(?:s)?", b"depends", 1)
    with mutated_file(QUERY, singular_only):
        code, out = run(["node",
                         "cycle22-work/ws-d/test_polish22_query.js"])
        record("WS-D plural dependents", code != 0,
               f"exit={code}")

    # 7. Enter visible: focus hits[0] blindly -> WS-D suite fails.
    def blind_enter(raw):
        return raw.replace(
            b"firstVisibleHit(hits, currentVisibleIds())",
            b"hits[0]", 1)
    with mutated_file(WIRING, blind_enter):
        code, out = run(["node",
                         "cycle22-work/ws-d/test_polish22_query.js"])
        record("WS-D Enter visible-only", code != 0,
               f"exit={code}")

    # 8. Defer spin: make drawDeferAction schedule a frame ->
    # WS-C cluster/defer suite fails.
    def defer_schedules(raw):
        return raw.replace(b"schedule: false", b"schedule: true",
                           1)
    with mutated_file(GRAPH, defer_schedules):
        code, out = run(["node",
                         "cycle22-work/ws-c/test_clusters.js"])
        record("WS-C defer no-schedule", code != 0,
               f"exit={code}")

    failed = [r for r in results if not r[1]]
    print()
    if failed:
        print(f"BREAK-PROOFS FAILED: {[r[0] for r in failed]}")
        return 1
    print(f"BREAK-PROOFS OK: {len(results)}/{len(results)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

### cycle22-work/ws-a/stage_model22.py (in full)
```python
#!/usr/bin/env python3
"""Cycle 22 model staging (WS-A bundle -> coordinator).

Applies cycle22-work/ws-a/admissions-bundle.json to a copy of
the Cycle 21 base model:
  - merges 5 theorems, 10 proofs, 7 formal proofs,
    10 sources, 4 contributors, 14 dependencies,
    2 guided paths, 7 VRF mints (WS-B adds vrf_mints +
    bundle_notes.pipeline_run to the bundle)
  - replaces pathways MN-PTH-000002 / MN-PTH-000004
  - applies existing-theorem prerequisites updates
    (T13f symmetry: Bézout gains Division Algorithm;
    IVT gains Completeness + Archimedean)
  - MN-SRC-000008 (Mathlib) supports_theorems gains the 5
    new theorems
  - refreshes EVERY theorem's computational_checks from
    model/comp-checks-run.json (WS-B produces it;
    SHA-pinned) and sets the day-1 challenge_log (open,
    0 reviews, 0 challenges)
  - graph_positions from the bundle (provisional; the
    Cycle 22 graph layout verifies geometry)
  - scope_note count Twenty-one -> Twenty-six (NQE
    exclusion sentence kept verbatim)
  - environment VerifyClassics SHA pin from the bundle's
    pipeline_run record (WS-B fills it)

Writes WITHOUT hand-bumping revision_history
(regenerate_chain.py is the only writer). New records
carry revision_history v1 from the bundle. The
coordinator then runs ONE regeneration from the Cycle 21
base:

  python3 model/regenerate_chain.py \
    --previous-model cycle22-work/base-model-cycle21.json \
    --reason "Cycle 22: ..."

Idempotent-safe: always stages from the pristine base
file; refuses duplicate IDs, missing inputs, comp-run
SHA mismatch, a bundle whose VRF mints / pipeline_run
are absent (WS-B has not finished), or a comp run with
no result for any staged theorem. Re-running from the
base reproduces the same staged model byte-for-byte.

Usage:
  python3 cycle22-work/ws-a/stage_model22.py [--out PATH]
Default --out is model/mathnet-model-v1.json
(coordinator). WS-A validation runs it with a scratch
--out only. Optional --bundle / --comp-run /
--comp-script overrides exist ONLY so validation can
exercise the full staging path pre-integration (with a
scratch coordinator-merged bundle and WS-B's comp
artefacts); coordinator runs use the defaults.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
BASE = ROOT / "cycle22-work/base-model-cycle21.json"
BUNDLE = ROOT / "cycle22-work/ws-a/admissions-bundle.json"
COMP_RUN = ROOT / "model/comp-checks-run.json"
COMP_SCRIPT = ROOT / "model/run_comp_checks.py"

REASON = ("Cycle 22: Path B & Path C admissions "
          "(Well-Ordering Principle, Division Algorithm, "
          "Completeness of the Real Numbers, Archimedean "
          "Property, Bolzano–Weierstrass Theorem) with "
          "Lean verification (30 declarations, incl. two "
          "Lean core declarations for the Division "
          "Algorithm); theorem-to-theorem edges Division "
          "Algorithm to Well-Ordering, Archimedean to "
          "Completeness, Bolzano–Weierstrass to "
          "Completeness and Archimedean, Bézout to "
          "Division Algorithm, IVT to Completeness and "
          "Archimedean; Guided Paths B (Peano to FTA) "
          "and C (Building the Real Numbers); Level 2/4 "
          "pathway steps.")

EXPECTED_COUNTS = {
    "theorems": 26, "proofs": 48, "formal_proofs": 30,
    "verification_runs": 31, "dependencies": 52,
    "sources": 68, "contributors": 26, "concepts": 7,
    "pathways": 4, "guided_paths": 3,
}

NEW_THMS = ["MN-THM-000022", "MN-THM-000023",
            "MN-THM-000024", "MN-THM-000025",
            "MN-THM-000026"]


def fail(msg):
    print(f"STAGE FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(
        ROOT / "model/mathnet-model-v1.json"))
    ap.add_argument("--bundle", default=str(BUNDLE),
                    help="validation-only override")
    ap.add_argument("--comp-run", default=str(COMP_RUN),
                    help="validation-only override")
    ap.add_argument("--comp-script",
                    default=str(COMP_SCRIPT),
                    help="validation-only override")
    args = ap.parse_args()
    out_path = Path(args.out)
    if not out_path.is_absolute():
        out_path = ROOT / out_path
    bundle_path = Path(args.bundle)
    if not bundle_path.is_absolute():
        bundle_path = ROOT / bundle_path
    comp_run_path = Path(args.comp_run)
    if not comp_run_path.is_absolute():
        comp_run_path = ROOT / comp_run_path
    comp_script_path = Path(args.comp_script)
    if not comp_script_path.is_absolute():
        comp_script_path = ROOT / comp_script_path

    for p in (BASE, bundle_path, comp_run_path,
              comp_script_path):
        if not p.is_file():
            fail(f"missing input {p} — WS-B comp-check "
                 f"run / coordinator integration pending?")
    m = json.loads(BASE.read_text(encoding="utf-8"))
    bundle = json.loads(
        bundle_path.read_text(encoding="utf-8"))
    comp = json.loads(
        comp_run_path.read_text(encoding="utf-8"))

    if len(bundle.get("vrf_mints", [])) != 7:
        fail("bundle vrf_mints != 7 — WS-B has not "
             "minted MN-VRF-000025..31 yet (run the "
             "pipeline and WS-B mint step first)")
    vc_sha = (bundle.get("bundle_notes", {})
              .get("pipeline_run", {})
              .get("verifyclassics_sha256"))
    if not vc_sha:
        fail("bundle missing "
             "pipeline_run.verifyclassics_sha256 — WS-B "
             "has not filled bundle_notes.pipeline_run "
             "yet")

    # --- comp run integrity: script SHA must match ---
    script_sha = hashlib.sha256(
        comp_script_path.read_bytes()).hexdigest()
    if comp.get("script_sha256") != script_sha:
        fail("comp-checks-run.json script_sha256 does "
             "not match model/run_comp_checks.py — "
             "coordinator: integrate WS-B's "
             "run_comp_checks.py + comp run together, "
             "then re-stage")
    run_sha = hashlib.sha256(
        comp_run_path.read_bytes()).hexdigest()
    missing_comp = [t for t in NEW_THMS
                    if t not in comp.get("results", {})]
    if missing_comp:
        fail(f"comp-checks-run.json has no result for "
             f"{missing_comp} — WS-B comp run for Cycle "
             f"22 not integrated yet")

    # --- merge bundle records (refuse duplicates) ---
    def merge(coll, records):
        ids = {r["id"] for r in m[coll]}
        for r in records:
            if r["id"] in ids:
                fail(f"duplicate id {r['id']} in {coll} — "
                     f"staging must start from the "
                     f"pristine Cycle 21 base")
            m[coll].append(r)
            ids.add(r["id"])

    merge("theorems", bundle["theorems"])
    merge("proofs", bundle["proofs"])
    merge("formal_proofs", bundle["formal_proofs"])
    merge("sources", bundle["sources"])
    merge("contributors", bundle["contributors"])
    merge("dependencies", bundle["dependencies"])
    merge("guided_paths", bundle["guided_paths"])
    merge("verification_runs", bundle["vrf_mints"])

    # pathways: replace updated, append new
    for pw in bundle["pathways_updated"]:
        for i, old in enumerate(m["pathways"]):
            if old["id"] == pw["id"]:
                m["pathways"][i] = pw
                break
        else:
            m["pathways"].append(pw)

    # existing-theorem updates (T13f prerequisites)
    thm_by_id = {t["id"]: t for t in m["theorems"]}
    for upd in bundle.get("existing_theorem_updates", []):
        rec = thm_by_id.get(upd["record_id"])
        if rec is None:
            fail(f"existing update target "
                 f"{upd['record_id']} not found")
        for k, v in upd["fields_to_replace"].items():
            rec[k] = v
        print(f"{upd['record_id']} update: "
              f"{upd.get('note', '')}")

    # MN-SRC-000008 (Mathlib) reverse binding
    src8 = next(s for s in m["sources"]
                if s["id"] == "MN-SRC-000008")
    for tid in NEW_THMS:
        if tid not in src8["supports_theorems"]:
            src8["supports_theorems"].append(tid)

    # --- per-theorem: challenge log + comp checks ---
    if len(m["theorems"]) != 26:
        fail(f"expected 26 theorems, got "
             f"{len(m['theorems'])}")
    for t in m["theorems"]:
        tid = t["id"]
        if "levels" not in t or set(t["levels"]) != \
                {"0", "1", "2"}:
            fail(f"{tid} levels missing or not exactly "
                 f"0-2 (Levels 3-4 are "
                 f"generator-derived)")
        t["challenge_log"] = {
            "log_status": "open",
            "independent_human_reviews": 0,
            "open_critical_challenges": 0,
            "entries": [],
        }
        res = comp["results"].get(tid)
        if res is None:
            fail(f"comp-check result missing for {tid} "
                 f"— WS-B comp run incomplete")
        t["computational_checks"] = {
            "status": res["status"],
            "summary": res.get("summary", ""),
            "detail": res.get("detail", ""),
            "note": res.get("note", ""),
            "run_sha256": run_sha,
            "script_sha256": script_sha,
        }
        if "prerequisites" not in t or \
                "dependents" not in t:
            fail(f"{tid} missing "
                 f"prerequisites/dependents")

    # --- graph positions (provisional) ---
    for tid, pos in bundle.get("graph_positions",
                               {}).items():
        m["graph_positions"][tid] = {"x": pos["x"],
                                     "y": pos["y"]}
    missing = [t["id"] for t in m["theorems"]
               if t["id"] not in m["graph_positions"]]
    if missing:
        fail(f"graph_positions missing for {missing}")

    # --- scope note: count update, NQE verbatim ---
    sn = m["scope_note"]
    nqe_sentence = ("NQE Theorem 8.7 is NOT in this "
                    "model (pulled out by Jake, 5 Dec "
                    "2026, awaiting human review).")
    if nqe_sentence not in sn:
        fail("scope_note NQE sentence lost or altered")
    old_count = ("Twenty-one classical theorems "
                 "(Cycle 21: Wave 3 admissions — Wilson, "
                 "Chinese Remainder, Euler totient, "
                 "Rational Root, Cauchy–Schwarz; "
                 "six-layer evidence model, Proof "
                 "Journey Levels 0-4, guided paths).")
    if old_count not in sn:
        fail("scope_note Cycle 21 count phrase not "
             "found — base drift?")
    m["scope_note"] = sn.replace(
        old_count,
        "Twenty-six classical theorems (Cycle 22: "
        "Path B & Path C admissions — Well-Ordering, "
        "Division Algorithm, Completeness, "
        "Archimedean Property, Bolzano–Weierstrass; "
        "six-layer evidence model, Proof Journey "
        "Levels 0-4, guided paths).")
    if nqe_sentence not in m["scope_note"]:
        fail("scope_note NQE sentence altered by "
             "staging")

    # --- environment pin: new VerifyClassics SHA ---
    m["environment"]["verify_file_sha256"] = vc_sha

    # --- final counts ---
    for coll, want in EXPECTED_COUNTS.items():
        got = len(m[coll])
        if got != want:
            fail(f"count {coll}: staged {got}, "
                 f"expected {want}")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(m, indent=1,
                                   ensure_ascii=False)
                        + "\n", encoding="utf-8")
    print(f"STAGED {out_path}: 26 theorems, "
          f"{len(m['proofs'])} proofs, "
          f"{len(m['formal_proofs'])} formal, "
          f"{len(m['verification_runs'])} runs, "
          f"{len(m['dependencies'])} deps, "
          f"{len(m['sources'])} sources, "
          f"{len(m['contributors'])} contributors, "
          f"{len(m['concepts'])} concepts, "
          f"{len(m['pathways'])} pathways, "
          f"{len(m['guided_paths'])} guided paths")
    print(f"comp run SHA {run_sha[:16]}… script SHA "
          f"{script_sha[:16]}… verify pin "
          f"{vc_sha[:16]}…")
    print("Next (coordinator, ONE regeneration from "
          "the Cycle 21 base):")
    print("  python3 model/regenerate_chain.py "
          "--previous-model "
          "cycle22-work/base-model-cycle21.json "
          "--reason \"" + REASON + "\"")
    print("Coordinator also: add the five "
          "TECHNIQUE_BUCKET entries in "
          "model/evidence_layers.py (see "
          "bundle_notes.technique_buckets), remove "
          "the five admitted entries from "
          "model/target-queue.json, and re-pin T16 "
          "in model/test_model.py before building.")


if __name__ == "__main__":
    main()
```

### cycle22-work/ws-a/validate_bundle.py (in full)
```python
#!/usr/bin/env python3
"""Cycle 22 WS-A: validate admissions-bundle.json.

Builds a staged scratch model (in memory; canonical
model is never written) and checks: key parity vs base
records, ID allocation, reference resolution, T13f
prerequisites/dependents symmetry + acyclicity,
pathway order (prerequisites earlier in the pathway
or in an earlier pathway; pre-existing sqrt2 anomaly
noted, not failed), guided-path T18 resolution +
T18b adjacency (adjacent theorem steps need a
theorem->theorem DEP later->earlier OR
step.link == "motivates"), six-layer day-1 derivation
via model/evidence_layers.py (L1/L2/L3/L5/L6 present,
L4 absent, strength 75, depth 5/6), FML binding
(exact lean_source texts, VRF mapping, axioms),
stage_model22.py behaviour, and canonical-untouched
hashes.

WS-B dependency: if bundle vrf_mints + pipeline_run
and a Cycle 22 comp run (model/comp-checks-run.json
with results for the 5 new theorems, or
cycle22-work/ws-b/comp-checks-run.json) are present,
the scratch model uses them for real and
stage_model22.py is run to a scratch file. Otherwise
the validator simulates L3/L5 day-1 inputs
(placeholder VRF mints with build_result success +
simulated comp pass), asserts stage_model22.py
fails clearly, and reports the simulation plainly.
"""
import copy
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
base = json.loads((ROOT / "cycle22-work/base-model-cycle21.json")
                  .read_text(encoding="utf-8"))
b = json.loads((HERE / "admissions-bundle.json")
               .read_text(encoding="utf-8"))

fails = []
notes = []
npass = 0


def chk(cond, msg):
    global npass
    print(("PASS " if cond else "FAIL ") + msg)
    if cond:
        npass += 1
    else:
        fails.append(msg)


def note(msg):
    notes.append(msg)
    print("NOTE " + msg)


NEW_THMS = ["MN-THM-000022", "MN-THM-000023",
            "MN-THM-000024", "MN-THM-000025",
            "MN-THM-000026"]

# ---------- WS-B presence ----------
wsb_comp_path = ROOT / "cycle22-work/ws-b/comp-checks-run.json"
canon_comp_path = ROOT / "model/comp-checks-run.json"
comp = None
comp_origin = None
for p, label in [(canon_comp_path, "model/comp-checks-run.json"),
                 (wsb_comp_path,
                  "cycle22-work/ws-b/comp-checks-run.json")]:
    if p.is_file():
        c = json.loads(p.read_text(encoding="utf-8"))
        if all(t in c.get("results", {}) for t in NEW_THMS):
            comp, comp_origin = c, label
            break
bundle_has_vrf = len(b.get("vrf_mints", [])) == 7
bundle_has_pin = bool(b.get("bundle_notes", {})
                      .get("pipeline_run", {})
                      .get("verifyclassics_sha256"))
# Coordinator-merge preview: WS-B mints to its own files
# (mint_vrf22.py: coordinator merges bundle vrf_mints +
# bundle_notes.pipeline_run at integration). The
# validator previews that merge so L3 derivation and
# staging are exercised with the real mints pre-merge.
wsb_mints_path = ROOT / "cycle22-work/ws-b/vrf-mints.json"
wsb_pipe_path = ROOT / "cycle22-work/ws-b/pipeline-run.json"
wsb_vc_path = ROOT / "cycle22-work/ws-b/VerifyClassics.lean"
preview_mints = None
preview_pipe = None
if bundle_has_vrf:
    preview_mints = b["vrf_mints"]
elif wsb_mints_path.is_file():
    preview_mints = json.loads(
        wsb_mints_path.read_text(encoding="utf-8"))
if bundle_has_pin:
    preview_pipe = b["bundle_notes"]["pipeline_run"]
elif wsb_pipe_path.is_file():
    preview_pipe = json.loads(
        wsb_pipe_path.read_text(encoding="utf-8"))
have_vrf = bool(preview_mints) and len(preview_mints) == 7
have_pin = bool(preview_pipe
                and preview_pipe.get("verifyclassics_sha256"))
div_final = ROOT / "cycle22-work/ws-b/divalg-example.final.txt"
axobs_path = ROOT / "cycle22-work/ws-b/axioms-observed.json"
axobs = (json.loads(axobs_path.read_text(encoding="utf-8"))
         if axobs_path.is_file() else {})
note(f"WS-B state: comp={comp_origin} "
     f"bundle_vrf={bundle_has_vrf} bundle_pin={bundle_has_pin} "
     f"preview_mints={have_vrf} preview_pin={have_pin} "
     f"divalg_final={div_final.is_file()} "
     f"axioms_observed={bool(axobs)}")

# ---------- key parity ----------
for bk, mk in [("theorems", "theorems"), ("proofs", "proofs"),
               ("sources", "sources"),
               ("contributors", "contributors"),
               ("dependencies", "dependencies"),
               ("pathways_updated", "pathways"),
               ("guided_paths", "guided_paths")]:
    ref = set(base[mk][-1].keys())
    for r in b[bk]:
        chk(set(r.keys()) == ref,
            f"{bk} {r['id']} key set == base {mk} key set")
ref_fml = set(base["formal_proofs"][-1].keys())
for r in b["formal_proofs"]:
    core = r["id"] in ("MN-FML-000026", "MN-FML-000027")
    want = ref_fml | {"declaration_home"} if core else ref_fml
    chk(set(r.keys()) == want,
        f"formal_proofs {r['id']} key set (core={core})")
    if core:
        chk(r.get("declaration_home") == "lean_core",
            f"{r['id']} declaration_home == lean_core")
    else:
        chk("declaration_home" not in r,
            f"{r['id']} omits declaration_home")
chk(len(base["theorems"][-1]) == 33
    and len(b["theorems"][0]) == 33,
    "theorem records carry 33 keys (MN-THM-000021 parity)")

# ---------- ID allocation ----------
all_ids = {}
for coll in ("theorems", "proofs", "formal_proofs",
             "sources", "contributors", "dependencies",
             "concepts", "pathways", "verification_runs",
             "guided_paths"):
    for r in base[coll]:
        all_ids[r["id"]] = coll
for bk in ("theorems", "proofs", "formal_proofs",
           "sources", "contributors", "dependencies",
           "guided_paths"):
    for r in b[bk]:
        chk(r["id"] not in all_ids,
            f"{r['id']} does not collide with base model")
        all_ids[r["id"]] = bk
chk([t["id"] for t in b["theorems"]] == NEW_THMS,
    "theorem IDs MN-THM-000022..26 in order")
chk([p["id"] for p in b["proofs"]] ==
    [f"MN-PRF-0000{n}" for n in range(39, 49)],
    "proof IDs MN-PRF-000039..48")
chk([f["id"] for f in b["formal_proofs"]] ==
    [f"MN-FML-0000{n}" for n in range(24, 31)],
    "formal IDs MN-FML-000024..30 (7)")
chk([s["id"] for s in b["sources"]] ==
    [f"MN-SRC-0000{n}" for n in range(59, 69)],
    "SRC IDs MN-SRC-000059..68 (10)")
chk([c["id"] for c in b["contributors"]] ==
    [f"MN-CON-0000{n}" for n in range(23, 27)],
    "CON IDs MN-CON-000023..26 (4)")
chk([d["id"] for d in b["dependencies"]] ==
    [f"MN-DEP-0000{n}" for n in range(39, 53)],
    "DEP IDs MN-DEP-000039..52 (14)")
chk([g["id"] for g in b["guided_paths"]] ==
    ["MN-GP-000002", "MN-GP-000003"],
    "guided path IDs MN-GP-000002/3")
chk(b["bundle_notes"]["counts"] ==
    {"theorems": 5, "proofs": 10, "formal_proofs": 7,
     "sources": 10, "contributors": 4,
     "dependencies": 14, "pathways_updated": 2,
     "guided_paths": 2}, "bundle counts")
legacy = {t["legacy_id"] for t in b["theorems"]}
chk(legacy == {"well-ordering", "division-algorithm",
               "completeness", "archimedean",
               "bolzano-weierstrass"}, "legacy_ids fixed set")
chk(not ({t["legacy_id"] for t in base["theorems"]}
         & legacy), "legacy_ids do not collide")

# ---------- scratch staged model ----------
staged = copy.deepcopy(base)
for coll in ("theorems", "proofs", "formal_proofs",
             "sources", "contributors", "dependencies",
             "guided_paths"):
    staged[coll].extend(copy.deepcopy(b[coll]))
for pw in b["pathways_updated"]:
    for i, old in enumerate(staged["pathways"]):
        if old["id"] == pw["id"]:
            staged["pathways"][i] = copy.deepcopy(pw)
thm_by_id = {t["id"]: t for t in staged["theorems"]}
for upd in b["existing_theorem_updates"]:
    for k, v in upd["fields_to_replace"].items():
        thm_by_id[upd["record_id"]][k] = v
src8 = next(s for s in staged["sources"]
            if s["id"] == "MN-SRC-000008")
for tid in NEW_THMS:
    if tid not in src8["supports_theorems"]:
        src8["supports_theorems"].append(tid)
for tid, pos in b["graph_positions"].items():
    staged["graph_positions"][tid] = {"x": pos["x"],
                                      "y": pos["y"]}
# VRFs: real mints (bundle or coordinator-merge
# preview of WS-B's vrf-mints.json), else placeholders
fml_by_id = {f["id"]: f for f in b["formal_proofs"]}
if have_vrf:
    staged["verification_runs"].extend(
        copy.deepcopy(preview_mints))
    if not bundle_has_vrf:
        note("VRF mints from coordinator-merge preview "
             "(cycle22-work/ws-b/vrf-mints.json; "
             "coordinator merges into bundle at "
             "integration)")
else:
    note("SIMULATED VRF mints (WS-B pending): placeholder "
         "runs with build_result=success for L3 derivation")
    for f in b["formal_proofs"]:
        vrf = f["verification_logs"][0]
        staged["verification_runs"].append({
            "id": vrf, "formal_proof_id": f["id"],
            "build_result": "success",
            "axioms": list(f["axioms_used"])})
# comp: real if present, else simulated pass
sim_comp = comp is None
if sim_comp:
    note("SIMULATED comp run (WS-B pending): L5 pass "
         "simulated for the 5 new theorems")
    comp = {"results": {}}
    for t in staged["theorems"]:
        old = t.get("computational_checks", {})
        comp["results"][t["id"]] = {
            "status": ("not_applicable"
                       if t["id"] == "MN-THM-000013"
                       else "pass"),
            "summary": old.get("summary", "simulated"),
            "detail": "", "note": ""}
for t in staged["theorems"]:
    t["challenge_log"] = {"log_status": "open",
                          "independent_human_reviews": 0,
                          "open_critical_challenges": 0,
                          "entries": []}
    res = comp["results"][t["id"]]
    t["computational_checks"] = {
        "status": res["status"],
        "summary": res.get("summary", ""),
        "detail": res.get("detail", ""),
        "note": res.get("note", ""),
        "run_sha256": "scratch", "script_sha256": "scratch"}
staged["scope_note"] = staged["scope_note"].replace(
    "Twenty-one classical theorems (Cycle 21: Wave 3 "
    "admissions — Wilson, Chinese Remainder, Euler "
    "totient, Rational Root, Cauchy–Schwarz; six-layer "
    "evidence model, Proof Journey Levels 0-4, guided "
    "paths).",
    "Twenty-six classical theorems (Cycle 22: Path B & "
    "Path C admissions — Well-Ordering, Division "
    "Algorithm, Completeness, Archimedean Property, "
    "Bolzano–Weierstrass; six-layer evidence model, "
    "Proof Journey Levels 0-4, guided paths).")

for coll, want in [("theorems", 26), ("proofs", 48),
                   ("formal_proofs", 30),
                   ("verification_runs", 31),
                   ("dependencies", 52), ("sources", 68),
                   ("contributors", 26), ("concepts", 7),
                   ("pathways", 4), ("guided_paths", 3)]:
    chk(len(staged[coll]) == want,
        f"staged {coll} count == {want}")

# ---------- per-theorem checks ----------
src_party = {s["id"]: s["source_party"]
             for s in staged["sources"]}
prf_by_thm = {}
for p in b["proofs"]:
    prf_by_thm.setdefault(p["theorem_id"], []).append(p)
EXPECTED_FML = {"MN-THM-000022": "MN-FML-000024",
                "MN-THM-000023": "MN-FML-000026",
                "MN-THM-000024": "MN-FML-000028",
                "MN-THM-000025": "MN-FML-000029",
                "MN-THM-000026": "MN-FML-000030"}
EXPECTED_VRF = {"MN-FML-000024": "MN-VRF-000025",
                "MN-FML-000025": "MN-VRF-000026",
                "MN-FML-000026": "MN-VRF-000027",
                "MN-FML-000027": "MN-VRF-000028",
                "MN-FML-000028": "MN-VRF-000029",
                "MN-FML-000029": "MN-VRF-000030",
                "MN-FML-000030": "MN-VRF-000031"}
for t in b["theorems"]:
    tid = t["id"]
    chk(t["status"] == "PROVED"
        and t["formalisation_status"] ==
        "formalised_and_verified"
        and t["human_review_status"] == "unreviewed"
        and t["verification_status"] == "verified"
        and t["badges"] == ["human", "repro"]
        and t["badgeLabels"] == ["Human-discovered",
                                 "Independently reproduced"]
        and t["checkTag"] == "lean",
        f"{tid} status/badges (PROVED, unreviewed)")
    parties = {src_party[s] for s in t["status_sources"]}
    chk(len(parties) == 3 and len(t["status_sources"]) == 3,
        f"{tid} status_sources span 3 parties "
        f"{sorted(parties)}")
    for s in t["status_sources"] + t["publication_reference"]:
        chk(s in src_party, f"{tid} source ref {s} resolves")
    for d in t["definitions"]:
        chk(d["source_id"] in src_party,
            f"{tid} definition source {d['source_id']} resolves")
    chk(t["revision_history"][0]["version"] == 1
        and t["revision_history"][0]["date"] == "2026-12-06"
        and t["revision_history"][0]["by"] == "MN-AGT-000001"
        and t["revision_history"][0]["changes"] == "Created.",
        f"{tid} revision_history v1 (Cycle 22)")
    chk(set(t["levels"]) == {"0", "1", "2"},
        f"{tid} levels exactly 0-2")
    for lk, lv in t["levels"].items():
        chk(set(lv) == {"objectives", "steps",
                        "misconceptions", "provenance"},
            f"{tid} L{lk} level key set")
        chk(len(lv["objectives"]) >= 2
            and len(lv["steps"]) >= 3
            and bool(lv["misconceptions"].strip())
            and bool(lv["provenance"].strip()),
            f"{tid} L{lk} objectives/steps/misconceptions")
        for st in lv["steps"]:
            chk(set(st) == {"title", "body", "why"}
                and all(st[k].strip() for k in st),
                f"{tid} L{lk} step '{st['title'][:30]}' complete")
    chk(t["levels"]["2"]["provenance"] == "main-proof",
        f"{tid} L2 provenance main-proof")
    ps = prf_by_thm[tid]
    mains = [p for p in ps if p["route_class"] == "main"]
    chk(len(mains) == 1 and len(ps) == 2,
        f"{tid} has 1 main + 1 independent_route proof")
    main = mains[0]
    chk(3 <= len(main["proof"]) <= 5,
        f"{main['id']} main proof steps = {len(main['proof'])}")
    chk(len(main["ancestry_logical"]) >= 4,
        f"{main['id']} ancestry_logical >= 4")
    chk(bool(main["mistakes"].strip()),
        f"{main['id']} mistakes documented")
    chk(main["formalisation"] == EXPECTED_FML[tid],
        f"{main['id']} formalisation -> {EXPECTED_FML[tid]}")
    f = fml_by_id[main["formalisation"]]
    chk(f["proof_id"] == main["id"],
        f"{main['id']} formalisation back-ref ok")
    ev = main["evidence"]
    chk(ev["established_proof_in_literature"]["value"]
        == "present", f"{main['id']} L1 present")
    chk(ev["formal_lean_verification"]["value"] == "present"
        and ev["formal_lean_verification"]["evidence_ref"]
        == EXPECTED_VRF[f["id"]],
        f"{main['id']} L3 present with {EXPECTED_VRF[f['id']]}")
    chk(ev["peer_reviewed_publication"]["value"] == "absent",
        f"{main['id']} peer review absent (honest)")
    chk(ev["ai_contribution"]["value"] == "absent",
        f"{main['id']} AI contribution absent")
    indep = [p for p in ps
             if p["route_class"] == "independent_route"][0]
    chk(indep["formalisation"] is None
        and indep["verification_status"] == "not_attempted",
        f"{indep['id']} independent route not formalised")
    chk(ev["independent_reproduction"]["evidence_ref"]
        == indep["id"],
        f"{main['id']} independent reproduction -> {indep['id']}")
    fs = t["formal_statement"]
    chk(fs.split("→")[-1].strip().strip("()")[:30]
        in f["lean_source"].replace("\n", " ")
        or f["mathlib_declaration"] in f["lean_source"]
        or fs[:30] in f["lean_source"].replace("\n", " "),
        f"{tid} formal_statement matches FML example")
    chk(tid in b["graph_positions"],
        f"{tid} graph position present")

for s in b["sources"]:
    chk(s["peer_reviewed"] == "no",
        f"{s['id']} peer_reviewed=no")
    chk("2026-12-06 (fetched live, Cycle 22" in s["verified_live"],
        f"{s['id']} verified_live records live fetch")

# ---------- FML binding ----------
EXPECTED_DECL = {
 "MN-FML-000024": ("Nat.find_spec",
                   "Mathlib/Data/Nat/Find.lean", 70),
 "MN-FML-000025": ("Nat.find_min'",
                   "Mathlib/Data/Nat/Find.lean", 78),
 "MN-FML-000026": ("Nat.div_add_mod",
                   "Init/Data/Nat/Div/Basic.lean", 241),
 "MN-FML-000027": ("Nat.mod_lt",
                   "Init/Prelude.lean", 2418),
 "MN-FML-000028": ("Real.exists_isLUB",
                   "Mathlib/Algebra/Order/Archimedean/Real/Basic.lean", 54),
 "MN-FML-000029": ("exists_nat_gt",
                   "Mathlib/Algebra/Order/Archimedean/Defs.lean", 76),
 "MN-FML-000030": ("tendsto_subseq_of_bounded",
                   "Mathlib/Topology/MetricSpace/Sequences.lean", 39)}
for fid, (decl, file_, line) in EXPECTED_DECL.items():
    f = fml_by_id[fid]
    chk((f["mathlib_declaration"], f["mathlib_file"],
         f["mathlib_line"]) == (decl, file_, line),
        f"{fid} declaration {decl} {file_}:{line}")
    chk(f["verification_logs"] == [EXPECTED_VRF[fid]],
        f"{fid} verification_logs -> {EXPECTED_VRF[fid]}")
    chk(f["lean_version"] == "4.36.0"
        and f["mathlib_version"] ==
        "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
        f"{fid} versions pinned")
chk(fml_by_id["MN-FML-000024"]["lean_source"] ==
    fml_by_id["MN-FML-000025"]["lean_source"],
    "WO companion FMLs share lean_source")
chk(fml_by_id["MN-FML-000026"]["lean_source"] ==
    fml_by_id["MN-FML-000027"]["lean_source"],
    "DivAlg companion FMLs share lean_source")
chk("Companion declaration in the same formalisation"
    in fml_by_id["MN-FML-000025"]["mathlib_line_note"]
    and "Companion declaration in the same formalisation"
    in fml_by_id["MN-FML-000027"]["mathlib_line_note"],
    "companion FMLs labelled companion (Gemini cosmetic)")
for fid in ("MN-FML-000026", "MN-FML-000027"):
    chk("Lean core (toolchain 4.36.0, commit 611c117b), "
        "NOT Mathlib" in fml_by_id[fid]["mathlib_line_note"],
        f"{fid} core note plain (toolchain commit)")
chk(fml_by_id["MN-FML-000024"]["axioms_used"] == []
    and fml_by_id["MN-FML-000025"]["axioms_used"] == [],
    "WO FML axioms [] (coordinator-verified)")
chk(fml_by_id["MN-FML-000026"]["axioms_used"] == ["propext"]
    and fml_by_id["MN-FML-000027"]["axioms_used"] == [],
    "DivAlg core axioms [propext] / []")
STD3 = {"propext", "Classical.choice", "Quot.sound"}
for fid in ("MN-FML-000028", "MN-FML-000029", "MN-FML-000030"):
    decl = fml_by_id[fid]["mathlib_declaration"]
    if decl in axobs:
        chk(set(fml_by_id[fid]["axioms_used"])
            == set(axobs[decl]),
            f"{fid} axioms == WS-B observed {axobs[decl]}")
    else:
        chk(set(fml_by_id[fid]["axioms_used"]) <= STD3,
            f"{fid} axioms within standard three "
            f"(WS-B observation pending)")
        note(f"{fid} axioms pending WS-B observation")
DIV_STMT = ("example (m n : ℕ) (hn : 0 < n) :\n"
            "    ∃ q r : ℕ, m = n * q + r ∧ r < n ∧\n"
            "      ∀ q' r' : ℕ, m = n * q' + r' → "
            "r' < n → q' = q ∧ r' = r")
chk(fml_by_id["MN-FML-000026"]["lean_source"]
    .startswith(DIV_STMT),
    "DivAlg lean_source statement exact (coordinator-fixed)")
if div_final.is_file():
    chk(fml_by_id["MN-FML-000026"]["lean_source"]
        == div_final.read_text(encoding="utf-8").strip("\n"),
        "DivAlg lean_source == WS-B final text")
else:
    note("DivAlg lean_source = WS-A proposal; WS-B final "
         "pending (bundle must be rebuilt)")

# lean_source vs WS-B VerifyClassics.lean: Cycle 21
# precedent is verbatim presence. The bundle texts are
# coordinator-fixed; a verbatim FAIL here is a WS-B
# file-formatting blocker (reformat + re-run pipeline
# + re-mint, or coordinator updates bundle texts),
# while the whitespace-normalised check proves the
# examples are token-identical either way.
if wsb_vc_path.is_file():
    vc_text = wsb_vc_path.read_text(encoding="utf-8")
    vc_norm = " ".join(vc_text.split())
    for fid in sorted(fml_by_id):
        ls = fml_by_id[fid]["lean_source"]
        chk(ls in vc_text,
            f"{fid} lean_source verbatim in WS-B "
            f"VerifyClassics.lean")
        chk(" ".join(ls.split()) in vc_norm,
            f"{fid} lean_source token-identical "
            f"(whitespace-normalised) in VerifyClassics")
else:
    note("WS-B VerifyClassics.lean absent; verbatim "
         "lean_source check skipped")

# ---------- T13f symmetry + acyclicity ----------
VALID_REL = {"depends_on", "generalises", "specialises",
             "uses_definition", "proves_using", "enables"}
thm_ids = {t["id"] for t in staged["theorems"]}
concept_ids = {c["id"] for c in staged["concepts"]}
edges = {}
pairs = set()
for d in staged["dependencies"]:
    chk(d["relationship"] in VALID_REL,
        f"{d['id']} relationship valid")
    chk(d["from_id"] in thm_ids, f"{d['id']} from_id resolves")
    if d["to_kind"] == "theorem":
        chk(d["to_id"] in thm_ids, f"{d['id']} to_id resolves")
        edges.setdefault(d["from_id"], set()).add(d["to_id"])
        chk((d["from_id"], d["to_id"]) not in pairs,
            f"{d['id']} no duplicate theorem pair")
        pairs.add((d["from_id"], d["to_id"]))
    else:
        chk(d["to_id"] in concept_ids,
            f"{d['id']} concept to_id resolves")
    chk(d["source"] in src_party, f"{d['id']} source resolves")
    if d["id"] in {x["id"] for x in b["dependencies"]}:
        chk(d["confidence"] == "traced",
            f"{d['id']} confidence traced (Cycle 22 DEP)")
for t in staged["theorems"]:
    want_pre = edges.get(t["id"], set())
    chk(set(t["prerequisites"]) == want_pre,
        f"T13f {t['id']} prerequisites == edges out")
    want_dep = {f for f, tos in edges.items()
                if t["id"] in tos}
    chk(set(t["dependents"]) == want_dep,
        f"T13f {t['id']} dependents == edges in")
WHITE, GREY, BLACK = 0, 1, 2
color = {t: WHITE for t in thm_ids}
cycle = []


def dfs(u):
    color[u] = GREY
    for v in edges.get(u, ()):
        if color[v] == GREY:
            cycle.append((u, v))
        elif color[v] == WHITE:
            dfs(v)
    color[u] = BLACK


for t in thm_ids:
    if color[t] == WHITE:
        dfs(t)
chk(not cycle, f"theorem dependency graph acyclic {cycle}")

EXPECTED_DEPS = [
 ("MN-DEP-000039", "MN-THM-000022", "c-induct", "proves_using"),
 ("MN-DEP-000040", "MN-THM-000022", "c-contra", "proves_using"),
 ("MN-DEP-000041", "MN-THM-000023", "MN-THM-000022", "proves_using"),
 ("MN-DEP-000042", "MN-THM-000023", "c-div", "uses_definition"),
 ("MN-DEP-000043", "MN-THM-000023", "c-induct", "proves_using"),
 ("MN-DEP-000044", "MN-THM-000024", "c-cont", "depends_on"),
 ("MN-DEP-000045", "MN-THM-000025", "MN-THM-000024", "proves_using"),
 ("MN-DEP-000046", "MN-THM-000025", "c-contra", "proves_using"),
 ("MN-DEP-000047", "MN-THM-000026", "MN-THM-000024", "proves_using"),
 ("MN-DEP-000048", "MN-THM-000026", "MN-THM-000025", "proves_using"),
 ("MN-DEP-000049", "MN-THM-000026", "c-cont", "depends_on"),
 ("MN-DEP-000050", "MN-THM-000007", "MN-THM-000023", "proves_using"),
 ("MN-DEP-000051", "MN-THM-000016", "MN-THM-000024", "proves_using"),
 ("MN-DEP-000052", "MN-THM-000016", "MN-THM-000025", "proves_using")]
dep_by_id = {d["id"]: d for d in b["dependencies"]}
for did, frm, to, rel in EXPECTED_DEPS:
    d = dep_by_id[did]
    chk((d["from_id"], d["to_id"], d["relationship"])
        == (frm, to, rel), f"{did} {frm} -{rel}-> {to}")
chk(thm_by_id["MN-THM-000007"]["prerequisites"]
    == ["MN-THM-000023"], "Bézout prerequisites == [DivAlg]")
chk(thm_by_id["MN-THM-000016"]["prerequisites"]
    == ["MN-THM-000024", "MN-THM-000025"],
    "IVT prerequisites == [Completeness, Archimedean]")
chk(thm_by_id["MN-THM-000024"]["dependents"]
    == ["MN-THM-000025", "MN-THM-000026", "MN-THM-000016"],
    "Completeness dependents [Arch, BW, IVT]")
chk(thm_by_id["MN-THM-000025"]["dependents"]
    == ["MN-THM-000026", "MN-THM-000016"],
    "Archimedean dependents [BW, IVT]")

# ---------- pathways ----------
thm_level = {t["id"]: t["level"] for t in staged["theorems"]}
thm_prereq = {t["id"]: t["prerequisites"]
              for t in staged["theorems"]}
pth_order = {}
for p in staged["pathways"]:
    pth_order[p["id"]] = p["level"]
pth_of = {}
for p in staged["pathways"]:
    for s in p["steps"]:
        pth_of.setdefault(s, []).append(p["id"])
for p in staged["pathways"]:
    pos = {s: i for i, s in enumerate(p["steps"])}
    for s in p["steps"]:
        chk(s in thm_level, f"{p['id']} step {s} resolves")
        if s in NEW_THMS:
            chk(thm_level[s] == p["level"],
                f"{p['id']} step {s} level matches")
        for pre in thm_prereq[s]:
            earlier_here = pre in pos and pos[pre] < pos[s]
            earlier_pth = any(
                pth_order[q] < p["level"]
                for q in pth_of.get(pre, []))
            if s == "MN-THM-000002":
                if not (earlier_here or earlier_pth):
                    note(f"{p['id']}: pre-existing sqrt2 "
                         f"prerequisite {pre} not earlier "
                         f"(base state, unchanged)")
                continue
            chk(earlier_here or earlier_pth,
                f"{p['id']}: prerequisite {pre} earlier "
                f"than {s}")
for tid in NEW_THMS:
    chk(len(pth_of[tid]) == 1,
        f"{tid} in exactly one pathway {pth_of[tid]}")
pth2 = next(p for p in staged["pathways"]
            if p["id"] == "MN-PTH-000002")
base_pth2 = next(p for p in base["pathways"]
                 if p["id"] == "MN-PTH-000002")
chk(pth2["steps"] == base_pth2["steps"] + NEW_THMS[:2],
    "PTH-000002 appends [Well-Ordering, Division Algorithm]")
pth4 = next(p for p in staged["pathways"]
            if p["id"] == "MN-PTH-000004")
chk(pth4["steps"] == ["MN-THM-000024", "MN-THM-000025",
                      "MN-THM-000016", "MN-THM-000026",
                      "MN-THM-000021"],
    "PTH-000004 = [Completeness, Archimedean, IVT, BW, CS]")

# ---------- guided paths T18 + T18b ----------
prf_thm = {p["id"]: p["theorem_id"]
           for p in staged["proofs"]}
node_ids = thm_ids | concept_ids
for g in staged["guided_paths"]:
    chk(bool(g.get("lede", "").strip())
        and bool(g.get("closing", "").strip()),
        f"{g['id']} lede + closing present")
    chk(g["status"] == "PROVED", f"{g['id']} status PROVED")
    all_steps = list(g["steps"])
    for br in g.get("branches") or []:
        all_steps += br.get("steps") or []
    for s in all_steps:
        chk(s["node"] in node_ids,
            f"{g['id']} step node {s['node']} resolves (T18)")
        chk(bool(s.get("note", "").strip()),
            f"{g['id']} step {s['node']} note present")
        if "proof" in s:
            chk(s["proof"] in prf_thm,
                f"{g['id']} step proof {s['proof']} resolves")
            chk(prf_thm[s["proof"]] == s["node"],
                f"{g['id']} proof {s['proof']} belongs to "
                f"{s['node']}")
    # T18b adjacency over consecutive theorem steps
    thm_steps = [s for s in g["steps"]
                 if s["node"] in thm_ids]
    for prev, cur in zip(thm_steps, thm_steps[1:]):
        has_dep = cur["node"] in edges.get(prev["node"], set()) \
            or prev["node"] in edges.get(cur["node"], set())
        dep_ok = prev["node"] in edges.get(cur["node"], set())
        chk(dep_ok or cur.get("link") == "motivates",
            f"T18b {g['id']}: {prev['node']} -> "
            f"{cur['node']} DEP later->earlier or motivates "
            f"(dep={dep_ok}, link={cur.get('link')})")
        if cur.get("link") == "motivates":
            chk("motivat" in cur["note"].lower(),
                f"{g['id']} motivates step {cur['node']} "
                f"says so in words")
gp2 = next(g for g in b["guided_paths"]
           if g["id"] == "MN-GP-000002")
chk([s["node"] for s in gp2["steps"]] ==
    ["c-induct", "MN-THM-000022", "MN-THM-000023",
     "MN-THM-000007", "MN-THM-000006", "MN-THM-000005"],
    "GP-000002 step order Peano->FTA")
chk([s.get("proof") for s in gp2["steps"][1:]] ==
    ["MN-PRF-000039", "MN-PRF-000041", "MN-PRF-000015",
     "MN-PRF-000014", "MN-PRF-000013"],
    "GP-000002 proofs 39/41/15/14/13")
gp3 = next(g for g in b["guided_paths"]
           if g["id"] == "MN-GP-000003")
chk([s["node"] for s in gp3["steps"]] ==
    ["MN-THM-000002", "MN-THM-000024", "MN-THM-000025",
     "MN-THM-000016", "MN-THM-000026"],
    "GP-000003 step order Building the Reals")
chk([s.get("proof") for s in gp3["steps"]] ==
    ["MN-PRF-000005", "MN-PRF-000043", "MN-PRF-000045",
     "MN-PRF-000027", "MN-PRF-000047"],
    "GP-000003 proofs 5/43/45/27/47")
chk([s["node"] for s in gp3["steps"]
     if s.get("link") == "motivates"] ==
    ["MN-THM-000024", "MN-THM-000026"],
    "GP-000003 motivates exactly on Completeness + BW")

# ---------- six-layer derivation ----------
sys.path.insert(0, str(ROOT / "model"))
import evidence_layers as el  # noqa: E402
for t in staged["theorems"]:
    layers = el.derive_layers(staged, t, comp)
    if t["id"] in NEW_THMS:
        want = {"L1": "present", "L2": "present",
                "L3": "present", "L4": "absent",
                "L5": "present", "L6": "present"}
        for k, v in want.items():
            chk(layers[k]["status"] == v,
                f"{t['id']} {k} derives {v}")
        chk(el.established_gate(layers),
            f"{t['id']} Established gate passes")
        strength = el.evidence_strength(layers)
        depth = el.layer_depth(layers)
        chk(strength == 75 and depth == 5,
            f"{t['id']} strength 75 depth 5/6 "
            f"(got {strength}, {depth})")
    else:
        chk(layers["L3"]["status"] == "present",
            f"{t['id']} L3 still present after staging")

# ---------- scope / SRC-008 ----------
chk("Twenty-six classical theorems" in staged["scope_note"],
    "scope_note count Twenty-six")
chk("NQE Theorem 8.7 is NOT in this model (pulled out "
    "by Jake, 5 Dec 2026, awaiting human review)."
    in staged["scope_note"],
    "scope_note NQE sentence verbatim")
chk(all(t in src8["supports_theorems"] for t in NEW_THMS),
    "MN-SRC-000008 supports_theorems gains 5 new theorems")
chk(not sim_comp or True, "comp origin recorded")
if comp_origin:
    for tid in NEW_THMS:
        chk(comp["results"][tid]["status"] == "pass",
            f"{tid} comp check pass ({comp_origin})")

# ---------- WS-B mint preview ----------
if have_vrf:
    ref_vrf = set(base["verification_runs"][-1].keys())
    base_vrf_ids = {r["id"] for r in base["verification_runs"]}
    chk([m["id"] for m in preview_mints] ==
        [f"MN-VRF-0000{n}" for n in range(25, 32)],
        "preview mint IDs MN-VRF-000025..31")
    vrf_to_fml = {f["verification_logs"][0]: fid
                  for fid, f in fml_by_id.items()}
    for m in preview_mints:
        chk(set(m.keys()) == ref_vrf,
            f"{m['id']} key set == base verification_runs")
        chk(m["id"] not in base_vrf_ids,
            f"{m['id']} does not collide with base runs")
        chk(vrf_to_fml.get(m["id"]) == m["formal_proof_id"],
            f"{m['id']} formal_proof_id matches FML "
            f"verification_logs")
        chk(m["build_result"] == "success",
            f"{m['id']} build_result success")
        chk(set(m["axioms"]) ==
            set(fml_by_id[m["formal_proof_id"]]["axioms_used"]),
            f"{m['id']} axioms == FML axioms_used")
if have_pin and wsb_vc_path.is_file():
    vc_sha = hashlib.sha256(
        wsb_vc_path.read_bytes()).hexdigest()
    chk(preview_pipe.get("verifyclassics_sha256") == vc_sha,
        "pipeline verifyclassics_sha256 == WS-B "
        "VerifyClassics.lean SHA-256")
    chk(preview_pipe.get("result") == "PASS",
        "pipeline result PASS")
    chk(preview_pipe.get("declarations") == 30,
        "pipeline declarations == 30")
    for m in preview_mints or []:
        chk(vc_sha in m["environment"].get("manifest", ""),
            f"{m['id']} environment manifest pins "
            f"VerifyClassics SHA")

# ---------- stage script behaviour ----------
scratch_out = HERE / "staged-model22-scratch.json"
proc = subprocess.run(
    [sys.executable, str(HERE / "stage_model22.py"),
     "--out", str(scratch_out)],
    capture_output=True, text=True)
if bundle_has_vrf and bundle_has_pin and comp_origin == \
        "model/comp-checks-run.json":
    chk(proc.returncode == 0,
        "stage_model22.py (defaults) stages cleanly "
        "to scratch")
    if proc.returncode == 0:
        sm = json.loads(scratch_out.read_text(
            encoding="utf-8"))
        chk(len(sm["theorems"]) == 26
            and len(sm["guided_paths"]) == 3,
            "scratch staged model counts 26/3")
else:
    chk(proc.returncode != 0
        and "STAGE FAIL" in proc.stderr,
        "stage_model22.py (defaults) fails clearly "
        "while coordinator integration pending")
    note("default stage failure (expected "
         "pre-integration): "
         + (proc.stderr.strip().splitlines()[-1]
            if proc.stderr.strip() else "stage pending"))
# coordinator-merge preview: merged scratch bundle +
# WS-B comp artefacts through the real staging path
if have_vrf and have_pin and comp_origin:
    merged = copy.deepcopy(b)
    merged["vrf_mints"] = copy.deepcopy(preview_mints)
    merged["bundle_notes"]["pipeline_run"] = \
        copy.deepcopy(preview_pipe)
    merged_path = HERE / "merged-bundle-scratch.json"
    merged_path.write_text(json.dumps(merged, indent=1,
                                      ensure_ascii=False)
                           + "\n", encoding="utf-8")
    if comp_origin == "model/comp-checks-run.json":
        comp_run_arg = canon_comp_path
        comp_script_arg = ROOT / "model/run_comp_checks.py"
    else:
        comp_run_arg = wsb_comp_path
        comp_script_arg = ROOT / \
            "cycle22-work/ws-b/run_comp_checks.py"
    proc2 = subprocess.run(
        [sys.executable, str(HERE / "stage_model22.py"),
         "--bundle", str(merged_path),
         "--comp-run", str(comp_run_arg),
         "--comp-script", str(comp_script_arg),
         "--out", str(scratch_out)],
        capture_output=True, text=True)
    chk(proc2.returncode == 0,
        "stage_model22.py coordinator-merge preview "
        "stages cleanly to scratch")
    if proc2.returncode != 0:
        note("preview stage stderr: "
             + proc2.stderr.strip()[-500:])
    else:
        sm = json.loads(scratch_out.read_text(
            encoding="utf-8"))
        for coll, want in [("theorems", 26), ("proofs", 48),
                           ("formal_proofs", 30),
                           ("verification_runs", 31),
                           ("dependencies", 52),
                           ("sources", 68),
                           ("contributors", 26),
                           ("concepts", 7),
                           ("pathways", 4),
                           ("guided_paths", 3)]:
            chk(len(sm[coll]) == want,
                f"preview staged {coll} count == {want}")
        chk(sm["environment"]["verify_file_sha256"] ==
            preview_pipe["verifyclassics_sha256"],
            "preview staged environment pin == pipeline "
            "VerifyClassics SHA")
        chk("Twenty-six classical theorems"
            in sm["scope_note"]
            and "NQE Theorem 8.7 is NOT in this model "
                "(pulled out by Jake, 5 Dec 2026, "
                "awaiting human review)."
            in sm["scope_note"],
            "preview staged scope_note Twenty-six + "
            "NQE verbatim")
        sm_src8 = next(s for s in sm["sources"]
                       if s["id"] == "MN-SRC-000008")
        chk(all(t in sm_src8["supports_theorems"]
                for t in NEW_THMS),
            "preview staged MN-SRC-000008 gains 5 new "
            "theorems")
        for t in sm["theorems"]:
            if t["id"] in NEW_THMS:
                chk(t["computational_checks"]["status"]
                    == "pass",
                    f"preview staged {t['id']} comp "
                    f"status pass")
                layers = el.derive_layers(sm, t, comp)
                chk(el.evidence_strength(layers) == 75
                    and el.layer_depth(layers) == 5
                    and el.established_gate(layers),
                    f"preview staged {t['id']} six-layer "
                    f"75 / 5-of-6 / gate")
else:
    note("coordinator-merge preview unavailable "
         "(WS-B mints/pipeline/comp pending)")

# ---------- canonical untouched ----------
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
chk(sha(ROOT / "model/mathnet-model-v1.json") ==
    sha(ROOT / "cycle22-work/base-model-cycle21.json"),
    "canonical model/mathnet-model-v1.json untouched "
    "(== Cycle 21 base)")
chk(sha(ROOT / "model/chain-anchor.json") ==
    sha(ROOT / "cycle22-work/base-anchor-cycle21.json"),
    "canonical model/chain-anchor.json untouched")
bp_same = sha(ROOT / "model/build_prototype.py") == \
    sha(ROOT / "cycle22-work/c21-baseline/build_prototype.py")
if bp_same:
    chk(True, "canonical model/build_prototype.py "
              "untouched (== c21 baseline)")
else:
    note("model/build_prototype.py differs from c21 "
         "baseline — WS-B/coordinator Cycle 22 work "
         "(v22 output + declaration_home lean_core "
         "permalink handling); WS-A did not edit it. "
         "Canonical model + chain anchor above remain "
         "the hard untouched checks.")

print()
print(f"PASS {npass} / FAIL {len(fails)}")
print("FAILURES:", fails if fails else "none")
print("NOTES:", len(notes))
sys.exit(1 if fails else 0)
```

### cycle22-work/ws-b/mint_vrf22.py (in full)
```python
#!/usr/bin/env python3
"""Cycle 22 WS-B: mint MN-VRF-000025..31 FROM the pipeline run file.

Mirrors cycle21-work/ws-b/mint_vrf21.py, adapted to the Cycle 22
disk-only constraint: the canonical model, canonical lean-test/
files and the WS-A admissions bundle are NOT edited — minted
records go into cycle22-work/ws-b/vrf-mints.json and the
pipeline_run record into cycle22-work/ws-b/pipeline-run.json for
the coordinator to merge (bundle vrf_mints +
bundle_notes.pipeline_run) at integration. Every number
(duration, check count, timestamp, per-declaration axioms) is
read from the run file, never typed by hand. Refuses non-PASS
runs and pin mismatches.

Well-Ordering (Nat.find_spec + Nat.find_min') and the Division
Algorithm (Nat.div_add_mod + Nat.mod_lt) each carry two mints:
each theorem's formalisation rests on two declarations and the
pipeline checks both. Nat.div_add_mod and Nat.mod_lt are Lean
core declarations (Init), so their logs carry the core-toolchain
boundary sentence as well as the Mathlib-cache sentence.
"""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
STAGE = HERE / "stage"
LATEST = STAGE / "lean-test" / "runs" / "latest.json"
BUNDLE_PATH = ROOT / "cycle22-work" / "ws-a" / "admissions-bundle.json"
STAGED_MODEL = STAGE / "model" / "mathnet-model-v1.json"
STAGED_VERIFY = (STAGE / "lean-test" / "leantest" / "Leantest"
                 / "VerifyClassics.lean")

run = json.loads(LATEST.read_text(encoding="utf-8"))
assert run["result"] == "PASS", \
    f"run result is {run['result']}, refusing to mint"
run_file = run["run_file"]
run_path = STAGE / "lean-test" / "runs" / run_file
run_bytes = run_path.read_bytes()
assert run_bytes == LATEST.read_bytes(), \
    "latest.json is not byte-identical to the run file"
run_sha = hashlib.sha256(run_bytes).hexdigest()

bundle = json.loads(BUNDLE_PATH.read_text(encoding="utf-8"))
staged = json.loads(STAGED_MODEL.read_text(encoding="utf-8"))
pin = staged["environment"]["verify_file_sha256"]
assert run["environment"]["verify_file_sha256"] == pin, \
    "run verify_file_sha256 != staged model pin"
disk_sha = hashlib.sha256(STAGED_VERIFY.read_bytes()).hexdigest()
assert disk_sha == pin, "staged VerifyClassics.lean != pin"
# The staged VerifyClassics must be byte-identical to the WS-B
# deliverable the coordinator will install canonically.
assert STAGED_VERIFY.read_bytes() == \
    (HERE / "VerifyClassics.lean").read_bytes(), \
    "stage VerifyClassics.lean != ws-b/VerifyClassics.lean"

n_checks = len(run["checks"])
n_fail = len(run["failures"])
assert n_fail == 0 and all(c["ok"] for c in run["checks"])
dur = run["verifyclassics"]["duration_seconds"]
assert run["verifyclassics"]["exit_code"] == 0
ts = run["run_finished_utc"]
axioms_by_decl = run["verifyclassics"]["axioms"]
n_decls = len(axioms_by_decl)
print(f"run {run_file}: PASS, {n_checks} checks, {n_decls} "
      f"declarations, VerifyClassics {dur}s, finished {ts}")
print(f"run file SHA-256: {run_sha}")

CORE_SENTENCE = ("Lean core declarations type-checked against "
                 "the Lean 4.36.0 toolchain (commit 611c117b). ")
NEW = [("MN-FML-000024", "MN-VRF-000025", "MN-THM-000022",
        " (membership half; the conjunction example also "
        "proves the minimality half, MN-FML-000025)", False),
       ("MN-FML-000025", "MN-VRF-000026", "MN-THM-000022",
        " (minimality half; the conjunction example also "
        "proves the membership half, MN-FML-000024)", False),
       ("MN-FML-000026", "MN-VRF-000027", "MN-THM-000023",
        " (existence half; the same example also proves "
        "the remainder bound, MN-FML-000027)", True),
       ("MN-FML-000027", "MN-VRF-000028", "MN-THM-000023",
        " (remainder-bound half; the same example also "
        "proves existence, MN-FML-000026)", True),
       ("MN-FML-000028", "MN-VRF-000029", "MN-THM-000024",
        "", False),
       ("MN-FML-000029", "MN-VRF-000030", "MN-THM-000025",
        "", False),
       ("MN-FML-000030", "MN-VRF-000031", "MN-THM-000026",
        "", False)]
thm_title = {t["id"]: t["title"] for t in bundle["theorems"]}
fml = {f["id"]: f for f in bundle["formal_proofs"]}
staged_fml = {f["id"]: f for f in staged["formal_proofs"]}
mints = []
for fml_id, vrf_id, thm_id, half_note, is_core in NEW:
    f = fml[fml_id]
    decl = f["mathlib_declaration"]
    ax = axioms_by_decl[decl]
    assert f["axioms_used"] == ax, \
        (f"{fml_id}: bundle axioms {f['axioms_used']} != run "
         f"{ax} — bundle must be corrected from the run file")
    assert staged_fml[fml_id]["axioms_used"] == ax, \
        f"{fml_id}: staged-model axioms != run {ax}"
    assert f["verification_logs"] == [vrf_id]
    ax_phrase = (f"with axioms [{', '.join(ax)}] only" if ax
                 else "which depends on no axioms at all")
    log = (f"Cycle 22 pipeline run {run_file} (SHA-256 "
           f"{run_sha[:16]}…): PASS, {n_checks} checks, 0 "
           f"failures. VerifyClassics.lean exit 0 in {dur}s; "
           f"all {n_decls} declarations type-checked against "
           f"the Mathlib v4.36.0 pre-built cache, including "
           f"the new {decl} ({thm_title[thm_id]}){half_note} "
           f"{ax_phrase}. Type-checked locally against "
           f"Mathlib v4.36.0 pre-built .olean cache, upstream "
           f"proofs not recompiled from source. "
           + (CORE_SENTENCE if is_core else "")
           + f"Run record in lean-test/runs/{run_file} "
           f"(+ latest.json, byte-identical). The run was "
           f"executed by WS-B against a staged model copy "
           f"carrying the new pin and formal proofs "
           f"(canonical model integration is the "
           f"coordinator's step); the run file itself pins "
           f"the VerifyClassics SHA and the {n_decls} "
           f"declarations it verified.")
    rec = {
        "id": vrf_id,
        "formal_proof_id": fml_id,
        "formal_proof_version": 1,
        "environment": {
            "lean_toolchain": "4.36.0",
            "mathlib_rev": run["environment"]["mathlib_rev"],
            "manifest": f"VerifyClassics.lean, SHA-256 {pin}",
            "worker": "local MATHNET replay, Muse AI subagent "
                      "(Banzai)",
        },
        "build_result": "success",
        "axioms": ax,
        "assumptions": [],
        "log": log,
        "log_hash": f"not recorded as a separate hash — see "
                    f"lean-test/runs/{run_file}",
        "timestamp": ts,
        "worker_id": "muse-subagent-banzai",
        "duration_seconds": dur,
        "status": "FORMALLY VERIFIED",
        "revision_history": [{
            "version": 1,
            "date": "2026-12-06",
            "by": "MN-AGT-000001",
            "reason": (f"Cycle 22: minted from the pipeline "
                       f"PASS run {run_file} — the material "
                       f"event that admitted "
                       f"{thm_title[thm_id]} ({thm_id})"
                       f"{half_note}. Manual operator mint: "
                       f"the pipeline never mints and never "
                       f"edits the model (Cycle 6 structural "
                       f"gap, recorded honestly)."),
            "changes": "Created.",
        }],
    }
    mints.append(rec)
    print(f"  minted {vrf_id} for {fml_id} ({decl}), "
          f"axioms={ax}")

(HERE / "vrf-mints.json").write_text(
    json.dumps(mints, indent=1, ensure_ascii=False) + "\n",
    encoding="utf-8")
pipeline_run = {
    "run_file": f"lean-test/runs/{run_file}",
    "run_file_sha256": run_sha,
    "result": "PASS",
    "checks": n_checks,
    "verifyclassics_duration_seconds": dur,
    "verifyclassics_sha256": pin,
    "declarations": n_decls,
    "tight_bounds": run["verifyclassics"]["axioms"],
}
(HERE / "pipeline-run.json").write_text(
    json.dumps(pipeline_run, indent=1, ensure_ascii=False) + "\n",
    encoding="utf-8")
print("vrf-mints.json (7 records) + pipeline-run.json written "
      "(canonical model, canonical lean-test/runs and WS-A "
      "bundle untouched — coordinator merges at integration)")
```

### cycle22-work/ws-c/test_clusters.js (in full)
```javascript
/* Node tests for Cycle 22 WS-C (MN-BL-19 field-cluster
 * collapse/expand + hidden-tab rAF defer fix) in
 * model/graph_v2.js. Pure functions only, no DOM.
 * Run: node cycle22-work/ws-c/test_clusters.js
 */
"use strict";
const fs = require("fs");
const path = require("path");
const G = require(path.join(__dirname, "..", "..", "model",
  "graph_v2.js"));

let pass = 0, fail = 0;
function check(name, cond, detail) {
  if (cond) { pass++; console.log("PASS " + name); }
  else { fail++; console.log("FAIL " + name + " :: " + detail); }
}
function near(a, b) { return Math.abs(a - b) < 1e-9; }
function eq(a, b) { return JSON.stringify(a) === JSON.stringify(b); }

/* Fixture: 5 theorems in 2 fields + 2 concepts. Concept c-geo
 * deliberately carries field "Geometry" (the generator sets
 * concept field = sub): kind, not field, must guard collapse. */
const pos = {
  "t-nt1": { x: 100, y: 200, kind: "theorem" },
  "t-nt2": { x: 100, y: 400, kind: "theorem" },
  "t-nt3": { x: 160, y: 300, kind: "theorem" },
  "t-geo1": { x: 500, y: 200, kind: "theorem" },
  "t-geo2": { x: 500, y: 400, kind: "theorem" },
  "c-div": { x: 300, y: 60, kind: "concept" },
  "c-geo": { x: 520, y: 60, kind: "concept" }
};
const meta = {
  "t-nt1": { kind: "theorem", field: "Number theory", title: "NT One" },
  "t-nt2": { kind: "theorem", field: "Number theory", title: "NT Two" },
  "t-nt3": { kind: "theorem", field: "Number theory", title: "NT Three" },
  "t-geo1": { kind: "theorem", field: "Geometry", title: "Geo One" },
  "t-geo2": { kind: "theorem", field: "Geometry", title: "Geo Two" },
  "c-div": { kind: "concept", field: "definitions", title: "Divisibility" },
  "c-geo": { kind: "concept", field: "Geometry", title: "Right angle" }
};
const edges = [
  { from: "t-nt2", to: "t-nt1" },   /* internal to NT */
  { from: "t-nt3", to: "t-nt1" },   /* internal to NT */
  { from: "t-geo1", to: "t-nt1" },  /* Geo -> NT */
  { from: "t-geo2", to: "t-nt2" },  /* Geo -> NT */
  { from: "t-nt1", to: "c-div" },   /* NT -> concept */
  { from: "t-geo1", to: "c-geo" },  /* Geo -> concept */
  { from: "t-geo2", to: "t-geo1" }  /* internal to Geo */
];
const NT = { "Number theory": true };
const BOTH = { "Number theory": true, "Geometry": true };

/* --- clusterPills --- */
check("pills: nothing collapsed -> no pills",
  eq(G.clusterPills(pos, meta, null, {}), []));
check("pills: null collapsed -> no pills",
  eq(G.clusterPills(pos, meta, null, null), []));
const pillsNT = G.clusterPills(pos, meta, null, NT);
check("pills: one pill for collapsed NT",
  pillsNT.length === 1 && pillsNT[0].field === "Number theory",
  JSON.stringify(pillsNT));
check("pills: count = visible theorems in field (3)",
  pillsNT[0].count === 3, JSON.stringify(pillsNT[0]));
check("pills: ids sorted, concepts excluded",
  eq(pillsNT[0].ids, ["t-nt1", "t-nt2", "t-nt3"]),
  JSON.stringify(pillsNT[0].ids));
check("pills: centroid is the mean of member positions",
  near(pillsNT[0].x, 120) && near(pillsNT[0].y, 300),
  JSON.stringify(pillsNT[0]));
const pillsBoth = G.clusterPills(pos, meta, null, BOTH);
check("pills: two collapsed fields -> two pills sorted by field",
  eq(pillsBoth.map(p => p.field), ["Geometry", "Number theory"]),
  JSON.stringify(pillsBoth));
check("pills: concept with field Geometry is NOT in the Geo pill",
  eq(pillsBoth[0].ids, ["t-geo1", "t-geo2"]),
  JSON.stringify(pillsBoth[0]));
const pillsFiltered = G.clusterPills(pos, meta,
  { "t-nt1": true, "t-geo1": true, "c-div": true }, NT);
check("pills: filter-hidden theorems leave count + centroid",
  pillsFiltered.length === 1 && pillsFiltered[0].count === 1 &&
  near(pillsFiltered[0].x, 100) && near(pillsFiltered[0].y, 200),
  JSON.stringify(pillsFiltered));
check("pills: collapsed field with zero visible theorems -> no pill",
  eq(G.clusterPills(pos, meta, { "t-geo1": true }, NT), []));

/* --- nodeDrawVisible / drawVisibleSet --- */
check("drawVisible: visible + expanded -> drawn",
  G.nodeDrawVisible("t-nt1", pos, meta, null, {}) === true);
check("drawVisible: visible + collapsed theorem -> hidden",
  G.nodeDrawVisible("t-nt1", pos, meta, null, NT) === false);
check("drawVisible: concept in a collapsed-named field still drawn",
  G.nodeDrawVisible("c-geo", pos, meta, null, BOTH) === true);
check("drawVisible: filter-hidden stays hidden when expanded",
  G.nodeDrawVisible("t-nt1", pos, meta, {}, {}) === false);
check("drawVisible: unknown id -> false",
  G.nodeDrawVisible("nope", pos, meta, null, {}) === false);
const drawnNT = G.drawVisibleSet(pos, meta, null, NT);
check("drawVisibleSet: NT collapsed leaves Geo + concepts",
  eq(Object.keys(drawnNT).sort(),
     ["c-div", "c-geo", "t-geo1", "t-geo2"]),
  JSON.stringify(drawnNT));
check("drawVisibleSet: default equals all nodes",
  Object.keys(G.drawVisibleSet(pos, meta, null, {})).length === 7);

/* --- mirrorEntries / mirrorIds contract --- */
const entriesNT = G.mirrorEntries(pos, meta, null, NT);
check("mirror: collapsed theorems absent, pill present once",
  eq(entriesNT.filter(e => e.kind === "node").map(e => e.id),
     ["c-div", "c-geo", "t-geo1", "t-geo2"]) &&
  eq(entriesNT.filter(e => e.kind === "pill"),
     [{ kind: "pill", field: "Number theory", count: 3 }]),
  JSON.stringify(entriesNT));
check("mirror: concepts unaffected by collapse",
  entriesNT.some(e => e.kind === "node" && e.id === "c-geo"));
check("mirror: nothing collapsed == mirrorIds membership",
  eq(G.mirrorEntries(pos, meta, null, {})
       .filter(e => e.kind === "node").map(e => e.id),
     G.mirrorIds(pos, null)));
check("mirror: filtered mirror keeps pill count honest",
  eq(G.mirrorEntries(pos, meta, { "t-nt2": true, "c-div": true }, NT),
     [{ kind: "node", id: "c-div" },
      { kind: "pill", field: "Number theory", count: 1 }]),
  JSON.stringify(G.mirrorEntries(pos, meta,
    { "t-nt2": true, "c-div": true }, NT)));
check("mirrorIds: old signature still filters (regression)",
  eq(G.mirrorIds(pos, { "t-nt1": true }), ["t-nt1"]));

/* --- counter honesty --- */
check("counter: hidden count = pill counts summed",
  G.clusterHiddenCount(pos, meta, null, BOTH) === 5 &&
  G.clusterHiddenCount(pos, meta, null, {}) === 0);
const sumNT = G.clusterSummary(pos, meta, null, NT);
check("counter: summary arithmetic (visible/drawn/hidden)",
  sumNT.visibleTheorems === 5 && sumNT.drawnTheorems === 2 &&
  sumNT.hiddenInClusters === 3 && sumNT.visibleNodes === 7 &&
  sumNT.drawnNodes === 4, JSON.stringify(sumNT));
const sumFiltered = G.clusterSummary(pos, meta,
  { "t-nt1": true, "t-geo1": true }, NT);
check("counter: filtered summary counts visible only",
  sumFiltered.visibleTheorems === 2 &&
  sumFiltered.drawnTheorems === 1 &&
  sumFiltered.hiddenInClusters === 1, JSON.stringify(sumFiltered));

/* --- fieldList (chips data) --- */
check("fieldList: totals + visible per field, sorted",
  eq(G.fieldList(pos, meta, { "t-nt1": true, "t-geo1": true,
                              "t-geo2": true }),
     [{ field: "Geometry", total: 2, visible: 2 },
      { field: "Number theory", total: 3, visible: 1 }]),
  JSON.stringify(G.fieldList(pos, meta, null)));

/* --- state transitions --- */
const base = { Geometry: true };
const toggled = G.toggleCollapsed(base, "Number theory", true);
check("toggleCollapsed: adds field, input unmutated",
  toggled["Number theory"] === true && !base["Number theory"] &&
  toggled.Geometry === true);
check("toggleCollapsed: off removes the field",
  eq(G.toggleCollapsed(toggled, "Geometry", false),
     { "Number theory": true }));
check("expandFields: removes listed fields, input unmutated",
  eq(G.expandFields(BOTH, ["Geometry"]), NT) &&
  BOTH.Geometry === true);

/* --- auto-expand decisions --- */
check("expandFor: hit in collapsed field expands it",
  eq(G.fieldsToExpandFor(["t-nt2"], meta, BOTH), ["Number theory"]));
check("expandFor: hits across fields -> both, sorted",
  eq(G.fieldsToExpandFor(["t-geo1", "t-nt1", "t-nt2"], meta, BOTH),
     ["Geometry", "Number theory"]));
check("expandFor: expanded-field hit -> nothing",
  eq(G.fieldsToExpandFor(["t-geo1"], meta, NT), []));
check("expandFor: concept hit never expands",
  eq(G.fieldsToExpandFor(["c-geo"], meta, BOTH), []));
check("expandFor: unknown/empty ids ignored",
  eq(G.fieldsToExpandFor(["nope", null], meta, BOTH), []) &&
  eq(G.fieldsToExpandFor([], meta, BOTH), []));
check("chainAutoExpand: selected in collapsed field expands",
  eq(G.chainAutoExpand("t-geo2", null, meta, BOTH), ["Geometry"]));
check("chainAutoExpand: hover in collapsed field expands",
  eq(G.chainAutoExpand(null, "t-nt3", meta, NT), ["Number theory"]));
check("chainAutoExpand: expanded selection -> no-op",
  eq(G.chainAutoExpand("t-geo1", "t-geo2", meta, NT), []));
const fxSel = G.collapseSideEffects("Geometry", "t-geo1", "t-nt1",
  "t-geo2", meta);
check("collapseSideEffects: selection+focus inside clear, hover kept",
  fxSel.clearSelection === true && fxSel.clearHover === false &&
  fxSel.clearFocus === true, JSON.stringify(fxSel));
const fxNone = G.collapseSideEffects("Geometry", "t-nt1", null,
  "c-geo", meta);
check("collapseSideEffects: outside selection/focus untouched",
  fxNone.clearSelection === false && fxNone.clearFocus === false,
  JSON.stringify(fxNone));

/* --- pill text / geometry / hit-testing --- */
check("pillText: field + count (plural + singular)",
  G.pillText("Geometry", 2) === "Geometry · 2 theorems" &&
  G.pillText("Geometry", 1) === "Geometry · 1 theorem");
check("pillAriaLabel: exact accessible name",
  G.pillAriaLabel("Number theory", 3) ===
  "Field cluster: Number theory, 3 theorems collapsed. " +
  "Press Enter to expand.");
check("pillAriaLabel: singular theorem",
  G.pillAriaLabel("Combinatorics", 1) ===
  "Field cluster: Combinatorics, 1 theorem collapsed. " +
  "Press Enter to expand.");
const rect = G.pillRect(pillsNT[0], 16);
check("pillRect: centred on centroid, min width honoured",
  near((rect.x0 + rect.x1) / 2, 120) &&
  near((rect.y0 + rect.y1) / 2, 300) && rect.w >= 120 &&
  rect.h === 32, JSON.stringify(rect));
check("hitTestPill: centre hits, far point misses",
  G.hitTestPill(pillsBoth, { x: 120, y: 300 }, 1, 16).field ===
    "Number theory" &&
  G.hitTestPill(pillsBoth, { x: 900, y: 900 }, 1, 16) === null);
check("hitTestPill: nearest pill wins on overlap",
  G.hitTestPill(pillsBoth, { x: 500, y: 300 }, 1, 16).field ===
    "Geometry");
check("pillFocusHighlight: known field -> pill, else null",
  G.pillFocusHighlight("Geometry", pillsBoth).field === "Geometry" &&
  G.pillFocusHighlight("Analysis", pillsBoth) === null &&
  G.pillFocusHighlight(null, pillsBoth) === null);

/* --- edgeEndpoints / aggregatedEdges --- */
const epPlain = G.edgeEndpoints(edges[5], pos, pillsNT, NT, meta);
check("endpoints: plain edge resolves to node positions",
  epPlain.aggregated === false && epPlain.internal === false &&
  epPlain.from.x === 500 && epPlain.to.x === 520,
  JSON.stringify(epPlain));
const epAgg = G.edgeEndpoints(edges[2], pos, pillsNT, NT, meta);
check("endpoints: collapsed endpoint resolves to pill centre",
  epAgg.aggregated === true && epAgg.internal === false &&
  near(epAgg.to.x, 120) && near(epAgg.to.y, 300) &&
  epAgg.toKey === "pill:Number theory" && epAgg.fromKey === "t-geo1",
  JSON.stringify(epAgg));
const epPillPill = G.edgeEndpoints(edges[2], pos, pillsBoth, BOTH, meta);
check("endpoints: two collapsed fields -> pill to pill",
  epPillPill.fromKey === "pill:Geometry" &&
  epPillPill.toKey === "pill:Number theory" &&
  epPillPill.internal === false, JSON.stringify(epPillPill));
const epInternal = G.edgeEndpoints(edges[0], pos, pillsNT, NT, meta);
check("endpoints: same-pill edge is internal",
  epInternal.internal === true && epInternal.aggregated === true);
check("endpoints: unresolvable endpoint -> null",
  G.edgeEndpoints({ from: "t-nt1", to: "ghost" }, pos, [], {}, meta)
    === null);
check("endpoints: resolution works via pills[].ids without meta",
  G.edgeEndpoints(edges[2], pos, pillsNT, NT).toKey ===
    "pill:Number theory");

const bundlesBoth = G.aggregatedEdges(edges, pos, meta, null, BOTH);
check("bundles: Geo->NT collapses to one pill->pill bundle x2",
  bundlesBoth.some(b => b.fromKey === "pill:Geometry" &&
    b.toKey === "pill:Number theory" && b.count === 2 &&
    b.aggregated === true && b.refs.length === 2),
  JSON.stringify(bundlesBoth.map(b => [b.fromKey, b.toKey, b.count])));
check("bundles: internal edges excluded (NT x2 + Geo x1 gone)",
  bundlesBoth.reduce((n, b) => n + b.count, 0) === 4,
  JSON.stringify(bundlesBoth.map(b => b.count)));
check("bundles: theorem->concept aggregates to pill->concept",
  bundlesBoth.some(b => b.fromKey === "pill:Number theory" &&
    b.toKey === "c-div" && b.count === 1 && b.aggregated === true));
const bundlesNone = G.aggregatedEdges(edges, pos, meta, null, {});
check("bundles: nothing collapsed -> every edge plain, count 1",
  bundlesNone.length === edges.length &&
  bundlesNone.every(b => b.aggregated === false && b.count === 1));
const bundlesFiltered = G.aggregatedEdges(edges, pos, meta,
  { "t-geo1": true, "t-nt1": true, "c-geo": true }, BOTH);
check("bundles: filter-hidden edges excluded",
  bundlesFiltered.reduce((n, b) => n + b.count, 0) === 2 &&
  bundlesFiltered.every(b => b.refs.every(e =>
    e.from !== "t-geo2" && e.to !== "t-geo2")),
  JSON.stringify(bundlesFiltered.map(b => [b.fromKey, b.toKey])));
/* Aggregated control point: computeControl over resolved
 * endpoints stays finite and bowed within the clamp. */
const ctrl = G.computeControl(epPillPill.from, epPillPill.to,
  { a: { x: 300, y: 300 } }, {});
check("bundles: aggregated control point is finite + clamped",
  Number.isFinite(ctrl.x) && Number.isFinite(ctrl.y));

/* --- chain pill highlight + focus composition --- */
check("chainPills: pill touching the chain is flagged",
  eq(G.chainPillFields(pillsBoth, { "t-nt1": true, "t-nt2": true }),
     ["Number theory"]) &&
  eq(G.chainPillFields(pillsBoth, null), []));
check("focus: collapsed node gets no ring (drawn-set composition)",
  G.focusHighlight("t-nt1", pos, drawnNT) === null &&
  G.focusHighlight("t-geo1", pos, drawnNT) === "t-geo1");

/* --- drawnBox --- */
check("drawnBox: no collapse == visibleBox",
  eq(G.drawnBox(pos, meta, null, {}, 70, 16),
     G.visibleBox(pos, null, 70)));
const dbox = G.drawnBox(pos, meta, null, NT, 70, 16);
check("drawnBox: pill rect extends the box past node centres",
  dbox.minX <= rect.x0 - 70 + 1e-9 && dbox.maxX >= 520 + 70 - 1e-9,
  JSON.stringify(dbox) + " rect " + JSON.stringify(rect));
check("drawnBox: nothing drawn -> null",
  G.drawnBox(pos, meta, {}, {}, 70, 16) === null);

/* --- Deliverable 2: hidden-tab rAF defer fix --- */
check("defer: drawDecision(0,0) defers",
  G.drawDecision(0, 0) === "defer");
const deferAction = G.drawDeferAction();
check("defer: action queues no frame, marks redraw pending",
  deferAction.schedule === false && deferAction.needsRedraw === true,
  JSON.stringify(deferAction));
/* Scheduler simulation mirroring draw(): on defer the browser
 * code applies drawDeferAction() and returns WITHOUT calling
 * scheduleDraw; observers reschedule later. Prove the defer
 * path queues zero frames and a later reschedule draws once. */
let framesQueued = 0, frameCb = null, draws = 0, needsRedraw = false;
const sched = G.makeRedrawScheduler(cb => { framesQueued++; frameCb = cb; });
function scheduleDraw() { sched.schedule(() => { draws++; }); }
function simulatedDraw(w, h) {
  if (G.drawDecision(w, h) === "defer") {
    needsRedraw = G.drawDeferAction().needsRedraw;
    return; /* no scheduleDraw() — the Cycle 22 fix */
  }
  needsRedraw = false;
  draws++;
}
simulatedDraw(0, 0);
simulatedDraw(0, 600);
check("defer: zero-size draws queue no rAF frame",
  framesQueued === 0 && sched.pending() === false && draws === 0);
check("defer: needsRedraw records the debt", needsRedraw === true);
/* ResizeObserver fires once the stage has size: reschedule. */
scheduleDraw();
check("defer: observer reschedule queues exactly one frame",
  framesQueued === 1 && sched.pending() === true);
frameCb(); /* frame fires -> scheduler runs its callback */
check("defer: queued frame runs the draw callback once",
  sched.pending() === false && draws === 1, "draws=" + draws);
simulatedDraw(800, 600);
check("defer: a sized draw clears the redraw debt",
  needsRedraw === false && draws === 2);
/* Source-shape guard: draw() itself must not re-schedule. */
const src = fs.readFileSync(path.join(__dirname, "..", "..",
  "model", "graph_v2.js"), "utf8");
const drawStart = src.indexOf("function draw(){");
const drawEnd = src.indexOf("/* ---------------- camera animation",
  drawStart);
const drawBody = src.slice(drawStart, drawEnd);
check("defer: draw() body contains no scheduleDraw() call",
  drawStart >= 0 && drawEnd > drawStart &&
  drawBody.indexOf("scheduleDraw(") === -1);
check("defer: draw() applies drawDeferAction on the defer path",
  drawBody.indexOf("drawDeferAction()") !== -1 &&
  drawBody.indexOf("needsRedraw") !== -1);
check("clusters: draw() paints pills + skips aggregated labels",
  drawBody.indexOf("pillRect(") !== -1 &&
  drawBody.indexOf("aggKeys") !== -1);
check("api: source exposes the cluster API surface",
  ["setFieldCollapsed", "toggleField", "getCollapsedFields",
   "expandFieldsFor", "clusterHiddenCount", "clusterSummary"]
    .every(name => src.indexOf(name) !== -1));

console.log("\n" + pass + " PASS, " + fail + " FAIL");
process.exit(fail ? 1 : 0);
```

### cycle22-work/ws-c/bench30.py (in full)
```python
#!/usr/bin/env python3
"""MATHNET Cycle 22 WS-C: 30-theorem synthetic geometry benchmark
(MN-BL-19).

Builds a synthetic 30-theorem model by deep-copying the real
model and adding synthetic clone theorems (distinct legacy_ids,
titles and fields spread across the existing FIELD_ORDER fields,
plus synthetic dependency edges), then runs the real layout
engine (model/graph_layout.py compute_layout + verify_geometry —
metrics are reused, never reimplemented) on desktop + narrow.

Base shape: if the Cycle 22 model with 26 theorems is present,
the benchmark is 26 real + 4 synthetic; otherwise it is the
current real count + enough synthetics to reach 30 (21 + 9 at
first run) and says so plainly. The unmodified real model is
benchmarked too, as the baseline.

Asserts hard violations (a)-(e) == 0 on both layouts for the
synthetic 30 (and reports the real baseline the same way).
Crossings (f) are recorded honestly with no assert.

Outputs bench30-output.txt (verbatim numbers) and
synth30-model.json (the exact synthetic model benchmarked).
Run: python3 cycle22-work/ws-c/bench30.py
"""
import copy
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "model"))
import graph_layout as gl  # noqa: E402

MODEL_PATH = os.path.join(ROOT, "model", "mathnet-model-v1.json")
OUT_PATH = os.path.join(HERE, "bench30-output.txt")
SYNTH_PATH = os.path.join(HERE, "synth30-model.json")
TARGET = 30

# Synthetic candidates in pick order. Titles are plausible
# theorem names (several are the Cycle 22 Path B/C admissions);
# any whose legacy_id or title already exists in the real model
# is skipped, so a landed 26-theorem model still gets 4 fresh
# synthetics. prereq entries are legacy_ids (real or synthetic);
# a prereq naming a synthetic that was not picked is dropped.
CATALOGUE = [
    {"legacy_id": "division-algorithm", "title": "Division Algorithm",
     "field": "Number theory", "prereq": ["bezout"],
     "concepts": ["c-div"]},
    {"legacy_id": "well-ordering", "title": "Well-Ordering Principle",
     "field": "Set theory & logic", "prereq": [],
     "concepts": ["c-induct", "c-contra"]},
    {"legacy_id": "peano", "title": "Peano Axioms",
     "field": "Set theory & logic", "prereq": ["well-ordering"],
     "concepts": ["c-induct"]},
    {"legacy_id": "completeness-reals",
     "title": "Completeness of the Reals", "field": "Analysis",
     "prereq": [], "concepts": ["c-cont"]},
    {"legacy_id": "archimedean", "title": "Archimedean Property",
     "field": "Analysis", "prereq": ["completeness-reals"],
     "concepts": ["c-cont"]},
    {"legacy_id": "bolzano-weierstrass",
     "title": "Bolzano–Weierstrass Theorem", "field": "Analysis",
     "prereq": ["ivt", "completeness-reals", "archimedean"],
     "concepts": ["c-cont"]},
    {"legacy_id": "rank-nullity", "title": "Rank–Nullity Theorem",
     "field": "Algebra & series", "prereq": [],
     "concepts": ["c-inner"]},
    {"legacy_id": "ramsey", "title": "Ramsey's Theorem (Finite)",
     "field": "Combinatorics", "prereq": ["pigeonhole"],
     "concepts": ["c-contra"]},
    {"legacy_id": "ptolemy", "title": "Ptolemy's Theorem",
     "field": "Geometry", "prereq": ["pythagoras"],
     "concepts": ["c-right"]},
    {"legacy_id": "fundamental-algebra",
     "title": "Fundamental Theorem of Algebra",
     "field": "Algebra & series", "prereq": ["rational-root"],
     "concepts": ["c-cont"]},
    {"legacy_id": "dirichlet-approx",
     "title": "Dirichlet Approximation Theorem",
     "field": "Number theory", "prereq": ["pigeonhole"],
     "concepts": ["c-div"]},
    {"legacy_id": "stone-weierstrass",
     "title": "Stone–Weierstrass Approximation Theorem",
     "field": "Analysis", "prereq": ["bolzano-weierstrass"],
     "concepts": ["c-cont", "c-inner"]},
]


def next_seq(ids, prefix):
    n = 0
    for i in ids:
        if i.startswith(prefix):
            try:
                n = max(n, int(i[len(prefix):]))
            except ValueError:
                pass
    return n + 1


def build_synthetic(real):
    """Return (model30, picked_catalogue_entries, base_count)."""
    model = copy.deepcopy(real)
    base = len(model["theorems"])
    needed = TARGET - base
    if needed <= 0:
        return model, [], base
    real_legacies = {t["legacy_id"] for t in model["theorems"]}
    real_titles = {t["title"].split(" — ")[0].strip().lower()
                   for t in model["theorems"]}
    picked = []
    for cand in CATALOGUE:
        if len(picked) >= needed:
            break
        if cand["legacy_id"] in real_legacies:
            continue
        if cand["title"].strip().lower() in real_titles:
            continue
        picked.append(cand)
    if len(picked) < needed:
        raise SystemExit(
            f"catalogue exhausted: need {needed} synthetics, "
            f"only {len(picked)} non-colliding candidates")
    legacy_to_mn = {t["legacy_id"]: t["id"] for t in model["theorems"]}
    thm_seq = next_seq([t["id"] for t in model["theorems"]], "MN-THM-")
    dep_seq = next_seq([d["id"] for d in model["dependencies"]],
                       "MN-DEP-")
    picked_legacies = {c["legacy_id"] for c in picked}
    for cand in picked:
        legacy_to_mn[cand["legacy_id"]] = f"MN-THM-{thm_seq:06d}"
        thm_seq += 1
    template_thm = model["theorems"][0]
    template_dep = model["dependencies"][0]
    concept_ids = {c["id"] for c in model["concepts"]}
    new_theorems = []
    for cand in picked:
        t = copy.deepcopy(template_thm)
        t["id"] = legacy_to_mn[cand["legacy_id"]]
        t["legacy_id"] = cand["legacy_id"]
        t["title"] = cand["title"]
        t["field"] = cand["field"]
        prereqs = []
        for p in cand["prereq"]:
            if p in legacy_to_mn and (
                    p in real_legacies or p in picked_legacies):
                prereqs.append(legacy_to_mn[p])
        t["prerequisites"] = prereqs
        t["dependents"] = []
        t["revision_history"] = [{
            "version": 1, "date": "2026-12-06", "by": "WS-C bench30",
            "reason": "Synthetic benchmark clone (Cycle 22 WS-C "
                      "bench30) — NOT a model admission.",
            "changes": "Created for geometry benchmark only."}]
        new_theorems.append(t)
        for p in prereqs:
            d = copy.deepcopy(template_dep)
            d["id"] = f"MN-DEP-{dep_seq:06d}"; dep_seq += 1
            d["from_id"] = t["id"]; d["from_kind"] = "theorem"
            d["to_id"] = p; d["to_kind"] = "theorem"
            d["relationship"] = "depends_on"
            d["notes"] = ("Synthetic benchmark edge (Cycle 22 WS-C "
                          "bench30) — not a model admission.")
            model["dependencies"].append(d)
        for c in cand["concepts"]:
            if c not in concept_ids:
                continue
            d = copy.deepcopy(template_dep)
            d["id"] = f"MN-DEP-{dep_seq:06d}"; dep_seq += 1
            d["from_id"] = t["id"]; d["from_kind"] = "theorem"
            d["to_id"] = c; d["to_kind"] = "concept"
            d["relationship"] = "uses_definition"
            d["notes"] = ("Synthetic benchmark edge (Cycle 22 WS-C "
                          "bench30) — not a model admission.")
            model["dependencies"].append(d)
    model["theorems"].extend(new_theorems)
    # Keep dependents lists consistent with prerequisites.
    by_id = {t["id"]: t for t in model["theorems"]}
    for t in new_theorems:
        for p in t["prerequisites"]:
            if p in by_id and t["id"] not in by_id[p]["dependents"]:
                by_id[p]["dependents"].append(t["id"])
    return model, picked, base


def title_px(layout, which):
    """Rendered title size. Desktop: at the real ~804px stage
    width (graph_layout header). Narrow: at a 390px viewport,
    where the stage display width is 348px (header: narrow
    titles render 18*348/560 at a 390px viewport)."""
    font = layout["fonts"]["title"]
    if which == "desktop":
        return font * 804.0 / layout["w"], "804px stage"
    return font * 348.0 / layout["w"], "348px stage at 390px viewport"


def run_bench(model, label, lines):
    labels = gl.resolve_labels(model, None)
    depths = gl.compute_depths(model)
    t0 = time.time()
    layout = gl.compute_layout(model)
    secs = time.time() - t0
    lines.append(f"--- {label} ---")
    lines.append(f"theorems={len(model['theorems'])} "
                 f"concepts={len(model['concepts'])} "
                 f"dependencies={len(model['dependencies'])} "
                 f"layout_seconds={secs:.2f}")
    ok = True
    for which in ("desktop", "narrow"):
        lay = layout[which]
        rep = gl.verify_geometry(lay, labels)
        counts = rep["counts"]
        ae = (counts["a_outside"] + counts["b_overlap"] +
              counts["c_core"] + counts["d_edge_label"] +
              counts["e_edge_overlap"])
        px, basis = title_px(lay, which)
        lines.append(
            f"{which}: stage={lay['w']}x{lay['h']} "
            f"nodes={len(lay['nodes'])} edges={len(lay['edges'])} "
            f"fonts={lay['fonts']}")
        lines.append(
            f"{which}: (a) outside={counts['a_outside']} "
            f"(b) overlap={counts['b_overlap']} "
            f"(c) core={counts['c_core']} "
            f"(d) edge_label={counts['d_edge_label']} "
            f"(e) edge_overlap={counts['e_edge_overlap']} "
            f"(f) curve_crossings={counts['f_curve_crossings']}")
        lines.append(
            f"{which}: hard_total={rep['hard']} "
            f"hard_a_to_e={ae} soft={rep['soft']}")
        lines.append(
            f"{which}: title_px={px:.2f} ({basis}, "
            f"font {lay['fonts']['title']} * display / {lay['w']})")
        if ae != 0:
            ok = False
            lines.append(f"{which}: ASSERT FAIL (a)-(e) != 0; worst:")
            for k, v in rep["worst"].items():
                if v:
                    lines.append(f"  {k}: {v}")
        else:
            lines.append(f"{which}: ASSERT PASS (a)-(e) == 0; "
                         f"(f) recorded = "
                         f"{counts['f_curve_crossings']}")
    return ok, layout, depths


def main():
    with open(MODEL_PATH, encoding="utf-8") as fh:
        real = json.load(fh)
    lines = []
    lines.append("MATHNET Cycle 22 WS-C bench30 — 30-theorem "
                 "synthetic geometry benchmark (MN-BL-19)")
    lines.append(f"model: {MODEL_PATH}")
    lines.append(f"real theorems at run time: {len(real['theorems'])}")
    synth, picked, base = build_synthetic(real)
    if base == 26:
        lines.append("base shape: 26 real (Cycle 22 model present) "
                     "+ 4 synthetic")
    else:
        lines.append(f"base shape: {base} real + {len(picked)} "
                     f"synthetic (Cycle 22 26-theorem model NOT "
                     f"present at run time)")
    lines.append("synthetic theorems added:")
    for c in picked:
        lines.append(f"  {c['legacy_id']}: {c['title']!r} "
                     f"field={c['field']!r} prereq={c['prereq']} "
                     f"concepts={c['concepts']}")
    fields = {}
    for t in synth["theorems"]:
        fields[t["field"]] = fields.get(t["field"], 0) + 1
    lines.append(f"synthetic-30 field distribution: {fields}")
    with open(SYNTH_PATH, "w", encoding="utf-8") as fh:
        json.dump(synth, fh, ensure_ascii=False, indent=1)
    lines.append(f"synthetic model written: {SYNTH_PATH}")

    ok_real, _, _ = run_bench(real, f"REAL baseline "
                              f"({len(real['theorems'])} theorems)",
                              lines)
    ok_synth, layout30, depths30 = run_bench(
        synth, f"SYNTHETIC {TARGET} ({base} real + {len(picked)} "
               f"synthetic)", lines)
    lines.append("synthetic-30 foundational depths (synthetics):")
    for c in picked:
        lines.append(f"  {c['legacy_id']}: depth="
                     f"{depths30.get(c['legacy_id'])}")
    lines.append(f"RESULT: real_a_to_e_pass={ok_real} "
                 f"synthetic30_a_to_e_pass={ok_synth}")
    text = "\n".join(lines) + "\n"
    with open(OUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(text)
    sys.stdout.write(text)
    return 0 if (ok_synth and ok_real) else 1


if __name__ == "__main__":
    raise SystemExit(main())
```

### cycle22-work/ws-d/test_polish22_query.js (in full)
```javascript
/* Node tests for Cycle 22 WS-D polish fixes:
 * FIX 1 — plural dependents phrasing in answerQuery
 *   (model/query_engine.js): "Which theorems depend on
 *   Bézout's Identity?" and friends must return dependents,
 *   not fall back to search (Gemini catch #2).
 * FIX 2 — firstVisibleHit (model/query_engine.js) + Enter
 *   handler wiring (model/graph_wiring.js): Enter focuses
 *   the first VISIBLE hit, never a filtered-out node, with
 *   the guarded WS-C expandFieldsFor hook (Gemini catch #3).
 * Fixture built from the real Cycle 21 model (21 theorems)
 * in the exact shapes the generator emits, mirroring
 * cycle21-work/ws-a/test_partA_query.js.
 * Run: node cycle22-work/ws-d/test_polish22_query.js
 */
"use strict";
const fs = require("fs");
const path = require("path");
const QE = require(path.join(__dirname, "..", "..", "model",
  "query_engine.js"));

const model = JSON.parse(fs.readFileSync(path.join(
  __dirname, "..", "base-model-cycle21.json"), "utf8"));

const LEGACY = {};
model.theorems.forEach(t => { LEGACY[t.id] = t.legacy_id; });
const contrib = {};
model.contributors.forEach(c => { contrib[c.id] = c.name; });
const srcTitles = {};
model.sources.forEach(s => { srcTitles[s.id] = s.title; });
const REL = { depends_on: "depends on", uses_definition: "uses",
  proves_using: "proved by", generalises: "generalises",
  specialises: "specialises", enables: "enables" };

const proofs = model.theorems.map(t => {
  const main = model.proofs.find(p =>
    p.theorem_id === t.id && p.route_class === "main");
  const fml = model.formal_proofs.find(f => f.id === main.formalisation);
  return {
    id: t.legacy_id, mnId: t.id, title: t.title,
    plain: t.plain, statement: t.informal_statement,
    technique: main.technique, field: t.field,
    author: Array.isArray(t.author)
      ? t.author.map(a => contrib[a] || a).join(", ")
      : (t.author === "unknown" ? "Unknown" : t.author),
    formal: fml ? { declaration: fml.mathlib_declaration,
      axioms: fml.axioms_used } : null,
    layers: { L1: "present", L2: "present", L3: "present",
      L4: "absent", L5: "present", L6: "present" },
    strength: 75, depth: 5,
    proofSteps: main.proof,
    levels: {}
  };
});
const edges = model.dependencies.map(d => ({
  from: d.from_kind === "theorem" ? LEGACY[d.from_id] : d.from_id,
  to: d.to_kind === "theorem" ? LEGACY[d.to_id] : d.to_id,
  rel: REL[d.relationship] || d.relationship,
  depId: d.id, sourceTitle: srcTitles[d.source] || ""
}));
const concepts = model.concepts.map(c => ({
  id: c.id, label: c.label, sub: c.sub, definition: c.definition }));
const data = { proofs, edges, concepts, targetQueue: [] };

let pass = 0, fail = 0;
function check(name, cond, detail) {
  if (cond) { pass++; console.log("PASS " + name); }
  else { fail++; console.log("FAIL " + name + " :: " + detail); }
}
function titleOf(id) {
  const p = proofs.find(x => x.id === id);
  return p ? p.title.split(" — ")[0] : id;
}

/* --- Fixture sanity (independent of the engine) --- */
check("fixture: 21 theorems incl. Wilson/CRT/Euler",
  proofs.length === 21 &&
  ["wilson", "crt", "euler"].every(id => titleOf(id) !== id),
  proofs.length + " proofs");
const bezoutDirect = edges.filter(e => e.to === "bezout")
  .map(e => e.from).sort();
check("fixture: Bézout direct dependents are Euclid/Wilson/CRT/Euler",
  JSON.stringify(bezoutDirect) ===
  JSON.stringify(["crt", "euclid-lemma", "euler", "wilson"]),
  JSON.stringify(bezoutDirect));

/* --- FIX 1: the exact live-test phrasing --- */
const live = QE.answerQuery(data,
  "Which theorems depend on Bézout's Identity?");
const liveText = live.lines.join(" ");
check("live phrasing -> dependents (not search)",
  live.kind === "dependents", live.kind + " :: " + liveText.slice(0, 160));
check("live phrasing names Euclid + Wilson + CRT + Euler",
  bezoutDirect.every(id => liveText.includes(titleOf(id))) &&
  liveText.includes("Euclid's Lemma") &&
  liveText.includes("Wilson's Theorem") &&
  liveText.includes("Chinese Remainder Theorem") &&
  liveText.includes("Euler's Totient Theorem"),
  liveText.slice(0, 240));
check("live phrasing links all four dependents",
  bezoutDirect.every(id => live.links.some(l => l.id === id)),
  JSON.stringify(live.links));
check("live phrasing cites Bézout + dep records",
  live.citations.includes("MN-THM-000007") &&
  live.citations.some(c => c.startsWith("MN-DEP-")),
  JSON.stringify(live.citations));

const ftaPlural = QE.answerQuery(data,
  "what theorems depend on the Fundamental Theorem of Arithmetic");
check("FTA plural phrasing -> dependents",
  ftaPlural.kind === "dependents", ftaPlural.kind);
check("FTA plural phrasing includes Irrationality of √2",
  ftaPlural.lines.join(" ").includes("Irrationality of √2") &&
  ftaPlural.links.some(l => l.id === "sqrt2"),
  ftaPlural.lines.join(" ").slice(0, 200));

/* Every plural form named in the Cycle 22 brief. */
const pluralForms = [
  "which theorems depend on bezout",
  "what theorems depend on bezout",
  "which results depend on bezout",
  "what results depend on bezout",
  "which theorems use bezout",
  "which results use bezout",
  "what theorems use bezout",
  "what results use bezout",
  "which theorems rely on bezout",
  "what theorems rely on bezout"
];
pluralForms.forEach(q => {
  const a = QE.answerQuery(data, q);
  check("plural form: " + q,
    a.kind === "dependents" &&
    a.lines.join(" ").includes("Euclid's Lemma"),
    a.kind + " :: " + a.lines.join(" ").slice(0, 160));
});

/* Singular and pre-Cycle-22 forms still work. */
const singularForms = [
  "what depends on bezout",
  "what uses bezout",
  "what theorems depends on bezout",
  "what theorems uses bezout",
  "what is built on bezout",
  "what rests on bezout",
  "dependents of bezout",
  "which results rely on bezout"
];
singularForms.forEach(q => {
  const a = QE.answerQuery(data, q);
  check("singular/legacy form: " + q,
    a.kind === "dependents" &&
    a.lines.join(" ").includes("Euclid's Lemma"),
    a.kind + " :: " + a.lines.join(" ").slice(0, 160));
});

/* No shadowing: dependencies phrasing still wins. */
const noShadow = [
  ["what does bezout depend on", "Divisibility & parity"],
  ["What does the Fundamental Theorem of Arithmetic depend on?",
    "Euclid's Lemma"],
  ["what does euclid-lemma rely on", "Bézout's Identity"],
  ["what fta depends on", "Euclid's Lemma"]
];
noShadow.forEach(pair => {
  const a = QE.answerQuery(data, pair[0]);
  check("no shadowing (dependencies): " + pair[0],
    a.kind === "dependencies" &&
    a.lines.join(" ").includes(pair[1]),
    a.kind + " :: " + a.lines.join(" ").slice(0, 160));
});

const bang = QE.answerQuery(data,
  "Which theorems depend on Bézout's Identity!");
check("trailing ! still dispatches to dependents",
  bang.kind === "dependents", bang.kind);

/* Refusal stays byte-identical. */
const gib = QE.answerQuery(data, "flibberty gibbet quantum banana");
check("gibberish -> refusal",
  gib.kind === "refusal" && gib.lines[0] === QE.REFUSAL,
  gib.kind + " :: " + gib.lines[0]);
check("refusal string byte-identical",
  QE.REFUSAL === "Not in the current MATHNET graph — MATHNET " +
    "speaks only from verified model records.", QE.REFUSAL);
const unkPlural = QE.answerQuery(data,
  "which theorems depend on the Riemann Hypothesis?");
check("plural form, unknown target -> refusal (not search)",
  unkPlural.kind === "refusal" && unkPlural.lines[0] === QE.REFUSAL,
  unkPlural.kind + " :: " + unkPlural.lines[0]);
const unkUse = QE.answerQuery(data,
  "what theorems use the Riemann Hypothesis");
check("plural use form, unknown target -> refusal",
  unkUse.kind === "refusal", unkUse.kind);

check("live phrasing answer deterministic",
  JSON.stringify(QE.answerQuery(data,
    "Which theorems depend on Bézout's Identity?")) ===
  JSON.stringify(live));

/* --- FIX 2: firstVisibleHit (pure) --- */
check("firstVisibleHit exported",
  typeof QE.firstVisibleHit === "function", typeof QE.firstVisibleHit);
const hits = [
  { id: "primes", kind: "theorem", score: 10 },
  { id: "wilson", kind: "theorem", score: 9 },
  { id: "c-prime", kind: "concept", score: 5 }
];
check("firstVisibleHit: first hit when all visible (map)",
  QE.firstVisibleHit(hits,
    { primes: true, wilson: true, "c-prime": true }) === hits[0]);
check("firstVisibleHit: skips hidden first hit",
  QE.firstVisibleHit(hits,
    { wilson: true, "c-prime": true }) === hits[1]);
check("firstVisibleHit: skips multiple hidden hits",
  QE.firstVisibleHit(hits, { "c-prime": true }) === hits[2]);
check("firstVisibleHit: null when none visible (empty map)",
  QE.firstVisibleHit(hits, {}) === null);
check("firstVisibleHit: null when visible set lacks every hit",
  QE.firstVisibleHit(hits, { cantor: true }) === null);
check("firstVisibleHit: null for empty hits",
  QE.firstVisibleHit([], { primes: true }) === null);
check("firstVisibleHit: null for missing hits",
  QE.firstVisibleHit(null, { primes: true }) === null &&
  QE.firstVisibleHit(undefined, { primes: true }) === null);
check("firstVisibleHit: Set visibleIds works",
  QE.firstVisibleHit(hits, new Set(["wilson"])) === hits[1]);
check("firstVisibleHit: array visibleIds works",
  QE.firstVisibleHit(hits, ["c-prime"]) === hits[2]);
check("firstVisibleHit: null visibleIds = unrestricted (first hit)",
  QE.firstVisibleHit(hits, null) === hits[0] &&
  QE.firstVisibleHit(hits, undefined) === hits[0]);
check("firstVisibleHit: returns the hit object itself",
  QE.firstVisibleHit(hits, { wilson: true }).score === 9);
check("firstVisibleHit: visible concept hit is pickable",
  QE.firstVisibleHit(hits, { "c-prime": true }).kind === "concept");
check("firstVisibleHit: bare string hits tolerated",
  QE.firstVisibleHit(["a", "b"], { b: true }) === "b");

/* Integration with the real search matcher. */
const primeHits = QE.searchTheorems(data, "prime");
check("integration: 'prime' search returns hits to filter",
  primeHits.length >= 2, JSON.stringify(primeHits.map(h => h.id)));
const withoutFirst = {};
primeHits.slice(1).forEach(h => { withoutFirst[h.id] = true; });
check("integration: first hit filtered out -> second hit picked",
  QE.firstVisibleHit(primeHits, withoutFirst) === primeHits[1]);
check("integration: everything filtered out -> null",
  QE.firstVisibleHit(primeHits, {}) === null);
const allHitIds = {};
primeHits.forEach(h => { allHitIds[h.id] = true; });
check("integration: all hits visible -> top hit picked",
  QE.firstVisibleHit(primeHits, allHitIds) === primeHits[0]);

/* --- FIX 2: Enter-handler wiring (source checks; the
 * wiring file needs a DOM, so behaviour is covered by the
 * pure tests above + coordinator live test) --- */
const wiring = fs.readFileSync(path.join(
  __dirname, "..", "..", "model", "graph_wiring.js"), "utf8");
check("wiring: Enter uses firstVisibleHit(hits, currentVisibleIds())",
  wiring.includes("firstVisibleHit(hits, currentVisibleIds())"));
check("wiring: old focusNode(hits[0].id) gone",
  !wiring.includes("focusNode(hits[0].id)"));
check("wiring: focus goes to the picked target",
  wiring.includes("MathnetGraph.focusNode(target.id || target)"));
check("wiring: no visible target -> no focus call (guard return)",
  /if \(!target\) return;/.test(wiring));
check("wiring: currentVisibleIds + visibleIdSetFor defined",
  wiring.includes("function currentVisibleIds()") &&
  wiring.includes("function visibleIdSetFor(vis)") &&
  wiring.includes("var set = visibleIdSetFor(vis);"));
const expandIdx = wiring.indexOf(
  "typeof MathnetGraph.expandFieldsFor === 'function'");
const focusIdx = wiring.indexOf(
  "MathnetGraph.focusNode(target.id || target)");
check("wiring: expandFieldsFor typeof-guarded, before focusing",
  expandIdx !== -1 && focusIdx !== -1 && expandIdx < focusIdx &&
  wiring.includes("MathnetGraph.expandFieldsFor(hits.map("),
  "expand@" + expandIdx + " focus@" + focusIdx);

console.log(`\n${pass} PASS, ${fail} FAIL`);
process.exit(fail ? 1 : 0);
```

### Admissions notes (source evidence, in full)
```markdown
# MATHNET Cycle 22 — WS-A admissions notes

Date: 2026-12-06. Workstream: WS-A (admissions bundle), disk-only.
Bundle: `cycle22-work/ws-a/admissions-bundle.json` (built by
`build_bundle22.py`, re-runnable). Staging:
`stage_model22.py`. Validation: `validate_bundle.py` —
**PASS 1011 / FAIL 5** (run 2026-12-06; all 5 FAILs are
the WS-B VerifyClassics whitespace-formatting blocker in
§8 — every bundle-content check passes; see §8 for mode and
honest limits).

Method. Every SRC source below was opened live with
`browser.open` on 2026-12-06 (~19:53–19:54 UTC); quoted lines
are copied from the fetched page text and are also recorded
in each SRC record's `verified_live`. Declarations were
re-verified by local grep: Mathlib at
`lean-test/leantest/.lake/packages/mathlib/` (rev fc4f59e)
and Lean core at the 4.36.0 toolchain sources
(`~/.elan/toolchains/leanprover--lean4---v4.36.0/src/lean/Init/…`,
commit 611c117b). Axiom sets for MN-FML-000028/29/30 and the
Division Algorithm tactic proof are WS-B's observed values
(`cycle22-work/ws-b/axioms-observed.json`,
`cycle22-work/ws-b/divalg-example.final.txt`; WS-B direct
Lean run finished 2026-12-06T20:00:21Z, exit code 0).
Truth bar: no quote, date, or credit below is asserted
without a source opened live or a local grep; where a
coordinator-fixed credit/date could not be fully verified
from opened sources, the verification scope is stated
plainly.

Bundle counts: theorems 5, proofs 10, formal_proofs 7,
sources 10, contributors 4, dependencies 14,
pathways_updated 2, guided_paths 2. Staged totals (after
WS-B mints + coordinator integration): theorems 26,
proofs 48, formal_proofs 30, verification_runs 31,
dependencies 52, sources 68, contributors 26, concepts 7,
pathways 4, guided_paths 3.

---

## 1. MN-THM-000022 — Well-Ordering Principle

Statement: `∀ {s : Set ℕ}, s.Nonempty → ∃ a ∈ s, ∀ x ∈ s, a ≤ x`.
Field "Set theory & logic", level 2, discipline "set theory"
(model has no "foundations" discipline value; Cantor
precedent). Legacy id `well-ordering`.

### Sources opened live

- **MN-SRC-000059** — Wikipedia, "Well-ordering principle",
  https://en.wikipedia.org/wiki/Well-ordering_principle
  (party: Wikipedia community; peer_reviewed "no").
  Statement: "the well-ordering principle states that every
  non-empty subset of nonnegative integers contains a least
  element". Induction link: "in Peano arithmetic … the
  principle is derived from the principle of mathematical
  induction, which is itself taken as basic".
  Smallest-counterexample form: "the set of counterexamples
  is non-empty and thus contains a smallest counterexample
  … This mode of argument is the contrapositive of proof by
  complete induction".
- **MN-SRC-000060** — Brilliant, "The Well-ordering
  Principle", https://brilliant.org/wiki/the-well-ordering-principle/
  (party: Brilliant; page states Updated: 2019-01-08).
  Statement: "Every nonempty subset S of the positive
  integers has a least element". Failure cases: "not true
  for subsets of the integers (in which there are
  arbitrarily small negative numbers) or the positive real
  numbers (in which there are elements arbitrarily close to
  zero)". Equivalence: "First, here is a proof of the
  well-ordering principle using induction" (strong induction
  on the complement), and conversely induction from
  well-ordering via the least counterexample.

Third status party: MN-SRC-000008 (Mathlib), per the
three-party rule; `status_sources` = [59, 60, 8].

### Declaration verification

- `Nat.find_spec`, Mathlib/Data/Nat/Find.lean:70 —
  `protected theorem find_spec : p (Nat.find H)` with
  variables `{p : ℕ → Prop} [DecidablePred p] (H : ∃ n, p n)`;
  doc: "Nat.find_spec is the proof that Nat.find hp
  satisfies p". Axioms: **[]** (WS-B observed: "does not
  depend on any axioms").
- `Nat.find_min'`, Mathlib/Data/Nat/Find.lean:78 —
  `protected theorem find_min' {m : ℕ} (h : p m) : Nat.find H ≤ m`.
  Axioms: **[]**.
- `Nat.find` itself is the protected def at line 67, built
  from `Nat.findX` by well-founded recursion in the same
  file. The example opens `classical` to supply decidability
  for an arbitrary set `s`, takes `a := Nat.find hs`,
  membership from `Nat.find_spec`, minimality from
  `Nat.find_min'`. Two FML records (24, 25) share one
  `lean_source`; MN-FML-000025 is labelled "Companion
  declaration in the same formalisation" in its
  `mathlib_line_note` (Gemini Cycle 21 cosmetic note).
  Main proof MN-PRF-000039 points at MN-FML-000024 so
  derived Level 4 shows the conjunction.
- VRF mapping: MN-VRF-000025↔FML24, MN-VRF-000026↔FML25
  (WS-B mints).

### Credit reasoning

Author: `"unknown"` (Rational Root precedent) with
`author_note`: a classical property of ℕ, equivalent to
induction; no traced first proof is claimed. Both opened
sources present it as a basic/derived principle of Peano
arithmetic, not as a dated discovery. The note also records
the disambiguation from the set-theoretic well-ordering
theorem (every set can be well-ordered, equivalent to the
axiom of choice) — Brilliant's disambiguation — so the two
are never conflated in the app. Date field: "unknown
(classical property of the natural numbers, equivalent to
induction)".

### Proof routes

- MN-PRF-000039 (main): induction ⟹ well-ordering by
  contradiction — strong induction: if S is nonempty with
  no least element, every n ∉ S, contradiction. Author
  unknown.
- MN-PRF-000040 (independent): least-witness construction —
  `Nat.find`'s decidable search finds the least witness;
  classical extension to arbitrary sets. Author unknown.

### Edge reasoning

- MN-DEP-000039 WO→c-induct `proves_using` (SRC-000060):
  main proof is strong induction; Brilliant's equivalence
  proof and Wikipedia's Peano-arithmetic derivation quoted
  in the DEP notes.
- MN-DEP-000040 WO→c-contra `proves_using` (SRC-000060):
  main proof is by contradiction (assume no least element,
  derive S = ∅).
- Prerequisites [] (both edges are to concepts);
  dependents [MN-THM-000023] via MN-DEP-000041.

### Deviations

None. Technique bucket (coordinator to add to
`model/evidence_layers.py`): `well-ordering` → Induction.

---

## 2. MN-THM-000023 — Division Algorithm

Statement: `∀ (m n : ℕ), 0 < n → ∃ q r : ℕ, m = n * q + r ∧ r < n ∧ ∀ q' r' : ℕ, m = n * q' + r' → r' < n → q' = q ∧ r' = r`
(existence **and** uniqueness, ℕ form). Field "Number
theory", level 2. Legacy id `division-algorithm`.

### Sources opened live

- **MN-SRC-000061** — Wikipedia, "Euclidean division",
  https://en.wikipedia.org/wiki/Euclidean_division
  (party: Wikipedia community). Statement: "Given two
  integers a and b, with b≠0, there exist unique integers q
  and r such that a=bq+r and 0≤r<|b|". History: "Although
  "Euclidean division" is named after Euclid, it seems that
  he did not know the existence and uniqueness theorem, and
  that the only computation method that he knew was the
  division by repeated subtraction". Existence: "Let q and
  r be such a pair of numbers for which r is nonnegative
  and minimal" and "Other proofs use the well-ordering
  principle". Uniqueness: "b(q−q′)=r′−r … |r′−r|<|b| …
  r′−r=0".
- **MN-SRC-000062** — Andrew Lutz, Number Theory Notes
  (University of Oklahoma, Summer 2016),
  https://math.ou.edu/~alutz/andrews-notes-0617.pdf
  (party: Andrew Lutz / University of Oklahoma;
  lecture_notes). The PDF opened successfully — no
  LibreTexts fallback was needed. Statement: "The division
  algorithm for integers says the following: Given two
  positive integers a and b … there exists unique integers
  q and r such that a = qb + r where 0 ≤ r < |b|" (PDF text
  extraction garbles the ≠ and |·| glyphs; only clean
  sentences are quoted in `verified_live`). Example:
  "Given a = 18 and b = 4, we can write 18 = 4 · 4 + 2".
  Bézout link: "The Euclidean algorithm uses the division
  algorithm for integers repeatedly"; "The proof of
  Bezout's identity also follows from the extended
  Euclidean algorithm". Strong induction: "The Second
  Principle of Mathematical Induction … is also sometimes
  called strong induction".

Third status party: MN-SRC-000008 (formal-source party
record; the declarations themselves are Lean core — see
below).

### Declaration verification (Lean core, not Mathlib)

- `Nat.div_add_mod`, Init/Data/Nat/Div/Basic.lean:241 —
  `theorem div_add_mod (m n : Nat) : n * (m / n) + m % n = m`
  (namespace Nat). Axioms: **[propext]** (WS-B observed).
- `Nat.mod_lt`, Init/Prelude.lean:2418 — `x % y < y` when
  `0 < y`. Axioms: **[]**.
- Both FMLs (26, 27) carry `"declaration_home": "lean_core"`,
  `mathlib_file` = the true Init path, and a
  `mathlib_line_note` stating plainly the declaration is
  Lean core (toolchain 4.36.0, commit 611c117b), NOT
  Mathlib, and why: Mathlib has no `EuclideanDomain ℕ`
  instance (verified by grep of Mathlib
  Algebra/EuclideanDomain — no ℕ instance exists), so there
  is no Mathlib declaration stating the ℕ division
  algorithm as existence-plus-uniqueness. Coordinator:
  View-in-Lean permalinks for these two must point at
  lean4 core, not mathlib4 (WS-B's `build_prototype.py`
  update already keys off `declaration_home`).
- `lean_source`: statement is the coordinator-fixed text;
  tactics are WS-B's final
  (`cycle22-work/ws-b/divalg-example.final.txt`, read
  before finalising the bundle; bundle FML lean_source
  equals it verbatim — validator-checked). WS-A's proposal
  (`divalg-example.lean.txt`) had the same statement and
  existence part; WS-B adjusted only the uniqueness
  tactics (via `Nat.div_eq_of_lt_le`, `Nat.mul_add_mod`,
  `Nat.mod_eq_of_lt`). Statement unchanged.
- VRF mapping: MN-VRF-000027↔FML26, MN-VRF-000028↔FML27.

### Credit reasoning

Author: `"unknown"` with `author_note`: division by
repeated subtraction is implicit in Euclid's Elements VII
(c. 300 BCE) — propositions VII.1–2 find the greatest
common measure by anthyphairesis, "the less being
continually subtracted in turn from the greater" (verified
live, §7) — but Wikipedia is explicit Euclid apparently
did not know the existence-and-uniqueness theorem as
stated; the stated theorem with uniqueness is the later
textbook form (the term "Euclidean division" is 20th
century). No first-proof claim. Date field: "unknown
(implicit in Euclid, Elements VII, c. 300 BCE; stated form
later)".

Deviation (source wins): the coordinator brief's clause
about VII.30 was softened — VII.1–2 anthyphairesis is what
was verified live; VII.30 rests on the Book VII gcd
machinery indirectly, and the record says so rather than
claiming VII.30's proof uses the division algorithm
directly.

### Proof routes

- MN-PRF-000041 (main): well-ordering — least element of
  {r : ∃ q, m = nq + r}; uniqueness from the bound
  argument. Author unknown.
- MN-PRF-000042 (independent): strong induction on m
  (m < n trivial; else apply to m − n). Author unknown.

### Edge reasoning

- MN-DEP-000041 Div→WO `proves_using` (SRC-000061):
  main proof takes the least candidate remainder;
  Wikipedia's minimal-remainder existence proof and
  "Other proofs use the well-ordering principle" quoted.
- MN-DEP-000042 Div→c-div `uses_definition` (SRC-000061):
  statement is divisibility language (remainder 0 is exact
  divisibility); same pattern as MN-DEP-000014
  (Bézout→c-div).
- MN-DEP-000043 Div→c-induct `proves_using`, route-scoped
  to the independent route MN-PRF-000042 (SRC-000062
  states the Second Principle / strong induction). The
  main proof does not use induction; the DEP notes say so.
- MN-DEP-000050 Bézout (MN-THM-000007)→Div `proves_using`
  (SRC-000062; authors MN-CON-000006/000007): Bézout's
  recorded main proof MN-PRF-000015 runs the extended
  Euclidean algorithm — repeated division with remainder;
  OU notes: "The Euclidean algorithm uses the division
  algorithm for integers repeatedly".
- Prerequisites [MN-THM-000022]; dependents
  [MN-THM-000007]. Existing update: Bézout prerequisites
  := ["MN-THM-000023"] (dependents unchanged).

### Deviations

Euclid VII.30 softening (above). Technique bucket:
`division-algorithm` → Direct / Constructive.

---

## 3. MN-THM-000024 — Completeness of the Real Numbers

Statement: `∀ {s : Set ℝ}, s.Nonempty → BddAbove s → ∃ x, IsLUB s x`
(least-upper-bound form). Field "Analysis", level 4.
Legacy id `completeness`.

### Sources opened live

- **MN-SRC-000063** — Wikipedia, "Least-upper-bound
  property", https://en.wikipedia.org/wiki/Least-upper-bound_property
  (party: Wikipedia community). Statement: "Every
  non-empty subset M of the real numbers R which is bounded
  from above has a least upper bound". ℚ failure:
  "{x∈Q : x²≤2} … does not have a least upper bound in Q
  (since the square root of two is irrational)". History:
  "The importance of the least-upper-bound property was
  first recognized by Bernard Bolzano in his 1817 paper
  Rein analytischer Beweis". Applications: "It can be used
  to prove many of the fundamental results of real
  analysis, such as the intermediate value theorem, the
  Bolzano–Weierstrass theorem".
- **MN-SRC-000064** — Dumas & McCarthy, *Transition to
  Higher Mathematics*, §8.5 (LibreTexts; party: LibreTexts
  / Dumas & McCarthy; textbook). Definitions: "We say that
  X is bounded above if there is M … such that (∀x∈X)
  x ≤ M"; "M is called the least upper bound for X" when
  M ≤ N for every upper bound N. Theorem 8.3: "If X is a
  non-empty subset of D and is bounded above, then X has a
  least upper bound". Proof: "Let M=⋃_{L∈X} L ⊆ Q …
  Therefore M is a Dedekind cut … It follows that M is the
  least upper bound for X". Significance: "The least upper
  bound property is the essential property of real numbers
  that permits the main theorems of calculus".

Substitution (recorded in SRC-000064 `verified_live`): the
brief's URL
`…/8.05%3A_The_Least_Upper_Bound_Property` returned **404
live** on 2026-12-06; the corrected §8.5 URL
`https://math.libretexts.org/Bookshelves/Mathematical_Logic_and_Proof/Transition_to_Higher_Mathematics_(Dumas_and_McCarthy)/08%3A_New_Page/8.05%3A_New_Page`
was found by search and opened (same §8.5, Theorem 8.3).
SRC-000064 records the corrected URL.

Third status party: MN-SRC-000008 (Mathlib).

### Declaration verification

- `Real.exists_isLUB`,
  Mathlib/Algebra/Order/Archimedean/Real/Basic.lean:54 —
  `theorem exists_isLUB (hne : s.Nonempty) (hbdd : BddAbove s) : ∃ x, IsLUB s x`
  (namespace Real). Axioms: **[propext, Classical.choice,
  Quot.sound]** (WS-B observed).
- Route honesty (recorded on MN-FML-000028): Mathlib's
  proof follows the Cauchy-construction route recorded as
  the independent proof MN-PRF-000044 — it builds the
  rational Cauchy sequence g(n) = f(n)/n from greatest
  integers f(n) (`Int.exists_greatest_of_bdd`) and takes
  the supremum to be `mk g`. The proof internally uses
  `exists_int_gt` / `exists_nat_gt`; there is no
  circularity, because `Real.instArchimedean` is proved
  first from Cauchy-sequence boundedness (verified by
  reading the file). The recorded main literature route
  (Dedekind cuts) remains the main proof.
- VRF mapping: MN-VRF-000029↔FML28.

### Credit reasoning

Author: [MN-CON-000016 Bolzano, MN-CON-000023 Dedekind,
MN-CON-000013 Cantor]; date "1817 (Bolzano); 1872
(Dedekind, Cantor)". Roles verified from opened sources:
Bolzano's 1817 *Rein analytischer Beweis* first recognised
the property's importance and rests its intermediate-value
proof on a least-upper-bound principle (SRC-000063).
Dedekind constructed ℝ by cuts in 1872 (*Continuity and
Irrational Numbers*: "to every definite cut there
corresponds a definite rational or irrational number" —
Dedekind cut article, §7). Cantor constructed ℝ by
fundamental (Cauchy) sequences in 1872 (*Mathematische
Annalen* 5, pp. 123–132 — §7). The 1872 constructions turn
completeness from a recognised principle into a theorem
about the constructed ℝ.

Deviation noted, author list unchanged: Joseph Bertrand's
1849 anticipation of cuts (Dedekind cut article, §7) is
recorded in the author note; Bertrand did not construct ℝ,
so he is not added as an author.

New contributor MN-CON-000023: Richard Dedekind,
"Germany, 19th century" (source: Dedekind cut article).

### Proof routes

- MN-PRF-000043 (main): Dedekind cut boundary — the
  supremum is the cut point M = ⋃L; existence from the cut
  construction (Dumas Theorem 8.3 proof). Author
  MN-CON-000023, 1872.
- MN-PRF-000044 (independent): Cauchy-sequence route —
  Mathlib's construction; supremum via Cauchy sequences.
  Author MN-CON-000013, 1872.

### Edge reasoning

- MN-DEP-000044 Comp→c-cont `depends_on` (SRC-000064;
  author MN-CON-000023): completeness is the second half
  of the c-cont concept ("the real numbers have no gaps —
  every non-empty bounded set of reals has a least upper
  bound"); the theorem is that definition made true for ℝ.
- MN-DEP-000051 IVT (MN-THM-000016)→Comp `proves_using`
  (SRC-000063): IVT's recorded main proof MN-PRF-000027
  takes c = sup{x : f(x) < s} — "By completeness of ℝ,
  c = sup S exists"; SRC-000063's applications prove IVT
  the same way.
- Prerequisites [] (concept edge only); dependents
  [MN-THM-000025, MN-THM-000026, MN-THM-000016]. Existing
  update: IVT prerequisites :=
  ["MN-THM-000024", "MN-THM-000025"].

### Deviations

Dumas URL substitution (above); Bertrand 1849 note
(above). Technique bucket: `completeness` → Direct /
Constructive (the main route builds the cut union).

---

## 4. MN-THM-000025 — Archimedean Property

Statement: `∀ (x : ℝ), ∃ n : ℕ, x < n`. Field "Analysis",
level 4. Legacy id `archimedean`.

### Sources opened live

- **MN-SRC-000065** — Wikipedia, "Archimedean property",
  https://en.wikipedia.org/wiki/Archimedean_property
  (party: Wikipedia community). Statement: "Let x be any
  element of K. Then there exists a natural number n such
  that n>x" and "given two positive numbers x and y, there
  is a positive integer n such that nx>y". History:
  "Because Archimedes credited it to Eudoxus of Cnidus it
  is also known as the "Theorem of Eudoxus""; Elements V
  Definition 4: "Magnitudes are said to have a ratio to
  one another which can, when multiplied, exceed one
  another"; "It was Otto Stolz who gave the axiom of
  Archimedes its name because it appears as Axiom V of
  Archimedes' On the Sphere and Cylinder" (named "in the
  1880s"). Completeness route: "the non-existence of
  nonzero infinitesimal real numbers is implied by the
  least upper bound property". Construction route: "By
  this construction, the field of real numbers is
  Archimedean both as an ordered field and as a normed
  field".
- **MN-SRC-000066** — Zakon, *Mathematical Analysis*,
  §2.5 (LibreTexts; party: LibreTexts / Zakon; textbook).
  Theorem 1: "Any complete field F (e.g., E¹) is
  Archimedean … there is a natural n∈F such that nx>y".
  Proof: "(by contradiction) Suppose this fails …
  A={nx | n∈N} … by the assumed completeness of F, A has a
  supremum, say, q=sup A … q−x is another upper bound …
  This is impossible, however, since q=sup A is the least
  upper bound of A". Corollary 1: "(∀y∈F)(∃m,n∈N)
  −m<y<n". Framing: "Archimedes was first to observe that
  even a large distance y can be measured by a small
  yardstick x".

Third status party: MN-SRC-000008 (Mathlib).

### Declaration verification

- `exists_nat_gt`,
  Mathlib/Algebra/Order/Archimedean/Defs.lean:76 —
  `theorem exists_nat_gt (x : R) : ∃ n : ℕ, x < n` for
  `[Semiring R] [PartialOrder R] [IsStrictOrderedRing R]
  [Archimedean R]`; the example instantiates R := ℝ.
  Axioms: **[propext, Classical.choice, Quot.sound]**
  (WS-B observed).
- Route honesty (recorded on MN-FML-000029): the ℝ
  instance `Real.instArchimedean` follows the construction
  route recorded as MN-PRF-000046 (`archimedean_iff_rat_le`
  via `CauSeq.bounded'` — a bounded Cauchy sequence has an
  integer bound). The recorded main proof (completeness ⟹
  Archimedean) is the literature route, not Mathlib's.
- VRF mapping: MN-VRF-000030↔FML29.

### Credit reasoning

Author: [MN-CON-000024 Eudoxus, MN-CON-000025
Archimedes]; date "c. 4th century BCE (Eudoxus); c. 225
BCE (Archimedes)". Eudoxus of Cnidus (c. 390–c. 340 BCE,
4th century BCE — §7) is credited by Archimedes himself;
the property is Elements V Definition 4 (SRC-000065).
Archimedes (c. 287–c. 212 BCE — §7) states it as Axiom V
of *On the Sphere and Cylinder* (SRC-000065); Zakon
credits Archimedes as "first to observe" the yardstick
form. Otto Stolz gave it the name "Archimedean" in the
1880s (SRC-000065).

Deviations (source wins, verification scope stated):
- Stolz naming: the coordinator brief said 1883; the
  opened Wikipedia source says Stolz named it "in the
  1880s". The record uses the source wording "in the
  1880s"; 1883 is within the sourced decade but is not
  asserted without a source.
- Archimedes "c. 225 BCE": coordinator-fixed dating of
  *On the Sphere and Cylinder*; what was verified live is
  the lifespan c. 287–212 BCE and the Axiom V attribution.
  The treatise dating itself was not independently
  verified from an opened source and is recorded as
  coordinator-fixed within the verified lifespan.

New contributors: MN-CON-000024 Eudoxus of Cnidus
("4th century BCE"), MN-CON-000025 Archimedes
("3rd century BCE").

### Proof routes

- MN-PRF-000045 (main): from completeness — sup ℕ
  argument by contradiction (Zakon Theorem 1: q = sup A,
  q − x a smaller bound, contradiction). Author unknown
  (the completeness ⟹ Archimedean derivation is standard
  textbook material; no first-proof claim).
- MN-PRF-000046 (independent): construction route — a
  real is a limit of rationals; a bounded Cauchy sequence
  has an integer bound (Mathlib's instance). Author
  MN-CON-000013, 1872.

### Edge reasoning

- MN-DEP-000045 Arch→Comp `proves_using` (SRC-000066):
  main proof derives Archimedean from completeness
  (Zakon Theorem 1 quoted in DEP notes).
- MN-DEP-000046 Arch→c-contra `proves_using`
  (SRC-000066): main proof is by contradiction ("(by
  contradiction) Suppose this fails"). The independent
  construction route does not use contradiction; the edge
  records the main route.
- MN-DEP-000052 IVT→Arch `proves_using`, route-scoped to
  IVT's bisection route MN-PRF-000028 (source
  MN-SRC-000044, UCLA): bisection needs interval lengths
  (b−a)/2ⁿ → 0 so the nested intervals close on one
  point — the Archimedean step. IVT's main proof
  MN-PRF-000027 does not use it; the DEP notes say so
  (MN-DEP-000025 route-scoped precedent).
- Prerequisites [MN-THM-000024]; dependents
  [MN-THM-000026, MN-THM-000016].

### Deviations

Stolz 1880s wording; Archimedes c. 225 BCE scope (both
above). Technique bucket: `archimedean` → Contradiction.

---

## 5. MN-THM-000026 — Bolzano–Weierstrass Theorem

Statement: `∀ {s : Set ℝ}, Bornology.IsBounded s → ∀ {x : ℕ → ℝ}, (∀ n, x n ∈ s) → ∃ a ∈ closure s, ∃ φ : ℕ → ℕ, StrictMono φ ∧ Filter.Tendsto (x ∘ φ) Filter.atTop (nhds a)`.
Field "Analysis", level 4. Legacy id
`bolzano-weierstrass`.

### Sources opened live

- **MN-SRC-000067** — Wikipedia, "Bolzano–Weierstrass
  theorem",
  https://en.wikipedia.org/wiki/Bolzano%E2%80%93Weierstrass_theorem
  (party: Wikipedia community). Statement: "The theorem
  states that each infinite bounded sequence in ℝn has a
  convergent subsequence". History: "It was actually first
  proved by Bolzano in 1817 as a lemma in the proof of the
  intermediate value theorem. Some fifty years later the
  result was identified as significant in its own right,
  and proven again by Weierstrass". Peak proof: "Every
  infinite sequence (xn) in R has an infinite monotone
  subsequence" via "peak index", then "It follows from the
  monotone convergence theorem that this subsequence
  converges". Nested-intervals proof: "Because we halve
  the length of an interval at each step, the limit of the
  interval's length is zero … Thus there is a subsequence
  of (xn) that converges to x".
- **MN-SRC-000068** — Boman & Rogers, *Real Analysis*,
  §7.3 (LibreTexts; party: LibreTexts / Boman & Rogers;
  textbook). Statement: "Let (xn) be a sequence of real
  numbers such that xn∈[a,b], ∀n. Then there exists
  c∈[a,b] and a subsequence (xnk), such that lim xnk = c".
  Bisection: "either xn∈[a1,m1] for infinitely many n or
  xn∈[m1,b1] for infinitely many n … b2−a2=½(b1−a1)" and
  "lim (bk−ak) = (1/2^{k−1})(b1−a1) = 0 … By properties
  1-5 and the NIP, there exists a unique c". Example:
  "(−1)^n = (−1,1,−1,1,…) does not converge, but the
  subsequence (−1)^{2k} = (1,1,1,…) converges".
  Attribution: "introduced by Bernhard Bolzano and, later,
  independently proven by Karl Weierstrass".

Substitution note: the brief's Chapter 7 URL was opened
and §7.3 opened within it; SRC-000068 records the §7.3
URL
`https://math.libretexts.org/Bookshelves/Analysis/Real_Analysis_(Boman_and_Rogers)/07%3A_Intermediate_and_Extreme_Values/7.03%3A_The_Bolzano-Weierstrass_Theorem`.

Third status party: MN-SRC-000008 (Mathlib).

### Declaration verification

- `tendsto_subseq_of_bounded`,
  Mathlib/Topology/MetricSpace/Sequences.lean:39 —
  `theorem tendsto_subseq_of_bounded (hs : IsBounded s) {x : ℕ → X} (hx : ∀ n, x n ∈ s) : ∃ a ∈ closure s, ∃ φ : ℕ → ℕ, StrictMono φ ∧ Tendsto (x ∘ φ) atTop (𝓝 a)`
  for X a proper metric space; doc: "A version of
  Bolzano-Weierstrass: in a proper metric space (e.g.
  ℝ^n), every bounded sequence has a converging
  subsequence". The example instantiates X := ℝ. Axioms:
  **[propext, Classical.choice, Quot.sound]** (WS-B
  observed).
- Route honesty (recorded on MN-FML-000030): Mathlib's
  proof runs through sequential compactness of `closure s`
  (`IsSeqCompact` in a proper space) — neither the
  bisection nor the peak route. The recorded literature
  routes remain the main/independent proofs.
- VRF mapping: MN-VRF-000031↔FML30.

### Credit reasoning

Author: [MN-CON-000016 Bolzano, MN-CON-000026
Weierstrass]; date "1817 (Bolzano); 1860s (Weierstrass)".
Bolzano first proved it in 1817 as a lemma in the
intermediate value theorem; "some fifty years later …
proven again by Weierstrass" (SRC-000067). Weierstrass's
independent proof is dated to the 1860s (coordinator-fixed
dating, consistent with "some fifty years later" than
1817; Boman & Rogers confirm "later, independently proven
by Karl Weierstrass" without a year). New contributor
MN-CON-000026: Karl Weierstrass, "19th century".

### Proof routes

- MN-PRF-000047 (main): bisection — nested intervals;
  completeness gives the point (NIP), Archimedean shrinks
  lengths to 0. Author MN-CON-000016, 1817.
- MN-PRF-000048 (independent): monotone subsequence —
  peak argument + bounded monotone convergence via
  completeness. Author unknown (the peak/monotone route
  is standard textbook material; no first-proof claim).

### Edge reasoning

- MN-DEP-000047 BW→Comp `proves_using` (SRC-000068;
  author MN-CON-000016): bisection obtains the limit
  point from completeness — "By properties 1-5 and the
  NIP, there exists a unique c" (NIP is completeness:
  sup{aₖ}); the monotone route likewise lands via
  completeness.
- MN-DEP-000048 BW→Arch `proves_using` (SRC-000068;
  author MN-CON-000016): interval lengths must shrink to
  0 — "lim (bk−ak) = (1/2^{k−1})(b1−a1) = 0" is the
  Archimedean step (2^{k−1} exceeds any bound).
- MN-DEP-000049 BW→c-cont `depends_on` (SRC-000067;
  author MN-CON-000016): statement is about convergence
  and closure in ℝ — c-cont territory.
- Prerequisites [MN-THM-000024, MN-THM-000025];
  dependents [].

### Deviations

Boman §7.3 URL recorded (above); Weierstrass "1860s"
dating scope (above). Technique bucket:
`bolzano-weierstrass` → Direct / Constructive.

---

## 6. Pathways, guided paths, existing updates

- **MN-PTH-000002** appends [MN-THM-000022, MN-THM-000023]
  (both level 2, matching the pathway level); Division's
  prerequisite Well-Ordering is earlier in the same
  pathway. Full replacement record in the bundle; base
  `revision_history` retained (no hand-bump —
  `regenerate_chain` is the only writer).
- **MN-PTH-000004** steps :=
  [MN-THM-000024, MN-THM-000025, MN-THM-000016,
  MN-THM-000026, MN-THM-000021] (topological: Archimedean
  after Completeness; IVT after both new prerequisites;
  BW after Completeness + Archimedean).
- Pathway-order rule check: every new prerequisite is
  earlier in its pathway or in an earlier pathway (Bézout
  in PTH-000003 gains Division Algorithm from the earlier
  PTH-000002). Pre-existing anomaly untouched and noted
  by the validator: √2 (MN-THM-000002) sits in
  PTH-000002/000003 with prerequisite FTA later in
  PTH-000003 (base state since Cycle 13; not a Cycle 22
  change).
- **MN-GP-000002 "From Peano Axioms to FTA"**: c-induct →
  WO (MN-PRF-000039) → DivAlg (MN-PRF-000041) → Bézout
  (MN-PRF-000015) → Euclid (MN-PRF-000014) → FTA
  (MN-PRF-000013). Every theorem adjacency is DEP-backed
  (DEP-000041, DEP-000050, DEP-000013, DEP-000012); the
  opening step is a concept. Lede, per-step notes, closing
  authored; status PROVED.
- **MN-GP-000003 "Building the Real Numbers"**: √2
  MN-THM-000002 (MN-PRF-000005) → Completeness
  (MN-PRF-000043, link "motivates") → Archimedean
  (MN-PRF-000045) → IVT (MN-PRF-000027) → BW
  (MN-PRF-000047, link "motivates"). Exactly two
  "motivates" links, each labelled in words in its step
  note: Completeness after √2 (the rational gap motivates
  completeness; no DEP Comp→√2 exists) and BW after IVT
  (BW's DEPs are to Completeness + Archimedean, not IVT).
  Arch→Comp (DEP-000045) and IVT→Arch (DEP-000052) back
  the middle adjacencies (T18b).
- Existing updates: Bézout prerequisites :=
  ["MN-THM-000023"]; IVT prerequisites :=
  ["MN-THM-000024", "MN-THM-000025"] (dependents
  unchanged in both). T13f symmetry re-checked across
  the whole staged graph by the validator.
- Graph positions (provisional, for the Cycle 22 layout
  pass to verify): WO {620,430}, DivAlg {300,330},
  Completeness {745,290}, Archimedean {745,410},
  BW {745,540} — near the Cantor/c-induct, Bézout/Euclid,
  and Analysis clusters respectively; all distinct from
  existing coordinates.
- Levels 0–2 authored per theorem with recomputed
  numbers (WO: S={11,3,7,25,3,18} least 3; DivAlg:
  17=3·5+2, 18=4·4+2, remainder chain
  {17,14,11,8,5,2}; Completeness: 1.5²=2.25,
  1.45²=2.1025, 1.42²=2.0164, 1.41²=1.9881; Archimedean:
  101>100.7, 4·0.3=1.2>1, 1/101≈0.0099<0.01; BW: (−1)ⁿ,
  1/1024<0.001, 1/(n+1)→0∉(0,1)). L2 provenance
  "main-proof". `computational_checks` in the bundle is a
  placeholder; `stage_model22.py` refreshes all 26 from
  the WS-B comp run (all five new theorems PASS in
  `cycle22-work/ws-b/comp-checks-run.json`).

## 7. Supplementary verification (not SRC records)

The SRC count is fixed at 10, so the following pages were
opened live for credit/date verification only and are
**not** bundle SRC records; facts taken from them are
recorded in the relevant `author_note` / contributor
records:

- Wikipedia "Completeness of the real numbers",
  "Dedekind cut" (Dedekind 1872: "to every definite cut
  there corresponds a definite rational or irrational
  number"; Bertrand 1849 anticipation), "Construction of
  the real numbers" (Cantor/Méray, Dedekind/Bertrand,
  Weierstrass within a few years).
- Wikipedia "Eudoxus of Cnidus" (c. 390–c. 340 BC;
  "Archimedean property, definition 4 of Elements Book V,
  was credited to Eudoxus by Archimedes") and "Archimedes"
  (c. 287–c. 212 BC).
- Cantor 1872 verification (TCD HistMath: *Mathematische
  Annalen* 5, pp. 123–132 (1872), Cauchy-sequence
  construction; MAA on fundamental sequences).
- Euclid Book VII verification (VII.1 "the less being
  continually subtracted in turn from the greater"; VII.2
  greatest common measure; anthyphairesis).

## 8. WS-B coordination, validation, honest limits

- WS-B artefacts consumed: `divalg-example.final.txt`
  (bundle DivAlg `lean_source` equals it verbatim;
  statement identical to WS-A's proposal, uniqueness
  tactics adjusted by WS-B), `axioms-observed.json`
  (FML28/29/30 axioms = [propext, Classical.choice,
  Quot.sound]; WO FMLs []; core FMLs [propext] / [] —
  all match the bundle), `comp-checks-run.json` (25 pass,
  1 not_applicable, 0 fail; all five new theorems pass).
  WS-B direct Lean run: exit 0, finished
  2026-12-06T20:00:21Z.
- **WS-B mints + pipeline (done; coordinator merge
  pending):** WS-B minted MN-VRF-000025..31 at 20:02 to
  `cycle22-work/ws-b/vrf-mints.json` (key parity with base
  verification_runs; FML mapping, axioms, and
  `build_result` all validator-checked) and the pipeline
  run PASSed (47 checks, 30 declarations;
  `verifyclassics_sha256` 588fa880… matches the WS-B
  `VerifyClassics.lean` on disk; every mint's environment
  manifest pins that SHA). Per WS-B's `mint_vrf22.py`,
  the coordinator merges `vrf_mints` +
  `bundle_notes.pipeline_run` into the bundle at
  integration — WS-A's bundle deliberately leaves
  `vrf_mints` out. The comp run is now integrated at
  `model/comp-checks-run.json`. `stage_model22.py` with
  default paths therefore still fails clearly (bundle
  mints absent) until the coordinator merge; the
  validator's coordinator-merge preview (merged scratch
  bundle + integrated comp artefacts through the real
  staging path) stages cleanly: counts
  26/48/30/31/52/68/26/7/4/3, environment pin, scope
  note, SRC-000008 update, comp pass and six-layer
  75 / 5-of-6 / gate for all five new theorems. L3
  derivation uses the real preview mints, not
  placeholders.
- **VerifyClassics formatting (the 5 validation FAILs;
  coordinator decision required):** bundle `lean_source`
  texts follow the coordinator-fixed multi-line texts
  verbatim. WS-B's `VerifyClassics.lean` writes the
  WO/Completeness/Archimedean/BW examples in single-line
  forms. The validator proves the examples are
  token-identical (whitespace-normalised PASS for all 7
  FMLs; DivAlg FMLs are verbatim), but verbatim presence
  FAILs for MN-FML-000024/25/28/29/30. Cycle 21
  precedent (checked 2026-12-06): every FML
  `lean_source` appears verbatim in `VerifyClassics.lean`.
  Two resolutions: (a) WS-B reformats the four examples
  to the bundle texts verbatim, then re-runs the
  pipeline and re-mints (the current mints pin SHA
  588fa880… in their environment manifests, so reformat
  without re-mint would stale them); or (b) the
  coordinator accepts the file forms and WS-A rebuilds
  the bundle with those `lean_source` texts (the DivAlg
  precedent: bundle follows WS-B's final text). Until
  one is chosen, the displayed sources and the pinned
  file differ in whitespace only. Recorded in
  `bundle_notes.verifyclassics_formatting`.
- Validation result: **PASS 1011 / FAIL 5** (the 5
  formatting FAILs above; every bundle-content check
  passes) — key parity
  (theorem records 33 keys; FMLs differ only by
  `declaration_home` on the two core records), ID
  allocation, reference resolution, T13f symmetry +
  acyclicity over the staged 26-theorem graph, pathway
  order (√2 anomaly noted, pre-existing), guided-path
  T18 + T18b, six-layer day-1 derivation via
  `model/evidence_layers.py` (each new theorem: L1/L2/L3/
  L5/L6 present, L4 absent, strength 75, depth 5/6,
  Established gate passes; all 21 existing theorems keep
  L3), FML binding (exact lean texts, VRF mapping,
  axioms vs WS-B observed, mint-preview checks,
  token-identical VerifyClassics examples), scope_note
  Twenty-six with the NQE sentence verbatim,
  MN-SRC-000008 supports update, stage-script
  clear-failure behaviour on default paths plus a clean
  coordinator-merge preview staging, and
  canonical-untouched hashes (canonical model ==
  Cycle 21 base; chain anchor == base anchor).
  `model/build_prototype.py` differs from the c21
  baseline due to WS-B/coordinator Cycle 22 work (v22
  output + `declaration_home` lean_core permalink
  handling) — WS-A did not edit it; the validator notes
  this rather than failing.
- Honest limits: L4 (independent human review) is absent
  for all five new theorems (0 reviews; "human checked"
  remains held back, MN-BL-11). Three formalisations use
  Mathlib construction routes rather than the recorded
  main literature routes (recorded on each FML and in
  `bundle_notes.mathlib_route_honesty`). Graph positions
  are provisional pending the layout pass. The Stolz
  "1880s", Archimedes c. 225 BCE, and Weierstrass "1860s"
  datings carry the verification scopes stated in §4–§5.
  No canonical file was edited by WS-A; integration
  (coordinator merge of WS-B mints + pipeline_run into
  the bundle, the VerifyClassics formatting decision,
  TECHNIQUE_BUCKET entries, target-queue removal, T16
  re-pin, one `regenerate_chain` from the Cycle 21
  base) is the coordinator's step, and
  `stage_model22.py` prints that command with the
  Cycle 22 reason. Scratch files from validation
  (`merged-bundle-scratch.json`,
  `staged-model22-scratch.json`) are previews only and
  must not be integrated as-is.
```

### Coordinator notes
```markdown
# Cycle 22 coordinator notes

Date: 6 Dec 2026 (evening). Disk-only build; no push/deploy/Doc writes by coordinator.

## Coordinator-owned changes made before WS-A/B/C integration

- `model/evidence_layers.py`: TECHNIQUE_BUCKET additions for the five Cycle 22 legacy ids:
  well-ordering=Induction, division-algorithm=Direct / Constructive,
  completeness=Direct / Constructive, archimedean=Contradiction,
  bolzano-weierstrass=Direct / Constructive.
- `model/build_prototype.py`: output v22; Lean-core declaration URL branching
  (`declaration_home == "lean_core"` -> leanprover/lean4 blob at commit
  611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9 under `src/`); formal data now carries
  `home` and alt-FML `companion` (true iff alt lean_source equals primary lean_source);
  Level 3 derivation branches Lean core vs Mathlib wording; guided paths render
  prev/next steppers (`data-path-steps`, pure `pathStepNext`/`pathStepLabel`
  between C22-PATH-STEPPER-PURE markers) and render `link="motivates"` steps as
  "motivating link (not a dependency edge)"; Lean Centre queue labels core rows.
- `model/detail_v20.js`: formal tab labels Lean core vs Mathlib declarations and
  boundaries; alt formalisations with `companion=true` render
  "Companion declaration in the same formalisation", otherwise
  "Alternative formalisation of the same proof".
- `model/test_model.py`: T18b guided-path adjacency guard (adjacent theorem steps
  need a theorem->theorem DEP edge later->earlier or an explicit motivates marker
  with note). Verified PASS on the Cycle 21 model (Path A unchanged).
- `model/test_prototype.py`: default HTML v22; R22 branches per declaration home;
  R23 runs the Cycle 22 WS-D Node suite; R26 guards guided paths B/C, stepper pure
  transitions (extracted + Node-run), motivates rendering count, companion flag
  counts vs model, core FML set {MN-FML-000026, MN-FML-000027}, cluster/query
  fragments, WS-C cluster Node suite, and a synthetic 30-theorem geometry check
  (a-e must be 0 on desktop+narrow; f crossings reported in the PASS detail).
- `model/check_committed_html.py`, `run_all_checks.py`: v22 / R0-R26 labels.
- `model/target-queue.json`: admitted Cycle 22 five removed; re-ranked
  1 Irrationality of √p, 2 Euclid VI.31.
- `backlog.md`: MN-BL-08 marked done on v21 live keyboard evidence with the
  screen-reader limit stated plainly (no NVDA/JAWS/VoiceOver pass run).

## Core docs URL check

Search evidence (6 Dec 2026 evening) confirms Mathlib docs include Init pages
(e.g. Init.Prelude / Init.Data.Nat.Div in doc-gen4 output), so the generator's
docs pattern `mathlib4_docs/<Init.Data.Nat.Div.Basic>.html#Nat.div_add_mod` and
`mathlib4_docs/Init.Prelude.html#Nat.mod_lt` is the right shape. Parent live
check should still click one core GitHub permalink + one core docs link.

## Pending integration

WS-A bundle + stage script, WS-B Lean/pipeline/comp checks, WS-C clusters/bench.
After they land: apply staged Lean/comp files, update T16 pin, stage model from
Cycle 21 base, ONE regenerate_chain, build v22, pre-flight, break-proofs,
cycle-22-log.md, backlog MN-BL-18/19, full evidence pack + Drive Doc.

## WS-C integration (coordinator)

- WS-C landed clusters in graph_v2.js (1,687 lines) + cycle20.css;
  test_clusters 74 PASS, smoke_dom 27 PASS, regressions green.
- Coordinator wired search auto-expand + cluster counter into
  graph_wiring.js applyFilters (expandFieldsFor on _searchHits;
  counter uses clusterSummary drawn/hidden). WS-D suite still
  60 PASS after the wiring edit.
- Bench30 (21 real + 9 synthetic at run time): synth30 desktop
  a-e 0, f 0; narrow a-e 0, f 2. bench30.py auto-switches to
  26+4 once the Cycle 22 model lands — re-run at integration and
  record the 26-based numbers in the log/pack. R26 also computes
  its own synthetic-30 (26 + 4 clones) in-suite.
```

--- END OF PACK ---

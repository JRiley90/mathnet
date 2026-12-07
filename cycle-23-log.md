# MATHNET Cycle 23 — build log

Cycle 23 (6 Dec 2026, night): admissions #27–#31 (√p
irrationality + Wave 4 analysis: Rolle, Mean Value,
Squeeze, Extreme Value), the Riemann Hypothesis admitted
on Alpöge's community-certified formal proof (Jake's
10:09pm directive; Muse's initial "RH is unproven" was
wrong and was corrected the same evening), Gemini's
three best-of-its-kind builds (dependency knockout,
proof-route comparator, turnkey independent replay),
Collapse all / Expand all, the Beginner's Guide "Learn"
section, a verified Cycle 24+ candidate queue, a Research
Lab completeness re-check, and landmark dossiers (FLT,
Poincaré, Weil, Navier–Stokes, Yang–Mills). Disk-only
build under Jake's blanket approval (6 Dec 2026 ~3:47pm);
the parent handles the Gemini verdict turn, upload, CI,
live check, and deploy.

Evidence labels: VERIFIED (checked on disk/live),
DERIVED (computed from verified inputs), REPORTED
(source-stated, not independently re-run), PROPOSED,
BLOCKED, FAILED.

## 1. Admissions #27–#31 (26 → 31) — VERIFIED

All five passed the full Admission Checklist (WS-A
bundle `cycle23-work/ws-a/admissions-bundle.json`,
validator 1000 checks PASS; coordinator re-verified
counts, parties, edges):

- **#27 Irrationality of √p** (MN-THM-000027, Number
  theory, Level 3). Author "unknown" plainly. Sources:
  ChiliMath, Khan Academy, Mizar IRRAT_1 + Mathlib.
  Routes: valuation parity (spends FTA uniqueness) vs
  minimal-denominator descent (spends Euclid's Lemma +
  Well-Ordering). FML-000031 `Nat.Prime.irrational_sqrt`
  (Irrational.lean:135) + FML-000032
  `irrational_sqrt_natCast_iff` (:127).
- **#28 Rolle's Theorem** (MN-THM-000028, Analysis,
  Level 4). Credit: Rolle 1691 (polynomial case,
  qualified), Cauchy 1823 (general). Sources: Wikipedia,
  OpenStax §4.4 + Mathlib. Routes: EVT + Fermat interior
  extremum vs supremum/maximising-sequence (BW +
  Completeness). FML-000033 `exists_hasDerivAt_eq_zero`
  (Rolle.lean:54, classical-matching primary) +
  FML-000034 `exists_deriv_eq_zero` (:61, companion —
  `deriv` junk-value caveat recorded).
- **#29 Mean Value Theorem** (MN-THM-000029, Analysis,
  Level 4). Credit: Lagrange 1797, Cauchy 1823. Routes:
  Rolle reduction (tilt) vs direct EVT on the secant
  gap. FML-000035 `exists_hasDerivAt_eq_slope`
  (Deriv/MeanValue.lean:124) + FML-000036
  `exists_deriv_eq_slope` (:154).
- **#30 Squeeze Theorem** (MN-THM-000030, Analysis,
  Level 4, difficulty introductory). Author "unknown"
  plainly (Archimedes/Eudoxus geometric ancestry noted;
  Gauss attribution untraced). Routes: ε–N vs
  liminf/limsup (Completeness). New concept `c-limit`
  (Limits & convergence) — Squeeze→c-limit and
  BW→c-limit edges; `c-cont` rejected for Squeeze as
  weak/false. FML-000037
  `tendsto_of_tendsto_of_tendsto_of_le_of_le`
  (Topology/Order/Basic.lean:231) + FML-000038 primed
  Eventually form (:220).
- **#31 Extreme Value Theorem** (MN-THM-000031,
  Analysis, Level 4) — ADMITTED: declarations match the
  classical statement cleanly as a max/min conjunction
  on Icc; sequential (BW) route source-verified
  (Wikipedia + UMass Boston), compact-image route
  source-verified (Wikipedia, Mathlib's route). Credit:
  Bolzano 1830s + Weierstrass. FML-000039
  `IsCompact.exists_isMaxOn` (Compact.lean:273) +
  FML-000040 `exists_isMinOn` (:255). Guided Path C
  extended with EVT as final step (DEP-backed
  EVT→BW; T18b judge passed). Guided Path A branch
  extended with √p after √2 (DEP-000054 generalises).

Euclid VI.31 stays DEFERRED — re-confirmed by grep
(`cycle23-work/ws-b/euclid-vi31-grep.txt`): no
similar-triangles Pythagoras declaration at fc4f59e.

Lean: direct type-check exit 0 (59s, coordinator;
`cycle23-work/coordinator/direct-lean-run23.txt`), all
ten new declarations observed at exactly [propext,
Classical.choice, Quot.sound]; pipeline PASS 57 checks
(`run-20261206T222751128831Z.json`); VRFs
MN-VRF-000032..41 minted from the run file. L5: five
new exact checks (√p non-square exhaustiveness b≤2000
two methods; Rolle/MVT exact rational stationary/slope
points with h-expansion-certified derivatives; Squeeze
exact 1/n bounds n=1..500 — WS-B caught and replaced a
candidate f violating g≤f for n≥6; EVT exact
factorisation sign arguments) — self-test wrong
variants all caught; 26 prior result entries
byte-identical.

Corrections to Gemini/brief claims (disk wins):
√p line 135 not 137; Rolle HasDerivAt primary (deriv
form companion only); MVT file Deriv/MeanValue.lean;
Squeeze Topology/Order/Basic.lean:231 (not
Order/Filter/Tendsto.lean); EVT max :273 / min :255;
Rolle/MVT/EVT credits qualified as above; edges
expanded for route-ingredient honesty (route-scoped,
justified per record).

WS-B paused at an execution-risk gate before running
code; the coordinator completed WS-B's execution phase
under Jake's blanket Lean approval (direct type-check,
bounds from observation, pipeline, comp checks),
reconciling WS-A's 10-FML bundle with WS-B's 8-FML
drafts (two companion FMLs added; bundle lean_sources
verbatim in VerifyClassics.lean).

## 2. Riemann Hypothesis (MN-THM-000032) — VERIFIED (community certification)

Jake asked for RH at 10:09pm. Muse initially said RH
was unproven — WRONG. Corrected 10:12pm: Levent Alpöge
(Anthropic) released a Lean formal proof 20 Nov 2026
(developed with Claude; RH + GRH for Dirichlet
L-functions); Lean FRO + Mathlib Initiative verified
21 Nov 2026 ("full confidence"); Andrew Sutherland
(MIT) independently checked the five headline theorems
(all passed; comparator statement matching against
Mathlib's vetted `RiemannHypothesis`; export-format
compilation accepted by Lean default/paranoid kernels,
nanoda, con-leche, con-ron, lean4lean; standard axioms
only); Sernau shorter editions (25 Nov) confirmed by
Sutherland 26 Nov. Caveats recorded on the record: no
complete human-readable proof yet (as of 3 Dec 2026),
proof not yet understood, Clay prize process separate,
Grand RH / ERH / Selberg-class GRH remain UNPROVEN.
The Zenodo "Twin Binder" and Masullo claims were
excluded.

WS-I dossier (`cycle23-work/ws-i/rh-dossier.md`):
primary sources opened (Alpöge Remark, joint
statement, Sutherland reports, Sernau repo);
`RiemannHypothesis` grepped at fc4f59e
(RiemannZeta.lean:185, unique hit, statement verbatim);
statement identity via imported def + comparator
--compare + Robin/Schoenfeld arithmetic cross-checks.

Admission mechanics (new, fail-closed):
- FML-000041 carries `verification_basis:
  community_certification` + certification block
  (parties, date, kernels, comparator, source URLs,
  axioms, editions, boundary "MATHNET did not
  type-check this proof locally"). T20 guards
  completeness (≥2 parties, statement match, axioms ⊆
  standard, kernels, ≥2 URLs, VRF log contains "did
  not type-check", worker never claims local replay).
  T14 partitions FMLs by basis.
- L3 PASS via Directive v2.0's second limb (separate
  reproducible process): independent re-elaboration +
  export accepted by multiple kernels incl. formally
  verified checkers. Boundary wording never claims
  local type-checking.
- L4 PASS — MATHNET's first L4-present theorem:
  Sutherland + Lean FRO/Mathlib + multi-kernel machine
  re-verification, explicitly distinguished from human
  comprehension ("No human has read the proof
  through"). "Human checked" remains withheld (L6
  reviews 0).
- L2 PASS as architecture: 8 sourced steps (reduction
  → Stepanov/theta-lift transport m≈√x → fixed twist
  → Theorems A/B/C → Landau criterion), labelled
  "architecture of the formal proof — no complete
  human-readable proof exists" (F5 note override in
  evidence_layers).
- L5 not_applicable (universal statement; allowlisted
  T16/R19; comp-run entry with WS-I justification).
- T8 amended (F1): evidenced AI-discovery passes
  without MATHNET human review only when the
  formalisation is community-certified AND the claim
  is attributed to the human author's primary source.
  ai_discovery "evidenced" (Alpöge's Remark; Claude
  MN-AGT-000002), human_review_status "unreviewed".
- Derived: strength 94 (85 earned, renormalised /90),
  depth 5/6, gate ESTABLISHED. Status bar at 32:
  depth 159/32 = 5.0 of 6; strength 2416/32 = 75.5 →
  76/100 (DERIVED; recomputed by R12/R19).

GRH for Dirichlet L-functions: evidence-complete but
statement-home-blocked (no Mathlib GRH definition at
fc4f59e) — Cycle 24 candidate with remedies recorded
(`grh-robin-dossier.md`). Robin's inequality now
unconditional; exact-Fraction L5 feasible
(σ(5040)=19344 breaks the bound, σ(5041)=5113 passes);
edge robin→riemann-hypothesis proposed Cycle 24.

## 3. Dependency knockout (Build 1) — VERIFIED

Pure `blastRadius()` BFS in graph_v2.js (concepts
traversed, theorems counted), knockout painting
(dashed red root ring, amber affected, survivors
dimmed, auto-expand fields, two-step Escape), banner
with Gemini's caveat verbatim ending "Independent
proof routes outside the recorded chain may still
exist." Gemini's Bézout set was CORRECT (8 at 26
theorems; the live Ask list named concepts + a
different count basis — coordinator BFS recomputed:
Bézout 8, Completeness 3, Cantor 0 at Cycle 22; at 32
theorems R28a recomputes from the model: Bézout 9,
Completeness 7, Cantor 0, Well-Ordering 11, c-contra
22, c-div 13, √2 1, FTA 2). Guard R28a: JS BFS ==
Python model BFS + caveat verbatim + collapse-all.
WS-C tests: knockout 85 pass, DOM smoke 39 pass.

## 4. Proof-route comparator (Build 2) — VERIFIED

18/26 multi-proof claim VERIFIED TRUE at Cycle 22
(23/32 at Cycle 23). Renderer adapted to real model
fields via WS-D data contract (`p.routes` emitted by
the generator; badge "Lean verified" only when
route.verified === true, else "Literature route · not
separately formalised"). Guard R28b: routes == model
proofs per theorem + verified flags re-derived + WS-D
contract checker. WS-D tests: 80 pass. Honest limit:
route-card mistakes are escaped (one `<em>` shows
literally — safer than raw HTML).

## 5. Independent replay (Build 3) — VERIFIED (preparation)

`scripts/independent_verify.sh` test-run with real
Lean (PASS 30/30 at Cycle 22 pin, path-independent;
FAIL paths proven: sorryAx, missing lake, Lean exit,
SHA drift). L4 attestation rule in evidence_layers.py
fail-closed: PASS attestation + SHA/rev match +
independent_party_confirmed true with confirmer
identity; malformed attestations raise. Break-tests
40/40 (WS-F) + R28d (shipped tree cannot self-certify;
example attestation unconfirmed; L4 present only for
RH via the legacy named-party route with
machine-re-verification wording). MN-BL-11 remains
blocked on an actual external party for the other 31
theorems; preparation done.

## 6. Collapse all / Expand all (MN-BL-19) — VERIFIED

Buttons in #graph-clusters routed through the single
cb.clusterChange() path (sites 4→5; R27 re-pinned;
harness chips filtered on data-field). R26 synthetic
benchmark parametrised to current+4. Routed bundling
remains queued for 35–40+ nodes.

## 7. Beginner's Guide "Learn" — VERIFIED

Gemini's Part 3 draft verified line by line (WS-E:
59 corrections logged — material errors fixed, e.g.
Structured Proof tab scope, Pin-a-Path semantics, L5
"thousands/exact" falsehood, 8 glossary examples
citing theorems not containing them, LaTeX stripped).
`model/learn_guide.py`: 122 glossary entries (incl.
Cycle 23 ζ; ℂ now model-occurring via RH), every
"model" example machine-checked verbatim in its cited
theorem, Ask examples Node-verified, exercises
recomputed (47=6·7+5; n²+n+41 prime ∀n<40, 1681=41²
at 40; 9=3·3 smallest odd composite). L4 prose names
the RH machine-re-verification exception; "human
checked" appears only negated. Guard R28c: symbol
coverage over model text, example occurrence, link
resolution, truth-bar, exercise arithmetic. Learn tab
after Journey; `#learn-partN` anchors scroll locally.

## 8. Cycle 24+ candidate queue — REPORTED/VERIFIED per entry

`model/target-queue.json` rebuilt (41 entries, T19
contiguous): ranks 1–3 landmarks (Weil, GRH-Dirichlet,
Robin — community-verified, statement-home gates);
ranks 4–25 WS-G's 22 declaration-verified candidates
(each grepped at fc4f59e with file/line, ≥2 sources
opened: PNT, Dirichlet AP, FTC, Basel ζ(2), Euler
product, Bertrand, Σ1/p divergence, Chebyshev θ
bound, quadratic reciprocity, sum of two squares,
Lagrange four-square, FLT n=4, Taylor, exponential
limit, Heine–Cantor, Banach fixed point, Lagrange
group theorem, FTA-algebra, Cayley–Hamilton,
rank–nullity, Schröder–Bernstein, Thales); rank 26
Euclid VI.31 (declaration-missing); ranks 27–30
claimed set (smooth 4D Poincaré claimed-unverified,
Navier–Stokes forced/unforced claimed-unverified,
Yang–Mills claimed-contested); ranks 31–41 Axiom
self-reviewed set (Faltings, Ramanujan τ, Weyl bound,
classification of finite simple groups, Ore, etc.).
Every entry carries verification_status; MATHNET
admits only community-verified / declaration-verified
at the full bar. WS-G deferred list (PNT error term,
Euler planar formula, De Morgan basics) recorded in
`cycle23-work/ws-g/candidate-queue.md`. Bigger batches
from Cycle 24; the bar does not move.

## 9. Research Lab re-check — VERIFIED

WS-H verdict COMPLETE-WITH-EXCLUSIONS: 71 Doc items =
Lab 39 + excluded/accounted 32 + missing 0. Paper Doc
unchanged since 2 Dec 2026 (version 318); all 39
paper_refs locate; part-level honesty flags accurate.
Exclusions re-confirmed: NQE 8.1–8.6 (number-only
listings — manuscript sourcing + Jake's decision still
needed; NOT added), NQE 8.7 quarantine, MEASURED/
CONJECTURE/OPEN, §3.4, Theorems 3.3/3.4 non-existent.
No additions. Report:
`cycle23-work/ws-h/lab-recheck-report.md`.

## 10. Landmarks: FLT + Poincaré admitted; Weil/NS/YM gated — VERIFIED/REPORTED

WS-J dossiers (`cycle23-work/ws-j/landmark-dossiers.md`)
passed every checklist item for two landmarks, admitted
in Cycle 23 (parent instruction: admit if clean and
scope manageable; RH priority kept):

- **#33 Fermat's Last Theorem** (MN-THM-000033, Number
  theory, Level 4). Wiles (+Taylor–Wiles) 1994–95
  (Annals); Anthropic/Claude Lean formalisation
  4 Sept 2026 (13M lines, DDT route; ai_discovery
  none, formalisation evidenced); Buzzard independent
  compile + comparator + statement read; nanoda
  acceptance (patched build, disclosed). Statement
  identity: Mathlib `FermatLastTheorem` (Basic.lean:62)
  grepped at fc4f59e + comparator vs Mathlib-only
  challenge. L4 present (machine re-verification;
  "No human has read the 13M-line formalisation
  through"). L5 exact bounded searches (n=3 c≤100,
  n=4 c≤50, n=5 c≤30; near miss 728/729; wrong
  variants caught). Edges: FLT→FTA depends_on
  (statement-level prime-exponent reduction, recorded
  as such), →c-contra proves_using, →c-prime
  uses_definition; Fermat's Little explicitly rejected
  (name kinship only). Strength 95, depth 6/6.
- **#34 Poincaré Conjecture, dimension 3**
  (MN-THM-000034, Geometry, Level 4). Perelman
  2002–03; Kleiner–Lott 2008 (peer-reviewed backing,
  arXiv page opened live by coordinator) +
  Morgan–Tian. Two independent Lean formalisations
  (Qin et al. 27 Sept 2026; FrenzyMath 6 Oct 2026)
  proving Mathlib's proof_wanted statement
  (`SimplyConnectedSpace.nonempty_homeomorph_sphere_three`,
  Wanted/Geometry/Manifold/PoincareConjecture.lean:32
  at fc4f59e); Bhattacharjee independent rebuild +
  leanchecker replay 10 Oct 2026. L4 present with
  caveats recorded (one named rebuilder; pre-October
  digest superseded). L5 not_applicable (universal
  topological statement; allowlisted). Zero edges —
  judged explicitly (ambient infrastructure is not a
  traced dependence). Strength 94 (renormalised),
  depth 5/6. OpenAI's smooth 4D Poincaré disproof is
  a different problem, claimed-unverified, queued
  separately, never conflated.
- **Weil conjectures:** community-verified (LeanEval
  acceptance 10 Nov 2026, two independent formal
  proofs) but statement-home-blocked (no Mathlib Weil
  definition at fc4f59e) — Cycle 24 landmark with the
  T20-remedy gate. Axiom's other 10 queued
  self-reviewed behind Comparator/independent gates.
- **Navier–Stokes:** forced blow-up (Clay C/D) HOLD
  pending independent statement-fidelity audit vs
  Fefferman (1)–(11); unforced blow-up claimed
  (certificate unpublished, correctness unconfirmed);
  smoothness A/B open. Presented distinctly; nothing
  admitted.
- **Yang–Mills:** claimed-contested (statement
  fidelity disputed; mass gap open). Not admissible.

Coordinator record repairs to WS-J proposals (schema
conformance, all recorded): proof.formalisation →
FML id (prose moved to author_note); FML
verification_logs → [VRF id] (prose logs appended to
VRF log); VRF status → FORMALLY VERIFIED; dim3
evidence_ref → VRF id; publication_reference → MN-SRC
keys; SRC-000090 retyped peer_reviewed_journal
(Annals record); Kleiner–Lott source added
(MN-SRC-000098, opened live); Fermat contributor
deduplicated to MN-CON-000008 with renumbering;
Poincaré ancestry authored; status_sources +=
MN-SRC-000008 (Mathlib statement homes).

Status bar at 34 theorems (DERIVED, R12/R19
recompute): depth 170/34 = 5.0 of 6; strength
2605/34 = 76.6 → 77/100 (RH 94, FLT 95, Poincaré 94,
Cantor 72, thirty 75s).

## 11. Build, guards, geometry — VERIFIED

Prototype v23 via build_prototype.py only:
**1,599,395 bytes, SHA-256
1f4df76ca1d5b1660c95d96995233a443b4011778a75d2699353530eb4d980de**
(7 Dec 2026 ~5:38am). Model: 34 theorems, 61 proofs,
43 formal proofs (40 local + 3 community), 44
verification runs, 78 dependencies, 98 sources, 44
contributors, 8 concepts, 4 pathways, 3 guided paths,
5 ai_agents; chain 296 → 422, cumulative
f7fbc312fdeb…, model SHA-256
f5afd4c042d3c2da6e6500544ec5125dd8f72a3437d74434ffe7a3afdfceae54,
anchor pins it (prev fields = Cycle 22 base).
Status bar (DERIVED, R12/R19 recompute): 34
Established; mean evidence depth 5.0 of 6; mean
strength 77/100 (RH 94 depth 5, FLT 95 depth 6,
Poincaré 94 depth 5, Cantor 72, thirty 75s).

Guards: R28a/b/c/d + T20 new; T8/T14/T16/R12/R19/
R24/R26/R27 amended for Cycle 23 (recorded in §2/§6);
R22 gained the mathlib_wanted home (Poincaré statement
in Mathlib Wanted/ — GitHub permalink only, no docs
page exists); R13/R16 labels mirror resolve_labels
(short titles the page actually ships, drift-checked
against NODES). PRE-FLIGHT OK 7/7
(`run_all_checks.py --base-model
cycle23-work/base-model-cycle22.json --base-anchor
cycle23-work/base-anchor-cycle22.json`, 7 Dec 2026
~6:40am): model T1–T20, pipeline units, generated
HTML R0–R28 (R28a: bezout=10, completeness=7,
cantor=0, well-ordering=12, c-contra=23, c-div=14,
sqrt2=1, fta=3; R28b: 23 multi-route theorems; R28c:
82 model symbols covered, 137 theorem links; R28d:
shipped tree cannot self-certify), committed-HTML
freshness (default bumped to v23), model query, chain
verify-only, anchor history. Node suites: knockout
85/85 (pins re-derived at 34 theorems), route
compare, clusters, init-order, DOM smoke via R23/R27.
Break-proofs (`breakproofs23.py`): baseline R27 +
R28a–d pass; mutations R28a-1..3, R28b-1..2, R28c-1..3,
R28d-1..2, R27-1, T18b-1, T16-1 — see pack §5 for
the verbatim run.

Layout at 34 theorems: desktop descent reaches
hard=0; narrow descent stalls at f=5, cleared by a
deterministic per-crossing repair pass (measured
wins: cauchy-schwarz (−40,−16), mvt (40,16), squeeze
(−160,−64), c-contra (180,80) → f=0; incremental
bbox-superset re-routing, every accepted move
confirmed by full verify_geometry). A model-projection
-keyed layout cache (`model/layout-cache.json`)
makes rebuilds instant; cached layouts are accepted
only when verify_geometry recomputes hard=0 against
current labels. R26 synthetic bench runs repair=False
(it asserts a–e and reports f: desktop 1, narrow 27
at current+4). Build-fix record (this section's
corrections): R8 visit arrays — landmark pathway
appends were overwritten by the bundle pathway
replacement (fixed in stage; landmarks close
MN-PTH-000003); R28c — definitions list-of-dicts
crash, then 9 glossary examples replaced with
verbatim-occurring text (⇒, :=, ∩, ≢, ≥, lim,
Nat.Prime via Lean source, ± via level 'why' fields),
σ entry added (σ(5040)=19344, σ(5041)=5113
recomputed); R28c text now includes formal
lean_source and all level-step string fields; L4
break-tests re-pinned at 34 (test attestation rebuilt
for 40 declarations; community L4-present = 3
regardless of attestation blockers); anchor prev_*
fields restored by re-staging from the Cycle 22 base
and regenerating once (a second regeneration had
overwritten them — regenerate_chain derives prev
from the current model, so the ONE-regeneration rule
is load-bearing).

## 12. Deviations and honest limits

- WS-B execution completed by coordinator (see §1).
- Generator dot-notation acceptance for
  `hp.irrational_sqrt` (kernel type-check is the
  authority; #print axioms binding unchanged).
- RH L2 is architecture, not a human-readable proof;
  RH L4 is machine re-verification, not human
  comprehension; "human checked" withheld.
- No pixel rendering on this VM; live re-test remains
  the rendering authority.
- FLT/Poincaré admitted Cycle 23 (see §10); coordinator
  schema repairs to WS-J records recorded there.
- Narrow layout at 34 theorems needed a targeted
  per-crossing repair pass after descent stalled at
  f=5 (see §11); the repair is deterministic and
  encoded in graph_layout.

## 13. GEMINI BUILD QUEUE (Jake, 7 Dec 2026 ~12:00am + rhythm ~12:11am)

Working-split change: from the Cycle 23 verdict turn,
Gemini does not only audit — for every flag it raises
it writes the FULL FIX (complete replacement code/text
in the shared Doc), and it builds the next cycle's
content itself (full dossiers, Levels text, proof
steps, sources, feature code). Muse integrates,
verifies, runs guards/Lean/pack/upload/deploy. Gemini
still works only in the Doc and replies only "done".

Rhythm change: after v23, work ships as SMALL
INDEPENDENTLY SHIPPABLE INCREMENTS — each piece gets
its own pack → verdict → upload → CI → deploy. No
more mega-batches. Cycle 23 ships as one piece (the
regeneration ties it together).

Queue (each = one shippable increment, in order):

1. **Cycle 23 verdict + full fixes.** Audit the Cycle
   23 pack; for every flag, write the complete fix
   (file + replacement code/text) in the Doc. Muse
   applies + re-verifies.
2. **RH deepening (build).** Full Level 3 text for
   MN-THM-000032 (worked examples: Robin/Schoenfeld
   arithmetic, zero-count illustrations labelled as
   finite checks), glossary additions for ζ/Dirichlet
   terms, and a "how this proof was checked" explainer
   built from the Sutherland/FRO record.
3. **FLT deepening (build).** Full Level 3 text for
   MN-THM-000033 (Frey curve walkthrough at beginner
   level, modularity explained honestly), glossary
   additions (elliptic curve, modular form, Galois
   representation — plain meanings, model-occurring
   examples only).
4. **Poincaré deepening (build).** Full Level 3 text
   for MN-THM-000034 (Ricci flow intuition, surgery,
   extinction; topological vs smooth in dimension 3
   vs 4), glossary additions (manifold, simply
   connected, homeomorphism, Ricci flow).
5. **Weil gate research (build the dossier).** Track
   the statement-home gate: upstream Mathlib Weil
   definition status; if absent, draft the T20
   extension spec (comparator-checked external
   statements) as complete code for Muse to verify.
   Full Weil admission dossier ready to stage the
   moment the gate passes.
6. **GRH-Dirichlet + Robin (build).** Same
   statement-home work as Weil; Robin exact-Fraction
   L5 check written as complete code (σ(5040)=19344
   breaks, σ(5041)=5113 passes as the worked
   instances).
7. **Batch A admissions (build dossiers, one theorem
   per increment).** PNT → live; Dirichlet AP →
   live; FTC → live; Basel → live; Euler product →
   live; Bertrand → live; Σ1/p → live; Chebyshev →
   live. Each dossier: sources opened, declaration
   at pin, Levels 0–4 text, proof steps, edges, L5
   exact spec with wrong variants.
8. **Navier–Stokes verification-status research.**
   Track the statement-fidelity audit vs Fefferman
   (1)–(11) and the unforced certificate release;
   report only on change.
9. **Next feature builds (best-of-its-kind).** Propose
   AND build: routed inter-cluster bundling for
   35–40+ nodes (complete graph_v2.js code), Learn
   Part 4 (guided first-proof walkthroughs beyond
   √2), contribution-pipeline public channel design.
10. **Batch B/C admissions** in the same one-at-a-time
    rhythm, then the Axiom self-reviewed set as their
    gates pass.

## 14. Fix round — Gemini verdict C1/F9/F2/F1/C3/C2 (7 Dec 2026)

Gemini's Cycle 23 verdict (7 Dec 2026 ~8:35am GMT,
shared Doc) was PASS WITH CHANGES: two blocking fixes
(C1, F9), hardening F2, scoping check F1, minors C3/C2.
Each claim was verified on disk before applying
(evidence labels below). Disk only; nothing uploaded.

### 14.1 Fix C1 (BLOCKING) — RH evidence_ref + T6a binding

VERIFIED pre-fix: MN-PRF-000059 dim3 evidence_ref =
MN-VRF-000032, whose formal_proof_id is MN-FML-000031
(the √p pipeline run); RH's own run is MN-VRF-000042
(formal_proof_id MN-FML-000041). Applied Gemini's
renumbering-loop replacement in
cycle23-work/coordinator/stage_model23.py (RH loop +
identical proof block in the landmark loop): proof
dim3 evidence_ref and ai_verification evidence_ref now
follow VRF renumbering. Tightened T6a in
model/test_model.py: the run's formal_proof_id must be
one of the proof's own formalisations.

Evidence: (a) the tightened T6a run against the
pre-fix model fails exactly MN-PRF-000059 and nothing
else; (b) after re-staging, MN-PRF-000059 dim3
evidence_ref = MN-VRF-000042 and T6a passes naming
formal_proof_id=MN-FML-000041; (c) new break-proof
T6a-1 (breakproofs23.py) points MN-PRF-000049 at
MN-VRF-000042 — T6a fails it by name.

### 14.2 Fix F9 (BLOCKING) — Learn guide parity

VERIFIED pre-fix: _fill_tokens partial-L4 branch named
only "the Riemann Hypothesis (MN-THM-000032)";
EVIDENCE_GUIDE L5 row named Cantor + RH only; deriv
and IsMaxOn glossary entries still "arrives with the
Cycle 23 analysis theorems; not in the current
collection yet" with occurrence "general"; PART1_GRAPH
"Node colours" listed 7 concepts, omitting c-limit
"Limits & convergence"; test_learn_guide.py exited 1
with TypeError (list-valued fields fed to re.sub).

Applied: (a) _fill_tokens replaced in full (Gemini
text; docstring extended by one sentence recording
the fix) — partial-L4 branch now names RH + FLT +
Poincaré with the count derived from l4_present
(build_prototype.py already supplies l4_present).
(b) EVIDENCE_GUIDE L5 row replaced (Gemini text);
"renormalises over 90" verified against
evidence_layers.py (evidence_strength returns
round_half_up(earned / 90 * 100) for not_applicable).
(c) Glossary deriv + IsMaxOn entries replaced
(Gemini text). Example occurrence verified verbatim
in model text BEFORE applying: "∃ c ∈ Set.Ioo a b,
f' c = 0" occurs in MN-THM-000028 formal_statement;
"IsMaxOn f (Set.Icc a b) x" occurs in MN-THM-000031
formal_statement. No deviation needed. (d)
PART1_GRAPH appends "Limits & convergence." after
"Inner products & norms" (c-limit label verified in
model). (e) test_learn_guide.py _flatten_strings
replacement applied verbatim; script now exits 0
(exercise arithmetic OK; its uncovered-symbol probe
is informational — R28c is the guard and passes).

### 14.3 Fix F2 (hardening) — _t8_community_ok

Applied Gemini's tightened version (word-boundary
regex + non-empty source_url). T8 still passes:
RH party "Levent Alpöge (Anthropic)" matches author
surname at a word boundary, source_url present.
Verified directly against the model before rebuild
and in pre-flight (T8 bad: []).

### 14.4 Fix F1 (scoping) — verified already correct, no change

evidence_layers.py derive_layers already scopes the
"no complete human-readable proof exists yet" L2 note
to legacy_id == "riemann-hypothesis" (MN-THM-000032)
alone; FLT and Poincaré receive the distinct
literature-route note ("Structured proof in N steps
following the human-readable literature route…").
Gemini's scoped replacement was therefore NOT
applied — equivalent scoping already present. Per
the fix brief: recorded, nothing changed.

### 14.5 Fix C3 (minor) — test_prototype.py

Duplicate _fml_by_id28 line in R28b deleted; R28d
PASS summary replaced with Gemini's version ("L4
present only for 3 community-certified landmark(s)…",
_l4_on28 verified in scope).

### 14.6 Fix C2 (minor) — Poincaré T3 party normalisation

Staging now normalises duplicate party labels in
landmark sources (FrenzyMath variants → FrenzyMath;
Wikipedia community variants → Wikipedia community).
Before/after (T3 distinct parties): MN-THM-000034
8 → 6 (Bruce Kleiner & John Lott; Deep
Bhattacharjee; FrenzyMath; Mathlib community;
Qin–Liao–Khaitan–Chow; Wikipedia community) — still
≥ 2. MN-THM-000033: 5 parties (its Wikipedia source
MN-SRC-000090 normalised by the same map).

### 14.7 Rebuild + re-verification

Re-staged from the Cycle 22 base with the fixed
stage_model23.py (staging re-validated latest.json
PASS + VerifyClassics SHA + comp-run SHA; Lean
pipeline run files unchanged — C1 is a staging-script
fix, no pipeline re-run needed). One regeneration
from the Cycle 22 base: chain 296 → 422 entries,
cumulative 84ce0d1677aa…, tip 3fa4ad582726…,
model SHA-256
840b59db684db8fa4929c22f1bd140160efc80dcd5ddb3eb0e1af93b5bfb3ac1.

Honest process note: the first re-regeneration ran
against the Cycle 23 anchor still on disk, so the new
anchor's prev_environment_sha256 pointed at the Cycle
23 environment and anchor-history FAILED (1/7). The
anchor was restored to the Cycle 22 base anchor and
the stage + single regeneration redone; anchor
prev-fields now match the Cycle 22 base exactly
(prev_environment, prev_cumulative, prev_tip,
prev_length 296). Model bytes were identical across
the redo (same SHA), so the rebuilt prototype stands.

Prototype v23 rebuilt: 1,599,170 bytes, SHA-256
ea6855ddad49d0c141909c7ca0788e6263444319ca9be8a81bb8da8b7097d2fa
(pre-fix build: 1,599,395 bytes,
1f4df76ca1d5b1660c95d96995233a443b4011778a75d2699353530eb4d980de).
Status bar unchanged: 34 Established · mean depth
5.0 of 6 · mean strength 77/100 (recomputed from
evidence_layers.collection_stats).

PRE-FLIGHT OK: all 7 checks passed (run_all_checks.py
--base-model/--base-anchor = Cycle 22 base). R28c
passes with the new glossary entries (82 model
symbols covered, 139 theorem links resolve, examples
occur, negation intact, exercise arithmetic
recomputed). Break-proofs re-run: 19/19 caught
(baselines R27/R28a–d pass; R28a-1..3, R28b-1..2,
R28c-1..3, R28d-1..2, R27-1, T18b-1, T16-1, and new
T6a-1 cross-proof evidence_ref caught). One
break-proof run was interrupted by a runtime restart
mid-suite; the comp-check script was verified
unmutated (SHA matches pin) and the suite re-run
unbuffered to completion.

### 14.8 Deviations from Gemini's fix text

- F1: not applied (already correctly scoped; §14.4).
- _fill_tokens docstring extended by one sentence
  recording Fix F9; function body is Gemini's text.
- C2 normalisation also touched FLT source
  MN-SRC-000090 ("Wikipedia community (literature
  record)" → "Wikipedia community") via the same map;
  FLT T3 count unchanged at 5 distinct parties.
- Glossary examples: no deviation (both verbatim).

### 14.9 Honest limits

- No live-browser/DOM test on this VM (unchanged
  limit); parent owns the live check after upload.
- WS-E's test_learn_guide.py still prints an
  informational uncovered-symbol list for landmark
  vocabulary (χ, Λ, 𝕊, Γ …) — R28c's guarded scope
  passes; Gemini's Part 3 glossary additions for
  those terms are Cycle 24 build-queue material, not
  part of Fix F9.
- All theorems' human_review_status remains
  "unreviewed"; "human checked" remains held back.

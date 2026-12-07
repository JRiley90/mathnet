# MATHNET Cycle 23 — WS-E Beginner's Guide verification report

**Task:** verify Gemini's Part 3 draft (`cycle22-work/shared-doc-verdict-livefix.txt`
lines 2088–2333) line by line against the app and model; ship corrected content as
`model/learn_guide.py`. Jake's rule: "Dont make any mistakes!"

**Verdict summary:** Gemini's structure and most mathematics are sound, but the draft
contains material errors that would have shipped false statements to beginners:
8 glossary examples attributed to theorems whose text does not contain them, 2 symbols
claimed as used that never occur (∴, ∄/∃! family), a wrong description of the Structured
Proof tab and of Pin-a-Path, an overclaim about L5 exactness/counts, a "glowing cyan"
overclaim, LaTeX `$…$` markup the app cannot render, and ~15 missing symbols learners
actually meet. All are corrected in `learn_guide.py`; the full corrections list is in
`corrections-log.md`. Every "In MATHNET" example in the shipped glossary was
machine-checked to occur verbatim in the cited theorem's learner-visible text
(`test_learn_guide.py`: 0 failures across 121 entries).

**Sources checked:** `model/build_prototype.py` (toolbar, legend, Ask box, Lab banner),
`model/detail_v20.js` (INSPECTOR_TABS, formalHTML, journeyHTML, ancestryHTML),
`model/graph_v2.js` + `graph_wiring.js` (pinPathLayout, clusters, search, keyboard),
`model/query_engine.js` run in Node against data extracted from the v22 HTML
(`ask-node-test.js` / `ask-node-output.txt`), `model/evidence_layers.py`,
`model/mathnet-model-v1.json` (26 theorems), `model/run_comp_checks.py` +
`comp-checks-run.json`, ISO 80000-2 conventions spot-checked on the web
(subset ambiguity, ≡ senses, sup vs max).

---

## 1. Part 1 vs the actual app

### 1.1 Universe Graph

| Draft claim | Verdict | Evidence / shipped wording |
|---|---|---|
| Cyan = Established (Pythagoras, FTA, BW examples) | **Correct examples, overclaimed framing** | Legend: cyan "Established proven result", amber "Under challenge (not counted as Established)", silver "Supporting idea / definition" (build_prototype C20-LEGEND). All three examples are ESTABLISHED in v22 (Node extraction: gate ESTABLISHED, 75/100). Shipped text phrases cyan via the gate (L1+L2+L3, 0 open critical challenges) so it stays true if a challenge opens. |
| Silver = concepts (Prime numbers, Divisibility & parity, Proof by contradiction, Induction, Continuity & completeness, Inner products) | **Nearly correct; labels fixed** | Model has 7 concepts with exact labels: Prime number; Divisibility & parity; Proof by contradiction; Induction; Right angle & area; Continuity & completeness; Inner products & norms. Draft omitted Right angle & area and shortened two labels. Shipped text lists all seven exactly. |
| "Every glowing cyan theorem … inspectable trail" + "We do not host conjectures" | **Overclaim — corrected** | Cyan is gate-dependent (amber exists). The Established collection holds no conjectures, but the Research Lab legitimately holds unrefereed items with falsified/open parts. Shipped: "Nothing unproved is counted as Established" + gate sentence with stats-filled counts. |
| Arrows point from theorem to dependencies; labels depends on/uses/proved by/generalises | **Correct** | Edge direction from=dependent → to=prerequisite; labels from `EDGE_LABEL` + generalises (1 edge) + one "modern telling uses" (primes→c-contra). Labels show on hover/highlight/zoom (legend text). Shipped adds edge-select behaviour (relationship + recorded source). |
| Field clusters collapse/expand; search expands collapsed field | **Correct** | graph_v2 clusterPills/expandFieldsFor; wiring auto-expands on search input and Enter. Concepts never collapse; counter reads "Showing X of N theorems (Y in collapsed clusters)". Cycle 23 adds Collapse all / Expand all (`setAllFieldsCollapsed`) — shipped text includes them. |
| Filters: Field, Proof Technique, Evidence Strength, Formalisation Status, Foundational Depth | **Correct in substance; exact UI wording shipped** | Selects: `filter-field` "All areas" (Number theory, Analysis, Algebra & series, Geometry, Set theory & logic, Combinatorics); `filter-technique` "Any technique" (7 buckets: Contradiction, Induction, Direct / Constructive, Counting / Combinatorial, Modular / Algebraic, Geometric, Diagonalisation); `filter-strength` (Any / ≥60 / ≥75 / ≥90 / Has L5 / Has L4); `filter-formal` (Any / Lean verified / Zero-axiom constructive / Formalisation queued); `filter-depth` (Any / 1 / 2 / 3+). Shipped text enumerates options so beginners recognise the controls. |
| Live search, Enter focuses first visible match | **Correct** | `firstVisibleHit` over `searchTheorems`; typing filters live (non-matches hide, mirror+counter sync). Shipped adds live-filtering and visible-only Enter semantics. |
| Pin proof tree: "isolate its complete vertical dependency tree — concepts at the top, lemmas in the middle, theorem at the bottom" | **Wrong — corrected** | `pinPathLayout` computes longest-path layers over the prerequisite cone: layer 0 = sources (concepts *and* prerequisite-free theorems, e.g. primes), target in the last layer. Middle rows are theorems ordered by longest chain, not "lemmas". UI: toolbar `#pin-tree` (disabled until selection) + Ancestry-tab `data-pin-path` button, both labelled "Pin proof tree"; panel titled "Path to …" with clickable nodes + "Close path". Shipped description matches `pinPathLayout` semantics. Selection cone highlighting (bright=perequisites, pale=dependents, chain banner) is described separately. |
| Keyboard: tab through theorems/pills, Enter inspect/expand, Escape clear | **Correct; refined** | sr-only mirror lists exactly visible nodes + pills; Enter/Space select. Cycle 23 Escape: first Escape exits knockout simulation, second clears selection (graph_v2 Escape semantics). Shipped text says so. |
| Knockout simulator | **Absent from draft; added** | Cycle 23 WS-D code present in graph_v2/detail_v20 ("Simulate removal (what breaks?)", blastRadius). Shipped 1.1 bullet describes it as simulation-only. Coordinator: if knockout wiring slips, delete that one bullet (data list `PART1_GRAPH`). |

### 1.2 The 7-tab inspector

Tab names verified exact from `INSPECTOR_TABS`: Plain English, Structured Proof, Formal,
Evidence, Ancestry, Computation, History. Per-tab verdicts:

1. **Plain English** — draft "what the theorem actually says" is incomplete: tab shows
   the statement box + plain paragraph + Technique / Technique family / Area / Journey
   level table (`plainHTML`). Shipped accordingly.
2. **Structured Proof** — **draft wrong**: it does *not* show alternative routes. The tab
   renders `journeyHTML` only (Levels 0–4 switcher, step-by-step toggle, objectives,
   "Why this step?", misconceptions). Alternatives render on the full proof page
   (`detailAltHTML`, Cycle 23 route cards + side-by-side comparator `routesForCompare`).
   Inspector opens at Level 0, full page at Level 2. Also corrected: "main proof steps
   are Level 2" is false for √2 — Level 1 carries the parity main proof (MN-PRF-000005),
   Level 2 presents the FTA-valuation route (MN-PRF-000006 lineage). Shipped text states
   both facts plainly.
3. **Formal** — draft missing: button text is "Copy Lean statement" (not "Copy Lean");
   links are "View in Lean (pinned source)" · "Mathlib documentation (online)" /
   "Lean core documentation (online)" · "Lean Centre entry"; tab also shows file:line,
   axiom list, verification-boundary sentence, and companion/alternative formalisations
   (`formalHTML`/`formalAltHTML`). All shipped.
4. **Evidence** — draft correct but incomplete: tab also shows Layer Depth k/6, gate
   verdict sentence, L1 source parties + peer-reviewed sub-badge, L4 "Offer independent
   verification" button, L6 counts + "Challenge this proof" button, run history
   (`evidenceTrailHTML`). Shipped.
5. **Ancestry** — draft correct; shipped adds foundational-depth line and Pin proof tree
   button (`ancestryHTML`).
6. **Computation** — draft correct; shipped adds script SHA/run meta and the exact
   honesty line ("it supports the proof, it is not itself a proof").
7. **History** — draft correct; authorship "unknown" is real (sqrt2, sum, rational-root,
   well-ordering, division-algorithm records carry author unknown). Shipped quotes
   "Unknown stays unknown" (historyHTML subheading).

### 1.3 Six evidence layers (vs `evidence_layers.py`)

Weights verified: L1 20, L2 15, L3 25, L4 20, L5 10, L6 10 = 5+5. Draft's L6 "5+5" is
**correct**. Corrections shipped:

- **L1:** draft "at least two independent published or academic sources" → precise rule:
  literature proof present **and** ≥2 distinct source *parties*; peer-reviewed is a
  sub-badge, not a requirement.
- **L2:** precise criteria added (≥2 steps + documented misconceptions + ancestry).
- **L3:** draft "standard axioms only" → precise: subset of {propext, Classical.choice,
  Quot.sound}, latest run PASS, zero sorry. Verified across all 30 formal records:
  subsets occur (FML-000008 [propext, Quot.sound]; FML-000026 [propext]); zero-axiom
  mains: Cantor (FML-000014 []), Well-Ordering (FML-000024 []); Division companion
  FML-000027 [] (main FML-000026 uses propext, so Division is not a zero-axiom main).
- **L4:** draft hardcodes "(0 of 26)" → shipped via `stats` (`l4_absent`/`theorem_count`),
  keeping the required negation sentence verbatim in substance: "this is why we do not
  label the collection “human checked” yet."
- **L5:** draft "Deterministic Python tests checking thousands of concrete instances
  using exact arithmetic" is **false as a universal claim**: checks range from 3 IVT
  functions to 17,683,705 √2 pairs; angle-sum (780 triangles) and one IVT instance use
  labelled floating point (`run_comp_checks.py` honesty contract). Shipped: "stated
  finite ranges — exhaustive where the range is finite … exact arithmetic wherever
  possible; floating-point checks labelled with tolerance." Cantor N/A verified:
  allowlisted sole entry (`L5_NOT_APPLICABLE_ALLOWLIST` MN-THM-000013) with
  renormalised score (65/90→72). Shipped explains renormalisation.
- **L6/gate:** draft omits the gate consequence; shipped adds amber Under-challenge flip.

### 1.4 Journey & Guided Paths

- Level names corrected to exact `LEVEL_NAMES`: Level 0 — Intuition; Level 1 — Informal
  proof; Level 2 — Rigorous proof; Level 3 — Formal statement; Level 4 — Lean code.
  Draft's "high-school / early undergrad" and "formal/research specification" replaced.
  Levels 3–4 are derived from the formal record (`_derive_levels`), never hand-authored —
  shipped says so. All 26 v22 theorems expose levels 0–4 in the app (model stores 0–2).
- Guided Paths verified: MN-GP-000001 The Road to the Irrationality of √2 (5 steps),
  MN-GP-000002 From Peano Axioms to FTA (6 steps), MN-GP-000003 Building the Real Numbers
  (5 steps). "motivating link (not a dependency edge)" label exact (Path C steps 2 and 5
  carry `link: motivates`); Previous step / Next step buttons exact. Shipped prose is
  count-agnostic (Path C may gain an EVT step in Cycle 23; coordinator must not hardcode
  step counts either).

### 1.5 Ask / View in Lean / Research Lab

**Ask examples — all four PASS in Node** (data extracted from v22 HTML: 26 proofs,
7 concepts, 52 edges; full output in `ask-node-output.txt`):

1. "What does the Fundamental Theorem of Arithmetic depend on?" → kind `dependencies`:
   directly Divisibility & parity (uses), Prime number (depends on), Euclid's Lemma
   MN-THM-000006 (depends on); transitively Bézout, Division, Induction, Well-Ordering,
   Proof by contradiction. Citations include MN-DEP-000010/000009/000012.
2. "Which theorems depend on Bézout's Identity?" → kind `dependents`: 4 direct
   (CRT MN-THM-000018, Euclid's Lemma MN-THM-000006, Euler MN-THM-000019, Wilson
   MN-THM-000017); through those Fermat, FTA, Rational Root, √2.
3. "Zero-axiom proofs" → Cantor (Function.cantor_surjective) **and** Well-Ordering
   (Nat.find_spec). Draft did not claim a count; shipped text does not either.
4. "Explain fta at level 0" → Level 0 objectives/steps returned; `matchTheorem("fta")`
   exact legacy-id hit (also "FTA" via norm). FTA Level 0 exists. Controls: unknown
   query returns the exact refusal; Level 3/4 explains work.

Shipped Ask text quotes the exact refusal string. **View in Lean** wording verified
against `formalHTML` (pinned GitHub source vs live docs; Mathlib/Lean-core variants).
**Research Lab:** tab "Research Lab (Unrefereed)", banner "AUTHOR'S RESEARCH PREPRINTS —
NOT HUMAN-REFEREED…", 39 items (`research-preprints.json` item_count 39, build asserts
39) — shipped count via `stats.lab_count`, never hardcoded.

---

## 2. Glossary verification (per-entry verdicts)

Method: for every draft example, grep the cited theorem's learner-visible text
(statements, definitions, proof steps/mistakes, journey levels, guided-path notes;
ancestry/computation/Lean-source checked separately and flagged). Raw hits/misses in
`occurrence-raw.txt`. Shipped module re-verified mechanically: every
`occurrence: "model"` example occurs verbatim (whitespace-normalised) in its cited
theorem — 0 failures. Meanings spot-checked against ISO 80000-2 usage on the web:
⊂ is ISO-designated proper inclusion but widely used for ⊆ (hence MATHNET's ⊆/⊊
discipline is the right call); ≡ senses (congruence / identity / defined-as) confirmed;
sup need not belong to the set, max must (standard; model states it too).

### Draft examples that FAIL occurrence (all fixed in shipped glossary)

| Draft example | Finding | Shipped fix |
|---|---|---|
| ∃! — Division Algorithm | Symbol ∃! occurs **nowhere** in the model. Division states uniqueness with a ∀-clause. | ∃! demoted to general; entry explains MATHNET writes uniqueness out. |
| ∄ — √2 | Symbol ∄ occurs nowhere. | Demoted to general (= ¬∃). |
| ∴ — "used in √2 proof steps" | **False.** ∴ occurs nowhere; MN-PRF-000005 steps end "…√2 is irrational. ∎". | Demoted to general; ∎ entry cites the real ending. |
| ∵ | Occurs nowhere. | Demoted to general. |
| ∏ p_i — FTA | ∏ never occurs in FTA text (formal uses List.prod / primeFactorsList; prose p₁···pᵣ). ∏ occurs in **Euler** (∏rᵢ). | ∏ entry re-cited to Euler MN-THM-000019; new List.prod entry covers FTA. |
| H_n → ∞ — Harmonic | String absent. Model: "partial sums H_N … grow without bound (H_{2^k} ≥ 1 + k/2)". | ∞ entry quotes the real informal statement. |
| x_{n_k} → c — BW | Absent. Model: Filter.Tendsto (x ∘ φ) … (nhds a); prose "x∘φ converges to a point a". | Tendsto/→ entries quote real forms. |
| n = ⌊x⌋ + 1 "in L5 check" — Archimedean | ⌊ occurs nowhere. `run_comp_checks.py` uses `_floor_frac` and writes "floor(x)+1" in words. | ⌊ demoted to general with the floor(x)+1 explanation; ⌈ kept as model (⌈ε⁻¹⌉, MN-PRF-000044). |
| Prime n ↔ (n-1)! ≡ -1 — Wilson (as Lean form) | Informal ≡ form is real, but the formal statement is `(Nat.Prime n ↔ ((Nat.factorial (n - 1) : ZMod n) = -1))` — ZMod equality, declaration `Nat.prime_iff_fac_equiv_neg_one`. No `[ZMOD n]` anywhere. | ↔ entry quotes the formal statement; ≡ entry quotes the informal congruence; ZMod entry explains the bridge. |
| p ∣ a ∨ p ∣ b — Euclid's Lemma | Wrong variables; model: `p ∣ m ∨ p ∣ n`. | Corrected quote. |
| ∀ x : ℝ, ∃ n : ℕ, x < n — Archimedean | Missing parentheses; model: `∀ (x : ℝ), ∃ n : ℕ, x < n`. | Exact quote shipped. |
| ∀ s : Set ℝ — Completeness | Model: `∀ {s : Set ℝ}, …` (implicit binder). | Exact quote; binders entry explains { }. |
| 0 ≤ r < n — Division | That exact string absent from Division records (informal says "r < n"; definitions give "0 ≤ r < \|b\|"). | < entry quotes definitions form. |
| ∑_{i=0}^{n-1} r^i — Geometric Series | Absent; model uses x and Finset.range. | ∑ entry quotes `∑ i ∈ Finset.range n, x ^ i = …`. |
| ∩/⋂ both at BW ("⋂ I_k") | ∩ occurs in IVT/Completeness, not BW; BW has "⋂Iₖ" (no space, subscript ₖ). | Separate ∩ (IVT: ℚ ∩ [1, 2]) and ⋂ (BW) entries. |
| ∪ — Completeness | ∪ (binary) occurs nowhere; only ⋃. | ∪ demoted to general; ⋃ model entry kept. |
| ∠, △, ⊥, ∥ — Pythagoras/Angle-sum | None occur in learner text (∠ only in a non-rendered line note). Model uses words + EuclideanGeometry.angle/Real.pi. | All four demoted to general with MATHNET's actual forms named; dist entry added. |
| ℂ "noted alongside ℝ" | ℂ occurs nowhere, including Lean source. Cauchy–Schwarz admitted over ℝ; companion uses 𝕜 (RCLike). | ℂ demoted to general; 𝕜 entry added. |
| ↦ "across Analysis" | ↦ occurs once: CRT `x ↦ (x mod m, x mod n)`. | Re-cited to CRT MN-THM-000018 as model. |
| \|⟨x, y⟩\| ≤ ‖x‖ · ‖y‖ | Model informal: \|⟨u, v⟩\| ≤ ‖u‖·‖v‖ (u,v; no spaces around ·). x,y form occurs in levels. | Informal quote shipped; entry warns ⟨⟩ also builds Lean pairs. |
| ¬Function.Surjective (no space) | Model: `¬ Function.Surjective f`. | Exact quote. |
| □, Q.E.D. "closes every proof" | Neither occurs; ∎ closes proofs (73 occurrences). | □/Q.E.D. demoted to general; ∎ model entry. |

### Known suspects from the brief — all resolved

- **K ⊊ M** — **HIT**: Completeness Level 2, "if K ∈ 𝒟 with K < M (K ⊊ M)". Kept.
- **M = ⋃_{L∈X} L** — **HIT** (Levels 1–2 + MN-PRF-000043). Kept.
- **⋂ I_k** — HIT as "⋂Iₖ contains a point c" (BW Level 2). Kept with exact form.
- **|r' − r| < n** — HIT as "|r'−r| < n" (MN-PRF-000041 step 3 + Level 1). Kept.
- **0 ∉ S** — HIT (Well-Ordering plain: "Then 0 ∉ S…"; proof: "n ∉ S"). Kept
  (shipped ∉ example uses √2 ∉ ℚ; 0 ∉ S verified in report).
- **{x ∈ ℚ : x² ≤ 2}** — HIT (Completeness plain). Kept.
- **√2 ≈ 1.414** — HIT (Completeness Level 0). Kept.
- **ZMod (m * n) ≃+* ZMod m × ZMod n** — HIT verbatim (CRT formal). Kept; ≃+* now
  explained (draft left it unexplained).
- **f : α → Set α** — HIT verbatim (Cantor formal). Kept.
- **1/n < ε** — HIT (Archimedean Level 1). Kept.
- **x ∘ φ** — HIT. Kept. **IsLUB s x** — HIT. Kept.
- **a ∈ M∖K** — HIT (no spaces). Kept exact.
- **S = ∅** — HIT (Well-Ordering Level 2). Kept.
- **φ(10) = 4** — HIT (Euler plain/definitions). Kept.
- **gcd(0,0) = 0** — correct in Mathlib (Nat.gcd 0 0 = 0); shipped with that scope.

### Draft omissions added (symbols learners meet but draft never explains)

≢, ⊄, ∫ (+ln), Σ vs ∑, ⇒ (distinct from ⟹), ≃+*, ≅, [MOD n], P(A)/Set α, f '' S,
closure, 𝒟, 𝕜, Type*/binders, :=, =>/fun, List.prod/Perm, Fintype.card, Nat.Prime/
Nat.find, Function.Surjective, Tendsto/nhds/𝓝, BddAbove/Nonempty, ContinuousOn,
StrictMono, Summable, Irrational, dist, (n choose k), ±, °, ′ (x′ vs f′), θ/cos, γ,
α/β variable discipline, sub/superscript systems, …, ✓, ½, {x | P(x)} bar form,
max/min vs sup/inf with model examples, deriv/IsMaxOn (Cycle 23). Glossary grew
from ~55 draft entries to 121 verified entries.

### Meaning checks (contested items)

- **⊂ vs ⊆:** draft's convention note was directionally right; shipped states ISO
  designates ⊂ as proper, Lean ⊂ is proper, many texts use ⊂ for ⊆ — MATHNET avoids
  bare ⊂. Verified by web search (ISO 80000-2 items 2-6.7/2-6.8).
- **≡:** three senses confirmed (modular congruence since Gauss 1801; identity;
  defined-as). Shipped leads with congruence + "(mod n) tag" rule.
- **∃!:** standard unique-existence; MATHNET absence verified by exhaustive grep.
- **ZMod:** remainders {0,…,n−1}; equality in ZMod n = congruence. Wilson/CRT forms
  quoted exactly.
- **sup vs max:** sup = least upper bound (need not belong); max must belong.
  Model agrees ("sup{x : x < 2} = 2 ∉ S", MN-PRF-000043 mistakes; finite-set
  sup==max in L5 detail). Shipped entry teaches the (0,1) distinction via BW closure.
- **0 ∈ ℕ:** Lean/Mathlib/MATHNET include 0. Shipped with the "say 0 < n when
  positivity matters" rule.
- **|x| dual use:** absolute value vs cardinality both occur (|r'−r|, |β| < |α|);
  shipped entry separates them. Draft's "|r' - r|" spaced form corrected.
- **φ double use:** totient φ(n) vs BW index map φ — draft missed the clash; shipped
  entry warns explicitly. Same for → (three uses), ⟨⟩ (inner product vs pair), ′
  (another value vs derivative).

---

## 3. Symbol coverage

See `symbol-coverage.md`. Headline: 100 distinct non-ASCII characters in primary scope;
94 covered by glossary keys/`also_covers`, 6 allowlisted punctuation, 0 uncovered.
Lean-source scope adds only 𝕜 (covered). Cycle 23 anticipatory entries (deriv, f′,
Set.Ioo, IsMaxOn/IsMinOn, 𝓝) shipped as general/Cycle-23 so R28c has keys ready;
coordinator must still re-run coverage on the final model.

---

## 4. Techniques, walkthrough, mistakes, exercises

### Techniques (each "See it in MATHNET" read against the proof record)

1. **Direct** — AM–GM MN-PRF-000025 step 1 "(√a − √b)² ≥ 0" ✓. Geom-sum MN-PRF-000018
   multiplies by **x** (draft said r) and subtracts ✓ after variable fix; division
   justified by x ≠ 1 ✓.
2. **Contradiction** — √2 MN-PRF-000005 ✓; Archimedean MN-PRF-000045 sup-trap ✓;
   Primes: main MN-PRF-000001 is **construction**, contradiction is variant
   MN-PRF-000004. Draft implied contradiction is the primes proof — shipped qualifies.
3. **Induction** — Sum MN-PRF-000007 ✓ (base n = 1); Binomial main MN-PRF-000020
   Pascal induction ✓; Well-Ordering MN-PRF-000039 strong induction by contradiction ✓.
4. **Constructive** — CRT MN-PRF-000031 x = a·vn + b·um ✓; Completeness MN-PRF-000043
   union of cuts ✓.
5. **Counting** — Pigeonhole MN-PRF-000019 (contradiction-counting) ✓; Binomial
   counting route MN-PRF-000022 ✓ (independent route, correctly labelled).
6. **Extremal** — Division MN-PRF-000041 least remainder ✓. FTA: main MN-PRF-000013 is
   Gauss cancellation contradiction; extremal forms live in Level 1 (smallest
   counterexample) and Level 2 (least unfactorable m). Shipped wording attributes
   precisely instead of calling the main proof "minimal counterexample" (the
   TECHNIQUE_BUCKET comment uses that shorthand; the proof text does not).
7. **Diagonalisation** — Cantor MN-PRF-000021 ✓; zero axioms verified
   (FML-000014 axioms_used []). Kept.

### √2 walkthrough vs MN-PRF-000005

Model main proof (p/q, 5 steps) asserts lowest terms ("fully cancelled down") and
parity ("p² is even, which forces p itself to be even") without proving either lemma;
Level 1 proves the parity lemma explicitly and asserts reduced form ("Every positive
rational has a reduced form"). Shipped walkthrough mirrors Level 1 (a/b), proves the
parity lemma by odd-square algebra + contrapositive, and supplies the missing
lowest-terms justification as a labelled expansion: cancellation terminates because
the denominator strictly decreases through positive integers (Well-Ordering
MN-THM-000022). That justification is mathematically sound and does not attribute to
the model a proof it does not give — the "model note" says exactly what was expanded.
Algebra rechecked: (2k+1)² = 4k²+4k+1 = 2(2k²+2k)+1 ✓; (2m)²=2b² ⇒ b²=2m² ✓.

### Mistakes & exercises (all recomputed)

- n²+n+41 prime for n=0..39: **verified computationally** (trial division, all 40
  prime); n=40: 1681 = 41² ✓. Draft claim stands.
- Exercise 2: 47 = 6·7+5 ✓; (6,11) violates r<6 ✓.
- Exercise 4: 3,5,7 prime; 9=3·3 smallest odd composite >2 ✓.
- Exercise 5: 3 socks ✓ (2 could split 1–1).
- Exercise 1: flaw is cancelling (a−b)=0 ✓; Exercise 3 parity algebra ✓.
- Mistake 2 (circular well-ordering): model MN-PRF-000039 mistakes text itself warns
  of this circularity ✓ — shipped cites it.
- Mistake 5 (n=n+1 ⇒ n+1=n+2): step valid, base absent ✓ sound.
- Fermat anatomy counterchecks: 2^14 mod 15 = 4; (2p)^(p−1) mod p = 0 ✓ hypotheses
  fail ⇒ no promise, correctly stated.

### Truth-bar

- "human checked" appears exactly once in rendered output, inside the required
  negation ("this is why we do not label the collection “human checked” yet").
  No affirmative claim. (Renderer fallback without stats also negates.)
- No NQE / Theorem 8.7 / Jensen-stability tokens in module or render (grepped).
- Conjecture "billions of examples" → "supported by examples or computation".
  The Part 3 "first billion numbers" line is retained as an explicit hypothetical
  ("Even checking a claim for the first billion numbers never proves…"), not a
  factual claim about any conjecture.
- No hardcoded 26/31/39 counts in prose (grepped; sole "39" is the exercise range
  n=0..39). All counts flow through `stats`.
- Draft LaTeX `$…$` removed throughout: the app renders Unicode maths in
  `<span class='math'>`/plain text with no MathJax; `$a^{p-1}$` would have shown
  literally. All shipped maths uses model Unicode forms (a^(p−1), xⁿ, subscripts).

---

## 5. Files produced & coordinator handoff

- `model/learn_guide.py` — content + `render_learn_html(link_fn, stats)` (121 glossary
  entries, structural terms, Fermat anatomy, 7 techniques, √2 walkthrough, 5 mistakes,
  5 exercises, Part 1 data). Pure data/render, no I/O.
- `cycle23-work/ws-e/verification-report.md` (this file),
  `symbol-coverage.md`, `corrections-log.md`, `ask-node-test.js` +
  `ask-node-output.txt`, `test_learn_guide.py` + `test-output.txt`,
  `occurrence-raw.txt`, `symbol-raw.txt`, `coverage-table.md`.

**Coordinator wiring needed:** (1) Learn tab/section shell + `data-learn-goto` delegated
handler → openDetail; pass `link_fn` accordingly (default button already matches the
convention). (2) Pass `stats={theorem_count, l4_absent, lab_count, established_count}`
derived from the final model/evidence (never literals). (3) R28c: re-run coverage on
the final Cycle 23 model against `glossary_keys()` ∪ `COVERAGE_ALLOWLIST`; re-run the
occurrence check (`test_learn_guide.py` logic) after admissions land — new theorems
must not invalidate quoted examples, and any example citing a renumbered record must be
re-pointed. (4) Theorem-link guard: every `data-learn-goto` id in rendered HTML must
resolve (verified for v22: 26/26 resolve). (5) CSS: renderer reuses `.block`,
`.sub-block`, `.prose`, `.evidence`, `.formal`, `.flabel`, `.tl-link`; new classes
needing styles: `.learn-nav`, `.learn-tabs`, `.learn-layers`, `.learn-glossary`,
`.learn-terms`, `.learn-see`, `.learn-note`, `.learn-read`, `.learn-why`,
`.learn-answer` (details/summary). (6) If knockout/comparator wiring changes, adjust
the two Part 1 bullets that name them.

**Remaining risks:** Path C EVT step (prose is count-agnostic; re-check path titles if
renamed); Wave 4 statements may introduce symbols beyond the anticipatory set (R28c
re-run is mandatory); √p admission (#27) will make "√p irrational for prime p" a model
fact — the √ entry stays correct, but the coordinator may add a √p example then;
L4 sentence flips automatically via stats when attestations land.

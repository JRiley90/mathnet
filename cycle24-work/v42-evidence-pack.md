# MATHNET v42 — evidence pack (build verification only)

Generated: 2026-12-21T08:53:18.052499+00:00 UTC. Cost: £0. No publish, no push, no Gemini in this verification leg.

## Verdict

**v42 build verified locally. Not published/pushed in this leg.** Fresh full preflight 7/7 PASS, rebuild ×2 byte-identical, local HTTP 200 for shell + all 12 v42 assets, counts 87 Established / 94 Research Lab / 25 Breakthroughs / 81 Facts / 5,000 Mathlib Index, sabotage 30/30 re-run PASS. Real-browser/Jake-phone 390px confirmation was not available in this environment (see §7) and remains owed before any claim that it works on Jake's phone.

## 1. Exact identity (unchanged)

- Shell: `model/generated-prototype-v42.html`
- Size: **2,030,874 bytes**
- SHA-256: `5450b362d2a73b77dee26449eb51564f9940fc67b6eefefa7f22d83ad62b1356`
- Build marker: `v42-82434c901911` (2 occurrences: `<meta name="mathnet-build">` + footer `Build:` line; marker is a deterministic short SHA over build inputs, `model/build_prototype.py` RSI-14 block)
- Identity re-checked at start of this leg and again after preflight/rebuilds/HTTP: size, SHA and marker unchanged throughout. Committed shell mtime untouched by skip-suite rebuilds (they write `.tmp` only).
- Model: `model/mathnet-model-v1.json` 2,863,450B SHA-256 `05e970253c1051867300904ab6ce2c6a9efbc611d429a4e4cad2a2641520a927`
- Chain anchor: `model/chain-anchor.json` 1,586B; chain_length 975 (prev 765), tip `3fa4ad582726901a1dc63de2bbc615feabe8046c4be309fcdba7681490c43956`, cumulative `48e7c02aac150c5ea782231aaaddbdffce9f432dbd1fbc9e195d33ebd3a2e523`, anchored 2026-12-21T05:05:19.889386+00:00, reason: v42 admission: Established 64-87 (world 24), Lab RL-060..094 (Grokking 3.56-3.90); VerifyClassics v42 statements
- Latest Lean run (footer/R9): PASS, `run-20261221T042930983270Z.json`, finished 2026-12-21T04:29:30.983074+00:00 (from `lean-test/runs/latest.json`, verified by R9 + committed-HTML freshness).

Counts: **87 Established / 94 Research Lab / 25 Breakthroughs / 81 Facts / 5,000 Mathlib Index (Tier I) / 87 figures**. Model collections: theorems 87, proofs 122, formal_proofs 108, verification_runs 109, sources 223, dependencies 190, contributors 111, concepts 13, pathways 4, guided_paths 3.

## 2. Added: 24 world theorems (Established 63 → 87, MN-THM-000064..000087)

Source pack: `cycle24-work/v42-world-pack/world-24.json` (24 entries). Titles scoped to the exact Lean declaration; where the classical theorem is broader the record says so. Each entry: ≥2 sources from distinct parties; declaration/module/line verified in pinned Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`; axioms within {propext, Classical.choice, Quot.sound}, no sorryAx (pack source_note + probe `#check` types in `cycle24-work/v42-staging/probe24.out`, consumed by `apply_v42.py`). One new concept node added: `c-probability` (Bayes/Markov/Chebyshev).

| ID | Legacy ID | Title | Lean declaration |
|---|---|---|---|
| MN-THM-000064 | jensen-inequality | Jensen's Inequality (finite weighted, convex) | `ConvexOn.map_sum_le` |
| MN-THM-000065 | holder-inequality | Hölder's Inequality (finite sums, real) | `Real.inner_le_Lp_mul_Lq` |
| MN-THM-000066 | minkowski-inequality | Minkowski Inequality (finite ℓ^p sums, p ≥ 1) | `Real.Lp_add_le` |
| MN-THM-000067 | bessel-inequality | Bessel's Inequality (finite orthonormal family) | `Orthonormal.sum_inner_products_le` |
| MN-THM-000068 | spectral-theorem-hermitian | Spectral Theorem for Hermitian Matrices (unitary diagonalisation) | `Matrix.IsHermitian.spectral_theorem` |
| MN-THM-000069 | halls-marriage-theorem | Hall's Marriage Theorem (distinct representatives) | `Finset.all_card_le_biUnion_card_iff_exists_injective` |
| MN-THM-000070 | inclusion-exclusion | Inclusion–Exclusion Principle (finite union cardinality) | `Finset.inclusion_exclusion_card_biUnion` |
| MN-THM-000071 | mobius-inversion | Möbius Inversion (divisor sums) | `ArithmeticFunction.sum_eq_iff_sum_mul_moebius_eq` |
| MN-THM-000072 | handshaking-lemma | Handshaking Lemma (degree sum of a finite graph) | `SimpleGraph.sum_degrees_eq_twice_card_edges` |
| MN-THM-000073 | youngs-inequality-products | Young's Inequality for Products | `Real.young_inequality_of_nonneg` |
| MN-THM-000074 | law-of-cosines | Law of Cosines (Euclidean triangle) | `EuclideanGeometry.law_cos` |
| MN-THM-000075 | gauss-lemma-primitive-product | Gauss's Lemma (product of primitive polynomials) | `Polynomial.IsPrimitive.mul` |
| MN-THM-000076 | determinant-multiplicativity | Determinant Multiplicativity: det(M × N) = det M × det N | `Matrix.det_mul` |
| MN-THM-000077 | de-moivre-theorem | De Moivre's Theorem (natural power, complex angle) | `Complex.cos_add_sin_mul_I_pow` |
| MN-THM-000078 | bayes-theorem | Bayes' Theorem (conditional probability, finite measure) | `ProbabilityTheory.cond_eq_inv_mul_cond_mul` |
| MN-THM-000079 | markov-inequality | Markov's Inequality (nonnegative integrable, measure form) | `MeasureTheory.mul_meas_ge_le_integral_of_nonneg` |
| MN-THM-000080 | chebyshev-inequality | Chebyshev's Inequality (variance bound) | `ProbabilityTheory.meas_ge_le_variance_div_sq` |
| MN-THM-000081 | liouville-theorem-complex | Liouville's Theorem (bounded differentiable, complex) | `Differentiable.apply_eq_apply_of_bounded` |
| MN-THM-000082 | eisenstein-criterion | Eisenstein's Criterion (prime ideal, primitive polynomial) | `Polynomial.irreducible_of_eisenstein_criterion` |
| MN-THM-000083 | vieta-formulas | Vieta's Formulas (coefficients and roots, full root count) | `Polynomial.coeff_eq_esymm_roots_of_card` |
| MN-THM-000084 | orbit-stabilizer | Orbit–Stabilizer Theorem (finite group action) | `MulAction.card_orbit_mul_card_stabilizer_eq_card_group` |
| MN-THM-000085 | burnside-lemma | Burnside's Lemma (orbit counting, sum form) | `MulAction.sum_card_fixedBy_eq_card_orbits_mul_card_group` |
| MN-THM-000086 | sylow-first-existence | Sylow's First Theorem (existence of p-subgroups) | `Sylow.exists_subgroup_card_pow_prime` |
| MN-THM-000087 | abel-summation | Abel Summation (summation by parts, finite range) | `Finset.sum_range_by_parts` |

Classical Jensen's inequality (MN-THM-000064, `ConvexOn.map_sum_le`) is admitted as a world theorem. That is distinct from the quarantined Jensen-stability material (§4); quarantine guards explicitly allow Jensen's inequality while banning the stability/8.7 forms (sabotage case `sabotage-0` + allowed-forms case PASS).

## 3. Added: 35 Research Lab records (Lab 59 → 94, RL-060..RL-094 = Grokking Theorems 3.56–3.90)

Source pack: `cycle24-work/v42-lab-pack/lab-356-390.json` (35 records, Figures 65–99 in paper numbering). Honesty labels on all 35, verified in shipped `model/research-preprints.json`: `hand_proof_in_paper: true` (35/35), `lean_bundle: "none"` (35/35 — no Lean formalisation claimed), `human_refereed: false` (35/35). Lab overall: 94 items, 0 human-refereed, lean_bundle none 82 / compiled 11 / present_not_compiled 1 (pre-existing bundles only; none of the new 35). Theorems-with-proof only; paper-reported measured values are context in `empirical_checks`, never part of a proof. R52 pins RL-060..094 hand-proof-only and SVG bounds; R17/R50 pin segregation + counts.

| Lab ID | Paper ref | Title |
|---|---|---|
| RL-060 | Theorem 3.56 | Parallel Relay Dimension Bound and Direct-Supervision Context-Expulsion Trade-Off |
| RL-061 | Theorem 3.57 | Commutative vs Non-Commutative Input-Order Equivariance Obstruction |
| RL-062 | Theorem 3.58 | Single-Token vs Relational TFI Spectral-Coupling Necessity |
| RL-063 | Theorem 3.59 | Hysteresis Invariant Manifold in Two-Channel Regularized Gradient Flow |
| RL-064 | Theorem 3.60 | Depth-3 Skip-Connection Context-Rescue Bound |
| RL-065 | Theorem 3.61 | Exact 2m-Dimensional Fourier Plane Rank Law |
| RL-066 | Theorem 3.62 | Exact DAS Collapse-Before-c-Expulsion Inequality |
| RL-067 | Theorem 3.63 | Non-Monotone Accuracy Valley Under Multi-Objective Basin Competition |
| RL-068 | Theorem 3.64 | Composed-Sum Non-Identifiability and Cross-Context Zero-Transfer Law |
| RL-069 | Theorem 3.65 | Exact Parseval Transfer Identity for Strided Diagonal-Shift Averaging |
| RL-070 | Theorem 3.66 | Residual Accumulation Valley Inequality |
| RL-071 | Theorem 3.67 | Arity-k Bottleneck Contraction Under Symmetric Compositional Folding |
| RL-072 | Theorem 3.68 | Orthogonal Causal-Decodability Double-Dissociation Bound |
| RL-073 | Theorem 3.69 | Minimal Depth-2 Serial Composition for Non-Commutative Modular Polynomials |
| RL-074 | Theorem 3.70 | Attention-Tied Task-Frequency Interference Onset Bound |
| RL-075 | Theorem 3.71 | Prime-Invariance of Minimal Character-Plane Representation |
| RL-076 | Theorem 3.72 | Exact Cross-Domain Non-Modular Boundary of Task-Frequency Interference |
| RL-077 | Theorem 3.73 | Commutative Input-Order Symmetrization and Exact Zero Flip-Cost Identity |
| RL-078 | Theorem 3.74 | General-Prime Quadratic-Residue Sign-Twin Multiplicity and Expected Wrong-QR Ceiling |
| RL-079 | Theorem 3.75 | Exact Cross-Context Sum-Fibre Uniqueness and Linear-Probe Decodability Trade-Off |
| RL-080 | Theorem 3.76 | Skip-Assisted Context Rescue Bound at Depth L≥3 |
| RL-081 | Theorem 3.77 | Depth-1 Non-Commutative Bilinear Rank Obstruction |
| RL-082 | Theorem 3.78 | Graded Supervision-Weight Collapse Monotonicity Bound |
| RL-083 | Theorem 3.79 | Exact Capacity-Cutoff and Adaptive Mode-Pruning Bound at the Pigeonhole Boundary |
| RL-084 | Theorem 3.80 | Exact Residual-Norm Conservation Under Orthogonal Complement Projections |
| RL-085 | Theorem 3.81 | Exact Circulant Margin Lower Bound Under Odd-Harmonic Anti-Periodicity |
| RL-086 | Theorem 3.82 | Exact Non-Monotone Dirichlet Resonance Ratio Bound |
| RL-087 | Theorem 3.83 | Gauge-Divergent Frequency-Set Jaccard Concentration Bound |
| RL-088 | Theorem 3.84 | Minimal Depth-3 Skip-Rescue Residual Additivity Bound |
| RL-089 | Theorem 3.85 | Order-Head Band Concentration and Spearman Rank-Shift Bound |
| RL-090 | Theorem 3.86 | Sign-Aware Conditional Monitor Noncentrality Scaling |
| RL-091 | Theorem 3.87 | Exact Exchangeable Sign-Twin Symmetry and Zero-Slope Mean Identity |
| RL-092 | Theorem 3.88 | Exact Zero-Sum Residue Cancellation Under Complete Diagonal Orbits |
| RL-093 | Theorem 3.89 | Circulant-Bias Frobenius Orthogonality Bound |
| RL-094 | Theorem 3.90 | Exact Zero-Leakage Row-Subspace Projection Invariance |

## 4. Held out (not in v42)

- **NQE Theorems 8.1 / 8.5 / 8.6 — held pending ruling.** Not admitted to Established or Lab in v42 (`apply_v42.py` header: "Held out: NQE 8.1/8.5/8.6 pending ruling"). No ruling was made in this verification leg; they stay out until Jake/Gemini ruling.
- **Theorem 8.7 — quarantined.** Not in model, shell, islands or assets. Quarantine regexes (all 0 in shell+islands+facts+figures blob, HTTP check §6, and R2/T7 in preflight): `\bNQE\b`, `Theorem\s+8\.7\b`, `Jensen\s+stability`, `Theorem\s+8(?!\.\d|\d)`, `Nonlinear\s+Quantum\s+Extensions`, `\bThm\.?\s*8\.7\b`.
- **Measured-only sections — held out.** No measured-only Grokking section admitted as a Lab record (lab pack exclusions + README); measured values inside admitted records are labelled context only.
- Breakthroughs (25), Facts (81) and Mathlib Index (5,000, Tier I, `audited: false`, excluded from Established counts) unchanged in count from v41.

## 5. Architecture: external lazy islands

v42 shell is 2,030,874B (v41 shell was 2,449,978B) despite +24 Established and +35 Lab, because the six view islands are now **external lazy assets** instead of inline: `island-lab/ai/learn/lean/journey/contribute-v42.json` (each a JSON string of HTML, fetched on first mount; R40 asserts sections empty in shell, islands external, anchors resolve over DOM+islands). Also external lazy: `ai-facts-v42.json` (81, R33), `figures-v42.json` (87), Mathlib Index `mathlib-bridge-v42.json.gz` (gzip, DecompressionStream with raw-JSON fallback; R53) + manifest + third-party notices. Shell ceilings: total 2,030,874B ≤ 2,450,000B and critical-path 2,030,874B ≤ 2,150,000B (R40, two methods agree); R35 weight budget 2,600,000B, headroom 569,126B. MOUNT_EXPECT: explore .card 87, lab .lab-card 94, ai .ai-card 25, learn [id^=learn-part] 3, lean .term 4, journey .guided-path 3, contribute .contrib-card 4. String interning: 1,127 strings / 3,532 refs (R51).

Deploy consequence: the shell alone is **not** the whole app any more — all 12 v42 assets in §9 must deploy alongside it under `assets/`, or Lab/AI/Learn/Lean/Journey/Contribute/Facts/Figures/Index views will fail to load. Sabotage proves missing/corrupt/truncated island assets are caught by guard logic, but a deploy that omits them would still ship broken views; deploy list §9 is exact.

## 6. Gates run fresh in this leg

### 6.1 Identity
Size/SHA/marker matched the handed-over identity exactly at start (2,030,874B / `5450b362…b1356` / `v42-82434c901911` ×2) and after every step.

### 6.2 Full preflight (fresh, to completion)

Command:
```
python3 run_all_checks.py \
  --base-model cycle24-work/v42-staging/backup/model/mathnet-model-v1.json \
  --base-anchor cycle24-work/v42-staging/backup/model/chain-anchor.json
```
Base pair is the pre-v42 backup (63 theorems, chain 765), which matches the current anchor's prev_chain_length/prev cumulative — anchor-history continuity is therefore checked against the true predecessor, not a stale cycle base. Log: `cycle24-work/v42-staging/preflight-final.log` (3,593 lines, 428,887B). Exit 0, **PRE-FLIGHT OK: all 7 checks passed**:

| Step | Result |
|---|---|
| model suite (T1-T19) | PASS |
| pipeline unit suite | PASS |
| generated-HTML suite (R0-R35) | PASS |
| committed HTML freshness | PASS |
| model query | PASS |
| chain verify-only | PASS |
| anchor history | PASS |

Launch-quiet load1=2.59 cores=4; mid-run watchdog clean on every step (max load1 5.21 in generated-HTML step, threshold 12). Key lines: R35 0 pageerrors, settle 687ms/firstPaint 291ms/tab 73ms/detail 328ms/frame 4.3ms; R40 perf medians-of-3 parse 38ms/eval 125ms/firstPaint 232ms/settle 620ms/tabSwitchMax 63ms/search 12ms/detailOpenMax 278ms/frameAvg 4.47ms; R50 Lab94/Established87/figures 87/87; R52 RL-060..094 hand-proof only; R53 Index 5,000 sabotage 13/13; committed freshness rebuild SHA = committed SHA; chain 975 entries verify; anchor history 765→975, no count decreased. 2,802 PASS lines, 0 FAIL lines in the log. (Previous builder's `preflight.log` died mid-run in the restart drain after step 2/into step 3; this fresh run supersedes it.) Build gate of record remains `cycle24-work/v42-staging/build4.log`: ALL CHECKS PASS, SHIPPED generated-prototype-v42.html.

### 6.3 Deterministic rebuild ×2

`MATHNET_SKIP_SUITE=1 python3 model/build_prototype.py` twice (byte-only mode: writes `.tmp`, committed shell untouched; logs `rebuild1.log`/`rebuild2.log`, identical). Results: rebuild1 SHA = rebuild2 SHA = committed SHA = `5450b362d2a73b77dee26449eb51564f9940fc67b6eefefa7f22d83ad62b1356`; `cmp` rebuild1↔rebuild2 identical, rebuild2↔committed identical; all 12 asset SHAs unchanged after each rebuild (`assets-before-rebuild.sha256` vs `assets-after-rebuild1/2.sha256`, diff empty). Caveat: build contains a proof-of-the-day pill derived from UTC day-of-year, so byte-identity is proven for same-UTC-day rebuilds; a rebuild on a different UTC day may legitimately differ in that pill (and the input-hash marker would not move, since inputs are unchanged). Preflight step 4 (committed freshness) is a third same-day byte-identical rebuild.

### 6.4 Local HTTP serve

Served `model/` on 127.0.0.1 (ephemeral port), fetched shell + all 12 v42 assets: **13/13 HTTP 200**, every body byte-identical to disk (SHA match), correct content types. Counts verified in served bytes: marker ×2; 87 unique MN-THM IDs + `<b>87</b> Established Proven Results` in shell; island-lab lab-card 94; island-ai ai-card 25 (Breakthroughs); island-learn id=learn-part 3; island-lean class=term 4; island-journey guided-path 3; island-contribute contrib-card 4; ai-facts 81; figures 87; Mathlib bridge count field 5,000 / entries 5,000 / audited false / tier I; gz decompresses byte-identical to raw JSON; manifest SHA + gz SHA match served bytes; quarantine regexes all 0 across shell+assets. Log: `cycle24-work/v42-staging/http-check.log` — HTTP CHECK: ALL PASS. (First run of my checker false-failed learn count 6 vs 3 by counting href+id substrings; corrected to `id="learn-part` = 3 and re-ran PASS. Checker bug, not a product fault; no product file changed.)

### 6.5 Sabotage

Re-ran `cycle24-work/v42-staging/sabotage_v42.py` fresh: **30 pass, 0 fail**, log `sabotage-final.log` byte-identical to handed-over `sabotage.log`. Covers quarantine injections (6 forms caught, Jensen's inequality + Theorem 8.3/81 allowed), duplicate legacy_id, count drift Lab/figures/Established, missing/corrupt/truncated islands (lab/ai/lean/learn), shell ceiling breach, islands-not-inline.

## 7. 390px phone probe

No real-browser tooling exists in this repo/environment for a 390px rendered probe: no Chromium/Chrome binary, no Playwright/Puppeteer (`import playwright` absent). What the repo does have was exercised via the fresh preflight: R16 narrow portrait layout (350px render width = 390px phone minus padding; zero hard geometry violations, titles ≥11px, aspect-fit stage, scroll pass-through); R35 sticky/scroll-margin geometry at 390/641/767 phone band edges + 390×480 rain-capture gate + node harness execution with **0 pageerrors / 0 console errors** (load-no-pageerror/load-no-console-error in `model/test_load_time.js`, every card/chip/link/filter/Ask/deep-link exercised); R37 bottom-bar geometry (4×48px + 72px clearance); R43 scroll-reachability occlusion invariants. Static overflow audit of shipped shell: viewport `width=device-width, initial-scale=1, viewport-fit=cover`; only fixed width >390px is detail panel `width:600px;max-width:92vw` (capped); min-width 768/1024 occurrences are media queries, not element widths; overflow-x:auto on 4 scrollable strips; box-sizing border-box present. No genuine overflow fault found. **Limit, stated plainly: this is not a rendered 390px browser check and not Jake's phone. Per standing lesson (probes ≠ Jake's phone), phone confirmation remains owed after any deploy; do not claim phone-pass from this pack.**

## 8. Assets manifest (SHA-256 / sizes)

| File | Bytes | SHA-256 |
|---|---:|---|
| `model/generated-prototype-v42.html` | 2,030,874 | `5450b362d2a73b77dee26449eb51564f9940fc67b6eefefa7f22d83ad62b1356` |
| `model/assets/ai-facts-v42.json` | 172,731 | `77419291539e3c13fd86f5608f4eb2a3fdc2ba655c7a4bd0bc1e607c338f9cc8` |
| `model/assets/figures-v42.json` | 136,583 | `025a2c8bcd747bb0c7222aeac2cf3b17a49f3426f5178537348bfde8afffc47b` |
| `model/assets/island-ai-v42.json` | 90,613 | `690f57e15fdf80004341e2c3b6a4c4af06346ec7b8136f85f12b865fecc52881` |
| `model/assets/island-contribute-v42.json` | 6,313 | `a82f5887f6361eb737fcc38ca2b1f8321249fd6c5ed83ec7b3ca362492e91093` |
| `model/assets/island-journey-v42.json` | 15,460 | `63287f335f08200741b48786f9934cec08af4e4e1d0d500a325c79cb13a1bc8d` |
| `model/assets/island-lab-v42.json` | 438,993 | `c6d47b1ebc1856c2740a34129a950a9235766ab6077b82d40b8714b642e95621` |
| `model/assets/island-lean-v42.json` | 145,580 | `bd6bf47cacfec8ab826ef6689fa38fb4d0975252f336bc601e9805274dbd8273` |
| `model/assets/island-learn-v42.json` | 97,977 | `34d72845be6ad724a4bb8fe59d69b4c2f9cbcd136f260683fa105e135bbd81de` |
| `model/assets/mathlib-bridge-v42.json` | 1,746,503 | `f387e0403272d96147e16e1fcaaf7e55d9caf2486372fdc4f647d6cb83cf2cf8` |
| `model/assets/mathlib-bridge-v42.json.gz` | 63,770 | `81e03e09e32dece59e55f2bdc7673b8000b40ec67bc2c2ec72ab4599a59e59ee` |
| `model/assets/mathlib-bridge-v42.manifest.json` | 11,282 | `269dccbef3d0289f46a96165397c484f862f0785b96d15c1d8321124e9ae7194` |
| `model/assets/third-party-notices-v42.txt` | 13,190 | `0116d7b0c3abba91e6e5e81ce1558ba3d8b4c7f44422de3825eb37d0cb1160a0` |

Runtime total (shell + 12 assets): 4,969,869 bytes. Island payloads are JSON strings; ai-facts/figures are JSON lists (81/87); Mathlib bridge raw 1,746,503B / gz 63,770B.

## 9. Deploy asset list (exact, runtime)

Deploy these 13 files preserving the `assets/` relative path (shell fetches `assets/…` relative to itself). Nothing else is fetched at runtime (external hrefs are source/YouTube/X links only).

```
model/generated-prototype-v42.html
model/assets/ai-facts-v42.json
model/assets/figures-v42.json
model/assets/island-ai-v42.json
model/assets/island-contribute-v42.json
model/assets/island-journey-v42.json
model/assets/island-lab-v42.json
model/assets/island-lean-v42.json
model/assets/island-learn-v42.json
model/assets/mathlib-bridge-v42.json
model/assets/mathlib-bridge-v42.json.gz
model/assets/mathlib-bridge-v42.manifest.json
model/assets/third-party-notices-v42.txt
```

Source files changed vs pre-v42 backup manifest (for push/commit completeness, not runtime): `lean-test/leantest/Leantest/VerifyClassics.lean`, `lean-test/test_verify_pipeline.py`, `lean-test/verify_pipeline.py`, `model/build_prototype.py`, `model/chain-anchor.json`, `model/comp-checks-run.json`, `model/evidence_layers.py`, `model/figures.json`, `model/graph_layout.py`, `model/learn_guide.py`, `model/mathnet-model-v1.json`, `model/research-preprints.json`, `model/run_comp_checks.py`, `model/test_model.py`, `model/test_prototype.py`, `model/u1_shell.js`, plus new packs/staging under `cycle24-work/v42-world-pack/`, `cycle24-work/v42-lab-pack/`, `cycle24-work/v42-staging/` and this pack. No publish/push was performed in this leg, so no deploy/push manifest was executed; parent to confirm the exact push set (cf. `cycle24-work/v41-push-manifest.txt` pattern) before any push.

## 10. Failures / fixes in this leg

No genuine product failures found; no product files were fixed or changed. Only checker-side correction: HTTP learn-count substring double-count (href+id), fixed in the checker and re-run PASS (§6.4). Rebuild `.tmp` copies retained as `cycle24-work/v42-staging/rebuild1.html` / `rebuild2.html` for audit; `model/generated-prototype-v42.html.tmp` removed after cmp.

## 11. Evidence files

- `cycle24-work/v42-staging/preflight-final.log` (428,887B, SHA-256 `124a0bcd8f3e4da903beb3cef7d95e371903266a016ffbbd782099a0469dece2`)
- `cycle24-work/v42-staging/build4.log` (21,898B, SHA-256 `bfa2877b251af533fa8ed22d61a16eddc15aa24abf8ff49bf6f273055482cfab`)
- `cycle24-work/v42-staging/sabotage-final.log` (3,092B, SHA-256 `1a1944c052b4455780b45a66cff2aca2f41ff58c2b4c443b72f619afdcb5af71`)
- `cycle24-work/v42-staging/http-check.log` (3,214B, SHA-256 `868d25cb24d5a0510f154158908cefeca44f153048f87864ec574d52304ecd70`)
- `cycle24-work/v42-staging/rebuild1.log` (838B, SHA-256 `d897c5d9f1246eb521267f53499afab4af7799d61a05a59b8ff161cc740d73b2`)
- `cycle24-work/v42-staging/rebuild2.log` (838B, SHA-256 `d897c5d9f1246eb521267f53499afab4af7799d61a05a59b8ff161cc740d73b2`)
- `cycle24-work/v42-staging/assets-before-rebuild.sha256` (1,329B, SHA-256 `d39c4a945b30151d5953f4fa3fa88bb3402ba1c59a5e9c647e019d31e86a3097`)
- `cycle24-work/v42-staging/assets-after-rebuild1.sha256` (1,228B, SHA-256 `4e9f08fce98d8f3834608614f788e14fa0827d9cc7b4f383f28ab41574a5dc70`)
- `cycle24-work/v42-staging/assets-after-rebuild2.sha256` (1,228B, SHA-256 `4e9f08fce98d8f3834608614f788e14fa0827d9cc7b4f383f28ab41574a5dc70`)


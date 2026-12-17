# MATHNET v36 S9 RE-AUDIT evidence addendum — 57 Established / 49 Research Lab (16 Dec 2026)

Fixes Gemini S9 FAIL B1-B5. No build change. Frozen artefact SHA-256 bf2e6f5e80011b748ae37d21c0ace020e212987b49bccb1e7ff32f89512a0f7e, marker v36-425efbc7643d, 2,275,849 bytes. Live check target 57/49 (stale 57/45 corrected). MN-THM-000053 = Fundamental Theorem of Algebra (legacy fundamental-theorem-of-algebra), not Arithmetic.

## B2 authoritative post-freeze manifest (mechanical sha256sum, bytes)

bf2e6f5e80011b748ae37d21c0ace020e212987b49bccb1e7ff32f89512a0f7e  2275849  model/generated-prototype-v36.html
5ddd00e84f0dded18029e089806839c09c67f64f90c357217241814366f1a9c3  2159235  model/mathnet-model-v1.json
23758627463224bcc38185396455d1eccf91f235f479ca8c3013cd04d3ba70fc  154271  model/research-preprints.json
9cbe4065ecf9560a0e8d8c18538c0536c0f0cb7ca66a34aa4a029f16c7e22150  1557  model/chain-anchor.json
a443fab8b709476b4ec7abdc91deb63f93397c76ff654de66dc6b2678ea23ec7  99764  model/figures.json
62e8be49f1ba0fc02778264ea9f0263d7ef5e9a3e1f20590ba2118bc47c25744  16967  model/target-queue.json
72786db87387d8beb1e1fd740f4b26f32429f489e739402d3df30626a17414d7  295002  model/build_prototype.py
53023ab16b1523b1666baa5feacf3592ed5650d05b0375be5e8a5c3b9a64dd25  33547  model/evidence_layers.py
d3c7c7ca362b2ee4c3a3de26e7ad7b915c98b60535776d2c0a2535d3465dc72a  101398  model/graph_layout.py
38ba5a907b6b2b7b7f74f3b42159718fb0574aa78383012f972a618980b5cf51  168991  model/run_comp_checks.py
a3475c0336b453c4ff6f74e47a20444ad230fdf94456966455947288fc43093c  49395  model/comp-checks-run.json
84e2eaa673103fc3afb8db8649e7c478d778a957ade46d2a7f5ff128b3f42dcd  328847  model/test_prototype.py
bc91d95d48d5cb4f5e50e0e0c7e0428b28d3bfc602f2c7263b325360cb322183  60364  model/test_model.py
084bd7838eefce724529eadfd56c80f010e6d851846e76087b6d24f8cd557eef  46372  model/layout-cache.json
12d3f1a531a8d0ed1286cb178643250c39223487a202752b81c5fd8f37e816b6  37697  model/query_engine.js
aaff5b3b45abcea9eb281a8e41bd204bf40d10a4c92386ae851e600e5a52fcd5  98809  model/test_load_time.js
e0309be91d969020fdd079b92ed4e1c085b5d782c983070a5aa833c8d310d3df  64546  lean-test/leantest/Leantest/VerifyClassics.lean
48180292386145b589c7d451b73ce2e1fd84b2cce37319c65cf4b70a3668e1c5  76015  lean-test/verify_pipeline.py
9455ec4b33b778cc83e4a1f0782a3d768bb53d161b4ed18db83beb174ea23424  51058  lean-test/test_verify_pipeline.py
8eaf35d2aad07cbb5b175937a9da167c66d071fcbdca31d2b17084877dc39707  38048  lean-test/runs/latest.json
8eaf35d2aad07cbb5b175937a9da167c66d071fcbdca31d2b17084877dc39707  38048  lean-test/runs/run-20261216T200133577846Z.json

Reconciliation: model/chain-anchor.json final = 9cbe4065ecf9560a0e8d8c18538c0536c0f0cb7ca66a34aa4a029f16c7e22150 (post anchor-history fix). Earlier 5581416b... was pre-fix intermediate in batchc-build tree, superseded, not in frozen root tree. research-preprints.json now in manifest. test_prototype.py final 84e2eaa6..., build_prototype.py 72786db8..., test_load_time.js aaff5b3b... (post Lab49 pins).

## Counts reconciled mechanically

theorems=57 proofs=92 formal_proofs=78 verification_runs=79 sources=155 dependencies=146 concepts=10 contributors=81 figures=57 chain=710 lab_items=49 target_queue=18

Six: MN-THM-000052 Lagrange's Theorem (Group Theory), MN-THM-000053 Fundamental Theorem of Algebra, MN-THM-000054 Cayley–Hamilton Theorem, MN-THM-000055 Rank–Nullity Theorem, MN-THM-000056 Schröder–Bernstein Theorem, MN-THM-000057 Thales' Theorem

## Corrections 1-4 verbatim requirements
Numbered Blocking Corrections (MUST apply on disk before/during Batch C build):
1. BLOCKING-1 (Queue statement corruption — all 6 Batch C entries): Replace statement (currently copied from notes, with Rank 4 truncated at "Companion instance Compl") across ranks 3–8 in the repaired queue with complete, untruncated mathematical theorem statements, and author full informal_statement/formal_statement records at S4. Confirm Rank 3 LibreTexts Judson URL uses underscores (_) on disk.
2. BLOCKING-2 (Mathematically FALSE edge): DROP Fundamental Theorem of Algebra --generalises--> MN-THM-000020 Rational Root Theorem (move to _repair_dispositions). Proceed with 7 kept + 5 justified = 12 honest Batch C edges and re-measure descent layout.
3. BLOCKING-3 (Schröder–Bernstein L2 reversed composition): Fix "A(n+1) = f(g(A(n)))" -> "A(n+1) = g(f(A(n)))" in batchc-levels-registry.json Rank 7 Level 2 Step 1 and S4 proof prose.
4. BLOCKING-4 (Runbook S3/S4/S5/S7/S8/S10/S11 fixes): Run S5 (VerifyClassics + verify_pipeline.py PASS + test_verify_pipeline.py fixtures) and run_comp_checks.py (+ T16 SHA pin) BEFORE S4's final MN-VRF minting and ONE single regenerate_chain.py from v35 base; update S3 to post-correction queue and S7 to registry v2 (63f14161...) + strict ET.fromstring XML check; add G11/G12/check_cleanroom_rebuild/G21e to S8/S10 and zero-raw-\u0001-sentinel check to S11.

Separated Non-Blocking Notes:
- Exact arithmetic in L5 run_comp_checks.py: integer (re, im) for FTA (not float 0j), Fraction(3,5)/Fraction(4,5) for Thales (not float 0.6/0.8), and include the exact Fraction rational bijection Q ∩ [0,1] -> Q ∩ [0,1) for Schröder–Bernstein alongside finite 3<->3 / 2->3 checks.
- Thales L3/Formal honesty: disclose Mathlib's angle p1 p1 p3 = pi/2 endpoint junk-value convention; optionally align A/B/C vertex labels across L0–L2/Figure, nudge B (3/5, 4/5) from y=30 to y=26, and consider adding Thales --uses_definition--> c-right if crossings remain under cap.
- Minor prose/hygiene: reuse existing MN-CON-* records (Lagrange, Gauss, Cauchy, Cantor, Dedekind — T4c); confirm Rank–Nullity "unknown" author matches T4/T4c schema; verify Lancaster MATH220 http:// URL under T21; specify "

## Correction 1 proof: full statements on disk

MN-THM-000052 Lagrange's Theorem (Group Theory)
informal: In a finite group G, the order of any subgroup H divides the order of G. Lean's Nat.card form is vacuous for infinite groups, so this record states the finite version. Distinct from Lagrange's four-square theorem MN-THM-000045.
formal: example {α : Type*} [Group α] (s : Subgroup α) :
    Nat.card s ∣ Nat.card α :=
  Subgroup.card_subgroup_dvd_card s

MN-THM-000053 Fundamental Theorem of Algebra
informal: Every non-constant complex polynomial has a complex root (0 < degree). This is the Fundamental Theorem of Algebra, not of Arithmetic (MN-THM-000005). No purely algebraic proof exists; every proof uses completeness/topology of ℂ.
formal: example {f : Polynomial ℂ} (hf : 0 < f.degree) : ∃ z, f.IsRoot z :=
  Complex.exists_root hf

MN-THM-000054 Cayley–Hamilton Theorem
informal: Every square matrix satisfies its own characteristic polynomial: p(M) = 0 where p(x) = det(xI − M) in Mathlib's monic convention (det(A − xI) sources differ by (−1)ⁿ). Holds over any commutative ring.
formal: example {R : Type*} [CommRing R] {n : Type*} [DecidableEq n] [Fintype n]
    (M : Matrix n n R) : (Polynomial.aeval M) M.charpoly = 0 :=
  Matrix.aeval_self_charpoly M

MN-THM-000055 Rank–Nullity Theorem
informal: For a linear map T from a finite-dimensional space V, rank + nullity = dim V: dim(range T) + dim(ker T) = dim V. Mathlib's finrank form carries HasRankNullity/StrongRankCondition/Module.Finite instances, automatic over a field.
formal: universe u v w
example {K : Type u} {V : Type v} {V₂ : Type w} [Ring K] [HasRankNullity.{v, u} K] [StrongRankCondition K]
    [AddCommGroup V] [Module K V] [AddCommGroup V₂] [Module K V₂]
    [Module.Finite K V] (f : V →ₗ[K] V₂) :
    Module.finrank K f.range + Module.finrank K f.ker =
      Module.finrank K V :=
  LinearMap.finrank_range_add_finrank_ker f

MN-THM-000056 Schröder–Bernstein Theorem
informal: If there are injections α ↪ β and β ↪ α then there is a bijection α ≃ β. Lean's conclusion is Nonempty (α ≃ β): existence, not a canonical construction.
formal: example {α β : Type*} (a : α ↪ β) (b : β ↪ α) : Nonempty (α ≃ β) :=
  Function.Embedding.antisymm a b

MN-THM-000057 Thales' Theorem
informal: An angle inscribed in a semicircle is a right angle: if p₁p₃ is a diameter and p₂ lies on the circle/sphere, angle p₁p₂p₃ = π/2. Mathlib states the iff (theorem + converse); this record presents the forward direction as the theorem.
formal: example {V P : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [MetricSpace P] [NormedAddTorsor V P] {p₁ p₂ p₃ : P}
    {s : EuclideanGeometry.Sphere P} (h : s.IsDiameter p₁ p₃) :
    EuclideanGeometry.angle p₁ p₂ p₃ = Real.pi / 2 ↔ p₂ ∈ s :=
  EuclideanGeometry.Sphere.angle_eq_pi_div_two_iff_mem_sphere_of_isDiameter h

Judson URL verbatim: https://math.libretexts.org/Bookshelves/Abstract_and_Geometric_Algebra/Abstract_Algebra:_Theory_and_Applications_(Judson)/06:_Cosets_and_Lagrange's_Theorem/6.02:_Lagrange's_Theorem

## Correction 2 proof: 12 new edges MN-DEP-000135..000146, false edge absent

MN-DEP-000135 MN-THM-000052 --generalises--> MN-THM-000008
MN-DEP-000136 MN-THM-000052 --generalises--> MN-THM-000019
MN-DEP-000137 MN-THM-000053 --depends_on--> MN-THM-000024
MN-DEP-000138 MN-THM-000053 --depends_on--> MN-THM-000016
MN-DEP-000139 MN-THM-000053 --depends_on--> MN-THM-000026
MN-DEP-000140 MN-THM-000053 --depends_on--> MN-THM-000031
MN-DEP-000141 MN-THM-000054 --uses_definition--> c-linalg
MN-DEP-000142 MN-THM-000054 --depends_on--> MN-THM-000053
MN-DEP-000143 MN-THM-000055 --uses_definition--> c-linalg
MN-DEP-000144 MN-THM-000056 --uses_definition--> c-cardinality
MN-DEP-000145 MN-THM-000057 --depends_on--> MN-THM-000009
MN-DEP-000146 MN-THM-000013 --uses_definition--> c-cardinality
False Fundamental Theorem of Algebra --generalises--> MN-THM-000020 count = 0
Concepts: c-prime, c-div, c-contra, c-induct, c-right, c-cont, c-inner, c-limit, c-linalg, c-cardinality (only c-linalg, c-cardinality new; no c-circle)

## Correction 3 proof
SB correct g(f(A(n))) occurrences in model=1, reversed f(g(A(n)))=0

## Correction 4 / figures
Registry figures=57, strict ET.fromstring parsed=57. Raw sentinel U+0001 in frozen HTML=0. Order evidence: Lean run 20:01 UTC PASS before comp run 20:09 UTC and chain/model mint; see verbatim logs below.

## Lab RL-046..049 records (B5)

{
 "id": "RL-046",
 "paper_ref": "Theorem 3.43",
 "title": "Sum-Manifold Encoding Inside the 12-Dimensional Causal Bottleneck and Multi-Task Linearization",
 "statement": "Theorem 3.43 (PROVED implication): if the 12-dimensional DAS subspace V_causal encodes Phi(y) with y=(z+c) mod 23, then at fixed c, swapping Phi(z'+c) for Phi(z+c) transfers z' exactly \u2014 same-c DAS interchange was swapping the composed sum state, not a standalone z variable; z and c individually live in V_causal-perp. Check 3.43 is MEASURED: probe_y 0.997, probe_z given c 0.980, probe_c 0.060, standalone z probes 0.051/0.123/0.126 (Arm A); V_causal alone sufficient 0.997/0.996, ablation leaves 0.365/0.353 backup pathways; MLP auxiliary head still linearises z (probe 0.994, DAS12 0.960) \u2014 multi-task supervision, not readout shape, drives linear decodability. F1, F2, F4 falsified; F3 partial.",
 "statement_plain": "The causal bottleneck carries the composed sum y=(z+c) mod 23, not z alone; supervision, not readout shape, makes z linearly decodable (measured). Not human-refereed.",
 "proof_summary": "Substitution: at fixed c the map z -> Phi(z+c) is injective in z, so interchanging the encoded state interchanges z' exactly; the swapped variable is the sum state by construction.",
 "verification": {
  "hand_proof_in_paper": true,
  "lean_bundle": "none",
  "lean_details": "No Lean formalisation exists for this theorem: hand proof in paper plus measured check only; no Lean verification is claimed.",
  "empirical_checks": "Check 3.43 (check343_curvature_geometry.py, MEASURED): probe_y 0.997 vs z 0.051/0.123/0.126, probe_c 0.060; sufficiency 0.997/0.996; ablation 0.365/0.353; MLP-aux probe 0.994.",
  "human_refereed": false
 },
 "paper_location": "Part I, section 3.43 (Figure 52)",
 "notes": "Not human-refereed. Proved implication and measured check are labelled separately on this card; measured values are not claimed as proof. Figure 52.",
 "figure": {
  "caption": "Figure 52. Measured probes inside V_causal: sum y 0.997, standalone z 0.051, c 0.060; ablation leaves 0.365.",
  "alt_text": "Figure 52. Measured probes inside V_causal: sum y 0.997, standalone z 0.051, c 0.060; ablation leaves 0.365.",
  "provenance_type": "deterministic-svg",
  "svg": "<svg viewBox=\"0 0 340 200\" width=\"340\" role=\"img\" aria-label=\"Figure 52\"><g font-family=\"Georgia,serif\" font-size=\"11\" fill=\"currentColor\"><text x=\"170\" y=\"18\" text-anchor=\"middle\" font-size=\"12\">Figure 52</text><line x1=\"46\" y1=\"158\" x2=\"330\" y2=\"158\" stroke=\"currentColor\"/><line x1=\"46\" y1=\"34\" x2=\"46\" y2=\"158\" stroke=\"currentColor\"/><rect x=\"60\" y=\"34.4\" width=\"50\" height=\"123.6\" fill=\"none\" stroke=\"currentColor\"/><text x=\"85.0\" y=\"30.4\" text-anchor=\"middle\">0.997</text><text x=\"85.0\" y=\"174\" text-anchor=\"middle\">probe_y</text><rect x=\"125\" y=\"151.7\" width=\"50\" height=\"6.3\" fill=\"none\" stroke=\"currentColor\"/><text x=\"150.0\" y=\"147.7\" text-anchor=\"middle\">0.051</text><text x=\"150.0\" y=\"174\" text-anchor=\"middle\">probe_z</text><rect x=\"190\" y=\"150.6\" width=\"50\" height=\"7.4\" fill=\"none\" stroke=\"currentColor\"/><text x=\"215.0\" y=\"146.6\" text-anchor=\"middle\">0.06</text><text x=\"215.0\" y=\"174\" text-anchor=\"middle\">probe_c</text><rect x=\"255\" y=\"112.7\" width=\"50\" height=\"45.3\" fill=\"none\" stroke=\"currentColor\"/><text x=\"280.0\" y=\"108.7\" text-anchor=\"middle\">0.365</text><text x=\"280.0\" y=\"174\" text-anchor=\"middle\">ablated</text></g></svg>",
  "verified_by": "Muse (values transcribed from paper section; deterministic SVG; phone-readable labels)"
 }
}
{
 "id": "RL-047",
 "paper_ref": "Theorem 3.44",
 "title": "The Composed-Sum DAS Identifiability Trap: Cross-Context Interchange Falsifies Serial z-Bottlenecks",
 "statement": "Theorem 3.44 (PROVED implication): a serial context-independent z-bottleneck at r=12 would transfer z under cross-c interchange; its measured failure in all arms therefore falsifies any such bottleneck at r=12, and same-c DAS-IIA was sum-swapping (Theorem 3.43). Check 3.44 is MEASURED (zero retraining): cross-c z-transfer 0.000/0.000/0.001 (A/C_direct/C_mlp_aux), sum-overwrite 0.997/0.994/0.961, same-c 0.994/0.989/0.960; fresh DAS trained directly on cross-c still fails (0.001-0.005). Supervised z (probe 1.000/0.994) is a read-only side-channel. Higher-rank or multi-position swaps remain open. F1, F4 confirmed; F2, F3 falsified.",
 "statement_plain": "Cross-context swapping transfers nothing: there is no serial z-bottleneck at r=12; supervised z is a read-only side-channel (measured). Not human-refereed.",
 "proof_summary": "Contrapositive: serial context-independent encoding implies cross-c transfer; measured transfer ~0.000 in all arms excludes it at r=12 (scope stated).",
 "verification": {
  "hand_proof_in_paper": true,
  "lean_bundle": "none",
  "lean_details": "No Lean formalisation exists for this theorem: hand proof in paper plus measured check only; no Lean verification is claimed.",
  "empirical_checks": "Check 3.44 (check344_sum_manifold_trap.py, MEASURED, zero retraining): cross-c z-transfer 0.000/0.000/0.001; sum-overwrite 0.997/0.994/0.961; same-c 0.994/0.989/0.960.",
  "human_refereed": false
 },
 "paper_location": "Part I, section 3.44 (Figure 53)",
 "notes": "Not human-refereed. Proved implication and measured check are labelled separately on this card; measured values are not claimed as proof. Figure 53.",
 "figure": {
  "caption": "Figure 53. Measured interchange: same-c 0.994, cross-c z-transfer 0.000, sum-overwrite 0.997.",
  "alt_text": "Figure 53. Measured interchange: same-c 0.994, cross-c z-transfer 0.000, sum-overwrite 0.997.",
  "provenance_type": "deterministic-svg",
  "svg": "<svg viewBox=\"0 0 340 200\" width=\"340\" role=\"img\" aria-label=\"Figure 53\"><g font-family=\"Georgia,serif\" font-size=\"11\" fill=\"currentColor\"><text x=\"170\" y=\"18\" text-anchor=\"middle\" font-size=\"12\">Figure 53</text><line x1=\"46\" y1=\"158\" x2=\"330\" y2=\"158\" stroke=\"currentColor\"/><line x1=\"46\" y1=\"34\" x2=\"46\" y2=\"158\" stroke=\"currentColor\"/><rect x=\"60\" y=\"34.7\" width=\"66\" height=\"123.3\" fill=\"none\" stroke=\"currentColor\"/><text x=\"93.0\" y=\"30.7\" text-anchor=\"middle\">0.994</text><text x=\"93.0\" y=\"174\" text-anchor=\"middle\">same-c</text><rect x=\"146\" y=\"158.0\" width=\"66\" height=\"0.0\" fill=\"none\" stroke=\"currentColor\"/><text x=\"179.0\" y=\"154.0\" text-anchor=\"middle\">0.0</text><text x=\"179.0\" y=\"174\" text-anchor=\"middle\">cross-c</text><rect x=\"232\" y=\"34.4\" width=\"66\" height=\"123.6\" fill=\"none\" stroke=\"currentColor\"/><text x=\"265.0\" y=\"30.4\" text-anchor=\"middle\">0.997</text><text x=\"265.0\" y=\"174\" text-anchor=\"middle\">overwrite</text></g></svg>",
  "verified_by": "Muse (values transcribed from paper section; deterministic SVG; phone-readable labels)"
 }
}
{
 "id": "RL-048",
 "paper_ref": "Theorem 3.46",
 "title": "Orthogonal Causal-Decodability Double Dissociation: Causal Sum Subspace vs Causally Inert Dark Subspace",
 "statement": "Theorem 3.46 (PROVED decomposition): R128 = V_causal (12D) + V_dark (116D) orthogonal direct sum, so decodability in one summand and causal effect of the other are independent properties; neither implies the other. Check 3.46 is MEASURED (zero retraining): Arm A probe_z V_causal 0.053, V_dark 0.290, full 0.284; C_direct V_dark probe_z 1.000; yet interchanging all of V_dark transfers nothing (IIA_dark same-c 0.002/0.006, cross-c 0.001/0.001). V_causal is causally sufficient yet z-opaque; V_dark is z-decodable yet causally inert. Linear decodability does not imply causal participation.",
 "statement_plain": "The causal subspace cannot read z; the dark complement can read z but does nothing. Decodability is not causation (measured). Not human-refereed.",
 "proof_summary": "Orthogonal decomposition R128 = V_causal + V_dark separates the two properties formally; the measured probes/interchanges instantiate both directions.",
 "verification": {
  "hand_proof_in_paper": true,
  "lean_bundle": "none",
  "lean_details": "No Lean formalisation exists for this theorem: hand proof in paper plus measured check only; no Lean verification is claimed.",
  "empirical_checks": "Check 3.46 (check346_dark_channel.py, MEASURED, zero retraining): probe_z 0.053 (V_causal) vs 0.290/1.000 (V_dark); IIA_dark 0.002/0.006 same-c, 0.001 cross-c.",
  "human_refereed": false
 },
 "paper_location": "Part I, section 3.46 (Figure 55)",
 "notes": "Not human-refereed. Proved implication and measured check are labelled separately on this card; measured values are not claimed as proof. Figure 55.",
 "figure": {
  "caption": "Figure 55. Measured dissociation: probe_z causal 0.053, dark 0.290, dark interchange 0.002.",
  "alt_text": "Figure 55. Measured dissociation: probe_z causal 0.053, dark 0.290, dark interchange 0.002.",
  "provenance_type": "deterministic-svg",
  "svg": "<svg viewBox=\"0 0 340 200\" width=\"340\" role=\"img\" aria-label=\"Figure 55\"><g font-family=\"Georgia,serif\" font-size=\"11\" fill=\"currentColor\"><text x=\"170\" y=\"18\" text-anchor=\"middle\" font-size=\"12\">Figure 55</text><line x1=\"46\" y1=\"158\" x2=\"330\" y2=\"158\" stroke=\"currentColor\"/><line x1=\"46\" y1=\"34\" x2=\"46\" y2=\"158\" stroke=\"currentColor\"/><rect x=\"60\" y=\"151.4\" width=\"66\" height=\"6.6\" fill=\"none\" stroke=\"currentColor\"/><text x=\"93.0\" y=\"147.4\" text-anchor=\"middle\">0.053</text><text x=\"93.0\" y=\"174\" text-anchor=\"middle\">causal z</text><rect x=\"146\" y=\"122.0\" width=\"66\" height=\"36.0\" fill=\"none\" stroke=\"currentColor\"/><text x=\"179.0\" y=\"118.0\" text-anchor=\"middle\">0.29</text><text x=\"179.0\" y=\"174\" text-anchor=\"middle\">dark z</text><rect x=\"232\" y=\"157.8\" width=\"66\" height=\"0.2\" fill=\"none\" stroke=\"currentColor\"/><text x=\"265.0\" y=\"153.8\" text-anchor=\"middle\">0.002</text><text x=\"265.0\" y=\"174\" text-anchor=\"middle\">dark IIA</text></g></svg>",
  "verified_by": "Muse (values transcribed from paper section; deterministic SVG; phone-readable labels)"
 }
}
{
 "id": "RL-049",
 "paper_ref": "Theorem 3.47",
 "title": "Sum-Manifold Geometry: Six-Plane Isotropic Fourier Compression and Gauge Divergence",
 "statement": "Theorem 3.47 (PROVED counting): a 12-dimensional real representation decomposes into at most six conjugate Fourier planes; six near-equal-power planes saturate the dimension (effective rank ~12). Check 3.47 is MEASURED (12/12 checkpoints): top-6 Fourier share of y-centroids p=23: 0.997, p=31: 0.915; effective rank 11.9/11.8/11.0 of 12; pruning m=2 planes 0.69-0.87, m=3 0.90-0.98, m=6 ceiling; cross-seed frequency Jaccard 0.42/0.57/0.34 \u2014 plane count invariant, frequency identity gauge-divergent.",
 "statement_plain": "The sum manifold is six roughly equal Fourier planes; how many planes is fixed, which frequencies is not (measured). Not human-refereed.",
 "proof_summary": "Dimension counting: 12 real dimensions = six conjugate planes; measured top-6 share and effective rank show saturation with near-equal power.",
 "verification": {
  "hand_proof_in_paper": true,
  "lean_bundle": "none",
  "lean_details": "No Lean formalisation exists for this theorem: hand proof in paper plus measured check only; no Lean verification is claimed.",
  "empirical_checks": "Check 3.47 (check347_sum_manifold_geometry.py, MEASURED, 12/12 checkpoints): top-6 share 0.997 (p=23), 0.915 (p=31); effective rank 11.9/11.8/11.0.",
  "human_refereed": false
 },
 "paper_location": "Part I, section 3.47 (Figure 56)",
 "notes": "Not human-refereed. Proved implication and measured check are labelled separately on this card; measured values are not claimed as proof. Figure 56.",
 "figure": {
  "caption": "Figure 56. Measured top-6 Fourier share 0.997 at p=23, 0.915 at p=31; cross-seed Jaccard 0.42.",
  "alt_text": "Figure 56. Measured top-6 Fourier share 0.997 at p=23, 0.915 at p=31; cross-seed Jaccard 0.42.",
  "provenance_type": "deterministic-svg",
  "svg": "<svg viewBox=\"0 0 340 200\" width=\"340\" role=\"img\" aria-label=\"Figure 56\"><g font-family=\"Georgia,serif\" font-size=\"11\" fill=\"currentColor\"><text x=\"170\" y=\"18\" text-anchor=\"middle\" font-size=\"12\">Figure 56</text><line x1=\"46\" y1=\"158\" x2=\"330\" y2=\"158\" stroke=\"currentColor\"/><line x1=\"46\" y1=\"34\" x2=\"46\" y2=\"158\" stroke=\"currentColor\"/><rect x=\"60\" y=\"34.4\" width=\"66\" height=\"123.6\" fill=\"none\" stroke=\"currentColor\"/><text x=\"93.0\" y=\"30.4\" text-anchor=\"middle\">0.997</text><text x=\"93.0\" y=\"174\" text-anchor=\"middle\">p=23</text><rect x=\"146\" y=\"44.5\" width=\"66\" height=\"113.5\" fill=\"none\" stroke=\"currentColor\"/><text x=\"179.0\" y=\"40.5\" text-anchor=\"middle\">0.915</text><text x=\"179.0\" y=\"174\" text-anchor=\"middle\">p=31</text><rect x=\"232\" y=\"105.9\" width=\"66\" height=\"52.1\" fill=\"none\" stroke=\"currentColor\"/><text x=\"265.0\" y=\"101.9\" text-anchor=\"middle\">0.42</text><text x=\"265.0\" y=\"174\" text-anchor=\"middle\">Jaccard</text></g></svg>",
  "verified_by": "Muse (values transcribed from paper section; deterministic SVG; phone-readable labels)"
 }
}

R17/R2 verbatim from suite-lab49.log:
PASS R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+stability': 0, 'Theorem\\s+8(?!\\.\\d|\\d)': 0, 'Nonlinear\\s+Quantum\\s+Extensions': 0, '\\bThm\\.?\\s*8\\.7\\b': 0} self_test=True
PASS R17 Research Lab segregation + honesty (disjoint ids, counts exclude preprints, banner verbatim, per-item chips + statements, quarantine regexes, RL-036 failure stated) — 49 preprints, 6 with Lean bundles, 0 human-refereed
PASS R50 Lab49 Established51 Weil StudySheet print figures — Lab 49 unrefereed + RL-038 fix; Established 51 (Weil, Betti excluded); figures 51/51; blueprint palette + rain alphas; print exact values + light cascade; Study Sheet guarded print
RESULT: ALL CHECKS PASS

## Lean pipeline verbatim summary
result=PASS checks=91 failures=[] boundary=Type-checked locally against Mathlib v4.36.0 (fc4f59e) pre-built .olean cache with exit 0 and standard axiom closure (propext, Classical.choice, Quot.sound); upstream proofs not recompiled from source.
Axiom map (all declarations):

Nat.infinite_setOfPred_prime: ['propext', 'Classical.choice', 'Quot.sound']
irrational_sqrt_two: ['propext', 'Classical.choice', 'Quot.sound']
Finset.sum_range_id: ['propext', 'Classical.choice', 'Quot.sound']
EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two: ['propext', 'Classical.choice', 'Quot.sound']
norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero: ['propext', 'Classical.choice', 'Quot.sound']
Nat.primeFactorsList_unique: ['propext', 'Classical.choice', 'Quot.sound']
Nat.Prime.dvd_mul: ['propext', 'Classical.choice', 'Quot.sound']
Int.gcd_eq_gcd_ab: ['propext', 'Quot.sound']
ZMod.pow_card_sub_one_eq_one: ['propext', 'Classical.choice', 'Quot.sound']
EuclideanGeometry.angle_add_angle_add_angle_eq_pi: ['propext', 'Classical.choice', 'Quot.sound']
geom_sum_eq: ['propext', 'Classical.choice', 'Quot.sound']
Fintype.exists_ne_map_eq_of_card_lt: ['propext', 'Classical.choice', 'Quot.sound']
add_pow: ['propext', 'Classical.choice', 'Quot.sound']
Real.not_summable_one_div_natCast: ['propext', 'Classical.choice', 'Quot.sound']
Real.geom_mean_le_arith_mean2_weighted: ['propext', 'Classical.choice', 'Quot.sound']
intermediate_value_Icc: ['propext', 'Classical.choice', 'Quot.sound']
Nat.prime_iff_fac_equiv_neg_one: ['propext', 'Classical.choice', 'Quot.sound']
ZMod.chineseRemainder: ['propext', 'Classical.choice', 'Quot.sound']
Nat.ModEq.pow_totient: ['propext', 'Classical.choice', 'Quot.sound']
num_dvd_of_is_root: ['propext', 'Classical.choice', 'Quot.sound']
den_dvd_of_is_root: ['propext', 'Classical.choice', 'Quot.sound']
abs_real_inner_le_norm: ['propext', 'Classical.choice', 'Quot.sound']
Nat.div_add_mod: ['propext']
Real.exists_isLUB: ['propext', 'Classical.choice', 'Quot.sound']
exists_nat_gt: ['propext', 'Classical.choice', 'Quot.sound']
tendsto_subseq_of_bounded: ['propext', 'Classical.choice', 'Quot.sound']
Nat.Prime.irrational_sqrt: ['propext', 'Classical.choice', 'Quot.sound']
irrational_sqrt_natCast_iff: ['propext', 'Classical.choice', 'Quot.sound']
exists_hasDerivAt_eq_zero: ['propext', 'Classical.choice', 'Quot.sound']
exists_deriv_eq_zero: ['propext', 'Classical.choice', 'Quot.sound']
exists_hasDerivAt_eq_slope: ['propext', 'Classical.choice', 'Quot.sound']
exists_deriv_eq_slope: ['propext', 'Classical.choice', 'Quot.sound']
tendsto_of_tendsto_of_tendsto_of_le_of_le: ['propext', 'Classical.choice', 'Quot.sound']
tendsto_of_tendsto_of_tendsto_of_le_of_le': ['propext', 'Classical.choice', 'Quot.sound']
IsCompact.exists_isMaxOn: ['propext', 'Classical.choice', 'Quot.sound']
IsCompact.exists_isMinOn: ['propext', 'Classical.choice', 'Quot.sound']
Continuous.deriv_integral: ['propext', 'Classical.choice', 'Quot.sound']
intervalIntegral.integral_deriv_eq_sub: ['propext', 'Classical.choice', 'Quot.sound']
riemannZeta_eulerProduct_hasProd: ['propext', 'Classical.choice', 'Quot.sound']
hasSum_zeta_two: ['propext', 'Classical.choice', 'Quot.sound']
Nat.Primes.not_summable_one_div: ['propext', 'Classical.choice', 'Quot.sound']
Chebyshev.theta_le_log4_mul_x: ['propext', 'Classical.choice', 'Quot.sound']
Chebyshev.psi_le: ['propext', 'Classical.choice', 'Quot.sound']
Chebyshev.psi_le_const_mul_self: ['propext', 'Classical.choice', 'Quot.sound']
Chebyshev.psi_ge: ['propext', 'Classical.choice', 'Quot.sound']
Nat.exists_prime_lt_and_le_two_mul: ['propext', 'Classical.choice', 'Quot.sound']
Nat.isEquivalent_primeCounting: ['propext', 'Classical.choice', 'Quot.sound']
Chebyshev.isEquivalent_theta_id: ['propext', 'Classical.choice', 'Quot.sound']
Chebyshev.isEquivalent_psi_id: ['propext', 'Classical.choice', 'Quot.sound']
Nat.forall_exists_prime_gt_and_modEq: ['propext', 'Classical.choice', 'Quot.sound']
Nat.isEquivalent_card_prime_modEq: ['propext', 'Classical.choice', 'Quot.sound']
legendreSym.quadratic_reciprocity: ['propext', 'Classical.choice', 'Quot.sound']
Nat.eq_sq_add_sq_iff: ['propext', 'Classical.choice', 'Quot.sound']
Nat.Prime.sq_add_sq: ['propext', 'Classical.choice', 'Quot.sound']
Nat.sum_four_squares: ['propext', 'Classical.choice', 'Quot.sound']
fermatLastTheoremFour: ['propext', 'Classical.choice', 'Quot.sound']
not_fermat_42: ['propext', 'Classical.choice', 'Quot.sound']
taylor_mean_remainder_lagrange: ['propext', 'Classical.choice', 'Quot.sound']
taylor_mean_remainder_lagrange_iteratedDeriv: ['propext', 'Classical.choice', 'Quot.sound']
Real.tendsto_one_add_div_pow_exp: ['propext', 'Classical.choice', 'Quot.sound']
IsCompact.uniformContinuousOn_of_continuous: ['propext', 'Classical.choice', 'Quot.sound']
ContractingWith.exists_fixedPoint: ['propext', 'Classical.choice', 'Quot.sound']
ContractingWith.eq_or_edist_eq_top_of_fixedPoints: ['propext', 'Classical.choice', 'Quot.sound']
ContractingWith.fixedPoint_unique': ['propext', 'Classical.choice', 'Quot.sound']
Subgroup.card_subgroup_dvd_card: ['propext', 'Classical.choice', 'Quot.sound']
Complex.exists_root: ['propext', 'Classical.choice', 'Quot.sound']
Matrix.aeval_self_charpoly: ['propext', 'Classical.choice', 'Quot.sound']
LinearMap.finrank_range_add_finrank_ker: ['propext', 'Classical.choice', 'Quot.sound']
Function.Embedding.antisymm: ['propext', 'Classical.choice', 'Quot.sound']
EuclideanGeometry.Sphere.angle_eq_pi_div_two_iff_mem_sphere_of_isDiameter: ['propext', 'Classical.choice', 'Quot.sound']
Function.cantor_surjective: []
Nat.find_spec: []
Nat.find_min': []
Nat.mod_lt: []

Pipeline log tail verbatim:
  PASS axioms_ContractingWith.eq_or_edist_eq_top_of_fixedPoints_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_ContractingWith.fixedPoint_unique'_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Subgroup.card_subgroup_dvd_card_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Complex.exists_root_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Matrix.aeval_self_charpoly_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_LinearMap.finrank_range_add_finrank_ker_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_Function.Embedding.antisymm_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_EuclideanGeometry.Sphere.angle_eq_pi_div_two_iff_mem_sphere_of_isDiameter_within_max got=['propext', 'Classical.choice', 'Quot.sound'] max=['propext', 'Classical.choice', 'Quot.sound']
  PASS axioms_all_expected_present found=74 expected=74
  PASS test_lean_exit_0 exit=0 duration=4.3s
  PASS test_axioms_parse parsed 4 declarations
  PASS test_axioms_within_max axioms={'three_dvd_twelve': ['propext'], 'two_plus_two': [], 'add_comm_example': [], 'sum_first_three': []} violations={} max_bounds={'two_plus_two': [], 'three_dvd_twelve': ['propext'], 'add_comm_example': [], 'sum_first_three': []} (documented expectations, not a gate: {'two_plus_two': [], 'three_dvd_twelve': ['propext'], 'add_comm_example': [], 'sum_first_three': []})

Run record: /home/hatch/workspace/commercial/mathnet/cycle24-work/batchc-build/lean-test/runs/run-20261216T200133577846Z.json (sha256 8eaf35d2aad0…) + latest.json
RESULT: PASS (pass) — 91 checks, 0 failures: []

## Comp checks
script_sha=38ba5a907b6b2b7b7f74f3b42159718fb0574aa78383012f972a618980b5cf51 run_utc=2026-12-16T20:09:12Z statuses={'pass': 53, 'not_applicable': 4}

MN-THM-000052 {"status": "pass", "summary": "S3 subgroup orders exactly {1,2,3,6}; A4 brute force: no subgroup of order 6.", "detail": "Exact enumeration. Control: converse fails for A4. Finite instance test \u2014 not a proof.", "note": "Exact S3/A4 enumeration; converse control fails. Finite instance test."}
MN-THM-000053 {"status": "pass", "summary": "Roots 1\u00b1i of z\u00b2\u22122z+2 exact; x\u00b2+1 \u2265 1 for rational x (no real root).", "detail": "Exact Gaussian-rational arithmetic. Control: real-root variant fails. Finite instance test \u2014 not a proof.", "note": "Exact Gaussian-rational root; real-root control fails. Finite instance test."}
MN-THM-000054 {"status": "pass", "summary": "A=[[1,2],[3,4]]: A\u00b2\u22125A\u22122I = zero matrix exactly.", "detail": "Exact integer matrix arithmetic. Control: wrong polynomial (x\u22121)(x\u22123) for diag(1,2) gives diag(0,\u22121) \u2260 0. Finite instance test \u2014 not a proof.", "note": "Exact integer matrix identity; wrong-polynomial control. Finite instance test."}
MN-THM-000055 {"status": "pass", "summary": "T(x,y,z)=(x+y,y+z): kernel (1,\u22121,1), rank 2 + nullity 1 = 3 exact.", "detail": "Exact rational linear algebra. Control: '= number of rows' gives 2 \u2260 3. Finite instance test \u2014 not a proof.", "note": "Exact kernel/rank; rows control fails. Finite instance test."}
MN-THM-000056 {"status": "pass", "summary": "Finite 3\u21943 injections yield a bijection; one-way 2\u21923 fails; exact rational shift Q\u2229[0,1]\u2192Q\u2229[0,1) checked.", "detail": "Exact finite enumeration. Control: one-way variant has no bijection. Finite illustration \u2014 not a proof.", "note": "Exact finite + rational shift; one-way control fails. Finite illustration."}
MN-THM-000057 {"status": "pass", "summary": "B=(3/5,4/5) dot product exactly 0; off-circle B=(0,2) dot = 3.", "detail": "Exact rational dot products. Control: off-circle variant fails. Finite instance test \u2014 not a proof.", "note": "Exact Fraction dot products; off-circle control. Finite instance test."}

## Suite lab49 verbatim
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=generated-prototype-v36.html.tmp model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 57 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034', 'MN-THM-000035', 'MN-THM-000036', 'MN-THM-000037', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042', 'MN-THM-000043', 'MN-THM-000044', 'MN-THM-000045', 'MN-THM-000046', 'MN-THM-000047', 'MN-THM-000048', 'MN-THM-000049', 'MN-THM-000050', 'MN-THM-000051', 'MN-THM-000052', 'MN-THM-000053', 'MN-THM-000054', 'MN-THM-000055', 'MN-THM-000056', 'MN-THM-000057'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034', 'MN-THM-000035', 'MN-THM-000036', 'MN-THM-000037', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042', 'MN-THM-000043', 'MN-THM-000044', 'MN-THM-000045', 'MN-THM-000046', 'MN-THM-000047', 'MN-THM-000048', 'MN-THM-000049', 'MN-THM-000050', 'MN-THM-000051', 'MN-THM-000052', 'MN-THM-000053', 'MN-THM-000054', 'MN-THM-000055', 'MN-THM-000056', 'MN-THM-000057']
PASS R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+stability': 0, 'Theorem\\s+8(?!\\.\\d|\\d)': 0, 'Nonlinear\\s+Quantum\\s+Extensions': 0, '\\bThm\\.?\\s*8\\.7\\b': 0} self_test=True
PASS R3 edges count matches model, all endpoints resolve — 146 edges in page, 146 in model, unresolved=[], field errors=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=73
PASS R4 evidence 5 rows per proof, labels + values match model — 57 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('57', '92', '146', '73', '78', '79') expected=(57, 92, 146, 73, 78, 79); 'Data model:' paragraphs=1 (must be 1)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['am-gm', 'angle-sum', 'archimedean', 'banach-fixed-point', 'basel-problem', 'bertrand', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'cayley-hamilton', 'chebyshev-bounds', 'completeness', 'crt', 'dirichlet-theorem', 'division-algorithm', 'euclid-lemma', 'euler', 'euler-product', 'evt', 'exp-limit', 'fermat', 'fermat-last-theorem', 'flt-four', 'four-squares', 'fta', 'fundamental-theorem-of-algebra', 'fundamental-theorem-of-calculus', 'geom-sum', 'harmonic', 'heine-cantor', 'ivt', 'lagrange-group', 'mvt', 'pigeonhole', 'poincare-conjecture-3d', 'prime-number-theorem', 'prime-reciprocals', 'primes', 'pythagoras', 'quadratic-reciprocity', 'rank-nullity', 'rational-root', 'riemann-hypothesis', 'rolle', 'schroeder-bernstein', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'sum-two-squares', 'taylor-remainder', 'thales-theorem', 'weil-conjectures', 'well-ordering', 'wilson'] visit ids=['am-gm', 'angle-sum', 'archimedean', 'banach-fixed-point', 'basel-problem', 'bertrand', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'cayley-hamilton', 'chebyshev-bounds', 'completeness', 'crt', 'dirichlet-theorem', 'division-algorithm', 'euclid-lemma', 'euler', 'euler-product', 'evt', 'exp-limit', 'fermat', 'fermat-last-theorem', 'flt-four', 'four-squares', 'fta', 'fundamental-theorem-of-algebra', 'fundamental-theorem-of-calculus', 'geom-sum', 'harmonic', 'heine-cantor', 'ivt', 'lagrange-group', 'mvt', 'pigeonhole', 'poincare-conjecture-3d', 'prime-number-theorem', 'prime-reciprocals', 'primes', 'pythagoras', 'quadratic-reciprocity', 'rank-nullity', 'rational-root', 'riemann-hypothesis', 'rolle', 'schroeder-bernstein', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'sum-two-squares', 'taylor-remainder', 'thales-theorem', 'weil-conjectures', 'well-ordering', 'wilson'] legacy=['am-gm', 'angle-sum', 'archimedean', 'banach-fixed-point', 'basel-problem', 'bertrand', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'cayley-hamilton', 'chebyshev-bounds', 'completeness', 'crt', 'dirichlet-theorem', 'division-algorithm', 'euclid-lemma', 'euler', 'euler-product', 'evt', 'exp-limit', 'fermat', 'fermat-last-theorem', 'flt-four', 'four-squares', 'fta', 'fundamental-theorem-of-algebra', 'fundamental-theorem-of-calculus', 'geom-sum', 'harmonic', 'heine-cantor', 'ivt', 'lagrange-group', 'mvt', 'pigeonhole', 'poincare-conjecture-3d', 'prime-number-theorem', 'prime-reciprocals', 'primes', 'pythagoras', 'quadratic-reciprocity', 'rank-nullity', 'rational-root', 'riemann-hypothesis', 'rolle', 'schroeder-bernstein', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'sum-two-squares', 'taylor-remainder', 'thales-theorem', 'weil-conjectures', 'well-ordering', 'wilson']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034', 'MN-THM-000035', 'MN-THM-000036', 'MN-THM-000037', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042', 'MN-THM-000043', 'MN-THM-000044', 'MN-THM-000045', 'MN-THM-000046', 'MN-THM-000047', 'MN-THM-000048', 'MN-THM-000049', 'MN-THM-000050', 'MN-THM-000051', 'MN-THM-000052', 'MN-THM-000053', 'MN-THM-000054', 'MN-THM-000055', 'MN-THM-000056', 'MN-THM-000057']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261216T200133577846Z.json (2026-12-16T20:01:33.577701+00:00, sha e0309be91d96…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 57 proofs, checkTag derived from dim3
PASS R11 emitted JavaScript parses (node --check on <script> + JSON parse of data blocks) — node --check OK (2 script block(s))
PASS R12 hero + Lean Centre + ticker/trust copy derived from the model (counts, evidence depth, last verification, manifesto verbatim, avatar once, VerifyClassics examples, axiom audit, run date) — 57 theorems, 57 formalised, 74 formal proofs
PASS R13 desktop graph geometry (LAYOUT glyph boxes + 2-unit margin, zero curve crossings, >=11px titles at 804px, canvas paint order labels last) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 46}; angle-sum->c-right crosses c-limit; bertrand->c-prime crosses c-div; bertrand->primes crosses rank-nullity; binomial->c-induct crosses c-div; bolzano-weierstrass->c-limit crosses ivt
PASS R14 graph + inspector interactivity present (canvas, mirror keyboard list, cones, pin-path, 7 tabs, levels, query box, filters) — 57 fragments + 7 tabs + levels ok
PASS R15 field-filter parity (options derived from the model: set equality, "All areas" first, model == page, both selects agree) — 57 fields, options == model fields ['Number theory', 'Algebra & series', 'Geometry', 'Combinatorics', 'Set theory & logic', 'Analysis']
PASS R16 narrow portrait layout (zero hard geometry violations, >=11px titles at 350px, aspect-fit stage, scroll pass-through) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 95}; am-gm->c-induct crosses harmonic; archimedean->c-contra crosses c-cont; archimedean->c-contra crosses schroeder-bernstein; banach-fixed-point->c-cont crosses heine-cantor; banach-fixed-point->c-limit crosses flt-four
PASS R17 Research Lab segregation + honesty (disjoint ids, counts exclude preprints, banner verbatim, per-item chips + statements, quarantine regexes, RL-036 failure stated) — 49 preprints, 6 with Lean bundles, 0 human-refereed
PASS R18 AI/SI Breakthroughs guards (schema, two distinct sources, status enum, sourced numbers, Banzai bubbles verbatim, segregation, no proof language) — 14 breakthroughs, bubbles verbatim, sources linked
PASS R19 six-layer evidence derivations recomputed (layers, strength, depth, gate, ticker/trust) — 57 theorems recomputed, ticker/trust match
PASS R20 Established gate integrity in rendered data — gate counts {'ESTABLISHED': 57, 'UNDER_CHALLENGE': 0, 'NOT_ESTABLISHED': 0}
PASS R21 graph structural contract + cones vs Python BFS + concept-link hierarchy (Cycle 24 Inc 3) — cones + pin rows match BFS
PASS R22 View-in-Lean links pinned + Lean Centre queue — 78 queue rows, all permalinks pinned
PASS R23 query engine catalogue + Node suites + queue embed + Inc 3 derived resolution (Cycle 24 Inc 3) — catalogue + 6 Node suites pass; every theorem resolves from an unaccented query; qLandmarks/qKnockout agree with the graph
PASS R24 light-mode WCAG AA contrast + toggle persistence — all light pairs >= 4.5
PASS R25 Cycle 21 Part A live-test fix bundle — focus/search/refit/hash/evidence/redraw/copy guards pass
PASS R26 Cycle 22 paths/clusters/polish bundle — stepper+clusters+companion pass; synthetic30 f={'desktop': 50, 'narrow': 97}
PASS R27 Cycle 22 live-fix init-order counter/cluster refresh contract — counter/chips/mirror consistent pre+post init, toggles/search/filter refresh, deferred layout ok
PASS R28a knockout blast radius == model BFS + caveat + collapse-all (Cycle 23) — JS blastRadius matches Python BFS for bezout=21, completeness=14, cantor=0, well-ordering=23, c-contra=38, c-div=25, sqrt2=1, fta=11
PASS R28b proof route comparator data + badge honesty (Cycle 23) — routes == model proofs for all theorems (31 multi-route), verified flags re-derived, badge strings + WS-D checker pass
PASS R28c Beginner's Guide Learn: symbol coverage, example occurrence, links, truth bar (Cycle 23) — 90 model symbols covered, 151 theorem links resolve, examples occur, negation intact, exercise arithmetic recomputed
PASS R28d L4 attestation rule: shipped tree cannot self-certify (Cycle 23) — example attestation unconfirmed, L4 present only for 4 community-certified landmark(s) (absent for all other theorems), replay script + break-tests pass
PASS R29 copyright/licence footer + Contribute form + truth bar (Cycle 24 Inc 1) — footer copyright/public-math notice verbatim, Contribute form URL + terms present, zero affirmative 'human checked' claims
PASS R30 community-certification L3/L4 honesty + RH deepening + pilot-title ban + route-card strip (Cycle 24 Inc 2-3) — 4 community theorems carry the not-locally-checked boundary; RH L3 verified fragments present; zero affirmative 'human checked' in RH L3
PASS R31 Batch A honesty fragments + citation + tab cue + glossary (Cycle 24 Inc 3) — six Batch A honesty notes verbatim; citation format exact; tab fade + Inc 3 glossary present
PASS R32 Inc 4 honesty fragments + Banzai cut-out (Cycle 24 Inc 4) — PNT/Dirichlet honesty notes verbatim; Banzai is the transparent cut-out (no white box, no plate)
PASS R34 Theme Increment integrity (Cycle 24 Theme) — Observatory tokens pinned, offline, reduced-motion, micro-arcs/orbits from model data, layout untouched
LOADMAX load1max=1.46 cores=4 (R35 harness run)
PASS R35 load-time execution guard (Cycle 24 Theme live-check fix) — page executes clean (0 pageerrors, every card/chip/link lands, filters+Ask+deep links ok); weight 2275849B of 2600000B budget (headroom 324151B); perf settle=549ms firstPaint=218ms tab=59ms detail=268ms frame=4.55ms
PASS R36 design-token integrity (Revamp U1) — strict inventory 0 unallowlisted (sources + compiled); contrast v2 pass; Lab quarantine dashed amber, zero cyan/phosphor; grid alpha <=0.04; backdrop rationed
PASS R37 navigation shell geometry (Revamp U1) — bottom bar 4x48px + 8px gaps + 72px clearance; rail single-row 5-item incl. Full Map at 768/901/960/1280 (+10% labels); More sheet 8 / popover 7; every destination <=2 taps
PASS R43 scroll-reachability occlusion invariants (RSI-49 v2) — clearance 72px >= bar 66px; toolbar never fixed; mirror sr-only 1px; footer cleared (adjudicated invariants)
LOADMAX load1max=1.93 cores=4 (R40 median-of-3 window)
PASS R40 performance engine structure (Revamp U1) — islands inert + sections empty; total 2275849B <= 2,450,000B (Gemini GO v33 re-pin); critical-path 1739373B <= 2,150,000B (two methods agree); anchors resolve over DOM+islands; perf medians of 3 inside hard spec {'parseMs': 32, 'evalMs': 108, 'firstPaintMs': 197, 'settleMs': 536, 'tabSwitchMaxMs': 53, 'tabSwitchFirstChunkMs': 53, 'tabSwitchFullMountMs': 57, 'searchLatencyMs': 9, 'detailOpenMaxMs': 193, 'frameAvgMs': 4, 'loadMax1': 1.68}
PASS R40-IDX boot indexes recomputed (Revamp U1) — adjacency/cones/depth/facets/era/tokenIndex exactly match independent Python recomputation from the model
PASS R38 Layered Proof Sheet (Revamp U2) — sheet Big Idea->Watch->Dial->Formal; Trust Pill + decoder + drawer present; 7-tab inspector retired; paused Home markup absent; Full Map button visible
PASS R39 Local Constellation parity (Revamp U2) — Built on/Current/Unlocks + Knockout caveat + Pin-a-Path consume U1 indexes; Bézout cone 21 recomputed from model dependencies
PASS R42 Watch-the-proof locks (Revamp U2) — data-videos [] (Option A: hosting unauthorised); slot + renderer locks present; zero cards, zero dead buttons
PASS R47 Monograph Phase 1 (v30) — catalogue 42 model-order rows; masthead/ledger/facets; no observatory; Banzai excluded from header+catalogue; figures provenance/alt/SVG; print stylesheet
PASS R48 Monograph Phase 2 + fixes + Tier 1 figures (v31) — light default + explicit toggle; serif title; bottom nav parity; axioms table; Lab/Verification restyle; 6 Tier 1 figures
PASS R49 Monograph Phase 3 + Tier 2 figures (v32) — Briefings/Learn mastheads + derived ledgers; hairline/serif CSS; no Banzai/observatory chrome; 11 Tier 2 exact figures, registry 57 unique
PASS R50 Lab49 Established51 Weil StudySheet print figures — Lab 49 unrefereed + RL-038 fix; Established 51 (Weil, Betti excluded); figures 51/51; blueprint palette + rain alphas; print exact values + light cascade; Study Sheet guarded print
PASS R51 v35 lossless string interning — table 682 strings, 2147 refs, saving 243667B vs uninterned PROOFS; expansion sentinel-free, counts unchanged

RESULT: ALL CHECKS PASS


## Chain anchor verbatim
{
 "anchor_version": 1,
 "model_file": "model/mathnet-model-v1.json",
 "model_sha256": "5ddd00e84f0dded18029e089806839c09c67f64f90c357217241814366f1a9c3",
 "chain_tip_record_id": "MN-GP-000003",
 "chain_tip_sha256": "3fa4ad582726901a1dc63de2bbc615feabe8046c4be309fcdba7681490c43956",
 "chain_cumulative_sha256": "02e4478f77138de368c2204acd286e09437c5fa176be1b1839fca52bd53761f0",
 "chain_length": 710,
 "manifest_counts": {
  "theorems": 57,
  "proofs": 92,
  "formal_proofs": 78,
  "verification_runs": 79,
  "sources": 155,
  "dependencies": 146,
  "contributors": 81,
  "pathways": 4,
  "concepts": 10,
  "ai_agents": 5,
  "guided_paths": 3
 },
 "prev_chain_tip_sha256": "3fa4ad582726901a1dc63de2bbc615feabe8046c4be309fcdba7681490c43956",
 "prev_chain_cumulative_sha256": "0cb22f4e803564f8a5764bb984af1322734bd1704559b26b6dd713b69e01d8d9",
 "prev_chain_length": 654,
 "tombstones_sha256": "3f7472b17ed6b2a126b620f2a385c752c673dcd3884312423954c8d50187b478",
 "environment_sha256": "7ad0e2182364a6c95d97230eec5c05a0c92b0337d71aa597262137b15c5cae78",
 "tombstone_count": 1,
 "tombstone_hashes": [
  "64ef62fe1cc5779b67b9c23605ceb4110d6adcd94ca72f96b8fbb1aaf3366424"
 ],
 "prev_tombstones_sha256": "3f7472b17ed6b2a126b620f2a385c752c673dcd3884312423954c8d50187b478",
 "prev_environment_sha256": "d21232a28cb5cafdd829daa691faa923de1a10eccbcf99477b36a807e416580f",
 "anchored_utc": "2026-12-16T20:31:44.902168+00:00",
 "anchored_by": "MN-AGT-000001",
 "anchor_reason": "Batch C admission 51->57 Established, Lab 45 unchanged (Gemini APPROVE corrections 1-4)"
}

## Sabotage re-run on frozen root tree 57/49 (adapted lab45->49)
CAUGHT established 57
CAUGHT lab 49
CAUGHT figures 57 unique cover
CAUGHT drop figure caught
CAUGHT batchc xml valid
CAUGHT false FTA edge absent
CAUGHT deps 146
CAUGHT SB g(f(A(n)))
CAUGHT human_refereed all false
CAUGHT no 8.7 in lab
CAUGHT inject 8.7 caught
RESULT PASS 11/11

## PRE-FLIGHT unified 7/7 verbatim (run_all_checks.py --base-model cycle24-work/batchc-backup-v35/mathnet-model-v1.json --base-anchor cycle24-work/batchc-backup-v35/chain-anchor.json)
RESULT: ALL TESTS PASS
[PASS] model suite (T1-T19)
[PASS] pipeline unit suite
RESULT: ALL CHECKS PASS
[PASS] generated-HTML suite (R0-R35)
RESULT: FRESH — generated-prototype-v36.html is byte-identical to a fresh rebuild and matches latest.json.
[PASS] committed HTML freshness
QUERY OK: complete correct list for all 57 theorems and all 146 edges.
[PASS] model query
chain (Cycle 20 (11 collections)): OK — 710 entries verify
anchor: OK — tip=3fa4ad582726 model tip=3fa4ad582726 cumulative=02e4478f7713 model cumulative=02e4478f7713 tombstones=3f7472b17ed6 env=7ad0e2182364 tombstone_count=1
[PASS] chain verify-only
RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, continuity holds, no count decreased
[PASS] anchor history
PRE-FLIGHT OK: all 7 checks passed.
preflight log sha256:
ea2af340715ebbd48f74d84fe396a1b50f251fb0110042f6c4af0e33bad17046  cycle24-work/batchc-preflight-final.log
312428 cycle24-work/batchc-preflight-final.log

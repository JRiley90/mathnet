# NQE 8.1 / 8.5 / 8.6 — independent re-verification records (MATHNET Research Lab)

Re-verification run 7 Dec 2026 (continuation pass). Source of statements:
Standalone Paper §8 (`sources/standalone-paper.txt`, Drive
`1xXCI3OIY3FWKhY0yJlgATTqxiXByhnAgVDc7srayy_A`). NQE 8.7 is quarantined
and is not sourced or verified here.

Common notation (manuscript §8.1): `D_d` = density matrices on ℂ^d
(Hermitian, PSD, trace 1) with Hilbert–Schmidt inner product; centre
`c = I/d`; `N = d² − 1`; `Δ(T)` = binary Jensen defect of `T` over all
`λ ∈ [0,1]`; `E(T) = inf_A sup_ρ ‖T(ρ) − A(ρ)‖`, distance to affine maps;
`e(z) = T(z) − A(z)` for the exhibited approximant `A`.

Verification scripts (this directory; all re-run in this pass, logs
reproduce byte-identically on PASS/FAIL lines):
- `verify_82_geometry.py` (seed 20261207) — §8.2 geometry.
- `verify_83_tree_extension.py` (seed 20261208) + fresh-seed copy
  `verify_83_freshseed.py` (seed 20261277) — §8.3 tree bound + signed
  extension + randomised theorem checks.
- `verify_85_constants.py` (seed 20261209) — §8.5 constants table.
- `verify_86_sic.py` (seed 20261210) — §8.6 SIC cases.
- `NQE_Cores.lean` — Lean 4.36.0 / Mathlib fc4f59e cores (see §4 below).

---

## Record 1 — Theorem 8.1 (finite Jensen stability on D_d)

**Statement (transcribed, Standalone §8.1).** Let `d ≥ 2`, let `V` be any
normed real vector space, and let `T : D_d → V` be any map, with `Δ(T)`
the binary Jensen defect over all `λ ∈ [0,1]` and
`E(T) = inf_A sup_ρ ‖T(ρ) − A(ρ)‖` the distance to affine maps. Then
`E(T) ≤ C_d · Δ(T)`, where `C_d = (1 + M) + (1 + 2M)⌈2 log₂ d⌉` with
`M = (d² − 1)(d − 1)`. In particular `C₂ ≤ 18` and `C₃ ≤ 149`. The bound
is attained by the affine map matching `T` at the vertices of the
inscribed regular simplex of §8.2. If `Δ(T) = ∞` the statement is
vacuous; if `Δ(T) < ∞` then `sup_ρ ‖T(ρ) − A(ρ)‖ ≤ C_d Δ(T)`.

**Proof parts (named).**

- **8.2.1 Inradius/circumradius lemma.** `‖ρ − c‖₂² = Tr(ρ²) − 1/d`;
  circumradius `R = √((d−1)/d)` (pure states); inradius
  `r = 1/√(d(d−1))` (boundary rank ≤ d−1 ⇒ `Tr(ρ²) ≥ 1/(d−1)` by
  Cauchy–Schwarz on nonzero eigenvalues); `R/r = d − 1`; `B(c,r) ⊆ D_d`.
- **8.2.2 Signed barycentric coordinates; negative mass.** For the
  regular simplex `u₀…u_N` (`⟨u_i,u_j⟩ = −1/N`, `Σu_i = 0`),
  `v_i = c + r u_i`, coordinates
  `α_k = (1 + (N/r)⟨x−c, u_k⟩)/(N+1)`; negative mass `S₋ ≤ M`.
- **8.3.1 Tree bound.** For `y ∈ S = conv{v_i}` with weights `p_i`, any
  full binary merging tree gives `‖e(y)‖ ≤ (weighted average depth)·Δ
  ≤ ⌈2 log₂ d⌉·Δ`, via `D(n) = defect(n) + (w_a/w)D(a) + (w_b/w)D(b)`
  and induction from the leaves.
- **8.3.2 Signed extension.** With `S₊ = 1 + S₋` and `y₊, y₋` the
  positive/negative barycentres,
  `‖e(x)‖ ≤ S₊·Δ + S₊·‖e(y₊)‖ + S₋·‖e(y₋)‖`; with `S₋ ≤ M` this
  assembles to `C_d`.

**Verification evidence (this pass).**

- 8.2.1: `‖ρ−c‖² = Tr(ρ²) − 1/d` symbolic for d = 2..6 and numeric on
  1,200 random matrices (max err 9.26e-16). CS identity symbolic
  m = 1..6. `R/r = d−1` exact for d = 2..5; sampled min `Tr(ρ²)` over
  rank ≤ d−1 states matches `1/(d−1)` (d=5 sampled min 0.250982 ≥
  0.250000, uniform state attains it). `B(c,r) ⊆ D_d` sampled d = 2..5
  (min eigenvalue seen ≥ 9.13e-07, all PSD). All PASS.
- 8.2.2: simplex Gram exact (rational) for N = 3, 8, 15, 24 (diag 1,
  off-diag −1/N, Σu_i = 0). Barycentric formula: symbolic inner-product
  identity PASS; reconstruction of random ρ to ≤ 1.11e-15 (d = 2..4);
  vertices in D_d at distance r. `‖U‖² = j(N+1−j)/N` exact for
  N = 3..35. `S₋ ≤ M′_d` sampled on D_d and on the ball (d = 2..4):
  worst sampled S₋ 0.5000 / 2.3404 / 5.0760 vs M′ 0.5000 / 2.3665 /
  5.3264 (M = 3 / 16 / 45). All PASS.
- 8.3.1: D(n) recursion identity exact on 300 random trees (exact ℚ);
  `Σ_internal w_n = Σ p_i·depth_i` exact; Kraft counts + average depth
  ≤ ⌈log₂ L⌉ for L = 2..64; τ values exact (τ(9) = 29/9 etc.); Huffman
  average depth ≤ τ(n) on 500 random weightings (exact). All PASS.
  **Line-by-line read of the manuscript induction (this pass): SOUND.**
  Each step checked: merge defect ≤ Δ by definition (λ = w_a/w);
  D(n) identity by direct substitution (weights telescope p_i/w);
  triangle inequality; induction from leaves (D = 0) with coefficient
  w_n per internal node (path product telescopes to w_n since w_root =
  1); `Σ w_n = Σ p_i depth_i` by ancestor counting; D(root) = e(y)
  since A matches T at vertices; Kraft counts n_{k−1} = 2^k − L,
  n_k = 2L − 2^k verified (L = 9: 7 and 2, giving 29/9). One
  presentational point, not a gap: the tree must be built on the
  support {p_i > 0} (a zero-weight subtree would divide by w_n = 0);
  restricting to the support changes nothing. Δ = ∞ case is vacuous
  as stated.
- 8.3.2 + theorem: randomised checks, 25 settings (d = 2,3,4 inscribed
  simplex × 5 map modes: scalar/vector × smooth/discontinuous +
  independent-values; plus d = 2,3 SIC settings under Record 3), 400
  trials per setting = 10,000 theorem trials, seed 20261208: **0
  failures**. Worst observed ratios ‖e(x)‖/Δ: d=2 ≤ 3.474 (bound 18),
  d=3 ≤ 4.957 (bound 149), d=4 ≤ 8.808 (bound 410). Tree and extension
  margins ≥ 0 in every trial (tightest 0.0000 at equality cases).
  Fresh-seed replication (seed 20261277, same 25 settings × 400):
  **0 failures**, worst d=3 SIC ratio 1.762 (bound 9). The manuscript's
  illustrative observed ratios (2.68 for d=2, 4.07 for d=3) are
  setting-dependent samples, not theorem claims; this pass's settings
  give 3.474 / 4.957 — both far inside the proved bounds either way.
- Constants: `C₂ = (1+3) + (1+6)·2 = 18`, `C₃ = (1+16) + (1+32)·4 =
  149`, `C₄ = 410` recomputed exactly (Part IV column, §8.5 check C4:
  all PASS).

**Honest status.** Complete proof in manuscript; every algebraic step
independently recomputed exactly; randomised checks at 400/setting × 2
seeds with zero failures; abstract cores Lean-checked (§4). The
constant is crude and **not claimed sharp** (manuscript §8.4 says so;
observed ratios are ~5–30× inside the bounds). `human_refereed:
false` — no human specialist review has taken place (manuscript §8.4
states this plainly). Eigenvalue facts about D_d (Tr(ρ²) bounds,
B(c,r) ⊆ D_d) are hand-proved in the manuscript and numerically
checked here; they are hypotheses, not theorems, in the Lean file.

---

## Record 2 — Theorem 8.5 (sharpened general constant)

**Statement (transcribed, Standalone §8.5).** For any map
`T : D_d → V` into any normed space, `E(T) ≤ C_d · Δ(T)` with
`C_d ≤ (1 + M′_d) + (1 + 2M′_d)·τ_d`, where
`M′_d = max_{0≤j≤N} (−j + (d−1)√(Nj(N+1−j)))/(N+1)` (in particular
`M′_d ≤ (d−1)√N/2`, the clean form) and `τ_d = L + b/d²` with
`L = ⌊log₂ d²⌋`, `b = 2^{L+1} − d²` (Huffman tree factor). Table 2
(clean form / exact j-maximum form / Part IV): d=2: 7.33 / 5.50 / 18;
d=3: 25.28 / 21.84 / 149; d=4: 57.29 / 52.94 / 410; d=5: 108.01 /
102.92 / 1062; d=6: 175.49 / 169.82 / 2282; d=7: 264.17 / 258.05 /
3751; d=8: 368.15 / 361.67 / 5740. Headline: **C₃ ≤ 25.28** (clean),
21.84 (exact-j).

**Proof parts.** Sharpened negative-mass lemma (S₋ ≤ M′_d via
`‖U‖² = j(N+1−j)/N` and Cauchy–Schwarz, replacing the crude
per-coordinate bound); Huffman tree-factor lemma (τ_d replaces
⌈2 log₂ d⌉; Lemma H applied to §8.3, valid for any full binary tree).

**Verification evidence (this pass).**

- Symbolic re-derivation: S₋ closed form, ‖U‖² identity, (N/r)R =
  N(d−1), AM–GM step, (N/r)R‖U‖ = (d−1)√(Nj(N+1−j)) — all PASS.
- Exact j-maxima recomputed: M′₂ = 1/2 (j=1); M′₃ = −4/9 + 8√10/9 ≈
  2.366469 (j=4); M′₄ = −7/16 + 9√105/16 ≈ 5.326410 (j=7); M′₅ =
  −12/25 + 48√26/25 ≈ 9.310117 (j=12); M′₆ = −17/36 + 5√11305/36 ≈
  14.295135 (j=17); M′₇ = −24/49 + 720√2/49 ≈ 20.290485 (j=24); M′₈ =
  −31/64 + 21√7161/64 ≈ 27.282446 (j=31). Manuscript values (d=2,3,4)
  match exactly. Clean form ≥ exact form for d = 2..8: PASS.
- τ_d exact: τ₂=2, τ₃=29/9, τ₄=4, τ₅=118/25, τ₆=47/9, τ₇=279/49,
  τ₈=6 — matches manuscript.
- Table 2 exact recomputation: all exact forms reproduce (C_clean and
  C_exactj as exact expressions; Part IV column 18/149/410/1062/2282/
  3751/5740 all PASS). Random ball sampling vs M′_d (20,000 pts each,
  d=2..5): worst S₋ 0.4974 / 2.2810 / 5.0063 / 8.6367 vs M′ 0.5000 /
  2.3665 / 5.3264 / 9.3101 — PASS.
- Randomised theorem checks against the 8.5 constants are in Record
  1's evidence (same 25 settings; bounds 5.50 / 21.84 / 52.94 used):
  0 failures, worst ratios 3.474 / 4.957 / 8.808.

**Discrepancies (printed-table rounding — see §5).** Four printed
decimals in Table 2 are rounded *down* below the exact constant, so
as printed "C_d ≤ …" claims they are marginally false: d=2 clean
7.33 (exact 7.330127), d=5 clean 108.01 (exact 108.010692), d=6
exact-j 169.82 (exact 169.822103), d=8 exact-j 361.67 (exact
361.671796). The exact expressions are correct; the headline
constants C₃ ≤ 25.28 (exact 25.278291) and C₂ ≤ 5.50 (exact) are
valid. Lab record must carry the exact forms (or corrected decimals
7.34 / 108.02 / 169.83 / 361.68), not the printed ones.

**Honest status.** Proof complete in manuscript; constants recomputed
exactly and independently; the only defects are the four
rounding-direction slips above (≤ 0.0021, presentation-level; the
theorem's exact forms stand). Constant still crude, not claimed
sharp (manuscript Table 2 note). `human_refereed: false`.

---

## Record 3 — Theorem 8.6 (SIC-POVM sharpened constants, d = 2, 3)

**Statement (transcribed, Standalone §8.6).** For every map
`T : D_d → V` into any normed real vector space `V` (no continuity
assumed), `E(T) ≤ 4·Δ(T)` for d = 2 and `E(T) ≤ 9·Δ(T)` for d = 3.
In particular `C₂^{op,1} ≤ 4` and `C₃^{op,1} ≤ 9` for operator-valued
maps into (Herm_d, ‖·‖₁).

**Proof parts.** Replace the inradius-r simplex by a SIC-POVM regular
simplex on the circumsphere (Hesse SIC for d=3; Bloch tetrahedron for
d=2 — both exhibited explicitly, so no SIC-existence conjecture is
assumed). Barycentric coordinates α_k = (4/3)Tr(ρv_k) − 1/3 (d=3),
α_k = (3/2)Tr(ρv_k) − 1/2 (d=2); α_k ≥ −1/3 (resp. −1/2) from
Tr(ρv_k) ≥ 0. Negative mass S₋ ≤ m_j = min(j/3, (−j+√(8j(9−j)))/9)
(d=3), max m_j = 1 at j=3. Signed extension + Huffman factors give
‖e(ρ)‖/Δ ≤ (1+m_j)(1+τ(9−j)) + m_j·τ(j) =: B_j ≤ 9, with B₃ = 9
exactly; d=2 analogously B₁ = 4 exactly.

**Verification evidence (this pass, all exact rational/symbolic
unless stated).**

- Hesse SIC d=3: ω²+ω+1=0; unit norms; |⟨ψ_j|ψ_k⟩|² = 1/4 for all 81
  pairs exact; Σv_k = 3I₃; Tr(v_jv_k) = 1/4; centred Gram diag 2/3,
  off-diag −1/12; G = (3/4)I − (1/12)J; G² = (3/4)G; trace(G) = 6
  (rank 8); ‖v_k − c‖² = 2/3 = R². All PASS.
- Barycentric formula: derivation Tr(ρv_j) = 1/4 + 3α_j/4; exact
  reconstruction on v₀, v₅, I/3, |0⟩⟨0|, diag(1/2,1/3,1/6) and 5
  random rational ρ; α(v₀) = e₀. All PASS.
- m_j table exact: m₀=0, m₁=1/3, m₂=2/3, m₃=1, m₄=−4/9+4√10/9≈0.961012,
  m₅≈0.849901, m₆=2/3, m₇≈0.398112, m₈=0; max = 1 at j=3, attained at
  ρ=|0⟩⟨0| (alphas verified exactly). Tr(ρv_k) ≥ 0 on 3,000 random ρ
  (min 0.00e+00). All PASS.
- B_j exact: B₀=29/9, B₁=16/3, B₂=149/21, **B₃=9 exactly**,
  B₄=1+12√10/5≈8.589466, B₅≈7.589466, B₆=56/9, B₇≈3.933685, B₈=1;
  all B_j ≤ 9 exact, max uniquely at j=3. All PASS — **C₃ ≤ 9
  confirmed exactly**.
- Bloch tetrahedron d=2: unit norms; |⟨ψ_j|ψ_k⟩|²=1/3; Σv_k=2I₂; Gram
  diag 1/2, off-diag −1/6; reconstruction exact; m₁=1/2,
  m₂=(√3−1)/2, m₃=0; **B₁=4 exactly**, B₂=1/2+3√3/2≈3.098076 < 4;
  all B_j ≤ 4 exact. All PASS — **C₂ ≤ 4 confirmed exactly**.
- Randomised: S₋ ≤ m_j on 5,000 random ρ each for d=3 and d=2 (min
  gap 0.0000, no violation); theorem-level randomised checks in
  Record 1's 25 settings include the SIC settings (bounds 4.00 /
  9.00): worst ratios 3.150 (d=2), 2.772 (d=3), 0 failures, both
  seeds.

**Honest status.** Analytic proof complete in manuscript; every
exact identity and case evaluation independently recomputed exactly;
both headline constants attained as exact maxima (B₃ = 9, B₁ = 4), so
the constants are sharp *for this proof route* (the true optimal
constants remain open — manuscript §12). SIC existence is not assumed
for d=2,3 (explicit vectors). `human_refereed: false` (manuscript:
"awaiting human specialist review").

---

## §4 Lean formalisation (NQE_Cores.lean)

File: `NQE_Cores.lean` (1,050 lines, SHA-256
`f2c57e83e39eed055480a7b91a7f9c7c5880d0d11ed0a5c4868fc8abe0761d10`).
Toolchain: Lean 4.36.0, Mathlib fc4f59e, compiled with
`lake env lean` against the pre-built Mathlib `.olean` cache
(upstream proofs not recompiled from source). **Result: exit 0, no
errors, no `sorry`** (`lean-compile.log`). `#print axioms` on all 32
theorems (`lean-axioms.log`): every theorem depends only on the
standard axioms `propext`, `Classical.choice`, `Quot.sound`
(`M_values`, `C81_values`: `propext` only). No `sorryAx` anywhere.

**What is Lean-checked (abstract cores — the density-matrix
geometry of D_d itself is NOT formalised; see honesty note below):**

- *Part 1 (τ, Kraft, 8.1 constants):* `tauOf_values` (τ(4)=2,
  τ(9)=29/9, τ(16)=4, τ(25)=118/25, τ(36)=47/9, τ(49)=279/49,
  τ(64)=6 as exact rationals), `kraft_depth_sum` (Kraft counts
  n_{k−1}=2^k−L, n_k=2L−2^k and the depth sum), `tauOf_bounds`
  (L ≤ τ ≤ L+1), `tauOf_mono_same`, `tauOf_mono` (τ monotone in n),
  `M_values` (M = 3, 16, 45, 96, 175, 288, 441), `ceil_logb_two_eq`,
  `C81_values` (C₂=18, C₃=149, C₄=410, …), `ceil_two_logb_values`
  (⌈2 log₂ d⌉ = 2,4,4,5,6,6,6).
- *Part 2 (8.5):* `gOf_le_clean` (g_d(j) ≤ (d−1)√N/2 for all j ≤ N,
  the AM–GM step, fully general), `gOf_le_max_aux` (the squared
  comparison lemma: g_d(j) ≤ g_d(j*) from the two numeric conditions
  at j*), `gOf_max_d2..d8` (exact maxima M′₂=1/2,
  M′₃=−4/9+8√10/9, M′₄=−7/16+9√105/16, M′₅=−12/25+48√26/25,
  M′₆=−17/36+5√11305/36, M′₇=−24/49+720√2/49,
  M′₈=−31/64+21√7161/64, each for all j ≤ N), `table2_clean` and
  `table2_exact` (Table 2 with the corrected decimals 7.34, 108.02,
  169.83, 361.68 in place of the four mis-rounded print values).
- *Part 2b (8.6 numerics):* `tauR_spec` (τR n = tauOf ⌊log₂ n⌋ n for
  1 ≤ n ≤ 9), `m3_values` (all nine m_j for d=3, incl. m₃=1,
  m₄=−4/9+4√10/9), `B3_values_le` (B₁=16/3, B₂=149/21, **B₃=9**,
  B₄=17/5+27/5·m₄, B₅=12√10/5, B₆=56/9, B₇=−16/9+136√7/63, B₈=1,
  and ∀j∈[1,8], B_j ≤ 9), `m2_values`, `B2_values_le` (**B₁=4**,
  B₂=1/2+3√3/2, B₃=1, ∀j∈[1,3], B_j ≤ 4).
- *Part 3 (abstract inner-product cores):* `norm_sum_sq_of_gram`
  (‖Σ_{k∈s} u_k‖² = a|s| + b|s|(|s|−1) for Gram (a,b)),
  `sum_eq_zero_of_gram`, `eq_zero_of_mem_span_of_orth`,
  `simplex_barycentric` (for Gram (1,−1/N): Σα_k = 1 and
  r·Σα_k u_k = x for x ∈ span(u) — Lemma 8.2.2's algebraic core),
  `simplex_neg_mass` (S₋ ≤ (N/r)R crude and
  S₋ ≤ (−j + (N/r)R√(j(N+1−j)/N))/(N+1) sharp, for ‖x‖ ≤ R — the
  cores of Lemmas 8.2.2 and 8.5), `simplex_neg_mass_gOf` (with
  R = (d−1)r: S₋ ≤ N(d−1) and S₋ ≤ g_d(j) ≤ M′_d), `sic_barycentric`
  (generic Gram (a,b), a+(n−1)b=0, p(a−b)=1: Σα_k=1, Σα_k u_k = x,
  S₋ ≤ j(pc−1/n) and S₋ ≤ p√a·√(j(a+b(j−1))) − j/n given ‖x‖² ≤ a
  and ⟪x,u_k⟫ ≥ −c — the algebraic core of Theorem 8.6 for both
  d=2 and d=3).

**Honesty note (scope of the Lean claim).** The Lean file proves the
abstract inner-product and arithmetic cores. It does **not**
formalise: the density-matrix geometry (Tr(ρ²) bounds, inradius,
B(c,r) ⊆ D_d, existence of the regular simplex in Herm_d), the
Hesse/Bloch SIC vectors as matrices, or the tree-induction assembly
of §8.3 as a single theorem (its algebraic ingredients — Kraft
counts, τ values/monotonicity, the D(n) recursion identity — are
checked exactly in Python and the τ/Kraft parts in Lean). In
`simplex_barycentric`/`sic_barycentric`, x ∈ span(u) and the
Tr(ρv_k) ≥ 0 input (as ⟪x,u_k⟫ ≥ −c) are hypotheses. The Lab chip
must therefore read "abstract cores Lean-checked", not "theorem
fully formalised". The hand proof in the manuscript covers the
non-formalised parts and was re-read line-by-line in this pass
(§8.3.1 verdict above; §8.2/8.3.2/8.5/8.6 steps recomputed exactly
in Python).

**Compile fixes made in this pass** (the file as received did not
compile: 57 errors; no theorem statement was changed — verified by
diff; the only statement-level edit is marking `tauR`
`noncomputable`):
1. `gOf_le_max_aux`: `Real.sq_sqrt (by positivity)` side goals
   (positivity cannot see j ≤ N) replaced with explicit
   `mul_nonneg` proofs using hj/hjs.
2. `gOf_max_d2..d8`: square-root identities were stated as
   `√↑(N * j* * (N + 1 - j*))` (Nat cast of the whole product),
   which never occurs in goals (goals carry per-factor real casts);
   restated in real form, proved via `sqrt_eq_of_sq`/`sqrt160`
   etc.; the three side conditions per d discharged with explicit
   two-sided sqrt bounds (`Real.le_sqrt_of_sq_le`,
   `Real.sqrt_le_sqrt`); final step via `le_of_eq`/`field_simp`/
   `ring`. One stray `norm_num` that closed its goal early removed
   (d=2).
3. `m3_values` j=2: `nlinarith` could not prove 2/3 ≤ (−2+4√7)/9;
   supplied 2 ≤ √7 explicitly; trailing cast goal closed.
4. `norm_sum_sq_of_gram`: `Finset.sum_ite_eq'` → `sum_ite_eq`
   (if-orientation); final step rewritten as a `calc` (rw with a
   `sum_congr` term did not unify).
5. `eq_zero_of_mem_span_of_orth`: `Submodule.mem_orthogonal.mp`
   (unknown constant in this Mathlib) →
   `Submodule.inner_left_of_mem_orthogonal`.
6. `simplex_barycentric`: removed a tactic after `rw` had closed
   its goal; `Finset.sum_eq_add_sum_diff_singleton` (removed name)
   → `Finset.add_sum_erase` + `sdiff_singleton_eq_erase`; a
   `congr 1` that split a product into two false goals replaced by
   an explicit sum identity + `ring`; `field_simp` leftovers closed
   with `push_cast`/`ring`.
7. `simplex_neg_mass`: the crude-bound calc used `rw [...] at *`
   (failed); rewritten with a sign case-split on (N/r)R − 1 and
   `div_le_iff₀`. `hUnorm`: `push_cast [Nat.cast_sub ...]` (omega
   side goal on reals) removed — the subtraction is real, `ring`
   suffices after `field_simp`.
8. `simplex_neg_mass_gOf`: `Nat.cast_sub hd` (hd : 2 ≤ d gives
   ↑(d−2)) → `Nat.cast_sub (1 ≤ d)`; the √-identity rebuilt via
   `Real.sqrt_div`, `div_eq_iff`, and `linear_combination` with
   `Real.mul_self_sqrt`; added `dsimp only` + `set` so the filter
   finset is an atom (previously `ring` normalised inside the
   filter predicate inconsistently and could not close goals).
9. `sic_barycentric`: `(0 : Fin n)` literals (no OfNat instance for
   variable n) → `⟨0, hn⟩`; `sum_ite_eq` → `sum_ite_eq'`;
   `hpart1` rewritten (the original ∀-identity was malformed):
   term split p·⟪x,u_k⟫·(if k=j then a else b) = p·b·⟪x,u_k⟫ +
   (if k=j then p(a−b)⟪x,u_j⟫ else 0), then `sum_ite_eq'` +
   `Finset.mul_sum`; `hUnorm` cast case-split replaced by `ring`;
   trailing `ring` after a closing `field_simp` removed.

---

## §5 Discrepancy log

1. **Table 2 rounding direction (4 cells).** Printed decimals below
   the exact constants (manuscript Table 2, header "C_d ≤"): d=2
   clean 7.33 vs exact 7.330127 (short by 0.000127); d=5 clean 108.01
   vs 108.010692 (0.000692); d=6 exact-j 169.82 vs 169.822103
   (0.002103); d=8 exact-j 361.67 vs 361.671796 (0.001796). Exact
   expressions all reproduce; corrected decimals (round up): 7.34,
   108.02, 169.83, 361.68. No other manuscript number failed to
   reproduce.
2. **Observed-ratio illustrations.** Manuscript §8.3 reports worst
   observed ratios 2.68 (d=2) / 4.07 (d=3) from its own check script;
   this pass's settings give 3.474 / 4.957. Setting-dependent
   samples, not theorem claims; no proved statement is affected.
3. **8.3.1 presentational point.** The tree-bound proof should state
   the merging tree is built on the support {p_i > 0}; as written a
   zero-weight subtree would divide by w_n = 0. Repair is one clause;
   the mathematics is unaffected.

No other discrepancies. In particular: all τ values, M′_d exact
forms, Part IV constants (18/149/410/1062/2282/3751/5740), the m_j
and B_j tables, B₃ = 9 and B₁ = 4 reproduce exactly.

# WS-H Item Inventory — Paper Doc vs Research Lab (Cycle 23)

Source: fresh export `paper-doc-export.txt` (this directory), from Doc
`1_-K9cD3la-YI4AsjpRJNCY1PCZZMEXmqMXDkr-aH9vs`
("From Grokking to Geometry: New Discoveries in Intelligence and Mathematics"),
modified 2026-12-02T19:49:35.636Z (Drive `files get`, `doc-meta.json`).
Line numbers below are export line numbers (line 1 = section break; one
Doc paragraph per line thereafter).

Counting convention: an "item" is any Doc unit carrying a proved /
claimed-proved / measured / conjectured status label that a completeness
check must account for. Appendix C open problems (all labelled OPEN) are
listed separately and not counted as proved claims.

## A. Included in Research Lab (39 items)

| Doc item | Lab id | Part-level status (vs current Doc text) | Doc location |
|---|---|---|---|
| Proposition 1.1 Fourier Gauge Freedom | RL-001 | Proved (inline proof) | L70 (§1.2) |
| Proposition 1.2 Automorphism Collapse | RL-002 | Proved (inline proof) | L71 |
| Proposition 1.3 Compression–Intervention Asymmetry | RL-003 | Proved for global optima; SGD trajectory OPEN | L72 |
| §1.5.1 BLCA Curvature Law | RL-004 | Proved exact calculation; measured CONFIRMED | L112 |
| §1.5.2 Dual k=1 Ablation | RL-005 | Proved exact calculation; measured CONFIRMED | L113 |
| §2.3 Uniform-Gauge Null | RL-006 | Proved by exact calculation (C(48,8)=377,348,994; E[J]=0.0959, 1-pinned 0.1511) | L498, body L500 |
| Theorem 2.6 Blind-Spot Shell | RL-007 | Proved; part (3) escape proved for oblivious attacks | L511 (§2.6 L510) |
| Theorem 2.7 Conditional Residual Consistency | RL-008 | Proved | L517 (§2.7 L516) |
| Theorem 3.1 Rank-Amplification Mirage | RL-009 | Proved conditional on c_BR=0 + matched norms (measured c_BR=0.001); explicit "Proof (checked by hand)" | L130, statement L145, proof L152 |
| Theorem 3.2 Rank-2 Circle Criterion | RL-010 | Proved; explicit "Proof (checked by hand)"; Lean algebraic core compiled | L164, statement L168, proof L173 |
| Theorem 3.5 Phase-Offset Gauge | RL-011 | Proved (derivation inline) | L194 |
| Theorem 3.6 Anti-Commutative Locking | RL-012 | Part (1) conditional on linear-difference encoding; Part (2) proved | L198 |
| Theorem 3.7 Channel Demultiplexing | RL-013 | Proved | L202 |
| Theorem 3.8 Symmetry-Projection Denoising | RL-014 | Proved ("Jensen" = Jensen's inequality, classical) | L206 |
| Theorem 3.9 Group-Orbit Jensen Denoising | RL-015 | Proved; Check 3.9A refinement concerns residue, not elimination | L210 |
| Theorem 3.10 Circulant–Bias Decomposition | RL-016 | Decomposition proved + CONFIRMED; output-bias-dominance hypothesis FALSIFIED (Check 3.10 falsifier TRIGGERED) | L214, check L215 |
| Theorem 3.10B 2D Fourier Support | RL-017 | Proved | L217 |
| Theorem 3.10C Row-Frequency Rank Bound | RL-018 | Proved | L221 |
| Theorem 3.11 Bilinear 2D DFT Factorization | RL-019 | Proved | L225 |
| Theorem 3.12 W_mod^* Projection | RL-020 | Part 1 proved; Part 2 conditional on mutual orthogonality | L231 |
| Theorem 3.13 W_mod^† Projection | RL-021 | Part 1 proved; Part 2 conditional | L237 |
| Theorem 3.14 DC-Augmented Orthogonalization | RL-022 | Part 1 proved; Part 2 conditional | L241 |
| Theorem 3.15 Z_2 Cancellation & Strided-Shift | RL-023 | Exact core proved; O(1/m) scaling restated as Conjecture 3.15-S (separate, §B) | L245 |
| Theorem 3.16 Orbit-Spectrum & Aliasing Law | RL-024 | Parts 1–2 proved; Part 3 conditional on measured orbit spectrum | L250 |
| Theorem 3.17 Parseval Transfer Identity | RL-025 | Parts 1–2 proved; Part 3 conditional on §3.4 packing measurement | L255, Part 3 L261 |
| Theorem 3.18 Rounding Law & Gauge Trap | RL-026 | Parts 1–2 proved; Part 3(i)–(ii) exact, (iii) conditional | L268 |
| Theorem 3.19 BLCA Universality & Floors | RL-027 | Proved (floors 45/529, 1519/12167, 89/529 at L285) | L281 |
| Theorem 3.20 Latin-Square Anti-Correlation | RL-028 | Proved | L294 |
| Theorem 3.21 Group-Cayley Anti-Correlation | RL-029 | Part 1 proved; Part 2 separation refined to quantitative by Check 3.21 | L307 |
| Theorem 3.22 Training-Marginal Bias Identity | RL-030 | Part 1 proved exact; Part 2 refuted-as-identity (REFINED, "does NOT hold identically") | L321, Part 2 L325 |
| Theorem 3.23 Row/Column-Degree Expansion | RL-031 | Part 1 proved; Part 2 sd wrong ~4.8× (REFINED); Part 3 FALSIFIED as smooth-profile claim | L339, verdict L353 |
| Theorem 3.24 Uniform-Split Variance Law | RL-032 | Part 1 proved exact core; Part 2 proved conditional on logit-decomposition + Gaussian/logistic noise model (premise explicit at L363) | L359 |
| Theorem 3.25 QR Fiber Multiplicity | RL-033 | Part 1 proved exact (3.452 ceiling); Part 2 conditional on Gaussian margin | L376 |
| Theorem 3.26 Sign-Even/Odd Decomposition | RL-034 | Part 1 proved; Part 2 proved for symmetric additive fiber kernels; Lean core compiled | L395 |
| Theorem 3.27 DC Inflation & Arc-Cosine | RL-035 | Parts 1–2 proved; Part 3 invariance exact, y_1 lift conditional | L411 |
| Theorem 3.28 Klein-Four Decomposition | RL-036 | Parts 1–2 proved; Part 3 exact partition + probit scaling; Lean bundle present, does not compile as published | L433 |
| Theorem 3.29 Odd-Odd Identity | RL-037 | Parts 1–2 proved as corrected (self-audit fixes at L728); Part 3 orthogonality proved, alignment implication FALSIFIED | L451, Part 3 L459 |
| Theorem 3.30 (adjudicated) | RL-038 | Surviving: v2 Part 2 leakage identity proved; v2 Part 3 held-out anti-correlation confirmed; v1 Part 2 corrected identity proved. Falsified: v1 Part 1, v1 Part 3, v1 Part 2 as written, v2 Part 1 quantitative mapping (algebra exact) | Canonical §3.30 L465–L485 (drafts L469/L471; verdict L485); draft texts in tail L770/L819 |
| Theorem 3.31 6-Cell Twin-Response | RL-039 | Parts 1–2 proved (Part 2 for thresholded detectors); Part 3 CONDITIONAL on memorization strength; Lean bundle compiles as published | Tail block L1077–L1159, statement L1087 (no canonical §3.31 heading in body — see report note) |

Section-numbering note: Doc §3.2 contains Theorem 3.1 and §3.3 contains
Theorem 3.2; §3.4 contains no theorem. "Theorem 3.3" and "Theorem 3.4"
have zero occurrences in the export.

## B. Excluded — accounted for, not in Lab (32 items)

| Doc item | Reason category | Evidence (export) |
|---|---|---|
| NQE Theorem 8.1 | Statement/proof not in Doc body (number-only listing) | L43 listing; no statement/proof block anywhere in export |
| NQE Theorem 8.2.1 | Same | L43 |
| NQE Theorem 8.2.2 | Same | L43 |
| NQE Theorem 8.3.1 | Same | L43 |
| NQE Theorem 8.3.2 | Same | L43 |
| NQE Theorem 8.5 | Same | L43 |
| NQE Theorem 8.6 | Same (abstract mention only) | L43; abstract L612 names 8.6/8.7 without statement/proof |
| NQE Theorem 8.7 (Jensen stability) | Jake quarantine until human review (stays out) | Only Doc-body trace: Figure 10 caption L656; absent from Lab data (token scan clean) |
| CCA frozen v1.9.3 pair verification | Software verification record, not a proved theorem; Gate 4 BLOCKED | L43 (verify_all 14/14, SHA256SUMS 31/31, Gate 3 PASS); L612 Gate 4 BLOCKED |
| EMO Theorem 5.1 | DRAFT/CONDITIONAL, open gaps G1–G6/C1–C3; no statement/proof in body | L44; L612; App C L626 |
| NQE c_3 = 5/3 | Conditional; paper states NOT in this paper | L44; cf. Green κ(2)=5/3 citation L630 |
| Finding 1.1 | MEASURED | L86 |
| Finding 1.2 | MEASURED | L91 |
| Finding 1.3 | MEASURED, FALSIFIED as stated | L95 |
| Finding 1.4 | OPEN (untestable as designed) | L98 |
| Finding 1.5 | MEASURED / FALSIFIED (Strong Symmetry Erasure) | L101 |
| Finding 1.6 | MEASURED | L105 |
| §1.5.3 k* Ablation | MEASURED — REFINED, not confirmed | L114 |
| §1.5.4 k=1 Ablation | MEASURED — REFINED | L115 |
| §1.5.5 Pure-k=1 Backbone | MEASURED — REFINED | L116 |
| §2.5 Backbone-Only Platonic Alignment | MEASURED principle; mechanism proved as Theorem 3.1 (RL-009) | L506 |
| §3.4 Anti-Intermodulation Packing | MEASURED; siloing interpretation WITHDRAWN; mechanism CONJECTURE; boundary OPEN | L180, L189–L191 |
| §4 Spectral Alignment Depth | Reporting standard / definition (adopted), not a proved result | L521, definition L527, rule L535 |
| §5 Task-Frequency Interference | LABELLED HYPOTHESIS, one measured instance | L543, L545, criteria OPEN L560 |
| Conjecture 3.15-S | Labelled CONJECTURE (recorded on RL-023 card, not proved content) | L246 |
| Track 9 / §5.4 Context-Keyed Superposition | MEASURED corpus result (n=5,726) | L570, result L574; queued note L40 |
| §6 Exp. 2 "Exact mathematics (PROVED)" | Standard Pythagoras/sphere/Householder identities stated as protocol background; same content proved as Theorem 2.6 (RL-007) | L584 |
| §6 Exp. 3 "Exact arithmetic foundations (PROVED)" | Standard known arithmetic (commas 531441/524288, 81/80, 128/125) as background | L588 |
| "Theorem 9.3" | Reference-list artifact: Nielsen & Chuang citation (Fuchs–van de Graaf), not a paper result | L630 (Appendix D) |
| Thm 3.1 "Implication (PROVED)" paragraph | Interpretive corollary of RL-009's formula (weight × r_eff(R)); no separate proof — follows directly from L145/L152 | L162 |
| Corollary: Zero-Preference under h_{−−} Ablation | Subsumed in RL-038 adjudicated item (3): corrected identity + ablation E[M_flip]=0 | L782 (in 3.30 v1 draft, tail) |
| Pure-Memorizer √(2/3) Corollary | Subsumed in RL-038 item (2) held-out anti-correlation; kernel named in RL-038 lean_details (thm330_pure_memorizer_v4_cosine_sq = 2/3) | L833 (in 3.30 v2 draft, tail) |

## C. Open / conjectured material (not proved claims — not counted above)

- Appendix C (L624–L627): Part I hypotheses/open items (Task-Frequency
  Interference, Compression–Intervention Split, pigeonhole boundary
  d=2|K|, BLCA universality) and Part II open items (EMO gaps incl.
  "φ_M ERR-freedom lemma, which could NOT be proved"; NQE c_9/C_3^scalar
  OPEN; CCA a_2/a_3 parked; Gate 4 BLOCKED). All labelled OPEN.
- §6 Experiments 2–8 protocols: LOCKED/QUEUED designs (L578–L604);
  predictions labelled CONJECTURE until run (e.g. L585).
- §5.3 promotion criteria OPEN (L560–L564).
- Lemmas: zero occurrences of "Lemma" as a proved item in the export
  (the only lemma mention is the unproved φ_M ERR-freedom lemma, App C).
- Q.E.D./∎ markers: none; proofs are inline "Proof:"/"Proof (checked by
  hand)" blocks (L70–L72, L152, L173) or derivations inside theorem
  statements — all mapped in §A.

## D. Totals

- Doc items inventoried: **71** = Lab 39 (§A) + excluded/accounted 32 (§B)
  + missing **0**.
- Every Doc unit labelled PROVED with proof text present maps to exactly
  one RL id in §A, except the two §6 background identities (standard
  mathematics, §B) whose content is subsumed by RL-007 / classical
  arithmetic.
- No genuinely missed proved item found; therefore no
  `proposed-additions.json` is produced this cycle.

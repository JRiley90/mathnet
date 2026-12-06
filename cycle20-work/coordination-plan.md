# Cycle 20 Coordination Plan (Muse, 6 Dec 2026)

Base: Cycle 19 model (SHA d2bb4695…, chain 145, 13 theorems) snapshotted in
cycle20-work/base-model-cycle19.json + base-anchor-cycle19.json. Base suites
green (PRE-FLIGHT OK 7/7 verified before build).

## Authoritative design source
Gemini's Cycle 20 audit (shared Doc Part 2, lines 1027–1296 of export).
Where the task brief's paraphrase differs (layer definitions, gate), the
AUDIT wins (task instruction: "follow Gemini's exact layer definitions").

### 6-Layer model (Gemini)
- L1 Literature: established_proof_in_literature present AND ≥2 source parties (T3).
- L2 Structured proof: main proof ≥2 steps + mistakes documented + ancestry_logical.
- L3 Lean: formal_lean_verification present + passing MN-VRF (T6a/T6b/T14).
- L4 Independent re-verification: external party / 2nd assistant. Day-1 ABSENT (0/16).
- L5 Computational checks: model/run_comp_checks.py, SHA-pinned JSON output.
  Cantor: not_applicable (Gemini's note).
- L6 Challenge log: {open, 0 human reviews, 0 critical challenges, entries []}.
- Gate: L1+L2+L3 green AND L6.open_critical_challenges==0; else generator
  refuses ESTABLISHED (UNDER CHALLENGE amber if challenges>0).
- Strength: L1 20, L2 15, L3 25, L4 20, L5 10 (renorm round(earned/90*100)
  if N/A), L6 5+5. Depth k/6 counts present layers (L6 present = log open).
  Expected day-1: depth (15×5+4)/16=4.9; strength 75 (Cantor 72), mean 75.

### Graph v2 (Gemini): Canvas 2D, field columns × foundational-depth rows,
Bézier edges, labels on hover/chain/zoom≥1.35, sr-only a11y mirror,
7-tab inspector, filters (field/technique/strength/formalisation/depth),
meaning-aware search, pin-a-path. Depths verified: sqrt2=4, fta=fermat=3,
euclid-lemma=2, rest 1.

### Levels 0–4: Gemini pilots FTA + √2 (√2 L3 corrected: irrational_sqrt_two
is proved via Nat.Prime.irrational_sqrt → not-is-square at fc4f59e, NOT
multiplicity_odd — disk wins). All 16 get L0/L1 written truthfully from
plain+main proof; L2 = main proof + objectives; L3/L4 derived from formal
records (guard-verified). Provenance per level recorded.

### Batch 2 admissions (declarations grepped at fc4f59e by coordinator)
- MN-THM-000014 harmonic: Real.not_summable_one_div_natCast,
  Mathlib/Analysis/PSeries.lean:355. Field Analysis, level 3.
- MN-THM-000015 am-gm: Real.geom_mean_le_arith_mean2_weighted,
  Mathlib/Analysis/MeanInequalities.lean:389. Field Algebra & series, level 2.
- MN-THM-000016 ivt: intermediate_value_Icc,
  Mathlib/Topology/Order/IntermediateValue.lean:586. Field Analysis, level 4.
- New concept c-cont (continuity & completeness) for IVT.
- Level 4 pathway MN-PTH-000004 + LEVELS n=4 copy (MN-BL-10 unlock).
- Path A guided path (pathways record kind="guided" + branches).
- MN-PRF-000012 Book VI source (MN-BL-07 flag-properly close).

## Workstreams
- WS-A admissions + pipeline hardening (VERIFY_MAX_AXIOMS tight bounds).
- WS-B L5 computational checks (16 theorems).
- WS-C level content + Path A + target queue + Level 4 copy + contribution copy.
- WS-D graph v2 (graph_layout.py + graph_v2.js + Node tests + geometry check).
- Coordinator: model staging + ONE regeneration, generator integration,
  guards R19–R24 + updates, suites, break-proofs, log, backlog, pack.

## Guards (new/updated)
- R19: 6-layer derivations + strength + status-bar recomputation.
- R20: Established gate refusal (scratch-build break-test) + UNDER CHALLENGE.
- R21: graph v2 geometry from LAYOUT JSON + paint order + label contract + mirror.
- R22: View-in-Lean URLs (GitHub permalink fc4f59e + docs pattern; docs
  pattern verified live 6 Dec for Factors + IntermediateValue pages;
  GitHub fetch hit network error — rev pinned in lake-manifest).
- R23: query-engine traceability (Node tests + refusal string).
- R24: light-mode contrast (WCAG AA computed) + toggle/persistence.
- R12/R14/R15/R16 updated; T15+ model checks (challenge_log, comp fields,
  levels, guided pathway schema, queue disjointness).

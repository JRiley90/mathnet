# MATHNET Monograph Phase 3 + Tier 2 figures — Evidence Pack (v32)
14 Dec 2026. Resumed after restart error; on disk only, NOT
deployed/shared. Parent: Gemini audit, then ship decision.
Live remains v31 e5e4d698… (2,062,336B).

## Resume state found
- Writer lock stale: pid=22923 owner=monograph-phase3-build,
  process dead, flock free. Seat reclaimed by resume agent.
- Already applied before restart: apply_phase3.py edits
  (v32 pins, Briefings/Learn mastheads, mono.css Phase 3,
  R49 guard), gen_tier2_figures.py registry 9 -> 20,
  break_r49.py. Build had not run (build1.log empty, no v32).
- Backups: backup/ (pre-Phase-3, SHA256SUMS.txt) +
  backup-resume/ (as-found state, SHA256SUMS.txt).

## Resume fix (glyph gate, 11 Dec)
Archimedean figure used "7·½" / "n·½" — middle-dot
multiplication reads as a decimal at phone size. Replaced
with "7 × ½" / "n × ½" in model/figures.json,
gen_tier2_figures.py, apply_phase3.py and the R49 pin in
test_prototype.py. Zero "·½" remain in those files.

## Build
- `model/generated-prototype-v32.html`, 2,086,212 bytes
  (+23,876 vs live v31; R40 ceiling 2,100,000 holds,
  13,788B headroom)
- SHA-256 `897e79d84b27c9d5376a0516daa17463d011582de76ef63228ca745c88a483e9`
- Marker `v32-82bc28630101`
- Build 1 (build1.log): identical bytes (tmp SHA matched
  final SHA above — deterministic rebuild evidence), but
  suite failed R35+R40 perf only under machine load
  (LOADMAX load1max=14.36, cores=4); R47/R48/R49 PASS.
  Generator correctly refused to ship the tmp.
- Build 2 (build2.log): RESULT: ALL CHECKS PASS
  (52 PASS lines), incl. R35, R40 (medians inside hard
  spec), R47, R48, R49.
- check_version_pin.py PASS (build/test/break all v32).
- Model/evidence bar unchanged: 42 Established, Lab 39,
  counters model-derived. Batch A still HOLD (Q-M5).

## Phase 3 restyle
- Briefings: mono masthead + scope line ("Historical
  record, not proofs") + ledger strip derived from
  ai-breakthroughs.json (14 documented milestones,
  1958–2022, primary + corroborating source, "Not
  proofs"). Banzai avatar removed from masthead chrome;
  per-entry Banzai lines are R18 content and stay.
  Hairline entries, serif titles (mono.css Phase 3).
  No content change; expansion to 25 still needs
  opened-source quote-checks, not admitted.
- Learn: mono masthead + ledger (3 parts, 134 glossary
  entries, 42 Established theorems linked, 3 guided
  paths — all model/data-derived). Hairline nav/headings/
  tables, serif titles. R28c content untouched.

## Tier 2 figures (registry now 20; deterministic SVG only)
ivt (f=x²−2, c=√2≈1.414), rolle (c=1, f′(c)=0),
mvt (secant slope 2, tangent at c=1), squeeze
(−x² ≤ x²sin(1/x) ≤ x²), evt (M=2, m=−2),
fundamental-theorem-of-calculus (F(2)−F(0)=4),
bolzano-weierstrass ((−1)ⁿ(1−1/(n+1)) → ±1),
completeness (sup{x:x²<2}=√2≈1.414; shading drawn
0→√2 segment only), archimedean (7 × ½ = 3.5 > 3),
harmonic (H₈=761/280≈2.72, exact fractions),
basel-problem (S₁₀≈1.5498 → π²/6≈1.6449).
All coordinates computed in gen_tier2_figures.py from the
stated functions; caption/alt/provenance/verified_by in
model/figures.json (SHA f39f86432bfd…). 22 theorems
still figureless.

## Guards
- R49 added: Briefings/Learn mastheads + data-derived
  ledger counts/year range, hairline/serif CSS, no
  Banzai/observatory chrome in mastheads, Tier 2 set
  present, registry unique (20), exact caption values.
- Sabotage: break_r49.py 8/8 mutations CAUGHT, each run
  individually (break-r49.log + per-case logs; summary
  lines count executed cases only). Cases: both
  mastheads removed, both ledger counts altered,
  hairline CSS removed, Tier 2 figure id renamed, Basel
  value altered, Banzai injected into masthead.

## Honest scope / questions
Phase 4 (blueprint graph) not done. Manifest re-bind,
push, CI, deploy, live 390px check: NOT done (£0, no
deploy per brief) — owed at ship. Q-M5: Batch A verdicts
still HOLD. Q: completeness figure shades only 0→√2
(negative half of S not drawn) — accept or redraw with
−√2→√2 before ship? £0 spent.

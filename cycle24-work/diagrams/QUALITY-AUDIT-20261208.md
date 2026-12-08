# Image Quality Audit — Batch 1 Finals + P1 Theorem Visuals (8 Dec 2026)

Jake's bar (8 Dec ~1:49am): "the very best it can be and factual" —
exact, perfect, fully professional, not AI slop. Banzai must be Jake's real
reference identity, composited in, never an AI-invented hyena.

Scope: `final/diag-01.png` .. `diag-09.png` + 10 P1 theorem visuals.
Method: every image read visually at full size; every label/number checked
against its source record (`ai-facts.json` FACT records; MATHNET model
records + `app-visuals-briefs.md`); load-bearing arithmetic re-derived
independently; card-size legibility checked on 470px-wide contact sheets
(`card-sheet-1.png`, `card-sheet-2.png`).

**Result: 19/19 pass after fixes. 9 images fixed, 10 passed as-is.
No image still failing.**

Banzai cut-out: `banzai-cutout.png` — cut from
`~/workspace/x-reddit/banzai-avatar-reference-2-full.png` (radial-background
matte, border-connected background removal, 1px erosion + feather;
spikes/teeth/blood intact; preview `banzai-cutout-preview.png`).

## Batch 1 diagrams

| Image | Factual | Professional | Banzai | Fixes applied |
|---|---|---|---|---|
| DIAG-01 neuron | PASS — only number 1943 (FACT-004); veto/threshold logic correct; AND/OR/NOT inset; caption verbatim | PASS — clean schematic, legible | n/a (none shown) | none |
| DIAG-02 chess tree | PASS — ≈30 / ≈40 / ≈10¹²⁰ vs FACT-005; schematic footer present | FIXED — explosion dots were scattered behind the "≈10¹²⁰ possible games" headline; dots moved below the headline zone | n/a | dots y-range 285–890; rebuilt, re-read |
| DIAG-03 imitation game | PASS — Turing setup exact (man imitates woman, woman helps interrogator, machine takes man's part); caption verbatim; only number 1950 (FACT-006) | FIXED — stick figures read amateur; replaced with filled person silhouettes (rectangular torso, so "the man" does not read as a dress pictogram) | n/a | `person()` redrawn; rebuilt, re-read |
| DIAG-04 Zuse Z3 | PASS — plaque verbatim vs FACT-003: "12 May 1941 / more than 2,000 relays / 64 numbers of 22 bits / destroyed in an air raid, 1943"; no logos/insignia, no invented dial readings | PASS after Banzai fix — scene professional; erased area re-floored seamlessly (mirrored floor patch) | **FAIL → FIXED** — AI scene contained a cartoon generic hyena; erased and replaced with Jake's real Banzai cut-out, presenter scale bottom-right, feet in frame, soft shadow | composite; re-read at full + card size |
| DIAG-05 Perceptron | PASS — 400 (20×20 grid, counted in build), random plugboard, 512, 8, "23 June 1960" vs FACT-012; motors sentence present | PASS after Banzai fix | **FAIL → FIXED** — white square-framed avatar inset (frame + white bg break Jake's rules); replaced with real Banzai cut-out directly on the dark panel, no frame | `banzai_inset()` rewritten to composite the cut-out; rebuilt, re-read |
| DIAG-06 four-colour | PASS — 1,936 / over 1,000 hours / 1976 vs FACT-023; exactly 4 colours; adjacency proven by construction + pixel contact check (prior verification) | PASS — clean map + panel; white leader line to highlighted pair reads correctly | n/a | none |
| DIAG-07 Deep Blue | PASS — all 15 pieces exact vs FEN `4r3/8/2p2PPk/1p1r4/pP2p1R1/P1B5/2P2K2/8`; arrow d5→d1 only; panel verbatim vs FACT-034 (200 million/sec, 3 May 1997, Kasparov won) | PASS — board/pieces crisp, coordinates legible | n/a | none |
| DIAG-08 Kepler | PASS — 1611 / 1998 / 12 referees '99% certain' / 11 years Flyspeck / 10 August 2014 vs FACT-044; nested close packing, one gold layer; no density number (add-at-staging flag stands) | PASS after Banzai fix | **FAIL → FIXED** — white square-framed avatar inset; replaced with real Banzai cut-out on the panel, no frame | rebuilt via new `banzai_inset()`; re-read |
| DIAG-09 Go vs atoms | PASS — 10⁸⁰ / 10¹⁷⁰ / ≈10⁹⁰ vs FACT-050; bar geometry pixel-measured exact (640px/1360px, ratio 2.125); "positions, not games" present; 19×19 board icon | PASS — clean data graphic | n/a | none |

## P1 theorem visuals

Independent re-derivations (fresh computations, not the build's own):
π(10⁶)=78,498 and π(10⁵)=9,592 by new sieve; ζ zero 1 =
0.5+14.1347251417347i (mpmath `zetazero`); 6³+8³=728, 9³=729, gap 1;
50+60+70=180; F(2)−F(0)=8/3; IVT bisection re-derived with exact
fractions — brackets [0,2]→[1.4140625,1.421875], lo²<2<hi² at all 9
steps, matching the image labels; MVT chord slope 4 = f′(2)=4; Rolle
f(1)=f(2)=0, f(3/2)=−1/4; EVT f(0)=3, f(2)=−1, f(5)=8; Pythagoras
areas 9/16/25. "2,713 right-angled triangles" traces to the MATHNET
record compcheck (integer triples + fraction-coordinate triangles) —
record-sourced, not invented. RH panel numbers (20 Nov 2026, Alpöge,
175,187 modules) match the model record/brief. Pixel verifier re-run
after fixes: **42/42 PASS**.

| Image | Factual | Professional | Fixes applied |
|---|---|---|---|
| vis-rh-zeros | PASS | FIXED — "first zero: 1/2 + 14.134725i …" was clipped at the panel edge; label moved inside the axes, left of the critical strip, no ellipsis | label repositioned; rebuilt + verifier PASS |
| vis-flt-lattice | PASS | FIXED — "gap of 1, magnified" clipped at axes edge; moved inside above the arrow | rebuilt + verifier PASS |
| vis-pythagoras-windmill | PASS | PASS | none |
| vis-angles-triangle | PASS | PASS | none |
| vis-pnt-pi-x | PASS | PASS | none |
| vis-ftc-area-slope | PASS | FIXED — credit "Gregory 1668; Barrow; Newton; Leibniz" sat on the panel border; panel raised, credit clear below | rebuilt + verifier PASS |
| vis-ivt-crossing | PASS | FIXED — steps 6–8 brackets sub-pixel (invisible); centre markers added (amber on final) | rebuilt + verifier PASS |
| vis-mvt-tangent | PASS | FIXED — credit sat on panel border; panel raised | rebuilt + verifier PASS |
| vis-rolle-level | PASS | FIXED — "corner at 0" text crossed by the V arm; moved clear | rebuilt + verifier PASS |
| vis-evt-attainment | PASS | PASS | none |

Banzai leg for P1: no Banzai appears in any P1 visual (theorem diagrams
carry no presenter) — n/a throughout.

## Card-size legibility

470px-wide contact sheets read: all titles and key numbers legible;
fine print (axis ticks, bracket labels, DIAG-04 plaque) small at card
size but readable at the app's inspector size — accepted, since the
load-bearing numbers are the large ones in every image.

## Changed files (new SHA-256)

- `final/diag-02.png` `52aee917…` · `final/diag-03.png` `ffbcd56f…` ·
  `final/diag-04.png` `6b2c7cb2…` · `final/diag-05.png` `e2e091a2…` ·
  `final/diag-08.png` `80bda657…`
- `theorems/vis-rh-zeros.png` `c27189b4…` · `vis-flt-lattice.png`
  `71c36de3…` · `vis-ftc-area-slope.png` `930d2371…` ·
  `vis-ivt-crossing.png` `1e5353d9…` · `vis-mvt-tangent.png`
  `f2bbe07f…` · `vis-rolle-level.png` `895259f0…`

`FINAL-SET-01-09.md` and `theorems/P1-REPORT.md` updated with the new
hashes and fix notes. Build scripts updated in place
(`build_diagrams.py`: `banzai_inset()` composites `banzai-cutout.png`;
`build_theorems_p1.py`: label/panel fixes) so rebuilds keep the fixes.
Model/prototype untouched.

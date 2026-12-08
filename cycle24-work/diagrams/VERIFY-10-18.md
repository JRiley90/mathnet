# DIAG-10..18 — Verification detail (8 Dec 2026)

Method: each AI Studio JPG read visually against its brief in `../diag-briefs-for-doc.txt` (DIAG-10..18 + §3.19 checklist); measured in pixels where the brief demands exactness (Go stones, chart crossings, bar heights, bar ratios, collinearity). FAILs rebuilt programmatically in `build_diagrams.py` (batch-2 functions `d10`–`d18`, batch-1 functions untouched) with exact data and machine assertions; finals then re-verified (visual read + pixel sampling on the final PNGs). Professional bar (Jake, 8 Dec ~1:48am): garbled details, warped anatomy, melted text = reject and rebuild; Banzai only as Jake's real reference identity composited in — never an AI-invented hyena.

## DIAG-10 — Go boards (FACT-055) — AI: FAIL → programmatic
AI defects: left board carried ~45 invented stones (bottom-left cluster) against Game 2's 37; right board showed only 7 stones with the wedge on row 10, not 11.
Rebuild: full Go replay with capture rules from the SGF move lists. Game 2 list (from the brief) cross-verified move-by-move against the public SGF `2016.03.10-Lee_Sedol-AlphaGo.sgf` — exact match. Game 4 main line extracted from the public SGF `2016.03.13-Lee_Sedol-Alphago.sgf` to move 78 (W78 = SGF `ki` = L11; B71 `ji` = K11; B59 `li` = M11).
Assertions PASS: Game 2 → 37 stones, 0 captures, P10 = Black, Q11 = White; Game 4 → 78 stones, 0 captures, L11 = White between Black K11/M11, L12/L10 empty.
Final pixel check (sampled centres): G2 P10 dark, Q11 light; G4 L11 light, K11/M11 dark, L12/L10 bare wood. P-file highlighted (5th line from the right), red ring on P10/L11, amber ring on Q11, dotted liberties at L12/L10.
Staging flag (brief): Game-4 numbers 13 March 2016 / 79 / 87 / 180 not labelled in the image — ADD AT STAGING if the record carries them.

## DIAG-11 — Attention (FACT-051) — AI: FAIL (minor) → programmatic
AI defects: Q/K/V roles correct and no numbers, but "MULTIPLE HEADS" printed three times and the bottom arrows muddled.
Rebuild: token row "The cat sat on the mat", arcs from cat to every token (width = illustrative weight, labelled as such), self-loop on cat, K·V tags under other tokens, Q·K·V under cat, Q/K/V panel verbatim ("what am I looking for" / "what do I contain" / "what do I pass on"), multi-head mini-panel with three distinct arc patterns. No numbers anywhere.
Staging flag (brief): 8 heads / 512 omitted — ADD AT STAGING if the record carries them.

## DIAG-12 — AlphaZero (FACT-057) — AI: FAIL → programmatic
AI defects (measured star crossings against tick gridlines x: 1=236, 2=308, 4=381, 8=456): Elmo star x≈306 → 2.0h (label says "under 2"), Stockfish x≈424 → ≈5.9h (label 4h), Lee x≈460 → ≈8.3h; orange curve crossed the AlphaGo Lee line again ~16h unlabelled; axis ticks ran to 1024. Panels verbatim ✓.
Rebuild: logistic curves solved analytically to cross their champion lines at exactly 1.5h (labelled "under 2 hours"), 4h and 8h — numeric assert PASS (1.500 / 4.000 / 8.000). Ticks 1, 2, 4, 8, 16 only. Panels verbatim (28 wins, 0 losses, 72 draws; 60 wins to 40 vs 3-day AlphaGo Zero). "schematic — crossing times from the paper" + limits line (64 threads, 1 GB hash memory — both in FACT-057 numbers ✓) + "Each curve races its own champion; heights are schematic, times are not." Crossing is against AlphaGo Lee, never labelled Zero ✓.

## DIAG-13 — Parameter ladder (FACT-069) — AI: FAIL → programmatic
AI defects (measured bar heights against axis ≈652px): BERT 130px, GPT-2 248, GPT-3 369, PaLM 436 → per-decade 183 / 59 / 137 px — inconsistent log scale.
Rebuild: bar height = (log10 v − 8) × 162.5px from 100M baseline; decades 100M/1B/10B/100B/1T labelled. Final pixel verification: measured tops within 1px of exact (BERT 793 vs 793.6; GPT-2 688 vs 688.9; GPT-3 353 vs 353.0; PaLM 273 vs 273.5); spacing 162–164 px/decade uniform. Values 340M / 1.5B / 175B / 540B with years; bracket "about 1,600-fold in four years (computed from the papers)" — 540e9/340e6 = 1,588 ✓ "computed" present.

## DIAG-14 — AlphaTensor (FACT-071) — AI: PASS
Measured bar lengths 607 / 458 / 439 px → ratios 0.754 / 0.723 / 0.959 against 49/64 = 0.766, 47/64 = 0.734, 47/49 = 0.959 (within ~1.5%, rendering tolerance). "4×4 matrices, mod-2 arithmetic" prominent ✓, two 4×4 grids shown ✓, 64/49/47 correct ✓, no real-arithmetic claim ✓. Final = lossless PNG conversion of the JPG (1376×768, pixel-identical decode).
Staging flag (brief): "64" is brief-flagged ADD AT STAGING (not yet in FACT-071 numbers).

## DIAG-15 — Cap set (AI-015) — AI: FAIL → programmatic
AI defects: "illustration in 3 dimensions" printed twice; highlighted points joined by segments with points lying on segments (three-in-line visually).
Rebuild: a real 9-cap in F3³ found by backtracking search — [(0,0,0),(0,0,1),(0,1,0),(0,1,1),(1,0,0),(1,0,1),(1,1,2),(1,2,2),(2,1,2)] — asserted no three collinear both in F3 (a+b+c ≢ 0 mod 3 for all triples) and in Euclidean space (cross-product ≠ 0 for all triples). Isometric 3×3×3 grid, cap in amber, no joining lines, "illustration in 3 dimensions" once, layer-by-layer mini-grids (bottom/middle/top, no digits). Panel verbatim: "512-point cap set in dimension 8", "capacity bound 2.2180 → 2.2202" ✓.

## DIAG-16 — GraphCast (AI-016) — AI: FAIL (Banzai only) → composite repair
AI scene itself correct: panel verbatim ("10-day forecast", "under 1 minute", "outperformed ECMWF HRES on 90% of 1,380 targets") ✓, lat/lon grid + flow lines ✓, no place labels or dates ✓. Defect: Banzai was a cartoon hyena on a white blob — breaks the super-realistic-avatar rule and the dark theme.
Repair (programmatic, no regeneration): white-blob component removed by connected-component mask (73,358 px incl. 4px dilation), cartoon-hyena zone blackened with feathered edges (Earth limb preserved; fringe repaint restricted beyond the limb), then Jake's real Banzai composited in as a cut-out (see Banzai handling below) at bottom-right margin, 250px tall — Earth remains the subject.

## DIAG-17 — AlphaGeometry (AI-017) — AI: FAIL → programmatic
AI defects: panel verbatim ✓ but construction geometrically wrong — dashed B–centre–E and D–centre–C lines imply angle bisectors meet touchpoints (false in general); points F/Q undefined.
Rebuild from coordinates: A(0,5.2), B(−3.6,0), C(3.2,0); incentre I = (−0.0906, 1.8388), r = 1.8388. Assertions PASS: touchpoints D/E/F on their segments, |I−T| = r to 1e-9, radii perpendicular to sides, I on all three bisectors. Draws incircle, dashed radii, dashed bisectors (the A-bisector meets BC near but not at D — geometrically honest), dashed chord D–E, right-angle marks. Panel verbatim: "25 of 30 IMO-AG-30 problems", "previous best: 10", "average gold medallist: 25.9" ✓.

## DIAG-18 — AlphaFold 3 (AI-018) — AI: FAIL (Banzai only) → composite repair
AI scene itself correct: panel exact ("76.4% of PoseBusters ligands within 2 Å") ✓, ligand seated in the pocket ✓, DNA helix present ✓, no fake residue labels ✓. Defect: cartoon Banzai bottom-left on a glass platform.
Repair (programmatic): cartoon hyena + platform covered with a background reconstruction (per-row blend from the image's own top/right boundary colours, protein protected by a colour-mask assert — protein reaches no further left than x=488 in the covered band, cover ends x=345/460), then Jake's real Banzai composited in as a cut-out at bottom-left margin, 250px tall — protein remains the subject.

## Banzai handling (all diagrams)
Per Jake's steer (8 Dec ~1:48am): Banzai in any app visual is Jake's real reference identity, never an AI-invented hyena. DIAG-16 and DIAG-18 are the only batch-2 diagrams depicting Banzai. In both, the AI-drawn cartoon hyena was removed and replaced with a programmatic cut-out of Jake's reference portrait (`~/workspace/x-reddit/banzai-look-reference-2-portrait.png` — super-realistic black/khaki spiky hyena, sharp teeth, blood/drool, piercing stare, no ring): background matted by border-connected flood fill against the uniform dark backdrop with a distance-ramp alpha edge (931×1010 cut-out, saved as `banzai-cutout.png`), composited at margin/presenter scale (250px tall ≈ 23% of frame height) with a soft drop shadow. The subject (Earth / protein) stays the focus. No other batch-2 final depicts Banzai; the programmatic diagrams (10, 11, 12, 13, 15, 17) carry no Banzai, matching their briefs.

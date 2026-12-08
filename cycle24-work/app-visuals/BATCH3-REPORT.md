# MATHNET App Visuals — Batch 3 Report (Verify + Finalise)

**Date:** 8 December 2026 (~2:10–2:45am GMT) · **Builder:** `build_batch3.py` (same folder) · **Verify data:** `batch3-verify.json`
**Doctrine applied (Jake, 8 Dec 2026 ~1:59am):** every image depicts THE WORK professionally; Banzai appears only as a small watermark-style presenter in the margin (real cut-out from Jake's reference, `cycle24-work/diagrams/banzai-cutout.png`); generic AI hyenas rejected/removed. All finals 1920×1080 PNG in `final/`. All panel/caption strings composited programmatically and asserted byte-exact against `app-visuals-briefs.md` (whitespace-normalised comparison in code; banner additionally asserted as the opening of `_LAB_BANNER` in `model/build_prototype.py`).

**Result: 9/9 PASS · 0 NEEDS-REGEN.**

---

## sec-vis-06.png — SEC-VIS-06 Research Lab banner — PASS
- **Source:** `batch3/batch3-01.jpg` (workbench scene; generic apron hyena large at left; pseudo-handwriting on every sheet).
- **Method:** generic hyena removed by silhouette inpainting (pyramid diffusion + grain; desk zone kept wood-dark so no paper-colour halo). Every sheet resurfaced with paper sampled from that sheet itself (per-sheet colour gradient + grain, perspective quads measured from the scene): 6 desk sheets + typewriter page + bench sheets + pegboard note (blank). Faint typeset text printed onto 5 sheets (Lemma 3.1 / Theorem 4.3 / working notes). Glasses, pencils and crumpled ball pasted back by colour/darkness masks. Amber banner panel composited.
- **Doctrine:** manuscripts/workbench dominate; Banzai small bottom-right (212px, warm-tinted to suit lamplight). No pseudo-handwriting remains. Amber palette throughout.
- **Verification:** banner `AUTHOR'S RESEARCH PREPRINTS — NOT HUMAN-REFEREED` asserted as opening of `_LAB_BANNER`; caption `strictly separated from the established collection; published so anyone can check them` byte-exact vs brief. Note: the caption's word "established" refers to the other (Established) collection, per brief wording — nothing in the image claims the preprints themselves are proved/established. Visual check: no hyena remnant; all sheets clean typeset/blank; glasses/pencils intact.
- **SHA-256:** `5756485f35a7de5131a9be81774c665eeaf84b7aa3cb9caede532d4505e61947`
- **Alt text:** "Banzai at a workbench of draft manuscripts. The Research Lab holds the author's preprints — not human-refereed, strictly separated from the established collection."

## sec-vis-07.png — SEC-VIS-07 Breakthroughs header — PASS
- **Source:** `batch3/batch3-02.jpg` (timeline ribbon + milestone icons; generic hyena bottom-left).
- **Method:** hyena removed by colour-segmented silhouette inpainting (warm-fur mask ∪ silhouette polygon, dilated; pyramid diffusion) + clipped rock-detail transfer + mist grain. Ribbon tip restored by cyan-brightness mask (excludes teeth glints). "1958" dot + label at ribbon origin, "2026" at medal; caption panel composited.
- **Doctrine:** ribbon and milestone icons (dot grid, chess knight, Go stone, protein ribbon, medal — all generic, no logos) dominate; Banzai small bottom-left (188px).
- **Verification:** caption `documented milestones, not proofs` byte-exact (matches `_AI_INTRO` wording); year labels present. Visual check: no hyena remnant/ghost; ribbon continuous to its 1958 origin.
- **SHA-256:** `00efcf1a0ff2c79c9e6baf898e3968a67a5adb582ce898f84326441ead18a5d5`
- **Alt text:** "Banzai presents a timeline of AI turning points from 1958 to 2026 — documented milestones, not proofs."

## sec-vis-08.png — SEC-VIS-08 Facts header — PASS (full rebuild)
- **Source:** `batch3/batch3-03.jpg` REJECTED (generic armoured hyena dominant holding blank cards) — not reused. Card content from `cycle24-work/ai-facts.json`.
- **Method:** full programmatic build on house dark theme: fan of five real fact cards (arc layout, text blocks placed clear of neighbour overlap, all five fully readable). Cards carry year + title + credit + organisation + FACT id, read verbatim from `ai-facts.json`: FACT-001 (1843, Ada Lovelace), FACT-005 (1950, Claude E. Shannon), FACT-023 (1976, Appel & Haken), FACT-051 (2016, DeepMind AlphaGo team / Lee Sedol), FACT-081 (2025, Lean/Mathlib community). No baked fact count. Banzai small bottom-left (215px) as presenter.
- **Doctrine:** the fact cards are the picture; Banzai is margin presenter only.
- **Verification:** all card strings compared in code to `ai-facts.json` fields; caption `interesting facts, every one sourced` byte-exact vs brief. Visual check: all five cards legible end-to-end.
- **SHA-256:** `75c34c66e4fe2afe3b63ccd77b9546d7da1aaa18aff5884af1ba30f0a75c71c6`
- **Alt text:** "Five sourced fact cards fanned across the frame — 1843 Ada Lovelace to 2025's 230,000 checked theorems — with Banzai presenting from the margin. Interesting AI/SI facts, every one sourced."

## thm-vis-034.png — THM-VIS-034 Poincaré — PASS
- **Source:** `batch3/batch3-04.jpg` (three panels: sphere / torus / dumbbell).
- **Method:** topology zoom-checked before acceptance; panel labels, honesty band and credit composited; Banzai small bottom-right (148px).
- **Doctrine:** the surfaces are the picture; Banzai margin-only.
- **Verification (topology):** panel 2 loop genuinely threads the torus hole (meridian class — non-contractible, does not lie flat on the surface); panel 1 loop lies on the sphere and shrinks; panel 3 shows neck pinch + two cap spheres. Honesty label `2D surfaces illustrate the idea — the theorem is about 3D spaces` and credit `Poincaré 1904; Perelman 2002–03` byte-exact.
- **SHA-256:** `6e4696ac350cf165c66b9f502dac1a30a10599aec7ac9be9bfb8e95fedb6623a`
- **Alt text:** "On a sphere every loop shrinks to a point; on a doughnut a loop around the hole cannot. Perelman's Ricci flow smooths 3D spaces the same way — the 2D pictures illustrate the 3D theorem."

## sec-vis-01.png — SEC-VIS-01 Learn Part 1 — PASS
- **Source:** `batch3/batch3-05.jpg` (dependency graph over library table; generic hyena large at left).
- **Method:** recomposed — scene cropped at native x=520 so the generic hyena is excluded entirely while the whole graph is kept; house panel on the left carries title, explainer, colour-key caption and Banzai (202px, bottom-left presenter). Seam blended; one ear-sliver artifact at the seam cleaned.
- **Doctrine:** the graph dominates the right two-thirds; Banzai small in the panel margin.
- **Verification (node counts, pixel-sampled on the final):** cyan = 6, amber = 1, silver = 6; whole-graph amber-cluster scan = exactly 1 amber core. Caption segments concatenate byte-exact to `cyan = Established · amber = Under challenge · silver = concepts` (asserted in code).
- **SHA-256:** `9c18c11c6c4be546294f279c24f6b248a62d10ea2c3ed4f6c874302757c2af18`
- **Alt text:** "Banzai presents MATHNET's map: cyan nodes are Established proofs, amber means under challenge, silver nodes are supporting concepts."

## bt-vis-012.png — BT-VIS-012 AlphaFold 2 — PASS
- **Source:** `batch3/batch3-06.jpg` (teal helices + amber sheets ribbon).
- **Method:** stats panel + honesty chip + credit composited; Banzai small bottom-right (178px).
- **Doctrine:** protein ribbon dominates; Banzai margin-only.
- **Verification:** ribbon is a plausible continuous chain (helices/sheets, no fake residue numbers); labelled illustrative, not a specific protein. Strings byte-exact: `CASP14 median GDT_TS 92.4 of 100`, `summed z-score 244.0 (next best 90.8)`, `median backbone accuracy 0.96 Å`, `58 of 92 domains above 90`, `illustrative structure — not a specific protein`, credit `Jumper, Evans, Pritzel et al., DeepMind`.
- **SHA-256:** `7863a539ceaa1eee0c0cbd63fb480bc668f729242ecdf6e56def7a0db63cff6c`
- **Alt text:** "An illustrative protein ribbon. AlphaFold 2 won CASP14 with median GDT_TS 92.4 of 100 and 0.96 Å median backbone accuracy — experimental accuracy."

## bt-vis-019.png — BT-VIS-019 GenCast — PASS
- **Source:** `batch3/batch3-07.jpg` (hurricane with many spreading ensemble tracks).
- **Method:** stats panel + schematic chip + credit composited; Banzai small bottom-right (178px).
- **Doctrine:** storm + track fan dominate; Banzai margin-only.
- **Verification:** fan of many trajectories spreading (not a single track); no place labels in scene. Strings byte-exact: `greater skill than ECMWF ENS on 97.2% of 1,320 targets`, `15 days · 12-hour steps · more than 80 variables at 0.25°`, `8 minutes per ensemble member`, `schematic ensemble`, credit `Price, Sanchez-Gonzalez et al., DeepMind`.
- **SHA-256:** `7c24a3f028a6590a7a492e79ae45254b6433f7a1deea1db8021eefb2f3b6c162`
- **Alt text:** "An ensemble of possible storm tracks fanning out over the Atlantic. GenCast beat the best operational ensemble on 97.2% of 1,320 targets by forecasting the odds, not just one future."

## bt-vis-003.png — BT-VIS-003 Deep Blue — PASS
- **Source:** `batch3/batch3-08.jpg` (cabinets + tournament board, empty chairs).
- **Method:** result panel + credit composited; Banzai small bottom-right (178px, warm-tinted).
- **Doctrine:** cabinets/board dominate; Banzai margin-only.
- **Verification:** cabinet zoom check — no logos/branding text visible; no person; board generic. Strings byte-exact: `won 3.5–2.5 · 200 million positions per second · Game 6: resigned after 19 moves`, credit `IBM Research; Hsu, Campbell, Hoane, Brody, Tan, Benjamin`.
- **SHA-256:** `b6afbdafa43604a77374c0f38e94be30778d602bc7c2bd4afc349e232e47db2f`
- **Alt text:** "Deep Blue's cabinets beside the tournament board, 1997. It beat Kasparov 3.5–2.5 examining 200 million positions per second; Kasparov resigned Game 6 after 19 moves."

## thm-vis-011.png — THM-VIS-011 Pigeonhole — PASS
- **Source:** `batch3/batch3-09.jpg` (dovecote illustration).
- **Method:** counts verified before acceptance; caption/inset/credit panel composited. No Banzai (theorem visual; brief carries none).
- **Doctrine:** the dovecote itself is the proof picture.
- **Verification (counted):** exactly 4 holes, 5 pigeons, second hole holds 2 — counts correct, no rebuild needed. Strings byte-exact: `5 pigeons, 4 holes: a clash is unavoidable`, `101 items, 100 boxes — item 101 has nowhere new to go`, credit `Leurechon 1622; Dirichlet 1834`.
- **SHA-256:** `a69c41fb7674752afa764ab9cf1bbf864c4ca635299469fe98413d21018774e6`
- **Alt text:** "Five pigeons and four holes: one hole holds two pigeons. With more things than boxes, a clash is unavoidable."

---

## Notes for wiring
- Finals: `cycle24-work/app-visuals/final/` — `sec-vis-06.png`, `sec-vis-07.png`, `sec-vis-08.png`, `thm-vis-034.png`, `sec-vis-01.png`, `bt-vis-012.png`, `bt-vis-019.png`, `bt-vis-003.png`, `thm-vis-011.png` (all 1920×1080).
- Banzai heights: 148–215px (margin presenter scale throughout); every generic AI hyena removed (01 inpaint, 02 inpaint, 03 rejected+rebuilt, 05 cropped out).
- Model/prototype not edited in this task, per instructions.

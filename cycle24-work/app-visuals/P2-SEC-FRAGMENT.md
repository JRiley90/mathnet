# MATHNET Visuals P2 — Sections Fragment (SEC-VIS-02 / 03 / 09)

Built 8 Dec 2026. Method: programmatic-exact (matplotlib), P1 house pattern
(`diagrams/build_theorems_p1.py`): BG `#0d1226`, PANEL `#161d38`, EDGE
`#3d4a7a`, TEXT `#e8ecf8`, MUTED `#9aa7c7`, CYAN `#38e1e8`, AMBER `#f5b942`,
GREEN `#7ee08a`, 1920×1080 PNG (19.2×10.8 @ dpi 100), title bold 31,
subtitle 15.5 muted, footer credit. Build: `build_sec_p2.py`; pixel
verification: `verify_sec_p2.py` driven by `verify-data-sec-p2.json`
(recorded transforms). **Verifier result: 42/42 PASS, failures none,
exit 0.**

**Professional bar applied (Jake, 8 Dec 2026 ~1:48am — "professional, not
AI slop"):** every final was read visually at full size and rebuilt until
clean — SEC-02 text overlap in the "Beyond the gate" panel fixed and
redundant double colour blocks reduced to single L-chips; SEC-03 empty
towers filled with sourced mid-details, dotted guides (segmented so they
never cross text), base motifs and rounded depth tints, Level 0 caption/
picture overlap fixed, checklist ticks redrawn; SEC-09 icons rebuilt
aspect-correct (portrait document, shield, circular badge), a garbled
arrow-over-kicker overlap removed, gate card completed with a checklist.
Main labels remain legible at 390px card width (checked by downscale
colour-distinguishability in the verifier and by eye at 390×219).
No Banzai depiction in these three section visuals, per brief/steer.

---

## SEC-VIS-02 — Learn §1.3 The Six Evidence Layers

- **File:** `sec-vis-02.png` (1920×1080)
- **SHA-256:** `884e8982f0c9ca2a56cff6712272d3f97064e96eea04de95f1f3c1bcb43a8747`
- **Computed / checked values:**
  - Layer band sample rows (image y, top→bottom): L1 316, L2 433, L3 551,
    L4 668, L5 785, L6 903 — strictly increasing; each band's colour is
    nearest to its own layer colour (dist 0 at recorded centres).
  - Gate bracket: data span y 48.8–90.0 (= L3 bottom to L1 top); pixel
    bracket rows 263–603 vs L1 top 265 / L3 bottom 601 (within 2px);
    bracket continuous (max gap 1px) and stops 65px above L4 centre.
  - Amber branch panel: 7,897 amber pixels. 37 text artists asserted
    inside the figure (no clipping).
- **Checklist verdicts:**
  - Six layers in order L1–L6 — **PASS**. Primary labels are the
    model/Learn names verbatim ("Classical / literature proof",
    "Structured modern proof", "Machine formal verification (Lean)",
    "Independent re-verification", "Computational instance checks",
    "Community challenge log"; each asserted as a substring of
    `learn_guide.py` at build). The brief's shorthand phrases
    (literature, structured proof, Lean, independent re-verification,
    computational checks, challenge log) also appear verbatim in the
    descriptor lines, so both wordings are present.
  - Gate bracket over exactly L1+L2+L3 + "0 open critical challenges" —
    **PASS** (pixel span above; condition chip verbatim; "→ Established"
    outcome shown).
  - Amber branch "open critical challenge → Under challenge, not
    counted" — **PASS** (verbatim, fed by an amber arrow from L6).
  - No derived app counts baked — **PASS** (the "0" is the brief's gate
    condition, not an app-wide count). Professional bar / 390px — **PASS**.
- **Alt text (verbatim from brief):** "Six evidence layers: literature,
  structured proof, Lean, independent re-verification, computational
  checks and the challenge log. A theorem is Established when L1, L2 and
  L3 are present with no open critical challenge."

## SEC-VIS-03 — Learn §1.4 Proof Journey Levels 0–4

- **File:** `sec-vis-03.png` (1920×1080)
- **SHA-256:** `6a0bf2f2bdfdb4b88f976a2e59188eb78ca1bb555db43479015460cf7750f158`
- **Computed / checked values:**
  - Level names parsed from `detail_v20.js` `LEVEL_NAMES` at build and
    asserted **byte-identical** to the labels drawn.
  - Step tops (data y): 42, 54, 66, 78, 90; pixel heights 163, 261, 359,
    457, 554 — strictly increasing; bar x-centres 254, 610, 965, 1321,
    1677 (left→right); pixel-measured bar rows 668, 570, 473, 376, 278,
    max error 0.8px from recorded centres.
  - Guided Paths: titles loaded from `model/mathnet-model-v1.json`
    `guided_paths` at build (build-time count 3, not baked): "The Road
    to the Irrationality of √2", "From Peano Axioms to FTA", "Building
    the Real Numbers" — drawn verbatim (two-line wrap in chips). Ribbon
    route dots: 1,311 cyan pixels. 30 text artists inside the figure.
- **Checklist verdicts:**
  - Five ascending steps, labels byte-identical ("Level 0 — Intuition",
    "Level 1 — Informal proof", "Level 2 — Rigorous proof", "Level 3 —
    Formal statement", "Level 4 — Lean code") — **PASS**.
  - Guided Paths ribbon beneath, no baked count — **PASS** (ribbon
    labelled "Guided Paths"; chips carry the model titles verbatim with
    no count numeral/word and no invented Path A/B/C labels; the "√2"
    numeral is record title text). Caption at staging carries the count.
  - Professional bar / 390px — **PASS** (motifs: picture, words,
    checklist, "{ ⊢ }", "</>"; mid-details sourced from the Journey
    guide: declaration & axiom footprint, exact re-runnable code).
- **Alt text (verbatim from brief):** "The Proof Journey climbs five
  levels: intuition, informal proof, rigorous proof, formal statement,
  and Lean code."

## SEC-VIS-09 — Contribute: submit a proof

- **File:** `sec-vis-09.png` (1920×1080)
- **SHA-256:** `a9f78389d0c89f09907ac00b0eec0607df50af600805bcbbe10efa71ffa7b9c2`
- **Computed / checked values:**
  - Stage accent-bar x-centres (pixels): 340, 960, 1580 — strictly
    left→right; arrows measured present at (636, 526) and (1284, 526);
    ownership side panel: 10,188 amber pixels. 28 text artists inside
    the figure.
  - All four stage/ownership phrases asserted present in the brief's
    form terms at build (whitespace-normalised substring check).
- **Checklist verdicts:**
  - Pipeline "Submit a proof" → "verified at the full bar (sources
    checked, Lean type-check where possible)" → "admitted and credited
    by name" — **PASS** (verbatim stage wording; gate card repeats the
    two checks as a ticked checklist).
  - No promise of admission without verification — **PASS** ("no
    verification → no admission" header, "only if verified" on the
    admission arrow, "admission only after this gate", "only after
    passing verification").
  - Side note "submitting transfers no ownership — MATHNET belongs to
    Jake Riley" — **PASS** (verbatim, under an OWNERSHIP label).
  - Professional bar / 390px — **PASS**.
- **Alt text (verbatim from brief):** "Submit a proof; it is verified at
  the full bar — sources checked, Lean type-checked where possible — and
  admitted credited by name. Submitting transfers no ownership."

---

## Support files

- `build_sec_p2.py` — builds all three PNGs; asserts wording against
  Learn text, `LEVEL_NAMES`, model `guided_paths` and brief terms;
  asserts no text clipping; writes `verify-data-sec-p2.json`.
- `verify_sec_p2.py` — 42 pixel checks (sizes, colour bands, bracket
  span, step ascent/heights, pipeline order/arrows, 390px
  distinguishability); exit 0.
- Model/prototype untouched (model JSON read only, for Guided Path
  titles).

## Visual doctrine compliance (Jake, 8 Dec ~1:59am)

Each section visual depicts the work itself (evidence layers / proof journey / contribution pipeline) as the dominant picture. Banzai is composited small (155x170px, top-right margin, from diagrams/banzai-cutout.png — Jake real reference identity, true alpha cutout) as a watermark-style presenter; target regions were 100% background before compositing, no content covered. Verifier re-run after compositing: 42/42 PASS. SHAs above updated post-composite.

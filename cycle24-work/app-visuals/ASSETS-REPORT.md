# MATHNET Visuals — Shipping Asset Set

Prepared 8 Dec 2026 (asset pipeline prep; no model/prototype/generator edits).
Manifest: `visuals-manifest.json` (88 entries) · Assets: `assets/<id>.webp` +
`assets/<id>.b64.txt` · Size data: `assets/sizes.json` · Builders:
`build_manifest.py`, `build_assets.py`.

## Counts

| Kind | Assets | Placements |
|---|---|---|
| Theorem (→ Proof Journey Level 0) | 40 | 40 (MN-THM-000001–042 minus 006 Euclid's Lemma + 023 Division Algorithm, both skipped per briefs with reasons) |
| Facts diagram (→ FACT record) | 21 | 25 (17 FACT-record placements + DIAG-15..18 on their AI-015..018 cards + 4 extra card reuses: DIAG-05→AI-001, DIAG-10→AI-007, DIAG-11→AI-008, DIAG-13→AI-010) |
| Breakthrough (→ card) | 17 | 17 (with the 8 diagram placements above, all 25 AI-001..025 cards covered) |
| Section (→ section head) | 9 | 9 (SEC-VIS-01..09) |
| Interactive visual (→ Chaos section hero) | 1 | 1 (chaos-nine-attractors — nine strange attractors computed live, λ₁=0.908, D=2.062; added 8 Dec) |
| **Total** | **88** | **92 placements** |

## Conversion

WebP, max width 1280px, quality 88, method 6. Quality chosen from a 4-sample
sweep (q80/85/90/95/lossless): q85 already kept text crisp at full size and
legible at 470px card size on a flat chart, a photo scene and a mixed panel;
q88 adds margin for the finest theorem text (Cantor cells, Pascal entries) at
small size cost. Sources at 1376px (AI Studio scenes) downscale to 1280×714;
1920×1080 sources to 1280×720. No upscaling.

| | Bytes |
|---|---|
| Source PNGs (88) | 52.65 MB |
| **WebP total** | **5.03 MB** (5,033,380) |
| **Base64 total** | **6.71 MB** (6,711,288) |
| — theorem | 1.50 MB |
| — facts-diagram | 1.85 MB |
| — breakthrough | 0.93 MB |
| — section | 0.67 MB |
| — interactive-visual | 0.09 MB (chaos-nine-attractors, 90,872 B, 1280×800, SHA-256 d8348bcf…) |

Largest: diag-20 (287 KB, ImageNet mosaic), diag-05 (209 KB), diag-16
(203 KB), diag-04 (135 KB), thm-vis-011 (130 KB), bt-vis-019 (128 KB).
Median theorem visual ≈ 33 KB. Full per-file table in `assets/sizes.json`.

## Embed recommendation

Current v25 HTML is 1.6 MB. Full data-URI embed of this set adds 6.71 MB of
base64 → **≈8.3 MB single-file HTML** (≈7.9 MB after gzip; base64 WebP barely
compresses). The artifact ships as one index.html and the established repo
pattern (avatar `banzai-avatar.b64.txt`) decodes b64 into the HTML at build —
so "lazy asset files" would break the single-file share model and are **not**
recommended.

**Recommended:** embed via a JS asset map with lazy injection — the generator
writes the 88 base64 strings into a `VISUALS` object; `<img>` elements get
their `src` set only when their view/record renders (IntersectionObserver or
view-switch hook). Same bytes, but the browser never decodes 88 images up
front and first paint stays fast. Alt text and credit come from the manifest
at build time; the R33h number-parity guard should whitelist alt-text numbers
per §4.6.

**Optional later optimisation (not needed to ship):** two-tier sizes — 640px
card thumbs (≈40% of bytes) + 1280px on open — would cut the embed to
≈2.6 MB WebP / ≈3.5 MB base64. Worth doing only if the 8.3 MB total proves
slow on Jake's phone in live test.

## Alt text status

All 88 entries carry alt text and a credit. Sources: P1-REPORT (10),
P2-REPORT (12), P3-REPORT (5), BATCH3-REPORT (9), app-visuals-briefs.md (30,
incl. batch-4 BT-004/011 + SEC-04/05, confirmed verbatim in BATCH4-REPORT),
FINAL-SET-10-18 drafted set (9: DIAG-10..18), chaos VERIFY.md + results.json
(1: chaos-nine-attractors — λ₁=0.908, D=2.062 from the computed spectrum).

**Drafted in this prep — needs staging review (12):** DIAG-01..09 and
DIAG-19..21 had no alt text in any report (FINAL-SET-01-09 has no alt
section; batch 4 wrote FACT briefs but no alt). Alt texts were drafted from
the FACT records + FINAL-SET/BATCH4 verification evidence and are flagged
`alt_source: "drafted in asset prep from FACT record (staging review)"` in
the manifest. Numbers in the drafted alts come from the records/briefs
(10^14/5×10^20, 14,197,122/21,841/650, 1982/2024, FEN-verified Deep Blue
position, 20×20/512/8, 1,936/1,000h) — re-check against the R33h whitelist
at staging.

Credits: briefs' credit lines (theorem/breakthrough), model-record authors
where briefs had none (√2/√p/well-ordering stay "Author unknown" per record),
batch-a-prep credit lines for THM-VIS-035..042 (records not yet in the v25
model), FACT-record credit+organisation for diagrams, prep-record people for
AI-015..018, "MATHNET house graphic — Jake Riley (Banzai presenter)" for the
9 section visuals.

## Verification (all pass)

- 88/88 converted; every WebP re-opened and decoded, format + dimensions
  asserted (1280×720, 1280×714 for 1376px sources, 1280×800 for
  chaos-nine-attractors).
- Every base64 sidecar round-trips byte-identical to its WebP.
- Manifest: every source file exists, no duplicate ids, alt text + credit
  present on all 88.
- Visual spot-checks vs originals (5): thm-vis-013 (Cantor cells/digits
  sharp), diag-10 (Go coordinates/stones exact, rings clear), bt-vis-022
  (LAB-REPORTED ribbon crisp), sec-vis-06 (banner text legible, Banzai
  small), thm-vis-012 (Pascal entries sharp). Plus the q-sweep samples
  (thm-vis-041 PNT, diag-16 GraphCast, diag-09) read at full size and 470px
  card size. No text degradation observed at q88. Plus chaos-nine-attractors
  read at full size (all 9 titles/years/parameter lines legible, footer
  λ₁=0.908 / D=2.06 / Tucker line unclipped, divergence inset clear).

## Staging notes carried forward

- Increment pairing per §4.6: THM-VIS-035..040 with Inc 3 (Batch A),
  041/042 with Inc 4, BT-VIS-019..025 + DIAG-15..18 with Inc 6; landmark
  visuals 032/033/034 can ship any increment.
- DIAG-10/11/14 staging flags from FINAL-SET-10-18 stand (Game-4 numbers,
  8 heads/512, "64" — add at staging only if records carry them).
- DIAG-08 density π/√18 ≈ 74.05% still add-at-staging-or-omit (not baked).
- Push pattern: assets ship as text-only `.b64.txt` sidecars (88 files,
  6.71 MB total — split pushes <3.5 MB per the established rule).

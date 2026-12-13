# MATHNET Monograph Phase 1 — Evidence Pack (v30)
13 Dec 2026. Jake go 7:20pm; Muse+Gemini converged spec; figure
slot & provenance rule applied. Nothing deployed/shared; parent
ships after Gemini audit.

## Build
- `model/generated-prototype-v30.html`, 2,038,366 bytes
- SHA-256 `af714007743cac1680b85e1abc6fcf072653c6a19bcd5d0fca602b0eb55b08fe`
- Marker `v30-b361bafdf959`; base live v29b 2,000,388B (+37,978B,
  server-rendered catalogue + monograph layer; R40 ceiling
  re-pinned 2,060,000B, hard ceiling 2,600,000B holds)
- Rebuild ×2 cmp-identical. Model/evidence bar unchanged:
  42 Established, 0 conjectures, RH amendments + public label
  verbatim, counters model-derived.

## What changed
- Front door: Archive catalogue (masthead, scope, manifesto line,
  mono ledger strip, search + field/basis facets + sort, 42-row
  table/cards ID·serif title+statement·field·formal basis+Lean
  decl·evidence), Watch & Read strip (approved YT/X channel
  links only, zero dead slots), reading paths. Observatory
  starfield retired; Dependency Graph subordinate below.
- Nav: Archive · Verification · Research Lab · Briefings ·
  Learn + Search/Submit/theme; bottom Archive/Browse/Learn/More.
- Light default Monograph Paper (#FAFAF8/#FFFFFF/#111827/
  #4B5563/Oxford navy #1D3557; badges Local #166534/#ECFDF5,
  Community #1E40AF/#EFF6FF, Lab #92400E/#FFFBEB, Challenge
  #991B1B/#FEF2F2); dark Night Study (#0F1419/#161D24/
  #E6EDF3/#79C0FF). Serif titles/statements/proofs, sans
  nav/tables, mono IDs/Lean. Container 1160px, prose 68ch.
- Theorem page: breadcrumb, serif H1, attribution/date,
  epistemic status bar (RH label verbatim + unreviewed/
  no-journal/Clay Active/Dirichlet-only), §1 Statement box,
  §2 Big Idea → Figure slot → Structured Proof Levels 0–4 +
  Compare Routes + common mistake + widget, §3 Lean decl +
  pinned source + axioms + boundary, §4 L1–L6 ledger +
  computation + AI contribution, §5 Dependencies Built On→
  Current→Used By + knockout/pin, §6 History/sources.
  Right rail: quick facts, View/Copy Lean, Copy citation/
  BibTeX, Print, Challenge, companion media conditional,
  anchors. Print stylesheet (journal-paper theorem page).
- Banzai: out of header, catalogue and theorem body (guard-
  checked); remains only in media/Briefings/Learn contexts.
  No starfield/glow/rain on front door.

## Figure slot & provenance
Registry `model/figures.json` (caption, provenance_type,
alt_text, verified_by, svg). Slot in §2 under Big Idea, above
Structured Proof; journal "Figure 1. …" caption + hairline
frame, print-safe; renders nothing when no figure. Exact
figures deterministic inline SVG only; illustrative must carry
"Illustrative diagram — not a formal proof" (renderer-enforced).
Shipped figures (3): pythagoras (3-4-5 triangle), geom-sum
(partial sums to 2), cantor (diagonal grid) — all
deterministic-svg, coordinates exact.
Theorems still needing a figure (39, for Gemini/AI Studio —
exact diagrams must be deterministic SVG/code-verified, never
generative raster): primes, sqrt2, sum, fta, euclid-lemma,
bezout, fermat, angle-sum, pigeonhole, binomial, harmonic,
am-gm, ivt, wilson, crt, euler, rational-root,
cauchy-schwarz, well-ordering, division-algorithm,
completeness, archimedean, bolzano-weierstrass, sqrt-p,
rolle, mvt, squeeze, evt, riemann-hypothesis,
fermat-last-theorem, poincare-conjecture-3d,
fundamental-theorem-of-calculus, euler-product,
basel-problem, prime-reciprocals, chebyshev-bounds,
bertrand, prime-number-theorem, dirichlet-theorem.

## Guards & evidence
- Full suite ALL CHECKS PASS on final bytes
  (`cycle24-work/monograph-phase1/build5.log`, 13 Dec 8:26pm;
  earlier runs starved by parallel video renders, load >15).
- Harness: mono-catalogue/filter/open, tabs-switch,
  every-destination-2taps, reload persistence PASS
  (`harness1.log`).
- R44–R46 retired with Observatory; R47 Monograph added
  (catalogue completeness/model order, masthead/ledger/facets,
  observatory remnants banned, Banzai exclusion, figure
  registry provenance/alt/SVG, print CSS, derived counters).
  Sabotage: `break_r47.py` (6 mutations) — see break-r47.log.
- R34 token pins, R37 nav geometry, R38 section order
  re-pinned to monograph; token contrast guard PASS both
  themes; token inventory strict (mono.css/mono.js registered).
- Manifest: `cycle24-work/monograph-phase1/push-manifest.json`
  (146 files, manifest-bind verified).

## Honest scope / next
Phase 1 only: shell+tokens+Archive+Theorem page+figures+guards.
Verification/Research Lab/Briefings/Learn restyle (Phase 2–3)
and blueprint global graph (Phase 4) not done; sections remain
functional, no broken nav. Watch slot still empty (hosting
unauthorised, R42 locks hold). £0 spent.
Questions for Gemini: Q-M1 ratify +37,978B / 2,060,000B ceiling;
Q-M2 figure priority order for the 39; Q-M3 Banzai placement
line for Jake's final say.

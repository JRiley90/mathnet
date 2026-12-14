# MATHNET Monograph Phase 2 + fixes + Tier 1 figures — Evidence Pack (v31)
13 Dec 2026. Phase 1 v30 live; this build on disk only, NOT
deployed/shared. Parent: Gemini audit, then ship.

## Build
- `model/generated-prototype-v31.html`, 2,059,428 bytes
  (+21,062 vs live v30 2,038,366; R40 ceiling 2,060,000 holds,
  572B headroom — axioms table trimmed to fit, guard not moved)
- SHA-256 `c67ab157409bf5373974c963331fccc44db097098502e938744ef0d1684da432`
- Marker `v31-73a8a07aa7f4`; rebuild ×2 cmp-identical;
  full suite ALL CHECKS PASS both builds (build8/build9 logs).
- Model/evidence bar unchanged: 42 Established, 0 conjectures,
  RH label verbatim, counters model-derived. Lab still 39.

## Live-check fixes
1. Light default: root cause — dark tokens are CSS :root and
   pre-v31 stored dark prefs carried over. Fix: theme storage
   key bumped to `mathnet-theme-v31`, prefs `themeExplicit`
   flag (old stored theme ignored), head-script catch and
   prefsInit force light; explicit toggle persists.
2. Theorem title serif: `.mono-thm-title` Georgia/serif.
3. Mobile bottom nav parity: Archive/Verification/Learn/More
   (Browse retired from bottom bar; still in More).
4. Search placeholder shortened + min-width 220px.

## Phase 2 restyle
- Verification: mono masthead + ledger strip; model-derived
  Axiom footprint table (42 records; "standard trio" defined
  in intro, non-standard/zero named in full); hairline
  version boxes, serif headings, mono values. Existing Lean
  Centre/6-layer/replay/Submit-Challenge content unchanged.
- Research Lab: mono masthead, sober preprint notice
  ("Author's working preprints — unrefereed, excluded from
  Established counts"), solid hairline cards with amber rule
  (dashed hazard retired), amber-soft banner. Banzai out of
  formal chrome (R47 guard still passing).

## Tier 1 figures (registry now 9; deterministic SVG only)
- riemann-hypothesis: critical strip/line, zeros 14.13/21.02/
  25.01 at exact linear scale.
- fermat-last-theorem: Frey/modular bridge schematic,
  captioned schematic-not-proof.
- poincare-conjecture-3d: S² vs T² loops, captioned 2D analogy.
- prime-number-theorem: π(x) vs x/ln x vs Li(x) to 100,
  π exact by trial division (π(100)=25), Li midpoint integral.
- sqrt2: unit square diagonal + parity proof in caption.
- primes: sieve to 30 (10 primes exact) + Euclid N schematic.
All caption/provenance/alt/verified_by in model/figures.json;
slot renders nothing otherwise. 33 theorems still figureless.

## Guards
- R48 added (light default, serif title, bottom parity,
  placeholder, axioms table, Lab/Verification CSS, Tier 1
  presence, RH zeros, Poincaré analogy caption).
  Sabotage: break_r48.py 6/6 mutations CAUGHT individually
  (break-r48.log; per-case summary line is a script artefact,
  CAUGHT lines are the evidence).
- R12/R37/harness pins updated to v31 reality (marker,
  bottom labels, theme key) — pin updates, not weakenings.
- Manifest: push-manifest.json (manifest-bind verified).

## Batch A prep (separate, NOT admitted)
batch-a-prep.md: RL-038 fix + Thms 3.32/3.33/3.34/3.35 Lab
records prepared for Gemini review; no model edits in v31;
admission only on Gemini + parent verdict. NQE 8.7 quarantined.

## Honest scope / questions
Phase 3 (Briefings/Learn) + Phase 4 (blueprint graph) not done.
Watch slot still empty (hosting unauthorised). £0 spent.
Q-M4: ratify axioms-table trim (decl column dropped for ceiling)
or re-pin ceiling and restore? Q-M5: Batch A admission verdicts.

# MATHNET RSI Ledger — Recursive Self-Improvement

Protocol (Jake, 8 Dec 2026 6:08pm, standing for all loops):
every iteration (1) audits the previous iteration's failures,
(2) names the failure CLASS, (3) converts the lesson into a
permanent mechanical gate, (4) proves the gate catches the
class (sabotage/break-proof), (5) improves the verification
itself, not just the app. A failure class never repeats; a
repeat means the gate was wrong and gets redesigned.

Each entry: class · incident · gate · sabotage proof · status.
Status values: GATE LIVE (gate in the shipped suite + proof
caught) · GATE PENDING (gate built, proof/audit outstanding).

---

## RSI-01 — Script-order fragility
- Incident: v28 first deploy (8 Dec 2:41pm): `renderCards()`
  ran before `LAYER_META` was assigned → pageerror aborted
  tab wiring, theme toggle, hash routing, Ask. Live check
  FAILED; rolled back to v27.
- Gate: deterministic `MATHNET_BOOT()` pipeline (data →
  hydrate → indexes → mount → render → route) with boot
  assertions + visible `#boot-banner` naming the failed
  step; generator lifts `LAYER_META` before Explore;
  `evPipsHTML` hardened via `layerMetaSafe()`.
- Sabotage proof: R35-1 (delete LAYER_META), R35-2 (remove
  render step), R35-3 (reorder steps), R35-6 (missing pips
  fn), R35-17 (remove token assertion), R35-18 (remove
  banner) — all caught.
- Status: GATE LIVE (fix pass 1, CI #82 green).

## RSI-02 — Static guards never execute the page
- Incident: same v28 failure — every static guard passed
  while the shipped page was dead on load. The guards read
  code; nothing ran it.
- Gate: R35 load-time guard (`model/test_load_time.js`)
  executes the shipped bytes headlessly: zero pageerrors,
  first-load counters before interaction, every control
  responds, every card/chip/link lands, Ask answers from
  records, deep links, keyboard focus, perf budgets.
- Sabotage proof: break_r35.py mutations R35-1..18 each
  reintroduce a defect class; suite must exit non-zero
  with the R35 FAIL line.
- Status: GATE LIVE; extended every fix pass (verification
  improves itself — see RSI-10).

## RSI-03 — Zoomed-state phone scroll trap
- Incident: v28 redeploy live check (8 Dec 6:02pm):
  `.graph-stage.graph-zoomed{touch-action:none}` — after
  zoom/focus (incl. wow landmark), touch on canvas panned
  the graph instead of scrolling the page. Same class as
  the Atlas 6:54am scroll trap.
- Gate: page-scroll-first at every zoom level
  (`touch-action:pan-y` always; `scrollIntent()` JS guard
  aborts vertical touch drags to the page scroll); full
  pan behind the explicit Move-graph toggle
  (`.graph-moving` owns touch capture); R35 executed test
  `zoomed-scroll-escape` + `pinch-zoom-still-works` +
  `move-graph-toggle`; static ban on any
  `.graph-zoomed{...touch-action:none}` rule.
- Sabotage proof: R35-19 (reintroduce trap rule), R35-20
  (neuter scrollIntent).
- Status: GATE LIVE (fix pass 2).

## RSI-04 — Router hijacks in-page anchors
- Incident: v28 redeploy live check: unparseable hashes
  (e.g. `#ai-src-AI-001-primary`) routed to Universe
  instead of scrolling to the source line; Learn in-page
  anchors (`#learn-part1`) had the same defect class.
- Gate: anchor-aware `applyHash()` — hashes matching an
  existing element id activate the owning view, scroll to
  the element (scroll-margin clears sticky chrome), never
  reroute; router hashes (`#proof=/#view=/#lab=/#ai=`)
  and unknown hashes keep their routes. R35 tests:
  `anchor-hash-scrolls-not-reroutes`,
  `anchor-hashchange-scrolls`, `unknown-anchor-fallback`.
- Sabotage proof: R35-21 (disable anchor branch).
- Status: GATE LIVE (fix pass 2).

## RSI-05 — Sticky chrome covering content
- Incident: v28 redeploy live check: status bar inside
  the sticky nav wrapped to five lines at 390px, covering
  the top slice of content; anchor scroll-margin could
  not clear it.
- Gate: ≤640px status collapses to one horizontally
  scrollable line; `[id]` scroll-margin-top 140px desktop
  / 104px phone; R35 sticky-height assertion recomputes
  sticky chrome height from the shipped CSS (tab
  min-height + paddings + status line) and requires the
  margins to clear it.
- Sabotage proof: R35-22 (restore wrapping status).
- Status: GATE LIVE (fix pass 2).

## RSI-06 — Invisible Banzai via CSS shorthand
- Incident: Gemini theme audit B1 (8 Dec 1:58pm):
  `.banzai-avatar{background:transparent}` shorthand reset
  `background-image` to none — Banzai invisible everywhere.
  R32 missed it (checked `background-color` + first rule
  only).
- Gate: shorthand removed; R32 sweeps every
  `.banzai-avatar` rule and rejects any `background:`
  shorthand in override rules.
- Sabotage proof: R32-SH mutation reintroduces the
  shorthand → caught ("rule[4] uses background: shorthand").
- Status: GATE LIVE (theme fix pass, CI #80 green).

## RSI-07 — Atmosphere loop death on tab switch
- Incident: Gemini theme audit B2: rain/pulses froze
  permanently after the first Universe→tab→Universe
  switch (deferred stage never re-kicked the rAF loop).
- Gate: `kickAtmo()` at end of `draw()` + explicit kick
  in `showView('universe')` (fix pass 2); zero-spin
  preserved when hidden/deferred/reduced-motion/off.
  R35 tests: `atmosphere-resumes`,
  `atmosphere-zero-spin-deferred`,
  `showview-kicks-atmosphere`.
- Sabotage proof: R34-4 (atmoShouldRun stop conditions),
  R35-24 (remove showView kick).
- Status: GATE LIVE.

## RSI-08 — CI text-only fallback missing
- Incident: Gemini Inc 4 audit B3: the Banzai cut-out PNG
  is binary; the text-only GitHub repo would fail CI on
  `check_committed_html.py` + R32 without a text fallback.
- Gate: `model/assets/banzai-cutout.b64.txt` shipped;
  fallback build verified byte-identical with the PNG
  removed; included in every push manifest.
- Sabotage proof: fallback equality run (PNG renamed →
  FRESH + ALL CHECKS PASS) recorded Inc 4 §4.6; CI #77
  green on the text-only tree.
- Status: GATE LIVE.

## RSI-09 — Number drift in records
- Incident: Inc 4 audit B2: Dirichlet "ending 7" lane
  count 2,412 was the mod-5 class count including p=2
  (true ending-7 count 2,411) — a number copied from a
  report instead of recomputed. Same class: Inc 3
  Chebyshev constants (B1).
- Gate: every staged number recomputed from source before
  staging (sieve/comp-checks, never report text); T21
  deep-URL pin; comp-check suite asserts π/lane values
  in the pipeline.
- Sabotage proof: comp-check self-tests (skew bound
  fails when counts are perturbed); Inc 4 fix pass
  recomputed all PNT/Dirichlet numbers by sieve and
  matched before staging.
- Status: GATE LIVE.

## RSI-10 — Verification-harness fidelity (gate redesign)
- Incident: fix pass 2 development: the R35 stub
  dispatched DOMContentLoaded twice (document pushed
  twice into the event path), double-wiring graph init —
  the Move toggle cancelled itself, and queued camera
  animations polluted draw-count measurements. The gate
  itself was wrong, not the app.
- Gate redesign: stub event path contains the document
  once (real DOM semantics); graph `init()` is
  idempotent (`initDone` guard) so double-wiring is
  structurally impossible; scroll tests measure
  synchronous handler draws after draining animations.
- Sabotage proof: R35-20/R35-19 exercise the redesigned
  path; the double-dispatch class is pinned by the
  single-listener behaviour the toggle test now asserts
  (one click = one toggle, aria-pressed flips).
- Status: GATE LIVE (fix pass 2). Lesson: when a gate
  fails, suspect the gate's fidelity before the app —
  and fix both.

## RSI-11 — Unobservable states in live checks
- Incident: v28 redeploy live check could not observe
  dark mode, animation frames, scroll gestures or Tab
  traversal (inspection limits) — acceptance items went
  unverified rather than failed.
- Gate: R35 executed dark/light capture assertions
  (tokens resolve per theme, graph paints, counter +
  Banzai present in dark); scroll-gesture and keyboard
  checks executed headlessly; live check remains the
  final authority for real-device behaviour (probes ≠
  Jake's phone).
- Sabotage proof: R35-25 (dark --bg swapped to light
  value → dark capture fails).
- Status: GATE LIVE (fix pass 2); real-phone confirmation
  still Jake's, per the Atlas lesson.

## RSI-12 — Perceptual calibration of subtle non-text layers
- Incident: light-mode rainGlyph alpha 0.035 (Gemini's
  own theme spec value) composited over #EDF2F0 at
  ~1.05:1 luminance ratio — nearly invisible on a bright
  mobile LCD. Gemini's audit checked the implementation
  matched the spec verbatim, not that the value was
  perceptible (spec-echo bias; light-vs-dark perceptual
  asymmetry ignored).
- Gate: R35 pins light rainGlyph alpha in [0.055, 0.09]
  (shipped 0.06, rainHead 0.10; composited CR ~1.09:1
  trail / ~1.16:1 head).
- Sabotage proof: R35-23 (restore 0.035 → caught).
- Status: GATE LIVE (fix pass 2). Step 2 upgrade:
  replace/supplement the raw-alpha band with a
  palette-independent composited CR band [1.08, 1.22]
  in BOTH themes.

## RSI-13 — Audit diff-blindness & spec-echo bias
- Incident: Gemini's static audits cleared v28 despite
  five defect classes later caught by live checks (boot
  crash RSI-01/02, zoomed scroll trap RSI-03, anchor
  hijack RSI-04, sticky height RSI-05, light rain
  RSI-12). Audits matched diffs against the spec and
  ran syntax checks; they never executed the page,
  traced post-interaction states, swept cross-subsystem
  links, or computed pixel/luminance budgets.
- Gate: every audit (Gemini's and Muse's) verifies
  executed load-time harness output, post-interaction
  states, cross-subsystem link/anchor sweeps, and
  computed pixel/luminance budgets — never diff-vs-spec
  matching alone. Gemini standing gate: never clear a
  build on static diffs + syntax checks when a new
  cross-module symbol is invoked at boot/load; require
  the executed harness log + script-order trace.
- Sabotage proof: the R35 break-proof suite itself
  (R35-1..25) is the standing proof that executed
  checks catch what diff-reading missed; each new
  defect class adds its mutation before the next ship.
- Status: GATE LIVE (fix pass 2; process gate, enforced
  by R35 + pack rules).

---

## Gemini self-audit (received 8 Dec 2026, shared Doc export20 §2)

Gemini audited its own Theme Spec (8 Dec ~6:40am),
Theme Audit (~1:58pm) and 100x Review (~2:57pm)
against the five defect classes live checks caught.
In substance:

1. Script-order & load-time gap (RSI-01/02): the spec
   added `evPipsHTML` to Explore cards without
   specifying init ordering across the concatenated
   script; the audit relied on diff reading + node
   --check, which passes on hoisted-but-undefined vars.
   Gate now live: R35 + MATHNET_BOOT + Gemini's
   standing executed-harness audit gate (RSI-13).
2. Post-interaction state regression (RSI-03): the
   spec's #wow-landmark triggers the pre-existing
   zoomed scroll trap; the 100x Review even recommended
   touch-action:none (rejected by Muse). Audits checked
   touch-action only at rest (k=1), never the
   post-interaction .graph-zoomed state. Gate live:
   R35-19/20. Proposed extension: zoomed-scroll-escape
   immediately after #wow-landmark as well as #zoom-in;
   ban touch-action:none outside explicit user-toggled
   capture classes (.graph-moving).
3. Cross-subsystem routing collision (RSI-04): router
   audits tested only the router's own synthetic inputs,
   never the actual <a href="#..."> links other views
   emit. Gate live: R35-21. Proposed extension: sweep
   EVERY internal <a href="#..."> in the shipped HTML;
   each must parse to a valid route OR resolve to an
   existing element id and scroll without rerouting.
4. Unbudgeted sticky chrome height (RSI-05): spec used
   qualitative prose ("clean single-line wrap") while
   raising mobile min-height to 44px inside the sticky
   nav, never summing sticky heights against
   scroll-margin. Gate live: R35-22. Extensions below.
5. Perceptual under-calibration (RSI-12, new): spec
   authored 0.035 by eyeball analogy to dark mode;
   audit verified spec-match, not perceptibility.
   Gate live: R35-23 alpha band; CR-band upgrade below.

Gemini verified RSI-01..11 accurate and well-evidenced
(RSI-10 harness-fidelity redesign and RSI-11 executed
dark/light captures singled out as particularly
strong), and proposed RSI-12/13 (adopted above).

## Step 2 hardening backlog (non-blocking, from Gemini fix-pass-2 audit)

- Mid-width wrap gap 641–850px: extend the
  single-line nowrap/scroll rule to 860px (matches the
  narrow graph breakpoint); at 641–850px two-row tabs
  + 2–3 line status ≈175px > 140px margin.
- Phone scroll-margin 104px → 116px (OS font scaling
  1.25× puts sticky height ~103px); R35 to compute
  with max(tab_min, 44px) (~93px real vs ~89px
  estimate) + explicit sticky-height ceiling ≤104px;
  `.status-inner>*{white-space:nowrap;flex-shrink:0}`
  safer than `>span`.
- RSI-04 anchor sweep extension (every internal
  href="#..." asserted route-or-scroll).
- RSI-12 composited CR band [1.08, 1.22] both themes.
- R35-22 diagnostic ordering: check nowrap/overflow-x
  explicitly before parsing stPadM so the failure
  names the defect.
- Fix-2 notes: guard anchor branch against
  owner.id === 'view-detail' (crafted #detail-body
  hash); wrap aid in try/decodeURIComponent for future
  non-ASCII ids; verify setHash replaceState error
  handling in file:// and sandboxed-iframe contexts
  (no location.hash fallback double-push).
- Fix-1 polish: hold touch pan/drag until horizontal
  slop (kills sub-6px micro-jitter); add pillDown to
  the scrollIntent guard; consider auto-resetting
  Move-graph mode on zoom-reset/tab-leave + inline
  hint when ON at narrow widths. Real-device pinch
  feel remains Jake's S25 confirmation (RSI-11).

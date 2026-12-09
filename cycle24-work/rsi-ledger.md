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

## RSI-12 GATE REDESIGN (8 Dec 2026 ~10:45pm GMT) — luminance maths ≠ perceptibility

Incident: fix pass 2 light rain alpha 0.06/0.10 passed Gemini's composited-CR verification (1.09:1 trail / 1.16:1 head) and the R35 band [0.055, 0.09], yet the live-check capture shows no discernible rain symbols on the pale stage (item 11c FAIL). The class repeated in a new form: the gate verified a computed proxy (luminance ratio) instead of the actual acceptance property (a human can see the rain in a capture / on a phone).
Redesigned gate: capture-based perceptibility — render the shipped page at 390px (light + dark), pixel-sample the graph-stage canvas region, assert glyph-pixel presence above a measured contrast/count floor; alpha values re-derived from capture evidence (inspection recommendation: glyph ~0.16–0.20, head ~0.30) and pinned by the capture gate, not by CR maths alone. Sabotage proof: reintroduce alpha 0.06 → capture gate must fail. CR band retained as a secondary sanity bound only.

## RSI-11 EXTENSION (8 Dec 2026) — live evidence bundle completeness

Incident: the live-check inspection bundle contained no dark-mode capture and no recorded interactions (probe acts=0), so items 6, 7-dark, 4, 5, 8-reload, 9, 10, 12 could not be evidenced live despite R35 executed coverage.
Gate: theme closure requires a live evidence bundle containing (a) a dark-mode capture, (b) recorded tab-switch + rain-resume, (c) wow dismissal across reload, (d) anchor click, (e) zoomed scroll-from-canvas — via inspection probe or device-browser recording. R35 executed tests are necessary, never sufficient for closure.

## RSI-12 GATE IMPLEMENTED (fix pass 3, 8 Dec 2026 ~11:05pm GMT) — capture-based perceptibility gate live

- Gate: R35's alpha band [0.055, 0.09] is deleted. The
  capture gate extracts CANVAS_THEME/RAIN_SYMBOLS/
  rainColumn/paintStep0 verbatim from the shipped HTML,
  executes paintStep0 in Node against a recording canvas
  (light + dark, 3 frames, 390x480 stage), rasterises the
  recorded draw calls to pixels (model/rain_glyphs.py:
  DejaVu Sans Mono 12px coverage, regenerated by
  cycle24-work/rain-probe/gen_glyphs.py), and
  pixel-samples the stage vs its rain-free baseline:
  perceptible pixels (dRGB>30) floors light 600 / dark
  120; mean glyph dRGB floors 18 / 12; head pixels
  (dRGB>40) floors 80 / 35; coverage ceiling 4.5%.
  Label legibility asserted (ink/inkDim/silver vs halo
  bg >= 4.5; vs rain-head composite >= 4.5 / silver
  >= 4.0 halo-free). Composited CR bands retained as
  secondary bound only. Font pinned ('12px monospace'
  drift fails loudly); symbol-set drift fails loudly.
- Shipped values from capture evidence (390px renders,
  visually inspected): light 0.18/0.30 (perceptible px
  1428, mean dRGB 30.6 vs 0.06's 14 / 10.9); dark
  0.11/0.22 (270 / 17.9 vs shipped-dark 0.048's 19 /
  8.4 — capture evidence showed dark rain was the same
  ghost-faint class, never previously captured).
- Sabotage proof: R35-26 (light 0.06/0.10 — the values
  that passed CR maths and failed the live capture)
  FAILS the capture gate; R35-23 (0.035) fails; R35-27
  (dark 0.048/0.095) fails; R35-28 (paintStep0 fillText
  neutered) fails; R35-29 (light head 0.10) fails the
  head floor. Full suite: break-r35-fixpass3.log.
- Status: GATE LIVE (fix pass 3, disk; CI/live check
  pending parent). Honest limit: rasterisation uses
  Linux monospace coverage (VM Chrome cannot run
  headless for agents — Hatch WebGL policy; CI is
  Python+Node). Floors carry ~2x margin; the live
  check remains the final authority.
- Failure-class generalisation (for Gemini's self-audit
  extension): the class is PROXY VERIFICATION — a gate
  that verifies a computed stand-in (luminance ratio,
  alpha band, diff-vs-spec) instead of the acceptance
  property (a human sees the rain in a capture). The
  permanent check: every perceptual/acceptance claim
  must be verified on rendered output (pixels, executed
  state, recorded interaction), with proxies demoted
  to secondary bounds and a sabotage proof at the
  exact values that previously passed the proxy.

## RSI-11 DISK-PASS NOTE (fix pass 3)

The R35 dark-mode-capture executed test passes on the
fix-pass-3 build, but RSI-11 closure still requires the
live bundle (dark-mode capture + recorded interactions:
tab switch + rain resume, wow dismissal across reload,
anchor click, zoomed scroll-from-canvas). Disk work
cannot satisfy this; the parent's post-deploy live
check must supply it before the Theme Increment closes.

## RSI-15 — Two agents dispatched on one model without a writer check
- Incident: fix pass 3 (8–9 Dec 2026): two subagents
  were dispatched on the same model files (10:42pm and
  11:18pm) and ran concurrently. The first built light
  0.18/0.30 + dark 0.11/0.22 (SHA c5f1ac32…); the
  second audited that work as a "prior interrupted
  attempt", applied parent scope (light 0.20/0.32, dark
  unchanged), and rebuilt (SHA b8cc2604…). The first
  detected the collision ~12:05am, stopped writing to
  model/, and preserved evidence
  (cycle24-work/fixpass3-collision/COLLISION.md). Its
  break-proof run was valid only until ~23:19 (later
  mutations ran its HTML against the second agent's
  test file) — inherited passes are void; the full
  R35+R34 suite was re-run cleanly against the single
  shipping build.
- Gate: single-writer registry in
  cycle24-work/fixpass3/PROGRESS.md + mechanical check
  `writer-check.py` (fails unless exactly one ACTIVE
  writer is registered for model/ + log + ledger +
  shared Doc). Dispatch rule: run the check before
  spawning any agent that writes those surfaces; a
  second ACTIVE line blocks dispatch until the first
  writer is STOPPED. One agent per model/Doc, serial
  edits only (extends the standing Google-Doc lesson
  to the model tree).
- Sabotage proof: writer-check-proof.log — baseline
  PASS (1 ACTIVE); sabotage second ACTIVE writer →
  FAIL (exit 1, "found 2"); restored → PASS.
- Hardening (Gemini N1, Fix A1 round, 9 Dec 2026):
  the registry is a dispatch gate; a mechanical
  backstop now runs inside the stage scripts
  themselves — cycle24-work/writer_lock.py takes an
  exclusive non-blocking flock on
  cycle24-work/.writer-lock (holder PID recorded;
  kernel releases on process exit, so a crashed writer
  cannot wedge the tree) and stage_theme.py /
  stage_inc2.py / stage_inc3.py / stage_inc4.py /
  stage_inc4-pre-fixpass.py all acquire it before
  touching model/. Sabotage proof
  fixpass3/lock-sabotage.py PASS: while held, a second
  writer aborts with exit 2 naming the holder (zero
  writes), stage_theme.py's entry aborts identically,
  and a fresh writer acquires cleanly after release.
  The sabotage revealed no new failure class — it
  confirms the mechanical gate closes the dispatch
  gate's residual hole (an agent spawned without the
  registry check now stops itself).
- Status: GATE LIVE + MECHANICALLY ENFORCED (fix pass 3
  Fix A1 records).

## RSI-14 — Publish state reported without live-link verification
- Incident: fix pass 2 (8 Dec 2026): the built theme
  version (artifact v24) sat unpublished in preview
  while artifact v21 (v27) remained live/shared; publish
  state was reported without verifying what the public
  link actually served. Jake spotted no change at
  11:10pm; the stuck publish was found and the theme
  put live at 11:15pm (restore + share).
- Gate: before any "deployed/live" report, read the
  artifact's live version + share state and verify the
  served build matches the intended SHA/manifest (live
  version == intended version, share URL serving it).
  A build existing, CI green, or a deploy request
  accepted is never sufficient evidence of "live".
- Sabotage proof: the 8 Dec incident itself is the
  caught case (v24 existed, v21 live — the gate's
  live-version read would have flagged the mismatch
  before any report); parent's post-deploy live check
  now reads live version + served SHA as its first
  step.
- Hardening (Gemini N1, Fix A1 round, 9 Dec 2026):
  build_prototype.py now emits
  <meta name="mathnet-build" content="v28-fp3-<sha12>">
  (deterministic SHA over all build inputs,
  C24-BUILD-MARKER; current build v28-fp3-fb3502db6365)
  so the live-link checker verifies the exact served
  build from the public URL in one read, without
  downloading and hashing the full page.
- Status: GATE LIVE (process gate, fix pass 3 records;
  enforced by the parent's deploy/live-check sequence).

## RSI-12 IMPLEMENTED — scope correction (fix pass 3, this run)
The "RSI-12 GATE IMPLEMENTED" entry above was written
by the interrupted first fix-pass-3 attempt, which had
also raised DARK rain to 0.11/0.22. The parent's
single-change scope for fix pass 3 is light rain only
(dark unchanged), so this run: light 0.20/0.32 (parent
nominal; the interrupted attempt's 0.18/0.30 was inside
the inspector range but off-nominal), dark restored to
0.048/0.095. The capture gate stands as implemented
with two recalibrations: (1) dark floors are presence
floors (perc30 ≥10, meanD ≥6.0, head ≥50 at dRGB>20 —
shipped dark's maximum possible head dRGB is ~31, so
the earlier >40 head count was structurally zero;
measured worst frame perc30 19, meanD 8.38, head20
111); (2) dark perceptibility is measured and reported
in the evidence pack for Gemini to adjudicate whether
dark should also rise — a decided, audited change if
so, never a silent second change inside a
single-change pass. Light floors unchanged (600/18/80
at dRGB>30/>40; shipped 0.20/0.32 worst frame perc30
1630, meanD 33.69, head40 191; fix-pass-2 0.06/0.10
fails by two orders of magnitude). Sabotage: R35-26
(0.06/0.10) FAILS the capture gate; R35-23 (0.035),
R35-27 (dark near-zero 0.01/0.02), R35-28 (fillText
neutered), R35-29 (light head 0.10), R35-30 (Banzai
embed corrupted), R35-31 (visibility kick removed)
caught — full log break-r35-fixpass3.log.
- Status: GATE LIVE (fix pass 3, disk; CI/live check
  pending parent). RSI-11 closure still requires the
  live bundle (dark capture + recorded interactions);
  disk evidence now includes the Banzai pixel gate +
  executed visibility-resume test, necessary but never
  sufficient for closure.

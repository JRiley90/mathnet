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

## RSI-16 — Incomplete push manifest (CI #85, 9 Dec 2026)
- Incident: Fix Pass 3 push (9098333d) omitted model/rain_glyphs.py, a new local module imported by test_prototype.py's R35 capture gate. Local suite passed (file on disk); CI failed solely on the missing module. Class: INCOMPLETE PUSH MANIFEST — the pushed tree was never checked for closure under local imports.
- Gate: cycle24-work/check_push_manifest.py — scans every CI suite for local imports + referenced harness files and fails unless each is in the push manifest or the committed tree list. Sabotage proof (9 Dec): manifest omitting rain_glyphs FAILS naming `model/test_prototype.py imports rain_glyphs (model/rain_glyphs.py)`; the CI #85 manifest would have failed this gate before upload.
- Process lesson: local green ≠ pushed-tree green. The gate runs before every push, with the committed-tree list refreshed from the remote.
- Residual: the fix push itself needs Jake's GitHub write approval; three detached-run approvals timed out (9 Dec 5:07/6:11/8:30am). Approval-gated writes from detached loops are a known bottleneck — surface the pending push to Jake promptly rather than retrying silently.

## RSI-17 — Duplicate push attempts while an equivalent approval sat pending (9 Dec 2026)
- Incident: after CI #85 (RSI-16), the rain_glyphs.py fix push was attempted three times from detached loop runs (9 Dec 5:07/6:11/8:30am); each GitHub write approval timed out unanswered. Meanwhile a foreground approval for the identical push (model/rain_glyphs.py + model/test_load_time.js -> JRiley90/mathnet main, requested 2026-12-09T06:12:35Z, approval connector-attempt-71b101eebadb42475ca8ea238069eb9410aa6838b7d8299f81295b1d44519be9) sat pending. Class: APPROVAL BOTTLENECK / DUPLICATE PUSH ATTEMPTS — the loop re-ran the blocked action instead of checking the approval state and surfacing the one pending card.
- Gate: cycle24-work/check_pending_push.py — before any GitHub push, snapshot pending approvals (permissions.list_pending) to JSON; if any pending purpose covers JRiley90/mathnet push + any manifest path, BLOCK (exit 1), surface that pending card to Jake as the single decision, and do read-only prep only. Never create a duplicate push approval.
- Sabotage proof (9 Dec 10:22 run): current pending snapshot (fixpass3/pending-approvals-20261209-1022.json) BLOCKS naming both manifest paths + approval id; empty-pending sabotage PASSes. Gate catches the exact 5:07-8:30am class before the push call is made.
- Process lesson: a repeated failure class means the gate gets redesigned, not the action re-run (RSI protocol D). Approval-gated writes from detached loops are surfaced promptly with the pending card named, never retried silently.
- Residual: the pending approval itself still needs Jake's tap; on approval the push executes from its originating task, then CI must be observed green before any deploy. Served build-marker verification through the share iframe remains unverified (RSI-14 residual).
- Self-critique addendum (same run): first run_all invocation omitted the documented --base-model/--base-anchor pair and reported PRE-FLIGHT FAILED 1/7 (anchor history no-git mode) — invocation error, not a build failure. Anchor history passes with the explicit base; corrected full run PRE-FLIGHT OK 7/7. Gate improvement: Step 2 checklist now pins the explicit base-pair invocation.

## RSI-16/17 HARDENING — Gemini Fixes M1/M2/M3 applied (9 Dec 2026 11:04am)
- Gemini verdict (export25): CONDITIONAL PASS on Fix Pass 3 close-out; M1 (blob-SHA parity manifest gate) + M2 (fail-closed repo-wide single-flight pending-push gate) mandatory before next upload; M3 (run_all no-git fail-fast) Step 2 hardening. Gemini self-audit: its Fix A1 clearance never verified the upload manifest or approval queue (repeated class CI #22/#34/#44/#85); new gates G11 (no clearance without verbatim M1 output + 4/4 self-test) and G12 (M2 fresh-snapshot single-flight on every push).
- M1 applied + proven: self-test 4/4; live complete-tree (105 files) pending manifest PASS; sabotages omit-rain and omit-test_load_time both FAIL naming the class. Lesson: remote-tree snapshot must cover every CI-referenced root (first 59-file snapshot false-flagged 6 cycle*-work refs, all verified present remotely).
- M2 applied + proven: self-test 5/5 (exact-path block, repo-wide no-filename block, stale fail-closed exit 2, expired ignore, empty pass); live BLOCK on approval 71b101ee...
- M3 applied + proven: no-arg run_all exits 2 fast with explicit base-pair diagnostic; M1 caught M3's own stale-blob divergence, next-push manifest (3 paths) PASS.
- Residual: Jake's approval tap still pending; served-marker iframe read path to be executed at G10 live check (visible Build token in v29a if platform blocks frame meta read).

## RSI-18 — Gate false-alarm at rest: writer-check could not express "safe to start" (9 Dec 2026 11:15am)
- Incident: loop run scheduled 10:57am started 11:15am, minutes after the 11:04am run's records landed (11:10am). writer-check.py (RSI-15) at rest — 0 ACTIVE, all writers COMPLETED, the correct state between loops — exited FAIL ("expected exactly 1 ACTIVE writer, found 0"), the identical signal to a two-writer collision. Class: GATE FALSE-ALARM AT REST / UNGATED LOOP-START. The dispatch gate was sound; the start moment itself had no mechanical check, so "is it safe for me to start" rested on a human reading PROGRESS.md — exactly the hope-based discipline RSI-15 exists to remove, one step earlier in the sequence.
- Gate: writer-check.py --start <agent> (RSI-18 redesign; backup writer-check.py.pre-rsi18). PASS iff 0 ACTIVE (safe to register) or sole ACTIVE is the caller; FAIL exit 1 if sole ACTIVE is another agent or >=2 ACTIVE; fail-closed exit 2 on empty registry, duplicate agent ids, unknown status. Default dispatch mode unchanged (exactly 1 ACTIVE), so every prior proof and caller still holds.
- Sabotage proof (rsi18-gates-20261209-1115.log): self-test 10/10 PASS (start zero/self/other/two/duplicate/unknown/empty + dispatch one/zero/two); live: dispatch PASS (agent-G sole ACTIVE), --start agent-G PASS, --start agent-X FAIL exit 1 naming agent-G. The pre-RSI-18 at-rest FAIL (exit 1, found 0) is the caught case the new mode resolves.
- Verification improvement (protocol C): gates must be checked at every state the system legitimately occupies, including rest — a gate that only distinguishes "exactly one" cannot tell idle from collision. Generalised rule: every registry/lock gate gets an explicit start-mode verdict, tested at 0, self, other, and many.
- Residual: registry remains file-based (PROGRESS.md lines); a writer that crashes without marking COMPLETED leaves a stale ACTIVE that --start correctly blocks on — recovery is a human/STOPPED edit with evidence, by design. Gemini verdict on RSI-18 requested (GO DUE 11:15am); blocking fixes land before any upload.

## R36 BASELINE (v29a prep, 9 Dec 2026 11:15am) — token migration measured, not guessed
- Gate-in-waiting: cycle24-work/token_inventory.py classifies colour literals in 9 CSS-bearing sources as TOKEN (custom-property definition, :root/[data-theme] block, CANVAS_THEME/*PALETTE JS object) or STRAY (hardcoded in a rule); --strict exits 1 on any stray and becomes the v29a R36 ship gate. Self-test 7/7 PASS (incl. canvas-theme-object: palette counts as token, a raw fillStyle hex after it counts stray).
- Baseline on shipping build ded48585…: TOKEN 114 (86 distinct), STRAY 93 (63 distinct) — cycle20.css 56, build_prototype.py 28, graph_v2.js 6, boot_v28.js 3 (token-inventory-20261209-1115.json). Strict FAILs today with 93 strays: correct — the gate measures the migration before CSS is rewritten (RSI-13).
- Self-critique: first scanner draft counted 137 strays by treating CANVAS_THEME constants as strays; canvas cannot reference CSS variables, so the palette object is a token source. Corrected before the baseline was recorded; the 137 figure is retained here as the caught overcount. Known scanner limits put to Gemini: named colours, gradients, SVG fills inside JS strings.

## RSI-18b/c + R36 v3 — Gemini code-verified re-audit fixes (9 Dec 2026 11:31am)
- Gemini re-audit (export30) code-verified pack v2 (G13a PASS) and caught real bugs in both gates — the pack-completeness gate worked exactly as designed: summary-only packs hide code bugs; full-source packs expose them. RSI-18 bugs: start/reuse-completed contradiction, malformed WRITER lines silently dropped (parse skipped non-matching lines -> 0 ACTIVE -> PASS -> silent collision), claim corrupts registry when last row lacks trailing newline. R36 bugs: var() fallback double-bypass (truncated [^)]* + in_var skip), greedy named-colour shadowing, SVG/JS named misses, 36/148 named list, line-level is_custom, unanchored token-block open, multi-line Lab selector, rgba()-helper false positives, --html allowlist/print gaps, partial-missing fail-open, unscanned base template.
- Fixes: writer-check v4 (line-based parse, malformed -> exit 2; start reuse -> exit 2; claim newline-safe, temp-file + os.replace under flock, lock_path injection; 18/18). token_inventory v3 (balanced var() iterator, 148 named colours, var-blanking, SVG/JS named, anchored token blocks + per-declaration top-level classification, numeric-channel FUNC_COLOUR, pending_lab multi-line, --line-glow, print exemption, compiled allowlist by value, any-missing fail-closed, base template in sources; 28/28). Baseline v3: sources 129 unallowlisted, compiled 115 — compiled is the v29a target; the 14-literal delta is template content the builder strips, now visible instead of hidden.
- Generalised lessons: (1) regex findall over structured lines silently drops malformed rows — parse line-by-line and fail closed on any unparseable record. (2) A scanner's exclusions (in_var skip) must be tested against the constructs they exclude (nested fallbacks). (3) Source-scan and compiled-scan counts must reconcile; a gap between them is an unscanned input until proven otherwise.
- Gemini G13b: read-back did not run 11:15am; root cause OVERSIZED-DOC TOOL-TRUNCATION / MID-DOC SEAM DRIFT. Remedy proposed (Jake's approval): archive Cycles 1-23, keep shared Doc <40KB. Muse-side mitigation meanwhile: verdicts are read by export search (find GO DUE, read following entry) regardless of placement — placement drift cannot hide a verdict from this loop's read path.

## RSI-19 — Lock-state divergence: three writer signals checked one at a time (9 Dec 2026 11:57am)
- Incident: at loop start the single-writer signals disagreed — PROGRESS registry 0 ACTIVE (correct), flock free (correct), lock-file content "pid=19447 owner=stage_theme.py" with pid 19447 dead (phantom writer to any lock-file reader). writer-check --claim records the short-lived claim process's pid, so registry pid fields never prove liveness. Class: LOCK-STATE DIVERGENCE — each gate was sound alone; nothing reconciled them. Sub-class caught live the same iteration: BACKGROUNDED-EXEC ORPHANS — orphaned background shells re-ran stage_theme.py concurrently; the new gate's STAGE-HELD report exposed them (pids 39969/40339 trees killed; build hash intact).
- Gate: cycle24-work/check_lock_state.py reconciles registry + flock probe + lock content + zombie-aware pid liveness. Gemini 12:20pm verdict (PASS WITH CHANGES) hardened it: STAGE-HELD blocks by default (exit 1; exit 0 only --allow-stage-held + in-tree ancestor pid), lock agent= mismatch DIVERGENT, atomic no-create probe (read under LOCK_EX), /proc zombie check, --as single-use/invalid validation at rest. Self-test 22/22 PASS incl. live-flock sabotage + missing-lock no-side-effect. Rule: check_lock_state must read REGISTERED-ACTIVE (flock free) before any stage run; STAGE-HELD outside the current process tree = stop and reconcile.
- Gemini self-audit (protocol D): its 11:31am re-audit treated .writer-lock as an opaque mutex and never inspected its content — class SINGLE-SIGNAL LOCK TUNNEL VISION; new Gemini gate G14 (cross-signal reconciliation & orphan block) recorded.
- Verification improvement (protocol C): gates must reconcile every signal the system emits, not each in isolation; a prose rule ("stop and reconcile orphans") that the gate's exit code contradicts is not a gate (Gemini BLOCKING-1).
- Residual closed same iteration: writer_lock.acquire now appends agent= from MATHNET_WRITER_AGENT when set (lock-sabotage PASS; live content pid=50732 owner=sabotage-agent-test.py agent=agent-H parsed by the gate); loop stage runs set the env var so mismatch detection has data. Registry pid= remains claim-process pid (documented, never used for liveness).

## RSI-20 — Ship-path unrehearsed: closure check never exercised while deploy blocked (9 Dec 2026 12:57pm)
- Incident: five consecutive loop iterations (10:22-11:57) improved disk gates while G10, the post-deploy closure check (served marker read, dark+light captures, recorded interactions, 390px), remained unproven. Class: SHIP-PATH UNREHEARSED — the blocked step's verification route was never exercised against the live surface while waiting; a platform-blocked marker read would have stalled closure after deploy (RSI-11/14 pattern). Gemini counterpart class: UNREHEARSED CLOSURE-PATH & PROSE-GATE BLIND SPOT; new Gemini gate G15 (deploy blocked >=1 iteration => live closure-route rehearsal before deploy; prose closure never accepted).
- Gate: cycle24-work/g10_livecheck_gate.py — fail-closed verifier over a structured JSON live-check report. V3 (Gemini drop-in, applied verbatim): external --expected-marker (self-attestation blocked), NaN/Infinity rejected, RSI-11 interactions (acts>=1 + theme/rain-resume/anchor/wow live, zoom-scroll disk R35), rain pixel-diff (raw>0 animation proof + changed>=100 at stated dRGB threshold + Atmosphere ON), Banzai header+ai_card, all 8 named tabs, route_correlation same-build guard, exit-2 non-masking generalized. Self-test 24/24 PASS.
- Rehearsal proof (live fp2): combined browser+inspection route measures every closure criterion; v3 verdict EXIT 1 rain-only (dark raw 2,080 animation runs but >30 49px <100 sub-perceptual; light raw 0 pixel-static) — exactly the FP3 fix target, with FP3 disk captures (270/1630) clearing the floor. Marker route proven via inspection published-head read (fp2 head: no meta; post-deploy returns v28-fp3-fb3502db6365); browser head-read honestly blocked. V2 lesson caught live: shape errors must not mask measurable failures.
- Verification improvement (protocol C): rehearse the closure measurement route against the current live build whenever a deploy waits; encode closure criteria as code over structured evidence, never prose. Residual: light-mode live rain read pixel-static at reset scale (zoomed run raw 16) — closure run must ensure graph stage paintable + settle before pixel-diff; Jake's phone confirmation remains his to give, never asked.

## RSI-21 — Single-point-of-failure resume + proxy-gate blind spot (9 Dec 2026 ~2:25pm, agent-K)
- Incident: live build v28-fp3 (ded48585…) deployed 9 Dec ~1:57pm; two real-browser live checks conflicted on rain resume (run 1: 0 changed pixels/6s after Explore→Universe; run 2: 116 dim pixels/2s, shift 0px), wow persistence (run 2 strip back after reload), desktop anchor clearance (first lines behind sticky chrome). Gemini's pre-ship theme audit had flagged "rain would freeze after first tab switch"; R35-31/R35-24 supposedly guarded it.
- Failure class: SINGLE-POINT-OF-FAILURE RESUME + PROXY-GATE BLIND SPOT. (a) Loop restart after tab return depended on one synchronous kickAtmo() at view-switch time; ResizeObserver/IntersectionObserver return paths only scheduleDraw()d despite comments claiming re-kick; atmoTick's trailing kick was skipped if draw() threw. Any defer-evaluated kick or draw exception = loop permanently dead. (b) Gates verified proxies: harness pre-restored stage rect before the return click and asserted draw-call increase + pending rAF (a single static redraw passes); R34 pinned rain speed to imperceptible 10-20px/s (old mean 14.6px/s); R35 sticky model assumed one tab row (shipped labels wrap to two rows desktop; sticky ~160px > 140px margin). (c) Wow: code correct under persistent storage; run-2 failure consistent with storage-unavailable context (spec (e)6 defaults) — no gate covered corrupt-prefs persistence.
- Gates added: harness rain-motion-resumes-after-tab-return (sustained draw growth across two 30-frame windows, kick-before-layout ordering, no observer delivery — only the next-frame retry can rescue), rain-fall-speed-perceptible (pure rainColumn mean >=24px/s, min >=20px/s; new measured mean 41.0, min 30.0), wow-dismiss-mirror-key + wow-dismissal-survives-corrupt-prefs (dedicated mathnet-wow-dismissed mirror key); test_prototype wrap-aware sticky recompute per band (row counts from shipped label text; margin >= sticky+12px) + .node{touch-action:none} absence; R34 speed band 30-54. Sabotage: R35-32 resume chain broken, R35-33 speed reverted, R35-34 mirror write removed, R35-35 dismiss writes false, R35-36 margin 140px (break-r35-rain-resume.log).
- Fixes: graph_v2.js (speed 30-54px/s; atmoTick finally re-kick; RO/IO kickAtmo), build_prototype C24F2 next-frame kick retry + dead .node touch rule removed, cycle20.css margins 176/248/104, prefs_v28 wow mirror key. On-node touch risk verified not real (zero .node elements ship; canvas nodes use stage pan-y + scrollIntent + pointercancel, harness-executed). Build 590b4034…, 1,936,489B; rebuild x2 CMP-IDENTICAL; PRE-FLIGHT 7/7; harness 64 PASS; invariants unchanged (model 867f91a8…, chain 534, cumulative 5e6f1597714a, hard=0); captures dark 270/17.93/136, light 1630/33.72/191.
- Verification improvement (protocol C): assert the acceptance property (sustained motion over time, perceptible rate, wrap-aware geometry from shipped text), never a one-shot proxy; every documented re-kick path must be code, not comment; resume must survive adverse orderings (kick before layout, no observer delivery, draw exception). Residual: wow persistence under storage-less contexts remains impossible by design (zero cookies, spec (e)6); live re-check after deploy is the closure authority; Jake's phone confirmation remains his to give, never asked.

## RSI-22 — Split-log break-proof evidence + stale ACTIVE writer (9 Dec 2026 ~5:15pm, agent-L loop start)
- Incident: agent-K's rain-resume round closed with "Full 36-case break_r35.py and 14-case break_r34.py runs" in its pack, but at this loop's start the evidence was split and incomplete: break-r35-rain-resume.log stops at R35-30 (16:14), cases 31-36 exist only in the targeted log, R35-25 only in a rerun log, and break_r34 was still in flight (parallel runner pid 6976, 3/14 caught at 30 min). The writer registry still showed agent-K ACTIVE 188 min after its close-out (flock free, lock pid dead). Failure class: EVIDENCE COMPLETENESS BY NARRATIVE + STALE-ACTIVE REGISTRY — split/partial verification artefacts read as complete because no gate asserted union coverage, and the registry's ACTIVE bit outlived the writer it described (RSI-19 divergence variant: check_lock_state PASSed REGISTERED-ACTIVE on a dead writer's stale registration).
- Gate: cycle24-work/check_breakproof_completeness.py — expected case set parsed from the break script source; PASS iff every expected case has a CAUGHT verdict in the union of the given logs and none is uncaught; FAIL names missing/uncaught; malformed input exits 2. Self-test 6/6. Live proof (rsi22-completeness-gate-20261209-1715.log): R35 union of 4 logs PASS 36/36; sabotage — full log alone FAILs naming R35-24, R35-25, R35-31..36; R34 current logs FAIL naming 7 in-flight cases (honest incomplete state). Ship rule from this iteration: no pack may claim break-proof coverage without this gate's PASS line over the exact logs cited.
- Handover: agent-K ACTIVE→COMPLETED recorded in PROGRESS.md with evidence (close-out §5.19, flock free, lock pid dead; R34 background run in flight — agent-L writes no model/ until it finishes, since R34 source mutations rebuild from model/). agent-L claimed via writer-check --claim; check_lock_state --as agent-L PASS.
- Verification improvement (protocol C): completeness of a case suite is a set-union assertion over artefacts, never a prose claim; background verification runs must terminate inside the iteration that cites them or be cited as in-flight with the gate FAILing until they land. Residual: registry ACTIVE still has no liveness heartbeat — a future gate should age-out ACTIVE registrations with no flock/process corroboration (put to Gemini in this ship pack). Jake's phone confirmation remains his to give, never asked.

## RSI-23 — Killed-mid-restore: mutation restore lived only in a finally block (9 Dec 2026 ~6:35pm, agent-L)
- Incident: VM restart 18:06 SIGTERM'd agent-L's R34 source-mutation runner mid-R34-4; model/graph_v2.js was left mutated (atmoShouldRun stop-line removed). Agent-K-resumed found and restored it byte-exact (blob 7748f61f) and re-ran source mutations; agent-L stood down (two ACTIVE writers = collision, RSI-15/19) and handed over RSI-22 gate, M1 tree/manifest, M2 snapshot, ship pack draft. Failure class: KILLED-MID-RESTORE — restore-on-finally cannot survive SIGTERM/restart, and nothing distinguished legitimate in-flight mutation drift from killed-mid-restore drift.
- Gate: cycle24-work/check_source_integrity.py — blob-SHA manifest over model sources; PASS all match, IN-FLIGHT (exit 3) drift covered by breakproofs/.mutation-active.json with live pid, FAIL (exit 1) drift without live mutation manifest, malformed exits 2. Self-test 5/5. Live: PASS 10/10 on non-mutated set; sabotage (graph_v2 in-flight mutation, no manifest) FAILs naming graph_v2.js — fail-closed until runners write the manifest. Runner rule from this iteration: write .mutation-active.json {case,file,orig_sha,backup,pid} before mutating, delete after SHA-verified restore; loop start runs the integrity gate before any stage.
- Verification improvement (protocol C): any temporary-drift mechanism must persist its restore state outside the process that can die; integrity is asserted from artefacts, never from runner liveness assumptions. Residual: graph_v2 full expected SHA enters the manifest once K-resumed's restore lands (prefix 7748f61f known); Jake's phone confirmation remains his to give, never asked.

## RSI-24 — Band-interior sampling + summary-pack evidence + unguarded phone regex (9 Dec 2026 ~11:35pm, agent-N)
- Incident: Gemini's rain-resume audit returned FAIL with 3 blockers on build 590b4034: (1) summary-only pack (no diffs/logs/G11/G12) + post-incident parity unproven after the 17:58 R34-4 mutation restore; (2) anchor margins under-margined at band left-edges (901px sticky ~182px > 176px; 641px ~251px > 248px; 390px headroom 11px < own floor at 44px touch height); (3) RSI-21 proxies remained (pure rainColumn speed vs rendered displacement; observer/finally recovery paths unexecuted; older-schema prefs + reset untested; atmoTick finally re-kick uncapped). Failure classes: BAND-INTERIOR SAMPLING (gates evaluated at 1280/700px interiors, never at 901/641/390 left-edges, no cross-OS width factor), FORMULA-PROXY (speed asserted on rainColumn, not on executed paintStep0 displacement), SUMMARY-PACK EVIDENCE (narrative claims without diffs/logs — Cycle 20 class repeated), plus a latent defect found by the new sabotage: the R35 phone-margin regex matched the desktop rule first, so the phone band was never actually gated.
- Gates added (Gemini G17 adopted as mechanical gates): G17a temporal-motion — R35 capture gate asserts rendered head-glyph deltaY >=40px over 2000ms from executed paintStep0 frames (R35-33 dual-fail: deltaY 28px AND mean 14.6px/s); G17b band-edge layout — sticky recompute at 901/641/390px, +10% label widths, max(tab_min,44px), margin >= sticky+16px, phone regex anchored in the 640px media block (R35-36 old 176/248/104 FAILS all bands, R35-36b 140px FAILS); G17c anti-proxy/parity — harness executes observer-return, pageshow, 1-error recovery and 3-error storm-cap branches; older-schema + reset wow checks; .mutation-dirty sentinel written by source-mutation runners and enforced (exit 2) by stage_theme.py + check_push_manifest.py (simulated-dirty proof PASS); slim-pack addendum carries two-layer diffs + post SHAs + verbatim logs + G11/G12. atmoTick: atmoRaf=null before try, error counter reset on clean draw, finally re-kick only if atmoShouldRun and errors<3; pageshow wired.
- Evidence: build d49aae16..., 1,938,444B, marker v28-fp3-62cc181958b2; rebuild x2 CMP-IDENTICAL; PRE-FLIGHT OK 7/7 final tree (perf-only contention failure re-run clean); harness 70 PASS; R35 37/37 + R34 14/14 CAUGHT (parallel R35 runner after SIGTERM kill; R35-11/12 sequential re-runs confirm deterministic catches; RSI-22 completeness PASS); G11/G12 PASS vs HEAD 6a3be268. Records: cycle-24-log §5.21; pack Doc addendum export-verified.
- Verification improvement (protocol C): every layout gate evaluates worst-case band edges, never interiors; every motion gate asserts rendered displacement, never formula bounds; every pack claim ships with diff + verbatim log or it is labelled REPORTED; a sabotage that passes for the wrong band is itself a gate defect — sabotage assertions must name the band/property they kill. Residual: live re-check (G10 v3) remains the closure authority; desktop rain density at 1536px to confirm in live check; Jake's phone confirmation remains his to give, never asked.

## RSI-25 — Rain saga closure: five failure classes, five mechanical gates, live-proven (10 Dec 2026, agent-O)
- Incident arc: theme build ded48585 deployed 9 Dec 13:57Z passed every disk gate, then two real-browser live checks (14:02-14:12Z) found rain not resuming after Explore->Universe, the wow strip reappearing after reload, and a desktop anchor hidden behind sticky chrome. The fix round surfaced further classes before Gemini's audit FAIL added a fourth layer. The theme stayed UNCLOSED for ~10 hours until G10 v3 PASS (10 Dec 00:01-00:09Z).
- Failure classes -> gates (each sabotage-proven, each now permanent):
  1. SINGLE-POINT-OF-FAILURE RESUME + PROXY-GATE BLIND SPOT (RSI-21): resume depended on one synchronous kick; gates asserted draw-call proxies and a one-row sticky model. Gates: redundant resume (next-frame kick retry, observer-path kickAtmo, try/finally re-kick capped at errors<3, pageshow wired), harness sustained-motion check under kick-before-layout ordering with no observer delivery, wrap-aware sticky recompute from shipped label text, wow mirror key mathnet-wow-dismissed.
  2. EVIDENCE COMPLETENESS BY NARRATIVE + STALE-ACTIVE REGISTRY (RSI-22): split break-proof logs read as complete; registry ACTIVE outlived its writer. Gate: check_breakproof_completeness.py (union CAUGHT assertion over the exact logs cited; self-test 6/6); no pack claims coverage without its PASS line.
  3. KILLED-MID-RESTORE (RSI-23): mutation restore lived in a finally block; a VM restart left graph_v2.js mutated. Gates: check_source_integrity.py (blob-SHA manifest; fail-closed without a live .mutation-active.json) and the .mutation-dirty sentinel enforced exit 2 by stage_theme.py + check_push_manifest.py (simulated-dirty proof PASS).
  4. BAND-INTERIOR SAMPLING + FORMULA-PROXY + SUMMARY-PACK EVIDENCE (RSI-24; Gemini G17a/b/c): layout gates sampled band interiors, speed was asserted on rainColumn rather than rendered displacement, and the pack carried narrative without diffs. Gates: G17a rendered head-glyph deltaY >=40px/2000ms from executed paintStep0 frames (R35-33 dual-fail); G17b band-edge recompute at 901/641/390px with +10% label widths, max(tab_min,44px) floor, margin >= sticky+16px, phone regex anchored in the 640px media block (R35-36 old margins FAIL all bands); G17c executed observer/pageshow/error-storm branches, older-schema + reset wow checks, two-layer diff slim-pack with verbatim logs + G11/G12.
  5. REGISTRY DUPLICATE-ROW (RSI-24 repair rule): a completion appended as a second WRITER row tripped check_lock_state FAIL-CLOSED. Rule: status transitions edit the writer's existing row in place, never append a duplicate id.
- Live proof: G10 v3 measured the acceptance properties directly on the public link — rain resume after tab switch (795/625/540 changed px, +95/+120/+107px shifts), perceptible 23-38px/s fall, dismissal persistence across reload, 49px anchor gap, dark+light captures with 0 white px on the Banzai cut-out. Every property the live check exercised had been sabotage-proven on disk first; the live check confirmed, it did not discover.
- Verification improvement (protocol C): the closure authority is a measured live check over acceptance properties (sustained rendered motion, geometry gaps, persistence across reload), never disk proxies; disk gates exist to make the live check boring. Residual: build-marker meta and raw console remain unreadable through the share wrapper — byte-identity (cmp + SHA-256 + artifact version) is the standing substitute; Jake's phone confirmation remains his to give, never asked.

## U1 close-out entries (11 Dec 2026, agent-P)
- RSI-33 CASCADE-PROXY GUARDS: R24/R35/R37 read first-match CSS rules; a strengthened later rule masks the guard. Gates: cascade-effective last-match extraction (R24 .btn winners, _floor37, R37 value extractions), duplicate-selector gate (647 blocks, 64 pairs). R24-2a/2b CAUGHT, R24-2c HELD.
- RSI-34 RESTART LOG DESTRUCTION: runtime restarts truncated break logs, destroying verdicts. Gates: append-only breaklog segments (triple + loadavg + gap headers), resume-by-verdict, summary-count cross-check, signature INCOMPLETE verdict. Kill-test: kill mid-run → resume carries verdicts, prefix byte-intact; corrupted verdict re-runs exactly one case.
- RSI-35 NEGATIVE-CONTROL CRITERION: HELD = target-guard silence; non-target FAILs recorded as evidence (signature gate CONTROL_TARGET_GUARD).
- RSI-36 TRIPLE INVALIDATION: guard/HTML changes silently doom in-flight segments. Gates: segment-doom check in queue runner, breaklog check_triple_or_abort (exit 3).
- RSI-37/39 PERF ATTRIBUTION: step-start stamps laundered in-window load; freshness re-measured perf. Gates: in-window LOADMAX, byte-only freshness, interleaved A/B (≥5 samples) for changed builds, quiet-authority definition (LOADMAX < cores throughout). Real defect found under the flake: island mount cost + document-wide selector scans — progressive chunked mounting + cached node lists; A/B tab 153→107.
- RSI-38 CITATION-AHEAD-OF-EVIDENCE + STALE-COUNT + RERUN-UNTIL-GREEN: pack claimed PASS citing a FAILED log; counts rotted. Gates: citation gate (28 logs), freshness gate (recomputed counts; block clears only on quiet-authority PASS), claim-context gate (history exempt, pasted lines bound).
- RSI-40 SILENT IN-FLIGHT RUN + VACUOUS PERF PASS: buffered suite stdout makes silence ambiguous; attribution gate PASSed empty logs. Gates: preflight watchdog (900s silence FAIL, UNVERIFIABLE verdict), attribution fail-closed (9/9), launch-time quiet refusal in run_all_checks.py (live exit-2 proof at load1 78.59).
- RSI-41 RESUME-CARRY LOAD BLINDNESS: carried perf verdict from overloaded segment bypassed load binding. Gate: carried-load (perf-target carried verdicts need quiet source or re-proof; R35-12 re-proven at loadavg1 3.50).

## U1 fast-fix entries (11 Dec 2026, agent-R)
- RSI-42 MID-RUN SATURATION WATCHDOG: launch-time quiet refusal (RSI-40) cannot see saturation arriving mid-run (rerun12 shape: launched at load1 0.82, saturated to 67–78 mid-suite, silent 3,226s). Gate: `check_midrun_saturation.py` (self-test 9/9; flags load1 > 3×cores sustained ≥180s) adopted into `run_all_checks.py` (`_run_step_watched`: samples loadavg1 every 15s per step, killpg + DISPOSED + exit 3 on sustained saturation; MIDRUN-WATCHDOG line per step) — mid-run saturation disposes the run as contaminated, never a verdict. Freshness-gate wording patch (self-test 6/6) clarifies the RERUN-UNTIL-GREEN BLOCK clears only on a quiet-authority PASS.
- RSI-44 ENTRY-POINT ADOPTION: a gate counts as adopted only when EVERY entry point arms it or is mechanically refused. The RSI-42 watchdog was adopted into `run_all_checks.py` but not `stage_theme.py`, leaving a 46+ min stage run unguarded (09:57 loop finding). Fix: `stage_theme.py` self-arms the watcher on its own pid at start (log = `$MATHNET_STAGE_LOG` or `stage-live.log`; fail-closed exit 2 if arm fails; proven live in stage run 3, "MIDRUN-WATCHDOG armed pid=15211"); external watcher armed live on the in-flight stage run meanwhile (span >12 lasted 150s < 180s sustain, no disposal — correct). Registry identity gap (dispatch gate flagged missing agent UUID on the PROGRESS row) fixed: rows carry `agent=<uuid>`. Dispatch gate `check_loop_dispatch.py` (self-test 10/10) live PASS: single/no ACTIVE writer, watchdog armed if stage running, no unnamed chat MATHNET writer.
- CHUNK-1 TIMING PROXY (Fix U1-2a): `tabSwitchMaxMs` measured click + 2 animation frames = first chunk + 2 of up to 6 chunk rounds, a partial-mount proxy wearing a full-mount name. Gate: harness `timeTabSwitch()` now measures `tabSwitchFirstChunkMs` (synchronous click dispatch; `tabSwitchMaxMs` := first-chunk, 120ms spec kept) and `tabSwitchFullMountMs` (pump until `MOUNTED[view]==="ok"`, MOUNT_EXPECT count asserted; spec ≤350ms); R40 spec dict carries both; harness check `tab-full-mount` standing. Rule: a timing metric's name must state its boundary; streaming boundaries are measured at both ends (Gemini G20b).
- UNFLUSHED MID-STREAM INTERACTION (Fix U1-2b): island wiring attaches only at finishMount, so a filter/search interaction during progressive streaming was silently dropped (re-entrancy core held, interaction path did not). Gate: capture-phase change/input/click flush listeners on the mounting section call `completeMount(name)` synchronously; `finishMount` removes them before wiring. Harness proof `midstream-reentry-flush` (mid-stream filter change with zero frames pumped → synchronous MOUNTED ok, exact counts, no double-append); sabotage R40-6 (flush listener removed) + R40-7 (chunk stream delayed 400ms/round) CAUGHT.
- TICKER RESTORE AFFORDANCE (Fix U1-2c, passed as shipped): harness check `ticker-restore-affordance` standing — Hide leaves native "Show telemetry" button, aria-expanded=false, ≥44px coarse-pointer, collapse persists across reload, restore returns Hide/expanded true.
- PACK-COMPLETENESS (12:57 loop gate): cited evidence must be verbatim-embedded, SHA-bound, or diff-embedded (`check_pack_completeness.py`, self-test 13/13). The U1 summary pack failed 19 (Gemini §1.1 class CITATION-WITHOUT-ARTEFACT); the slim-pack addendum scored 9 excerpt-only, cleared by SHA-binding every cited file (addendum §6, 77 cited files) — PASS cited verbatim in the addendum and re-verified after insertion.
- Gemini self-audit gates adopted: G20a measured-retirement budget rule (a budget retirement line counts only at its measured size; the spec's −14,000B strays line measured ≈1.2KB — pack §5 records measured reality); G20b load-attributed perf + streaming boundary rule (every perf reading window-proven with in-window LOADMAX; streamed mounts timed at first-chunk AND full-mount boundaries); G20c cascade-effective guard + HELD negative controls (guards extract cascade-effective values; HELD = target-guard silence with non-target FAILs as evidence — RSI-33/35 already mechanical, now named as standing doctrine for U2+).

## RSI-45 — UN-DRIVEN GO DUE AT LOOP BOUNDARY (11 Dec 2026, agent-S)
- Incident: the 12:57 loop appended the U1 fast GO DUE (~13:51, export50) and ended; Gemini's fast re-check sat undriven and the ship chain stalled with no mechanical signal. Every artefact gate (completeness, freshness, dispatch) PASSes on an undriven GO DUE — they verify artefacts, not turn liveness. Class: UN-DRIVEN GO DUE AT LOOP BOUNDARY (sibling of RSI-22 stale-active registry, RSI-40 silent in-flight run).
- Gate: cycle24-work/check_go_due_driven.py — last GO DUE in the latest shared-Doc export requires a verdict marker after it OR a gemini-drive-*.log drive record newer than the export. Self-test 3/3 (undriven stub FAILs; drive-record PASSes; verdict PASSes). Live proof: FAIL on export50 pre-drive (exit 1), PASS after gemini-drive-20261211-1357.log. Loop close-out rule: run against the newest export before releasing the writer seat.
- Residual: Gemini turn duration / stub-verdict latency still unmeasured on the MATHNET side (Atlas FC-VERDICT-STUB class); verdict completeness is read from the Doc export, not yet a stub gate.

## RSI-46 — PATH-CONSTRUCTION-BLIND MANIFEST SCANNER + VM-ONLY CI INPUT (11 Dec 2026, agent-S; Gemini Fix U1-3)
- Incident: Gemini's fast re-check found R36 invokes cycle24-work/token_inventory.py + token_contrast_guard.py via pathlib "/" joins; G11's extract_ci_referenced_paths() matched only joined string literals, so the 114-path manifest PASSed while missing both CI-required scripts (remote HEAD 8cff9084 predates them) — pushing as-is repeats CI #34/#85 FileNotFoundError. Class: PATH-CONSTRUCTION-BLIND SCANNER (a gate that parses one syntax for a reference class and silently misses another construction of the same reference).
- Second trap found by Muse applying the fix: token_inventory.py --strict FAIL-CLOSED (exit 2) on missing base template, and the template lived only under ~/workspace/your_files/ on this VM — CI would fail R36 even with the scripts pushed. Class: VM-ONLY CI INPUT (a gate input that exists only in the author's environment; local PASS, CI FAIL by construction).
- Gates/fixes: (1) G11 extractor now detects pathlib joins, 2-segment and chained multi-segment; self-test 5/5 (case 5 proves both forms + omission flagged). Patched G11 on old manifest FAILed naming exactly the 2 scripts; omission sabotages for each script FAIL naming it. (2) Base template copied byte-identical into repo (cycle24-work/base-template/, SHA-256 27bc06eb...); token_inventory.py resolves repo-local first, legacy VM path as fallback; strict counts identical (12/12, TOKEN 180, unallowlisted 0), contrast guard exit 0, self-test 28/28, fallback path proven by move-aside test. (3) Manifest 114 -> 118 paths, G11 PASS; HTML SHA unchanged 20cdaa82 (zero rebuild per Gemini clearance rule).
- Process lesson: guard-version triples (test_prototype+runner+html) do not cover subprocess guard scripts — R36 verdicts carried under an "identical triple" while token_inventory.py changed. Fresh R36-1 mutation re-run required after any subprocess-script change; triple should grow to include invoked scripts (U2 gate work, with Gemini G20b cold-first timing amendment + G20e flock lease).

## RSI-47 — CI-ENVIRONMENT PATH ASSUMPTION: VM-ONLY CI INPUT RECURS IN A SECOND FILE (11 Dec 2026, agent-T)
- Incident: CI run #98 on 8081e3db FAILED at "Committed HTML freshness" — build_prototype.py TEMPLATE resolves to the operator-VM your_files export path, absent on a clean runner. RSI-46 had already named VM-ONLY CI INPUT and fixed token_inventory.py's template resolution (repo-local copy + fallback), but the fix patched one instance; the generator's own TEMPLATE carried the same assumption and the class repeated within hours. Class: CI-ENVIRONMENT PATH ASSUMPTION (local-green proves nothing about the runner; a class fix without a mechanical sweep of every instance is not closed).
- Fix: workflow materialises the legacy template path from the repo-local copy before the freshness rebuild (materialize_ci_template.py, SHA-pinned, fail-loud on divergence, never overwrites). Repo-local TEMPLATE resolution in build_prototype.py deferred to U2: the RSI-14 marker hashes the generator source, so editing it moves the marker and voids the Gemini-cleared bytes 20cdaa82... — byte-identity verified after restoring build_prototype.py byte-exact (skip-suite rebuild x2 cmp-identical).
- Gate: check_cleanroom_rebuild.py — repo-only runner simulation (work/mathnet/mathnet layout, workflow-identical materialisation), PASS only on RESULT: FRESH with rebuild SHA == committed SHA. Self-test non-vacuous: clean=PASS, sabotage (TEMPLATE -> nonexistent path)=FAIL. Bring-up itself swept two further VM-only reads (lean-test/Test.lean, VerifyClassics.lean) — the gate now covers every input the freshness rebuild touches, mechanically. Standing rule: every future CI-input fix must pass the clean-room gate; a new VM-only path anywhere in the build chain fails it by construction.
- Residual: the clean-room gate simulates the freshness step only; the Model/Pipeline/Generated suites' environment assumptions are covered by CI itself (they passed on #98). U2 must land repo-local TEMPLATE resolution in build_prototype.py and retire the materialisation bridge.

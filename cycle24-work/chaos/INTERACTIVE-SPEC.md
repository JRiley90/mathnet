# Interactive spec — Chaos explorer (in-app, later staging increment)

Static figure: `nine-attractors.png` (build: `build_nine_attractors.py`).
This spec defines the interactive version for the MATHNET app. Nothing here
is staged yet; it is a build-ready design for a future increment.

## Purpose

Let the reader *feel* sensitive dependence: two beads start 10⁻⁸ apart on a
strange attractor and visibly separate, with the measured divergence rate
computed live — the same numbers as the static figure, reproducible in the
browser.

## Behaviour

- **System picker:** the nine systems from the static figure (Lorenz, Chen,
  Lü, Rössler, Chua, Dadras, Thomas, Halvorsen, Langford/"Aizawa"), each with
  its verified equations/parameters shown verbatim (source table in
  `tucker-candidate.md` companion notes / build script constants).
- **Canvas:** single 2D canvas, software 3D projection (no WebGL dependency,
  no external libraries — matches MATHNET's vendored-only rule). Drag to
  rotate (pointer events), wheel/pinch to zoom. Trajectory drawn as a
  fading polyline trail (ring buffer, ~12,000 points).
- **Two beads:** bead A (cyan) and bead B (amber), initial separation
  δ₀ selectable (10⁻⁸ default; 10⁻⁶, 10⁻⁴, 10⁻² options). Beads drawn as
  discs with short trails; when separation exceeds a threshold, a
  "separated" marker logs the time.
- **Live λ readout:** Benettin two-trajectory estimator running alongside
  (renormalise every τ = 1 time unit back to δ₀ along the separation
  direction); display λ₁ estimate with elapsed integration time and a
  convergence note ("estimate sharpens as 1/√T"). For Lorenz also show the
  reference spectrum from the static build (λ ≈ 0.906, D_KY ≈ 2.06) labelled
  as the offline T=3000 computation — never present the short live estimate
  as exact.
- **Separation chart:** small semilogy strip |δ(t)| with the fitted
  δ₀e^{λt} line, mirroring the static footer inset.
- **Controls:** pause/resume, reset beads, speed (0.25×–4×), trail length.
  Keyboard: space pause, R reset, arrows rotate. All controls reachable by
  keyboard; canvas has an aria-label + text summary of current state
  (system, λ estimate, separation) updated at most once per second.
- **Reduced motion:** `prefers-reduced-motion` → start paused with a
  "step" button; no auto-rotation ever.

## Numerics (must match the static build)

- RK4, fixed step per system (same dt table as `build_nine_attractors.py`:
  Lorenz 0.005, Chen/Lü/Dadras 0.002, Rössler/Aizawa 0.01, Chua/Halvorsen
  0.005, Thomas 0.02). Fixed step = deterministic replay; state this.
- Transient discarded on system switch (same transient times as build).
- Twin bead integrated with the identical step sequence (same dt, same
  floating-point path) so separation growth is dynamics, not numerics.
- Honesty note in UI: "After ~30 Lorenz time units a computed trajectory
  shadows *some* true trajectory, not the exact one from these initial
  conditions (rounding amplifies like any error). The attractor and λ are
  properties of the set, and are robust." (Standard shadowing caveat.)

## Performance budget (60 fps)

- Per frame: advance ≤ 400 RK4 steps total (both beads + estimator share
  the reference trajectory's steps; estimator adds one renormalisation per
  τ). 400 steps × ~50 flops ≈ trivial; the cost is drawing.
- Trail rendering: pre-rendered offscreen canvas for the static trail;
  per frame redraw only beads + newest segment (dirty-rect or layered
  canvases). Rotation re-projects the ring buffer (12k points × 3×3 matrix
  ≈ 100k flops — fine).
- No allocations in the frame loop (typed arrays, reused buffers).
- DevicePixelRatio-aware sizing, capped at 2. Pause when tab hidden
  (`visibilitychange`) and when the widget scrolls off-screen
  (IntersectionObserver).
- Fallback: if frame time exceeds 24 ms sustained, halve trail points
  automatically and note it in the footer of the widget.

## Verification plan (staging increment must include)

1. Node harness: integrate Lorenz 10⁵ steps in JS vs the Python build's
   trajectory at matched steps — agree to < 10⁻⁶ over the first 10 time
   units (before chaos amplifies rounding differences).
2. Live λ after T=500 within ±0.02 of the offline 0.906; sum-check not
   available live (single exponent only) — label accordingly.
3. Twin-separation crossing times (1e-8 → 1) within ±2 time units of the
   offline t ≈ 20.4 for the same starting point.
4. Keyboard-only walkthrough + reduced-motion check + 390 px layout check
   (existing MATHNET live-check discipline).
5. Guard: equations/parameters in the widget generated from the same
   constants table as the static build (single source; a test asserts the
   nine parameter strings match `results.json` / build script).

## Placement

Proposed: a "Chaos" card under the Lorenz-adjacent content — exact home to
be decided at staging (candidate: new theorem record if Tucker's theorem is
admitted under a future policy branch; otherwise a Learn/Explore feature
linked from the nine-attractors figure). The static figure ships first;
this widget follows in its own increment through the normal
build → Gemini audit → checks → live loop.

# MATHNET 100× Review — Gemini (8 Dec 2026, ~2:57pm GMT)
Source: fresh Gemini conversation "MATHNET Engineering Review" (https://gemini.google.com/app/152f14b7952d599a), Neon High. Delivered in chat (old conversation erroring under high demand); recorded here verbatim in substance and appended to the shared Doc by Muse with adoption decisions.

## Gemini's review (ranked)

Guardrail: evidence bar untouched; Jake's works quarantined in Research Lab, NOT HUMAN-REFEREED, zero bleed into Established glow.

### 1. Performance first
- [NOW] Single deterministic boot pipeline `MATHNET_BOOT()` on DOMContentLoaded: parse+freeze data → hydrate theme/filter state → build adjacency/search indexes → mount renderer → bind listeners. Assert DOM nodes + theme tokens at boot; visible banner on assertion failure. (Kills the v28 script-order fragility class.)
- [NOW] Precompute adjacency, ancestor/descendant cones, search indexes at boot: O(1) hover/selection, <4ms interaction at 150+ nodes.
- [NOW] Dirty-flagged rAF render loop + viewport culling: input handlers set needsRender only; skip off-viewport edges/labels.
- [NOW] Hard page-weight budget for visuals: 1.5MB ceiling for newly wired visuals, ≤960px WebP/AVIF or inline SVG, lazy decode on drawer open, heavy blobs outside critical-path parse.
- [LATER] Zoom-threshold LOD labels at 100+ nodes (below 0.55: clusters + landmarks only).

### 2. Every view & control in depth
- [NOW] Full theme-token audit + WCAG AA contrast across all themes/components.
- [NOW] Deep Lineage Explorer: "Trace Foundations" (ancestor cone with depth badges) + "Trace Downstream Impact" (dependents) toggles in inspector.
- [NOW] Multi-facet search (Domain, Era/Batch, Evidence Layer, Verification Status) + fuzzy search + URL hash state sync (Back/Forward works).
- [NOW] Beginner's Guide examples become deep-links that pan to the node and open its evidence drawer.
- [NOW] Automated single-file smoke/regression check before every release (zero pageerrors, themes switch, every node opens non-empty inspector, visuals resolve, Lab nodes never carry Established glow class).

### 3. Phone experience
- [NOW] Three-state bottom-sheet inspector under 768px (Peek ~18% / Half ~52% / Full ~90%), map interactive in Peek/Half.
- [NOW] Touch-first pan/zoom: 48×48px hit targets, inertial momentum, pinch centred on finger midpoint, thumb-reachable Reset/Centre button. (Gemini also said touch-action:none — see Muse deviation below.)
- [NOW] Mobile-safe typography: no horizontal overflow; hashes/paths wrap anywhere in copy pills.

### 4. Evidence presentation & trust
- [NOW] Interactive six-layer evidence ledger per theorem in inspector (statement scope, literature, Lean artifact+signature, independent check status, explicit non-claims/boundaries, integrity metadata) + one-tap copy for Lean signatures/citations.
- [NOW] Research Lab hard separation: no Established glow (matte/dashed), persistent NOT HUMAN-REFEREED banner/badge + links to verification artifacts and falsifier criteria, dedicated Research Lab layer toggle (opt-in overlay).
- [LATER] Exportable evidence receipt (Markdown/JSON) per node.

### 5. Scaling to 100+
- [NOW] Deterministic precomputed coordinates (era × domain layered DAG), stored in dataset — no runtime force simulation.
- [NOW] Strict JSON schema + build-time linter for Batches B–E (dependsOn exist, no cycles, six layers populated, no Lab item "established").
- [LATER] Cross-domain bridge highlighting for Weil wave (isBridgeLandmark, curved arcs + mechanism tooltips).

### 6. Gemini's execution sequence
1. v28 fix + boot guardrails + smoke check across 42. 2. Performance baseline + mobile bottom sheet before heavy content. 3. Wire visuals within 1.5MB budget, lazy. 4. Increment 5 Research Lab behind layer toggle. 5. Weil wave + Batches B–E in 15–20 theorem waves, LOD past 80 nodes.

## Muse's adoption decisions (8 Dec 2026)
ADOPTED (buildable-now, sequenced as Gemini's Steps 1–5, which match the standing queue):
- MATHNET_BOOT() deterministic boot + boot assertions + failure banner — folded into the in-flight v28 fix pass NOW.
- Precomputed adjacency/cones/search indexes; dirty-flagged rAF + viewport culling — Performance Increment immediately after theme lands (before heavy content, per Step 2).
- Visuals budget: adopted as a CRITICAL-PATH budget — initial parse excludes visuals entirely (lazy injection on open); wired thumbnails ≤1.5MB total in the critical path; full-size assets load on demand. (Our 88 WebP assets total 5.03MB; 640px thumbnails + 1280px on open keeps cold load fast. The 1.5MB figure governs what the first paint carries, not the lazy tail.)
- Theme-token audit: already guarded (R24 merged-token contrast, R34 pins) — extend smoke check to assert token presence per theme.
- Lineage Explorer: adopt ancestor-cone tracing (new) + downstream impact (knockout simulator already computes dependents; surface as inspector toggle).
- Multi-facet search + hash state sync: adopt (hash deep-links partly exist; add facet filters + Back/Forward state).
- Beginner's Guide deep-links: adopt.
- Smoke/regression check: in flight in the fix pass (load-time guard + functional sweep + perf budgets).
- Bottom-sheet inspector <768px: adopt in Performance/Phone increment.
- 48px hit targets + momentum/pinch + Reset/Centre button: adopt. DEVIATION on touch-action:none: page scroll wins by default on the graph surface, pan/zoom behind an explicit control (verified-app-release rule + Jake's Atlas scroll-trap lesson). Gemini's touch-action:none would trap page scroll on the graph — rejected with reason.
- Six-layer evidence ledger: Proof Journey already presents layers; adopt the explicit non-claims/boundaries block + copy buttons for Lean signatures (citation copy exists).
- Research Lab separation: already our design (quarantine, not-human-refereed labels); adopt dedicated layer toggle + matte/dashed node treatment in Increment 5.
- Deterministic coordinates: already our layout-cache approach (no runtime force sim); adopt era/domain swimlane thinking for the 100+ layout work (MN-BL-19).
- Schema linter for batches: adopt (extend test_model T-checks: dependsOn existence, cycle check, six-layer completeness, Lab≠established).
ADOPTED LATER: LOD labels past 80 nodes; evidence receipt export; Weil bridge highlighting (in landmark wave).
SEQUENCE (confirmed): Step 1 theme fix+boot+smoke → Step 2 performance+phone sheet → Step 3 visuals wiring (lazy, budgeted) with Breakthroughs 25 + AI/SI Facts 81 → Step 4 Increment 5 works into Lab → Step 5 Weil + Batches B–E waves. (Inc 5 and visuals order interchangeable; performance first per Jake's "everything has slowed down".)

#!/usr/bin/env python3
"""Cycle 24 Theme Increment FIX PASS 2 evidence pack.

Base: fixed v28 (SHA c637b6d3..., head 95eb58fd) whose
redeploy live check PARTIAL-FAILED (cycle-24-log.md 5.7).
Fix pass 2 addresses the four defects: (1) zoomed-state
phone scroll trap, (2) hash router hijacking in-page
anchors, (3) sticky nav+status height at 390px,
(4) light-mode rain alpha. Plus Jake's RSI protocol
addendum: rsi-ledger.md + Gemini self-audit ask.

Pack rule: full text for new/heavy files, diff+SHA for
small changes, verbatim suite outputs, full break scripts,
--- END OF PACK --- tail. Prefixes are the pre-fix-pass-2
sources (head 95eb58fd state).
"""
import difflib
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
W = ROOT / "cycle24-work"
OUT = W / "cycle-24-theme-fixpass2-evidence-pack.md"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def diff(rel, prefix_rel):
    old = (W / "prefix-theme-fixpass2" / prefix_rel).read_text(
        encoding="utf-8").splitlines(keepends=True)
    new = (ROOT / rel).read_text(encoding="utf-8").splitlines(
        keepends=True)
    return "".join(difflib.unified_diff(
        old, new, fromfile=f"a/{rel}", tofile=f"b/{rel}"))


parts = []
parts.append(
    "# MATHNET Cycle 24 — Theme Increment FIX PASS 2 "
    "evidence pack\n\n"
    "Base: fixed v28 (1,928,604 bytes, SHA-256 "
    "c637b6d3b6d894840f16367ca9ee083fe7bcc97723f3ce712386d"
    "2f12cfc60cc, head 95eb58fd, CI #82 green) whose "
    "redeploy live check PARTIAL-FAILED (cycle-24-log.md "
    "section 5.7, 8 Dec 2026 ~6:02pm): (1) zoomed-state "
    "phone scroll trap (.graph-zoomed touch-action:none), "
    "(2) hash router hijacking AI source anchors, "
    "(3) sticky nav+status too tall at 390px, "
    "(4) light-mode rain alpha 0.035 barely perceptible. "
    "Live app rolled back to v27. This pack is disk-only: "
    "no upload, no deploy; Gemini audit Go first.\n\n"
    "## Model records\n\n"
    "Model unchanged (paint/interaction-only fix pass). "
    f"model/mathnet-model-v1.json SHA-256 "
    f"{sha(ROOT/'model/mathnet-model-v1.json')} — "
    "byte-identical to base-model-cycle24inc4.json "
    f"(SHA-256 {sha(W/'base-model-cycle24inc4.json')}). "
    "Revision chain untouched (534 entries, cumulative "
    "5e6f1597714a). Layout cache byte-identical "
    f"(SHA-256 {sha(ROOT/'model/layout-cache.json')}); "
    "verify_geometry hard=0 on both layouts (stage output "
    "in PRE-FLIGHT below).\n\n"
    "## v28 artefact (fix pass 2)\n\n"
    f"model/generated-prototype-v28.html: "
    f"{(ROOT/'model/generated-prototype-v28.html').stat().st_size} "
    f"bytes, SHA-256 {sha(ROOT/'model/generated-prototype-v28.html')}.\n")

parts.append(
    "\n## The four fixes (what changed and why)\n\n"
    "1. SCROLL TRAP -> page-scroll-first at every zoom "
    "level. `.graph-stage{touch-action:pan-y}` always; "
    "the `.graph-zoomed{touch-action:none}` rule is "
    "deleted in both sources (cycle20.css + the C18-CSS "
    "media block). One-finger vertical touch scrolls the "
    "page even zoomed/focused; `scrollIntent(dx,dy)` "
    "(pure, |dy|>6 and vertical-dominant) aborts graph "
    "pan/node-drag to the page scroll in the pointer "
    "handlers when Move mode is off (belt-and-braces for "
    "environments where the pan-y takeover does not "
    "fire). Full pan + node drag sit behind the explicit "
    "Move-graph toggle (#graph-move, aria-pressed; "
    ".graph-moving owns touch-action:none). Pinch zoom "
    "unaffected (pan-y does not claim pinch). "
    "`showView('universe')` now explicitly calls "
    "MathnetGraph.scheduleDraw() + kickAtmo().\n"
    "2. ROUTER -> anchor-aware. applyHash: a hash naming "
    "an existing element id activates its owning view, "
    "scrolls to the element (scroll-margin clears sticky "
    "chrome), flashes it, preserves the hash, and never "
    "reroutes. Router hashes (#proof=/#view=/#lab=/#ai=) "
    "and unknown hashes keep their routes (unknown -> "
    "Universe fallback preserved).\n"
    "3. STICKY HEIGHT -> at <=640px the status bar "
    "collapses to one horizontally scrollable line "
    "(was five wrapped lines inside the sticky nav). "
    "[id] scroll-margin-top: 140px desktop / 104px "
    "phone; R35 recomputes sticky chrome height from "
    "the shipped CSS (tab min-height 2.5rem + "
    "tabs-inner padding 8px + status padding/font) and "
    "requires the margins to clear it (~89px phone, "
    "~113px desktop estimates vs 104/140 margins).\n"
    "4. LIGHT RAIN -> rainGlyph alpha 0.035 -> 0.06, "
    "rainHead 0.07 -> 0.10 (CANVAS_THEME.light). R24 "
    "contrast suite passes (labels are halo-protected; "
    "R35 pins the alpha in a visible band 0.055-0.09).\n\n"
    "Also: graph init() is now idempotent (initDone "
    "guard) and the R35 stub's event path contains the "
    "document once — fix pass 2 found the stub "
    "double-firing DOMContentLoaded, double-wiring "
    "listeners (RSI-10 in rsi-ledger.md).\n")

for rel, pref in [
        ("model/cycle20.css", "model_cycle20.css"),
        ("model/graph_v2.js", "model_graph_v2.js"),
        ("model/build_prototype.py", "model_build_prototype.py"),
        ("model/test_prototype.py", "model_test_prototype.py"),
        ("model/test_load_time.js", "model_test_load_time.js")]:
    parts.append(
        f"\n## Changed: {rel}\n\nSHA-256 after: {sha(ROOT/rel)}"
        f"\n\n```diff\n{diff(rel, pref)}\n```\n")

parts.append(
    "\n## Changed: cycle24-work/stage_theme.py (full text; "
    "marker additions only)\n\n```python\n"
    + (W / "stage_theme.py").read_text(encoding="utf-8")
    + "\n```\n")

parts.append(
    "\n## New file (full text): cycle24-work/rsi-ledger.md\n\n"
    "```markdown\n"
    + (W / "rsi-ledger.md").read_text(encoding="utf-8")
    + "\n```\n")

parts.append(
    "\n## Break-proof script (full text): "
    "cycle24-work/breakproofs/break_r35.py\n\n```python\n"
    + (W / "breakproofs/break_r35.py").read_text(
        encoding="utf-8") + "\n```\n")

parts.append(
    "\n## Break-proof output (verbatim)\n\n```\n"
    + (W / "breakproofs/break-r35-fixpass2.log").read_text(
        encoding="utf-8") + "\n```\n")

parts.append(
    "\n## R34 regression break-proof output (verbatim)\n\n```\n"
    + (W / "breakproofs/break-r34-fixpass2.log").read_text(
        encoding="utf-8") + "\n```\n")

parts.append(
    "\n## PRE-FLIGHT output (verbatim)\n\n```\n"
    + (W / "preflight-theme-fixpass2.txt").read_text(
        encoding="utf-8") + "\n```\n")

parts.append(
    "\n## Cycle log section 5.8 (verbatim)\n\n```\n"
    + (ROOT / "cycle-24-log.md").read_text(
        encoding="utf-8").split("### 5.8", 1)[1].join(
            ["### 5.8", ""]) + "\n```\n")

parts.append(
    "\n## Deviations / judgement calls (each deliberate)\n\n"
    "1. Move-graph toggle vs Gemini 100x touch-action:none: "
    "page scroll wins by default; pan/zoom capture sits "
    "behind the explicit toggle (verified-app-release "
    "rule + Jake's Atlas scroll-trap lesson). Mouse pan "
    "is unchanged (desktop unaffected).\n"
    "2. Status bar stays inside the sticky nav at all "
    "widths but collapses to one scrollable line "
    "<=640px (the task's one-line-collapse option) "
    "instead of moving the element out of the nav — "
    "keeps the telemetry visible while scrolling, at "
    "~28px instead of ~90px.\n"
    "3. Light rainHead raised 0.07 -> 0.10 alongside "
    "rainGlyph 0.035 -> 0.06 (head/trail ratio kept "
    "close to the dark theme's).\n"
    "4. Anchor branch also handles hashes naming view "
    "sections and Learn parts (same defect class), not "
    "only #ai-src- lines.\n"
    "5. R35 stub event-path fix + graph init idempotence "
    "(RSI-10): the harness was double-firing "
    "DOMContentLoaded; real browsers fire it once. Both "
    "the stub and the shipped init are now single-fire "
    "safe.\n")

parts.append("\n--- END OF PACK ---\n")
OUT.write_text("".join(parts), encoding="utf-8")
print(f"pack: {OUT} {OUT.stat().st_size} bytes "
      f"SHA-256 {sha(OUT)}")

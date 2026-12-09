#!/usr/bin/env python3
"""Cycle 24 Theme live-check fix break-proofs (R35).

HTML mutations run the real suite against a mutated COPY of
generated-prototype-v28.html. A break-proof passes iff the
suite exits non-zero AND reports the R35 FAIL line.

Mutations (each reintroduces a defect class R35 exists to
catch — Jake's 2:51pm sweep + Gemini 100x Step 1 boot):
  R35-1  delete the LAYER_META block (boot data assertion
         must fail loudly instead of a silent dead page).
  R35-2  remove the boot 'render' step registration.
  R35-3  reorder boot steps (route before render).
  R35-4  remove tab click wiring.
  R35-5  neuter the theme toggle's data-theme flip.
  R35-6  renderCards calls a missing pips function
         (boot render step must catch + banner).
  R35-7  wow knockout targets a non-existent node.
  R35-9  remove the global :focus-visible outline.
  R35-10 graph stage touch-action pan-y -> none
         (phone scroll trap).
  R35-11 pad the page past the weight budget.
  R35-12 busy-wait 20ms inside draw() (frame budget).
  R35-13 Ask always answers the nonsense query (refusal
         fallback instead of record answers).
  R35-14 break the #proof= deep-link route.
  R35-15 explore field filter ignores the field.
  R35-16 detail chips all open Cantor (wrong record).
  R35-17 remove the boot theme-token assertion.
  R35-18 remove the boot failure banner.
Fix pass 2 (live check 8 Dec 6:02pm — four defects):
  R35-19 reintroduce zoomed touch-action:none trap.
  R35-20 neuter the scrollIntent guard (vertical touch
         pans the graph again).
  R35-21 disable the anchor-aware router branch.
  R35-22 status bar wraps again at phone width (drop the
         one-line collapse).
  R35-23 light rain alpha back to 0.035.
  R35-24 remove showView's atmosphere kick.
  R35-25 dark --bg token swapped to the light value
         (dark-mode capture must catch it).
Fix pass 3 (live check 8 Dec 10:45pm — rain perceptibility;
RSI-12 capture-gate redesign):
  R35-23 light rain glyph alpha back to 0.035 (capture
         gate + CR secondary bound must catch it).
  R35-26 light rain back to fix-pass-2 values 0.06/0.10
         (passed CR maths, failed the live capture — the
         capture gate must catch it).
  R35-27 drop dark rain to near-zero 0.01/0.02 from the
         Fix A1 values 0.11/0.22 (the honest dark
         perceptibility floors + CR secondary bound must
         catch near-zero rain).
  R35-27b restore old ghost-faint dark rain 0.048/0.095
         (Gemini Fix A1 sabotage: the exact pre-A1 dark
         alphas measured perc30 ~19 / meanD ~8.4 / head40
         0 and must now FAIL the honest dark floors
         120/12.0/35 @40 loudly).
  R35-30 banzai cut-out embed corrupted (pixel gate must
         catch the missing embed).
  R35-31 visibilitychange atmosphere kick removed
         (rain-resumes-after-visibility must catch it).
  R35-28 paintStep0 fillText neutered (no glyphs drawn;
         pixel gate must catch it).
  R35-29 light rain head alpha back to 0.10 (head
         perceptibility floor must catch it).
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "model" / "generated-prototype-v28.html"
OUTDIR = Path(__file__).resolve().parent
html = SRC.read_text(encoding="utf-8")


def run_suite(html_path):
    return subprocess.run(
        [sys.executable, str(ROOT / "model" / "test_prototype.py"),
         str(html_path)],
        capture_output=True, text=True, cwd=str(ROOT / "model"))


def drop_layer_meta(h):
    m = re.search(
        r"var LAYER_META = \[.*?\];\nvar LEVEL_NAMES = \[.*?\];",
        h, re.S)
    assert m, "LAYER_META block not found"
    return h[:m.start()] + "/* LAYER_META deleted */" + h[m.end():]


def swap_boot_steps(h):
    a = 'MATHNET_BOOT.register("render"'
    b = 'MATHNET_BOOT.register("route"'
    assert a in h and b in h
    ia, ib = h.index(a), h.index(b)
    assert ia < ib
    return (h[:ia] + b + h[ia + len(a):ib] + a +
            h[ib + len(b):])


HTML_MUTATIONS = [
    ("R35-1", "R35", "delete LAYER_META block", drop_layer_meta),
    ("R35-2", "R35", "remove boot render step",
     lambda h: h.replace('MATHNET_BOOT.register("render"',
                         'MATHNET_BOOT.register("render-x"', 1)),
    ("R35-3", "R35", "reorder boot steps render/route",
     swap_boot_steps),
    ("R35-4", "R35", "remove tab click wiring",
     lambda h: h.replace(
         "t.addEventListener('click',function(){ "
         "showView(t.getAttribute('data-view')); });", "", 1)),
    ("R35-5", "R35", "neuter theme toggle flip",
     lambda h: h.replace(
         "document.documentElement.setAttribute('data-theme',cur);",
         "", 1)),
    ("R35-6", "R35", "renderCards calls missing pips fn",
     lambda h: h.replace("evPipsHTML(p)+",
                         "evPipsHTMLMissing(p)+", 1)),
    ("R35-7", "R35", "wow knockout targets missing node",
     lambda h: h.replace("setKnockout('bezout')",
                         "setKnockout('no-such-node')", 1)),
    ("R35-9", "R35", "remove global :focus-visible outline",
     lambda h: h.replace("\n:focus-visible{outline:",
                         "\n:focus-visible{outline-x:", 1)),
    ("R35-10", "R35", "graph touch-action pan-y -> none",
     lambda h: h.replace(".graph-stage{touch-action:pan-y}",
                         ".graph-stage{touch-action:none}", 1)),
    ("R35-11", "R35", "pad page past weight budget",
     lambda h: h.replace(
         "</body>", "<!--" + "x" * 700000 + "--></body>", 1)),
    ("R35-12", "R35", "busy-wait 20ms in draw()",
     lambda h: h.replace(
         "function draw(){",
         "function draw(){var _bt=Date.now();"
         "while(Date.now()-_bt<20){}", 1)),
    ("R35-13", "R35", "Ask always answers nonsense query",
     lambda h: h.replace("answerQuery(askData(), q)",
                         "answerQuery(askData(), 'zzqqx')", 1)),
    ("R35-14", "R35", "break #proof= deep-link route",
     lambda h: h.replace("/^#proof=", "/^#proofx=", 1)),
    ("R35-15", "R35", "explore field filter ignores field",
     lambda h: h.replace("p.field!==f", "false", 1)),
    ("R35-16", "R35", "detail chips all open Cantor",
     lambda h: h.replace(
         "openDetail(b.getAttribute('data-goto'), detailOrigin);",
         "openDetail('cantor', detailOrigin);", 1)),
    ("R35-17", "R35", "remove boot theme-token assertion",
     lambda h: h.replace(
         'bootAssert(cs.getPropertyValue(tok).trim() !== "",',
         'bootAssert(true,', 1)),
    ("R35-18", "R35", "remove boot failure banner",
     lambda h: h.replace('banner.id = "boot-banner";',
                         'banner.id = "boot-banner-x";', 1)),
    ("R35-19", "R35", "reintroduce zoomed touch trap",
     lambda h: h.replace(
         ".graph-stage.graph-moving{touch-action:none",
         ".graph-stage.graph-zoomed{touch-action:none}\n"
         ".graph-stage.graph-moving{touch-action:none", 1)),
    ("R35-20", "R35", "neuter scrollIntent guard",
     lambda h: h.replace(
         "return Math.abs(dy) > 6 && Math.abs(dy) > Math.abs(dx);",
         "return false;", 1)),
    ("R35-21", "R35", "disable anchor-aware router",
     lambda h: h.replace(
         "var anchorEl = aid ? document.getElementById(aid) : null;",
         "var anchorEl = null;", 1)),
    ("R35-22", "R35", "status wraps at phone width",
     lambda h: h.replace(
         ".status-inner{flex-wrap:nowrap;overflow-x:auto",
         ".status-inner{flex-wrap:wrap;overflow-x:visible", 1)),
    ("R35-23", "R35", "light rain alpha back to 0.035",
     lambda h: h.replace(
         'rainGlyph: "rgba(14,111,69,0.20)"',
         'rainGlyph: "rgba(14,111,69,0.035)"', 1)),
    ("R35-26", "R35", "light rain back to fix-pass-2 0.06/0.10",
     lambda h: h.replace(
         'rainGlyph: "rgba(14,111,69,0.20)"',
         'rainGlyph: "rgba(14,111,69,0.06)"', 1).replace(
         'rainHead: "rgba(9,101,115,0.32)"',
         'rainHead: "rgba(9,101,115,0.10)"', 1)),
    ("R35-27", "R35",
     "drop dark rain to near-zero (0.01/0.02)",
     lambda h: h.replace(
         'rainGlyph: "rgba(52,245,154,0.11)"',
         'rainGlyph: "rgba(52,245,154,0.01)"', 1).replace(
         'rainHead: "rgba(56,232,240,0.22)"',
         'rainHead: "rgba(56,232,240,0.02)"', 1)),
    ("R35-27b", "R35",
     "restore old ghost-faint dark rain (0.048/0.095) — RSI-12 sabotage",
     lambda h: h.replace(
         'rainGlyph: "rgba(52,245,154,0.11)"',
         'rainGlyph: "rgba(52,245,154,0.048)"', 1).replace(
         'rainHead: "rgba(56,232,240,0.22)"',
         'rainHead: "rgba(56,232,240,0.095)"', 1)),
    ("R35-28", "R35", "paintStep0 fillText neutered",
     lambda h: h.replace(
         "ctx.fillText(RAIN_SYMBOLS[gi], x, y);", "", 1)),
    ("R35-29", "R35", "light rain head alpha back to 0.10",
     lambda h: h.replace(
         'rainHead: "rgba(9,101,115,0.32)"',
         'rainHead: "rgba(9,101,115,0.10)"', 1)),
    ("R35-30", "R35", "banzai cut-out embed corrupted",
     lambda h: h.replace(
         "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAJoAAACoCAYAAAAY",
         "data:image/png;base64,AAAA", 1)),
    ("R35-31", "R35", "visibilitychange kick removed",
     lambda h: h.replace(
         "if (!document.hidden){ scheduleDraw(); kickAtmo(); }",
         "if (false){ scheduleDraw(); kickAtmo(); }", 1)),
    ("R35-24", "R35", "remove showView atmosphere kick",
     lambda h: h.replace(
         'if (name === "universe" && window.MathnetGraph){',
         'if (false){', 1)),
    ("R35-25", "R35", "dark --bg swapped to light value",
     lambda h: h.replace("--bg:#030807;", "--bg:#F4F7F6;", 1)),
]

results = []
for name, guard, desc, mutate in HTML_MUTATIONS:
    mutated = mutate(html)
    assert mutated != html, f"{name}: mutation did not apply"
    path = OUTDIR / f"{name.lower()}.html"
    path.write_text(mutated, encoding="utf-8")
    proc = run_suite(path)
    caught = proc.returncode != 0 and f"FAIL {guard}" in proc.stdout
    fail_lines = [ln for ln in proc.stdout.splitlines()
                  if ln.startswith("FAIL")]
    results.append((name, desc, caught))
    print(f"{name} ({desc}): "
          f"{'CAUGHT' if caught else 'NOT CAUGHT'} "
          f"(suite exit {proc.returncode})", flush=True)
    for ln in fail_lines:
        print(f"    {ln}", flush=True)

ok = all(r[2] for r in results)
print(f"R35 break-proofs: {sum(r[2] for r in results)}/"
      f"{len(results)} caught")
sys.exit(0 if ok else 1)

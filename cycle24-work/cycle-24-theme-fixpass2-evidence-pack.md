# MATHNET Cycle 24 — Theme Increment FIX PASS 2 evidence pack

Base: fixed v28 (1,928,604 bytes, SHA-256 c637b6d3b6d894840f16367ca9ee083fe7bcc97723f3ce712386d2f12cfc60cc, head 95eb58fd, CI #82 green) whose redeploy live check PARTIAL-FAILED (cycle-24-log.md section 5.7, 8 Dec 2026 ~6:02pm): (1) zoomed-state phone scroll trap (.graph-zoomed touch-action:none), (2) hash router hijacking AI source anchors, (3) sticky nav+status too tall at 390px, (4) light-mode rain alpha 0.035 barely perceptible. Live app rolled back to v27. This pack is disk-only: no upload, no deploy; Gemini audit Go first.

## Model records

Model unchanged (paint/interaction-only fix pass). model/mathnet-model-v1.json SHA-256 867f91a80a655a69bb64de21a8bd248c54960f6ddd353739ad301bf4a68f0659 — byte-identical to base-model-cycle24inc4.json (SHA-256 867f91a80a655a69bb64de21a8bd248c54960f6ddd353739ad301bf4a68f0659). Revision chain untouched (534 entries, cumulative 5e6f1597714a). Layout cache byte-identical (SHA-256 a8f55ddda6219943fefeb28ad3446dc0f5b128c673b8c41f5a057cbfcae1cfd0); verify_geometry hard=0 on both layouts (stage output in PRE-FLIGHT below).

## v28 artefact (fix pass 2)

model/generated-prototype-v28.html: 1933577 bytes, SHA-256 5dc6c1da2efa2017feefb3a59e851c1950865bf13b852882f5ef59b4d94e7dfc.

## The four fixes (what changed and why)

1. SCROLL TRAP -> page-scroll-first at every zoom level. `.graph-stage{touch-action:pan-y}` always; the `.graph-zoomed{touch-action:none}` rule is deleted in both sources (cycle20.css + the C18-CSS media block). One-finger vertical touch scrolls the page even zoomed/focused; `scrollIntent(dx,dy)` (pure, |dy|>6 and vertical-dominant) aborts graph pan/node-drag to the page scroll in the pointer handlers when Move mode is off (belt-and-braces for environments where the pan-y takeover does not fire). Full pan + node drag sit behind the explicit Move-graph toggle (#graph-move, aria-pressed; .graph-moving owns touch-action:none). Pinch zoom unaffected (pan-y does not claim pinch). `showView('universe')` now explicitly calls MathnetGraph.scheduleDraw() + kickAtmo().
2. ROUTER -> anchor-aware. applyHash: a hash naming an existing element id activates its owning view, scrolls to the element (scroll-margin clears sticky chrome), flashes it, preserves the hash, and never reroutes. Router hashes (#proof=/#view=/#lab=/#ai=) and unknown hashes keep their routes (unknown -> Universe fallback preserved).
3. STICKY HEIGHT -> at <=640px the status bar collapses to one horizontally scrollable line (was five wrapped lines inside the sticky nav). [id] scroll-margin-top: 140px desktop / 104px phone; R35 recomputes sticky chrome height from the shipped CSS (tab min-height 2.5rem + tabs-inner padding 8px + status padding/font) and requires the margins to clear it (~89px phone, ~113px desktop estimates vs 104/140 margins).
4. LIGHT RAIN -> rainGlyph alpha 0.035 -> 0.06, rainHead 0.07 -> 0.10 (CANVAS_THEME.light). R24 contrast suite passes (labels are halo-protected; R35 pins the alpha in a visible band 0.055-0.09).

Also: graph init() is now idempotent (initDone guard) and the R35 stub's event path contains the document once — fix pass 2 found the stub double-firing DOMContentLoaded, double-wiring listeners (RSI-10 in rsi-ledger.md).

## Changed: model/cycle20.css

SHA-256 after: 337a4cd2a9801088ff7ef00b03dc4d7a9b6e533308ffe1d10ab6432cb1b2505c

```diff
--- a/model/cycle20.css
+++ b/model/cycle20.css
@@ -102,7 +102,15 @@
 /* ---------- graph v2 ---------- */
 .graph-stage canvas{display:block;width:100%;height:100%}
 .graph-stage{cursor:grab;height:auto;min-height:320px;touch-action:pan-y}
-.graph-stage.graph-zoomed{touch-action:none}
+/* Fix pass 2 (live check 8 Dec 6:02pm): page-scroll-first at
+   every zoom level. One-finger vertical touch always scrolls
+   the page (pan-y, incl. zoomed/focused states — the old
+   zoomed-state touch capture trapped phone scroll after
+   zoom/focus). Full graph pan + node drag sit behind the
+   explicit Move-graph toggle (.graph-moving); pinch zoom is
+   unaffected (pan-y does not claim pinch gestures). */
+.graph-stage.graph-moving{touch-action:none;cursor:move}
+#graph-move[aria-pressed="true"]{border-color:var(--cyan);color:var(--cyan);background:var(--cyan-soft)}
 .graph-stage:active{cursor:grabbing}
 .sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
 /* Cycle 21: a focused mirror button must be VISIBLE, not clipped
@@ -439,6 +447,23 @@
 [data-theme="light"] .status-bar{background:rgba(255,255,255,.92)}
 .status-inner{font-size:.78rem;font-variant-numeric:tabular-nums;color:var(--ink-dim)}
 .status-inner b{color:var(--cyan)}
+/* Fix pass 2: anchor scroll clearance + phone sticky height.
+   Desktop sticky chrome = tabs-inner (8+8 padding + 40px tab)
+   + status bar (7+7 padding + up to two 16px rows + gap)
+   ~= 106px, so anchored targets clear it at 140px. At
+   <=640px the status bar collapses to ONE horizontally
+   scrollable line (it wrapped to five lines inside the
+   sticky nav at 390px and covered content): sticky height
+   ~= 56 + 28 + borders ~= 85px, cleared at 104px. R35
+   recomputes both estimates from these rules. */
+[id]{scroll-margin-top:140px}
+@media (max-width:640px){
+  .status-inner{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;padding:6px 12px;gap:14px}
+  .status-inner::-webkit-scrollbar{display:none}
+  .status-inner>span{white-space:nowrap}
+  [id]{scroll-margin-top:104px}
+  .lab-card,.ai-card{scroll-margin-top:104px}
+}
 .live-dot{display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--phosphor);margin-right:6px;vertical-align:middle;animation:mnPulse 3s ease-in-out infinite}
 @keyframes mnPulse{0%,100%{opacity:.55}50%{opacity:1}}
 

```

## Changed: model/graph_v2.js

SHA-256 after: 4eb9e91395f5523a4cd17c856e4881e070dd73b3ed028d0f6d874c705fac2e7a

```diff
--- a/model/graph_v2.js
+++ b/model/graph_v2.js
@@ -659,8 +659,8 @@
     bg: "#EDF2F0", bgCenter: "#F5F9F7",
     gridMinor: "rgba(14,111,69,0.04)",
     gridMajor: "rgba(14,111,69,0.08)",
-    rainGlyph: "rgba(14,111,69,0.035)",
-    rainHead: "rgba(9,101,115,0.07)",
+    rainGlyph: "rgba(14,111,69,0.06)",
+    rainHead: "rgba(9,101,115,0.10)",
     cyan: "#096573", cyanFill: "#FFFFFF",
     cyanHalo: "rgba(9,101,115,0.14)",
     phosphor: "#0E6F45", silver: "#425464",
@@ -704,6 +704,17 @@
 function atmoShouldRun(s){
   if (!s || s.hidden || s.defer || s.reducedMotion) return false;
   return !!(s.atmosphere || s.revealActive);
+}
+/* Touch scroll intent (fix pass 2, live-check scroll trap):
+   a one-finger touch drag whose vertical travel dominates is
+   a page-scroll gesture, never a graph pan — at every zoom
+   level. Pure so R35 pins the threshold; the pointer
+   handlers apply it whenever Move mode is off (the CSS
+   touch-action:pan-y lets the browser take the scroll over
+   natively, and this guard covers environments where the
+   takeover does not fire). */
+function scrollIntent(dx, dy){
+  return Math.abs(dy) > 6 && Math.abs(dy) > Math.abs(dx);
 }
 /* Deduction pulse phase: 0.35 cycles/sec, seeded per edge
    so beads do not march in lockstep. */
@@ -934,7 +945,8 @@
   drawnSetWithoutConcepts: drawnSetWithoutConcepts,
   CANVAS_THEME: CANVAS_THEME, RAIN_SYMBOLS: RAIN_SYMBOLS,
   evidenceArcSegments: evidenceArcSegments,
-  atmoShouldRun: atmoShouldRun, pulsePhase: pulsePhase,
+  atmoShouldRun: atmoShouldRun, scrollIntent: scrollIntent,
+  pulsePhase: pulsePhase,
   revealAlpha: revealAlpha, rainColumn: rainColumn };
 if (typeof module !== 'undefined' && module.exports){
   module.exports = PURE;
@@ -971,6 +983,20 @@
    default; the toolbar toggle hides concept nodes, edges and
    labels so the theorem DAG reads cleanly at 40+ nodes. */
 var showConcepts = true;
+/* Fix pass 2: Move-graph mode. Off (default) = page-scroll-
+   first: one-finger vertical touch scrolls the page at every
+   zoom level, horizontal touch pans, pinch zooms, taps
+   select. On = the stage captures touch (touch-action:none)
+   for full pan + node drag. Toggled by #graph-move. */
+var moveMode = false;
+function setMoveMode(on){
+  moveMode = !!on;
+  if (stage) stage.classList.toggle('graph-moving', moveMode);
+  var btn = document.getElementById('graph-move');
+  if (btn) btn.setAttribute('aria-pressed',
+    moveMode ? 'true' : 'false');
+}
+function getMoveMode(){ return moveMode; }
 var hoverPillField = null, focusPillField = null;
 var clustersEl = null, chipBtns = {}, allBtns = {};
 /* Cycle 23 dependency knockout: the simulated-removed node
@@ -2428,6 +2454,8 @@
   canvas.addEventListener('pointerdown', function(e){
     canvas.setPointerCapture(e.pointerId);
     var pt = pointerPos(e);
+    pt.type = e.pointerType;
+    pt.scrolling = false;
     pointers[e.pointerId] = pt;
     var ids = Object.keys(pointers);
     if (ids.length === 2){
@@ -2465,8 +2493,30 @@
   }
   canvas.addEventListener('pointermove', function(e){
     var pt = pointerPos(e);
-    if (pointers[e.pointerId]) pointers[e.pointerId] = pt;
+    if (pointers[e.pointerId]){
+      pt.type = pointers[e.pointerId].type;
+      pt.scrolling = pointers[e.pointerId].scrolling;
+      pointers[e.pointerId] = pt;
+    }
     var ids = Object.keys(pointers);
+    /* Page-scroll escape (fix pass 2): a single touch drag
+       with vertical intent belongs to the page scroll, not
+       the graph — unless Move mode is on. The browser
+       normally takes the gesture over under
+       touch-action:pan-y and fires pointercancel; this guard
+       covers the rest, so a zoomed graph can never trap the
+       scroll. Two-pointer pinch is exempt (handled below). */
+    if (ids.length === 1 && pt.type === 'touch' && !moveMode &&
+        (dragNode || panStart)){
+      var startPt = dragNode ? dragStart : panStart;
+      if (pt.scrolling ||
+          scrollIntent(pt.x - startPt.x, pt.y - startPt.y)){
+        pt.scrolling = true;
+        dragNode = null; panStart = null; pillDown = null;
+        suppressClick = true;
+        return;
+      }
+    }
     if (pinch && pinch.d0 > 1 && ids.length === 2){
       var a = pointers[ids[0]], b = pointers[ids[1]];
       var d = Math.hypot(a.x - b.x, a.y - b.y);
@@ -2585,7 +2635,14 @@
 }
 
 /* ---------------- init ---------------- */
+var initDone = false;
 function init(){
+  /* Idempotent: a second init would double-wire every
+     listener (fix pass 2 — a double-fired toggle cancels
+     itself). DOMContentLoaded fires once per document;
+     this guard keeps that contract structural. */
+  if (initDone) return;
+  initDone = true;
   stage = document.getElementById('graph-stage');
   canvas = document.getElementById('graph-canvas');
   if (!stage || !canvas || !LAYOUT) return;
@@ -2601,6 +2658,10 @@
   if (zi) zi.addEventListener('click', function(){ zoomBy(1.25); });
   if (zo) zo.addEventListener('click', function(){ zoomBy(1 / 1.25); });
   if (zr) zr.addEventListener('click', resetView);
+  var gm = document.getElementById('graph-move');
+  if (gm) gm.addEventListener('click', function(){
+    setMoveMode(!moveMode);
+  });
   var wasNarrow = narrow;
   window.addEventListener('resize', function(){
     if (isNarrow() !== wasNarrow){ wasNarrow = isNarrow(); loadLayout(); }
@@ -2666,7 +2727,9 @@
   setShowConcepts: setShowConcepts,
   /* Theme Increment: atmosphere + first-visit reveal. */
   setAtmosphere: setAtmosphere, getAtmosphere: getAtmosphere,
-  startReveal: startReveal,
+  startReveal: startReveal, kickAtmo: kickAtmo,
+  /* Fix pass 2: Move-graph toggle (page-scroll-first). */
+  setMoveMode: setMoveMode, getMoveMode: getMoveMode,
   clusterHiddenCount: clusterHiddenCountNow,
   clusterSummary: clusterSummaryNow,
   pure: PURE };

```

## Changed: model/build_prototype.py

SHA-256 after: aa42f0add4ffbfef178bfb465e44b8871cfde93d2259d01c59bee6fb5ab0dcc4

```diff
--- a/model/build_prototype.py
+++ b/model/build_prototype.py
@@ -2012,9 +2012,10 @@
 #     (theorem cores render ~15px at 390px default zoom), 1:1 pan
 #     tracking (client delta divided by the CTM scale — the same
 #     convention moveNodeDrag already used), page-scroll
-#     pass-through at default zoom (touch-action:pan-y, lifted to
-#     none while zoomed via the .graph-zoomed class; node groups
-#     keep touch-action:none so touch node-drag still works), and
+#     pass-through (touch-action:pan-y at every zoom level;
+#     fix pass 2 removed the zoomed-state touch-action:none
+#     scroll trap — full pan sits behind the Move-graph
+#     toggle, .graph-moving), and
 #     the stacked detail panel scrolls into view on node tap.
 #     Honest limit: no DOM interaction test exists on this VM —
 #     previewPlacement/pinchView/svgPointFromRect are pure and
@@ -2030,7 +2031,7 @@
            "    .node .sub{font-size:12px}\n"
            "    .edge-label{font-size:13px}\n"
            "    .graph-stage{touch-action:pan-y}\n"
-           "    .graph-stage.graph-zoomed{touch-action:none}\n"
+           "    .graph-stage.graph-moving{touch-action:none}\n"
            "    .node{touch-action:none}\n"
            "  }",
            "C18-CSS")
@@ -2114,9 +2115,10 @@
            "C19-ZOOM-OUT")
 patch_once("view={x:0,y:0,k:1}",
            "view=defaultView()", "C18-ZOOM-RESET")
-# Scroll pass-through state: while zoomed beyond the default the
-# stage locks touch scrolling (CSS .graph-zoomed); at default zoom
-# vertical page scroll passes through (touch-action:pan-y).
+# Zoomed-state class (visual state only since fix pass 2:
+# touch-action stays pan-y at every zoom level so vertical
+# page scroll always passes through; the Move-graph toggle
+# owns touch capture via .graph-moving).
 patch_once('  g.setAttribute("transform","translate("+view.x+","+view.y+") scale("+view.k+")");',
            '  g.setAttribute("transform","translate("+view.x+","+view.y+") scale("+view.k+")");\n'
            "  document.getElementById('graph-stage').classList.toggle('graph-zoomed', view.k > defaultView().k + 0.01);\n"
@@ -2587,6 +2589,17 @@
            "  if (name!==\"detail\") setHash('#view=' + name);\n"
            "  if (name!==\"detail\") { if (backFromDetail) { backFromDetail = false; window.scrollTo({top:detailReturnScroll}); } else { window.scrollTo({top:0}); } }",
            "C19-HASH-SHOWVIEW")
+# Fix pass 2: returning to Universe explicitly re-kicks the
+# atmosphere loop (the observers also fire, but the live
+# check asked for the explicit kick so rain/pulses resume
+# deterministically on tab return, not observer-timing luck).
+patch_once("  if (name!==\"detail\") setHash('#view=' + name);",
+           "  if (name!==\"detail\") setHash('#view=' + name);\n"
+           "  if (name === \"universe\" && window.MathnetGraph){\n"
+           "    MathnetGraph.scheduleDraw();\n"
+           "    if (MathnetGraph.kickAtmo) MathnetGraph.kickAtmo();\n"
+           "  }",
+           "C24F2-SHOWVIEW-KICK")
 patch_once("  showView('detail');\n  window.scrollTo({top:0});",
            "  showView('detail');\n  setHash('#proof=' + id);\n  window.scrollTo({top:0});",
            "C19-HASH-DETAIL")
@@ -3391,6 +3404,9 @@
     '          <button id="zoom-out" aria-label="Zoom out">'
     '− Zoom</button>\n'
     '          <button id="zoom-reset">Reset view</button>\n'
+    '          <button id="graph-move" aria-pressed="false" '
+    'aria-label="Move graph mode: capture touch to pan and '
+    'drag nodes">Move graph</button>\n'
     '          <button id="pin-tree" disabled>Pin proof '
     'tree</button>\n'
     '          <label class="concept-toggle">'
@@ -4049,6 +4065,39 @@
     "function hashForItem(kind, id){ return '#' + kind + '=' + id; }\n"
     "/* C21-HASH-PURE-END */",
     "C21-HASH-PARSE")
+# Fix pass 2: anchor-aware router. A hash naming an existing
+# element id (AI source lines, Learn parts, cards) scrolls to
+# that element and never reroutes to Universe; only router
+# hashes (#proof=/#view=/#lab=/#ai=) and hashes with no
+# matching element take the view routes. The owning view is
+# activated first when the target sits in a hidden view, and
+# scroll-margin-top clears the sticky chrome.
+patch_once(
+    "  var r = parseHash(location.hash);\n"
+    "  if (!r){ showView('universe'); return; }",
+    "  var r = parseHash(location.hash);\n"
+    "  if (!r){\n"
+    "    var wantHash = location.hash;\n"
+    "    var aid = wantHash ? wantHash.slice(1) : '';\n"
+    "    var anchorEl = aid ? document.getElementById(aid) : null;\n"
+    "    if (anchorEl){\n"
+    "      var owner = anchorEl;\n"
+    "      while (owner && !(owner.classList &&\n"
+    "             owner.classList.contains('view')))\n"
+    "        owner = owner.parentNode;\n"
+    "      if (owner && !owner.classList.contains('active')){\n"
+    "        showView(owner.id.replace(/^view-/, ''));\n"
+    "        setHash(wantHash);\n"
+    "      }\n"
+    "      anchorEl.scrollIntoView();\n"
+    "      anchorEl.classList.add('flash');\n"
+    "      setTimeout(function(){\n"
+    "        anchorEl.classList.remove('flash'); }, 1800);\n"
+    "      return;\n"
+    "    }\n"
+    "    showView('universe'); return;\n"
+    "  }",
+    "C24F2-ANCHOR-ROUTER")
 patch_once(
     "  if (r.view === 'detail'){\n"
     "    var known = false;\n"

```

## Changed: model/test_prototype.py

SHA-256 after: 28305f3ac2be1e85c93d6cd358e65c079487066eab1a76b7ea1eb66951061fdd

```diff
--- a/model/test_prototype.py
+++ b/model/test_prototype.py
@@ -1376,7 +1376,7 @@
                 r16_detail.append(f"narrow {_k} {_px:.1f}px at "
                                   f"350px < {_min}px")
     for _frag in ("stage.style.aspectRatio",
-                  ".graph-stage.graph-zoomed{touch-action:none}",
+                  ".graph-stage.graph-moving{touch-action:none}",
                   "touch-action:pan-y"):
         if _frag not in html:
             r16_ok = False
@@ -4610,10 +4610,33 @@
             r35_detail.append(
                 f"graph stage pan-y rule absent: {_frag35} "
                 f"({_why35})")
-    if ".graph-stage.graph-zoomed{touch-action:none}" not in html:
+    # Fix pass 2 (live check 8 Dec 6:02pm): page-scroll-first
+    # at every zoom level. The zoomed-state touch-action:none
+    # trap must be ABSENT in every form; touch capture exists
+    # only behind the explicit Move-graph toggle.
+    if re.search(r"\.graph-zoomed[^{}\n]*\{[^}]*touch-action\s*:\s*none",
+                 html):
         r35_detail.append(
-            "zoomed stage touch-action:none absent "
-            "(zoomed pan would fight page scroll)")
+            "zoomed stage touch-action:none present "
+            "(phone scroll trap after zoom/focus)")
+    if ".graph-stage.graph-moving{touch-action:none" not in html:
+        r35_detail.append(
+            "Move-mode touch capture rule absent "
+            "(.graph-moving must own touch-action:none)")
+    if 'id="graph-move"' not in html or \
+            'aria-pressed="false"' not in html:
+        r35_detail.append("Move graph toggle button absent")
+    if "function scrollIntent(dx, dy){" not in html:
+        r35_detail.append("scrollIntent guard absent")
+    if 'if (name === "universe" && window.MathnetGraph)' \
+            not in html or "MathnetGraph.kickAtmo()" not in html:
+        r35_detail.append(
+            "showView('universe') atmosphere kick absent")
+    if "var anchorEl = aid ? document.getElementById(aid) : null;" \
+            not in html:
+        r35_detail.append(
+            "anchor-aware hash router absent "
+            "(element-id hashes would reroute to Universe)")
     if "nav.tabs{position:sticky;top:0" not in html:
         r35_detail.append("sticky tab bar rule absent")
     if "position:fixed" in html:
@@ -4626,6 +4649,68 @@
         r35_detail.append(
             f"scroll-margin-top below sticky bar height: "
             f"{_margins35}")
+    # Sticky-height assertion at 390px, recomputed from the
+    # shipped CSS: tabs-inner padding + tab min-height +
+    # collapsed one-line status (padding + one text line at
+    # 1.5x the status font-size) + borders must sit below
+    # the <=640px [id] scroll-margin-top, and the desktop
+    # margin must clear tabs + two status rows.
+    def _css_num35(pat, cast=float):
+        _mm = re.search(pat, html)
+        return cast(_mm.group(1)) if _mm else None
+    _tab_min35 = _css_num35(r"\.tab\{[^}]*min-height:([\d.]+)rem")
+    _tabs_pad35 = _css_num35(
+        r"\.tabs-inner\{[^}]*padding:(\d+)px")
+    _st_font35 = _css_num35(
+        r"\.status-inner\{font-size:([\d.]+)rem")
+    _st_pad_m35 = _css_num35(
+        r"\.status-inner\{flex-wrap:nowrap[^}]*padding:(\d+)px")
+    _st_pad_d35 = _css_num35(
+        r"\.status-inner\{max-width:1180px[^}]*padding:(\d+)px")
+    _marg_m35 = _css_num35(
+        r"\[id\]\{scroll-margin-top:(\d+)px\}\s*"
+        r"\.lab-card", int)
+    _marg_d35 = _css_num35(
+        r"\[id\]\{scroll-margin-top:(\d+)px\}", int)
+    if None in (_tab_min35, _tabs_pad35, _st_font35,
+                _st_pad_m35, _st_pad_d35, _marg_m35, _marg_d35):
+        r35_detail.append(
+            "sticky-height inputs unparseable: "
+            f"tab={_tab_min35} tabsPad={_tabs_pad35} "
+            f"stFont={_st_font35} stPadM={_st_pad_m35} "
+            f"stPadD={_st_pad_d35} margM={_marg_m35} "
+            f"margD={_marg_d35}")
+    else:
+        _tabs_h35 = _tab_min35 * 16 + 2 * _tabs_pad35
+        _line35 = _st_font35 * 16 * 1.5
+        _sticky_m35 = _tabs_h35 + 2 * _st_pad_m35 + _line35 + 2
+        _sticky_d35 = _tabs_h35 + 2 * _st_pad_d35 + \
+            2 * _line35 + 4 + 2
+        if ".status-inner>span{white-space:nowrap}" not in html \
+                or "overflow-x:auto;scrollbar-width:none" \
+                not in html:
+            r35_detail.append(
+                "status one-line collapse rules absent "
+                "(status would wrap inside sticky nav)")
+        if _marg_m35 <= _sticky_m35:
+            r35_detail.append(
+                f"390px scroll-margin {_marg_m35}px does not "
+                f"clear sticky chrome ~{_sticky_m35:.0f}px")
+        if _marg_d35 <= _sticky_d35:
+            r35_detail.append(
+                f"desktop scroll-margin {_marg_d35}px does "
+                f"not clear sticky chrome ~{_sticky_d35:.0f}px")
+    # Light-mode rain must be perceptible (fix pass 2: the
+    # 0.035 alpha was barely visible at the live check) yet
+    # stay atmosphere — labels carry halos, so the bound is
+    # visibility, not text contrast.
+    _rain35 = re.search(
+        r'light:\s*\{[^}]*rainGlyph:\s*"rgba\(14,111,69,'
+        r'([\d.]+)\)"', html, re.S)
+    if not _rain35 or not (0.055 <= float(_rain35.group(1)) <= 0.09):
+        r35_detail.append(
+            "light rain alpha out of visible band: "
+            f"{_rain35.group(1) if _rain35 else 'absent'}")
     if ".tabs-inner{flex-wrap:nowrap;overflow-x:auto" not in html:
         r35_detail.append(
             "390px tab strip horizontal scroll rule absent")

```

## Changed: model/test_load_time.js

SHA-256 after: eaf6365b70a32d8a0042f5a24b9bec32eb4a80c272c07b609201cdf64ec0d486

```diff
--- a/model/test_load_time.js
+++ b/model/test_load_time.js
@@ -362,7 +362,9 @@
   el.blur = () => { doc._dispatch(el, { type: "blur" }); };
   el.select = () => {};
   el.setSelectionRange = () => {};
-  el.scrollIntoView = () => {};
+  el.scrollIntoView = () => {
+    el._scrolledIntoView = (el._scrolledIntoView || 0) + 1;
+  };
   el.scrollTo = () => {};
   el.setPointerCapture = () => {};
   el.releasePointerCapture = () => {};
@@ -403,7 +405,12 @@
       let node = target;
       const path = [];
       while (node) { path.push(node); node = node.parentNode; }
-      path.push(doc);
+      // A real event path contains the document once; when
+      // the target IS the document (DOMContentLoaded), the
+      // loop above already pushed it — pushing again would
+      // double-fire every document listener (fix pass 2:
+      // double-wired graph init toggled Move mode twice).
+      if (path[path.length - 1] !== doc) path.push(doc);
       for (const n of path) {
         ev.currentTarget = n;
         const fns = (n.listeners && n.listeners[ev.type]) || [];
@@ -793,6 +800,40 @@
   if (themeBtn) themeBtn.click();
   page.pumpFrames(3);
 
+  // Dark-mode capture (fix pass 2): the 6:02pm live check
+  // could not observe dark mode. Assert the executed dark
+  // state: Obsidian tokens resolve, the graph paints, the
+  // counter and Banzai cut-out are present; then the light
+  // tokens; then restore the starting theme.
+  {
+    const cs = () => sandbox.getComputedStyle(doc.documentElement);
+    const tok = n => cs().getPropertyValue(n);
+    let guard = 0;
+    while (doc.documentElement.getAttribute("data-theme") !== "dark" &&
+           themeBtn && guard++ < 3) { themeBtn.click(); page.pumpFrames(2); }
+    const drawsDark0 = page.drawCalls();
+    page.pumpFrames(10);
+    const darkOk = doc.documentElement.getAttribute("data-theme") === "dark" &&
+      tok("--bg") === "#030807" && tok("--cyan") === "#38E8F0" &&
+      tok("--phosphor") === "#34F59A" &&
+      page.drawCalls() > drawsDark0 &&
+      doc.querySelectorAll(".banzai-avatar").length >= 1 &&
+      (byId("view-universe") || { textContent: "" }).textContent
+        .includes("Established");
+    check("dark-mode-capture", darkOk,
+      `theme=${doc.documentElement.getAttribute("data-theme")} bg=${tok("--bg")} cyan=${tok("--cyan")} phosphor=${tok("--phosphor")} draws ${drawsDark0}->${page.drawCalls()} banzai=${doc.querySelectorAll(".banzai-avatar").length}`);
+    guard = 0;
+    while (doc.documentElement.getAttribute("data-theme") !== "light" &&
+           themeBtn && guard++ < 3) { themeBtn.click(); page.pumpFrames(2); }
+    check("light-mode-capture",
+      doc.documentElement.getAttribute("data-theme") === "light" &&
+      tok("--bg") === "#F4F7F6" && tok("--cyan") === "#096573",
+      `theme=${doc.documentElement.getAttribute("data-theme")} bg=${tok("--bg")} cyan=${tok("--cyan")}`);
+    guard = 0;
+    while (doc.documentElement.getAttribute("data-theme") !== themeBefore &&
+           themeBtn && guard++ < 3) { themeBtn.click(); page.pumpFrames(2); }
+  }
+
   // Atmosphere + concept toggles.
   const atmoBox = byId("toggle-atmosphere");
   if (atmoBox) { atmoBox.checked = false; page.fire(atmoBox, "change"); }
@@ -1147,8 +1188,14 @@
   check("atmosphere-zero-spin-deferred", page.pendingRaf() === 0,
     `pending rAF while deferred=${page.pendingRaf()}`);
   const drawsWhenDeferred = page.drawCalls();
+  // Fix pass 2: showView('universe') itself must re-kick the
+  // atmosphere (explicit kickAtmo), before any observer
+  // fires. Stage rect is restored first (activation lays the
+  // stage out synchronously in a real browser).
+  if (stage) stage._rect = { width: 1000, height: 600, left: 0, top: 0, right: 1000, bottom: 600, x: 0, y: 0 };
   if (universeTab) universeTab.click();
-  if (stage) stage._rect = { width: 1000, height: 600, left: 0, top: 0, right: 1000, bottom: 600, x: 0, y: 0 };
+  check("showview-kicks-atmosphere", page.pendingRaf() > 0,
+    `pendingRaf right after universe tab click=${page.pendingRaf()}`);
   page.fireObservers();
   page.pumpFrames(15);
   check("atmosphere-resumes",
@@ -1179,6 +1226,86 @@
     scrollDetail = `draws after cancel=${drawsAfterCancel} after stray move=${page.drawCalls()} errors=${page.pageerrors.slice(errB).join(" | ")}`;
   }
   check("phone-scroll-gesture-safe", scrollOk, scrollDetail);
+
+  // Zoomed-state scroll escape (fix pass 2): with the graph
+  // zoomed, a vertical one-finger touch drag starting on the
+  // canvas must NOT pan/drag the graph (the page scroll owns
+  // it); a horizontal drag still pans; pinch still zooms;
+  // the Move-graph toggle captures touch for full pan.
+  if (canvas && stage) {
+    // The every-control sweep above clicks graph-move too;
+    // pin the starting state explicitly (page-scroll-first).
+    sandbox.MathnetGraph.setMoveMode(false);
+    if (byId("zoom-in")) byId("zoom-in").click();
+    page.pumpFrames(5);
+    const zoomedNow = stage.classList.contains("graph-zoomed");
+    const errZ = page.pageerrors.length;
+    // Pan/drag draws are synchronous in the pointer
+    // handlers, so measure them without pumping frames:
+    // a still-running camera animation would otherwise
+    // pollute the counts. settle() drains animations and
+    // queued redraws before each measurement.
+    const touchDrag = (id, x0, y0, x1, y1) => {
+      page.fire(canvas, "pointerdown", { pointerId: id, clientX: x0, clientY: y0, pointerType: "touch", buttons: 1 });
+      page.fire(canvas, "pointermove", { pointerId: id, clientX: (x0 + x1) / 2, clientY: (y0 + y1) / 2, pointerType: "touch", buttons: 1 });
+      page.fire(canvas, "pointermove", { pointerId: id, clientX: x1, clientY: y1, pointerType: "touch", buttons: 1 });
+      page.fire(canvas, "pointerup", { pointerId: id, clientX: x1, clientY: y1, pointerType: "touch", buttons: 0 });
+    };
+    const settle = () => {
+      for (let i = 0; i < 90 && page.pendingRaf() > 0; i++) {
+        page.pumpFrames(1);
+      }
+    };
+    settle();
+    let d0 = page.drawCalls();
+    touchDrag(21, 300, 400, 304, 160); // vertical: page scroll owns it
+    const vertDraws = page.drawCalls() - d0;
+    settle();
+    d0 = page.drawCalls();
+    touchDrag(22, 300, 300, 520, 306); // horizontal: graph pans
+    const horizDraws = page.drawCalls() - d0;
+    check("zoomed-scroll-escape",
+      zoomedNow && vertDraws === 0 && horizDraws > 0 &&
+      page.pageerrors.length === errZ,
+      `zoomed=${zoomedNow} verticalDragDraws=${vertDraws} horizontalDragDraws=${horizDraws} errors=${page.pageerrors.slice(errZ).join(" | ")}`);
+    // Pinch still zooms while page-scroll-first.
+    settle();
+    d0 = page.drawCalls();
+    page.fire(canvas, "pointerdown", { pointerId: 31, clientX: 400, clientY: 300, pointerType: "touch", buttons: 1 });
+    page.fire(canvas, "pointerdown", { pointerId: 32, clientX: 500, clientY: 300, pointerType: "touch", buttons: 1 });
+    page.fire(canvas, "pointermove", { pointerId: 32, clientX: 580, clientY: 300, pointerType: "touch", buttons: 1 });
+    page.fire(canvas, "pointerup", { pointerId: 32, clientX: 580, clientY: 300, pointerType: "touch", buttons: 0 });
+    page.fire(canvas, "pointerup", { pointerId: 31, clientX: 400, clientY: 300, pointerType: "touch", buttons: 0 });
+    check("pinch-zoom-still-works",
+      page.drawCalls() > d0 && page.pageerrors.length === errZ,
+      `pinchDraws=${page.drawCalls() - d0} errors=${page.pageerrors.slice(errZ).join(" | ")}`);
+    // Move toggle captures touch: vertical drag now pans.
+    const moveBtn = byId("graph-move");
+    if (moveBtn) moveBtn.click();
+    page.pumpFrames(2);
+    const moveOn = stage.classList.contains("graph-moving") &&
+      !!moveBtn && moveBtn.getAttribute("aria-pressed") === "true" &&
+      sandbox.MathnetGraph.getMoveMode() === true;
+    settle();
+    d0 = page.drawCalls();
+    touchDrag(23, 300, 400, 304, 160);
+    const moveVertDraws = page.drawCalls() - d0;
+    if (moveBtn) moveBtn.click();
+    page.pumpFrames(2);
+    const moveOff = !stage.classList.contains("graph-moving") &&
+      !!moveBtn && moveBtn.getAttribute("aria-pressed") === "false" &&
+      sandbox.MathnetGraph.getMoveMode() === false;
+    settle();
+    d0 = page.drawCalls();
+    touchDrag(24, 300, 400, 304, 160);
+    const offVertDraws = page.drawCalls() - d0;
+    check("move-graph-toggle",
+      moveOn && moveVertDraws > 0 && moveOff && offVertDraws === 0 &&
+      page.pageerrors.length === errZ,
+      `moveOn=${moveOn} moveVerticalDraws=${moveVertDraws} moveOff=${moveOff} offVerticalDraws=${offVertDraws} errors=${page.pageerrors.slice(errZ).join(" | ")}`);
+    if (byId("zoom-reset")) byId("zoom-reset").click();
+    page.pumpFrames(40);
+  }
   if (atmoBox) { atmoBox.checked = true; page.fire(atmoBox, "change"); }
   page.pumpFrames(5);
 
@@ -1231,6 +1358,44 @@
     !!byId("view-journey") && byId("view-journey").classList.contains("active"),
     `journey active=${byId("view-journey") && byId("view-journey").classList.contains("active")}`);
 
+  // Anchor-aware router (fix pass 2): element-id hashes
+  // scroll to the element (activating its owning view) and
+  // never reroute to Universe; unknown anchors keep the
+  // Universe fallback.
+  {
+    const pgA = loadPage(new Map(), "#ai-src-AI-001-primary");
+    await new Promise(r => setImmediate(r));
+    const elA = pgA.doc.getElementById("ai-src-AI-001-primary");
+    const vAi = pgA.doc.getElementById("view-ai");
+    const vUni = pgA.doc.getElementById("view-universe");
+    check("anchor-hash-scrolls-not-reroutes",
+      pgA.pageerrors.length === 0 && !!elA &&
+      (elA._scrolledIntoView || 0) >= 1 &&
+      !!vAi && vAi.classList.contains("active") &&
+      !!vUni && !vUni.classList.contains("active") &&
+      pgA.sandbox.location.hash === "#ai-src-AI-001-primary",
+      `errors=${pgA.pageerrors.slice(0, 2).join(" | ")} scrolled=${elA && elA._scrolledIntoView} aiActive=${vAi && vAi.classList.contains("active")} universeActive=${vUni && vUni.classList.contains("active")} hash=${pgA.sandbox.location.hash}`);
+    // Same on the live page via hashchange (in-page anchor
+    // click): journey is active; the AI source anchor must
+    // activate AI and scroll, not jump to Universe.
+    sandbox.location.hash = "#ai-src-AI-002-corroborating";
+    page.fireWindow("hashchange");
+    page.pumpFrames(2);
+    const elB = byId("ai-src-AI-002-corroborating");
+    check("anchor-hashchange-scrolls",
+      !!elB && (elB._scrolledIntoView || 0) >= 1 &&
+      !!byId("view-ai") && byId("view-ai").classList.contains("active") &&
+      sandbox.location.hash === "#ai-src-AI-002-corroborating",
+      `scrolled=${elB && elB._scrolledIntoView} aiActive=${byId("view-ai") && byId("view-ai").classList.contains("active")} hash=${sandbox.location.hash}`);
+    const pgU = loadPage(new Map(), "#no-such-anchor-xyz");
+    await new Promise(r => setImmediate(r));
+    const vU = pgU.doc.getElementById("view-universe");
+    check("unknown-anchor-fallback",
+      pgU.pageerrors.length === 0 && !!vU &&
+      vU.classList.contains("active"),
+      `errors=${pgU.pageerrors.slice(0, 2).join(" | ")} universeActive=${vU && vU.classList.contains("active")}`);
+  }
+
   // Boot failure path: a missing required node must surface
   // the visible banner, not a silent dead page.
   const brokenHtml = html.replace('id="cards"', 'id="cards-x"');

```

## Changed: cycle24-work/stage_theme.py (full text; marker additions only)

```python
#!/usr/bin/env python3
"""Cycle 24 Theme Increment stage (disk only).

Theme is paint-only: the model and the layout cache must be
byte-identical to the Increment 4 base. This stage asserts
both invariants (model SHA vs base-model-cycle24inc4.json;
layout projection SHA + verify_geometry hard == 0 on both
layouts, reusing the audited cache — no solver re-run),
asserts the Observatory markers are present in the sources,
then runs build_prototype.py to emit v28 (the generator
runs the full generated-HTML suite on its temp output and
ships only on PASS). No chain regeneration: no model
record changes, so the revision chain is untouched.
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import graph_layout as gl  # noqa: E402


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    model_path = ROOT / "model" / "mathnet-model-v1.json"
    base_path = ROOT / "cycle24-work" / "base-model-cycle24inc4.json"
    assert sha(model_path) == sha(base_path), (
        "model changed during Theme Increment — paint-only "
        "contract broken")
    print(f"model unchanged: {sha(model_path)[:12]}…")
    m = json.loads(model_path.read_text(encoding="utf-8"))
    cache = json.loads(
        (ROOT / "model" / "layout-cache.json").read_text(
            encoding="utf-8"))
    proj = {
        "theorems": [[t["id"], t.get("legacy_id"),
                      t["title"], t["field"]]
                     for t in m["theorems"]],
        "concepts": [[c["id"], c["label"], c["sub"]]
                     for c in m["concepts"]],
        "dependencies": [[d["id"], d["from_id"], d["to_id"],
                          d["from_kind"], d["to_kind"]]
                         for d in m["dependencies"]],
    }
    proj_sha = hashlib.sha256(json.dumps(
        proj, sort_keys=True,
        ensure_ascii=False).encode()).hexdigest()
    assert cache.get("model_sha256") == proj_sha, (
        "layout projection changed — cache reuse unsafe")
    labels = gl.resolve_labels(m, None)
    for which in ("desktop", "narrow"):
        rep = gl.verify_geometry(cache["layout"][which], labels)
        assert rep["hard"] == 0, (which, rep)
        print(f"layout cache reuse ({which}): hard=0 {rep['counts']}")
    markers = {
        "model/cycle20.css": ["#030807", "#38E8F0",
                              "prefers-reduced-motion:reduce",
                              ".ev-pip.lean", ".wow-chip",
                              ".graph-stage.graph-moving",
                              "scroll-margin-top:104px"],
        "model/graph_v2.js": ["CANVAS_THEME", "RAIN_SYMBOLS",
                              "evidenceArcSegments",
                              "atmoShouldRun", "paintStep0",
                              "getHaloStamp", "scrollIntent",
                              "setMoveMode"],
        "model/prefs_v28.js": ["mathnet_prefs_v1",
                               "sanitizePrefs"],
        "model/detail_v20.js": ["evPipsHTML", "math-statement"],
        "model/boot_v28.js": ["MATHNET_BOOT", "boot-banner",
                              "MATHNET_BOOT.register(\"data\""],
        "model/build_prototype.py": ["THEME-WOW-STRIP",
                                     "C24-LAYER-META-EARLY",
                                     "C24F2-ANCHOR-ROUTER",
                                     "C24F2-SHOWVIEW-KICK",
                                     "generated-prototype-v28.html"],
    }
    for rel, frags in markers.items():
        text = (ROOT / rel).read_text(encoding="utf-8")
        for frag in frags:
            assert frag in text, f"{rel}: marker {frag!r} absent"
    print("theme markers present in all sources")
    proc = subprocess.run(
        [sys.executable, str(ROOT / "model" / "build_prototype.py")],
        cwd=str(ROOT))
    assert proc.returncode == 0, "build_prototype failed"
    out = ROOT / "model" / "generated-prototype-v28.html"
    print(f"v28: {out.stat().st_size} bytes SHA-256 {sha(out)}")


if __name__ == "__main__":
    main()

```

## New file (full text): cycle24-work/rsi-ledger.md

```markdown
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

---

## Gemini self-audit (requested in fix pass 2 GO DUE)
Gemini is asked to audit its own theme spec + audit
verdicts: what did the spec/audits miss that live checks
caught (zoomed touch-action, router anchors, sticky
height, light rain alpha), and what permanent check would
have caught each. Its answer lands in the shared Doc and
is appended here verbatim in substance, with any new
gates adopted into R35/R34 before the next ship.

```

## Break-proof script (full text): cycle24-work/breakproofs/break_r35.py

```python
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
         'rainGlyph: "rgba(14,111,69,0.06)"',
         'rainGlyph: "rgba(14,111,69,0.035)"', 1)),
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

```

## Break-proof output (verbatim)

```
R35-1 (delete LAYER_META block): CAUGHT (suite exit 1)
    FAIL R25 Cycle 21 Part A live-test fix bundle — journey level 0 name: '"Level 0 —' absent; journey level 1 name: '"Level 1 —' absent; journey level 2 name: '"Level 2 —' absent; journey level 3 name: '"Level 3 —' absent; journey level 4 name: '"Level 4 —' absent
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — LAYER_META/LEVEL_NAMES/boot render step missing; load-time harness failed: FAIL load-no-console-error :: MATHNET_BOOT failed at step 'data': Error: LAYER_META evidence layers missing; FAIL explore-cards-rendered :: cards=0 expected 42; FAIL explore-pips-real :: pips=0 expected 252 (degraded fallback renders 1 pip per card); FAIL explore-pips-lean :: lean pips=0 expected 42 from PROOFS data; harness PERF line missing
R35-2 (remove boot render step): CAUGHT (suite exit 1)
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — LAYER_META/LEVEL_NAMES/boot render step missing; boot step registration order broken: [1813628, 1815366, 1816421, 1817447, -1, 1818457]; load-time harness failed: FAIL boot-pipeline-ok :: ok=true log=["data","hydrate","indexes","mount","render-x","route"] banner=false
R35-3 (reorder boot steps render/route): CAUGHT (suite exit 1)
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — boot step registration order broken: [1813628, 1815366, 1816421, 1817447, 1818454, 1817967]; load-time harness failed: FAIL boot-pipeline-ok :: ok=true log=["data","hydrate","indexes","mount","route","render"] banner=false
R35-4 (remove tab click wiring): CAUGHT (suite exit 1)
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — load-time harness failed: FAIL tabs-switch :: tab explore did not activate its view; FAIL showview-kicks-atmosphere :: pendingRaf right after universe tab click=0
R35-5 (neuter theme toggle flip): CAUGHT (suite exit 1)
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — load-time harness failed: FAIL theme-toggle-flips :: before=dark after=dark; FAIL theme-toggle-persists :: localStorage mathnet-theme=light data-theme=dark; FAIL light-mode-capture :: theme=dark bg=#030807 cyan=#38E8F0
R35-6 (renderCards calls missing pips fn): CAUGHT (suite exit 1)
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — load-time harness failed: FAIL load-no-console-error :: MATHNET_BOOT failed at step 'render': ReferenceError: evPipsHTMLMissing is not defined; FAIL explore-cards-rendered :: cards=0 expected 42; FAIL explore-pips-real :: pips=0 expected 252 (degraded fallback renders 1 pip per card); FAIL explore-pips-lean :: lean pips=0 expected 42 from PROOFS data
R35-7 (wow knockout targets missing node): CAUGHT (suite exit 1)
    FAIL R27 Cycle 22 live-fix init-order counter/cluster refresh contract — graph_wiring.js not embedded verbatim in shipped HTML (harness would test stale bytes)
    FAIL R34 Theme Increment integrity (Cycle 24 Theme) — wow knockout chip absent ("setKnockout('bezout')")
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — load-time harness failed: FAIL wow-knockout :: banner=hidden=true text="Dependency knockout — recorded-graph impactExit simulation" errors=
R35-9 (remove global :focus-visible outline): CAUGHT (suite exit 1)
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — global :focus-visible outline absent
R35-10 (graph touch-action pan-y -> none): CAUGHT (suite exit 1)
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — graph stage pan-y rule absent: .graph-stage{touch-action:pan-y} (phone scroll starting on the graph would stick)
R35-11 (pad page past weight budget): CAUGHT (suite exit 1)
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — page weight 2633584 exceeds budget 2600000 (visuals must lazy-load, not inflate the single file)
R35-12 (busy-wait 20ms in draw()): CAUGHT (suite exit 1)
    FAIL R27 Cycle 22 live-fix init-order counter/cluster refresh contract — graph_v2.js not embedded verbatim in shipped HTML (harness would test stale bytes)
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — perf frameAvgMs=25.566666666666666ms exceeds budget 16ms
R35-13 (Ask always answers nonsense query): CAUGHT (suite exit 1)
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — load-time harness failed: FAIL ask-answers-from-records :: FTA dependency answer missing record derivation; FAIL ask-link-lands :: no ask-goto chip rendered
R35-14 (break #proof= deep-link route): CAUGHT (suite exit 1)
    FAIL R25 Cycle 21 Part A live-test fix bundle — hash node run failed: oad (node:internal/modules/cjs/loader:261:19)
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — load-time harness failed: FAIL deep-links-land :: hash=#proof=MN-THM-000041 view=detail errors= | hash=#proof=sqrt2 view=detail errors=
R35-15 (explore field filter ignores field): CAUGHT (suite exit 1)
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — load-time harness failed: FAIL explore-field-filter :: field Number theory: cards=42 want=19 filed=false
R35-16 (detail chips all open Cantor): CAUGHT (suite exit 1)
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — load-time harness failed: FAIL every-chip-link-lands :: verified=0 bad=primes->riemann-hypothesis,primes->prime-reciprocals,primes->bertrand,primes->prime-number-theorem
R35-17 (remove boot theme-token assertion): CAUGHT (suite exit 1)
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — boot token assertion condition absent ('cs.getPropertyValue(tok).trim() !== ""')
R35-18 (remove boot failure banner): CAUGHT (suite exit 1)
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — load-time harness failed: FAIL boot-failure-banner :: ok=false banner=missing errors=
R35-19 (reintroduce zoomed touch trap): CAUGHT (suite exit 1)
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — zoomed stage touch-action:none present (phone scroll trap after zoom/focus)
R35-20 (neuter scrollIntent guard): CAUGHT (suite exit 1)
    FAIL R27 Cycle 22 live-fix init-order counter/cluster refresh contract — graph_v2.js not embedded verbatim in shipped HTML (harness would test stale bytes)
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — load-time harness failed: FAIL zoomed-scroll-escape :: zoomed=true verticalDragDraws=5772 horizontalDragDraws=5772 errors=; FAIL move-graph-toggle :: moveOn=true moveVerticalDraws=6072 moveOff=true offVerticalDraws=6072 errors=
R35-21 (disable anchor-aware router): CAUGHT (suite exit 1)
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — anchor-aware hash router absent (element-id hashes would reroute to Universe); load-time harness failed: FAIL anchor-hash-scrolls-not-reroutes :: errors= scrolled=undefined aiActive=false universeActive=true hash=#view=universe; FAIL anchor-hashchange-scrolls :: scrolled=undefined aiActive=false hash=#view=universe
R35-22 (status wraps at phone width): CAUGHT (suite exit 1)
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — sticky-height inputs unparseable: tab=2.5 tabsPad=8.0 stFont=0.78 stPadM=None stPadD=7.0 margM=104 margD=140
R35-23 (light rain alpha back to 0.035): CAUGHT (suite exit 1)
    FAIL R27 Cycle 22 live-fix init-order counter/cluster refresh contract — graph_v2.js not embedded verbatim in shipped HTML (harness would test stale bytes)
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — light rain alpha out of visible band: 0.035
R35-24 (remove showView atmosphere kick): CAUGHT (suite exit 1)
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — showView('universe') atmosphere kick absent; load-time harness failed: FAIL showview-kicks-atmosphere :: pendingRaf right after universe tab click=0
R35-25 (dark --bg swapped to light value): CAUGHT (suite exit 1)
    FAIL R24 light-mode WCAG AA contrast + toggle persistence — badge base dark: 1.80 < 4.5 on #F4F7F6; badge human (HUMAN-DISCOVERED) dark: 1.33 < 4.5 on #F4F7F6; badge machine dark: 1.39 < 4.5 on #F4F7F6; badge ai dark: 1.55 < 4.5 on #F4F7F6; badge pending dark: 2.33 < 4.5 on #F4F7F6; badge repro dark: 1.33 < 4.5 on #F4F7F6
    FAIL R34 Theme Increment integrity (Cycle 24 Theme) — dark token --bg=#F4F7F6 != #030807
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — load-time harness failed: FAIL dark-mode-capture :: theme=dark bg=#F4F7F6 cyan=#38E8F0 phosphor=#34F59A draws 360769->389617 banzai=16
R35 break-proofs: 24/24 caught

```

## R34 regression break-proof output (verbatim)

```
R34-1 (drift dark --cyan token off spec hex): CAUGHT (suite exit 1)
    FAIL R34 Theme Increment integrity (Cycle 24 Theme) — dark token --cyan=#38E8F1 != #38E8F0
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — load-time harness failed: FAIL dark-mode-capture :: theme=dark bg=#030807 cyan=#38E8F1 phosphor=#34F59A draws 360769->389617 banzai=16
R34-2 (add Google Fonts CDN link): CAUGHT (suite exit 1)
    FAIL R34 Theme Increment integrity (Cycle 24 Theme) — external resource '<link href="http' present; external resource 'fonts.googleapis' present; external <link href=http...> present
R34-3 (neuter reduced-motion CSS guard): CAUGHT (suite exit 1)
    FAIL R34 Theme Increment integrity (Cycle 24 Theme) — reduced-motion CSS guard absent
R34-6 (strip wow-landmark chip id): CAUGHT (suite exit 1)
    FAIL R34 Theme Increment integrity (Cycle 24 Theme) — wow landmark chip absent ('id="wow-landmark"')
    FAIL R35 load-time execution guard (Cycle 24 Theme live-check fix) — load-time harness failed: FAIL first-load-controls :: missing: wow-landmark; FAIL wow-landmark :: selectedId=sqrt2 tab=plain errors=
R34-7 (flip one NODES community flag): CAUGHT (suite exit 1)
    FAIL R34 Theme Increment integrity (Cycle 24 Theme) — NODES riemann-hypothesis community flag != model
R34-9 (drift Banzai drop-shadow rule): CAUGHT (suite exit 1)
    FAIL R34 Theme Increment integrity (Cycle 24 Theme) — Banzai drop-shadow cut-out rule absent
R32-SH (reintroduce background:transparent shorthand on .banzai-avatar override): CAUGHT (suite exit 1)
    FAIL R32 Inc 4 honesty fragments + Banzai cut-out (Cycle 24 Inc 4) — .banzai-avatar rule[4] uses background: shorthand (wipes base background-image)
R24-1 (fade light --ink-faint below AA): CAUGHT (suite exit 1)
    FAIL R24 light-mode WCAG AA contrast + toggle persistence — --ink-faint on --bg: 2.36 < 4.5; chip-rel light: 2.26 < 4.5 on #EBF3F4; chip-rel light: 2.09 < 4.5 on #E1EBEC; learn read-aloud light: 2.54 < 4.5 on #FFFFFF; learn read-aloud light: 2.20 < 4.5 on #EAF0EE; learn read-aloud light: 2.36 < 4.5 on #F4F7F6
R24-2 (remove .btn --cyan-soft background): CAUGHT (suite exit 1)
    FAIL R24 light-mode WCAG AA contrast + toggle persistence — .btn var(--cyan-soft) background absent — contrast pair unresolvable
R34-4 (atmoShouldRun ignores stop conditions): CAUGHT (suite exit 1)
    FAIL R27 Cycle 22 live-fix init-order counter/cluster refresh contract — graph_v2.js not embedded verbatim in shipped HTML (harness would test stale bytes)
    FAIL R34 Theme Increment integrity (Cycle 24 Theme) — atmo hidden; atmo defer; atmo reduced-motion
R34-5 (evidenceArcSegments paints L3 as on): CAUGHT (suite exit 1)
    FAIL R27 Cycle 22 live-fix init-order counter/cluster refresh contract — graph_v2.js not embedded verbatim in shipped HTML (harness would test stale bytes)
    FAIL R34 Theme Increment integrity (Cycle 24 Theme) — arc segments established
R34-8 (sanitizePrefs drops level clamp): CAUGHT (suite exit 1)
    FAIL R34 Theme Increment integrity (Cycle 24 Theme) — prefs level clamp
R34-10 (evPipsHTML paints challenged as on): CAUGHT (suite exit 1)
    FAIL R34 Theme Increment integrity (Cycle 24 Theme) — pips warn count
R34-11 (RAIN_SYMBOLS drifts off glossary set): CAUGHT (suite exit 1)
    FAIL R27 Cycle 22 live-fix init-order counter/cluster refresh contract — graph_v2.js not embedded verbatim in shipped HTML (harness would test stale bytes)
    FAIL R34 Theme Increment integrity (Cycle 24 Theme) — rain symbols != glossary set
Theme break-proofs: 14/14 caught

```

## PRE-FLIGHT output (verbatim)

```
PASS T4a no duplicate IDs — 534 ids, 534 unique
PASS T4b every MN- reference resolves — missing: []
PASS T4c no duplicate contributor names — 57 contributors, names unique
PASS T1 every edge has a resolvable source — 104 edges, 0 without a source
PASS T2 at least one theorem→theorem edge — 48 found: ['MN-DEP-000008', 'MN-DEP-000011', 'MN-DEP-000012', 'MN-DEP-000013', 'MN-DEP-000015', 'MN-DEP-000028', 'MN-DEP-000029', 'MN-DEP-000030', 'MN-DEP-000031', 'MN-DEP-000033', 'MN-DEP-000034', 'MN-DEP-000036', 'MN-DEP-000041', 'MN-DEP-000045', 'MN-DEP-000047', 'MN-DEP-000048', 'MN-DEP-000050', 'MN-DEP-000051', 'MN-DEP-000052', 'MN-DEP-000053', 'MN-DEP-000054', 'MN-DEP-000055', 'MN-DEP-000056', 'MN-DEP-000060', 'MN-DEP-000061', 'MN-DEP-000062', 'MN-DEP-000064', 'MN-DEP-000065', 'MN-DEP-000067', 'MN-DEP-000069', 'MN-DEP-000070', 'MN-DEP-000073', 'MN-DEP-000076', 'MN-DEP-000079', 'MN-DEP-000082', 'MN-DEP-000083', 'MN-DEP-000087', 'MN-DEP-000088', 'MN-DEP-000090', 'MN-DEP-000092', 'MN-DEP-000093', 'MN-DEP-000094', 'MN-DEP-000096', 'MN-DEP-000097', 'MN-DEP-000098', 'MN-DEP-000101', 'MN-DEP-000102', 'MN-DEP-000103']
PASS T3 two-source rule MN-THM-000001 (PROVED) — 5 independent parties: ['Euclid / Heath-Joyce edition', 'Euler / St. Petersburg Academy', 'Fürstenberg / American Mathematical Monthly', 'Mathlib community', 'ProofWiki community']
PASS T3 two-source rule MN-THM-000002 (PROVED) — 5 independent parties: ['Aristotle / Jenkinson translation', 'Aristotle / Loeb-Thomas edition', 'Corry / Tel Aviv University', 'Euclidean tradition / Heiberg edition', 'Mathlib community']
PASS T3 two-source rule MN-THM-000003 (PROVED) — 4 independent parties: ['Mathlib community', 'OpenStax / Strang & Herman', 'Oscar Levin / OpenMathBooks', 'UT Austin course text']
PASS T3 two-source rule MN-THM-000004 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Mathlib community', 'Todhunter edition (independent edition from Heath-Joyce)']
PASS T3 two-source rule MN-THM-000005 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Gauss', 'Mathlib community']
PASS T3 two-source rule MN-THM-000006 (PROVED) — 4 independent parties: ['Euclid / Heath-Joyce edition', 'Euclid / Heath-Perseus edition', 'Mathlib community', 'ProofWiki community']
PASS T3 two-source rule MN-THM-000007 (PROVED) — 4 independent parties: ['Mathlib community', 'ProofWiki community', 'University of Southampton (course material)', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000008 (PROVED) — 4 independent parties: ['Keith Conrad, University of Connecticut (course material)', 'Mathlib community', 'ProofWiki community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000009 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000010 (PROVED) — 3 independent parties: ['Euclid / Heath-Joyce edition', 'Mathlib community', 'OpenStax / Strang & Herman']
PASS T3 two-source rule MN-THM-000011 (PROVED) — 3 independent parties: ['Mathlib community', 'University of Louisiana / Ilioaea', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000012 (PROVED) — 3 independent parties: ['Mathlib community', 'OpenStax', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000013 (PROVED) — 4 independent parties: ['Georg Cantor / Jahresbericht DMV', 'Mathlib community', 'NYU / Cian Dorr', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000014 (PROVED) — 4 independent parties: ['Mathlib community', 'OpenStax', 'Wikipedia community', 'Wolfram MathWorld / Eric W. Weisstein']
PASS T3 two-source rule MN-THM-000015 (PROVED) — 3 independent parties: ['Brilliant', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000016 (PROVED) — 4 independent parties: ['Bernard Bolzano / DML-CZ (Czech Digital Mathematics Library)', 'Mathlib community', 'UCLA (MATH 131BH course notes)', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000017 (PROVED) — 3 independent parties: ['LibreTexts / Poritz', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000018 (PROVED) — 3 independent parties: ['Brilliant', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000019 (PROVED) — 3 independent parties: ['Keith Conrad, University of Connecticut (course material)', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000020 (PROVED) — 4 independent parties: ['Encyclopaedia Britannica', 'Mathlib community', 'OpenStax', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000021 (PROVED) — 4 independent parties: ['LibreTexts / Baraniuk (Rice University)', 'MIT OpenCourseWare', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000022 (PROVED) — 3 independent parties: ['Brilliant', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000023 (PROVED) — 3 independent parties: ['Andrew Lutz / University of Oklahoma', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000024 (PROVED) — 3 independent parties: ['LibreTexts / Dumas & McCarthy', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000025 (PROVED) — 3 independent parties: ['LibreTexts / Zakon', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000026 (PROVED) — 3 independent parties: ['LibreTexts / Boman & Rogers', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000027 (PROVED) — 4 independent parties: ['ChiliMath', 'Khan Academy', 'Mathlib community', 'Mizar Mathematical Library']
PASS T3 two-source rule MN-THM-000028 (PROVED) — 3 independent parties: ['Mathlib community', 'OpenStax / Strang & Herman', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000029 (PROVED) — 3 independent parties: ['Mathlib community', 'OpenStax / Strang & Herman', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000030 (PROVED) — 3 independent parties: ['Mathlib community', 'OpenStax / Strang & Herman', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000031 (PROVED) — 4 independent parties: ['LibreTexts / Hutchinson', 'Mathlib community', 'University of Massachusetts Boston', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000032 (PROVED) — 9 independent parties: ['Andrew Sutherland (MIT)', 'Andrew Sutherland (schoenfeld-rh-lean)', 'Lean FRO + Mathlib Initiative', 'Levent Alpöge (Anthropic)', 'Lowell Schoenfeld (Mathematics of Computation)', 'Luke Sernau / Anthropic (grh-lean)', 'Mathlib community', 'Wikipedia community', 'kimihiro64 (Robin1984 formalisation)']
PASS T3 two-source rule MN-THM-000033 (PROVED) — 5 independent parties: ['Anthropic', 'Kevin Buzzard / Imperial College London', 'Mathlib community', 'Papex', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000034 (PROVED) — 6 independent parties: ['Bruce Kleiner & John Lott (Geometry & Topology)', 'Deep Bhattacharjee', 'FrenzyMath', 'Mathlib community', 'Qin–Liao–Khaitan–Chow (Cornell/UCSD/Princeton PLI)', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000035 (PROVED) — 3 independent parties: ['Kent State University', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000036 (PROVED) — 3 independent parties: ['Mathlib community', 'University of Manchester', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000037 (PROVED) — 3 independent parties: ['Hassler–Hosseinkouchack (arXiv)', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000038 (PROVED) — 3 independent parties: ['Mathlib community', 'University of Connecticut', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000039 (PROVED) — 3 independent parties: ['Broadbent et al. (arXiv)', 'Mathlib community', 'Nonagon Ex Libris']
PASS T3 two-source rule MN-THM-000040 (PROVED) — 3 independent parties: ['Mathlib community', 'University of Montréal', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000041 (PROVED) — 3 independent parties: ['MIT (18.785 Number Theory I)', 'Mathlib community', 'Wikipedia community']
PASS T3 two-source rule MN-THM-000042 (PROVED) — 3 independent parties: ['MIT (18.785 Number Theory I)', 'Mathlib community', 'Wikipedia community']
PASS T5a MN-THM-000001 has exactly one main proof — 1 main, 4 total
PASS T5b MN-PRF-000001 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000002 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000003 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000004 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000002 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000005 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000006 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000003 has exactly one main proof — 1 main, 3 total
PASS T5b MN-PRF-000007 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000008 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000009 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000004 has exactly one main proof — 1 main, 3 total
PASS T5b MN-PRF-000010 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000011 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000012 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000005 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000013 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000006 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000014 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000007 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000015 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000008 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000016 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000009 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000017 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000010 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000018 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000011 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000019 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000012 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000020 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000022 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000013 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000021 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000014 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000023 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000024 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000015 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000025 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000026 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000016 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000027 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000028 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000017 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000029 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000030 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000018 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000031 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000032 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000019 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000033 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000034 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000020 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000035 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000036 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000021 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000037 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000038 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000022 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000039 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000040 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000023 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000041 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000042 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000024 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000043 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000044 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000025 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000045 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000046 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000026 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000047 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000048 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000027 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000049 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000050 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000028 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000051 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000052 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000029 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000053 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000054 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000030 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000055 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000056 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000031 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000057 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000058 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000032 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000059 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000033 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000060 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000034 has exactly one main proof — 1 main, 1 total
PASS T5b MN-PRF-000061 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000035 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000062 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000063 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000036 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000064 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000065 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000037 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000066 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000067 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000038 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000068 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000069 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000039 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000070 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000071 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000040 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000072 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000073 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000041 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000074 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000075 has own ancestry + 5 evidence dims
PASS T5a MN-THM-000042 has exactly one main proof — 1 main, 2 total
PASS T5b MN-PRF-000076 has own ancestry + 5 evidence dims
PASS T5b MN-PRF-000077 has own ancestry + 5 evidence dims
PASS T5c no orphan proofs — orphans: []
PASS T6a MN-PRF-000001 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000001 (formal_proof_id=MN-FML-000001, expected one of ['MN-FML-000001'])
PASS T6a MN-PRF-000005 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000002 (formal_proof_id=MN-FML-000002, expected one of ['MN-FML-000002'])
PASS T6a MN-PRF-000007 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000003 (formal_proof_id=MN-FML-000003, expected one of ['MN-FML-000003'])
PASS T6a MN-PRF-000010 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000004 (formal_proof_id=MN-FML-000004, expected one of ['MN-FML-000004', 'MN-FML-000005'])
PASS T6a MN-PRF-000013 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000007 (formal_proof_id=MN-FML-000006, expected one of ['MN-FML-000006'])
PASS T6a MN-PRF-000014 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000008 (formal_proof_id=MN-FML-000007, expected one of ['MN-FML-000007'])
PASS T6a MN-PRF-000015 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000009 (formal_proof_id=MN-FML-000008, expected one of ['MN-FML-000008'])
PASS T6a MN-PRF-000016 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000010 (formal_proof_id=MN-FML-000009, expected one of ['MN-FML-000009'])
PASS T6a MN-PRF-000017 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000011 (formal_proof_id=MN-FML-000010, expected one of ['MN-FML-000010'])
PASS T6a MN-PRF-000018 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000012 (formal_proof_id=MN-FML-000011, expected one of ['MN-FML-000011'])
PASS T6a MN-PRF-000019 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000013 (formal_proof_id=MN-FML-000012, expected one of ['MN-FML-000012'])
PASS T6a MN-PRF-000020 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000014 (formal_proof_id=MN-FML-000013, expected one of ['MN-FML-000013'])
PASS T6a MN-PRF-000021 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000015 (formal_proof_id=MN-FML-000014, expected one of ['MN-FML-000014'])
PASS T6a MN-PRF-000023 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000016 (formal_proof_id=MN-FML-000015, expected one of ['MN-FML-000015'])
PASS T6a MN-PRF-000025 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000017 (formal_proof_id=MN-FML-000016, expected one of ['MN-FML-000016'])
PASS T6a MN-PRF-000027 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000018 (formal_proof_id=MN-FML-000017, expected one of ['MN-FML-000017'])
PASS T6a MN-PRF-000029 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000019 (formal_proof_id=MN-FML-000018, expected one of ['MN-FML-000018'])
PASS T6a MN-PRF-000031 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000020 (formal_proof_id=MN-FML-000019, expected one of ['MN-FML-000019'])
PASS T6a MN-PRF-000033 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000021 (formal_proof_id=MN-FML-000020, expected one of ['MN-FML-000020'])
PASS T6a MN-PRF-000035 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000022 (formal_proof_id=MN-FML-000021, expected one of ['MN-FML-000021', 'MN-FML-000022'])
PASS T6a MN-PRF-000037 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000024 (formal_proof_id=MN-FML-000023, expected one of ['MN-FML-000023'])
PASS T6a MN-PRF-000039 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000025 (formal_proof_id=MN-FML-000024, expected one of ['MN-FML-000024', 'MN-FML-000025'])
PASS T6a MN-PRF-000041 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000027 (formal_proof_id=MN-FML-000026, expected one of ['MN-FML-000026', 'MN-FML-000027'])
PASS T6a MN-PRF-000043 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000029 (formal_proof_id=MN-FML-000028, expected one of ['MN-FML-000028'])
PASS T6a MN-PRF-000045 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000030 (formal_proof_id=MN-FML-000029, expected one of ['MN-FML-000029'])
PASS T6a MN-PRF-000047 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000031 (formal_proof_id=MN-FML-000030, expected one of ['MN-FML-000030'])
PASS T6a MN-PRF-000049 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000032 (formal_proof_id=MN-FML-000031, expected one of ['MN-FML-000031', 'MN-FML-000032'])
PASS T6a MN-PRF-000051 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000034 (formal_proof_id=MN-FML-000033, expected one of ['MN-FML-000033', 'MN-FML-000034'])
PASS T6a MN-PRF-000053 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000036 (formal_proof_id=MN-FML-000035, expected one of ['MN-FML-000035', 'MN-FML-000036'])
PASS T6a MN-PRF-000055 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000038 (formal_proof_id=MN-FML-000037, expected one of ['MN-FML-000037', 'MN-FML-000038'])
PASS T6a MN-PRF-000057 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000040 (formal_proof_id=MN-FML-000039, expected one of ['MN-FML-000039', 'MN-FML-000040'])
PASS T6a MN-PRF-000059 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000042 (formal_proof_id=MN-FML-000041, expected one of ['MN-FML-000041'])
PASS T6a MN-PRF-000060 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000043 (formal_proof_id=MN-FML-000042, expected one of ['MN-FML-000042'])
PASS T6a MN-PRF-000061 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000044 (formal_proof_id=MN-FML-000043, expected one of ['MN-FML-000043'])
PASS T6a MN-PRF-000062 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000045 (formal_proof_id=MN-FML-000044, expected one of ['MN-FML-000044', 'MN-FML-000045'])
PASS T6a MN-PRF-000064 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000047 (formal_proof_id=MN-FML-000046, expected one of ['MN-FML-000046'])
PASS T6a MN-PRF-000066 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000048 (formal_proof_id=MN-FML-000047, expected one of ['MN-FML-000047'])
PASS T6a MN-PRF-000068 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000049 (formal_proof_id=MN-FML-000048, expected one of ['MN-FML-000048'])
PASS T6a MN-PRF-000070 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000050 (formal_proof_id=MN-FML-000049, expected one of ['MN-FML-000049', 'MN-FML-000050', 'MN-FML-000051', 'MN-FML-000052'])
PASS T6a MN-PRF-000072 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000054 (formal_proof_id=MN-FML-000053, expected one of ['MN-FML-000053'])
PASS T6a MN-PRF-000074 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000055 (formal_proof_id=MN-FML-000054, expected one of ['MN-FML-000054', 'MN-FML-000055', 'MN-FML-000056'])
PASS T6a MN-PRF-000076 dim3 present has a successful run for its own formalisation, standard axioms — run MN-VRF-000058 (formal_proof_id=MN-FML-000057, expected one of ['MN-FML-000057', 'MN-FML-000058'])
PASS T6b MN-FML-000001 (proof MN-PRF-000001) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000002 (proof MN-PRF-000005) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000003 (proof MN-PRF-000007) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000004 (proof MN-PRF-000010) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000005 (proof MN-PRF-000010) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000006 (proof MN-PRF-000013) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000007 (proof MN-PRF-000014) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000008 (proof MN-PRF-000015) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000009 (proof MN-PRF-000016) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000010 (proof MN-PRF-000017) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000011 (proof MN-PRF-000018) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000012 (proof MN-PRF-000019) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000013 (proof MN-PRF-000020) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000014 (proof MN-PRF-000021) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000015 (proof MN-PRF-000023) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000016 (proof MN-PRF-000025) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000017 (proof MN-PRF-000027) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000018 (proof MN-PRF-000029) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000019 (proof MN-PRF-000031) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000020 (proof MN-PRF-000033) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000021 (proof MN-PRF-000035) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000022 (proof MN-PRF-000035) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000023 (proof MN-PRF-000037) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000024 (proof MN-PRF-000039) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000025 (proof MN-PRF-000039) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000026 (proof MN-PRF-000041) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000027 (proof MN-PRF-000041) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000028 (proof MN-PRF-000043) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000029 (proof MN-PRF-000045) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000030 (proof MN-PRF-000047) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000031 (proof MN-PRF-000049) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000032 (proof MN-PRF-000049) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000033 (proof MN-PRF-000051) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000034 (proof MN-PRF-000051) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000035 (proof MN-PRF-000053) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000036 (proof MN-PRF-000053) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000037 (proof MN-PRF-000055) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000038 (proof MN-PRF-000055) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000039 (proof MN-PRF-000057) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000040 (proof MN-PRF-000057) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000041 (proof MN-PRF-000059) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000042 (proof MN-PRF-000060) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000043 (proof MN-PRF-000061) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000044 (proof MN-PRF-000062) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000045 (proof MN-PRF-000062) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000046 (proof MN-PRF-000064) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000047 (proof MN-PRF-000066) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000048 (proof MN-PRF-000068) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000049 (proof MN-PRF-000070) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000050 (proof MN-PRF-000070) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000051 (proof MN-PRF-000070) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000052 (proof MN-PRF-000070) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000053 (proof MN-PRF-000072) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000054 (proof MN-PRF-000074) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000055 (proof MN-PRF-000074) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000056 (proof MN-PRF-000074) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000057 (proof MN-PRF-000076) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T6b MN-FML-000058 (proof MN-PRF-000076) verified, standard axioms — status=verified latest=PASS dim3=present
PASS T7 no NQE / Theorem 8.7 as content — scope_note exclusion mention only
PASS T7b no theorem/proof record for NQE
PASS T8 AI-discovery claims require human review or community certification — bad: []
PASS T9a every status_source of MN-THM-000001 actually supports it — 5 sources all support MN-THM-000001
PASS T9a every status_source of MN-THM-000002 actually supports it — 5 sources all support MN-THM-000002
PASS T9a every status_source of MN-THM-000003 actually supports it — 4 sources all support MN-THM-000003
PASS T9a every status_source of MN-THM-000004 actually supports it — 5 sources all support MN-THM-000004
PASS T9a every status_source of MN-THM-000005 actually supports it — 4 sources all support MN-THM-000005
PASS T9a every status_source of MN-THM-000006 actually supports it — 4 sources all support MN-THM-000006
PASS T9a every status_source of MN-THM-000007 actually supports it — 4 sources all support MN-THM-000007
PASS T9a every status_source of MN-THM-000008 actually supports it — 4 sources all support MN-THM-000008
PASS T9a every status_source of MN-THM-000009 actually supports it — 3 sources all support MN-THM-000009
PASS T9a every status_source of MN-THM-000010 actually supports it — 3 sources all support MN-THM-000010
PASS T9a every status_source of MN-THM-000011 actually supports it — 3 sources all support MN-THM-000011
PASS T9a every status_source of MN-THM-000012 actually supports it — 3 sources all support MN-THM-000012
PASS T9a every status_source of MN-THM-000013 actually supports it — 4 sources all support MN-THM-000013
PASS T9a every status_source of MN-THM-000014 actually supports it — 4 sources all support MN-THM-000014
PASS T9a every status_source of MN-THM-000015 actually supports it — 3 sources all support MN-THM-000015
PASS T9a every status_source of MN-THM-000016 actually supports it — 4 sources all support MN-THM-000016
PASS T9a every status_source of MN-THM-000017 actually supports it — 3 sources all support MN-THM-000017
PASS T9a every status_source of MN-THM-000018 actually supports it — 3 sources all support MN-THM-000018
PASS T9a every status_source of MN-THM-000019 actually supports it — 3 sources all support MN-THM-000019
PASS T9a every status_source of MN-THM-000020 actually supports it — 4 sources all support MN-THM-000020
PASS T9a every status_source of MN-THM-000021 actually supports it — 4 sources all support MN-THM-000021
PASS T9a every status_source of MN-THM-000022 actually supports it — 3 sources all support MN-THM-000022
PASS T9a every status_source of MN-THM-000023 actually supports it — 3 sources all support MN-THM-000023
PASS T9a every status_source of MN-THM-000024 actually supports it — 3 sources all support MN-THM-000024
PASS T9a every status_source of MN-THM-000025 actually supports it — 3 sources all support MN-THM-000025
PASS T9a every status_source of MN-THM-000026 actually supports it — 3 sources all support MN-THM-000026
PASS T9a every status_source of MN-THM-000027 actually supports it — 4 sources all support MN-THM-000027
PASS T9a every status_source of MN-THM-000028 actually supports it — 3 sources all support MN-THM-000028
PASS T9a every status_source of MN-THM-000029 actually supports it — 3 sources all support MN-THM-000029
PASS T9a every status_source of MN-THM-000030 actually supports it — 3 sources all support MN-THM-000030
PASS T9a every status_source of MN-THM-000031 actually supports it — 4 sources all support MN-THM-000031
PASS T9a every status_source of MN-THM-000032 actually supports it — 10 sources all support MN-THM-000032
PASS T9a every status_source of MN-THM-000033 actually supports it — 7 sources all support MN-THM-000033
PASS T9a every status_source of MN-THM-000034 actually supports it — 8 sources all support MN-THM-000034
PASS T9a every status_source of MN-THM-000035 actually supports it — 3 sources all support MN-THM-000035
PASS T9a every status_source of MN-THM-000036 actually supports it — 3 sources all support MN-THM-000036
PASS T9a every status_source of MN-THM-000037 actually supports it — 3 sources all support MN-THM-000037
PASS T9a every status_source of MN-THM-000038 actually supports it — 3 sources all support MN-THM-000038
PASS T9a every status_source of MN-THM-000039 actually supports it — 3 sources all support MN-THM-000039
PASS T9a every status_source of MN-THM-000040 actually supports it — 3 sources all support MN-THM-000040
PASS T9a every status_source of MN-THM-000041 actually supports it — 3 sources all support MN-THM-000041
PASS T9a every status_source of MN-THM-000042 actually supports it — 3 sources all support MN-THM-000042
PASS T9a2 source MN-SRC-000001 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000002 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000003 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000004 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000005 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000006 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000007 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000008 supports_theorems reciprocated by each theorem's status_sources — 42 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000009 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000010 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000011 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000012 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000013 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000014 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000015 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000016 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000017 supports_theorems reciprocated by each theorem's status_sources — 2 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000018 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000019 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000020 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000021 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000022 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000023 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000024 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000025 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000026 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000027 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000028 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000029 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000030 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000031 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000032 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000033 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000034 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000035 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000036 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000037 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000038 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000039 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000040 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000041 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000042 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000043 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000044 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000045 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000046 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000047 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000048 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000049 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000050 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000051 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000052 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000053 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000054 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000055 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000056 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000057 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000058 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000059 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000060 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000061 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000062 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000063 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000064 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000065 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000066 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000067 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000068 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000069 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000070 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000071 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000072 supports_theorems reciprocated by each theorem's status_sources — 2 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000073 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000074 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000075 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000076 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000077 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000078 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000079 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000080 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000081 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000082 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000083 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000084 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000085 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000086 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000087 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000088 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000089 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000090 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000091 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000092 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000093 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000094 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000095 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000096 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000097 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000098 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000099 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000100 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000101 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000102 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000103 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000104 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000105 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000106 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000107 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000108 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000109 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000110 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000111 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000112 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000113 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000114 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000115 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000116 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000117 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9b verified formal proof MN-FML-000001 has a passing MN-VRF — logs=['MN-VRF-000001'] latest=success
PASS T9b verified formal proof MN-FML-000002 has a passing MN-VRF — logs=['MN-VRF-000002'] latest=success
PASS T9b verified formal proof MN-FML-000003 has a passing MN-VRF — logs=['MN-VRF-000003'] latest=success
PASS T9b verified formal proof MN-FML-000004 has a passing MN-VRF — logs=['MN-VRF-000004'] latest=success
PASS T9b verified formal proof MN-FML-000005 has a passing MN-VRF — logs=['MN-VRF-000005'] latest=success
PASS T9b verified formal proof MN-FML-000006 has a passing MN-VRF — logs=['MN-VRF-000007'] latest=success
PASS T9b verified formal proof MN-FML-000007 has a passing MN-VRF — logs=['MN-VRF-000008'] latest=success
PASS T9b verified formal proof MN-FML-000008 has a passing MN-VRF — logs=['MN-VRF-000009'] latest=success
PASS T9b verified formal proof MN-FML-000009 has a passing MN-VRF — logs=['MN-VRF-000010'] latest=success
PASS T9b verified formal proof MN-FML-000010 has a passing MN-VRF — logs=['MN-VRF-000011'] latest=success
PASS T9b verified formal proof MN-FML-000011 has a passing MN-VRF — logs=['MN-VRF-000012'] latest=success
PASS T9b verified formal proof MN-FML-000012 has a passing MN-VRF — logs=['MN-VRF-000013'] latest=success
PASS T9b verified formal proof MN-FML-000013 has a passing MN-VRF — logs=['MN-VRF-000014'] latest=success
PASS T9b verified formal proof MN-FML-000014 has a passing MN-VRF — logs=['MN-VRF-000015'] latest=success
PASS T9b verified formal proof MN-FML-000015 has a passing MN-VRF — logs=['MN-VRF-000016'] latest=success
PASS T9b verified formal proof MN-FML-000016 has a passing MN-VRF — logs=['MN-VRF-000017'] latest=success
PASS T9b verified formal proof MN-FML-000017 has a passing MN-VRF — logs=['MN-VRF-000018'] latest=success
PASS T9b verified formal proof MN-FML-000018 has a passing MN-VRF — logs=['MN-VRF-000019'] latest=success
PASS T9b verified formal proof MN-FML-000019 has a passing MN-VRF — logs=['MN-VRF-000020'] latest=success
PASS T9b verified formal proof MN-FML-000020 has a passing MN-VRF — logs=['MN-VRF-000021'] latest=success
PASS T9b verified formal proof MN-FML-000021 has a passing MN-VRF — logs=['MN-VRF-000022'] latest=success
PASS T9b verified formal proof MN-FML-000022 has a passing MN-VRF — logs=['MN-VRF-000023'] latest=success
PASS T9b verified formal proof MN-FML-000023 has a passing MN-VRF — logs=['MN-VRF-000024'] latest=success
PASS T9b verified formal proof MN-FML-000024 has a passing MN-VRF — logs=['MN-VRF-000025'] latest=success
PASS T9b verified formal proof MN-FML-000025 has a passing MN-VRF — logs=['MN-VRF-000026'] latest=success
PASS T9b verified formal proof MN-FML-000026 has a passing MN-VRF — logs=['MN-VRF-000027'] latest=success
PASS T9b verified formal proof MN-FML-000027 has a passing MN-VRF — logs=['MN-VRF-000028'] latest=success
PASS T9b verified formal proof MN-FML-000028 has a passing MN-VRF — logs=['MN-VRF-000029'] latest=success
PASS T9b verified formal proof MN-FML-000029 has a passing MN-VRF — logs=['MN-VRF-000030'] latest=success
PASS T9b verified formal proof MN-FML-000030 has a passing MN-VRF — logs=['MN-VRF-000031'] latest=success
PASS T9b verified formal proof MN-FML-000031 has a passing MN-VRF — logs=['MN-VRF-000032'] latest=success
PASS T9b verified formal proof MN-FML-000032 has a passing MN-VRF — logs=['MN-VRF-000033'] latest=success
PASS T9b verified formal proof MN-FML-000033 has a passing MN-VRF — logs=['MN-VRF-000034'] latest=success
PASS T9b verified formal proof MN-FML-000034 has a passing MN-VRF — logs=['MN-VRF-000035'] latest=success
PASS T9b verified formal proof MN-FML-000035 has a passing MN-VRF — logs=['MN-VRF-000036'] latest=success
PASS T9b verified formal proof MN-FML-000036 has a passing MN-VRF — logs=['MN-VRF-000037'] latest=success
PASS T9b verified formal proof MN-FML-000037 has a passing MN-VRF — logs=['MN-VRF-000038'] latest=success
PASS T9b verified formal proof MN-FML-000038 has a passing MN-VRF — logs=['MN-VRF-000039'] latest=success
PASS T9b verified formal proof MN-FML-000039 has a passing MN-VRF — logs=['MN-VRF-000040'] latest=success
PASS T9b verified formal proof MN-FML-000040 has a passing MN-VRF — logs=['MN-VRF-000041'] latest=success
PASS T9b verified formal proof MN-FML-000041 has a passing MN-VRF — logs=['MN-VRF-000042'] latest=success
PASS T9b verified formal proof MN-FML-000042 has a passing MN-VRF — logs=['MN-VRF-000043'] latest=success
PASS T9b verified formal proof MN-FML-000043 has a passing MN-VRF — logs=['MN-VRF-000044'] latest=success
PASS T9b verified formal proof MN-FML-000044 has a passing MN-VRF — logs=['MN-VRF-000045'] latest=success
PASS T9b verified formal proof MN-FML-000045 has a passing MN-VRF — logs=['MN-VRF-000046'] latest=success
PASS T9b verified formal proof MN-FML-000046 has a passing MN-VRF — logs=['MN-VRF-000047'] latest=success
PASS T9b verified formal proof MN-FML-000047 has a passing MN-VRF — logs=['MN-VRF-000048'] latest=success
PASS T9b verified formal proof MN-FML-000048 has a passing MN-VRF — logs=['MN-VRF-000049'] latest=success
PASS T9b verified formal proof MN-FML-000049 has a passing MN-VRF — logs=['MN-VRF-000050'] latest=success
PASS T9b verified formal proof MN-FML-000050 has a passing MN-VRF — logs=['MN-VRF-000051'] latest=success
PASS T9b verified formal proof MN-FML-000051 has a passing MN-VRF — logs=['MN-VRF-000052'] latest=success
PASS T9b verified formal proof MN-FML-000052 has a passing MN-VRF — logs=['MN-VRF-000053'] latest=success
PASS T9b verified formal proof MN-FML-000053 has a passing MN-VRF — logs=['MN-VRF-000054'] latest=success
PASS T9b verified formal proof MN-FML-000054 has a passing MN-VRF — logs=['MN-VRF-000055'] latest=success
PASS T9b verified formal proof MN-FML-000055 has a passing MN-VRF — logs=['MN-VRF-000056'] latest=success
PASS T9b verified formal proof MN-FML-000056 has a passing MN-VRF — logs=['MN-VRF-000057'] latest=success
PASS T9b verified formal proof MN-FML-000057 has a passing MN-VRF — logs=['MN-VRF-000058'] latest=success
PASS T9b verified formal proof MN-FML-000058 has a passing MN-VRF — logs=['MN-VRF-000059'] latest=success
PASS T9c MN-PRF-000001 formalisation belongs to this proof — formal proof MN-FML-000001 proof_id=MN-PRF-000001
PASS T9c MN-PRF-000005 formalisation belongs to this proof — formal proof MN-FML-000002 proof_id=MN-PRF-000005
PASS T9c MN-PRF-000007 formalisation belongs to this proof — formal proof MN-FML-000003 proof_id=MN-PRF-000007
PASS T9c MN-PRF-000010 formalisation belongs to this proof — formal proof MN-FML-000004 proof_id=MN-PRF-000010
PASS T9c MN-PRF-000013 formalisation belongs to this proof — formal proof MN-FML-000006 proof_id=MN-PRF-000013
PASS T9c MN-PRF-000014 formalisation belongs to this proof — formal proof MN-FML-000007 proof_id=MN-PRF-000014
PASS T9c MN-PRF-000015 formalisation belongs to this proof — formal proof MN-FML-000008 proof_id=MN-PRF-000015
PASS T9c MN-PRF-000016 formalisation belongs to this proof — formal proof MN-FML-000009 proof_id=MN-PRF-000016
PASS T9c MN-PRF-000017 formalisation belongs to this proof — formal proof MN-FML-000010 proof_id=MN-PRF-000017
PASS T9c MN-PRF-000018 formalisation belongs to this proof — formal proof MN-FML-000011 proof_id=MN-PRF-000018
PASS T9c MN-PRF-000019 formalisation belongs to this proof — formal proof MN-FML-000012 proof_id=MN-PRF-000019
PASS T9c MN-PRF-000020 formalisation belongs to this proof — formal proof MN-FML-000013 proof_id=MN-PRF-000020
PASS T9c MN-PRF-000021 formalisation belongs to this proof — formal proof MN-FML-000014 proof_id=MN-PRF-000021
PASS T9c MN-PRF-000023 formalisation belongs to this proof — formal proof MN-FML-000015 proof_id=MN-PRF-000023
PASS T9c MN-PRF-000025 formalisation belongs to this proof — formal proof MN-FML-000016 proof_id=MN-PRF-000025
PASS T9c MN-PRF-000027 formalisation belongs to this proof — formal proof MN-FML-000017 proof_id=MN-PRF-000027
PASS T9c MN-PRF-000029 formalisation belongs to this proof — formal proof MN-FML-000018 proof_id=MN-PRF-000029
PASS T9c MN-PRF-000031 formalisation belongs to this proof — formal proof MN-FML-000019 proof_id=MN-PRF-000031
PASS T9c MN-PRF-000033 formalisation belongs to this proof — formal proof MN-FML-000020 proof_id=MN-PRF-000033
PASS T9c MN-PRF-000035 formalisation belongs to this proof — formal proof MN-FML-000021 proof_id=MN-PRF-000035
PASS T9c MN-PRF-000037 formalisation belongs to this proof — formal proof MN-FML-000023 proof_id=MN-PRF-000037
PASS T9c MN-PRF-000039 formalisation belongs to this proof — formal proof MN-FML-000024 proof_id=MN-PRF-000039
PASS T9c MN-PRF-000041 formalisation belongs to this proof — formal proof MN-FML-000026 proof_id=MN-PRF-000041
PASS T9c MN-PRF-000043 formalisation belongs to this proof — formal proof MN-FML-000028 proof_id=MN-PRF-000043
PASS T9c MN-PRF-000045 formalisation belongs to this proof — formal proof MN-FML-000029 proof_id=MN-PRF-000045
PASS T9c MN-PRF-000047 formalisation belongs to this proof — formal proof MN-FML-000030 proof_id=MN-PRF-000047
PASS T9c MN-PRF-000049 formalisation belongs to this proof — formal proof MN-FML-000031 proof_id=MN-PRF-000049
PASS T9c MN-PRF-000051 formalisation belongs to this proof — formal proof MN-FML-000033 proof_id=MN-PRF-000051
PASS T9c MN-PRF-000053 formalisation belongs to this proof — formal proof MN-FML-000035 proof_id=MN-PRF-000053
PASS T9c MN-PRF-000055 formalisation belongs to this proof — formal proof MN-FML-000037 proof_id=MN-PRF-000055
PASS T9c MN-PRF-000057 formalisation belongs to this proof — formal proof MN-FML-000039 proof_id=MN-PRF-000057
PASS T9c MN-PRF-000059 formalisation belongs to this proof — formal proof MN-FML-000041 proof_id=MN-PRF-000059
PASS T9c MN-PRF-000060 formalisation belongs to this proof — formal proof MN-FML-000042 proof_id=MN-PRF-000060
PASS T9c MN-PRF-000061 formalisation belongs to this proof — formal proof MN-FML-000043 proof_id=MN-PRF-000061
PASS T9c MN-PRF-000062 formalisation belongs to this proof — formal proof MN-FML-000044 proof_id=MN-PRF-000062
PASS T9c MN-PRF-000064 formalisation belongs to this proof — formal proof MN-FML-000046 proof_id=MN-PRF-000064
PASS T9c MN-PRF-000066 formalisation belongs to this proof — formal proof MN-FML-000047 proof_id=MN-PRF-000066
PASS T9c MN-PRF-000068 formalisation belongs to this proof — formal proof MN-FML-000048 proof_id=MN-PRF-000068
PASS T9c MN-PRF-000070 formalisation belongs to this proof — formal proof MN-FML-000049 proof_id=MN-PRF-000070
PASS T9c MN-PRF-000072 formalisation belongs to this proof — formal proof MN-FML-000053 proof_id=MN-PRF-000072
PASS T9c MN-PRF-000074 formalisation belongs to this proof — formal proof MN-FML-000054 proof_id=MN-PRF-000074
PASS T9c MN-PRF-000076 formalisation belongs to this proof — formal proof MN-FML-000057 proof_id=MN-PRF-000076
PASS T10a manifest count matches theorems — manifest=42 actual=42
PASS T10b theorems ids contiguous from 1 (deletion breaks this) — ids=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034', 'MN-THM-000035', 'MN-THM-000036', 'MN-THM-000037', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042']
PASS T10a manifest count matches proofs — manifest=77 actual=77
PASS T10b proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-PRF-000001', 'MN-PRF-000002', 'MN-PRF-000003', 'MN-PRF-000004', 'MN-PRF-000005', 'MN-PRF-000006', 'MN-PRF-000007', 'MN-PRF-000008', 'MN-PRF-000009', 'MN-PRF-000010', 'MN-PRF-000011', 'MN-PRF-000012', 'MN-PRF-000013', 'MN-PRF-000014', 'MN-PRF-000015', 'MN-PRF-000016', 'MN-PRF-000017', 'MN-PRF-000018', 'MN-PRF-000019', 'MN-PRF-000020', 'MN-PRF-000021', 'MN-PRF-000022', 'MN-PRF-000023', 'MN-PRF-000024', 'MN-PRF-000025', 'MN-PRF-000026', 'MN-PRF-000027', 'MN-PRF-000028', 'MN-PRF-000029', 'MN-PRF-000030', 'MN-PRF-000031', 'MN-PRF-000032', 'MN-PRF-000033', 'MN-PRF-000034', 'MN-PRF-000035', 'MN-PRF-000036', 'MN-PRF-000037', 'MN-PRF-000038', 'MN-PRF-000039', 'MN-PRF-000040', 'MN-PRF-000041', 'MN-PRF-000042', 'MN-PRF-000043', 'MN-PRF-000044', 'MN-PRF-000045', 'MN-PRF-000046', 'MN-PRF-000047', 'MN-PRF-000048', 'MN-PRF-000049', 'MN-PRF-000050', 'MN-PRF-000051', 'MN-PRF-000052', 'MN-PRF-000053', 'MN-PRF-000054', 'MN-PRF-000055', 'MN-PRF-000056', 'MN-PRF-000057', 'MN-PRF-000058', 'MN-PRF-000059', 'MN-PRF-000060', 'MN-PRF-000061', 'MN-PRF-000062', 'MN-PRF-000063', 'MN-PRF-000064', 'MN-PRF-000065', 'MN-PRF-000066', 'MN-PRF-000067', 'MN-PRF-000068', 'MN-PRF-000069', 'MN-PRF-000070', 'MN-PRF-000071', 'MN-PRF-000072', 'MN-PRF-000073', 'MN-PRF-000074', 'MN-PRF-000075', 'MN-PRF-000076', 'MN-PRF-000077']
PASS T10a manifest count matches formal_proofs — manifest=58 actual=58
PASS T10b formal_proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-FML-000001', 'MN-FML-000002', 'MN-FML-000003', 'MN-FML-000004', 'MN-FML-000005', 'MN-FML-000006', 'MN-FML-000007', 'MN-FML-000008', 'MN-FML-000009', 'MN-FML-000010', 'MN-FML-000011', 'MN-FML-000012', 'MN-FML-000013', 'MN-FML-000014', 'MN-FML-000015', 'MN-FML-000016', 'MN-FML-000017', 'MN-FML-000018', 'MN-FML-000019', 'MN-FML-000020', 'MN-FML-000021', 'MN-FML-000022', 'MN-FML-000023', 'MN-FML-000024', 'MN-FML-000025', 'MN-FML-000026', 'MN-FML-000027', 'MN-FML-000028', 'MN-FML-000029', 'MN-FML-000030', 'MN-FML-000031', 'MN-FML-000032', 'MN-FML-000033', 'MN-FML-000034', 'MN-FML-000035', 'MN-FML-000036', 'MN-FML-000037', 'MN-FML-000038', 'MN-FML-000039', 'MN-FML-000040', 'MN-FML-000041', 'MN-FML-000042', 'MN-FML-000043', 'MN-FML-000044', 'MN-FML-000045', 'MN-FML-000046', 'MN-FML-000047', 'MN-FML-000048', 'MN-FML-000049', 'MN-FML-000050', 'MN-FML-000051', 'MN-FML-000052', 'MN-FML-000053', 'MN-FML-000054', 'MN-FML-000055', 'MN-FML-000056', 'MN-FML-000057', 'MN-FML-000058']
PASS T10a manifest count matches verification_runs — manifest=59 actual=59
PASS T10b verification_runs ids contiguous from 1 (deletion breaks this) — ids=['MN-VRF-000001', 'MN-VRF-000002', 'MN-VRF-000003', 'MN-VRF-000004', 'MN-VRF-000005', 'MN-VRF-000006', 'MN-VRF-000007', 'MN-VRF-000008', 'MN-VRF-000009', 'MN-VRF-000010', 'MN-VRF-000011', 'MN-VRF-000012', 'MN-VRF-000013', 'MN-VRF-000014', 'MN-VRF-000015', 'MN-VRF-000016', 'MN-VRF-000017', 'MN-VRF-000018', 'MN-VRF-000019', 'MN-VRF-000020', 'MN-VRF-000021', 'MN-VRF-000022', 'MN-VRF-000023', 'MN-VRF-000024', 'MN-VRF-000025', 'MN-VRF-000026', 'MN-VRF-000027', 'MN-VRF-000028', 'MN-VRF-000029', 'MN-VRF-000030', 'MN-VRF-000031', 'MN-VRF-000032', 'MN-VRF-000033', 'MN-VRF-000034', 'MN-VRF-000035', 'MN-VRF-000036', 'MN-VRF-000037', 'MN-VRF-000038', 'MN-VRF-000039', 'MN-VRF-000040', 'MN-VRF-000041', 'MN-VRF-000042', 'MN-VRF-000043', 'MN-VRF-000044', 'MN-VRF-000045', 'MN-VRF-000046', 'MN-VRF-000047', 'MN-VRF-000048', 'MN-VRF-000049', 'MN-VRF-000050', 'MN-VRF-000051', 'MN-VRF-000052', 'MN-VRF-000053', 'MN-VRF-000054', 'MN-VRF-000055', 'MN-VRF-000056', 'MN-VRF-000057', 'MN-VRF-000058', 'MN-VRF-000059']
PASS T10a manifest count matches sources — manifest=117 actual=117
PASS T10b sources ids contiguous from 1 (deletion breaks this) — ids=['MN-SRC-000001', 'MN-SRC-000002', 'MN-SRC-000003', 'MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000006', 'MN-SRC-000007', 'MN-SRC-000008', 'MN-SRC-000009', 'MN-SRC-000010', 'MN-SRC-000011', 'MN-SRC-000012', 'MN-SRC-000013', 'MN-SRC-000014', 'MN-SRC-000015', 'MN-SRC-000016', 'MN-SRC-000017', 'MN-SRC-000018', 'MN-SRC-000019', 'MN-SRC-000020', 'MN-SRC-000021', 'MN-SRC-000022', 'MN-SRC-000023', 'MN-SRC-000024', 'MN-SRC-000025', 'MN-SRC-000026', 'MN-SRC-000027', 'MN-SRC-000028', 'MN-SRC-000029', 'MN-SRC-000030', 'MN-SRC-000031', 'MN-SRC-000032', 'MN-SRC-000033', 'MN-SRC-000034', 'MN-SRC-000035', 'MN-SRC-000036', 'MN-SRC-000037', 'MN-SRC-000038', 'MN-SRC-000039', 'MN-SRC-000040', 'MN-SRC-000041', 'MN-SRC-000042', 'MN-SRC-000043', 'MN-SRC-000044', 'MN-SRC-000045', 'MN-SRC-000046', 'MN-SRC-000047', 'MN-SRC-000048', 'MN-SRC-000049', 'MN-SRC-000050', 'MN-SRC-000051', 'MN-SRC-000052', 'MN-SRC-000053', 'MN-SRC-000054', 'MN-SRC-000055', 'MN-SRC-000056', 'MN-SRC-000057', 'MN-SRC-000058', 'MN-SRC-000059', 'MN-SRC-000060', 'MN-SRC-000061', 'MN-SRC-000062', 'MN-SRC-000063', 'MN-SRC-000064', 'MN-SRC-000065', 'MN-SRC-000066', 'MN-SRC-000067', 'MN-SRC-000068', 'MN-SRC-000069', 'MN-SRC-000070', 'MN-SRC-000071', 'MN-SRC-000072', 'MN-SRC-000073', 'MN-SRC-000074', 'MN-SRC-000075', 'MN-SRC-000076', 'MN-SRC-000077', 'MN-SRC-000078', 'MN-SRC-000079', 'MN-SRC-000080', 'MN-SRC-000081', 'MN-SRC-000082', 'MN-SRC-000083', 'MN-SRC-000084', 'MN-SRC-000085', 'MN-SRC-000086', 'MN-SRC-000087', 'MN-SRC-000088', 'MN-SRC-000089', 'MN-SRC-000090', 'MN-SRC-000091', 'MN-SRC-000092', 'MN-SRC-000093', 'MN-SRC-000094', 'MN-SRC-000095', 'MN-SRC-000096', 'MN-SRC-000097', 'MN-SRC-000098', 'MN-SRC-000099', 'MN-SRC-000100', 'MN-SRC-000101', 'MN-SRC-000102', 'MN-SRC-000103', 'MN-SRC-000104', 'MN-SRC-000105', 'MN-SRC-000106', 'MN-SRC-000107', 'MN-SRC-000108', 'MN-SRC-000109', 'MN-SRC-000110', 'MN-SRC-000111', 'MN-SRC-000112', 'MN-SRC-000113', 'MN-SRC-000114', 'MN-SRC-000115', 'MN-SRC-000116', 'MN-SRC-000117']
PASS T10a manifest count matches dependencies — manifest=104 actual=104
PASS T10b dependencies ids contiguous from 1 (deletion breaks this) — ids=['MN-DEP-000001', 'MN-DEP-000002', 'MN-DEP-000003', 'MN-DEP-000004', 'MN-DEP-000005', 'MN-DEP-000006', 'MN-DEP-000007', 'MN-DEP-000008', 'MN-DEP-000009', 'MN-DEP-000010', 'MN-DEP-000011', 'MN-DEP-000012', 'MN-DEP-000013', 'MN-DEP-000014', 'MN-DEP-000015', 'MN-DEP-000016', 'MN-DEP-000017', 'MN-DEP-000018', 'MN-DEP-000019', 'MN-DEP-000020', 'MN-DEP-000021', 'MN-DEP-000022', 'MN-DEP-000023', 'MN-DEP-000024', 'MN-DEP-000025', 'MN-DEP-000026', 'MN-DEP-000027', 'MN-DEP-000028', 'MN-DEP-000029', 'MN-DEP-000030', 'MN-DEP-000031', 'MN-DEP-000032', 'MN-DEP-000033', 'MN-DEP-000034', 'MN-DEP-000035', 'MN-DEP-000036', 'MN-DEP-000037', 'MN-DEP-000038', 'MN-DEP-000039', 'MN-DEP-000040', 'MN-DEP-000041', 'MN-DEP-000042', 'MN-DEP-000043', 'MN-DEP-000044', 'MN-DEP-000045', 'MN-DEP-000046', 'MN-DEP-000047', 'MN-DEP-000048', 'MN-DEP-000049', 'MN-DEP-000050', 'MN-DEP-000051', 'MN-DEP-000052', 'MN-DEP-000053', 'MN-DEP-000054', 'MN-DEP-000055', 'MN-DEP-000056', 'MN-DEP-000057', 'MN-DEP-000058', 'MN-DEP-000059', 'MN-DEP-000060', 'MN-DEP-000061', 'MN-DEP-000062', 'MN-DEP-000063', 'MN-DEP-000064', 'MN-DEP-000065', 'MN-DEP-000066', 'MN-DEP-000067', 'MN-DEP-000068', 'MN-DEP-000069', 'MN-DEP-000070', 'MN-DEP-000071', 'MN-DEP-000072', 'MN-DEP-000073', 'MN-DEP-000074', 'MN-DEP-000075', 'MN-DEP-000076', 'MN-DEP-000077', 'MN-DEP-000078', 'MN-DEP-000079', 'MN-DEP-000080', 'MN-DEP-000081', 'MN-DEP-000082', 'MN-DEP-000083', 'MN-DEP-000084', 'MN-DEP-000085', 'MN-DEP-000086', 'MN-DEP-000087', 'MN-DEP-000088', 'MN-DEP-000089', 'MN-DEP-000090', 'MN-DEP-000091', 'MN-DEP-000092', 'MN-DEP-000093', 'MN-DEP-000094', 'MN-DEP-000095', 'MN-DEP-000096', 'MN-DEP-000097', 'MN-DEP-000098', 'MN-DEP-000099', 'MN-DEP-000100', 'MN-DEP-000101', 'MN-DEP-000102', 'MN-DEP-000103', 'MN-DEP-000104']
PASS T10a manifest count matches contributors — manifest=57 actual=57
PASS T10b contributors ids contiguous from 1 (deletion breaks this) — ids=['MN-CON-000001', 'MN-CON-000002', 'MN-CON-000003', 'MN-CON-000004', 'MN-CON-000005', 'MN-CON-000006', 'MN-CON-000007', 'MN-CON-000008', 'MN-CON-000009', 'MN-CON-000010', 'MN-CON-000011', 'MN-CON-000012', 'MN-CON-000013', 'MN-CON-000014', 'MN-CON-000015', 'MN-CON-000016', 'MN-CON-000017', 'MN-CON-000018', 'MN-CON-000019', 'MN-CON-000020', 'MN-CON-000021', 'MN-CON-000022', 'MN-CON-000023', 'MN-CON-000024', 'MN-CON-000025', 'MN-CON-000026', 'MN-CON-000027', 'MN-CON-000028', 'MN-CON-000029', 'MN-CON-000030', 'MN-CON-000031', 'MN-CON-000032', 'MN-CON-000033', 'MN-CON-000034', 'MN-CON-000035', 'MN-CON-000036', 'MN-CON-000037', 'MN-CON-000038', 'MN-CON-000039', 'MN-CON-000040', 'MN-CON-000041', 'MN-CON-000042', 'MN-CON-000043', 'MN-CON-000044', 'MN-CON-000045', 'MN-CON-000046', 'MN-CON-000047', 'MN-CON-000048', 'MN-CON-000049', 'MN-CON-000050', 'MN-CON-000051', 'MN-CON-000052', 'MN-CON-000053', 'MN-CON-000054', 'MN-CON-000055', 'MN-CON-000056', 'MN-CON-000057']
PASS T10a manifest count matches pathways — manifest=4 actual=4
PASS T10b pathways ids contiguous from 1 (deletion breaks this) — ids=['MN-PTH-000001', 'MN-PTH-000002', 'MN-PTH-000003', 'MN-PTH-000004']
PASS T10a manifest count matches concepts — manifest=8 actual=8
PASS T10a manifest count matches ai_agents — manifest=5 actual=5
PASS T10b ai_agents ids contiguous from 1 (deletion breaks this) — ids=['MN-AGT-000001', 'MN-AGT-000002', 'MN-AGT-000003', 'MN-AGT-000004', 'MN-AGT-000005']
PASS T10a manifest count matches guided_paths — manifest=3 actual=3
PASS T10b guided_paths ids contiguous from 1 (deletion breaks this) — ids=['MN-GP-000001', 'MN-GP-000002', 'MN-GP-000003']
PASS T10c revision_history of MN-THM-000001 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7]
PASS T10c revision_history of MN-THM-000002 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
PASS T10c revision_history of MN-THM-000003 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8]
PASS T10c revision_history of MN-THM-000004 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8]
PASS T10c revision_history of MN-THM-000005 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8]
PASS T10c revision_history of MN-THM-000006 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9]
PASS T10c revision_history of MN-THM-000007 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7]
PASS T10c revision_history of MN-THM-000008 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7]
PASS T10c revision_history of MN-THM-000009 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7]
PASS T10c revision_history of MN-THM-000010 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7]
PASS T10c revision_history of MN-THM-000011 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7]
PASS T10c revision_history of MN-THM-000012 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7]
PASS T10c revision_history of MN-THM-000013 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7]
PASS T10c revision_history of MN-THM-000014 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6]
PASS T10c revision_history of MN-THM-000015 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6]
PASS T10c revision_history of MN-THM-000016 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6]
PASS T10c revision_history of MN-THM-000017 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000018 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000019 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000020 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000021 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000022 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000023 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000024 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000025 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000026 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000027 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000028 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000029 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000030 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000031 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000032 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000033 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000034 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000035 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000036 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000037 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000038 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000039 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000040 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000041 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000042 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000006 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000012 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000013 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-PRF-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000038 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000039 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000040 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000041 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000042 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000043 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000044 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000045 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000046 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000047 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000048 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000049 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000050 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000051 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000052 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000053 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000054 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000055 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000056 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000057 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000058 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000059 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000060 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000061 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000062 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000063 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000064 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000065 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000066 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000067 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000068 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000069 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000070 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000071 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000072 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000073 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000074 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000075 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000076 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PRF-000077 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000038 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000039 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000040 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000041 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-FML-000042 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000043 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000044 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000045 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000046 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000047 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000048 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000049 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000050 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000051 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000052 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000053 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000054 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000055 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000056 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000057 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-FML-000058 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000007 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000008 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-VRF-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000042 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000043 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000044 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000038 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000039 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000040 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000041 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000045 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000046 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000047 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000048 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000049 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000050 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000051 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000052 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000053 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000054 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000055 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000056 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000057 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000058 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-VRF-000059 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000008 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
PASS T10c revision_history of MN-SRC-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000017 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-SRC-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000038 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000039 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000040 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000041 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000042 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000043 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000044 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000045 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000046 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000047 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000048 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000049 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000050 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000051 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000052 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000053 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000054 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000055 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000056 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000057 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000058 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000059 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000060 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000061 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000062 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000063 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000064 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000065 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000066 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000067 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000068 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000069 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000070 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000071 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000072 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000073 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000074 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000075 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000076 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000077 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000078 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000079 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000080 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000081 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000082 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000083 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000084 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000085 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000086 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000087 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000088 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000089 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000090 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000091 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000092 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000093 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000094 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000095 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000096 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000097 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000098 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000099 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000100 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000101 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000102 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000103 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000104 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000105 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000106 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000107 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000108 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000109 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000110 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000111 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000112 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000113 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000114 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000115 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000116 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000117 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000038 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000039 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000040 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000041 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000042 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000043 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000044 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000045 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000046 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000047 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000048 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000049 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000050 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000051 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000052 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000053 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000054 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000055 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000056 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000057 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000058 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000059 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000060 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000061 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000062 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000063 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000064 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000065 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000066 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000067 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000068 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000069 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000070 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000071 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000072 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000073 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000074 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000075 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000076 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000077 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000078 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000079 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000080 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000081 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000082 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000083 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000084 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000085 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000086 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000087 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000088 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000089 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000090 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000091 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000092 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000093 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000094 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000095 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000096 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000097 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000098 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000099 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000100 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000101 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000102 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000103 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-DEP-000104 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000008 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000009 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000010 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000011 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000012 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000013 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000014 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000015 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000016 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000017 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000018 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000019 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000020 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000021 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000026 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000027 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000028 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000029 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000030 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000031 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000032 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000033 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000034 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000035 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000036 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000037 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000038 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000039 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000040 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000041 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000042 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000043 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000044 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000045 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000046 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000047 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000048 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000049 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000050 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000051 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000052 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000053 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000054 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000055 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000056 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-CON-000057 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-PTH-000001 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-PTH-000002 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-PTH-000003 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
PASS T10c revision_history of MN-PTH-000004 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of c-prime contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-div contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of c-contra contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of c-induct contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-right contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-cont contiguous from 1 — versions=[1]
PASS T10c revision_history of c-inner contiguous from 1 — versions=[1]
PASS T10c revision_history of c-limit contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-GP-000001 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-GP-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-GP-000003 contiguous from 1 — versions=[1, 2]
PASS T10d revision_chain recomputes (hash chain over current versions) — 534 entries, 534 records
PASS T10f chain anchor matches the model (tip + cumulative tip + length + model SHA + manifest counts) — anchor tip=3fa4ad582726 model tip=3fa4ad582726 anchor cumulative=5e6f1597714a current=5e6f1597714a anchor model sha=867f91a80a65 current=867f91a80a65
PASS T10e dated tombstone for the intentional NQE 8.7 removal — 1 tombstone(s)
PASS T10g anchor pins tombstones + environment hashes, tombstone count and per-tombstone hashes — anchor tombstones=3f7472b17ed6 current=3f7472b17ed6 anchor env=b2fc7b07c1e2 current=b2fc7b07c1e2 anchor count=1 actual=1 anchor tombstone_hashes=['64ef62fe'] current=['64ef62fe']
PASS T11a publication_reference of MN-THM-000001 resolves to MN-SRC keys with URLs — ['MN-SRC-000001']
PASS T11a publication_reference of MN-THM-000002 resolves to MN-SRC keys with URLs — ['MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000015']
PASS T11a publication_reference of MN-THM-000003 resolves to MN-SRC keys with URLs — ['MN-SRC-000009', 'MN-SRC-000013', 'MN-SRC-000014']
PASS T11a publication_reference of MN-THM-000004 resolves to MN-SRC keys with URLs — ['MN-SRC-000002', 'MN-SRC-000003']
PASS T11a publication_reference of MN-THM-000005 resolves to MN-SRC keys with URLs — ['MN-SRC-000016', 'MN-SRC-000017', 'MN-SRC-000018']
PASS T11a publication_reference of MN-THM-000006 resolves to MN-SRC keys with URLs — ['MN-SRC-000017', 'MN-SRC-000019']
PASS T11a publication_reference of MN-THM-000007 resolves to MN-SRC keys with URLs — ['MN-SRC-000021', 'MN-SRC-000022', 'MN-SRC-000023']
PASS T11a publication_reference of MN-THM-000008 resolves to MN-SRC keys with URLs — ['MN-SRC-000024', 'MN-SRC-000025', 'MN-SRC-000026']
PASS T11a publication_reference of MN-THM-000009 resolves to MN-SRC keys with URLs — ['MN-SRC-000027', 'MN-SRC-000028']
PASS T11a publication_reference of MN-THM-000010 resolves to MN-SRC keys with URLs — ['MN-SRC-000029', 'MN-SRC-000030']
PASS T11a publication_reference of MN-THM-000011 resolves to MN-SRC keys with URLs — ['MN-SRC-000032', 'MN-SRC-000031']
PASS T11a publication_reference of MN-THM-000012 resolves to MN-SRC keys with URLs — ['MN-SRC-000033', 'MN-SRC-000034']
PASS T11a publication_reference of MN-THM-000013 resolves to MN-SRC keys with URLs — ['MN-SRC-000036', 'MN-SRC-000037']
PASS T11a publication_reference of MN-THM-000014 resolves to MN-SRC keys with URLs — ['MN-SRC-000038', 'MN-SRC-000039']
PASS T11a publication_reference of MN-THM-000015 resolves to MN-SRC keys with URLs — ['MN-SRC-000041', 'MN-SRC-000042']
PASS T11a publication_reference of MN-THM-000016 resolves to MN-SRC keys with URLs — ['MN-SRC-000045', 'MN-SRC-000044']
PASS T11a publication_reference of MN-THM-000017 resolves to MN-SRC keys with URLs — ['MN-SRC-000047', 'MN-SRC-000048']
PASS T11a publication_reference of MN-THM-000018 resolves to MN-SRC keys with URLs — ['MN-SRC-000049', 'MN-SRC-000050']
PASS T11a publication_reference of MN-THM-000019 resolves to MN-SRC keys with URLs — ['MN-SRC-000051', 'MN-SRC-000052']
PASS T11a publication_reference of MN-THM-000020 resolves to MN-SRC keys with URLs — ['MN-SRC-000053', 'MN-SRC-000054', 'MN-SRC-000055']
PASS T11a publication_reference of MN-THM-000021 resolves to MN-SRC keys with URLs — ['MN-SRC-000056', 'MN-SRC-000057', 'MN-SRC-000058']
PASS T11a publication_reference of MN-THM-000022 resolves to MN-SRC keys with URLs — ['MN-SRC-000059', 'MN-SRC-000060']
PASS T11a publication_reference of MN-THM-000023 resolves to MN-SRC keys with URLs — ['MN-SRC-000061', 'MN-SRC-000062']
PASS T11a publication_reference of MN-THM-000024 resolves to MN-SRC keys with URLs — ['MN-SRC-000063', 'MN-SRC-000064']
PASS T11a publication_reference of MN-THM-000025 resolves to MN-SRC keys with URLs — ['MN-SRC-000065', 'MN-SRC-000066']
PASS T11a publication_reference of MN-THM-000026 resolves to MN-SRC keys with URLs — ['MN-SRC-000067', 'MN-SRC-000068']
PASS T11a publication_reference of MN-THM-000027 resolves to MN-SRC keys with URLs — ['MN-SRC-000069', 'MN-SRC-000070', 'MN-SRC-000079']
PASS T11a publication_reference of MN-THM-000028 resolves to MN-SRC keys with URLs — ['MN-SRC-000071', 'MN-SRC-000072']
PASS T11a publication_reference of MN-THM-000029 resolves to MN-SRC keys with URLs — ['MN-SRC-000072', 'MN-SRC-000073']
PASS T11a publication_reference of MN-THM-000030 resolves to MN-SRC keys with URLs — ['MN-SRC-000074', 'MN-SRC-000075']
PASS T11a publication_reference of MN-THM-000031 resolves to MN-SRC keys with URLs — ['MN-SRC-000076', 'MN-SRC-000077', 'MN-SRC-000078']
PASS T11a publication_reference of MN-THM-000032 resolves to MN-SRC keys with URLs — ['MN-SRC-000080', 'MN-SRC-000081', 'MN-SRC-000082']
PASS T11a publication_reference of MN-THM-000033 resolves to MN-SRC keys with URLs — ['MN-SRC-000090']
PASS T11a publication_reference of MN-THM-000034 resolves to MN-SRC keys with URLs — ['MN-SRC-000098', 'MN-SRC-000096']
PASS T11a publication_reference of MN-THM-000035 resolves to MN-SRC keys with URLs — ['MN-SRC-000102', 'MN-SRC-000103']
PASS T11a publication_reference of MN-THM-000036 resolves to MN-SRC keys with URLs — ['MN-SRC-000104', 'MN-SRC-000105']
PASS T11a publication_reference of MN-THM-000037 resolves to MN-SRC keys with URLs — ['MN-SRC-000106', 'MN-SRC-000107']
PASS T11a publication_reference of MN-THM-000038 resolves to MN-SRC keys with URLs — ['MN-SRC-000108', 'MN-SRC-000109']
PASS T11a publication_reference of MN-THM-000039 resolves to MN-SRC keys with URLs — ['MN-SRC-000110', 'MN-SRC-000111']
PASS T11a publication_reference of MN-THM-000040 resolves to MN-SRC keys with URLs — ['MN-SRC-000112', 'MN-SRC-000113']
PASS T11a publication_reference of MN-THM-000041 resolves to MN-SRC keys with URLs — ['MN-SRC-000114', 'MN-SRC-000115']
PASS T11a publication_reference of MN-THM-000042 resolves to MN-SRC keys with URLs — ['MN-SRC-000116', 'MN-SRC-000117']
PASS T11b MN-PRF-000003 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000007 source_type=peer_reviewed_journal
PASS T11b MN-PRF-000021 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000036 source_type=peer_reviewed_journal
PASS T11b MN-PRF-000060 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000090 source_type=peer_reviewed_journal
PASS T11b MN-PRF-000061 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000098 source_type=peer_reviewed_journal
PASS T12a latest.json exists and parses
PASS T12b latest.json result is PASS/FAIL/ERROR — result=PASS
PASS T12c latest.json run_file exists in runs/ — run_file=run-20261208T120426692481Z.json
PASS T12d latest.json run_finished_utc is a valid ISO timestamp — run_finished_utc=2026-12-08T12:04:26.692294+00:00
PASS T12e latest.json verify_file_sha256 == model pin == on-disk file hash — latest=0b5338d709bb model=0b5338d709bb disk=0b5338d709bb
PASS T12e latest.json test_file_sha256 == model pin == on-disk file hash — latest=6aba60dad635 model=6aba60dad635 disk=6aba60dad635
PASS T12f latest.json is byte-identical to runs/<run_file> on disk — run file sha=58d2deb5b9b5 latest sha=58d2deb5b9b5
PASS T12g latest.json OBSERVED lean_toolchain / mathlib_rev match the model pins — observed toolchain=leanprover/lean4:v4.36.0 mathlib=fc4f59e577fe pinned toolchain=4.36.0 model toolchain=4.36.0 model mathlib=fc4f59e577fe
PASS T13a theorem statements non-empty and distinct — 42 statements, 42 distinct
PASS T13b MN-THM-000001 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000001 date present — date=c. 300 BCE
PASS T13d MN-THM-000001 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000002 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000002 date present — date=Earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE — standard scholarly estimate, not stated in the text)
PASS T13d MN-THM-000002 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000003 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000003 date present — date=Unknown for the original result
PASS T13d MN-THM-000003 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000004 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000004 date present — date=c. 300 BCE for Euclid's proof, Elements Book I, Proposition 47 (forward) and Proposition 48 (converse)
PASS T13d MN-THM-000004 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000005 author resolves to a contributor or 'unknown' — author=['MN-CON-000001', 'MN-CON-000005']
PASS T13c MN-THM-000005 date present — date=c. 300 BCE (Euclid); 1801 (Gauss, explicit full statement and proof)
PASS T13d MN-THM-000005 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000006 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000006 date present — date=c. 300 BCE
PASS T13d MN-THM-000006 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000007 author resolves to a contributor or 'unknown' — author=['MN-CON-000006', 'MN-CON-000007']
PASS T13c MN-THM-000007 date present — date=1624 / 1779
PASS T13d MN-THM-000007 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000008 author resolves to a contributor or 'unknown' — author=['MN-CON-000008', 'MN-CON-000003']
PASS T13c MN-THM-000008 date present — date=1640 / 1736
PASS T13d MN-THM-000008 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000009 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000009 date present — date=c. 300 BCE
PASS T13d MN-THM-000009 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000010 author resolves to a contributor or 'unknown' — author=['MN-CON-000001']
PASS T13c MN-THM-000010 date present — date=c. 300 BCE
PASS T13d MN-THM-000010 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000011 author resolves to a contributor or 'unknown' — author=['MN-CON-000009', 'MN-CON-000010']
PASS T13c MN-THM-000011 date present — date=1622 (first written reference); 1834 (Dirichlet's formal treatment)
PASS T13d MN-THM-000011 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000012 author resolves to a contributor or 'unknown' — author=['MN-CON-000011', 'MN-CON-000012']
PASS T13c MN-THM-000012 date present — date=c. 1000 (first appearance); 1654 (rigorous proof)
PASS T13d MN-THM-000012 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000013 author resolves to a contributor or 'unknown' — author=['MN-CON-000013']
PASS T13c MN-THM-000013 date present — date=1891
PASS T13d MN-THM-000013 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000014 author resolves to a contributor or 'unknown' — author=['MN-CON-000014']
PASS T13c MN-THM-000014 date present — date=c. 1350
PASS T13d MN-THM-000014 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000015 author resolves to a contributor or 'unknown' — author=['MN-CON-000015']
PASS T13c MN-THM-000015 date present — date=1821 (Cauchy's general proof); two-variable case implicit in Euclid, Elements V.25
PASS T13d MN-THM-000015 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000016 author resolves to a contributor or 'unknown' — author=['MN-CON-000016']
PASS T13c MN-THM-000016 date present — date=1817
PASS T13d MN-THM-000016 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000017 author resolves to a contributor or 'unknown' — author=['MN-CON-000017', 'MN-CON-000018']
PASS T13c MN-THM-000017 date present — date=c. 1000 (first stated); first proof 1771
PASS T13d MN-THM-000017 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000018 author resolves to a contributor or 'unknown' — author=['MN-CON-000019', 'MN-CON-000020']
PASS T13c MN-THM-000018 date present — date=3rd–5th century CE (problem); complete solution 1247
PASS T13d MN-THM-000018 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000019 author resolves to a contributor or 'unknown' — author=['MN-CON-000003']
PASS T13c MN-THM-000019 date present — date=1763
PASS T13d MN-THM-000019 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000020 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000020 date present — date=unknown (Descartes credited with devising the test, 17th century)
PASS T13d MN-THM-000020 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000021 author resolves to a contributor or 'unknown' — author=['MN-CON-000015', 'MN-CON-000021', 'MN-CON-000022']
PASS T13c MN-THM-000021 date present — date=1821 (sums); 1859 / 1888 (integrals)
PASS T13d MN-THM-000021 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000022 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000022 date present — date=unknown (classical property of the natural numbers, equivalent to induction)
PASS T13d MN-THM-000022 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000023 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000023 date present — date=unknown (implicit in Euclid, Elements VII, c. 300 BCE; stated form later)
PASS T13d MN-THM-000023 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000024 author resolves to a contributor or 'unknown' — author=['MN-CON-000016', 'MN-CON-000023', 'MN-CON-000013']
PASS T13c MN-THM-000024 date present — date=1817 (Bolzano); 1872 (Dedekind, Cantor)
PASS T13d MN-THM-000024 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000025 author resolves to a contributor or 'unknown' — author=['MN-CON-000024', 'MN-CON-000025']
PASS T13c MN-THM-000025 date present — date=c. 4th century BCE (Eudoxus); c. 225 BCE (Archimedes)
PASS T13d MN-THM-000025 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000026 author resolves to a contributor or 'unknown' — author=['MN-CON-000016', 'MN-CON-000026']
PASS T13c MN-THM-000026 date present — date=1817 (Bolzano); 1860s (Weierstrass)
PASS T13d MN-THM-000026 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000027 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000027 date present — date=unknown (standard consequence of unique factorisation; the √2 case is classical — see MN-THM-000002)
PASS T13d MN-THM-000027 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000028 author resolves to a contributor or 'unknown' — author=['MN-CON-000027']
PASS T13c MN-THM-000028 date present — date=1691 (Rolle, polynomial case); general theorem first proved by Cauchy, 1823
PASS T13d MN-THM-000028 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000029 author resolves to a contributor or 'unknown' — author=['MN-CON-000018']
PASS T13c MN-THM-000029 date present — date=1797 (Lagrange); modern form stated and proved by Cauchy, 1823
PASS T13d MN-THM-000029 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000030 author resolves to a contributor or 'unknown' — author=unknown
PASS T13c MN-THM-000030 date present — date=unknown (geometric squeeze used by Archimedes and Eudoxus for π; modern limit formulation attributed to Gauss — no traced first proof of the limit statement is claimed)
PASS T13d MN-THM-000030 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000031 author resolves to a contributor or 'unknown' — author=['MN-CON-000016', 'MN-CON-000026']
PASS T13c MN-THM-000031 date present — date=1830s (Bolzano, Function Theory, unpublished until 1930); 1860 (Weierstrass)
PASS T13d MN-THM-000031 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000032 author resolves to a contributor or 'unknown' — author=['MN-CON-000028']
PASS T13c MN-THM-000032 date present — date=20 Nov 2026
PASS T13d MN-THM-000032 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000033 author resolves to a contributor or 'unknown' — author=['MN-CON-000032', 'MN-CON-000033']
PASS T13c MN-THM-000033 date present — date=1995
PASS T13d MN-THM-000033 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000034 author resolves to a contributor or 'unknown' — author=['MN-CON-000037']
PASS T13c MN-THM-000034 date present — date=2003
PASS T13d MN-THM-000034 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000035 author resolves to a contributor or 'unknown' — author=['MN-CON-000047', 'MN-CON-000048', 'MN-CON-000049', 'MN-CON-000050']
PASS T13c MN-THM-000035 date present — date=1668 (Gregory); 1670 (Barrow); 1684 (Leibniz, published)
PASS T13d MN-THM-000035 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000036 author resolves to a contributor or 'unknown' — author=['MN-CON-000003']
PASS T13c MN-THM-000036 date present — date=1737 (presented); 1744 (published)
PASS T13d MN-THM-000036 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000037 author resolves to a contributor or 'unknown' — author=['MN-CON-000003']
PASS T13c MN-THM-000037 date present — date=1644 (Mengoli, posed); 1734 (Euler, solved)
PASS T13d MN-THM-000037 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000038 author resolves to a contributor or 'unknown' — author=['MN-CON-000003', 'MN-CON-000053']
PASS T13c MN-THM-000038 date present — date=1737 (Euler); 1938 (Erdős)
PASS T13d MN-THM-000038 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000039 author resolves to a contributor or 'unknown' — author=['MN-CON-000052']
PASS T13c MN-THM-000039 date present — date=1850 (memoir); 1852 (published)
PASS T13d MN-THM-000039 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000040 author resolves to a contributor or 'unknown' — author=['MN-CON-000051', 'MN-CON-000052', 'MN-CON-000053']
PASS T13c MN-THM-000040 date present — date=1845 (Bertrand, conjectured); 1852 (Chebyshev, proved); 1932 (Erdős)
PASS T13d MN-THM-000040 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000041 author resolves to a contributor or 'unknown' — author=['MN-CON-000054', 'MN-CON-000055', 'MN-CON-000057', 'MN-CON-000005']
PASS T13c MN-THM-000041 date present — date=1792/93 (Gauss, conjectured); 1896 (Hadamard; de la Vallée Poussin, proved); 1949 (Erdős–Selberg)
PASS T13d MN-THM-000041 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13b MN-THM-000042 author resolves to a contributor or 'unknown' — author=['MN-CON-000010', 'MN-CON-000057', 'MN-CON-000003']
PASS T13c MN-THM-000042 date present — date=1775 (Euler, a = 1 case); 1837 (Dirichlet, proved); 1949 (Selberg, elementary)
PASS T13d MN-THM-000042 statement is not another record's title/author/date — statement looks swapped with another record's title
PASS T13e dependency MN-DEP-000001 endpoints resolve — theorem:MN-THM-000001 -> concept:c-prime
PASS T13e dependency MN-DEP-000002 endpoints resolve — theorem:MN-THM-000001 -> concept:c-div
PASS T13e dependency MN-DEP-000003 endpoints resolve — theorem:MN-THM-000002 -> concept:c-div
PASS T13e dependency MN-DEP-000004 endpoints resolve — theorem:MN-THM-000002 -> concept:c-contra
PASS T13e dependency MN-DEP-000005 endpoints resolve — theorem:MN-THM-000001 -> concept:c-contra
PASS T13e dependency MN-DEP-000006 endpoints resolve — theorem:MN-THM-000003 -> concept:c-induct
PASS T13e dependency MN-DEP-000007 endpoints resolve — theorem:MN-THM-000004 -> concept:c-right
PASS T13e dependency MN-DEP-000008 endpoints resolve — theorem:MN-THM-000002 -> theorem:MN-THM-000004
PASS T13e dependency MN-DEP-000009 endpoints resolve — theorem:MN-THM-000005 -> concept:c-prime
PASS T13e dependency MN-DEP-000010 endpoints resolve — theorem:MN-THM-000005 -> concept:c-div
PASS T13e dependency MN-DEP-000011 endpoints resolve — theorem:MN-THM-000002 -> theorem:MN-THM-000005
PASS T13e dependency MN-DEP-000012 endpoints resolve — theorem:MN-THM-000005 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000013 endpoints resolve — theorem:MN-THM-000006 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000014 endpoints resolve — theorem:MN-THM-000007 -> concept:c-div
PASS T13e dependency MN-DEP-000015 endpoints resolve — theorem:MN-THM-000008 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000016 endpoints resolve — theorem:MN-THM-000008 -> concept:c-prime
PASS T13e dependency MN-DEP-000017 endpoints resolve — theorem:MN-THM-000008 -> concept:c-div
PASS T13e dependency MN-DEP-000018 endpoints resolve — theorem:MN-THM-000009 -> concept:c-right
PASS T13e dependency MN-DEP-000019 endpoints resolve — theorem:MN-THM-000010 -> concept:c-induct
PASS T13e dependency MN-DEP-000020 endpoints resolve — theorem:MN-THM-000011 -> concept:c-contra
PASS T13e dependency MN-DEP-000021 endpoints resolve — theorem:MN-THM-000012 -> concept:c-induct
PASS T13e dependency MN-DEP-000022 endpoints resolve — theorem:MN-THM-000013 -> concept:c-contra
PASS T13e dependency MN-DEP-000023 endpoints resolve — theorem:MN-THM-000014 -> concept:c-induct
PASS T13e dependency MN-DEP-000024 endpoints resolve — theorem:MN-THM-000016 -> concept:c-cont
PASS T13e dependency MN-DEP-000025 endpoints resolve — theorem:MN-THM-000015 -> concept:c-induct
PASS T13e dependency MN-DEP-000026 endpoints resolve — theorem:MN-THM-000017 -> concept:c-prime
PASS T13e dependency MN-DEP-000027 endpoints resolve — theorem:MN-THM-000017 -> concept:c-div
PASS T13e dependency MN-DEP-000028 endpoints resolve — theorem:MN-THM-000017 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000029 endpoints resolve — theorem:MN-THM-000017 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000030 endpoints resolve — theorem:MN-THM-000018 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000031 endpoints resolve — theorem:MN-THM-000018 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000032 endpoints resolve — theorem:MN-THM-000018 -> concept:c-div
PASS T13e dependency MN-DEP-000033 endpoints resolve — theorem:MN-THM-000019 -> theorem:MN-THM-000008
PASS T13e dependency MN-DEP-000034 endpoints resolve — theorem:MN-THM-000019 -> theorem:MN-THM-000007
PASS T13e dependency MN-DEP-000035 endpoints resolve — theorem:MN-THM-000019 -> concept:c-div
PASS T13e dependency MN-DEP-000036 endpoints resolve — theorem:MN-THM-000020 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000037 endpoints resolve — theorem:MN-THM-000020 -> concept:c-div
PASS T13e dependency MN-DEP-000038 endpoints resolve — theorem:MN-THM-000021 -> concept:c-inner
PASS T13e dependency MN-DEP-000039 endpoints resolve — theorem:MN-THM-000022 -> concept:c-induct
PASS T13e dependency MN-DEP-000040 endpoints resolve — theorem:MN-THM-000022 -> concept:c-contra
PASS T13e dependency MN-DEP-000041 endpoints resolve — theorem:MN-THM-000023 -> theorem:MN-THM-000022
PASS T13e dependency MN-DEP-000042 endpoints resolve — theorem:MN-THM-000023 -> concept:c-div
PASS T13e dependency MN-DEP-000043 endpoints resolve — theorem:MN-THM-000023 -> concept:c-induct
PASS T13e dependency MN-DEP-000044 endpoints resolve — theorem:MN-THM-000024 -> concept:c-cont
PASS T13e dependency MN-DEP-000045 endpoints resolve — theorem:MN-THM-000025 -> theorem:MN-THM-000024
PASS T13e dependency MN-DEP-000046 endpoints resolve — theorem:MN-THM-000025 -> concept:c-contra
PASS T13e dependency MN-DEP-000047 endpoints resolve — theorem:MN-THM-000026 -> theorem:MN-THM-000024
PASS T13e dependency MN-DEP-000048 endpoints resolve — theorem:MN-THM-000026 -> theorem:MN-THM-000025
PASS T13e dependency MN-DEP-000049 endpoints resolve — theorem:MN-THM-000026 -> concept:c-cont
PASS T13e dependency MN-DEP-000050 endpoints resolve — theorem:MN-THM-000007 -> theorem:MN-THM-000023
PASS T13e dependency MN-DEP-000051 endpoints resolve — theorem:MN-THM-000016 -> theorem:MN-THM-000024
PASS T13e dependency MN-DEP-000052 endpoints resolve — theorem:MN-THM-000016 -> theorem:MN-THM-000025
PASS T13e dependency MN-DEP-000053 endpoints resolve — theorem:MN-THM-000027 -> theorem:MN-THM-000005
PASS T13e dependency MN-DEP-000054 endpoints resolve — theorem:MN-THM-000027 -> theorem:MN-THM-000002
PASS T13e dependency MN-DEP-000055 endpoints resolve — theorem:MN-THM-000027 -> theorem:MN-THM-000006
PASS T13e dependency MN-DEP-000056 endpoints resolve — theorem:MN-THM-000027 -> theorem:MN-THM-000022
PASS T13e dependency MN-DEP-000057 endpoints resolve — theorem:MN-THM-000027 -> concept:c-prime
PASS T13e dependency MN-DEP-000058 endpoints resolve — theorem:MN-THM-000027 -> concept:c-div
PASS T13e dependency MN-DEP-000059 endpoints resolve — theorem:MN-THM-000027 -> concept:c-contra
PASS T13e dependency MN-DEP-000060 endpoints resolve — theorem:MN-THM-000028 -> theorem:MN-THM-000031
PASS T13e dependency MN-DEP-000061 endpoints resolve — theorem:MN-THM-000028 -> theorem:MN-THM-000026
PASS T13e dependency MN-DEP-000062 endpoints resolve — theorem:MN-THM-000028 -> theorem:MN-THM-000024
PASS T13e dependency MN-DEP-000063 endpoints resolve — theorem:MN-THM-000028 -> concept:c-cont
PASS T13e dependency MN-DEP-000064 endpoints resolve — theorem:MN-THM-000029 -> theorem:MN-THM-000028
PASS T13e dependency MN-DEP-000065 endpoints resolve — theorem:MN-THM-000029 -> theorem:MN-THM-000031
PASS T13e dependency MN-DEP-000066 endpoints resolve — theorem:MN-THM-000029 -> concept:c-cont
PASS T13e dependency MN-DEP-000067 endpoints resolve — theorem:MN-THM-000030 -> theorem:MN-THM-000024
PASS T13e dependency MN-DEP-000068 endpoints resolve — theorem:MN-THM-000030 -> concept:c-limit
PASS T13e dependency MN-DEP-000069 endpoints resolve — theorem:MN-THM-000031 -> theorem:MN-THM-000026
PASS T13e dependency MN-DEP-000070 endpoints resolve — theorem:MN-THM-000031 -> theorem:MN-THM-000024
PASS T13e dependency MN-DEP-000071 endpoints resolve — theorem:MN-THM-000031 -> concept:c-cont
PASS T13e dependency MN-DEP-000072 endpoints resolve — theorem:MN-THM-000026 -> concept:c-limit
PASS T13e dependency MN-DEP-000073 endpoints resolve — theorem:MN-THM-000032 -> theorem:MN-THM-000001
PASS T13e dependency MN-DEP-000074 endpoints resolve — theorem:MN-THM-000032 -> concept:c-prime
PASS T13e dependency MN-DEP-000075 endpoints resolve — theorem:MN-THM-000032 -> concept:c-contra
PASS T13e dependency MN-DEP-000076 endpoints resolve — theorem:MN-THM-000033 -> theorem:MN-THM-000005
PASS T13e dependency MN-DEP-000077 endpoints resolve — theorem:MN-THM-000033 -> concept:c-contra
PASS T13e dependency MN-DEP-000078 endpoints resolve — theorem:MN-THM-000033 -> concept:c-prime
PASS T13e dependency MN-DEP-000079 endpoints resolve — theorem:MN-THM-000035 -> theorem:MN-THM-000029
PASS T13e dependency MN-DEP-000080 endpoints resolve — theorem:MN-THM-000035 -> concept:c-cont
PASS T13e dependency MN-DEP-000081 endpoints resolve — theorem:MN-THM-000035 -> concept:c-limit
PASS T13e dependency MN-DEP-000082 endpoints resolve — theorem:MN-THM-000036 -> theorem:MN-THM-000005
PASS T13e dependency MN-DEP-000083 endpoints resolve — theorem:MN-THM-000036 -> theorem:MN-THM-000010
PASS T13e dependency MN-DEP-000084 endpoints resolve — theorem:MN-THM-000036 -> concept:c-prime
PASS T13e dependency MN-DEP-000085 endpoints resolve — theorem:MN-THM-000036 -> concept:c-limit
PASS T13e dependency MN-DEP-000086 endpoints resolve — theorem:MN-THM-000037 -> concept:c-limit
PASS T13e dependency MN-DEP-000087 endpoints resolve — theorem:MN-THM-000038 -> theorem:MN-THM-000005
PASS T13e dependency MN-DEP-000088 endpoints resolve — theorem:MN-THM-000038 -> theorem:MN-THM-000001
PASS T13e dependency MN-DEP-000089 endpoints resolve — theorem:MN-THM-000038 -> concept:c-prime
PASS T13e dependency MN-DEP-000090 endpoints resolve — theorem:MN-THM-000039 -> theorem:MN-THM-000005
PASS T13e dependency MN-DEP-000091 endpoints resolve — theorem:MN-THM-000039 -> concept:c-prime
PASS T13e dependency MN-DEP-000092 endpoints resolve — theorem:MN-THM-000040 -> theorem:MN-THM-000001
PASS T13e dependency MN-DEP-000093 endpoints resolve — theorem:MN-THM-000040 -> theorem:MN-THM-000005
PASS T13e dependency MN-DEP-000094 endpoints resolve — theorem:MN-THM-000040 -> theorem:MN-THM-000039
PASS T13e dependency MN-DEP-000095 endpoints resolve — theorem:MN-THM-000040 -> concept:c-prime
PASS T13e dependency MN-DEP-000096 endpoints resolve — theorem:MN-THM-000041 -> theorem:MN-THM-000001
PASS T13e dependency MN-DEP-000097 endpoints resolve — theorem:MN-THM-000041 -> theorem:MN-THM-000039
PASS T13e dependency MN-DEP-000098 endpoints resolve — theorem:MN-THM-000041 -> theorem:MN-THM-000036
PASS T13e dependency MN-DEP-000099 endpoints resolve — theorem:MN-THM-000041 -> concept:c-prime
PASS T13e dependency MN-DEP-000100 endpoints resolve — theorem:MN-THM-000041 -> concept:c-limit
PASS T13e dependency MN-DEP-000101 endpoints resolve — theorem:MN-THM-000042 -> theorem:MN-THM-000001
PASS T13e dependency MN-DEP-000102 endpoints resolve — theorem:MN-THM-000042 -> theorem:MN-THM-000019
PASS T13e dependency MN-DEP-000103 endpoints resolve — theorem:MN-THM-000042 -> theorem:MN-THM-000036
PASS T13e dependency MN-DEP-000104 endpoints resolve — theorem:MN-THM-000042 -> concept:c-prime
PASS T13f theorem→theorem MN-DEP relationships are valid spec §3.2.6 values — 48 theorem→theorem edges, relationships valid
PASS T13g every MN-DEP relationship is a valid spec §3.2.6 value — 104 dependencies, relationships valid
PASS T13f no duplicate theorem→theorem (from_id, to_id) edges — 48 edges, all distinct
PASS T13f theorem→theorem dependency graph is acyclic (no A -> B -> A, no self-loop A -> A) — 48 edges, acyclic
PASS T13f MN-THM-000001 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000001 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000032', 'MN-THM-000038', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042'] edges=['MN-THM-000032', 'MN-THM-000038', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042']
PASS T13f MN-THM-000002 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000004', 'MN-THM-000005'] edges=['MN-THM-000004', 'MN-THM-000005']
PASS T13f MN-THM-000002 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000027'] edges=['MN-THM-000027']
PASS T13f MN-THM-000003 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000003 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000004 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000004 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000002'] edges=['MN-THM-000002']
PASS T13f MN-THM-000005 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000005 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000002', 'MN-THM-000033', 'MN-THM-000027', 'MN-THM-000036', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040'] edges=['MN-THM-000002', 'MN-THM-000027', 'MN-THM-000033', 'MN-THM-000036', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040']
PASS T13f MN-THM-000006 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000007'] edges=['MN-THM-000007']
PASS T13f MN-THM-000006 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000005', 'MN-THM-000008', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000020', 'MN-THM-000027'] edges=['MN-THM-000005', 'MN-THM-000008', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000020', 'MN-THM-000027']
PASS T13f MN-THM-000007 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000023'] edges=['MN-THM-000023']
PASS T13f MN-THM-000007 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000006', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019'] edges=['MN-THM-000006', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019']
PASS T13f MN-THM-000008 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000008 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000019'] edges=['MN-THM-000019']
PASS T13f MN-THM-000009 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000009 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000010 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000010 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000036'] edges=['MN-THM-000036']
PASS T13f MN-THM-000011 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000011 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000012 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000012 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000013 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000013 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000014 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000014 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000015 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000015 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000016 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024', 'MN-THM-000025'] edges=['MN-THM-000024', 'MN-THM-000025']
PASS T13f MN-THM-000016 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000017 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000007', 'MN-THM-000006'] edges=['MN-THM-000006', 'MN-THM-000007']
PASS T13f MN-THM-000017 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000018 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000007', 'MN-THM-000006'] edges=['MN-THM-000006', 'MN-THM-000007']
PASS T13f MN-THM-000018 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000019 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000008', 'MN-THM-000007'] edges=['MN-THM-000007', 'MN-THM-000008']
PASS T13f MN-THM-000019 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000042'] edges=['MN-THM-000042']
PASS T13f MN-THM-000020 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000020 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000021 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000021 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000022 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000022 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000023', 'MN-THM-000027'] edges=['MN-THM-000023', 'MN-THM-000027']
PASS T13f MN-THM-000023 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000022'] edges=['MN-THM-000022']
PASS T13f MN-THM-000023 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000007'] edges=['MN-THM-000007']
PASS T13f MN-THM-000024 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000024 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000025', 'MN-THM-000026', 'MN-THM-000016', 'MN-THM-000028', 'MN-THM-000030', 'MN-THM-000031'] edges=['MN-THM-000016', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000028', 'MN-THM-000030', 'MN-THM-000031']
PASS T13f MN-THM-000025 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024'] edges=['MN-THM-000024']
PASS T13f MN-THM-000025 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000026', 'MN-THM-000016'] edges=['MN-THM-000016', 'MN-THM-000026']
PASS T13f MN-THM-000026 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024', 'MN-THM-000025'] edges=['MN-THM-000024', 'MN-THM-000025']
PASS T13f MN-THM-000026 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000028', 'MN-THM-000031'] edges=['MN-THM-000028', 'MN-THM-000031']
PASS T13f MN-THM-000027 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000002', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000022'] edges=['MN-THM-000002', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000022']
PASS T13f MN-THM-000027 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000028 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024', 'MN-THM-000026', 'MN-THM-000031'] edges=['MN-THM-000024', 'MN-THM-000026', 'MN-THM-000031']
PASS T13f MN-THM-000028 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000029'] edges=['MN-THM-000029']
PASS T13f MN-THM-000029 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000028', 'MN-THM-000031'] edges=['MN-THM-000028', 'MN-THM-000031']
PASS T13f MN-THM-000029 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000035'] edges=['MN-THM-000035']
PASS T13f MN-THM-000030 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024'] edges=['MN-THM-000024']
PASS T13f MN-THM-000030 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000031 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024', 'MN-THM-000026'] edges=['MN-THM-000024', 'MN-THM-000026']
PASS T13f MN-THM-000031 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000028', 'MN-THM-000029'] edges=['MN-THM-000028', 'MN-THM-000029']
PASS T13f MN-THM-000032 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000001'] edges=['MN-THM-000001']
PASS T13f MN-THM-000032 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000033 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000005'] edges=['MN-THM-000005']
PASS T13f MN-THM-000033 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000034 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000034 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000035 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000029'] edges=['MN-THM-000029']
PASS T13f MN-THM-000035 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000036 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000005', 'MN-THM-000010'] edges=['MN-THM-000005', 'MN-THM-000010']
PASS T13f MN-THM-000036 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000041', 'MN-THM-000042'] edges=['MN-THM-000041', 'MN-THM-000042']
PASS T13f MN-THM-000037 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000037 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000038 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000005', 'MN-THM-000001'] edges=['MN-THM-000001', 'MN-THM-000005']
PASS T13f MN-THM-000038 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000039 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000005'] edges=['MN-THM-000005']
PASS T13f MN-THM-000039 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000040', 'MN-THM-000041'] edges=['MN-THM-000040', 'MN-THM-000041']
PASS T13f MN-THM-000040 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000001', 'MN-THM-000005', 'MN-THM-000039'] edges=['MN-THM-000001', 'MN-THM-000005', 'MN-THM-000039']
PASS T13f MN-THM-000040 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000041 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000001', 'MN-THM-000036', 'MN-THM-000039'] edges=['MN-THM-000001', 'MN-THM-000036', 'MN-THM-000039']
PASS T13f MN-THM-000041 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000042 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000001', 'MN-THM-000019', 'MN-THM-000036'] edges=['MN-THM-000001', 'MN-THM-000019', 'MN-THM-000036']
PASS T13f MN-THM-000042 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T14 formal_proofs mathlib_declaration == VerifyClassics.lean #print axioms declarations — lean=['Chebyshev.isEquivalent_psi_id', 'Chebyshev.isEquivalent_theta_id', 'Chebyshev.psi_ge', 'Chebyshev.psi_le', 'Chebyshev.psi_le_const_mul_self', 'Chebyshev.theta_le_log4_mul_x', 'Continuous.deriv_integral', 'EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Fintype.exists_ne_map_eq_of_card_lt', 'Function.cantor_surjective', 'Int.gcd_eq_gcd_ab', 'IsCompact.exists_isMaxOn', 'IsCompact.exists_isMinOn', 'Nat.ModEq.pow_totient', 'Nat.Prime.dvd_mul', 'Nat.Prime.irrational_sqrt', 'Nat.Primes.not_summable_one_div', 'Nat.div_add_mod', 'Nat.exists_prime_lt_and_le_two_mul', "Nat.find_min'", 'Nat.find_spec', 'Nat.forall_exists_prime_gt_and_modEq', 'Nat.infinite_setOfPred_prime', 'Nat.isEquivalent_card_prime_modEq', 'Nat.isEquivalent_primeCounting', 'Nat.mod_lt', 'Nat.primeFactorsList_unique', 'Nat.prime_iff_fac_equiv_neg_one', 'Real.exists_isLUB', 'Real.geom_mean_le_arith_mean2_weighted', 'Real.not_summable_one_div_natCast', 'ZMod.chineseRemainder', 'ZMod.pow_card_sub_one_eq_one', 'abs_real_inner_le_norm', 'add_pow', 'den_dvd_of_is_root', 'exists_deriv_eq_slope', 'exists_deriv_eq_zero', 'exists_hasDerivAt_eq_slope', 'exists_hasDerivAt_eq_zero', 'exists_nat_gt', 'geom_sum_eq', 'hasSum_zeta_two', 'intermediate_value_Icc', 'intervalIntegral.integral_deriv_eq_sub', 'irrational_sqrt_natCast_iff', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'num_dvd_of_is_root', 'riemannZeta_eulerProduct_hasProd', 'tendsto_of_tendsto_of_tendsto_of_le_of_le', "tendsto_of_tendsto_of_tendsto_of_le_of_le'", 'tendsto_subseq_of_bounded'] model=['Chebyshev.isEquivalent_psi_id', 'Chebyshev.isEquivalent_theta_id', 'Chebyshev.psi_ge', 'Chebyshev.psi_le', 'Chebyshev.psi_le_const_mul_self', 'Chebyshev.theta_le_log4_mul_x', 'Continuous.deriv_integral', 'EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Fintype.exists_ne_map_eq_of_card_lt', 'Function.cantor_surjective', 'Int.gcd_eq_gcd_ab', 'IsCompact.exists_isMaxOn', 'IsCompact.exists_isMinOn', 'Nat.ModEq.pow_totient', 'Nat.Prime.dvd_mul', 'Nat.Prime.irrational_sqrt', 'Nat.Primes.not_summable_one_div', 'Nat.div_add_mod', 'Nat.exists_prime_lt_and_le_two_mul', "Nat.find_min'", 'Nat.find_spec', 'Nat.forall_exists_prime_gt_and_modEq', 'Nat.infinite_setOfPred_prime', 'Nat.isEquivalent_card_prime_modEq', 'Nat.isEquivalent_primeCounting', 'Nat.mod_lt', 'Nat.primeFactorsList_unique', 'Nat.prime_iff_fac_equiv_neg_one', 'Real.exists_isLUB', 'Real.geom_mean_le_arith_mean2_weighted', 'Real.not_summable_one_div_natCast', 'ZMod.chineseRemainder', 'ZMod.pow_card_sub_one_eq_one', 'abs_real_inner_le_norm', 'add_pow', 'den_dvd_of_is_root', 'exists_deriv_eq_slope', 'exists_deriv_eq_zero', 'exists_hasDerivAt_eq_slope', 'exists_hasDerivAt_eq_zero', 'exists_nat_gt', 'geom_sum_eq', 'hasSum_zeta_two', 'intermediate_value_Icc', 'intervalIntegral.integral_deriv_eq_sub', 'irrational_sqrt_natCast_iff', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'num_dvd_of_is_root', 'riemannZeta_eulerProduct_hasProd', 'tendsto_of_tendsto_of_tendsto_of_le_of_le', "tendsto_of_tendsto_of_tendsto_of_le_of_le'", 'tendsto_subseq_of_bounded']
PASS T20 community-certification formal proofs carry complete certification evidence (Cycle 23)
PASS T15 challenge_log schema on every theorem (L6)
PASS T16 computational_checks pinned to the recorded run (L5)
PASS T17 Proof Journey Levels 0-2 complete + provenance
PASS T18 guided_paths resolve to model records
PASS T18b guided-path adjacency is edge-backed or motivates
PASS T19 target queue disjoint from admitted theorems
PASS T21 no bare-homepage source URLs

RESULT: ALL TESTS PASS
test_write_record_does_not_touch_the_model (__main__.TestAtomicWriteAndNoMint.test_write_record_does_not_touch_the_model) ... ok
test_write_record_is_atomic_and_valid (__main__.TestAtomicWriteAndNoMint.test_write_record_is_atomic_and_valid) ... ok
test_boundary_derived_without_hardcoded_version (__main__.TestBoundaryAndPaths.test_boundary_derived_without_hardcoded_version) ... ok
test_boundary_from_model_verbatim (__main__.TestBoundaryAndPaths.test_boundary_from_model_verbatim) ... ok
test_unique_run_paths_do_not_collide (__main__.TestBoundaryAndPaths.test_unique_run_paths_do_not_collide) ... ok
test_axiom_reasons_cover_every_test_decl (__main__.TestClassifyResult.test_axiom_reasons_cover_every_test_decl) ... ok
test_genuine_failure_is_fail (__main__.TestClassifyResult.test_genuine_failure_is_fail) ... ok
test_genuine_failure_outranks_infra_error (__main__.TestClassifyResult.test_genuine_failure_outranks_infra_error) ... ok
test_infra_only_is_error_not_fail (__main__.TestClassifyResult.test_infra_only_is_error_not_fail) ... ok
test_no_failures_is_pass (__main__.TestClassifyResult.test_no_failures_is_pass) ... ok
test_pipeline_error_only_is_error (__main__.TestClassifyResult.test_pipeline_error_only_is_error) ... ok
test_sha_mismatch_is_never_downgraded_to_error (__main__.TestClassifyResult.test_sha_mismatch_is_never_downgraded_to_error) ... ok
test_sorry_is_never_downgraded_to_error (__main__.TestClassifyResult.test_sorry_is_never_downgraded_to_error) ... ok
test_137_and_143_are_infra (__main__.TestClassifySubprocessExit.test_137_and_143_are_infra) ... ok
test_exit_0_is_pass (__main__.TestClassifySubprocessExit.test_exit_0_is_pass) ... ok
test_exit_1_is_genuine (__main__.TestClassifySubprocessExit.test_exit_1_is_genuine) ... ok
test_negative_return_code_is_infra (__main__.TestClassifySubprocessExit.test_negative_return_code_is_infra) ... ok
test_none_exit_is_infra (__main__.TestClassifySubprocessExit.test_none_exit_is_infra) ... ok
test_timeout_is_infra (__main__.TestClassifySubprocessExit.test_timeout_is_infra) ... ok
test_counts_trailing_errors_on_same_sha (__main__.TestConsecutiveErrors.test_counts_trailing_errors_on_same_sha) ... ok
test_different_sha_breaks_the_streak (__main__.TestConsecutiveErrors.test_different_sha_breaks_the_streak) ... ok
test_mixed_streak_timeouts_reset_on_non_timeout_error (__main__.TestConsecutiveErrors.test_mixed_streak_timeouts_reset_on_non_timeout_error) ... ok
test_non_timeout_errors_count_toward_error_streak (__main__.TestConsecutiveErrors.test_non_timeout_errors_count_toward_error_streak) ... ok
test_pass_breaks_the_streak (__main__.TestConsecutiveErrors.test_pass_breaks_the_streak) ... ok
test_error_never_requires_mint (__main__.TestMintDecision.test_error_never_requires_mint) ... ok
test_fail_on_verified_proof_requires_mint (__main__.TestMintDecision.test_fail_on_verified_proof_requires_mint) ... ok
test_fail_with_nothing_verified_requires_no_mint (__main__.TestMintDecision.test_fail_with_nothing_verified_requires_no_mint) ... ok
test_pass_never_requires_mint (__main__.TestMintDecision.test_pass_never_requires_mint) ... ok
test_custom_axiom_rejected (__main__.TestParseAxioms.test_custom_axiom_rejected) ... ok
test_duplicate_across_forms_rejected (__main__.TestParseAxioms.test_duplicate_across_forms_rejected) ... ok
test_duplicate_declaration_rejected (__main__.TestParseAxioms.test_duplicate_declaration_rejected) ... ok
test_empty_stdout_rejected (__main__.TestParseAxioms.test_empty_stdout_rejected) ... ok
test_extra_declaration_rejected (__main__.TestParseAxioms.test_extra_declaration_rejected) ... ok
test_missing_declaration_rejected (__main__.TestParseAxioms.test_missing_declaration_rejected) ... ok
test_of_reduce_bool_and_trust_compiler_rejected (__main__.TestParseAxioms.test_of_reduce_bool_and_trust_compiler_rejected) ... ok
test_reordered_axiom_lists (__main__.TestParseAxioms.test_reordered_axiom_lists) ... ok
test_sorry_ax_rejected (__main__.TestParseAxioms.test_sorry_ax_rejected) ... ok
test_stderr_error_rejected (__main__.TestParseAxioms.test_stderr_error_rejected) ... ok
test_stderr_sorry_rejected (__main__.TestParseAxioms.test_stderr_sorry_rejected) ... ok
test_test_lean_expected_axioms (__main__.TestParseAxioms.test_test_lean_expected_axioms) ... ok
test_wrapped_output (__main__.TestParseAxioms.test_wrapped_output) ... ok
test_zero_axiom_form (__main__.TestParseAxioms.test_zero_axiom_form) ... ok
test_axiom_creep_into_find_min_and_div_add_mod_fails (__main__.TestPerDeclMaxAxiomGate.test_axiom_creep_into_find_min_and_div_add_mod_fails) ... ok
test_classical_axiom_regression_into_rfl_decl_fails (__main__.TestPerDeclMaxAxiomGate.test_classical_axiom_regression_into_rfl_decl_fails) ... ok
test_classical_choice_in_bezout_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_classical_choice_in_bezout_fails_tightened_gate) ... ok
test_classical_choice_in_cantor_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_classical_choice_in_cantor_fails_tightened_gate) ... ok
test_classical_choice_in_find_spec_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_classical_choice_in_find_spec_fails_tightened_gate) ... ok
test_classical_choice_in_mod_lt_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_classical_choice_in_mod_lt_fails_tightened_gate) ... ok
test_current_map_passes_max_gate (__main__.TestPerDeclMaxAxiomGate.test_current_map_passes_max_gate) ... ok
test_cycle20_tight_bounds_match_observed_axioms (__main__.TestPerDeclMaxAxiomGate.test_cycle20_tight_bounds_match_observed_axioms) ... ok
test_cycle21_wave3_bounds_match_observed_axioms (__main__.TestPerDeclMaxAxiomGate.test_cycle21_wave3_bounds_match_observed_axioms) ... ok
test_cycle22_bounds_match_observed_axioms (__main__.TestPerDeclMaxAxiomGate.test_cycle22_bounds_match_observed_axioms) ... ok
test_cycle22_missing_bound_is_reported_not_defaulted (__main__.TestPerDeclMaxAxiomGate.test_cycle22_missing_bound_is_reported_not_defaulted) ... ok
test_cycle23_axiom_creep_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_cycle23_axiom_creep_fails_tightened_gate) ... ok
test_cycle23_bounds_match_observed_axioms (__main__.TestPerDeclMaxAxiomGate.test_cycle23_bounds_match_observed_axioms) ... ok
test_dropping_an_axiom_still_passes_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_dropping_an_axiom_still_passes_tightened_gate) ... ok
test_empty_axiom_map_fails_max_gate (__main__.TestPerDeclMaxAxiomGate.test_empty_axiom_map_fails_max_gate) ... ok
test_empty_max_map_with_axioms_fails (__main__.TestPerDeclMaxAxiomGate.test_empty_max_map_with_axioms_fails) ... ok
test_exact_match_is_not_a_gate (__main__.TestPerDeclMaxAxiomGate.test_exact_match_is_not_a_gate) ... ok
test_forbidden_axiom_fails_max_gate (__main__.TestPerDeclMaxAxiomGate.test_forbidden_axiom_fails_max_gate) ... ok
test_future_propext_free_map_passes (__main__.TestPerDeclMaxAxiomGate.test_future_propext_free_map_passes) ... ok
test_global_subset_gate_is_gone (__main__.TestPerDeclMaxAxiomGate.test_global_subset_gate_is_gone) ... ok
test_known_declarations_all_have_explicit_bounds (__main__.TestPerDeclMaxAxiomGate.test_known_declarations_all_have_explicit_bounds) ... ok
test_no_silent_default_max_in_step_4 (__main__.TestPerDeclMaxAxiomGate.test_no_silent_default_max_in_step_4) ... ok
test_primed_declaration_name_parses (__main__.TestPerDeclMaxAxiomGate.test_primed_declaration_name_parses) ... ok
test_propext_regression_into_sum_first_three_fails (__main__.TestPerDeclMaxAxiomGate.test_propext_regression_into_sum_first_three_fails) ... ok
test_quot_sound_regression_into_add_comm_fails (__main__.TestPerDeclMaxAxiomGate.test_quot_sound_regression_into_add_comm_fails) ... ok
test_unknown_declaration_has_no_silent_default_max (__main__.TestPerDeclMaxAxiomGate.test_unknown_declaration_has_no_silent_default_max) ... ok
test_wave3_axiom_creep_fails_tightened_gate (__main__.TestPerDeclMaxAxiomGate.test_wave3_axiom_creep_fails_tightened_gate) ... ok
test_false_exit_1_is_genuine (__main__.TestRealSubprocessClassification.test_false_exit_1_is_genuine) ... ok
test_nonexistent_binary_raises_file_not_found (__main__.TestRealSubprocessClassification.test_nonexistent_binary_raises_file_not_found) ... ok
test_sigkill_gives_negative_return_code (__main__.TestRealSubprocessClassification.test_sigkill_gives_negative_return_code) ... ok
test_sleep_with_short_timeout_raises (__main__.TestRealSubprocessClassification.test_sleep_with_short_timeout_raises) ... ok
test_true_exit_0_is_pass (__main__.TestRealSubprocessClassification.test_true_exit_0_is_pass) ... ok
test_clean_stderr_is_none (__main__.TestStderrSorryScan.test_clean_stderr_is_none) ... ok
test_run_captured_keeps_timeout_stderr (__main__.TestStderrSorryScan.test_run_captured_keeps_timeout_stderr) ... ok
test_run_captured_pass_returns_proc_no_exc (__main__.TestStderrSorryScan.test_run_captured_pass_returns_proc_no_exc) ... ok
test_sorry_ax_in_stderr_found (__main__.TestStderrSorryScan.test_sorry_ax_in_stderr_found) ... ok
test_sorry_in_stderr_found (__main__.TestStderrSorryScan.test_sorry_in_stderr_found) ... ok
test_block_comment_markers_inside_string_preserved (__main__.TestStripComments.test_block_comment_markers_inside_string_preserved) ... ok
test_block_comment_with_sorry_removed (__main__.TestStripComments.test_block_comment_with_sorry_removed) ... ok
test_dashes_inside_string_preserved (__main__.TestStripComments.test_dashes_inside_string_preserved) ... ok
test_line_comment_with_sorry_removed (__main__.TestStripComments.test_line_comment_with_sorry_removed) ... ok
test_line_numbers_preserved (__main__.TestStripComments.test_line_numbers_preserved) ... ok
test_nested_block_comments (__main__.TestStripComments.test_nested_block_comments) ... ok

----------------------------------------------------------------------
Ran 85 tests in 2.072s

OK
[PASS] model suite (T1-T19)
[PASS] pipeline unit suite
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v28.html model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 42 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034', 'MN-THM-000035', 'MN-THM-000036', 'MN-THM-000037', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034', 'MN-THM-000035', 'MN-THM-000036', 'MN-THM-000037', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042']
PASS R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+stability': 0, 'Theorem\\s+8(?!\\.\\d|\\d)': 0, 'Nonlinear\\s+Quantum\\s+Extensions': 0, '\\bThm\\.?\\s*8\\.7\\b': 0} self_test=True
PASS R3 edges count matches model, all endpoints resolve — 104 edges in page, 104 in model, unresolved=[], field errors=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=48
PASS R4 evidence 5 rows per proof, labels + values match model — 42 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('42', '77', '104', '48', '58', '59') expected=(42, 77, 104, 48, 58, 59); 'Data model:' paragraphs=1 (must be 1)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['am-gm', 'angle-sum', 'archimedean', 'basel-problem', 'bertrand', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'chebyshev-bounds', 'completeness', 'crt', 'dirichlet-theorem', 'division-algorithm', 'euclid-lemma', 'euler', 'euler-product', 'evt', 'fermat', 'fermat-last-theorem', 'fta', 'fundamental-theorem-of-calculus', 'geom-sum', 'harmonic', 'ivt', 'mvt', 'pigeonhole', 'poincare-conjecture-3d', 'prime-number-theorem', 'prime-reciprocals', 'primes', 'pythagoras', 'rational-root', 'riemann-hypothesis', 'rolle', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'well-ordering', 'wilson'] visit ids=['am-gm', 'angle-sum', 'archimedean', 'basel-problem', 'bertrand', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'chebyshev-bounds', 'completeness', 'crt', 'dirichlet-theorem', 'division-algorithm', 'euclid-lemma', 'euler', 'euler-product', 'evt', 'fermat', 'fermat-last-theorem', 'fta', 'fundamental-theorem-of-calculus', 'geom-sum', 'harmonic', 'ivt', 'mvt', 'pigeonhole', 'poincare-conjecture-3d', 'prime-number-theorem', 'prime-reciprocals', 'primes', 'pythagoras', 'rational-root', 'riemann-hypothesis', 'rolle', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'well-ordering', 'wilson'] legacy=['am-gm', 'angle-sum', 'archimedean', 'basel-problem', 'bertrand', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'chebyshev-bounds', 'completeness', 'crt', 'dirichlet-theorem', 'division-algorithm', 'euclid-lemma', 'euler', 'euler-product', 'evt', 'fermat', 'fermat-last-theorem', 'fta', 'fundamental-theorem-of-calculus', 'geom-sum', 'harmonic', 'ivt', 'mvt', 'pigeonhole', 'poincare-conjecture-3d', 'prime-number-theorem', 'prime-reciprocals', 'primes', 'pythagoras', 'rational-root', 'riemann-hypothesis', 'rolle', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'well-ordering', 'wilson']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034', 'MN-THM-000035', 'MN-THM-000036', 'MN-THM-000037', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261208T120426692481Z.json (2026-12-08T12:04:26.692294+00:00, sha 0b5338d709bb…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 42 proofs, checkTag derived from dim3
PASS R11 emitted JavaScript parses (node --check on <script> + JSON parse of data blocks) — node --check OK (2 script block(s))
PASS R12 hero + Lean Centre + status-bar copy derived from the model (counts, evidence depth, last verification, manifesto verbatim, avatar once, VerifyClassics examples, axiom audit, run date) — 42 theorems, 42 formalised, 55 formal proofs
PASS R13 desktop graph geometry (LAYOUT glyph boxes + 2-unit margin, zero curve crossings, >=11px titles at 804px, canvas paint order labels last) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R14 graph + inspector interactivity present (canvas, mirror keyboard list, cones, pin-path, 7 tabs, levels, query box, filters) — 56 fragments + 7 tabs + levels ok
PASS R15 field-filter parity (options derived from the model: set equality, "All areas" first, model == page, both selects agree) — 42 fields, options == model fields ['Number theory', 'Algebra & series', 'Geometry', 'Combinatorics', 'Set theory & logic', 'Analysis']
PASS R16 narrow portrait layout (zero hard geometry violations, >=11px titles at 350px, aspect-fit stage, scroll pass-through) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R17 Research Lab segregation + honesty (disjoint ids, counts exclude preprints, banner verbatim, per-item chips + statements, quarantine regexes, RL-036 failure stated) — 39 preprints, 6 with Lean bundles, 0 human-refereed
PASS R18 AI/SI Breakthroughs guards (schema, two distinct sources, status enum, sourced numbers, Banzai bubbles verbatim, segregation, no proof language) — 14 breakthroughs, bubbles verbatim, sources linked
PASS R19 six-layer evidence derivations recomputed (layers, strength, depth, gate, status bar) — 42 theorems recomputed, bar matches
PASS R20 Established gate integrity in rendered data — gate counts {'ESTABLISHED': 42, 'UNDER_CHALLENGE': 0, 'NOT_ESTABLISHED': 0}
PASS R21 graph structural contract + cones vs Python BFS + concept-link hierarchy (Cycle 24 Inc 3) — cones + pin rows match BFS
PASS R22 View-in-Lean links pinned + Lean Centre queue — 58 queue rows, all permalinks pinned
PASS R23 query engine catalogue + Node suites + queue embed + Inc 3 derived resolution (Cycle 24 Inc 3) — catalogue + 6 Node suites pass; every theorem resolves from an unaccented query; qLandmarks/qKnockout agree with the graph
PASS R24 light-mode WCAG AA contrast + toggle persistence — all light pairs >= 4.5
PASS R25 Cycle 21 Part A live-test fix bundle — focus/search/refit/hash/evidence/redraw/copy guards pass
PASS R26 Cycle 22 paths/clusters/polish bundle — stepper+clusters+companion pass; synthetic30 f={'desktop': 26, 'narrow': 55}
PASS R27 Cycle 22 live-fix init-order counter/cluster refresh contract — counter/chips/mirror consistent pre+post init, toggles/search/filter refresh, deferred layout ok
PASS R28a knockout blast radius == model BFS + caveat + collapse-all (Cycle 23) — JS blastRadius matches Python BFS for bezout=16, completeness=8, cantor=0, well-ordering=18, c-contra=30, c-div=20, sqrt2=1, fta=9
PASS R28b proof route comparator data + badge honesty (Cycle 23) — routes == model proofs for all theorems (31 multi-route), verified flags re-derived, badge strings + WS-D checker pass
PASS R28c Beginner's Guide Learn: symbol coverage, example occurrence, links, truth bar (Cycle 23) — 88 model symbols covered, 150 theorem links resolve, examples occur, negation intact, exercise arithmetic recomputed
PASS R28d L4 attestation rule: shipped tree cannot self-certify (Cycle 23) — example attestation unconfirmed, L4 present only for 3 community-certified landmark(s) (absent for all other theorems), replay script + break-tests pass
PASS R29 copyright/licence footer + Contribute form + truth bar (Cycle 24 Inc 1) — footer copyright/public-math notice verbatim, Contribute form URL + terms present, zero affirmative 'human checked' claims
PASS R30 community-certification L3/L4 honesty + RH deepening + pilot-title ban + route-card strip (Cycle 24 Inc 2-3) — 3 community theorems carry the not-locally-checked boundary; RH L3 verified fragments present; zero affirmative 'human checked' in RH L3
PASS R31 Batch A honesty fragments + citation + tab cue + glossary (Cycle 24 Inc 3) — six Batch A honesty notes verbatim; citation format exact; tab fade + Inc 3 glossary present
PASS R32 Inc 4 honesty fragments + Banzai cut-out (Cycle 24 Inc 4) — PNT/Dirichlet honesty notes verbatim; Banzai is the transparent cut-out (no white box, no plate)
PASS R34 Theme Increment integrity (Cycle 24 Theme) — Observatory tokens pinned, offline, reduced-motion, micro-arcs/orbits from model data, layout untouched
PASS R35 load-time execution guard (Cycle 24 Theme live-check fix) — page executes clean (0 pageerrors, every card/chip/link lands, filters+Ask+deep links ok); weight 1933577B of 2600000B budget (headroom 666423B); perf settle=933ms firstPaint=640ms tab=21ms detail=198ms frame=6.85ms

RESULT: ALL CHECKS PASS
[PASS] generated-HTML suite (R0-R35)
latest.json: PASS — run-20261208T120426692481Z.json (2026-12-08T12:04:26.692294+00:00)
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v28.html model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 42 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034', 'MN-THM-000035', 'MN-THM-000036', 'MN-THM-000037', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034', 'MN-THM-000035', 'MN-THM-000036', 'MN-THM-000037', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042']
PASS R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+stability': 0, 'Theorem\\s+8(?!\\.\\d|\\d)': 0, 'Nonlinear\\s+Quantum\\s+Extensions': 0, '\\bThm\\.?\\s*8\\.7\\b': 0} self_test=True
PASS R3 edges count matches model, all endpoints resolve — 104 edges in page, 104 in model, unresolved=[], field errors=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=48
PASS R4 evidence 5 rows per proof, labels + values match model — 42 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('42', '77', '104', '48', '58', '59') expected=(42, 77, 104, 48, 58, 59); 'Data model:' paragraphs=1 (must be 1)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['am-gm', 'angle-sum', 'archimedean', 'basel-problem', 'bertrand', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'chebyshev-bounds', 'completeness', 'crt', 'dirichlet-theorem', 'division-algorithm', 'euclid-lemma', 'euler', 'euler-product', 'evt', 'fermat', 'fermat-last-theorem', 'fta', 'fundamental-theorem-of-calculus', 'geom-sum', 'harmonic', 'ivt', 'mvt', 'pigeonhole', 'poincare-conjecture-3d', 'prime-number-theorem', 'prime-reciprocals', 'primes', 'pythagoras', 'rational-root', 'riemann-hypothesis', 'rolle', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'well-ordering', 'wilson'] visit ids=['am-gm', 'angle-sum', 'archimedean', 'basel-problem', 'bertrand', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'chebyshev-bounds', 'completeness', 'crt', 'dirichlet-theorem', 'division-algorithm', 'euclid-lemma', 'euler', 'euler-product', 'evt', 'fermat', 'fermat-last-theorem', 'fta', 'fundamental-theorem-of-calculus', 'geom-sum', 'harmonic', 'ivt', 'mvt', 'pigeonhole', 'poincare-conjecture-3d', 'prime-number-theorem', 'prime-reciprocals', 'primes', 'pythagoras', 'rational-root', 'riemann-hypothesis', 'rolle', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'well-ordering', 'wilson'] legacy=['am-gm', 'angle-sum', 'archimedean', 'basel-problem', 'bertrand', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'chebyshev-bounds', 'completeness', 'crt', 'dirichlet-theorem', 'division-algorithm', 'euclid-lemma', 'euler', 'euler-product', 'evt', 'fermat', 'fermat-last-theorem', 'fta', 'fundamental-theorem-of-calculus', 'geom-sum', 'harmonic', 'ivt', 'mvt', 'pigeonhole', 'poincare-conjecture-3d', 'prime-number-theorem', 'prime-reciprocals', 'primes', 'pythagoras', 'rational-root', 'riemann-hypothesis', 'rolle', 'sqrt-p', 'sqrt2', 'squeeze', 'sum', 'well-ordering', 'wilson']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026', 'MN-THM-000027', 'MN-THM-000028', 'MN-THM-000029', 'MN-THM-000030', 'MN-THM-000031', 'MN-THM-000032', 'MN-THM-000033', 'MN-THM-000034', 'MN-THM-000035', 'MN-THM-000036', 'MN-THM-000037', 'MN-THM-000038', 'MN-THM-000039', 'MN-THM-000040', 'MN-THM-000041', 'MN-THM-000042']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261208T120426692481Z.json (2026-12-08T12:04:26.692294+00:00, sha 0b5338d709bb…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 42 proofs, checkTag derived from dim3
PASS R11 emitted JavaScript parses (node --check on <script> + JSON parse of data blocks) — node --check OK (2 script block(s))
PASS R12 hero + Lean Centre + status-bar copy derived from the model (counts, evidence depth, last verification, manifesto verbatim, avatar once, VerifyClassics examples, axiom audit, run date) — 42 theorems, 42 formalised, 55 formal proofs
PASS R13 desktop graph geometry (LAYOUT glyph boxes + 2-unit margin, zero curve crossings, >=11px titles at 804px, canvas paint order labels last) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R14 graph + inspector interactivity present (canvas, mirror keyboard list, cones, pin-path, 7 tabs, levels, query box, filters) — 56 fragments + 7 tabs + levels ok
PASS R15 field-filter parity (options derived from the model: set equality, "All areas" first, model == page, both selects agree) — 42 fields, options == model fields ['Number theory', 'Algebra & series', 'Geometry', 'Combinatorics', 'Set theory & logic', 'Analysis']
PASS R16 narrow portrait layout (zero hard geometry violations, >=11px titles at 350px, aspect-fit stage, scroll pass-through) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R17 Research Lab segregation + honesty (disjoint ids, counts exclude preprints, banner verbatim, per-item chips + statements, quarantine regexes, RL-036 failure stated) — 39 preprints, 6 with Lean bundles, 0 human-refereed
PASS R18 AI/SI Breakthroughs guards (schema, two distinct sources, status enum, sourced numbers, Banzai bubbles verbatim, segregation, no proof language) — 14 breakthroughs, bubbles verbatim, sources linked
PASS R19 six-layer evidence derivations recomputed (layers, strength, depth, gate, status bar) — 42 theorems recomputed, bar matches
PASS R20 Established gate integrity in rendered data — gate counts {'ESTABLISHED': 42, 'UNDER_CHALLENGE': 0, 'NOT_ESTABLISHED': 0}
PASS R21 graph structural contract + cones vs Python BFS + concept-link hierarchy (Cycle 24 Inc 3) — cones + pin rows match BFS
PASS R22 View-in-Lean links pinned + Lean Centre queue — 58 queue rows, all permalinks pinned
PASS R23 query engine catalogue + Node suites + queue embed + Inc 3 derived resolution (Cycle 24 Inc 3) — catalogue + 6 Node suites pass; every theorem resolves from an unaccented query; qLandmarks/qKnockout agree with the graph
PASS R24 light-mode WCAG AA contrast + toggle persistence — all light pairs >= 4.5
PASS R25 Cycle 21 Part A live-test fix bundle — focus/search/refit/hash/evidence/redraw/copy guards pass
PASS R26 Cycle 22 paths/clusters/polish bundle — stepper+clusters+companion pass; synthetic30 f={'desktop': 26, 'narrow': 55}
PASS R27 Cycle 22 live-fix init-order counter/cluster refresh contract — counter/chips/mirror consistent pre+post init, toggles/search/filter refresh, deferred layout ok
PASS R28a knockout blast radius == model BFS + caveat + collapse-all (Cycle 23) — JS blastRadius matches Python BFS for bezout=16, completeness=8, cantor=0, well-ordering=18, c-contra=30, c-div=20, sqrt2=1, fta=9
PASS R28b proof route comparator data + badge honesty (Cycle 23) — routes == model proofs for all theorems (31 multi-route), verified flags re-derived, badge strings + WS-D checker pass
PASS R28c Beginner's Guide Learn: symbol coverage, example occurrence, links, truth bar (Cycle 23) — 88 model symbols covered, 150 theorem links resolve, examples occur, negation intact, exercise arithmetic recomputed
PASS R28d L4 attestation rule: shipped tree cannot self-certify (Cycle 23) — example attestation unconfirmed, L4 present only for 3 community-certified landmark(s) (absent for all other theorems), replay script + break-tests pass
PASS R29 copyright/licence footer + Contribute form + truth bar (Cycle 24 Inc 1) — footer copyright/public-math notice verbatim, Contribute form URL + terms present, zero affirmative 'human checked' claims
PASS R30 community-certification L3/L4 honesty + RH deepening + pilot-title ban + route-card strip (Cycle 24 Inc 2-3) — 3 community theorems carry the not-locally-checked boundary; RH L3 verified fragments present; zero affirmative 'human checked' in RH L3
PASS R31 Batch A honesty fragments + citation + tab cue + glossary (Cycle 24 Inc 3) — six Batch A honesty notes verbatim; citation format exact; tab fade + Inc 3 glossary present
PASS R32 Inc 4 honesty fragments + Banzai cut-out (Cycle 24 Inc 4) — PNT/Dirichlet honesty notes verbatim; Banzai is the transparent cut-out (no white box, no plate)
PASS R34 Theme Increment integrity (Cycle 24 Theme) — Observatory tokens pinned, offline, reduced-motion, micro-arcs/orbits from model data, layout untouched
PASS R35 load-time execution guard (Cycle 24 Theme live-check fix) — page executes clean (0 pageerrors, every card/chip/link lands, filters+Ask+deep links ok); weight 1933577B of 2600000B budget (headroom 666423B); perf settle=801ms firstPaint=519ms tab=23ms detail=179ms frame=7.07ms

RESULT: ALL CHECKS PASS
RESULT: FRESH — generated-prototype-v28.html matches the model and latest.json.
[PASS] committed HTML freshness
THEOREMS
--------
MN-THM-000001  Infinitude of Primes  [PROVED]  level 2  number theory
    author: ['MN-CON-000001']  |  date: c. 300 BCE
    proofs: MN-PRF-000001 (main), MN-PRF-000002 (independent_route), MN-PRF-000003 (independent_route), MN-PRF-000004 (variant)
MN-THM-000002  Irrationality of √2  [PROVED]  level 3  number theory
    author: Unknown — traditionally attributed to the Pythagoreans. Shown as unknown rather than guessing. Aristotle (Prior Analytics I.23, c. 350 BCE) is the earliest surviving textual witness citing an already-known odd/even reductio, NOT its discoverer/author; c. 350 BCE is a standard scholarly date estimate, not stated in the text.  |  date: Earliest surviving reference in Aristotle, Prior Analytics I.23 (c. 350 BCE — standard scholarly estimate, not stated in the text)
    proofs: MN-PRF-000005 (main), MN-PRF-000006 (independent_route)
MN-THM-000003  Sum of the First n Numbers, by Induction  [PROVED]  level 3  algebra
    author: Unknown (result known since antiquity; the induction proof is the standard modern form). The famous classroom anecdote about the young Gauss is a story, not a traceable proof record, so it is not used as evidence here.  |  date: Unknown for the original result
    proofs: MN-PRF-000007 (main), MN-PRF-000008 (independent_route), MN-PRF-000009 (independent_route)
MN-THM-000004  Pythagorean Theorem  [PROVED]  level 1  geometry
    author: Euclid (proof as recorded in Elements I.47/I.48, c. 300 BCE); the result was known in several ancient cultures — the relation was known to Old Babylonians ca. 1900–1600 BCE (Plimpton 322). I.47 is "often called the Pythagorean theorem, called so by Proclus and others centuries after Pythagoras"; per Proclus the specific proof in the Elements is Euclid's own. Pythagorean attribution is traditional/via Proclus, not Pythagoras's own proof. No single inventor is named because none can be traced.  |  date: c. 300 BCE for Euclid's proof, Elements Book I, Proposition 47 (forward) and Proposition 48 (converse)
    proofs: MN-PRF-000010 (main), MN-PRF-000011 (independent_route), MN-PRF-000012 (independent_route)
MN-THM-000005  Fundamental Theorem of Arithmetic  [PROVED]  level 3  number theory
    author: Euclid proved the pieces (Euclid's lemma, Elements VII.30; uniqueness for least multiples, IX.14, c. 300 BCE); Carl Friedrich Gauss gave the first explicit full statement and proof of uniqueness, Disquisitiones Arithmeticae §16 (1801). Credited to both, in that order — Euclid for the foundations, Gauss for the theorem as stated.  |  date: c. 300 BCE (Euclid); 1801 (Gauss, explicit full statement and proof)
    proofs: MN-PRF-000013 (main)
MN-THM-000006  Euclid's Lemma  [PROVED]  level 3  number theory
    author: Euclid, Elements Book VII, Proposition 30 (c. 300 BCE) — the earliest surviving statement and proof; the lemma is named after Euclid and is the key step in the uniqueness proof of the fundamental theorem of arithmetic.  |  date: c. 300 BCE
    proofs: MN-PRF-000014 (main)
MN-THM-000007  Bézout's Identity  [PROVED]  level 3  number theory
    author: Claude Gaspard Bachet de Méziriac first noticed it for integers (Problèmes plaisants et délectables, 1624); Étienne Bézout generalised it to polynomials (Théorie générale des équations algébriques, 1779) — hence the name. The identity is the key step in the Bézout proof of Euclid's lemma (MN-THM-000006).  |  date: 1624 / 1779
    proofs: MN-PRF-000015 (main)
MN-THM-000008  Fermat's Little Theorem  [PROVED]  level 3  number theory
    author: Pierre de Fermat stated it in a letter to Frénicle de Bessy, 18 Oct 1640, without proof; Leonhard Euler gave the first published proof in 1736 (Theorematum Quorundam ad Numeros Primos Spectantium Demonstratio, Commentarii Academiae Scientiarum Imperialis Petropolitanae 8, pp. 141–146). Leibniz had virtually the same proof in an unpublished manuscript from before 1683.  |  date: 1640 / 1736
    proofs: MN-PRF-000016 (main)
MN-THM-000009  Sum of Angles of a Triangle  [PROVED]  level 1  geometry
    author: Euclid's Elements I.32 (c. 300 BCE) is the earliest surviving written proof. Proclus, in his Commentary on Euclid's Elements Book I, attributes the theorem to the Pythagoreans — the same attribution nuance as I.47 (Pythagoras): the discovery may be older than the written proof, but Euclid's text is the first proof we still have.  |  date: c. 300 BCE
    proofs: MN-PRF-000017 (main)
MN-THM-000010  Sum of a Geometric Series  [PROVED]  level 3  algebra
    author: Euclid's Elements IX.35 (c. 300 BCE) is the earliest surviving general finite proof of the geometric sum — stated for numbers in continued proportion and proved by Euclid's own route. The multiply-and-subtract (telescoping) proof used in modern textbooks is the same result in algebraic dress.  |  date: c. 300 BCE
    proofs: MN-PRF-000018 (main)
MN-THM-000011  Pigeonhole Principle  [PROVED]  level 1  combinatorics
    author: The principle's first written reference is Jean Leurechon's Selectæ Propositiones (1622); Peter Gustav Lejeune Dirichlet gave it its first formal treatment in 1834 under the name Schubfachprinzip ('drawer principle'), using it in Diophantine approximation. Both sources below agree on this history.  |  date: 1622 (first written reference); 1834 (Dirichlet's formal treatment)
    proofs: MN-PRF-000019 (main)
MN-THM-000012  Binomial Theorem  [PROVED]  level 3  algebra
    author: The theorem's first appearance is credited to al-Karajī (c. 1000), whose now-lost book contained the binomial theorem and a table of binomial coefficients; al-Samawʾal's al-Bāhir (12th century) states it explicitly. Blaise Pascal's Traité du triangle arithmétique (1654) gave the first rigorous proof, by complete induction. Special cases are far older — Euclid's Elements gives n = 2 geometrically (4th century BCE) and the coefficient triangle appears in Piṅgala's and Halāyudha's work on Sanskrit prosody. Newton's generalised binomial theorem (1664–65), for fractional and negative exponents, is a different theorem and is not recorded here.  |  date: c. 1000 (first appearance); 1654 (rigorous proof)
    proofs: MN-PRF-000020 (main), MN-PRF-000022 (independent_route)
MN-THM-000013  Cantor's Theorem  [PROVED]  level 3  set theory
    author: Georg Cantor published the diagonal argument in 1891 ('Ueber eine elementare Frage der Mannigfaltigkeitslehre', Jahresbericht der Deutschen Mathematiker-Vereinigung 1, 75–78), including the general proposition that for any given set there is a set of larger cardinality. His first proof that the reals are uncountable (1874) used a different, nested-interval argument.  |  date: 1891
    proofs: MN-PRF-000021 (main)
MN-THM-000014  Divergence of the Harmonic Series  [PROVED]  level 3  analysis
    author: Nicole Oresme first proved the divergence in the 14th century (Wikipedia: 'first proven in 1350 by Nicole Oresme'; MathWorld: 'first demonstrated by Nicole d'Oresme (ca. 1323-1382), but was mislaid for several centuries'). The result was proved again by Pietro Mengoli in 1647, by Johann Bernoulli in 1687, and by Jakob Bernoulli shortly thereafter (MathWorld, citing Derbyshire 2004).  |  date: c. 1350
    proofs: MN-PRF-000023 (main), MN-PRF-000024 (independent_route)
MN-THM-000015  AM–GM Inequality  [PROVED]  level 2  algebra
    author: The two-variable case is implicit in Euclid's Elements, Book V, Proposition 25 (Wikipedia). The general inequality's classical proof is Augustin-Louis Cauchy's forward–backward induction, in his Cours d'analyse (1821, Note II, Theorem 17, pp. 457–459 — Wikipedia; Brilliant states the proof as Cauchy's). No single inventor of the two-variable inequality is claimed.  |  date: 1821 (Cauchy's general proof); two-variable case implicit in Euclid, Elements V.25
    proofs: MN-PRF-000025 (main), MN-PRF-000026 (independent_route)
MN-THM-000016  Intermediate Value Theorem  [PROVED]  level 4  analysis
    author: Bernard Bolzano first proved the theorem in 1817 (Wikipedia: 'The theorem was first proved by Bernard Bolzano in 1817'; UCLA notes: 'the classical result dating back to B. Bolzano in 1817 (although attributions to K. Weierstrass are made as well)'). His Rein analytischer Beweis (Gottlieb Haase, Prague, 1817) is the primary source (MN-SRC-000045): between any two values giving opposite-sign results lies a real root.  |  date: 1817
    proofs: MN-PRF-000027 (main), MN-PRF-000028 (independent_route)
MN-THM-000017  Wilson's Theorem  [PROVED]  level 3  number theory
    author: First stated by Ibn al-Haytham c. 1000 (Wikipedia; Poritz: 'first stated by Ibn al-Haytham nearly 800 years earlier'). Edward Waring announced it in 1770 crediting his student John Wilson — hence the name — but Wilson neither stated it first nor proved it, so he is credited here in this note rather than as a contributor. Joseph-Louis Lagrange gave the first proof in 1771 (Nouveaux Mémoires, Berlin, vol. 2, pp. 125–137).  |  date: c. 1000 (first stated); first proof 1771
    proofs: MN-PRF-000029 (main), MN-PRF-000030 (independent_route)
MN-THM-000018  Chinese Remainder Theorem  [PROVED]  level 3  number theory
    author: The remainder problem appears in the Sunzi Suanjing (3rd–5th century CE): 'there are things whose number is unknown; repeatedly divided by 3 the remainder is 2, by 5 the remainder is 3, by 7 the remainder is 2' (answer 23). Sunzi's text gives a method for that problem, not a theorem in the modern sense. The complete general solution (Da-yan-shu) is Qin Jiushao's, 1247 (Wikipedia).  |  date: 3rd–5th century CE (problem); complete solution 1247
    proofs: MN-PRF-000031 (main), MN-PRF-000032 (independent_route)
MN-THM-000019  Euler's Totient Theorem  [PROVED]  level 3  number theory
    author: Leonhard Euler published the generalisation in 1763 (Theorema 11, Novi Commentarii academiae scientiarum Petropolitanae 8, p. 102), having proved Fermat's little theorem in 1736 (Wikipedia). Euler's own 1763 proof differs in detail from the modern permutation presentation recorded here (Conrad, footnote 4).  |  date: 1763
    proofs: MN-PRF-000033 (main), MN-PRF-000034 (independent_route)
MN-THM-000020  Rational Root Theorem  [PROVED]  level 3  algebra
    author: Author unknown — no traced first proof is claimed. Encyclopaedia Britannica: 'René Descartes is usually credited with devising the test' (MN-SRC-000055); that credit is recorded here, but it does not establish a first proof, so the author stays 'unknown' plainly. (A Girard 1629 attribution was searched for this admission and not sourced for this theorem specifically, so it is not claimed.)  |  date: unknown (Descartes credited with devising the test, 17th century)
    proofs: MN-PRF-000035 (main), MN-PRF-000036 (independent_route)
MN-THM-000021  Cauchy–Schwarz Inequality  [PROVED]  level 4  analysis
    author: Augustin-Louis Cauchy published the sums form in 1821; Viktor Bunyakovsky the integral form in 1859; Hermann Schwarz gave the modern integral proof in 1888 (Wikipedia — the Cycle 21 brief said 1885; the sourced date 1888 is used and the discrepancy recorded). Cauchy reuses the existing contributor record MN-CON-000015.  |  date: 1821 (sums); 1859 / 1888 (integrals)
    proofs: MN-PRF-000037 (main), MN-PRF-000038 (independent_route)
MN-THM-000022  Well-Ordering Principle  [PROVED]  level 2  set theory
    author: Author unknown — no traced first proof is claimed. The well-ordering principle is a classical property of ℕ, equivalent to mathematical induction: Wikipedia notes that in Peano arithmetic it 'is derived from the principle of mathematical induction, which is itself taken as basic', and Brilliant proves the equivalence in both directions. It is not the set-theoretic well-ordering theorem (every set can be well-ordered, equivalent to the axiom of choice) — Brilliant's disambiguation is recorded to keep the two apart.  |  date: unknown (classical property of the natural numbers, equivalent to induction)
    proofs: MN-PRF-000039 (main), MN-PRF-000040 (independent_route)
MN-THM-000023  Division Algorithm  [PROVED]  level 2  number theory
    author: Author unknown — no traced first proof is claimed. Division by repeated subtraction is implicit in Euclid's Elements VII (c. 300 BCE): propositions VII.1–2 find the greatest common measure by anthyphairesis, 'the less being continually subtracted in turn from the greater', and the Book VII gcd machinery built on it underlies later results such as VII.30. Wikipedia is explicit that Euclid apparently did not know the existence-and-uniqueness theorem as stated ('the only computation method that he knew was the division by repeated subtraction'); the stated theorem with uniqueness is the later textbook form (e.g. Burton 2010, Elementary Number Theory, pp. 17–19, cited by Wikipedia). The name 'Euclidean division' itself is 20th-century (Wikipedia).  |  date: unknown (implicit in Euclid, Elements VII, c. 300 BCE; stated form later)
    proofs: MN-PRF-000041 (main), MN-PRF-000042 (independent_route)
MN-THM-000024  Completeness of the Real Numbers  [PROVED]  level 4  analysis
    author: Bernard Bolzano (MN-CON-000016, existing contributor) first recognised the importance of the least-upper-bound property in his 1817 Rein analytischer Beweis (Wikipedia), whose intermediate-value proof rests on a least-upper-bound principle. Richard Dedekind (MN-CON-000023) and Georg Cantor (MN-CON-000013, existing contributor) independently constructed ℝ in 1872 — Dedekind by cuts (Continuity and Irrational Numbers, 1872: 'to every definite cut there corresponds a definite rational or irrational number'), Cantor by fundamental (Cauchy) sequences (Mathematische Annalen 5, 1872) — turning completeness from an assumed principle into a proved theorem about the constructed reals. (Cuts had been anticipated by Joseph Bertrand in 1849; Dedekind's 1872 construction is the recorded one.)  |  date: 1817 (Bolzano); 1872 (Dedekind, Cantor)
    proofs: MN-PRF-000043 (main), MN-PRF-000044 (independent_route)
MN-THM-000025  Archimedean Property  [PROVED]  level 4  analysis
    author: Eudoxus of Cnidus (MN-CON-000024; c. 390–c. 340 BCE, 4th century BCE) is credited by Archimedes himself: the property is Elements V Definition 4 ('Magnitudes are said to have a ratio to one another which can, when multiplied, exceed one another') and 'Because Archimedes credited it to Eudoxus of Cnidus it is also known as the "Theorem of Eudoxus"' (Wikipedia). Archimedes (MN-CON-000025; c. 287–c. 212 BCE) states it as Axiom V of On the Sphere and Cylinder; Zakon credits Archimedes as 'first to observe' the yardstick form. Otto Stolz gave it the name 'Archimedean' in the 1880s (Wikipedia; the Cycle 22 brief said 1883 — the opened source gives the decade, recorded here).  |  date: c. 4th century BCE (Eudoxus); c. 225 BCE (Archimedes)
    proofs: MN-PRF-000045 (main), MN-PRF-000046 (independent_route)
MN-THM-000026  Bolzano–Weierstrass Theorem  [PROVED]  level 4  analysis
    author: Bernard Bolzano (MN-CON-000016, existing contributor) first proved the theorem in 1817 as a lemma in the proof of the intermediate value theorem; 'some fifty years later the result was identified as significant in its own right, and proven again by Weierstrass' (Wikipedia). Karl Weierstrass (MN-CON-000026) gave the independent proof in the 1860s; Boman & Rogers state the theorem was 'introduced by Bernhard Bolzano and, later, independently proven by Karl Weierstrass'.  |  date: 1817 (Bolzano); 1860s (Weierstrass)
    proofs: MN-PRF-000047 (main), MN-PRF-000048 (independent_route)
MN-THM-000027  Irrationality of √p for Prime p  [PROVED]  level 3  number theory
    author: Author unknown — no traced first proof is claimed. The theorem is the uniform generalisation of the classical √2 result (MN-THM-000002, earliest surviving reference Aristotle, Prior Analytics I.23); the recorded sources present it as the standard valuation argument from unique factorisation, with no single originator named.  |  date: unknown (standard consequence of unique factorisation; the √2 case is classical — see MN-THM-000002)
    proofs: MN-PRF-000049 (main), MN-PRF-000050 (independent_route)
MN-THM-000028  Rolle's Theorem  [PROVED]  level 4  analysis
    author: Named after Michel Rolle, whose 1691 proof covered only polynomial functions and did not use differential calculus (which he then considered fallacious); the general theorem was first proved by Cauchy in 1823 as a corollary of a proof of the mean value theorem. Bhāskara II stated an early form in the 12th century without a modern formal proof (MN-SRC-000071). The recorded main proof is the modern extreme-value + Fermat organisation.  |  date: 1691 (Rolle, polynomial case); general theorem first proved by Cauchy, 1823
    proofs: MN-PRF-000051 (main), MN-PRF-000052 (independent_route)
MN-THM-000029  Mean Value Theorem  [PROVED]  level 4  analysis
    author: Lagrange's mean value theorem: Lagrange introduced the theorem (and the f′ notation) in Théorie des fonctions analytiques (1797), where his proof ran through power series; the modern form was stated and proved by Cauchy in 1823. A special case for inverse interpolation of the sine was described by Parameshvara (1380–1460) (MN-SRC-000073). The recorded main proof is the standard reduction to Rolle.  |  date: 1797 (Lagrange); modern form stated and proved by Cauchy, 1823
    proofs: MN-PRF-000053 (main), MN-PRF-000054 (independent_route)
MN-THM-000030  Squeeze Theorem  [PROVED]  level 4  analysis
    author: Author unknown plainly. The squeezing idea was first used geometrically by Archimedes and Eudoxus in computing π and was formulated in modern terms by Gauss (MN-SRC-000074); no traced first proof of the ε–N limit statement is claimed, so no author is credited.  |  date: unknown (geometric squeeze used by Archimedes and Eudoxus for π; modern limit formulation attributed to Gauss — no traced first proof of the limit statement is claimed)
    proofs: MN-PRF-000055 (main), MN-PRF-000056 (independent_route)
MN-THM-000031  Extreme Value Theorem  [PROVED]  level 4  analysis
    author: Originally proved by Bernard Bolzano in the 1830s in Function Theory (unpublished until 1930); both his boundedness and attainment arguments involved what is now the Bolzano–Weierstrass theorem. Weierstrass independently gave the compact-space formulation in 1860: a continuous function from a non-empty compact space to ℝ attains its maximum and minimum (MN-SRC-000076). The recorded main proof is Bolzano's sequence route; the independent route is Weierstrass's compact-image route, which is also Mathlib's.  |  date: 1830s (Bolzano, Function Theory, unpublished until 1930); 1860 (Weierstrass)
    proofs: MN-PRF-000057 (main), MN-PRF-000058 (independent_route)
MN-THM-000032  Riemann Hypothesis  [PROVED]  level 4  number theory
    author: Bernhard Riemann (MN-CON-000029) posed the hypothesis in 1859 (Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse). It was proved in November 2026 by Levent Alpöge (MN-CON-000028, Anthropic), working with Claude (MN-AGT-000002): Alpöge's Remark (20 Nov 2026) states 'I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis' and 'Claude and I have also formalized the arguments without assumptions', with Claude suggesting the theta-lift chain length √X and carrying toy-setting insights to full arguments in tens of cases, under Alpöge's guidance. The Lean FRO and Mathlib Initiative certified the statement and proof on 21 Nov 2026; Andrew Sutherland (MN-CON-000031, MIT) independently verified the original proof and, on 25–26 Nov 2026, the shorter readable (~300,000 lines) and compact (~76,000 lines) editions by Luke Sernau (MN-CON-000030) with Anthropic colleagues and Claude. No complete human-readable proof exists yet (as of 3 Dec 2026); the Clay Mathematics Institute's prize process is separate and undecided.  |  date: 20 Nov 2026
    proofs: MN-PRF-000059 (main)
MN-THM-000033  Fermat's Last Theorem  [PROVED]  level 4  number theory
    author: Proposed by Pierre de Fermat c.1637. Proved by Andrew Wiles with Richard Taylor (announced 1993; gap found; completed and published 1995, Annals of Mathematics 141(3)). Formalised in Lean by Anthropic's Claude agents (released 4 Sept 2026), following the Darmon–Diamond–Taylor exposition; independently compiled and verified by Kevin Buzzard (Imperial College London).  |  date: 1995
    proofs: MN-PRF-000060 (main)
MN-THM-000034  Poincaré Conjecture (Three-Dimensional)  [PROVED]  level 4  geometry
    author: Proposed by Henri Poincaré (1904). Proved by Grigori Perelman (2002–03), completing Richard Hamilton's Ricci-flow programme; Clay Millennium Prize awarded 2010 (declined). Formalised in Lean twice independently in autumn 2026: Qin–Liao–Khaitan–Chow (27 Sept 2026) and FrenzyMath (6 Oct 2026, Morgan–Tian route); independently rebuilt and kernel-replayed by Deep Bhattacharjee (10 Oct 2026).  |  date: 2003
    proofs: MN-PRF-000061 (main)
MN-THM-000035  Fundamental Theorem of Calculus  [PROVED]  level 4  analysis
    author: The first published proof is James Gregory's (Geometriae Pars Universalis, 1668), a geometric form of Part 1; Isaac Barrow's Lectiones Geometricae (1670) contains the inverse relationship between tangents and areas. Newton and Leibniz independently built the general analytic theory in the 1670s–80s (Leibniz published 1684). The theorem is often credited to Newton and Leibniz alone, but the published record starts with Gregory (MN-SRC-000102).  |  date: 1668 (Gregory); 1670 (Barrow); 1684 (Leibniz, published)
    proofs: MN-PRF-000062 (main), MN-PRF-000063 (independent_route)
MN-THM-000036  Euler's Product Formula for ζ(s)  [PROVED]  level 3  number theory
    author: Euler, 1737 (Variae observationes circa series infinitas, presented 1737, published 1744): the product identity for the zeta series. The recorded main route is the modern geometric-series presentation; Euler's own sieve-removal proof is the independent route.  |  date: 1737 (presented); 1744 (published)
    proofs: MN-PRF-000064 (main), MN-PRF-000065 (independent_route)
MN-THM-000037  Basel Problem: ζ(2) = π²/6  [PROVED]  level 4  analysis
    author: Posed by Pietro Mengoli (1644). Solved by Euler (announced 1734; De summis serierum reciprocarum, 1735) via the sine product. Euler's factorisation step was unjustified in 1734 — the gap is real and was closed by the Weierstrass factorisation theorem (1876); this record states the completion explicitly. Mathlib's Bernoulli/Fourier proof is the independent route.  |  date: 1644 (Mengoli, posed); 1734 (Euler, solved)
    proofs: MN-PRF-000066 (main), MN-PRF-000067 (independent_route)
MN-THM-000038  Divergence of Σ 1/p over the Primes  [PROVED]  level 3  number theory
    author: Euler (1737): divergence from the Euler product — the recorded main route. Erdős (1938): the elementary smooth/rough counting proof Mathlib formalises — the independent route, and the route through which this record's Fundamental Theorem of Arithmetic dependency is traced.  |  date: 1737 (Euler); 1938 (Erdős)
    proofs: MN-PRF-000068 (main), MN-PRF-000069 (independent_route)
MN-THM-000039  Chebyshev Bounds on θ(x) and ψ(x)  [PROVED]  level 4  number theory
    author: Pafnuty Chebyshev (memoir 1850, published 1852): 0.92129…·x < θ(x) < 1.1056…·x via the T(x)/S(x) identities — the main route. The elementary constants log 2 / log 4 formalised in Mathlib come from primorial/lcm arguments (θ(x) ≤ (log 4)·x is Erdős 1932) and are weaker than Chebyshev's 1852 constants; both are recorded, and Mathlib's constants are never presented as Chebyshev's.  |  date: 1850 (memoir); 1852 (published)
    proofs: MN-PRF-000070 (main), MN-PRF-000071 (independent_route)
MN-THM-000040  Bertrand's Postulate  [PROVED]  level 3  number theory
    author: Conjectured by Joseph Bertrand (1845, verified to 3·10⁶). First proved by Chebyshev (1852) from the θ(x) bounds of MN-THM-000039 — the main route, and the reason this record depends_on Chebyshev Bounds. Erdős (1932) gave the elementary central-binomial proof Mathlib formalises — the independent route; its primorial step (primorial_le_four_pow) is the θ-bound in integer form, so the dependency is traced in Mathlib's own proof.  |  date: 1845 (Bertrand, conjectured); 1852 (Chebyshev, proved); 1932 (Erdős)
    proofs: MN-PRF-000072 (main), MN-PRF-000073 (independent_route)
MN-THM-000041  The Prime Number Theorem  [PROVED]  level 4  number theory
    author: Conjectured by Legendre (1797/98) and Gauss (1792/93); proved by Hadamard and de la Vallée Poussin, independently, 1896 — the main route. Erdős and Selberg's elementary proof (1949) is the independent route. Mathlib's formalisation follows the analytic route in Wiener–Ikehara Tauberian form.  |  date: 1792/93 (Gauss, conjectured); 1896 (Hadamard; de la Vallée Poussin, proved); 1949 (Erdős–Selberg)
    proofs: MN-PRF-000074 (main), MN-PRF-000075 (independent_route)
MN-THM-000042  Dirichlet's Theorem on Primes in Arithmetic Progressions  [PROVED]  level 4  number theory
    author: Proved by Dirichlet, 1837 — the main route (characters + L(1, χ) ≠ 0). Conjectured by Legendre in general form; Euler had the a = 1 case in 1775. Selberg's elementary proof (1949) is the independent route. Mathlib formalises Dirichlet's route; the PNT-in-AP strengthening is recorded as MN-FML-000058.  |  date: 1775 (Euler, a = 1 case); 1837 (Dirichlet, proved); 1949 (Selberg, elementary)
    proofs: MN-PRF-000076 (main), MN-PRF-000077 (independent_route)

DEPENDENCY EDGES (with sources)
--------------------------------
MN-DEP-000001  [theorem→concept]  MN-THM-000001 (Infinitude of Primes) --depends_on--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000001 — Euclid, Elements, Book IX, Proposition 20
MN-DEP-000002  [theorem→concept]  MN-THM-000001 (Infinitude of Primes) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000001 — Euclid, Elements, Book IX, Proposition 20
MN-DEP-000003  [theorem→concept]  MN-THM-000002 (Irrationality of √2) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000004 — Aristotle, Prior Analytics, Book I, chapter 23 (41a26-27)
MN-DEP-000004  [theorem→concept]  MN-THM-000002 (Irrationality of √2) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000004 — Aristotle, Prior Analytics, Book I, chapter 23 (41a26-27)
MN-DEP-000005  [theorem→concept]  MN-THM-000001 (Infinitude of Primes) --proves_using--> c-contra (c-contra)
    confidence: inferred_from_source  |  source: MN-SRC-000010 — ProofWiki — Euclid, The Elements, Book IX
MN-DEP-000006  [theorem→concept]  MN-THM-000003 (Sum of the First n Numbers, by Induction) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000009 — The Sum of the First n Positive Integers (University of Texas at Austin course text)
MN-DEP-000007  [theorem→concept]  MN-THM-000004 (Pythagorean Theorem) --depends_on--> c-right (c-right)
    confidence: traced  |  source: MN-SRC-000002 — Euclid, Elements, Book I, Proposition 47
MN-DEP-000008  [THEOREM→THEOREM]  MN-THM-000002 (Irrationality of √2) --depends_on--> MN-THM-000004 (Pythagorean Theorem)
    confidence: traced  |  source: MN-SRC-000012 — Corry — footnote on Aristotle on incommensurability (Heath's I.47 justification)
MN-DEP-000009  [theorem→concept]  MN-THM-000005 (Fundamental Theorem of Arithmetic) --depends_on--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000016 — Gauss, Disquisitiones Arithmeticae, §16
MN-DEP-000010  [theorem→concept]  MN-THM-000005 (Fundamental Theorem of Arithmetic) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000016 — Gauss, Disquisitiones Arithmeticae, §16
MN-DEP-000011  [THEOREM→THEOREM]  MN-THM-000002 (Irrationality of √2) --depends_on--> MN-THM-000005 (Fundamental Theorem of Arithmetic)
    confidence: traced  |  source: MN-SRC-000005 — Euclid, Elements, Book X, Appendix 27 (formerly Proposition 117) — later interpolation
MN-DEP-000012  [THEOREM→THEOREM]  MN-THM-000005 (Fundamental Theorem of Arithmetic) --depends_on--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000017 — Euclid, Elements, Book VII, Proposition 30 (Euclid's lemma)
MN-DEP-000013  [THEOREM→THEOREM]  MN-THM-000006 (Euclid's Lemma) --proves_using--> MN-THM-000007 (Bézout's Identity)
    confidence: traced  |  source: MN-SRC-000021 — ProofWiki — Bézout's Identity
MN-DEP-000014  [theorem→concept]  MN-THM-000007 (Bézout's Identity) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000022 — University of Southampton MATH1001 Introduction to Number Theory — Theorem 3.16 Bézout's Identity
MN-DEP-000015  [THEOREM→THEOREM]  MN-THM-000008 (Fermat's Little Theorem) --proves_using--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000026 — Keith Conrad (University of Connecticut) — Fermat's Little Theorem
MN-DEP-000016  [theorem→concept]  MN-THM-000008 (Fermat's Little Theorem) --depends_on--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000025 — Wikipedia — Fermat's little theorem
MN-DEP-000017  [theorem→concept]  MN-THM-000008 (Fermat's Little Theorem) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000026 — Keith Conrad (University of Connecticut) — Fermat's Little Theorem
MN-DEP-000018  [theorem→concept]  MN-THM-000009 (Sum of Angles of a Triangle) --uses_definition--> c-right (c-right)
    confidence: traced  |  source: MN-SRC-000027 — Euclid, Elements, Book I, Proposition 32
MN-DEP-000019  [theorem→concept]  MN-THM-000010 (Sum of a Geometric Series) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000030 — Strang & Herman, Calculus Volume 2 (OpenStax), §5.2 Infinite Series
MN-DEP-000020  [theorem→concept]  MN-THM-000011 (Pigeonhole Principle) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000032 — Ilioaea, Logical Thinking through Discrete Mathematics, §6.3 The Pigeonhole Principle (University of Louisiana Pressbooks)
MN-DEP-000021  [theorem→concept]  MN-THM-000012 (Binomial Theorem) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000034 — Wikipedia — Binomial theorem
MN-DEP-000022  [theorem→concept]  MN-THM-000013 (Cantor's Theorem) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000036 — Cantor (1891), Ueber eine elementare Frage der Mannigfaltigkeitslehre, Jahresbericht der Deutschen Mathematiker-Vereinigung 1, 75–78
MN-DEP-000023  [theorem→concept]  MN-THM-000014 (Divergence of the Harmonic Series) --proves_using--> c-induct (c-induct)
    confidence: inferred_from_source  |  source: MN-SRC-000038 — Wikipedia — Harmonic series (mathematics)
MN-DEP-000024  [theorem→concept]  MN-THM-000016 (Intermediate Value Theorem) --depends_on--> c-cont (c-cont)
    confidence: traced  |  source: MN-SRC-000043 — Wikipedia — Intermediate value theorem
MN-DEP-000025  [theorem→concept]  MN-THM-000015 (AM–GM Inequality) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000042 — Brilliant Math & Science Wiki — Arithmetic Mean - Geometric Mean
MN-DEP-000026  [theorem→concept]  MN-THM-000017 (Wilson's Theorem) --depends_on--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000047 — Wikipedia — Wilson's theorem
MN-DEP-000027  [theorem→concept]  MN-THM-000017 (Wilson's Theorem) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000047 — Wikipedia — Wilson's theorem
MN-DEP-000028  [THEOREM→THEOREM]  MN-THM-000017 (Wilson's Theorem) --proves_using--> MN-THM-000007 (Bézout's Identity)
    confidence: traced  |  source: MN-SRC-000048 — Poritz, Yet Another Introductory Number Theory Textbook — §3.2 Wilson's Theorem (LibreTexts)
MN-DEP-000029  [THEOREM→THEOREM]  MN-THM-000017 (Wilson's Theorem) --proves_using--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000047 — Wikipedia — Wilson's theorem
MN-DEP-000030  [THEOREM→THEOREM]  MN-THM-000018 (Chinese Remainder Theorem) --proves_using--> MN-THM-000007 (Bézout's Identity)
    confidence: traced  |  source: MN-SRC-000049 — Wikipedia — Chinese remainder theorem
MN-DEP-000031  [THEOREM→THEOREM]  MN-THM-000018 (Chinese Remainder Theorem) --proves_using--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000050 — Brilliant — Chinese Remainder Theorem
MN-DEP-000032  [theorem→concept]  MN-THM-000018 (Chinese Remainder Theorem) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000049 — Wikipedia — Chinese remainder theorem
MN-DEP-000033  [THEOREM→THEOREM]  MN-THM-000019 (Euler's Totient Theorem) --generalises--> MN-THM-000008 (Fermat's Little Theorem)
    confidence: traced  |  source: MN-SRC-000051 — Wikipedia — Euler's theorem
MN-DEP-000034  [THEOREM→THEOREM]  MN-THM-000019 (Euler's Totient Theorem) --proves_using--> MN-THM-000007 (Bézout's Identity)
    confidence: traced  |  source: MN-SRC-000051 — Wikipedia — Euler's theorem
MN-DEP-000035  [theorem→concept]  MN-THM-000019 (Euler's Totient Theorem) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000052 — Conrad, Euler's theorem (UConn course notes)
MN-DEP-000036  [THEOREM→THEOREM]  MN-THM-000020 (Rational Root Theorem) --proves_using--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000053 — Wikipedia — Rational root theorem
MN-DEP-000037  [theorem→concept]  MN-THM-000020 (Rational Root Theorem) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000053 — Wikipedia — Rational root theorem
MN-DEP-000038  [theorem→concept]  MN-THM-000021 (Cauchy–Schwarz Inequality) --depends_on--> c-inner (c-inner)
    confidence: traced  |  source: MN-SRC-000057 — Baraniuk et al., Signals and Systems §15.6 Cauchy–Schwarz Inequality (LibreTexts, Rice University)
MN-DEP-000039  [theorem→concept]  MN-THM-000022 (Well-Ordering Principle) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000060 — Brilliant — The Well-ordering Principle
MN-DEP-000040  [theorem→concept]  MN-THM-000022 (Well-Ordering Principle) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000060 — Brilliant — The Well-ordering Principle
MN-DEP-000041  [THEOREM→THEOREM]  MN-THM-000023 (Division Algorithm) --proves_using--> MN-THM-000022 (Well-Ordering Principle)
    confidence: traced  |  source: MN-SRC-000061 — Wikipedia — Euclidean division
MN-DEP-000042  [theorem→concept]  MN-THM-000023 (Division Algorithm) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000061 — Wikipedia — Euclidean division
MN-DEP-000043  [theorem→concept]  MN-THM-000023 (Division Algorithm) --proves_using--> c-induct (c-induct)
    confidence: traced  |  source: MN-SRC-000062 — Lutz, Number Theory Notes (University of Oklahoma) — The Division Algorithm & Euclidean Algorithm
MN-DEP-000044  [theorem→concept]  MN-THM-000024 (Completeness of the Real Numbers) --depends_on--> c-cont (c-cont)
    confidence: traced  |  source: MN-SRC-000064 — Dumas & McCarthy, Transition to Higher Mathematics — §8.5 The Least Upper Bound Property (LibreTexts)
MN-DEP-000045  [THEOREM→THEOREM]  MN-THM-000025 (Archimedean Property) --proves_using--> MN-THM-000024 (Completeness of the Real Numbers)
    confidence: traced  |  source: MN-SRC-000066 — Zakon, Mathematical Analysis — §2.5 Some Consequences of the Completeness Axiom (LibreTexts)
MN-DEP-000046  [theorem→concept]  MN-THM-000025 (Archimedean Property) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000066 — Zakon, Mathematical Analysis — §2.5 Some Consequences of the Completeness Axiom (LibreTexts)
MN-DEP-000047  [THEOREM→THEOREM]  MN-THM-000026 (Bolzano–Weierstrass Theorem) --proves_using--> MN-THM-000024 (Completeness of the Real Numbers)
    confidence: traced  |  source: MN-SRC-000068 — Boman & Rogers, Real Analysis — §7.3 The Bolzano-Weierstrass Theorem (LibreTexts)
MN-DEP-000048  [THEOREM→THEOREM]  MN-THM-000026 (Bolzano–Weierstrass Theorem) --proves_using--> MN-THM-000025 (Archimedean Property)
    confidence: traced  |  source: MN-SRC-000068 — Boman & Rogers, Real Analysis — §7.3 The Bolzano-Weierstrass Theorem (LibreTexts)
MN-DEP-000049  [theorem→concept]  MN-THM-000026 (Bolzano–Weierstrass Theorem) --depends_on--> c-cont (c-cont)
    confidence: traced  |  source: MN-SRC-000067 — Wikipedia — Bolzano–Weierstrass theorem
MN-DEP-000050  [THEOREM→THEOREM]  MN-THM-000007 (Bézout's Identity) --proves_using--> MN-THM-000023 (Division Algorithm)
    confidence: traced  |  source: MN-SRC-000062 — Lutz, Number Theory Notes (University of Oklahoma) — The Division Algorithm & Euclidean Algorithm
MN-DEP-000051  [THEOREM→THEOREM]  MN-THM-000016 (Intermediate Value Theorem) --proves_using--> MN-THM-000024 (Completeness of the Real Numbers)
    confidence: traced  |  source: MN-SRC-000063 — Wikipedia — Least-upper-bound property
MN-DEP-000052  [THEOREM→THEOREM]  MN-THM-000016 (Intermediate Value Theorem) --proves_using--> MN-THM-000025 (Archimedean Property)
    confidence: traced  |  source: MN-SRC-000044 — UCLA MATH 131BH notes, Chapter 26 — Intermediate Value Theorem and Connectedness
MN-DEP-000053  [THEOREM→THEOREM]  MN-THM-000027 (Irrationality of √p for Prime p) --proves_using--> MN-THM-000005 (Fundamental Theorem of Arithmetic)
    confidence: traced  |  source: MN-SRC-000069 — ChiliMath — Proof: The Square Root of a Prime Number is Irrational
MN-DEP-000054  [THEOREM→THEOREM]  MN-THM-000027 (Irrationality of √p for Prime p) --generalises--> MN-THM-000002 (Irrationality of √2)
    confidence: traced  |  source: MN-SRC-000069 — ChiliMath — Proof: The Square Root of a Prime Number is Irrational
MN-DEP-000055  [THEOREM→THEOREM]  MN-THM-000027 (Irrationality of √p for Prime p) --proves_using--> MN-THM-000006 (Euclid's Lemma)
    confidence: traced  |  source: MN-SRC-000079 — Mizar Mathematical Library — IRRAT_1 (Square roots of primes are irrational)
MN-DEP-000056  [THEOREM→THEOREM]  MN-THM-000027 (Irrationality of √p for Prime p) --proves_using--> MN-THM-000022 (Well-Ordering Principle)
    confidence: traced  |  source: MN-SRC-000079 — Mizar Mathematical Library — IRRAT_1 (Square roots of primes are irrational)
MN-DEP-000057  [theorem→concept]  MN-THM-000027 (Irrationality of √p for Prime p) --depends_on--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000069 — ChiliMath — Proof: The Square Root of a Prime Number is Irrational
MN-DEP-000058  [theorem→concept]  MN-THM-000027 (Irrationality of √p for Prime p) --uses_definition--> c-div (c-div)
    confidence: traced  |  source: MN-SRC-000070 — Khan Academy — Proof: square roots of prime numbers are irrational
MN-DEP-000059  [theorem→concept]  MN-THM-000027 (Irrationality of √p for Prime p) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000069 — ChiliMath — Proof: The Square Root of a Prime Number is Irrational
MN-DEP-000060  [THEOREM→THEOREM]  MN-THM-000028 (Rolle's Theorem) --proves_using--> MN-THM-000031 (Extreme Value Theorem)
    confidence: traced  |  source: MN-SRC-000072 — Strang & Herman, Calculus Volume 1 (OpenStax), §4.4 The Mean Value Theorem
MN-DEP-000061  [THEOREM→THEOREM]  MN-THM-000028 (Rolle's Theorem) --proves_using--> MN-THM-000026 (Bolzano–Weierstrass Theorem)
    confidence: traced  |  source: MN-SRC-000076 — Wikipedia — Extreme value theorem
MN-DEP-000062  [THEOREM→THEOREM]  MN-THM-000028 (Rolle's Theorem) --proves_using--> MN-THM-000024 (Completeness of the Real Numbers)
    confidence: traced  |  source: MN-SRC-000076 — Wikipedia — Extreme value theorem
MN-DEP-000063  [theorem→concept]  MN-THM-000028 (Rolle's Theorem) --depends_on--> c-cont (c-cont)
    confidence: traced  |  source: MN-SRC-000072 — Strang & Herman, Calculus Volume 1 (OpenStax), §4.4 The Mean Value Theorem
MN-DEP-000064  [THEOREM→THEOREM]  MN-THM-000029 (Mean Value Theorem) --proves_using--> MN-THM-000028 (Rolle's Theorem)
    confidence: traced  |  source: MN-SRC-000073 — Wikipedia — Mean value theorem
MN-DEP-000065  [THEOREM→THEOREM]  MN-THM-000029 (Mean Value Theorem) --proves_using--> MN-THM-000031 (Extreme Value Theorem)
    confidence: traced  |  source: MN-SRC-000072 — Strang & Herman, Calculus Volume 1 (OpenStax), §4.4 The Mean Value Theorem
MN-DEP-000066  [theorem→concept]  MN-THM-000029 (Mean Value Theorem) --depends_on--> c-cont (c-cont)
    confidence: traced  |  source: MN-SRC-000072 — Strang & Herman, Calculus Volume 1 (OpenStax), §4.4 The Mean Value Theorem
MN-DEP-000067  [THEOREM→THEOREM]  MN-THM-000030 (Squeeze Theorem) --proves_using--> MN-THM-000024 (Completeness of the Real Numbers)
    confidence: traced  |  source: MN-SRC-000074 — Wikipedia — Squeeze theorem
MN-DEP-000068  [theorem→concept]  MN-THM-000030 (Squeeze Theorem) --depends_on--> c-limit (c-limit)
    confidence: traced  |  source: MN-SRC-000074 — Wikipedia — Squeeze theorem
MN-DEP-000069  [THEOREM→THEOREM]  MN-THM-000031 (Extreme Value Theorem) --proves_using--> MN-THM-000026 (Bolzano–Weierstrass Theorem)
    confidence: traced  |  source: MN-SRC-000076 — Wikipedia — Extreme value theorem
MN-DEP-000070  [THEOREM→THEOREM]  MN-THM-000031 (Extreme Value Theorem) --proves_using--> MN-THM-000024 (Completeness of the Real Numbers)
    confidence: traced  |  source: MN-SRC-000076 — Wikipedia — Extreme value theorem
MN-DEP-000071  [theorem→concept]  MN-THM-000031 (Extreme Value Theorem) --depends_on--> c-cont (c-cont)
    confidence: traced  |  source: MN-SRC-000077 — LibreTexts (Hutchinson, College of Southern Nevada), Calculus §4.1 Maxima and Minima
MN-DEP-000072  [theorem→concept]  MN-THM-000026 (Bolzano–Weierstrass Theorem) --depends_on--> c-limit (c-limit)
    confidence: traced  |  source: MN-SRC-000067 — Wikipedia — Bolzano–Weierstrass theorem
MN-DEP-000073  [THEOREM→THEOREM]  MN-THM-000032 (Riemann Hypothesis) --depends_on--> MN-THM-000001 (Infinitude of Primes)
    confidence: traced  |  source: MN-SRC-000083 — Sutherland — Shorter Lean proof of RH and GRH for Dirichlet L-functions: verification files (MIT)
MN-DEP-000074  [theorem→concept]  MN-THM-000032 (Riemann Hypothesis) --uses_definition--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000084 — Sernau — GRH for Dirichlet L-functions, in Lean 4 (grh-lean repository)
MN-DEP-000075  [theorem→concept]  MN-THM-000032 (Riemann Hypothesis) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000084 — Sernau — GRH for Dirichlet L-functions, in Lean 4 (grh-lean repository)
MN-DEP-000076  [THEOREM→THEOREM]  MN-THM-000033 (Fermat's Last Theorem) --depends_on--> MN-THM-000005 (Fundamental Theorem of Arithmetic)
    confidence: traced  |  source: MN-SRC-000087 — anthropics/fermats-last-theorem (repository)
MN-DEP-000077  [theorem→concept]  MN-THM-000033 (Fermat's Last Theorem) --proves_using--> c-contra (c-contra)
    confidence: traced  |  source: MN-SRC-000090 — Wiles (1995) + Taylor–Wiles (1995), Annals of Mathematics 141
MN-DEP-000078  [theorem→concept]  MN-THM-000033 (Fermat's Last Theorem) --uses_definition--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000086 — Formalizing Fermat's Last Theorem
MN-DEP-000079  [THEOREM→THEOREM]  MN-THM-000035 (Fundamental Theorem of Calculus) --depends_on--> MN-THM-000029 (Mean Value Theorem)
    confidence: traced  |  source: MN-SRC-000103 — White (Kent State) — FTC lecture slides
MN-DEP-000080  [theorem→concept]  MN-THM-000035 (Fundamental Theorem of Calculus) --uses_definition--> c-cont (c-cont)
    confidence: traced  |  source: MN-SRC-000102 — Wikipedia — Fundamental theorem of calculus
MN-DEP-000081  [theorem→concept]  MN-THM-000035 (Fundamental Theorem of Calculus) --uses_definition--> c-limit (c-limit)
    confidence: traced  |  source: MN-SRC-000102 — Wikipedia — Fundamental theorem of calculus
MN-DEP-000082  [THEOREM→THEOREM]  MN-THM-000036 (Euler's Product Formula for ζ(s)) --depends_on--> MN-THM-000005 (Fundamental Theorem of Arithmetic)
    confidence: traced  |  source: MN-SRC-000105 — Hughes (Manchester) — LMS notes on the Euler product
MN-DEP-000083  [THEOREM→THEOREM]  MN-THM-000036 (Euler's Product Formula for ζ(s)) --proves_using--> MN-THM-000010 (Sum of a Geometric Series)
    confidence: traced  |  source: MN-SRC-000104 — Wikipedia — Proof of the Euler product formula for the Riemann zeta function
MN-DEP-000084  [theorem→concept]  MN-THM-000036 (Euler's Product Formula for ζ(s)) --uses_definition--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000104 — Wikipedia — Proof of the Euler product formula for the Riemann zeta function
MN-DEP-000085  [theorem→concept]  MN-THM-000036 (Euler's Product Formula for ζ(s)) --uses_definition--> c-limit (c-limit)
    confidence: traced  |  source: MN-SRC-000104 — Wikipedia — Proof of the Euler product formula for the Riemann zeta function
MN-DEP-000086  [theorem→concept]  MN-THM-000037 (Basel Problem: ζ(2) = π²/6) --uses_definition--> c-limit (c-limit)
    confidence: traced  |  source: MN-SRC-000106 — Wikipedia — Basel problem
MN-DEP-000087  [THEOREM→THEOREM]  MN-THM-000038 (Divergence of Σ 1/p over the Primes) --depends_on--> MN-THM-000005 (Fundamental Theorem of Arithmetic)
    confidence: traced  |  source: MN-SRC-000109 — Conrad (UConn) — handout on Σ 1/p divergence
MN-DEP-000088  [THEOREM→THEOREM]  MN-THM-000038 (Divergence of Σ 1/p over the Primes) --generalises--> MN-THM-000001 (Infinitude of Primes)
    confidence: traced  |  source: MN-SRC-000108 — Wikipedia — Divergence of the sum of the reciprocals of the primes
MN-DEP-000089  [theorem→concept]  MN-THM-000038 (Divergence of Σ 1/p over the Primes) --uses_definition--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000108 — Wikipedia — Divergence of the sum of the reciprocals of the primes
MN-DEP-000090  [THEOREM→THEOREM]  MN-THM-000039 (Chebyshev Bounds on θ(x) and ψ(x)) --depends_on--> MN-THM-000005 (Fundamental Theorem of Arithmetic)
    confidence: traced  |  source: MN-SRC-000008 — Mathlib v4.36.0 (Lean 4 formal mathematics library), pinned revision
MN-DEP-000091  [theorem→concept]  MN-THM-000039 (Chebyshev Bounds on θ(x) and ψ(x)) --uses_definition--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000110 — Broadbent et al. — Sharper bounds for the Chebyshev function θ(x) (arXiv:2002.11068)
MN-DEP-000092  [THEOREM→THEOREM]  MN-THM-000040 (Bertrand's Postulate) --generalises--> MN-THM-000001 (Infinitude of Primes)
    confidence: traced  |  source: MN-SRC-000112 — Wikipedia — Bertrand's postulate
MN-DEP-000093  [THEOREM→THEOREM]  MN-THM-000040 (Bertrand's Postulate) --depends_on--> MN-THM-000005 (Fundamental Theorem of Arithmetic)
    confidence: traced  |  source: MN-SRC-000008 — Mathlib v4.36.0 (Lean 4 formal mathematics library), pinned revision
MN-DEP-000094  [THEOREM→THEOREM]  MN-THM-000040 (Bertrand's Postulate) --depends_on--> MN-THM-000039 (Chebyshev Bounds on θ(x) and ψ(x))
    confidence: traced  |  source: MN-SRC-000008 — Mathlib v4.36.0 (Lean 4 formal mathematics library), pinned revision
MN-DEP-000095  [theorem→concept]  MN-THM-000040 (Bertrand's Postulate) --uses_definition--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000112 — Wikipedia — Bertrand's postulate
MN-DEP-000096  [THEOREM→THEOREM]  MN-THM-000041 (The Prime Number Theorem) --generalises--> MN-THM-000001 (Infinitude of Primes)
    confidence: traced  |  source: MN-SRC-000114 — Wikipedia — Prime number theorem
MN-DEP-000097  [THEOREM→THEOREM]  MN-THM-000041 (The Prime Number Theorem) --depends_on--> MN-THM-000039 (Chebyshev Bounds on θ(x) and ψ(x))
    confidence: traced  |  source: MN-SRC-000008 — Mathlib v4.36.0 (Lean 4 formal mathematics library), pinned revision
MN-DEP-000098  [THEOREM→THEOREM]  MN-THM-000041 (The Prime Number Theorem) --depends_on--> MN-THM-000036 (Euler's Product Formula for ζ(s))
    confidence: traced  |  source: MN-SRC-000008 — Mathlib v4.36.0 (Lean 4 formal mathematics library), pinned revision
MN-DEP-000099  [theorem→concept]  MN-THM-000041 (The Prime Number Theorem) --uses_definition--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000114 — Wikipedia — Prime number theorem
MN-DEP-000100  [theorem→concept]  MN-THM-000041 (The Prime Number Theorem) --uses_definition--> c-limit (c-limit)
    confidence: traced  |  source: MN-SRC-000115 — MIT 18.785 — Lecture 16 (Prime Number Theorem)
MN-DEP-000101  [THEOREM→THEOREM]  MN-THM-000042 (Dirichlet's Theorem on Primes in Arithmetic Progressions) --generalises--> MN-THM-000001 (Infinitude of Primes)
    confidence: traced  |  source: MN-SRC-000116 — Wikipedia — Dirichlet's theorem on arithmetic progressions
MN-DEP-000102  [THEOREM→THEOREM]  MN-THM-000042 (Dirichlet's Theorem on Primes in Arithmetic Progressions) --depends_on--> MN-THM-000019 (Euler's Totient Theorem)
    confidence: traced  |  source: MN-SRC-000008 — Mathlib v4.36.0 (Lean 4 formal mathematics library), pinned revision
MN-DEP-000103  [THEOREM→THEOREM]  MN-THM-000042 (Dirichlet's Theorem on Primes in Arithmetic Progressions) --depends_on--> MN-THM-000036 (Euler's Product Formula for ζ(s))
    confidence: traced  |  source: MN-SRC-000008 — Mathlib v4.36.0 (Lean 4 formal mathematics library), pinned revision
MN-DEP-000104  [theorem→concept]  MN-THM-000042 (Dirichlet's Theorem on Primes in Arithmetic Progressions) --uses_definition--> c-prime (c-prime)
    confidence: traced  |  source: MN-SRC-000116 — Wikipedia — Dirichlet's theorem on arithmetic progressions

Totals: 42 theorems, 104 edges, 48 theorem→theorem edge(s)
QUERY OK: complete correct list for all 42 theorems and all 104 edges.
[PASS] model query
chain (Cycle 20 (11 collections)): OK — 534 entries verify
anchor: OK — tip=3fa4ad582726 model tip=3fa4ad582726 cumulative=5e6f1597714a model cumulative=5e6f1597714a tombstones=3f7472b17ed6 env=b2fc7b07c1e2 tombstone_count=1
[PASS] chain verify-only
base=HEAD~1 model_changed=False anchor_changed=False chain_length=534->534
RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, continuity holds, no count decreased
[PASS] anchor history
PRE-FLIGHT OK: all 7 checks passed.

```

## Cycle log section 5.8 (verbatim)

```
### 5.8 Fix pass 2 — scroll trap, anchor router, sticky height, light rain (8 Dec 2026 ~6:20pm GMT)

Fix pass for the §5.7 partial fail (disk only; Gemini
audit Go follows, then CI/deploy/live check by parent).
Base: fixed v28 c637b6d3… (head 95eb58fd). Live app
still serves v27.

- (1) Zoomed-state scroll trap: `.graph-zoomed`
  touch-action:none deleted in both sources
  (cycle20.css + C18-CSS media block);
  `.graph-stage{touch-action:pan-y}` at every zoom
  level. `scrollIntent(dx,dy)` pure guard (|dy|>6,
  vertical-dominant) aborts touch pan/node-drag to the
  page scroll when Move mode is off; full pan + node
  drag behind the new Move-graph toggle (#graph-move,
  aria-pressed, `.graph-moving` owns touch capture);
  pinch zoom unaffected (pan-y does not claim pinch).
  `showView('universe')` explicitly scheduleDraw +
  kickAtmo (C24F2-SHOWVIEW-KICK).
- (2) Anchor-aware router (C24F2-ANCHOR-ROUTER):
  hashes naming an existing element id activate the
  owning view, scroll to the element, flash it, keep
  the hash — never reroute to Universe. Router hashes
  and the unknown-hash Universe fallback unchanged.
- (3) Sticky height: ≤640px status bar collapses to
  one horizontally scrollable line (was five wrapped
  lines inside the sticky nav); `[id]`
  scroll-margin-top 140px desktop / 104px phone. R35
  recomputes sticky chrome from the shipped CSS
  (tab 2.5rem + tabs padding 8px + status padding/
  font) and requires margins to clear it (~89px
  phone / ~113px desktop estimates).
- (4) Light rain: rainGlyph 0.035→0.06, rainHead
  0.07→0.10; R24 contrast passes; R35 pins the alpha
  in a visible band (0.055–0.09).
- R35 extensions (executed): zoomed-scroll-escape,
  pinch-zoom-still-works, move-graph-toggle,
  showview-kicks-atmosphere, anchor-hash-scrolls-not-
  reroutes, anchor-hashchange-scrolls,
  unknown-anchor-fallback, dark-mode-capture,
  light-mode-capture; static: trap-rule absence,
  Move toggle pins, sticky-height assertion, rain
  band. Break-proofs R35-19..25 reintroduce each
  defect class (trap rule, neutered scrollIntent,
  disabled anchor branch, wrapping status, 0.035
  rain, removed showView kick, dark --bg swap).
- RSI-10 (gate redesign): the R35 stub dispatched
  DOMContentLoaded twice (document pushed twice into
  the event path), double-wiring graph init so the
  Move toggle cancelled itself. Stub path fixed to
  real DOM semantics; graph init() made idempotent
  (initDone guard); scroll tests measure synchronous
  handler draws after draining camera animations.
  Full ledger: cycle24-work/rsi-ledger.md (RSI-01..11;
  Gemini self-audit requested in the GO DUE).
- Rebuilt v28: 1,933,577 bytes, SHA-256 5dc6c1da…;
  model/chain/layout untouched (867f91a8…, 534,
  5e6f1597714a; hard=0 both). PRE-FLIGHT OK 7/7
  (preflight-theme-fixpass2.txt). Break-proofs:
  break_r35.py 24/24 + R34 regression (logs
  break-r35-fixpass2.log / break-r34-fixpass2.log).
- Deviations: Move toggle over touch-action:none
  (page-scroll-first rule); status one-line collapse
  instead of leaving the sticky nav; rainHead raised
  with rainGlyph; anchor branch covers all element-id
  hashes, not only #ai-src-.

```

## Deviations / judgement calls (each deliberate)

1. Move-graph toggle vs Gemini 100x touch-action:none: page scroll wins by default; pan/zoom capture sits behind the explicit toggle (verified-app-release rule + Jake's Atlas scroll-trap lesson). Mouse pan is unchanged (desktop unaffected).
2. Status bar stays inside the sticky nav at all widths but collapses to one scrollable line <=640px (the task's one-line-collapse option) instead of moving the element out of the nav — keeps the telemetry visible while scrolling, at ~28px instead of ~90px.
3. Light rainHead raised 0.07 -> 0.10 alongside rainGlyph 0.035 -> 0.06 (head/trail ratio kept close to the dark theme's).
4. Anchor branch also handles hashes naming view sections and Learn parts (same defect class), not only #ai-src- lines.
5. R35 stub event-path fix + graph init idempotence (RSI-10): the harness was double-firing DOMContentLoaded; real browsers fire it once. Both the stub and the shipped init are now single-fire safe.

--- END OF PACK ---

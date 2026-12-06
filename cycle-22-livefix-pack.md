# MATHNET — Cycle 22 Live-Fix Evidence Pack

Cycle 22 live-fix, 6 Dec 2026 (evening). DISK-ONLY: no
GitHub push, no artifact build/share, no deploy, no writes
to the shared coordination Doc. Jake's blanket approval
(6 Dec 2026 ~3:47pm) stands. Model JSON untouched (no
record changes, no chain regeneration).

## §0 Summary

The v22 live interaction test returned 6 PASS / 4 FAIL.
Three FAILs were real defects; one was a test-brief error.

1. **Counter "Showing 0 of 26 theorems" on fresh load —
   REAL BUG.** Root cause confirmed: graph_wiring.js runs
   applyFilters() at script-eval time, before graph_v2.js
   init (deferred to DOMContentLoaded); the pre-init
   clusterSummary() over an empty `pos` derived 0 drawn
   theorems and nothing refreshed the counter after init.
2. **Cluster chips not found live — REAL DEFECT.** The
   same pre-init applyFilters() created #graph-clusters
   while `stage` was undefined and cached the detached
   element; all later chips were built into an element
   never inserted into the document.
3. **Lean core docs link 404 — REAL BUG, wider than
   reported.** _docs_url built dot-form paths for ALL
   declarations; verified live that dot-form 404s for
   Init and Mathlib modules alike, slash-form serves.
4. **Guided Path B 6 steps — NOT A BUG** (Step 1 is the
   Induction concept by design; see §6).

Fixes: one consistent refresh path (cb.clusterChange()
after layout load / visibility change / cluster toggle /
auto-expand; pre-init counter fallback via null summary;
chips container re-attach when disconnected), slash-form
docs URLs for both declaration homes with honest
"(online)" labelling, plus Gemini's three Cycle 23
catches folded in: (a) immediate counter refresh on
cluster toggle (same refresh path), (b) T18b keeps
_prev_thm across concept steps + validates concept links,
(c) R2 bare-8 lookahead tightened to (?!\.\d|\d).

New guards: R27 (init-order refresh contract + Node
harness evaluating the shipped graph block verbatim in
browser eval order), R22 extended (slash-form docs URL
per declaration_home, strict sweep, dot-form banned),
R2/R17 tightened with 5-case self-test, T18b
strengthened. PRE-FLIGHT OK 7/7 vs the Cycle 21 base;
8 Node suites pass; break-proofs in §6.

Rebuilt prototype: model/generated-prototype-v22.html
- bytes: 1058385
- SHA-256: 1fe43e937b91c46cad46265328421800a0db3d21393e557044be1af14c62282c
- was: 1055660 bytes, SHA-256 c2ba876fac7e2f7f651d366ea7c297c6ce8d8e586e958ca31787b06436179006
- model SHA-256 (unchanged): 315097499dd28b8791c2cf611cf0b3a10bd33655a10c533dd31ae187e240c9a1
- anchor SHA-256 (unchanged): 6119d780ddab7c5a1a28d86702278da9830d9842eaa37ad4cb1144528b8f25e0

## §1 Live docs-URL verification (6 Dec 2026 ~9:03pm GMT)

Opened live via browser fetch:

- `https://leanprover-community.github.io/mathlib4_docs/Init.Data.Nat.Div.Basic.html#Nat.div_add_mod`
  → HTTP 400/404 "Page not found" (the shipped v22 URL).
- `https://leanprover-community.github.io/mathlib4_docs/Init/Data/Nat/Div/Basic.html#Nat.div_add_mod`
  → 200, page title "Init.Data.Nat.Div.Basic".
- `https://leanprover-community.github.io/mathlib4_docs/Init/Prelude.html#Nat.mod_lt`
  → 200, page title "Init.Prelude" (5827 lines).
- `https://leanprover-community.github.io/mathlib4_docs/Mathlib.Data.Nat.Factors.html#Nat.primeFactorsList_unique`
  → HTTP 400/404 (the shipped Mathlib form — equally broken).
- `https://leanprover-community.github.io/mathlib4_docs/Mathlib/Data/Nat/Factors.html#Nat.primeFactorsList_unique`
  → 200, page title "Mathlib.Data.Nat.Factors", FTA content.
- `https://lean-lang.org/doc/api/Init/Data/Nat/Div/Basic.html#Nat.div_add_mod`
  → 404 (not a usable alternative).

Conclusion: doc-gen4 serves slash paths for both homes on
mathlib4_docs; the fix emits slash paths for both. The
docs site is unpinned (tracks latest toolchain) — labelled
"(online)" in the UI; the pinned GitHub permalinks remain
the version-exact references. Declaration fragments use
doc-gen4's standard `#<declaration name>` anchors.

## §2 Changed-file SHA pins

| file | before (baseline) | after |
|---|---|---|
| model/graph_v2.js | 7ef259eef782164c2da4a608652e1a573bae97546bd404516f8d83aa17a91751 | 221feb6705abe79e52541f7cc6f79457194238af2e97e8beeb62b2f135ad760d |
| model/graph_wiring.js | 1b0b7e7a1726dedfc6ada38ee53714bcccba0a5566ce0b4f49930ca54e5b13be | be24497f552656b643af82dfaf8d07ccb21113b934a9b1cd9554368bf87f50c0 |
| model/build_prototype.py | 67e284692efb34e3d7fd3873a2a60ca4dfa614ad23f30d490e841e2c454202d3 | 0bffbc44cd2606be36f0fc59876a6cd23a2c8c148c951fa98511e4c64845586e |
| model/detail_v20.js | 49dfcd735e48db66cf39db2cc2b1b8979199448198db0e68999aa02b21df9d40 | 4cb96d52746370e36eb0f244012afb64a34fd784d39396a7335eb6c7bc5bbb18 |
| model/test_prototype.py | a641629199ca8598b353eacc3b0cfb26714ccbb77c15ea83fbaf3644e27f6fea | 471710450cadcea262dc2cba0c15c147c3ec9f981954c870fa4ae82814f66a9b |
| model/test_model.py | 37b7dea1907162162c62c145d99ad59464810ebc3ca223b8b5e67fcfb47dacd7 | e7be365b7f298d459d1b6df628ee537d50c29158ed7391b81682e15c3a600ef1 |
| run_all_checks.py | d6ca3250deaf39546c1e4959427e587aa4b2b9cd93289c1a60c505370f34e787 | a4c3185f618bb4fe35c049e8560ccd89998ec2575f48410253ea270839a4d90c |
| backlog.md | 7805f11a8d7d90c8932c1f44a74cc4f304835f03b81b1bb85ba6dd940a32c968 | 7b8459c717668a219d91281caa5f67457d1ea4061758dca2705c6219b75b7496 |
| cycle-22-log.md | 432da7b89f5e2f72d648e20503029387ff55174d5806a7fb4bfdf781755f2c30 | 58427f85b6c22d024fd201536992312372e67aef8a06e6d86ecf0cf9018178c3 |
| model/generated-prototype-v22.html | c2ba876fac7e2f7f651d366ea7c297c6ce8d8e586e958ca31787b06436179006 | 1fe43e937b91c46cad46265328421800a0db3d21393e557044be1af14c62282c |
| model/mathnet-model-v1.json | 315097499dd28b8791c2cf611cf0b3a10bd33655a10c533dd31ae187e240c9a1 | 315097499dd28b8791c2cf611cf0b3a10bd33655a10c533dd31ae187e240c9a1 (unchanged) |
| model/chain-anchor.json | 6119d780ddab7c5a1a28d86702278da9830d9842eaa37ad4cb1144528b8f25e0 | 6119d780ddab7c5a1a28d86702278da9830d9842eaa37ad4cb1144528b8f25e0 (unchanged) |

## §3 Diffs (diff -u vs pre-fix baseline)

### model/graph_v2.js

```diff
--- /home/hatch/workspace/commercial/mathnet/cycle22-work/livefix/baseline/graph_v2.js	2026-12-06 21:05:20.548485046 +0000
+++ /home/hatch/workspace/commercial/mathnet/model/graph_v2.js	2026-12-06 21:05:33.774923772 +0000
@@ -679,7 +679,15 @@
   selectNode: function(id){ if (window.onSelectNode) window.onSelectNode(id); },
   selectEdge: function(e){ if (window.onSelectEdge) window.onSelectEdge(e); },
   clear: function(){ if (window.onClear) window.onClear(); },
-  hover: function(id, pl){ if (window.onHover) window.onHover(id, pl); }
+  hover: function(id, pl){ if (window.onHover) window.onHover(id, pl); },
+  /* Cycle 22 live-fix: every state change that alters the drawn
+     counts (layout load, visibility change, cluster toggle or
+     auto-expand) notifies the wiring, which refreshes the
+     "Showing X of N" counter immediately — one refresh path,
+     no stale counter waiting for the next filter event. */
+  clusterChange: function(){
+    if (window.onClusterChange) window.onClusterChange();
+  }
 };
 var stage, canvas, ctx, mirrorEl, pinEl, previewEl;
 var narrow = false, layout = null, view = { x: 0, y: 0, k: 1 }, fitK = 1;
@@ -756,6 +764,11 @@
   buildMirror();
   buildClusterChips();
   draw();
+  /* Cycle 22 live-fix: the layout just became real (pos is
+     populated), so the drawn counts changed — refresh the
+     counter now instead of leaving the pre-init value on
+     screen until the next filter/search interaction. */
+  cb.clusterChange();
 }
 
 function theme(){
@@ -789,6 +802,13 @@
   return clusterHiddenCount(pos, NODES, visibleSet, collapsedFields);
 }
 function clusterSummaryNow(){
+  /* Cycle 22 live-fix: before the first layout load, pos is
+     empty and a summary over it would read "0 drawn" — a lie
+     the wiring must never print. Return null until a layout
+     exists; the wiring falls back to its filter-visible
+     count, and loadLayout's clusterChange notification
+     refines the counter the moment real positions exist. */
+  if (!layout) return null;
   return clusterSummary(pos, NODES, visibleSet, collapsedFields);
 }
 function roundRectPath(c, x, y, w, h, r){
@@ -1170,6 +1190,7 @@
   if (layout && drawDecision(stageRect().w, stageRect().h) === 'draw')
     refitToVisible();
   else draw();
+  cb.clusterChange(); /* drawn counts changed: refresh counter */
 }
 function setVisible(ids){ applyVisibility(ids); }
 
@@ -1198,6 +1219,11 @@
   buildMirror();
   buildClusterChips();
   if (mustClear) clearSelection(); else draw();
+  /* Cycle 22 live-fix (Gemini Cycle 23 catch): a chip/pill
+     toggle changes the drawn counts, so the "(Y in collapsed
+     clusters)" counter refreshes immediately, not on the
+     next filter/search event. */
+  cb.clusterChange();
   return !!collapsedFields[field];
 }
 function toggleField(field){
@@ -1226,6 +1252,7 @@
   buildMirror();
   buildClusterChips();
   draw();
+  cb.clusterChange(); /* auto-expand changed the drawn counts */
   return fields;
 }
 
@@ -1236,18 +1263,25 @@
    nodes and intercept drags). Styling: cycle20.css
    .graph-clusters / .cluster-chip. */
 function ensureClustersEl(){
-  if (clustersEl) return clustersEl;
-  clustersEl = document.getElementById('graph-clusters');
   if (!clustersEl){
-    clustersEl = document.createElement('div');
-    clustersEl.id = 'graph-clusters';
-    clustersEl.className = 'graph-clusters';
-    clustersEl.setAttribute('role', 'group');
-    clustersEl.setAttribute('aria-label', 'Field clusters');
-    if (stage && stage.parentNode)
-      stage.parentNode.insertBefore(clustersEl, stage.nextSibling);
-    else if (stage) stage.appendChild(clustersEl);
+    clustersEl = document.getElementById('graph-clusters');
+    if (!clustersEl){
+      clustersEl = document.createElement('div');
+      clustersEl.id = 'graph-clusters';
+      clustersEl.className = 'graph-clusters';
+      clustersEl.setAttribute('role', 'group');
+      clustersEl.setAttribute('aria-label', 'Field clusters');
+    }
   }
+  /* Cycle 22 live-fix: the wiring's first applyFilters() runs
+     before init (script-eval order), when `stage` is still
+     undefined — the container created then is detached, and
+     caching it without re-attaching left the chips built
+     into an element that was never on the page. Re-attach
+     whenever the container is not in the document and the
+     stage exists. */
+  if (stage && stage.parentNode && !clustersEl.isConnected)
+    stage.parentNode.insertBefore(clustersEl, stage.nextSibling);
   return clustersEl;
 }
 function buildClusterChips(){
```

### model/graph_wiring.js

```diff
--- /home/hatch/workspace/commercial/mathnet/cycle22-work/livefix/baseline/graph_wiring.js	2026-12-06 21:05:20.552627892 +0000
+++ /home/hatch/workspace/commercial/mathnet/model/graph_wiring.js	2026-12-06 21:05:38.628923771 +0000
@@ -211,6 +211,41 @@
   return visibleIdSetFor(searchedTheorems(visibleTheorems()));
 }
 
+/* The "Showing X of N theorems" counter, derived from the
+ * current filter/search state and — once the graph has a
+ * layout — its cluster summary (drawn vs hidden-in-cluster
+ * counts). Cycle 22 live-fix: before the graph initialises,
+ * clusterSummary() returns null (no layout yet, so no honest
+ * drawn count exists) and the counter falls back to the
+ * filter-visible count instead of printing the pre-init
+ * "Showing 0 of N" the live test caught. The graph calls
+ * window.onClusterChange after every layout load, visibility
+ * change and cluster toggle, so this counter is refreshed
+ * through one path and is never stale. */
+function refreshGraphCount() {
+  var count = document.getElementById('graph-count');
+  if (!count) return;
+  var vis = searchedTheorems(visibleTheorems());
+  var drawn = vis.length, hidden = 0;
+  if (window.MathnetGraph &&
+      typeof MathnetGraph.clusterSummary === 'function') {
+    var s = MathnetGraph.clusterSummary();
+    if (s) {
+      drawn = s.drawnTheorems;
+      hidden = s.hiddenInClusters;
+    }
+  }
+  count.textContent = 'Showing ' + drawn + ' of ' +
+    PROOFS.length + ' theorems' +
+    (hidden ? ' (' + hidden + ' in collapsed clusters)' : '') +
+    (_searchHits
+      ? ' matching “' + _searchQuery + '”' : '');
+}
+
+window.onClusterChange = function () {
+  refreshGraphCount();
+};
+
 function applyFilters() {
   var vis = searchedTheorems(visibleTheorems());
   var set = visibleIdSetFor(vis);
@@ -224,21 +259,7 @@
     }));
   if (window.MathnetGraph)
     MathnetGraph.applyVisibility(Object.keys(set));
-  var count = document.getElementById('graph-count');
-  if (count) {
-    var drawn = vis.length, hidden = 0;
-    if (window.MathnetGraph &&
-        typeof MathnetGraph.clusterSummary === 'function') {
-      var s = MathnetGraph.clusterSummary();
-      drawn = s.drawnTheorems;
-      hidden = s.hiddenInClusters;
-    }
-    count.textContent = 'Showing ' + drawn + ' of ' +
-      PROOFS.length + ' theorems' +
-      (hidden ? ' (' + hidden + ' in collapsed clusters)' : '') +
-      (_searchHits
-        ? ' matching “' + _searchQuery + '”' : '');
-  }
+  refreshGraphCount();
 }
 
 ['filter-field', 'filter-technique', 'filter-strength',
```

### model/build_prototype.py

```diff
--- /home/hatch/workspace/commercial/mathnet/cycle22-work/livefix/baseline/build_prototype.py	2026-12-06 21:05:20.555502321 +0000
+++ /home/hatch/workspace/commercial/mathnet/model/build_prototype.py	2026-12-06 21:05:42.724923771 +0000
@@ -195,7 +195,17 @@
             f"blob/{_MATHLIB_REV}/{f['mathlib_file']}"
             f"#L{f['mathlib_line']}")
 def _docs_url(f):
-    _p = f["mathlib_file"][:-5].replace("/", ".")
+    # doc-gen4 serves module pages at SLASH paths for both
+    # Mathlib and Init (Lean core) modules — verified live
+    # 6 Dec 2026 (Cycle 22 live-fix): the dot form
+    # (Init.Data.Nat.Div.Basic.html) 404s, the slash form
+    # (Init/Data/Nat/Div/Basic.html#Nat.div_add_mod) serves.
+    # The docs site tracks the latest toolchain, so this link
+    # is a convenience; _github_url is the pinned,
+    # version-exact reference.
+    _p = f["mathlib_file"][:-5] \
+        if f["mathlib_file"].endswith(".lean") \
+        else f["mathlib_file"]
     return ("https://leanprover-community.github.io/mathlib4_docs/"
             f"{_p}.html#{f['mathlib_declaration']}")
 
@@ -3311,8 +3321,10 @@
     'theorem in the collection. “View in Lean” opens the exact '
     'declaration at the pinned revision MATHNET verified '
     'against (Mathlib fc4f59e…; Lean core declarations at '
-    'toolchain commit 611c117b…); “Docs” opens its '
-    'documentation page.</p></div>'
+    'toolchain commit 611c117b…); “Docs” opens the current '
+    'online documentation page for the declaration (the docs '
+    'site is unpinned — “View in Lean” is the version-exact '
+    'link).</p></div>'
     '<table class="queue-table"><thead><tr><th>Theorem</th>'
     '<th>Declaration</th><th>Axioms</th>'
     '<th>Latest run</th><th>State</th></tr></thead><tbody>'
```

### model/detail_v20.js

```diff
--- /home/hatch/workspace/commercial/mathnet/cycle22-work/livefix/baseline/detail_v20.js	2026-12-06 21:05:20.558391052 +0000
+++ /home/hatch/workspace/commercial/mathnet/model/detail_v20.js	2026-12-06 21:05:47.170923770 +0000
@@ -120,7 +120,7 @@
     '<p class="formal-src">Axioms used: ' + axioms + '</p>' +
     '<p class="formal-links">' +
     '<a href="' + f.githubUrl + '" target="_blank" rel="noopener">View in Lean (pinned source)</a> · ' +
-    '<a href="' + f.docsUrl + '" target="_blank" rel="noopener">' + homeLabel + ' documentation</a> · ' +
+    '<a href="' + f.docsUrl + '" target="_blank" rel="noopener">' + homeLabel + ' documentation (online)</a> · ' +
     '<button class="tl-link" data-goto-view="lean">Lean Centre entry</button></p>' +
     '<p class="formal-boundary">' + boundary + '</p></div>' + formalAltHTML(p);
 }
@@ -147,7 +147,8 @@
       '<a href="' + a.githubUrl + '" target="_blank" ' +
       'rel="noopener">View in Lean (pinned source)</a> · ' +
       '<a href="' + a.docsUrl + '" target="_blank" ' +
-      'rel="noopener">' + homeLabel + ' documentation</a></p></div>';
+      'rel="noopener">' + homeLabel +
+      ' documentation (online)</a></p></div>';
   }).join("");
 }
 
```

### model/test_prototype.py

```diff
--- /home/hatch/workspace/commercial/mathnet/cycle22-work/livefix/baseline/test_prototype.py	2026-12-06 21:05:20.561697600 +0000
+++ /home/hatch/workspace/commercial/mathnet/model/test_prototype.py	2026-12-06 21:09:04.777923731 +0000
@@ -20,7 +20,7 @@
   R1  Theorem count matches the model, with MN- IDs matching the model.
   R2  0 quarantine matches in the page (case-insensitive):
       /\bNQE\b/, /Theorem\s+8\.7\b/, /Jensen\s+stability/,
-      /Theorem\s+8\b/, /Nonlinear\s+Quantum\s+Extensions/,
+      /Theorem\s+8(?!\.\d|\d)/, /Nonlinear\s+Quantum\s+Extensions/,
       /\bThm\.?\s*8\.7\b/. Cycle 19 integration: regex-scoped, not
       bare substrings — the Research Lab lawfully contains
       classical "Jensen's inequality" and measured values like
@@ -152,6 +152,20 @@
       is <= 25 words with no unsourced digits and renders
       verbatim in its speech bubble; status chips, caveats and
       source links render on every card.
+  R22 View-in-Lean links (Cycle 20; docs pattern per
+      declaration_home, Cycle 22 live-fix): GitHub permalinks
+      pinned per home (Mathlib fc4f59e…, Lean core 611c117b…);
+      docs links are doc-gen4 SLASH paths for both homes
+      (Mathlib/… and Init/… on mathlib4_docs, live-verified) —
+      the dot form 404s and is banned outright.
+  R27 Init-order refresh contract (Cycle 22 live-fix): the
+      counter/chips/mirror are consistent before and after
+      graph init and refresh on every cluster toggle, search
+      auto-expand and filter change — pinned by source-shape
+      fragments plus the Node init-order harness evaluating
+      the shipped graph block in browser eval order. The v22
+      live test's "Showing 0 of 26" + missing-chips defects
+      are the regressions this guard exists to catch.
   R10 checkTag matches the model (Cycle 10): a PROOFS entry's
       checkTag is "lean" iff its main proof's dimension 3
       ("Formal Lean verification") is "present", else "none" —
@@ -301,14 +315,24 @@
     # the completeness source) are not false positives; 8.7
     # stays banned by its own pattern and bare "Theorem 8" by
     # this one (self-tested below).
+    # Cycle 22 live-fix (Gemini Cycle 23 catch): (?![.\d])
+    # missed sentence-final "Theorem 8." because "." itself is
+    # in the class. Tightened to (?!\.\d|\d): "Theorem 8."
+    # and bare "Theorem 8" are banned, "Theorem 8.3" (Dumas)
+    # and "Theorem 81" still pass, "Theorem 8.7" stays banned
+    # by its own pattern (all self-tested below).
     _banned = {p: len(re.findall(p, html, re.I)) for p in
                (r"\bNQE\b", r"Theorem\s+8\.7\b", r"Jensen\s+stability",
-                r"Theorem\s+8(?![.\d])", r"Nonlinear\s+Quantum\s+Extensions",
+                r"Theorem\s+8(?!\.\d|\d)", r"Nonlinear\s+Quantum\s+Extensions",
                 r"\bThm\.?\s*8\.7\b")}
     _r2_self = (
-        bool(re.search(r"Theorem\s+8(?![.\d])", "Theorem 8", re.I))
+        bool(re.search(r"Theorem\s+8(?!\.\d|\d)", "Theorem 8", re.I))
+        and bool(re.search(r"Theorem\s+8(?!\.\d|\d)",
+                           "Theorem 8.", re.I))
         and bool(re.search(r"Theorem\s+8\.7\b", "Theorem 8.7", re.I))
-        and not re.search(r"Theorem\s+8(?![.\d])", "Theorem 8.3",
+        and not re.search(r"Theorem\s+8(?!\.\d|\d)", "Theorem 8.3",
+                          re.I)
+        and not re.search(r"Theorem\s+8(?!\.\d|\d)", "Theorem 81",
                           re.I))
     check("R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen "
           "stability / Theorem 8 / Nonlinear Quantum Extensions / "
@@ -1407,7 +1431,8 @@
         r17_ok = False
         r17_detail.append("nav label 'Research Lab (Unrefereed)' missing")
     for _pat in (r"\bNQE\b", r"Theorem\s+8\.7\b",
-                 r"Jensen\s+stability", r"Theorem\s+8(?![.\d])",
+                 r"Jensen\s+stability",
+                 r"Theorem\s+8(?!\.\d|\d)",
                  r"Nonlinear\s+Quantum\s+Extensions",
                  r"\bThm\.?\s*8\.7\b"):
         if re.search(_pat, _lab_region, re.I) \
@@ -2056,6 +2081,15 @@
           if r21_detail else "cones + pin rows match BFS")
 
     # --- R22: View-in-Lean URLs (Cycle 20, MN-BL-06) ---
+    # Cycle 22 live-fix: the docs-URL pattern is asserted per
+    # declaration_home. doc-gen4 serves module pages at SLASH
+    # paths for both homes (Mathlib/... and Init/... on
+    # mathlib4_docs — verified live 6 Dec 2026); the old
+    # dot-form paths 404 for every declaration, core and
+    # Mathlib alike. R22 now requires the exact slash-form
+    # URL per formal proof, sweeps every mathlib4_docs URL in
+    # the page against the strict slash pattern, and bans the
+    # dot form outright so the regression cannot return.
     r22_ok, r22_detail = True, []
     _REV22 = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
     _CORE22 = "611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9"
@@ -2064,18 +2098,25 @@
             _gh = ("https://github.com/leanprover/lean4/blob/"
                    f"{_CORE22}/src/{_f['mathlib_file']}"
                    f"#L{_f['mathlib_line']}")
+            _home_root22 = "Init/"
         elif _f.get("declaration_home") in (None, "mathlib"):
             _gh = (f"https://github.com/leanprover-community/mathlib4/"
                    f"blob/{_REV22}/{_f['mathlib_file']}"
                    f"#L{_f['mathlib_line']}")
+            _home_root22 = "Mathlib/"
         else:
             r22_ok = False
             r22_detail.append(
                 f"{_f['id']}: declaration_home "
                 f"{_f.get('declaration_home')!r} not allowed")
             continue
-        _docs_path = _f["mathlib_file"][:-5].replace("/", ".") \
+        _docs_path = _f["mathlib_file"][:-5] \
             if _f["mathlib_file"].endswith(".lean") else ""
+        if not _docs_path.startswith(_home_root22):
+            r22_ok = False
+            r22_detail.append(
+                f"{_f['id']}: docs path {_docs_path!r} does not "
+                f"start with its home root {_home_root22!r}")
         _docs = (f"https://leanprover-community.github.io/"
                  f"mathlib4_docs/{_docs_path}.html"
                  f"#{_f['mathlib_declaration']}")
@@ -2084,10 +2125,31 @@
             r22_detail.append(f"{_f['id']}: GitHub permalink absent")
         if _docs not in html:
             r22_ok = False
-            r22_detail.append(f"{_f['id']}: docs link absent")
+            r22_detail.append(
+                f"{_f['id']}: slash-form docs link absent "
+                f"({_docs})")
         if _f["id"] not in html:
             r22_ok = False
             r22_detail.append(f"{_f['id']}: formal id absent")
+    _docs_urls22 = re.findall(
+        r"https://leanprover-community\.github\.io/mathlib4_docs/"
+        r"[^\s\"'<>]+", html)
+    _strict22 = re.compile(
+        r"^https://leanprover-community\.github\.io/mathlib4_docs/"
+        r"(Mathlib|Init)/[A-Za-z0-9_/]+\.html#[^\s\"'<>]+$")
+    for _u in _docs_urls22:
+        if not _strict22.match(_u):
+            r22_ok = False
+            r22_detail.append(
+                f"docs URL violates slash pattern: {_u}")
+    if re.search(r"mathlib4_docs/[A-Za-z0-9_]*\.[A-Za-z0-9_.]*"
+                 r"\.html", html):
+        r22_ok = False
+        r22_detail.append("dot-form mathlib4_docs URL present "
+                          "(404 regression)")
+    if not _docs_urls22:
+        r22_ok = False
+        r22_detail.append("no mathlib4_docs URLs found at all")
     _queue_rows22 = html.count('class="queue-row"')
     if _queue_rows22 != len(model["formal_proofs"]):
         r22_ok = False
@@ -2691,6 +2753,76 @@
           f"stepper+clusters+companion pass; synthetic30 f="
           f"{_synth_f26}")
 
+    # --- R27: Cycle 22 live-fix init-order refresh contract ---
+    # The v22 live test found the counter stuck at "Showing 0
+    # of 26" and the cluster chips missing: the wiring's
+    # script-eval applyFilters() ran before graph init, read a
+    # cluster summary over an empty pos, and poisoned the
+    # chips container with a detached element. R27 pins the
+    # fix contract in the shipped bytes and runs the Node
+    # init-order harness (cycle22-work/livefix/
+    # test_init_order.js), which evaluates the shipped graph
+    # block verbatim against a DOM stub in browser eval order
+    # and asserts counter/chips/mirror consistency pre-init,
+    # post-init, on cluster toggle, on search auto-expand,
+    # on filter change, and through the deferred-layout path.
+    # Honest limit: no pixel rendering on this VM — the live
+    # re-test remains the rendering authority.
+    r27_ok, r27_detail = True, []
+    def _need27(frag, label):
+        if frag not in html:
+            r27_detail.append(f"{label}: {frag!r} absent")
+    _need27("window.onClusterChange = function",
+            "wiring cluster-change callback")
+    _need27("function refreshGraphCount()",
+            "single counter refresh path")
+    _need27("if (!layout) return null;",
+            "clusterSummary pre-init readiness")
+    _need27("clustersEl.isConnected",
+            "chips container re-attach")
+    _need27("clusterChange: function()",
+            "graph cluster-change notifier")
+    if html.count("cb.clusterChange();") != 4:
+        r27_detail.append(
+            "cb.clusterChange() call sites "
+            f"{html.count('cb.clusterChange();')} != 4 "
+            "(loadLayout/applyVisibility/setFieldCollapsed/"
+            "expandFieldsFor)")
+    for _src27 in ("graph_v2.js", "graph_wiring.js"):
+        _src_text27 = (_HERE / _src27).read_text(encoding="utf-8")
+        if _src_text27 not in html:
+            r27_detail.append(
+                f"{_src27} not embedded verbatim in shipped "
+                "HTML (harness would test stale bytes)")
+    import shutil as _sh27
+    import subprocess as _sp27
+    _node27 = _sh27.which("node")
+    _harness27 = (_HERE.parent / "cycle22-work" / "livefix"
+                  / "test_init_order.js")
+    if not _node27:
+        r27_detail.append("node not on PATH for R27")
+    elif not _harness27.exists():
+        r27_detail.append("init-order harness missing")
+    else:
+        _r27 = _sp27.run(
+            [_node27, str(_harness27), str(HTML)],
+            capture_output=True, text=True)
+        if _r27.returncode != 0:
+            _fails27 = [ln for ln in _r27.stdout.splitlines()
+                        if ln.startswith("FAIL")]
+            r27_detail.append(
+                "init-order harness failed: "
+                + ("; ".join(_fails27[:4]) or
+                   (_r27.stdout + _r27.stderr)[-300:]))
+    if r27_detail:
+        r27_ok = False
+    check("R27 Cycle 22 live-fix init-order counter/cluster "
+          "refresh contract",
+          r27_ok, "; ".join(r27_detail[:6])
+          if r27_detail else
+          "counter/chips/mirror consistent pre+post init, "
+          "toggles/search/filter refresh, deferred layout ok")
+
 
 except Exception as exc:  # the suite fails with a named check, never crashes
     check("suite_error", False, f"{type(exc).__name__}: {exc}")
```

### model/test_model.py

```diff
--- /home/hatch/workspace/commercial/mathnet/cycle22-work/livefix/baseline/test_model.py	2026-12-06 21:05:20.564828745 +0000
+++ /home/hatch/workspace/commercial/mathnet/model/test_model.py	2026-12-06 21:06:08.298923765 +0000
@@ -919,6 +919,16 @@
 # later step is explicitly marked link="motivates" with an
 # explanatory note. Narrative motivation must never masquerade as
 # a dependency edge.
+# Cycle 22 live-fix (Gemini Cycle 23 catch): an intervening
+# concept step no longer resets the adjacency check — ThmA ->
+# concept -> ThmB is checked exactly like ThmA -> ThmB (tt edge
+# or motivates marker), AND each intervening concept step must
+# be a real prerequisite concept of the following theorem
+# (theorem->concept dependency edge), so a concept bridge is
+# made of the following theorem's actual tools, not set
+# dressing. A motivates-marked theorem step relaxes both (the
+# whole joint is declared motivational). Trailing concept steps
+# with no following theorem fail: they claim tools nobody uses.
 _t18b_bad = []
 if isinstance(_gp, list):
     _thm_id_by_node = {}
@@ -929,8 +939,13 @@
                  for d in m["dependencies"]
                  if d.get("from_kind") == "theorem"
                  and d.get("to_kind") == "theorem"}
+    _tc_edges = {(d["from_id"], d["to_id"])
+                 for d in m["dependencies"]
+                 if d.get("from_kind") == "theorem"
+                 and d.get("to_kind") == "concept"}
     def _check_path_steps(_gid, _label, _steps):
         _prev_thm = None
+        _pending_concepts = []
         for _s in _steps or []:
             _node = _s.get("node") or _s.get("node_id") or ""
             _link = _s.get("link")
@@ -944,7 +959,9 @@
                     "has no explanatory note")
             _thm = _thm_id_by_node.get(_node)
             if _thm is None:
-                _prev_thm = None
+                # Concept step: remember it for the concept-link
+                # check; the theorem adjacency is NOT reset.
+                _pending_concepts.append(_node)
                 continue
             if _prev_thm is not None:
                 if (_thm, _prev_thm) not in _tt_edges \
@@ -953,7 +970,21 @@
                         f"{_gid} {_label}: adjacent theorems "
                         f"{_prev_thm} -> {_thm} have no "
                         "dependency edge and no motivates marker")
+            if _link != "motivates":
+                for _c in _pending_concepts:
+                    if (_thm, _c) not in _tc_edges:
+                        _t18b_bad.append(
+                            f"{_gid} {_label}: concept step "
+                            f"{_c!r} is not a prerequisite "
+                            f"concept of {_thm} (no "
+                            "theorem->concept edge)")
+            _pending_concepts = []
             _prev_thm = _thm
+        if _pending_concepts:
+            _t18b_bad.append(
+                f"{_gid} {_label}: trailing concept step(s) "
+                f"{_pending_concepts} not followed by a "
+                "theorem that uses them")
     for _g in _gp:
         _check_path_steps(_g.get("id"), "steps", _g.get("steps"))
         for _b in _g.get("branches") or []:
```

### run_all_checks.py

```diff
--- /home/hatch/workspace/commercial/mathnet/cycle22-work/livefix/baseline/run_all_checks.py	2026-12-06 21:05:20.578352517 +0000
+++ /home/hatch/workspace/commercial/mathnet/run_all_checks.py	2026-12-06 21:08:59.779923732 +0000
@@ -69,7 +69,7 @@
         ("model suite (T1-T19)", [sys.executable, "model/test_model.py"]),
         ("pipeline unit suite",
          [sys.executable, "lean-test/test_verify_pipeline.py"]),
-        ("generated-HTML suite (R0-R26)",
+        ("generated-HTML suite (R0-R27)",
          [sys.executable, "model/test_prototype.py"]),
         ("committed HTML freshness",
          [sys.executable, "model/check_committed_html.py"]),
```

### backlog.md

```diff
--- /home/hatch/workspace/commercial/mathnet/cycle22-work/livefix/baseline/backlog.md	2026-12-06 21:05:20.584721778 +0000
+++ /home/hatch/workspace/commercial/mathnet/backlog.md	2026-12-06 21:14:22.971923668 +0000
@@ -933,7 +933,17 @@
   desktop 0, narrow 2 — first non-zero narrow crossings at
   30; clusters are the mitigation path, routed inter-cluster
   bundles + the synthetic-100 (f)=405 residue keep this item
-  in progress. See cycle-22-log.md.
+  in progress. See cycle-22-log.md. Cycle 22 live-fix
+  (6 Dec 2026 evening): the v22 live test found the shipped
+  clusters unusable live — counter stuck at "Showing 0 of
+  26" (pre-init summary over empty pos, never refreshed)
+  and chips absent from the document (pre-init detached
+  container cached). Fixed disk-only with one refresh path
+  (onClusterChange after layout/visibility/toggle/expand,
+  pre-init counter fallback, container re-attach), guarded
+  by R27 + a Node init-order harness that reproduces both
+  defects on the pre-fix HTML; live re-test owed after
+  re-verification + upload. See cycle-22-log.md §10.
 - **Problem:** the desktop graph is a hand-searched 900×520
   packing; at 13 theorems the strengthened R13 metric (glyph
   boxes + margin + non-incident line crossings) already needs
```

### cycle-22-log.md (appended §10)

```diff
--- /home/hatch/workspace/commercial/mathnet/cycle22-work/livefix/baseline/cycle-22-log.md	2026-12-06 21:05:20.581409931 +0000
+++ /home/hatch/workspace/commercial/mathnet/cycle-22-log.md	2026-12-06 21:14:19.563923668 +0000
@@ -336,3 +336,174 @@
 - R26's in-suite synthetic-30 adds ~2 minutes to
   test_prototype (layout descent); accepted for an
   in-guard benchmark.
+
+## 10. Cycle 22 live-fix (6 Dec 2026, evening — disk only)
+
+The v22 live interaction test (deployed 6 Dec ~8:55pm)
+returned 6 PASS / 4 FAIL. Three FAILs were real defects;
+one was a test-brief error. This section records the
+fixes, all disk-only (no push, no deploy) pending Gemini
+re-verification. Model JSON untouched (no record changes,
+no regeneration): model SHA 31509749…, anchor 6119d780…,
+chain 296 cumulative c0b1afa15c81 — unchanged.
+
+### 10.1 Findings and root causes
+
+1. **Counter "Showing 0 of 26 theorems" on fresh load —
+   REAL BUG, parent diagnosis CONFIRMED and reproduced.**
+   graph_wiring.js calls applyFilters() at script-eval
+   time; graph_v2.js defers init to DOMContentLoaded
+   (readyState "loading" during parsing). The pre-init
+   applyFilters() called clusterSummary() over an empty
+   `pos`, derived drawnTheorems = 0, printed it, and
+   nothing re-ran the counter after init. Reproduced
+   exactly in the Node init-order harness against the
+   pre-fix HTML ("Showing 0 of 26 theorems" pre- and
+   post-DOMContentLoaded; corrects only on search/filter
+   interaction — matching the live observation).
+2. **Cluster chips not found live — REAL DEFECT (not a
+   tester miss), root cause found.** The same pre-init
+   applyFilters() → applyVisibility() → buildClusterChips()
+   → ensureClustersEl() created #graph-clusters while
+   `stage` was still undefined, cached the DETACHED div in
+   `clustersEl`, and every later buildClusterChips() built
+   chips into that never-inserted element. Chips were
+   therefore absent from the document at every viewport.
+   The harness reproduces it: pre-fix, getElementById
+   ('graph-clusters') is absent and chip count is 0 after
+   init. Secondary: even with attachment fixed, chips
+   built before a deferred layout load would have needed
+   the post-layout rebuild — loadLayout already rebuilds
+   them, and the fix makes that rebuild land in the
+   document.
+3. **Lean core docs link 404 — REAL BUG, wider than
+   reported.** _docs_url built dot-form paths
+   (Init.Data.Nat.Div.Basic.html) for ALL declarations.
+   Verified live 6 Dec 2026: dot-form URLs 404 for Init
+   AND Mathlib modules alike; doc-gen4 serves slash paths
+   (Init/Data/Nat/Div/Basic.html#Nat.div_add_mod,
+   Init/Prelude.html#Nat.mod_lt,
+   Mathlib/Data/Nat/Factors.html#Nat.primeFactorsList_unique
+   all serve). lean-lang.org/doc/api/… 404s for these
+   paths. So every docs link in v22 was broken; the live
+   test clicked the core one. The pinned GitHub source
+   links were and are correct.
+4. **Guided Path B "6 steps" — NOT A BUG.** Path B is
+   designed as Induction concept → Well-Ordering →
+   Division Algorithm → Bézout → Euclid's Lemma → FTA
+   (6 steps, Step 1 = c-induct), exactly as Gemini's
+   verdict describes. No change; the re-test brief should
+   expect 6 steps with Step 1 the Induction concept.
+
+### 10.2 Fixes (one consistent refresh path)
+
+- graph_v2.js: `cb.clusterChange()` notification fired at
+  the end of every state change that alters drawn counts
+  — successful loadLayout(), applyVisibility(),
+  setFieldCollapsed(), expandFieldsFor() (when fields
+  changed). `clusterSummaryNow()` returns null before the
+  first layout exists (no honest drawn count pre-init).
+  `ensureClustersEl()` re-attaches the container whenever
+  it is disconnected and the stage exists.
+- graph_wiring.js: counter derivation extracted to
+  `refreshGraphCount()` (falls back to the filter-visible
+  count while clusterSummary is null, so the counter is
+  never wrong at any instant); `window.onClusterChange`
+  refreshes it; applyFilters() ends with the same refresh.
+  Net effect: counter + chips + mirror are consistent
+  immediately after init with no user interaction, and
+  chip/pill toggles + search auto-expand refresh the
+  "(Y in collapsed clusters)" text at once (Gemini Cycle
+  23 catch (a), folded in).
+- build_prototype.py: `_docs_url` emits slash paths for
+  both homes (Mathlib/…, Init/…); queue copy states the
+  docs site is unpinned and "View in Lean" is the
+  version-exact link; detail_v20.js labels the docs link
+  "documentation (online)".
+- Gemini catch (b): T18b no longer resets `_prev_thm`
+  across concept steps — ThmA → concept → ThmB is
+  adjacency-checked (tt edge or motivates), AND each
+  intervening concept step must be a real prerequisite
+  concept of the following theorem (theorem→concept
+  edge), unless that theorem step is motivates-marked;
+  trailing concept steps fail. All three shipped paths
+  pass unchanged ((√2, Pythagoras) is a real tt edge;
+  √2→c-div/c-contra, Pythagoras→c-right,
+  Well-Ordering→c-induct concept edges all exist).
+- Gemini catch (c): R2 bare-8 lookahead tightened
+  `(?![.\d])` → `(?!\.\d|\d)` in R2 and R17: sentence-
+  final "Theorem 8." is now banned; Dumas "Theorem 8.3"
+  and "Theorem 81" still pass; 8.7 stays banned by its
+  own pattern. Self-test extended to all five cases.
+
+### 10.3 Guards + break-proofs
+
+- **R27 (new)**: source-shape pins for the refresh
+  contract (callback definition, refreshGraphCount,
+  pre-init null, isConnected re-attach, exactly 4
+  cb.clusterChange() call sites, graph sources embedded
+  verbatim) + runs the Node init-order harness
+  (cycle22-work/livefix/test_init_order.js), which
+  evaluates the shipped graph block verbatim in browser
+  eval order against a DOM stub: 32 assertions over
+  pre-init counter, post-init counter/chips/mirror,
+  callback firing, chip toggle, search auto-expand,
+  filter chip counts, pill expand, deferred-layout
+  (zero-size stage → ResizeObserver completion), narrow
+  layout. Against the pre-fix HTML the harness fails 24
+  assertions naming the live defects (counter 0, chips
+  absent) while search/filter counter assertions pass —
+  exactly the live signature.
+- **R22 (extended)**: exact slash-form docs URL asserted
+  per formal proof with per-home root check (Mathlib/ vs
+  Init/); every mathlib4_docs URL in the page swept
+  against the strict slash pattern; dot-form banned
+  outright.
+- **R2/R17**: tightened pattern + 5-case self-test.
+- **T18b**: strengthened as above.
+- Break-proofs (cycle22-work/livefix/
+  breakproofs_livefix.py; mutations on scratch copies,
+  canonical SHAs verified unchanged): harness mutations
+  (toggle-refresh, re-attach, readiness, loadLayout
+  notification, callback removal) each fail naming the
+  defect; R22 catches core + Mathlib dot-form regressions
+  naming the FML; R2 bans "Theorem 8."/"Theorem 8.7" and
+  passes "Theorem 8.3"/"Theorem 81" controls; T18b: the
+  OLD rule passes the Well-Ordering → c-div → Bézout
+  bypass (proving Gemini's catch), the new rule fails it,
+  plus unbacked concept bridge (c-cont before √2),
+  trailing concept, and direct swap all fail naming the
+  defect; R27 catches renamed callback + removed call
+  site. All controls pass.
+- PRE-FLIGHT OK 7/7 vs the Cycle 21 base; all 8 Node
+  suites pass (query 28, widgets 23, graph_v2 20,
+  Part A query 47, Part A graph 29, polish22 60,
+  clusters 74, init-order 32).
+- Rebuilt v22: 1,058,385 bytes, SHA-256
+  1fe43e937b91c46cad46265328421800a0db3d21393e557044be1af14c62282c
+  (was 1,055,660 / c2ba876f…).
+
+### 10.4 Honest limits + re-test owed
+
+- The init-order harness proves DOM-state consistency
+  (counter text, chip presence/connection/counts, mirror
+  membership, callback firing) in browser eval order. It
+  cannot prove pixel rendering, real canvas painting,
+  real layout sizes, or canvas pointer hit-testing (the
+  mirror pill button exercises the same toggleField path;
+  canvas pill hit maths is pure-tested in the cluster
+  suite). The parent live re-test remains the rendering
+  authority and must check: counter on fresh load (expect
+  "Showing 26 of 26 theorems" with no interaction), chips
+  below the stage (6 fields) + collapse/expand + counter
+  "(9 in collapsed clusters)" for Number theory, search
+  auto-expand from a collapsed cluster, Lean core docs
+  link landing on Nat.div_add_mod (and one Mathlib docs
+  link), cluster-toggle counter refresh with no filter
+  interaction, Guided Path B showing 6 steps (Step 1 =
+  Induction concept).
+- Docs links are unpinned (mathlib4_docs tracks the
+  latest toolchain); the pinned GitHub permalinks remain
+  the version-exact references and are labelled as such.
+- L4 0/26 (MN-BL-11) unchanged; nothing in this fix
+  touches evidence claims.
```

## §4 New files in full

### cycle22-work/livefix/test_init_order.js

```js
/* MATHNET Cycle 22 live-fix — init-order harness (R27).
 *
 * Reproduces, in Node, the exact script-eval order of the
 * shipped page: the graph block (LAYOUT/NODES/EDGES +
 * graph_v2.js + graph_wiring.js) is extracted VERBATIM from
 * the generated HTML and evaluated against a minimal DOM stub
 * with document.readyState === 'loading', so graph_v2 defers
 * init to DOMContentLoaded exactly as in the browser, while
 * the wiring's trailing applyFilters() runs immediately.
 *
 * What this proves (the Cycle 22 live defects):
 *   1. The counter reads "Showing N of N theorems" immediately
 *      after script eval (pre-init) — never "Showing 0".
 *   2. After DOMContentLoaded + layout load, the counter,
 *      cluster chips and keyboard mirror are all consistent
 *      with NO user interaction, and the onClusterChange
 *      refresh callback fired.
 *   3. Cluster chips are CONNECTED to the document (the
 *      pre-init detached-container defect is gone).
 *   4. Chip/pill toggles refresh the counter immediately
 *      (Gemini Cycle 23 catch), search auto-expands a
 *      collapsed cluster, filters update chip counts.
 *   5. The deferred-layout path (zero-size stage at init)
 *      keeps the counter honest and builds connected chips
 *      once the stage gains size.
 *
 * What this cannot prove: pixel rendering, real canvas
 * rasterisation, real layout sizes, pointer hit-testing on
 * the canvas (the mirror pill button exercises the same
 * toggleField path; canvas pointer maths is pure-tested in
 * the cluster suite). No DOM exists on this VM; the parent
 * live re-test remains the rendering authority.
 *
 * Run: node cycle22-work/livefix/test_init_order.js [html]
 * Exit 0 = all assertions pass; exit 1 = named failures.
 */
"use strict";
const fs = require("fs");
const path = require("path");
const vm = require("vm");

const HTML_PATH = process.argv[2] ||
  path.join(__dirname, "..", "..", "model",
            "generated-prototype-v22.html");
const html = fs.readFileSync(HTML_PATH, "utf8");

let pass = 0, fail = 0;
function check(name, cond, detail) {
  if (cond) { pass++; console.log("PASS " + name); }
  else { fail++; console.log("FAIL " + name + " :: " + detail); }
}

/* ---------- extract shipped code verbatim ---------- */
function extractBalanced(src, marker) {
  const i = src.indexOf(marker);
  if (i < 0) throw new Error("marker not found: " + marker);
  let j = i + marker.length;
  while (src[j] === " " || src[j] === "\t") j++;
  const open = src[j];
  const close = open === "[" ? "]" : "}";
  let depth = 0, inStr = false, esc = false;
  for (let k = j; k < src.length; k++) {
    const c = src[k];
    if (inStr) {
      if (esc) esc = false;
      else if (c === "\\") esc = true;
      else if (c === '"') inStr = false;
      continue;
    }
    if (c === '"') inStr = true;
    else if (c === open) depth++;
    else if (c === close) { depth--; if (depth === 0)
      return src.slice(j, k + 1); }
  }
  throw new Error("unbalanced: " + marker);
}
const proofsJson = extractBalanced(html, "var PROOFS =");
const tqJson = extractBalanced(html, "var TARGET_QUEUE =");
const gStart = html.indexOf("/* ================= GRAPH =================");
const gEnd = html.indexOf("/* ================= EXPLORE CARDS =================");
if (gStart < 0 || gEnd < 0 || gEnd <= gStart)
  throw new Error("graph block markers not found");
const graphBlock = html.slice(gStart, gEnd);
const PROOFS = JSON.parse(proofsJson);
const TARGET_QUEUE = JSON.parse(tqJson);
const N_THM = PROOFS.length;
const fields = [...new Set(PROOFS.map(p => p.field))].sort();
const ntCount = PROOFS.filter(p => p.field === "Number theory").length;
const anCount = PROOFS.filter(p => p.field === "Analysis").length;

/* ---------- minimal DOM stub ---------- */
function makeCtx() {
  const grad = { addColorStop() {} };
  const base = {
    createRadialGradient() { return grad; },
    createLinearGradient() { return grad; },
    measureText() { return { width: 0 }; },
  };
  /* Any other canvas method is a no-op; property writes land
     on the target. The harness asserts DOM/counter state,
     never pixels. */
  return new Proxy(base, {
    get(t, k) {
      if (k in t) return t[k];
      return () => {};
    },
    set(t, k, v) { t[k] = v; return true; },
  });
}
let elSeq = 0;
function makeElement(tag, doc) {
  const el = {
    _seq: elSeq++, tagName: tag.toUpperCase(), children: [],
    parentNode: null, attributes: {}, listeners: {},
    _classes: new Set(), style: {}, disabled: false,
    value: "", offsetWidth: 240, offsetHeight: 120,
    _text: "", _rect: { width: 0, height: 0, left: 0, top: 0 },
    width: 0, height: 0,
  };
  Object.defineProperty(el, "className", {
    get() { return [...el._classes].join(" "); },
    set(v) { el._classes = new Set(String(v).split(/\s+/).filter(Boolean)); },
  });
  el.classList = {
    add(c) { el._classes.add(c); },
    remove(c) { el._classes.delete(c); },
    contains(c) { return el._classes.has(c); },
    toggle(c, force) {
      const on = force === undefined ? !el._classes.has(c) : !!force;
      if (on) el._classes.add(c); else el._classes.delete(c);
      return on;
    },
  };
  Object.defineProperty(el, "textContent", {
    get() {
      return el._text + el.children.map(
        c => (c && c.textContent) || "").join("");
    },
    set(v) { el._text = String(v); el.children = []; },
  });
  Object.defineProperty(el, "innerHTML", {
    get() { return el._html || ""; },
    set(v) {
      el._html = String(v);
      if (v === "") { el.children = []; el._text = ""; }
    },
  });
  Object.defineProperty(el, "isConnected", {
    get() {
      let n = el;
      while (n) { if (n === doc.documentElement) return true;
                  n = n.parentNode; }
      return false;
    },
  });
  Object.defineProperty(el, "nextSibling", {
    get() {
      if (!el.parentNode) return null;
      const sibs = el.parentNode.children;
      const i = sibs.indexOf(el);
      return i >= 0 && i + 1 < sibs.length ? sibs[i + 1] : null;
    },
  });
  el.setAttribute = (k, v) => { el.attributes[k] = String(v); };
  el.getAttribute = k => (k in el.attributes ? el.attributes[k] : null);
  el.appendChild = child => {
    if (child.parentNode) {
      const i = child.parentNode.children.indexOf(child);
      if (i >= 0) child.parentNode.children.splice(i, 1);
    }
    child.parentNode = el; el.children.push(child); return child;
  };
  el.insertBefore = (child, ref) => {
    if (child.parentNode) {
      const i = child.parentNode.children.indexOf(child);
      if (i >= 0) child.parentNode.children.splice(i, 1);
    }
    child.parentNode = el;
    const i = ref ? el.children.indexOf(ref) : -1;
    if (i >= 0) el.children.splice(i, 0, child);
    else el.children.push(child);
    return child;
  };
  el.addEventListener = (t, fn) => {
    (el.listeners[t] = el.listeners[t] || []).push(fn);
  };
  el.dispatch = (t, ev) => {
    (el.listeners[t] || []).slice().forEach(fn => fn(ev || {}));
  };
  el.querySelectorAll = () => [];
  el.getBoundingClientRect = () => el._rect;
  el.focus = () => { doc.activeElement = el; el.dispatch("focus", {}); };
  el.click = () => el.dispatch("click", {});
  el.setPointerCapture = () => {};
  if (tag === "canvas") el.getContext = () => doc._ctx;
  return el;
}
function findById(root, id) {
  if (!root) return null;
  if (root.attributes && root.attributes.id === id) return root;
  if (root.id === id) return root;
  for (const c of root.children || []) {
    const hit = findById(c, id);
    if (hit) return hit;
  }
  return null;
}
function walk(root, fn) {
  fn(root);
  (root.children || []).forEach(c => walk(c, fn));
}

/* ---------- page builder ---------- */
function buildPage(opts) {
  const narrow = !!opts.narrow;
  const stageRect = opts.stageRect;
  let clock = 0;
  const rafQueue = new Map();
  let rafSeq = 0;
  const roCallbacks = [];
  const docListeners = {};
  const doc = {
    readyState: "loading", hidden: false, activeElement: null,
    _ctx: makeCtx(),
  };
  doc.documentElement = makeElement("html", doc);
  const body = makeElement("body", doc);
  doc.documentElement.appendChild(body);
  doc.body = body;
  doc.createElement = tag => makeElement(tag, doc);
  doc.createTextNode = t => ({ nodeType: 3, textContent: String(t),
                                parentNode: null, children: [] });
  doc.getElementById = id => findById(doc.documentElement, id);
  doc.addEventListener = (t, fn) => {
    (docListeners[t] = docListeners[t] || []).push(fn);
  };

  function el(tag, id, parent, cls) {
    const e = makeElement(tag, doc);
    if (id) { e.id = id; e.attributes.id = id; }
    if (cls) e.className = cls;
    if (parent) parent.appendChild(e);
    return e;
  }
  const wrap = el("div", null, body, "graph-wrap");
  const toolbar = el("div", null, wrap, "graph-toolbar");
  ["filter-field", "filter-technique", "filter-strength",
   "filter-formal", "filter-depth"].forEach(id => {
    const s = el("select", id, toolbar); s.value = "all";
  });
  el("button", "zoom-in", toolbar);
  el("button", "zoom-out", toolbar);
  el("button", "zoom-reset", toolbar);
  const pinBtn = el("button", "pin-tree", toolbar);
  pinBtn.disabled = true;
  el("span", "graph-count", toolbar, "graph-count");
  const search = el("input", "graph-search", toolbar);
  search.value = "";
  el("button", "chain-clear", toolbar);
  const banner = el("div", "chain-banner", wrap, "hidden");
  el("span", "chain-banner-text", banner);
  const stage = el("div", "graph-stage", wrap, "graph-stage");
  stage._rect = { width: stageRect.w, height: stageRect.h,
                  left: 0, top: 0 };
  el("canvas", "graph-canvas", stage);
  el("div", "graph-mirror", stage, "sr-only");
  el("div", "graph-preview", wrap, "hidden");
  el("span", "npv-title", wrap);
  el("span", "npv-plain", wrap);
  el("span", "npv-count", wrap);
  el("div", "pin-path", wrap);
  el("div", "graph-legend", wrap, "graph-legend");
  el("div", "inspector", wrap);
  const edgeInfo = el("div", "edge-info", wrap, "hidden");
  el("div", "ei-title", edgeInfo);
  el("div", "ei-rel", edgeInfo);
  el("div", "ei-src", edgeInfo);

  const qe = require(path.join(__dirname, "..", "..", "model",
                               "query_engine.js"));
  const sandbox = {
    console, document: doc,
    PROOFS, TARGET_QUEUE,
    renderInspector() {},
    escHTML(s) {
      return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;")
        .replace(/>/g, "&gt;").replace(/"/g, "&quot;");
    },
    setHash() {}, openDetail() {},
    searchTheorems: qe.searchTheorems,
    firstVisibleHit: qe.firstVisibleHit,
    matchMedia(q) {
      return { matches: narrow && /max-width: 860px/.test(q),
               addEventListener() {} };
    },
    requestAnimationFrame(cb) {
      const id = ++rafSeq; rafQueue.set(id, cb); return id;
    },
    cancelAnimationFrame(id) { rafQueue.delete(id); },
    devicePixelRatio: 1,
    performance: { now: () => clock },
    getComputedStyle: () => ({ getPropertyValue: () => "" }),
    ResizeObserver: class {
      constructor(cb) { roCallbacks.push(cb); }
      observe() {}
    },
    addEventListener() {},
  };
  sandbox.window = sandbox;
  vm.createContext(sandbox);

  function flushRAF() {
    let frames = 0;
    while (rafQueue.size && frames < 500) {
      const cbs = [...rafQueue.values()];
      rafQueue.clear();
      clock += 16;
      cbs.forEach(cb => cb(clock));
      frames++;
    }
    if (rafQueue.size)
      throw new Error("rAF queue never drained (spin?)");
  }
  function fireDOMContentLoaded() {
    doc.readyState = "interactive";
    (docListeners["DOMContentLoaded"] || []).slice()
      .forEach(fn => fn({}));
    doc.readyState = "complete";
    flushRAF();
  }
  function fireResizeObserver() {
    roCallbacks.slice().forEach(cb => cb([]));
    flushRAF();
  }
  function counter() {
    const c = doc.getElementById("graph-count");
    return c ? c.textContent : "(missing)";
  }
  function chips() {
    const out = [];
    walk(doc.documentElement, e => {
      if (e._classes && e._classes.has("cluster-chip")) out.push(e);
    });
    return out;
  }
  function chipFor(field) {
    return chips().find(c => c.getAttribute("data-field") === field);
  }
  function mirrorButtons() {
    const m = doc.getElementById("graph-mirror");
    return m ? m.children.filter(
      c => c._classes && c._classes.has("graph-mirror-btn")) : [];
  }
  return { sandbox, doc, stage, flushRAF, fireDOMContentLoaded,
           fireResizeObserver, counter, chips, chipFor,
           mirrorButtons,
           evalGraph() { vm.runInContext(graphBlock, sandbox); } };
}

const FULL = "Showing " + N_THM + " of " + N_THM + " theorems";

/* ---------- Scenario A: desktop, stage sized at init ---------- */
(function scenarioA() {
  const p = buildPage({ narrow: false,
                        stageRect: { w: 1200, h: 800 } });
  p.evalGraph();
  check("A1 counter correct pre-init (no 'Showing 0')",
        p.counter() === FULL, "counter=" + p.counter());
  let calls = 0;
  const orig = p.sandbox.onClusterChange;
  check("A1b wiring defines onClusterChange",
        typeof orig === "function", typeof orig);
  p.sandbox.onClusterChange = () => { calls++; orig(); };
  p.fireDOMContentLoaded();
  check("A2 onClusterChange fired on layout load", calls >= 1,
        "calls=" + calls);
  check("A2 counter correct after init, no interaction",
        p.counter() === FULL, "counter=" + p.counter());
  const clustersEl = p.doc.getElementById("graph-clusters");
  check("A3 clusters container connected to document",
        !!clustersEl && clustersEl.isConnected,
        clustersEl ? "disconnected" : "absent");
  const chips = p.chips();
  check("A3 one chip per field", chips.length === fields.length,
        "chips=" + chips.length + " fields=" + fields.length);
  let sum = 0, allExpanded = true;
  chips.forEach(c => {
    const name = c.children.find(
      x => x._classes && x._classes.has("cluster-chip-name"));
    const m = name && /· (\d+)$/.exec(name.textContent);
    sum += m ? parseInt(m[1], 10) : -999;
    if (c.getAttribute("aria-pressed") !== "false")
      allExpanded = false;
  });
  check("A3 chip counts sum to theorem total", sum === N_THM,
        "sum=" + sum);
  check("A3 all chips expanded by default", allExpanded, "");
  const mirror = p.mirrorButtons();
  const nConcepts = p.sandbox.CONCEPTS.length;
  check("A4 mirror lists every node after init",
        mirror.length === N_THM + nConcepts,
        "mirror=" + mirror.length);

  /* collapse Number theory via its chip */
  const before = calls;
  const ntChip = p.chipFor("Number theory");
  check("A5 Number theory chip exists to click", !!ntChip,
        "chip absent (container disconnected?)");
  if (ntChip) ntChip.click();
  p.flushRAF();
  check("A5 chip toggle fires onClusterChange", calls > before,
        "calls " + before + " -> " + calls);
  check("A5 counter refreshes immediately on chip toggle",
        p.counter() === "Showing " + (N_THM - ntCount) + " of " +
          N_THM + " theorems (" + ntCount +
          " in collapsed clusters)",
        "counter=" + p.counter());
  check("A5 chip pressed state",
        !!p.chipFor("Number theory") &&
        p.chipFor("Number theory").getAttribute("aria-pressed")
          === "true", "");
  const mirror2 = p.mirrorButtons();
  const pills = mirror2.filter(
    b => b._classes.has("graph-mirror-pill"));
  check("A5 mirror swaps collapsed theorems for one pill",
        mirror2.length === N_THM - ntCount + nConcepts + 1 &&
        pills.length === 1 &&
        pills[0].getAttribute("data-field") === "Number theory",
        "mirror=" + mirror2.length + " pills=" + pills.length);

  /* search auto-expands the collapsed cluster */
  const search = p.doc.getElementById("graph-search");
  search.value = "Bézout";
  search.dispatch("input", {});
  p.flushRAF();
  check("A6 search auto-expands collapsed cluster",
        !!p.chipFor("Number theory") &&
        p.chipFor("Number theory").getAttribute("aria-pressed")
          === "false", "");
  check("A6 counter shows search state",
        p.counter().includes("matching “Bézout”"),
        "counter=" + p.counter());
  check("A6 mirror contains the hit",
        p.mirrorButtons().some(
          b => b.getAttribute("data-node") === "bezout"), "");
  search.value = "";
  search.dispatch("input", {});
  p.flushRAF();
  check("A6 clearing search restores full counter",
        p.counter() === FULL, "counter=" + p.counter());

  /* filter updates counter + chip counts */
  const ff = p.doc.getElementById("filter-field");
  ff.value = "Analysis";
  ff.dispatch("change", {});
  p.flushRAF();
  check("A7 filter counter",
        p.counter() === "Showing " + anCount + " of " + N_THM +
          " theorems", "counter=" + p.counter());
  const anChip = p.chipFor("Analysis");
  const anName = anChip && anChip.children.find(
    x => x._classes && x._classes.has("cluster-chip-name"));
  check("A7 chip visible-count follows filter",
        !!anName && anName.textContent.endsWith("· " + anCount),
        anName ? anName.textContent : "chip absent");
  ff.value = "all";
  ff.dispatch("change", {});
  p.flushRAF();
  check("A7 clearing filter restores counter",
        p.counter() === FULL, "counter=" + p.counter());

  /* mirror pill click expands again */
  const ntChip2 = p.chipFor("Number theory");
  if (ntChip2) ntChip2.click();
  p.flushRAF();
  const pill = p.mirrorButtons().find(
    b => b._classes.has("graph-mirror-pill"));
  check("A8 pill present before expand", !!pill, "");
  if (pill) pill.click();
  p.flushRAF();
  check("A8 pill click expands + counter refreshes",
        p.counter() === FULL &&
        !!p.chipFor("Number theory") &&
        p.chipFor("Number theory").getAttribute("aria-pressed")
          === "false",
        "counter=" + p.counter());
})();

/* ---------- Scenario B: deferred layout (zero-size stage) ---- */
(function scenarioB() {
  const p = buildPage({ narrow: false,
                        stageRect: { w: 0, h: 0 } });
  p.evalGraph();
  check("B1 counter honest pre-init with hidden stage",
        p.counter() === FULL, "counter=" + p.counter());
  let calls = 0;
  const orig = p.sandbox.onClusterChange;
  p.sandbox.onClusterChange = () => { calls++; orig(); };
  p.fireDOMContentLoaded();
  check("B2 counter honest while layout deferred",
        p.counter() === FULL, "counter=" + p.counter());
  check("B2 no connected chips while stage has no size",
        p.chips().length === 0, "chips=" + p.chips().length);
  p.stage._rect = { width: 1200, height: 800, left: 0, top: 0 };
  p.fireResizeObserver();
  check("B3 layout completion fires onClusterChange",
        calls >= 1, "calls=" + calls);
  const clustersEl = p.doc.getElementById("graph-clusters");
  check("B3 chips connected after stage gains size",
        !!clustersEl && clustersEl.isConnected &&
        p.chips().length === fields.length,
        "chips=" + p.chips().length);
  check("B3 counter + mirror consistent after deferred layout",
        p.counter() === FULL &&
        p.mirrorButtons().length ===
          N_THM + p.sandbox.CONCEPTS.length,
        "counter=" + p.counter());
})();

/* ---------- Scenario C: narrow layout ---------- */
(function scenarioC() {
  const p = buildPage({ narrow: true,
                        stageRect: { w: 390, h: 700 } });
  p.evalGraph();
  check("C1 narrow counter correct pre-init",
        p.counter() === FULL, "counter=" + p.counter());
  p.fireDOMContentLoaded();
  check("C2 narrow counter + chips after init",
        p.counter() === FULL &&
        p.chips().length === fields.length,
        "counter=" + p.counter() + " chips=" + p.chips().length);
  const ntChipC = p.chipFor("Number theory");
  if (ntChipC) ntChipC.click();
  p.flushRAF();
  check("C3 narrow collapse refreshes counter",
        p.counter() === "Showing " + (N_THM - ntCount) + " of " +
          N_THM + " theorems (" + ntCount +
          " in collapsed clusters)",
        "counter=" + p.counter());
})();

console.log("\nRESULT: " + pass + " passed, " + fail + " failed");
process.exit(fail ? 1 : 0);
```

### cycle22-work/livefix/breakproofs_livefix.py

```python
#!/usr/bin/env python3
"""Cycle 22 live-fix break-proofs.

Every guard added/changed by the live-fix must FAIL on a
mutated input naming the defect, and PASS on the real input.
Mutations are applied to scratch copies only; canonical files
are SHA-verified untouched at the end.

  BP-1  init-order harness mutations (counter/chips/callback)
  BP-2  R22 docs-URL dot-form regression
  BP-3  R2 bare-8 tightening (banned + lawful controls)
  BP-4  T18b concept-step bypass (old rule passes, new fails)
  BP-5  R27 source-shape fragments
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LF = ROOT / "cycle22-work" / "livefix"
SCRATCH = LF / "scratch"
SCRATCH.mkdir(exist_ok=True)
HTML = ROOT / "model" / "generated-prototype-v22.html"
MODEL = ROOT / "model" / "mathnet-model-v1.json"
HARNESS = LF / "test_init_order.js"

results = []


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def record(name, ok, detail=""):
    results.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name +
          ((" :: " + detail) if detail else ""))


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True,
                       cwd=str(ROOT))
    return r.returncode, r.stdout + r.stderr


def mutate_html(name, old, new, count=1):
    text = HTML.read_text(encoding="utf-8")
    assert text.count(old) >= 1, f"{name}: anchor missing"
    out = SCRATCH / f"{name}.html"
    out.write_text(text.replace(old, new, count), encoding="utf-8")
    return out


def harness_fails_with(path, *needles):
    code, out = run(["node", str(HARNESS), str(path)])
    return code != 0 and all(n in out for n in needles), out


canonical_before = {str(p): sha(p) for p in
                    (HTML, MODEL, ROOT / "model" / "graph_v2.js",
                     ROOT / "model" / "graph_wiring.js",
                     ROOT / "model" / "test_prototype.py",
                     ROOT / "model" / "test_model.py")}

# ---------- BP-1: init-order harness mutations ----------
# M1: drop the cluster-toggle counter refresh (Gemini catch a).
m1 = mutate_html(
    "bp1-m1-no-toggle-refresh",
    "  /* Cycle 22 live-fix (Gemini Cycle 23 catch): a chip/pill\n"
    "     toggle changes the drawn counts, so the \"(Y in collapsed\n"
    "     clusters)\" counter refreshes immediately, not on the\n"
    "     next filter/search event. */\n"
    "  cb.clusterChange();",
    "  /* mutated: toggle refresh removed */")
ok, out = harness_fails_with(
    m1, "FAIL A5 counter refreshes immediately on chip toggle")
record("BP-1 M1 toggle-refresh removal caught", ok,
       "" if ok else out[-400:])

# M2: drop the chips-container re-attach (live defect 2).
m2 = mutate_html(
    "bp1-m2-no-reattach",
    "  if (stage && stage.parentNode && !clustersEl.isConnected)\n"
    "    stage.parentNode.insertBefore(clustersEl, stage.nextSibling);",
    "  /* mutated: re-attach removed */")
ok, out = harness_fails_with(
    m2, "FAIL A3 clusters container connected to document")
record("BP-1 M2 re-attach removal caught", ok,
       "" if ok else out[-400:])

# M3: drop the pre-init readiness null (live defect 1).
m3 = mutate_html(
    "bp1-m3-no-readiness",
    "  if (!layout) return null;\n"
    "  return clusterSummary(pos, NODES, visibleSet, collapsedFields);",
    "  return clusterSummary(pos, NODES, visibleSet, collapsedFields);")
ok, out = harness_fails_with(
    m3, "FAIL A1 counter correct pre-init",
    "Showing 0 of 26 theorems")
record("BP-1 M3 readiness removal caught (counter 0 returns)", ok,
       "" if ok else out[-400:])

# M4: drop the loadLayout refresh notification.
m4 = mutate_html(
    "bp1-m4-no-loadlayout-notify",
    "  /* Cycle 22 live-fix: the layout just became real (pos is\n"
    "     populated), so the drawn counts changed — refresh the\n"
    "     counter now instead of leaving the pre-init value on\n"
    "     screen until the next filter/search interaction. */\n"
    "  cb.clusterChange();",
    "  /* mutated: loadLayout notification removed */")
ok, out = harness_fails_with(
    m4, "FAIL A2 onClusterChange fired on layout load")
record("BP-1 M4 loadLayout notification removal caught", ok,
       "" if ok else out[-400:])

# M5: drop the wiring callback definition.
m5 = mutate_html(
    "bp1-m5-no-callback",
    "window.onClusterChange = function () {\n"
    "  refreshGraphCount();\n"
    "};",
    "/* mutated: onClusterChange removed */")
ok, out = harness_fails_with(
    m5, "FAIL A1b wiring defines onClusterChange")
record("BP-1 M5 callback removal caught", ok,
       "" if ok else out[-400:])

# Control: real HTML passes the harness.
code, out = run(["node", str(HARNESS), str(HTML)])
record("BP-1 control: fixed HTML passes harness",
       code == 0 and "32 passed, 0 failed" in out,
       out.strip().splitlines()[-1] if out.strip() else "")

# ---------- BP-2: R22 docs-URL regression ----------
def proto_check(path, check_id):
    code, out = run([sys.executable, "model/test_prototype.py",
                     str(path)])
    for line in out.splitlines():
        if check_id in line:
            return line.startswith("PASS"), line
    return False, "check line not found"

# Replace EVERY occurrence: the URL appears in both the
# PROOFS data and the Lean Centre queue, and R22's per-FML
# absence check must fire alongside the pattern sweep.
m = mutate_html(
    "bp2-core-dotform",
    "mathlib4_docs/Init/Data/Nat/Div/Basic.html#Nat.div_add_mod",
    "mathlib4_docs/Init.Data.Nat.Div.Basic.html#Nat.div_add_mod",
    count=99)
passed, line = proto_check(m, "R22 View-in-Lean")
record("BP-2 core dot-form docs URL caught by R22",
       not passed and "MN-FML-000026" in line, line[:200])

m = mutate_html(
    "bp2-mathlib-dotform",
    "mathlib4_docs/Mathlib/Data/Nat/Factors.html"
    "#Nat.primeFactorsList_unique",
    "mathlib4_docs/Mathlib.Data.Nat.Factors.html"
    "#Nat.primeFactorsList_unique",
    count=99)
passed, line = proto_check(m, "R22 View-in-Lean")
record("BP-2 Mathlib dot-form docs URL caught by R22",
       not passed and "MN-FML-000006" in line
       and "dot-form" in line, line[:200])

passed, line = proto_check(HTML, "R22 View-in-Lean")
record("BP-2 control: fixed HTML passes R22", passed, line[:120])

# ---------- BP-3: R2 bare-8 tightening ----------
for name, inject, expect_pass in (
        ("bp3-theorem-8-sentence", "Theorem 8.", False),
        ("bp3-theorem-8-7", "Theorem 8.7", False),
        ("bp3-theorem-8-3-lawful", "Theorem 8.3", True),
        ("bp3-theorem-81-lawful", "Theorem 81", True)):
    m = mutate_html(
        name, "Established Proven Results",
        "Established Proven Results (" + inject + ")")
    passed, line = proto_check(m, "R2 0 quarantine")
    record(f"BP-3 R2 {'passes' if expect_pass else 'bans'} "
           f"{inject!r}", passed == expect_pass, line[:200])

# ---------- BP-4: T18b concept-step bypass ----------
def model_check(path, test_py="model/test_model.py"):
    code, out = run([sys.executable, test_py, str(path)])
    for line in out.splitlines():
        if line.startswith(("PASS T18b", "FAIL T18b")):
            return line.startswith("PASS"), line
    return False, "T18b line not found: " + out[-300:]


def mutate_model(name, fn):
    m = json.loads(MODEL.read_text(encoding="utf-8"))
    fn(m)
    out = SCRATCH / f"{name}.json"
    out.write_text(json.dumps(m, ensure_ascii=False),
                   encoding="utf-8")
    return out


def gp(m, gid):
    return next(g for g in m["guided_paths"] if g["id"] == gid)


# M-T1: Well-Ordering -> c-div -> Bézout (no tt edge
# Bézout->Well-Ordering): the exact bypass Gemini named.
def mut_t1(m):
    steps = gp(m, "MN-GP-000002")["steps"]
    steps[2] = {"node": "c-div",
                "note": "mutated: concept replaces Division"}
mt1 = mutate_model("bp4-t1-adjacency-bypass", mut_t1)
passed_new, line_new = model_check(mt1)
passed_old, line_old = model_check(
    mt1, "cycle22-work/livefix/baseline/test_model.py")
record("BP-4 T1 adjacency-across-concept: old T18b passed it "
       "(bypass proven)", passed_old, line_old[:160])
record("BP-4 T1 adjacency-across-concept: new T18b fails it",
       not passed_new and "adjacent theorems" in line_new,
       line_new[:200])

# M-T2: Pythagoras -> c-cont -> √2: tt edge exists but √2 has
# no theorem->concept edge to c-cont.
def mut_t2(m):
    steps = gp(m, "MN-GP-000001")["steps"]
    gp(m, "MN-GP-000001")["steps"] = (
        steps[:2] + [{"node": "c-cont",
                      "note": "mutated: wrong concept bridge"}]
        + steps[4:])
mt2 = mutate_model("bp4-t2-concept-link", mut_t2)
passed, line = model_check(mt2)
record("BP-4 T2 unbacked concept bridge caught",
       not passed and "not a prerequisite concept" in line,
       line[:200])

# M-T3: trailing concept step.
def mut_t3(m):
    gp(m, "MN-GP-000003")["steps"].append(
        {"node": "c-prime", "note": "mutated: trailing concept"})
mt3 = mutate_model("bp4-t3-trailing", mut_t3)
passed, line = model_check(mt3)
record("BP-4 T3 trailing concept caught",
       not passed and "trailing concept" in line, line[:200])

# M-T4: direct adjacency regression (swap Euclid/Bézout).
def mut_t4(m):
    steps = gp(m, "MN-GP-000002")["steps"]
    steps[3], steps[4] = steps[4], steps[3]
mt4 = mutate_model("bp4-t4-direct-swap", mut_t4)
passed, line = model_check(mt4)
record("BP-4 T4 direct adjacency swap caught",
       not passed and "adjacent theorems" in line, line[:200])

passed, line = model_check(MODEL)
record("BP-4 control: canonical model passes T18b", passed,
       line[:120])

# ---------- BP-5: R27 source-shape fragments ----------
m = mutate_html(
    "bp5-callback-renamed",
    "window.onClusterChange = function",
    "window.onClusterChangeRenamed = function")
passed, line = proto_check(m, "R27 Cycle 22 live-fix")
record("BP-5 renamed callback caught by R27", not passed,
       line[:200])

m = mutate_html(
    "bp5-callsite-removed",
    "  cb.clusterChange(); /* auto-expand changed the drawn counts */",
    "  /* mutated: call site removed */")
passed, line = proto_check(m, "R27 Cycle 22 live-fix")
record("BP-5 removed call site caught by R27 (count)",
       not passed and "call sites" in line, line[:200])

passed, line = proto_check(HTML, "R27 Cycle 22 live-fix")
record("BP-5 control: fixed HTML passes R27", passed, line[:120])

# ---------- canonical files untouched ----------
untouched = all(sha(p) == h for p, h in canonical_before.items())
record("Canonical files SHA-unchanged by break-proofs",
       untouched, "")

n_fail = sum(1 for _, ok in results if not ok)
print(f"\nBREAK-PROOFS: {len(results) - n_fail}/{len(results)} "
      f"as expected")
sys.exit(1 if n_fail else 0)
```

## §5 Suite outputs (verbatim)

### PRE-FLIGHT (run_all_checks.py vs Cycle 21 base)

```
PASS T4a no duplicate IDs — 296 ids, 296 unique
PASS T4b every MN- reference resolves — missing: []
PASS T4c no duplicate contributor names — 26 contributors, names unique
PASS T1 every edge has a resolvable source — 52 edges, 0 without a source
PASS T2 at least one theorem→theorem edge — 19 found: ['MN-DEP-000008', 'MN-DEP-000011', 'MN-DEP-000012', 'MN-DEP-000013', 'MN-DEP-000015', 'MN-DEP-000028', 'MN-DEP-000029', 'MN-DEP-000030', 'MN-DEP-000031', 'MN-DEP-000033', 'MN-DEP-000034', 'MN-DEP-000036', 'MN-DEP-000041', 'MN-DEP-000045', 'MN-DEP-000047', 'MN-DEP-000048', 'MN-DEP-000050', 'MN-DEP-000051', 'MN-DEP-000052']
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
PASS T5c no orphan proofs — orphans: []
PASS T6a MN-PRF-000001 dim3 present has a successful run, standard axioms — run MN-VRF-000001
PASS T6a MN-PRF-000005 dim3 present has a successful run, standard axioms — run MN-VRF-000002
PASS T6a MN-PRF-000007 dim3 present has a successful run, standard axioms — run MN-VRF-000003
PASS T6a MN-PRF-000010 dim3 present has a successful run, standard axioms — run MN-VRF-000004
PASS T6a MN-PRF-000013 dim3 present has a successful run, standard axioms — run MN-VRF-000007
PASS T6a MN-PRF-000014 dim3 present has a successful run, standard axioms — run MN-VRF-000008
PASS T6a MN-PRF-000015 dim3 present has a successful run, standard axioms — run MN-VRF-000009
PASS T6a MN-PRF-000016 dim3 present has a successful run, standard axioms — run MN-VRF-000010
PASS T6a MN-PRF-000017 dim3 present has a successful run, standard axioms — run MN-VRF-000011
PASS T6a MN-PRF-000018 dim3 present has a successful run, standard axioms — run MN-VRF-000012
PASS T6a MN-PRF-000019 dim3 present has a successful run, standard axioms — run MN-VRF-000013
PASS T6a MN-PRF-000020 dim3 present has a successful run, standard axioms — run MN-VRF-000014
PASS T6a MN-PRF-000021 dim3 present has a successful run, standard axioms — run MN-VRF-000015
PASS T6a MN-PRF-000023 dim3 present has a successful run, standard axioms — run MN-VRF-000016
PASS T6a MN-PRF-000025 dim3 present has a successful run, standard axioms — run MN-VRF-000017
PASS T6a MN-PRF-000027 dim3 present has a successful run, standard axioms — run MN-VRF-000018
PASS T6a MN-PRF-000029 dim3 present has a successful run, standard axioms — run MN-VRF-000019
PASS T6a MN-PRF-000031 dim3 present has a successful run, standard axioms — run MN-VRF-000020
PASS T6a MN-PRF-000033 dim3 present has a successful run, standard axioms — run MN-VRF-000021
PASS T6a MN-PRF-000035 dim3 present has a successful run, standard axioms — run MN-VRF-000022
PASS T6a MN-PRF-000037 dim3 present has a successful run, standard axioms — run MN-VRF-000024
PASS T6a MN-PRF-000039 dim3 present has a successful run, standard axioms — run MN-VRF-000025
PASS T6a MN-PRF-000041 dim3 present has a successful run, standard axioms — run MN-VRF-000027
PASS T6a MN-PRF-000043 dim3 present has a successful run, standard axioms — run MN-VRF-000029
PASS T6a MN-PRF-000045 dim3 present has a successful run, standard axioms — run MN-VRF-000030
PASS T6a MN-PRF-000047 dim3 present has a successful run, standard axioms — run MN-VRF-000031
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
PASS T7 no NQE / Theorem 8.7 as content — scope_note exclusion mention only
PASS T7b no theorem/proof record for NQE
PASS T8 AI-discovery claims require human review — bad: []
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
PASS T9a2 source MN-SRC-000001 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000002 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000003 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000004 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000005 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000006 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000007 supports_theorems reciprocated by each theorem's status_sources — 1 theorem(s) reciprocate
PASS T9a2 source MN-SRC-000008 supports_theorems reciprocated by each theorem's status_sources — 26 theorem(s) reciprocate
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
PASS T10a manifest count matches theorems — manifest=26 actual=26
PASS T10b theorems ids contiguous from 1 (deletion breaks this) — ids=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026']
PASS T10a manifest count matches proofs — manifest=48 actual=48
PASS T10b proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-PRF-000001', 'MN-PRF-000002', 'MN-PRF-000003', 'MN-PRF-000004', 'MN-PRF-000005', 'MN-PRF-000006', 'MN-PRF-000007', 'MN-PRF-000008', 'MN-PRF-000009', 'MN-PRF-000010', 'MN-PRF-000011', 'MN-PRF-000012', 'MN-PRF-000013', 'MN-PRF-000014', 'MN-PRF-000015', 'MN-PRF-000016', 'MN-PRF-000017', 'MN-PRF-000018', 'MN-PRF-000019', 'MN-PRF-000020', 'MN-PRF-000021', 'MN-PRF-000022', 'MN-PRF-000023', 'MN-PRF-000024', 'MN-PRF-000025', 'MN-PRF-000026', 'MN-PRF-000027', 'MN-PRF-000028', 'MN-PRF-000029', 'MN-PRF-000030', 'MN-PRF-000031', 'MN-PRF-000032', 'MN-PRF-000033', 'MN-PRF-000034', 'MN-PRF-000035', 'MN-PRF-000036', 'MN-PRF-000037', 'MN-PRF-000038', 'MN-PRF-000039', 'MN-PRF-000040', 'MN-PRF-000041', 'MN-PRF-000042', 'MN-PRF-000043', 'MN-PRF-000044', 'MN-PRF-000045', 'MN-PRF-000046', 'MN-PRF-000047', 'MN-PRF-000048']
PASS T10a manifest count matches formal_proofs — manifest=30 actual=30
PASS T10b formal_proofs ids contiguous from 1 (deletion breaks this) — ids=['MN-FML-000001', 'MN-FML-000002', 'MN-FML-000003', 'MN-FML-000004', 'MN-FML-000005', 'MN-FML-000006', 'MN-FML-000007', 'MN-FML-000008', 'MN-FML-000009', 'MN-FML-000010', 'MN-FML-000011', 'MN-FML-000012', 'MN-FML-000013', 'MN-FML-000014', 'MN-FML-000015', 'MN-FML-000016', 'MN-FML-000017', 'MN-FML-000018', 'MN-FML-000019', 'MN-FML-000020', 'MN-FML-000021', 'MN-FML-000022', 'MN-FML-000023', 'MN-FML-000024', 'MN-FML-000025', 'MN-FML-000026', 'MN-FML-000027', 'MN-FML-000028', 'MN-FML-000029', 'MN-FML-000030']
PASS T10a manifest count matches verification_runs — manifest=31 actual=31
PASS T10b verification_runs ids contiguous from 1 (deletion breaks this) — ids=['MN-VRF-000001', 'MN-VRF-000002', 'MN-VRF-000003', 'MN-VRF-000004', 'MN-VRF-000005', 'MN-VRF-000006', 'MN-VRF-000007', 'MN-VRF-000008', 'MN-VRF-000009', 'MN-VRF-000010', 'MN-VRF-000011', 'MN-VRF-000012', 'MN-VRF-000013', 'MN-VRF-000014', 'MN-VRF-000015', 'MN-VRF-000016', 'MN-VRF-000017', 'MN-VRF-000018', 'MN-VRF-000019', 'MN-VRF-000020', 'MN-VRF-000021', 'MN-VRF-000022', 'MN-VRF-000023', 'MN-VRF-000024', 'MN-VRF-000025', 'MN-VRF-000026', 'MN-VRF-000027', 'MN-VRF-000028', 'MN-VRF-000029', 'MN-VRF-000030', 'MN-VRF-000031']
PASS T10a manifest count matches sources — manifest=68 actual=68
PASS T10b sources ids contiguous from 1 (deletion breaks this) — ids=['MN-SRC-000001', 'MN-SRC-000002', 'MN-SRC-000003', 'MN-SRC-000004', 'MN-SRC-000005', 'MN-SRC-000006', 'MN-SRC-000007', 'MN-SRC-000008', 'MN-SRC-000009', 'MN-SRC-000010', 'MN-SRC-000011', 'MN-SRC-000012', 'MN-SRC-000013', 'MN-SRC-000014', 'MN-SRC-000015', 'MN-SRC-000016', 'MN-SRC-000017', 'MN-SRC-000018', 'MN-SRC-000019', 'MN-SRC-000020', 'MN-SRC-000021', 'MN-SRC-000022', 'MN-SRC-000023', 'MN-SRC-000024', 'MN-SRC-000025', 'MN-SRC-000026', 'MN-SRC-000027', 'MN-SRC-000028', 'MN-SRC-000029', 'MN-SRC-000030', 'MN-SRC-000031', 'MN-SRC-000032', 'MN-SRC-000033', 'MN-SRC-000034', 'MN-SRC-000035', 'MN-SRC-000036', 'MN-SRC-000037', 'MN-SRC-000038', 'MN-SRC-000039', 'MN-SRC-000040', 'MN-SRC-000041', 'MN-SRC-000042', 'MN-SRC-000043', 'MN-SRC-000044', 'MN-SRC-000045', 'MN-SRC-000046', 'MN-SRC-000047', 'MN-SRC-000048', 'MN-SRC-000049', 'MN-SRC-000050', 'MN-SRC-000051', 'MN-SRC-000052', 'MN-SRC-000053', 'MN-SRC-000054', 'MN-SRC-000055', 'MN-SRC-000056', 'MN-SRC-000057', 'MN-SRC-000058', 'MN-SRC-000059', 'MN-SRC-000060', 'MN-SRC-000061', 'MN-SRC-000062', 'MN-SRC-000063', 'MN-SRC-000064', 'MN-SRC-000065', 'MN-SRC-000066', 'MN-SRC-000067', 'MN-SRC-000068']
PASS T10a manifest count matches dependencies — manifest=52 actual=52
PASS T10b dependencies ids contiguous from 1 (deletion breaks this) — ids=['MN-DEP-000001', 'MN-DEP-000002', 'MN-DEP-000003', 'MN-DEP-000004', 'MN-DEP-000005', 'MN-DEP-000006', 'MN-DEP-000007', 'MN-DEP-000008', 'MN-DEP-000009', 'MN-DEP-000010', 'MN-DEP-000011', 'MN-DEP-000012', 'MN-DEP-000013', 'MN-DEP-000014', 'MN-DEP-000015', 'MN-DEP-000016', 'MN-DEP-000017', 'MN-DEP-000018', 'MN-DEP-000019', 'MN-DEP-000020', 'MN-DEP-000021', 'MN-DEP-000022', 'MN-DEP-000023', 'MN-DEP-000024', 'MN-DEP-000025', 'MN-DEP-000026', 'MN-DEP-000027', 'MN-DEP-000028', 'MN-DEP-000029', 'MN-DEP-000030', 'MN-DEP-000031', 'MN-DEP-000032', 'MN-DEP-000033', 'MN-DEP-000034', 'MN-DEP-000035', 'MN-DEP-000036', 'MN-DEP-000037', 'MN-DEP-000038', 'MN-DEP-000039', 'MN-DEP-000040', 'MN-DEP-000041', 'MN-DEP-000042', 'MN-DEP-000043', 'MN-DEP-000044', 'MN-DEP-000045', 'MN-DEP-000046', 'MN-DEP-000047', 'MN-DEP-000048', 'MN-DEP-000049', 'MN-DEP-000050', 'MN-DEP-000051', 'MN-DEP-000052']
PASS T10a manifest count matches contributors — manifest=26 actual=26
PASS T10b contributors ids contiguous from 1 (deletion breaks this) — ids=['MN-CON-000001', 'MN-CON-000002', 'MN-CON-000003', 'MN-CON-000004', 'MN-CON-000005', 'MN-CON-000006', 'MN-CON-000007', 'MN-CON-000008', 'MN-CON-000009', 'MN-CON-000010', 'MN-CON-000011', 'MN-CON-000012', 'MN-CON-000013', 'MN-CON-000014', 'MN-CON-000015', 'MN-CON-000016', 'MN-CON-000017', 'MN-CON-000018', 'MN-CON-000019', 'MN-CON-000020', 'MN-CON-000021', 'MN-CON-000022', 'MN-CON-000023', 'MN-CON-000024', 'MN-CON-000025', 'MN-CON-000026']
PASS T10a manifest count matches pathways — manifest=4 actual=4
PASS T10b pathways ids contiguous from 1 (deletion breaks this) — ids=['MN-PTH-000001', 'MN-PTH-000002', 'MN-PTH-000003', 'MN-PTH-000004']
PASS T10a manifest count matches concepts — manifest=7 actual=7
PASS T10a manifest count matches ai_agents — manifest=1 actual=1
PASS T10b ai_agents ids contiguous from 1 (deletion breaks this) — ids=['MN-AGT-000001']
PASS T10a manifest count matches guided_paths — manifest=3 actual=3
PASS T10b guided_paths ids contiguous from 1 (deletion breaks this) — ids=['MN-GP-000001', 'MN-GP-000002', 'MN-GP-000003']
PASS T10c revision_history of MN-THM-000001 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000002 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8]
PASS T10c revision_history of MN-THM-000003 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000004 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000005 contiguous from 1 — versions=[1, 2, 3, 4, 5]
PASS T10c revision_history of MN-THM-000006 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6]
PASS T10c revision_history of MN-THM-000007 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000008 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000009 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000010 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000011 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000012 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000013 contiguous from 1 — versions=[1, 2, 3, 4]
PASS T10c revision_history of MN-THM-000014 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000015 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000016 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-THM-000017 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000018 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000019 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000020 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000021 contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of MN-THM-000022 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000023 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000024 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000025 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-THM-000026 contiguous from 1 — versions=[1]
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
PASS T10c revision_history of MN-SRC-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000003 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000004 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000005 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000006 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000007 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-SRC-000008 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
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
PASS T10c revision_history of MN-PTH-000001 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-PTH-000002 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of MN-PTH-000003 contiguous from 1 — versions=[1, 2, 3, 4, 5, 6, 7, 8, 9]
PASS T10c revision_history of MN-PTH-000004 contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of c-prime contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-div contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of c-contra contiguous from 1 — versions=[1, 2, 3]
PASS T10c revision_history of c-induct contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-right contiguous from 1 — versions=[1, 2]
PASS T10c revision_history of c-cont contiguous from 1 — versions=[1]
PASS T10c revision_history of c-inner contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-AGT-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-GP-000001 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-GP-000002 contiguous from 1 — versions=[1]
PASS T10c revision_history of MN-GP-000003 contiguous from 1 — versions=[1]
PASS T10d revision_chain recomputes (hash chain over current versions) — 296 entries, 296 records
PASS T10f chain anchor matches the model (tip + cumulative tip + length + model SHA + manifest counts) — anchor tip=4a38d4046c64 model tip=4a38d4046c64 anchor cumulative=c0b1afa15c81 current=c0b1afa15c81 anchor model sha=315097499dd2 current=315097499dd2
PASS T10e dated tombstone for the intentional NQE 8.7 removal — 1 tombstone(s)
PASS T10g anchor pins tombstones + environment hashes, tombstone count and per-tombstone hashes — anchor tombstones=3f7472b17ed6 current=3f7472b17ed6 anchor env=6efd73eea2b3 current=6efd73eea2b3 anchor count=1 actual=1 anchor tombstone_hashes=['64ef62fe'] current=['64ef62fe']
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
PASS T11b MN-PRF-000003 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000007 source_type=peer_reviewed_journal
PASS T11b MN-PRF-000021 peer-reviewed 'present' backed by a qualifying source — ref=MN-SRC-000036 source_type=peer_reviewed_journal
PASS T12a latest.json exists and parses
PASS T12b latest.json result is PASS/FAIL/ERROR — result=PASS
PASS T12c latest.json run_file exists in runs/ — run_file=run-20261206T200617200749Z.json
PASS T12d latest.json run_finished_utc is a valid ISO timestamp — run_finished_utc=2026-12-06T20:06:17.200512+00:00
PASS T12e latest.json verify_file_sha256 == model pin == on-disk file hash — latest=21ad3aba6c9e model=21ad3aba6c9e disk=21ad3aba6c9e
PASS T12e latest.json test_file_sha256 == model pin == on-disk file hash — latest=6aba60dad635 model=6aba60dad635 disk=6aba60dad635
PASS T12f latest.json is byte-identical to runs/<run_file> on disk — run file sha=f5d79319b8f2 latest sha=f5d79319b8f2
PASS T12g latest.json OBSERVED lean_toolchain / mathlib_rev match the model pins — observed toolchain=leanprover/lean4:v4.36.0 mathlib=fc4f59e577fe pinned toolchain=4.36.0 model toolchain=4.36.0 model mathlib=fc4f59e577fe
PASS T13a theorem statements non-empty and distinct — 26 statements, 26 distinct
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
PASS T13f theorem→theorem MN-DEP relationships are valid spec §3.2.6 values — 19 theorem→theorem edges, relationships valid
PASS T13g every MN-DEP relationship is a valid spec §3.2.6 value — 52 dependencies, relationships valid
PASS T13f no duplicate theorem→theorem (from_id, to_id) edges — 19 edges, all distinct
PASS T13f theorem→theorem dependency graph is acyclic (no A -> B -> A, no self-loop A -> A) — 19 edges, acyclic
PASS T13f MN-THM-000001 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000001 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000002 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000004', 'MN-THM-000005'] edges=['MN-THM-000004', 'MN-THM-000005']
PASS T13f MN-THM-000002 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000003 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000003 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000004 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000004 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000002'] edges=['MN-THM-000002']
PASS T13f MN-THM-000005 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000005 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000002'] edges=['MN-THM-000002']
PASS T13f MN-THM-000006 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000007'] edges=['MN-THM-000007']
PASS T13f MN-THM-000006 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000005', 'MN-THM-000008', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000020'] edges=['MN-THM-000005', 'MN-THM-000008', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000020']
PASS T13f MN-THM-000007 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000023'] edges=['MN-THM-000023']
PASS T13f MN-THM-000007 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000006', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019'] edges=['MN-THM-000006', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019']
PASS T13f MN-THM-000008 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000008 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000019'] edges=['MN-THM-000019']
PASS T13f MN-THM-000009 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000009 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000010 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000010 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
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
PASS T13f MN-THM-000019 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000020 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000006'] edges=['MN-THM-000006']
PASS T13f MN-THM-000020 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000021 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000021 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T13f MN-THM-000022 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000022 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000023'] edges=['MN-THM-000023']
PASS T13f MN-THM-000023 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000022'] edges=['MN-THM-000022']
PASS T13f MN-THM-000023 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000007'] edges=['MN-THM-000007']
PASS T13f MN-THM-000024 prerequisites match theorem→theorem MN-DEP edges — prerequisites=[] edges=[]
PASS T13f MN-THM-000024 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000025', 'MN-THM-000026', 'MN-THM-000016'] edges=['MN-THM-000016', 'MN-THM-000025', 'MN-THM-000026']
PASS T13f MN-THM-000025 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024'] edges=['MN-THM-000024']
PASS T13f MN-THM-000025 dependents match theorem→theorem MN-DEP edges — dependents=['MN-THM-000026', 'MN-THM-000016'] edges=['MN-THM-000016', 'MN-THM-000026']
PASS T13f MN-THM-000026 prerequisites match theorem→theorem MN-DEP edges — prerequisites=['MN-THM-000024', 'MN-THM-000025'] edges=['MN-THM-000024', 'MN-THM-000025']
PASS T13f MN-THM-000026 dependents match theorem→theorem MN-DEP edges — dependents=[] edges=[]
PASS T14 formal_proofs mathlib_declaration == VerifyClassics.lean #print axioms declarations — lean=['EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Fintype.exists_ne_map_eq_of_card_lt', 'Function.cantor_surjective', 'Int.gcd_eq_gcd_ab', 'Nat.ModEq.pow_totient', 'Nat.Prime.dvd_mul', 'Nat.div_add_mod', "Nat.find_min'", 'Nat.find_spec', 'Nat.infinite_setOfPred_prime', 'Nat.mod_lt', 'Nat.primeFactorsList_unique', 'Nat.prime_iff_fac_equiv_neg_one', 'Real.exists_isLUB', 'Real.geom_mean_le_arith_mean2_weighted', 'Real.not_summable_one_div_natCast', 'ZMod.chineseRemainder', 'ZMod.pow_card_sub_one_eq_one', 'abs_real_inner_le_norm', 'add_pow', 'den_dvd_of_is_root', 'exists_nat_gt', 'geom_sum_eq', 'intermediate_value_Icc', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'num_dvd_of_is_root', 'tendsto_subseq_of_bounded'] model=['EuclideanGeometry.angle_add_angle_add_angle_eq_pi', 'EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two', 'Finset.sum_range_id', 'Fintype.exists_ne_map_eq_of_card_lt', 'Function.cantor_surjective', 'Int.gcd_eq_gcd_ab', 'Nat.ModEq.pow_totient', 'Nat.Prime.dvd_mul', 'Nat.div_add_mod', "Nat.find_min'", 'Nat.find_spec', 'Nat.infinite_setOfPred_prime', 'Nat.mod_lt', 'Nat.primeFactorsList_unique', 'Nat.prime_iff_fac_equiv_neg_one', 'Real.exists_isLUB', 'Real.geom_mean_le_arith_mean2_weighted', 'Real.not_summable_one_div_natCast', 'ZMod.chineseRemainder', 'ZMod.pow_card_sub_one_eq_one', 'abs_real_inner_le_norm', 'add_pow', 'den_dvd_of_is_root', 'exists_nat_gt', 'geom_sum_eq', 'intermediate_value_Icc', 'irrational_sqrt_two', 'norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero', 'num_dvd_of_is_root', 'tendsto_subseq_of_bounded']
PASS T15 challenge_log schema on every theorem (L6)
PASS T16 computational_checks pinned to the recorded run (L5)
PASS T17 Proof Journey Levels 0-2 complete + provenance
PASS T18 guided_paths resolve to model records
PASS T18b guided-path adjacency is edge-backed or motivates
PASS T19 target queue disjoint from admitted theorems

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
Ran 83 tests in 2.047s

OK
[PASS] model suite (T1-T19)
[PASS] pipeline unit suite
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v22.html model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 26 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026']
PASS R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+stability': 0, 'Theorem\\s+8(?!\\.\\d|\\d)': 0, 'Nonlinear\\s+Quantum\\s+Extensions': 0, '\\bThm\\.?\\s*8\\.7\\b': 0} self_test=True
PASS R3 edges count matches model, all endpoints resolve — 52 edges in page, 52 in model, unresolved=[], field errors=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=19
PASS R4 evidence 5 rows per proof, labels + values match model — 26 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('26', '48', '52', '19', '30', '31') expected=(26, 48, 52, 19, 30, 31); 'Data model:' paragraphs=1 (must be 1)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['am-gm', 'angle-sum', 'archimedean', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'completeness', 'crt', 'division-algorithm', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'well-ordering', 'wilson'] visit ids=['am-gm', 'angle-sum', 'archimedean', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'completeness', 'crt', 'division-algorithm', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'well-ordering', 'wilson'] legacy=['am-gm', 'angle-sum', 'archimedean', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'completeness', 'crt', 'division-algorithm', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'well-ordering', 'wilson']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261206T200617200749Z.json (2026-12-06T20:06:17.200512+00:00, sha 21ad3aba6c9e…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 26 proofs, checkTag derived from dim3
PASS R11 emitted JavaScript parses (node --check on <script> + JSON parse of data blocks) — node --check OK (2 script block(s))
PASS R12 hero + Lean Centre + status-bar copy derived from the model (counts, evidence depth, last verification, manifesto verbatim, avatar once, VerifyClassics examples, axiom audit, run date) — 26 theorems, 26 formalised, 30 formal proofs
PASS R13 desktop graph geometry (LAYOUT glyph boxes + 2-unit margin, zero curve crossings, >=11px titles at 804px, canvas paint order labels last) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R14 graph + inspector interactivity present (canvas, mirror keyboard list, cones, pin-path, 7 tabs, levels, query box, filters) — 56 fragments + 7 tabs + levels ok
PASS R15 field-filter parity (options derived from the model: set equality, "All areas" first, model == page, both selects agree) — 26 fields, options == model fields ['Number theory', 'Algebra & series', 'Geometry', 'Combinatorics', 'Set theory & logic', 'Analysis']
PASS R16 narrow portrait layout (zero hard geometry violations, >=11px titles at 350px, aspect-fit stage, scroll pass-through) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R17 Research Lab segregation + honesty (disjoint ids, counts exclude preprints, banner verbatim, per-item chips + statements, quarantine regexes, RL-036 failure stated) — 39 preprints, 6 with Lean bundles, 0 human-refereed
PASS R18 AI/SI Breakthroughs guards (schema, two distinct sources, status enum, sourced numbers, Banzai bubbles verbatim, segregation, no proof language) — 14 breakthroughs, bubbles verbatim, sources linked
PASS R19 six-layer evidence derivations recomputed (layers, strength, depth, gate, status bar) — 26 theorems recomputed, bar matches
PASS R20 Established gate integrity in rendered data — gate counts {'ESTABLISHED': 26, 'UNDER_CHALLENGE': 0, 'NOT_ESTABLISHED': 0}
PASS R21 graph structural contract + cones vs Python BFS — cones + pin rows match BFS
PASS R22 View-in-Lean links pinned + Lean Centre queue — 30 queue rows, all permalinks pinned
PASS R23 query engine catalogue + Node suites + queue embed — catalogue + 6 Node suites pass
PASS R24 light-mode WCAG AA contrast + toggle persistence — all light pairs >= 4.5
PASS R25 Cycle 21 Part A live-test fix bundle — focus/search/refit/hash/evidence/redraw/copy guards pass
PASS R26 Cycle 22 paths/clusters/polish bundle — stepper+clusters+companion pass; synthetic30 f={'desktop': 0, 'narrow': 0}
PASS R27 Cycle 22 live-fix init-order counter/cluster refresh contract — counter/chips/mirror consistent pre+post init, toggles/search/filter refresh, deferred layout ok

RESULT: ALL CHECKS PASS
[PASS] generated-HTML suite (R0-R27)
latest.json: PASS — run-20261206T200617200749Z.json (2026-12-06T20:06:17.200512+00:00)
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v22.html model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
PASS R0 PROOFS/CONCEPTS/EDGES parse as JSON — proofs=list concepts=list edges=list
PASS R1 theorem count matches the model, MN- IDs match the model — 26 proofs, mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026'], model=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026']
PASS R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+stability': 0, 'Theorem\\s+8(?!\\.\\d|\\d)': 0, 'Nonlinear\\s+Quantum\\s+Extensions': 0, '\\bThm\\.?\\s*8\\.7\\b': 0} self_test=True
PASS R3 edges count matches model, all endpoints resolve — 52 edges in page, 52 in model, unresolved=[], field errors=[]
PASS R3b theorem->theorem edge sqrt2 -> pythagoras present — model theorem->theorem edges=19
PASS R4 evidence 5 rows per proof, labels + values match model — 26 proofs x 5 rows, values match model
PASS R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check) — 11 needles present
PASS R6 lean code-block wrapping CSS present (.term pre) (code-presence only) — rule=found
PASS R6b evidence-cell wrapping CSS present (td.note) (code-presence only) — rule=found
PASS R7 footer model counts match the model — footer=('26', '48', '52', '19', '30', '31') expected=(26, 48, 52, 19, 30, 31); 'Data model:' paragraphs=1 (must be 1)
PASS R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids — POS ids=['am-gm', 'angle-sum', 'archimedean', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'completeness', 'crt', 'division-algorithm', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'well-ordering', 'wilson'] visit ids=['am-gm', 'angle-sum', 'archimedean', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'completeness', 'crt', 'division-algorithm', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'well-ordering', 'wilson'] legacy=['am-gm', 'angle-sum', 'archimedean', 'bezout', 'binomial', 'bolzano-weierstrass', 'cantor', 'cauchy-schwarz', 'completeness', 'crt', 'division-algorithm', 'euclid-lemma', 'euler', 'fermat', 'fta', 'geom-sum', 'harmonic', 'ivt', 'pigeonhole', 'primes', 'pythagoras', 'rational-root', 'sqrt2', 'sum', 'well-ordering', 'wilson']
PASS R8b no duplicate MN- IDs or proof ids — mnIds=['MN-THM-000001', 'MN-THM-000002', 'MN-THM-000003', 'MN-THM-000004', 'MN-THM-000005', 'MN-THM-000006', 'MN-THM-000007', 'MN-THM-000008', 'MN-THM-000009', 'MN-THM-000010', 'MN-THM-000011', 'MN-THM-000012', 'MN-THM-000013', 'MN-THM-000014', 'MN-THM-000015', 'MN-THM-000016', 'MN-THM-000017', 'MN-THM-000018', 'MN-THM-000019', 'MN-THM-000020', 'MN-THM-000021', 'MN-THM-000022', 'MN-THM-000023', 'MN-THM-000024', 'MN-THM-000025', 'MN-THM-000026']
PASS R9 footer latest Lean re-run matches latest.json exactly (result + run file + run_finished_utc + sha prefix; banner iff FAIL/ERROR with result + timestamp + wording; FAIL banner only when no proof still claims verified and no formalised proof's dim3 is still present; footer note iff not PASS) — footer shows PASS — run-20261206T200617200749Z.json (2026-12-06T20:06:17.200512+00:00, sha 21ad3aba6c9e…); banner absent with result wording; footer note absent as required for PASS
PASS R10 checkTag matches the model (lean iff formal Lean verification present, else none) — 26 proofs, checkTag derived from dim3
PASS R11 emitted JavaScript parses (node --check on <script> + JSON parse of data blocks) — node --check OK (2 script block(s))
PASS R12 hero + Lean Centre + status-bar copy derived from the model (counts, evidence depth, last verification, manifesto verbatim, avatar once, VerifyClassics examples, axiom audit, run date) — 26 theorems, 26 formalised, 30 formal proofs
PASS R13 desktop graph geometry (LAYOUT glyph boxes + 2-unit margin, zero curve crossings, >=11px titles at 804px, canvas paint order labels last) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R14 graph + inspector interactivity present (canvas, mirror keyboard list, cones, pin-path, 7 tabs, levels, query box, filters) — 56 fragments + 7 tabs + levels ok
PASS R15 field-filter parity (options derived from the model: set equality, "All areas" first, model == page, both selects agree) — 26 fields, options == model fields ['Number theory', 'Algebra & series', 'Geometry', 'Combinatorics', 'Set theory & logic', 'Analysis']
PASS R16 narrow portrait layout (zero hard geometry violations, >=11px titles at 350px, aspect-fit stage, scroll pass-through) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R17 Research Lab segregation + honesty (disjoint ids, counts exclude preprints, banner verbatim, per-item chips + statements, quarantine regexes, RL-036 failure stated) — 39 preprints, 6 with Lean bundles, 0 human-refereed
PASS R18 AI/SI Breakthroughs guards (schema, two distinct sources, status enum, sourced numbers, Banzai bubbles verbatim, segregation, no proof language) — 14 breakthroughs, bubbles verbatim, sources linked
PASS R19 six-layer evidence derivations recomputed (layers, strength, depth, gate, status bar) — 26 theorems recomputed, bar matches
PASS R20 Established gate integrity in rendered data — gate counts {'ESTABLISHED': 26, 'UNDER_CHALLENGE': 0, 'NOT_ESTABLISHED': 0}
PASS R21 graph structural contract + cones vs Python BFS — cones + pin rows match BFS
PASS R22 View-in-Lean links pinned + Lean Centre queue — 30 queue rows, all permalinks pinned
PASS R23 query engine catalogue + Node suites + queue embed — catalogue + 6 Node suites pass
PASS R24 light-mode WCAG AA contrast + toggle persistence — all light pairs >= 4.5
PASS R25 Cycle 21 Part A live-test fix bundle — focus/search/refit/hash/evidence/redraw/copy guards pass
PASS R26 Cycle 22 paths/clusters/polish bundle — stepper+clusters+companion pass; synthetic30 f={'desktop': 0, 'narrow': 0}
PASS R27 Cycle 22 live-fix init-order counter/cluster refresh contract — counter/chips/mirror consistent pre+post init, toggles/search/filter refresh, deferred layout ok

RESULT: ALL CHECKS PASS
RESULT: FRESH — generated-prototype-v22.html matches the model and latest.json.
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

Totals: 26 theorems, 52 edges, 19 theorem→theorem edge(s)
QUERY OK: complete correct list for all 26 theorems and all 52 edges.
[PASS] model query
chain (Cycle 20 (11 collections)): OK — 296 entries verify
anchor: OK — tip=4a38d4046c64 model tip=4a38d4046c64 cumulative=c0b1afa15c81 model cumulative=c0b1afa15c81 tombstones=3f7472b17ed6 env=6efd73eea2b3 tombstone_count=1
[PASS] chain verify-only
base=HEAD~1 model_changed=True anchor_changed=True chain_length=237->296
RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, continuity holds, no count decreased
[PASS] anchor history
PRE-FLIGHT OK: all 7 checks passed.
```

### Node suite: test_query_engine.js

```
PASS match by legacy id
PASS match by synonym
PASS match by title
PASS match unknown -> null
PASS explain fta L0 kind
PASS explain cites record
PASS explain unauthored level falls back honestly
PASS path sqrt2->bezout directed exists
PASS path cites dep records
PASS path directed-absent but undirected found (via c-contra)
PASS path truly disconnected stated honestly
PASS foundational leader is bezout or euclid-lemma
PASS foundational counts transitive
PASS weakest first is Cantor (72)
PASS weakest lists L4 missing
PASS weakest notes Cantor L5 N/A
PASS missing lists queue + honesty note
PASS zero-axiom returns Cantor only
PASS search diagonal -> cantor first
PASS search synonym -> primes
PASS unknown -> refusal
PASS deterministic output
PASS citations for: Explain fta at level 0
PASS citations for: Most foundational results
PASS citations for: Weakest evidence trails
PASS citations for: Zero-axiom proofs
PASS citations for: diagonal
PASS citations for: path from sqrt2 to bezout

28 PASS, 0 FAIL
```

### Node suite: test_widgets.js

```
PASS frac reduces
PASS frac negative den
PASS fracAdd
PASS fracPow
PASS decimal 1/3
PASS decimal 2/3 rounds
PASS decimal 1/2 exact
PASS decimal 22/7
PASS decimal carry
PASS decimal negative
PASS geom partial == closed form (5 ratios x n=1..20)
PASS geom S_5 r=1/2 = 31/16
PASS geom limit r=1/2 = 2
PASS geom limit r=2/3 = 3
PASS geom limit r=-1/2 = 2/3
PASS S_20 < 2 exactly
PASS cantor anti-diagonal differs (exhaustive 3x3)
PASS cantor example
PASS pi(10)=4
PASS pi(100)=25
PASS pi(200)=46
PASS sieve marks 29 prime, 27 not
PASS sieve 0,1 not prime

23 PASS, 0 FAIL
```

### Node suite: test_graph_v2.js

```
ok   bezierPoint endpoints and midpoint
ok   bezierDistance: on-curve ~0, far point large
ok   easeOutCubic endpoints + monotonic
ok   pinchView keeps anchored world point under midpoint
ok   pinchView clamps k to [kMin,kMax]
ok   clampView pulls an off-stage view back
ok   previewPlacement: right side when room
ok   previewPlacement: flips left at right edge, clamps inside
ok   previewPlacement: bottom clamp + oversized card clamp
ok   cones(fta): ancestors include euclid-lemma + bezout, not sqrt2
ok   cones(sqrt2): prereq cone includes fta + pythagoras chain
ok   cones(bezout): descendants include euclid-lemma, fta, sqrt2, fermat
ok   pinPathLayout(sqrt2): concepts top, target bottom, chain ordered
ok   hitTestNode: core hit, touch radius, miss
ok   hitTestEdge: point on curve hits, far point misses
ok   computeControl bows away from nearest non-incident node
     desktop stage 900x1242 fonts {"edge":13,"sub":12.5,"title":16} titlePx@804 14.29 counts {"a_outside":0,"b_overlap":0,"c_core":0,"d_edge_label":0,"e_edge_overlap":0,"f_curve_crossings":0} soft {"curve_vs_core":0,"curve_vs_edge_label":12,"f_segments":0}
ok   geometry 13 (real Cycle 19 model): desktop hard == 0, titles >= 11px at 804px stage
     narrow stage 560x1038 counts {"a_outside":0,"b_overlap":0,"c_core":0,"d_edge_label":0,"e_edge_overlap":0,"f_curve_crossings":0} soft {"curve_vs_core":4,"curve_vs_edge_label":13,"f_segments":0}
ok   geometry 13 narrow: node/edge-label checks clean, crossings reported
ok   determinism: layout twice -> byte-identical JSON
     desktop stage 933.5x1322 titlePx@804 13.78 counts {"a_outside":0,"b_overlap":0,"c_core":0,"d_edge_label":0,"e_edge_overlap":0,"f_curve_crossings":0}
     narrow counts {"a_outside":0,"b_overlap":0,"c_core":0,"d_edge_label":0,"e_edge_overlap":0,"f_curve_crossings":0}
ok   geometry 16 (synthetic Cycle 20 shape): desktop hard == 0, titles >= 11px at 804px stage
skip geometry 100 (set MATHNET_GRAPH_TEST=full)

20 passed, 0 failed
```

### Node suite: test_partA_query.js

```
PASS fixture: FTA has recorded prerequisites
PASS deps form: What does the Fundamental Theorem of Arithmetic depend on?
PASS deps form: What does the Fundamental Theorem of Arithmetic depend on
PASS deps form: what does fta depend on
PASS deps form: what does FTA rely on?
PASS deps form: on what does fta depend
PASS deps form: what fta depends on
PASS deps form: prerequisites of fta
PASS deps form: prerequisites for the Fundamental Theorem of Arithmetic
PASS deps form: what are the prerequisites of fta?
PASS deps form: dependencies of fta
PASS deps form: what is fta built on
PASS deps form: what is the Fundamental Theorem of Arithmetic based on?
PASS deps form: what does MN-THM-000005 depend on
PASS deps form: what does unique factorisation depend on
PASS placeholder example is dependencies, not search/refusal
PASS placeholder answer links the proof page
PASS dependents form: what uses fta
PASS dependents form: what depends on fta
PASS dependents form: what depends on the Fundamental Theorem of Arithmetic?
PASS dependents form: which theorems use fta
PASS dependents form: what is built on fta
PASS dependents form: what rests on fta
PASS dependents form: dependents of fta
PASS dependents form: what uses MN-THM-000005
PASS dependents of a concept
PASS no-dependents stated honestly
PASS unknown deps target -> verbatim refusal
PASS refusal text unchanged
PASS refusal lists new catalogue forms
PASS explain with ? still explains
PASS foundational with ? still works
PASS deps answer deterministic
PASS search: empty query -> []
PASS search: whitespace -> []
PASS search: stopwords only -> []
PASS search 'prime': primes theorem first
PASS search 'prime': concept c-prime matched by label
PASS search 'euclid' (person): euclid-lemma best match
PASS search matches people via author field
PASS search 'geometry' (field): geometry theorems hit
PASS search by MN id: cantor first
PASS search synonym: fta first
PASS search statement/plain text: pythagoras hit
PASS search nonsense -> []
PASS search deterministic
PASS search scores sorted desc

47 PASS, 0 FAIL
```

### Node suite: test_partA_graph.js

```
PASS focusHighlight: visible node highlights itself
PASS focusHighlight: filtered-out node gets no ring
PASS focusHighlight: unknown id -> null
PASS focusHighlight: no focus -> null
PASS focusRingSpec theorem: double ring outside core
PASS focusRingSpec concept: ring outside concept core
PASS focusRingSpec: missing coreR falls back
PASS ensureVisible: centred node -> null
PASS ensureVisible: edge node -> camera move
PASS ensureVisible: moved view centres the node
PASS ensureVisible: zoom preserved on move
PASS visibleBox all: spans every node + pad
PASS visibleBox single: node + pad
PASS visibleBox none visible -> null
PASS fitViewToBox single node: centred
PASS fitViewToBox: zoom clamped to kMax
PASS fitViewToBox: zoom clamped to kMin
PASS fitViewToBox exact: k=2 centred at origin corner
PASS refit to subset zooms in vs fit-all
PASS drawDecision: real size draws
PASS drawDecision: zero width defers
PASS drawDecision: zero height defers
PASS drawDecision: 0x0 defers
PASS scheduler: first schedule accepted
PASS scheduler: pending while frame outstanding
PASS scheduler: second schedule coalesced
PASS scheduler: exactly one draw after frame
PASS scheduler: schedule again after frame
PASS scheduler: second frame draws again

29 PASS, 0 FAIL
```

### Node suite: test_polish22_query.js

```
PASS fixture: 21 theorems incl. Wilson/CRT/Euler
PASS fixture: Bézout direct dependents are Euclid/Wilson/CRT/Euler
PASS live phrasing -> dependents (not search)
PASS live phrasing names Euclid + Wilson + CRT + Euler
PASS live phrasing links all four dependents
PASS live phrasing cites Bézout + dep records
PASS FTA plural phrasing -> dependents
PASS FTA plural phrasing includes Irrationality of √2
PASS plural form: which theorems depend on bezout
PASS plural form: what theorems depend on bezout
PASS plural form: which results depend on bezout
PASS plural form: what results depend on bezout
PASS plural form: which theorems use bezout
PASS plural form: which results use bezout
PASS plural form: what theorems use bezout
PASS plural form: what results use bezout
PASS plural form: which theorems rely on bezout
PASS plural form: what theorems rely on bezout
PASS singular/legacy form: what depends on bezout
PASS singular/legacy form: what uses bezout
PASS singular/legacy form: what theorems depends on bezout
PASS singular/legacy form: what theorems uses bezout
PASS singular/legacy form: what is built on bezout
PASS singular/legacy form: what rests on bezout
PASS singular/legacy form: dependents of bezout
PASS singular/legacy form: which results rely on bezout
PASS no shadowing (dependencies): what does bezout depend on
PASS no shadowing (dependencies): What does the Fundamental Theorem of Arithmetic depend on?
PASS no shadowing (dependencies): what does euclid-lemma rely on
PASS no shadowing (dependencies): what fta depends on
PASS trailing ! still dispatches to dependents
PASS gibberish -> refusal
PASS refusal string byte-identical
PASS plural form, unknown target -> refusal (not search)
PASS plural use form, unknown target -> refusal
PASS live phrasing answer deterministic
PASS firstVisibleHit exported
PASS firstVisibleHit: first hit when all visible (map)
PASS firstVisibleHit: skips hidden first hit
PASS firstVisibleHit: skips multiple hidden hits
PASS firstVisibleHit: null when none visible (empty map)
PASS firstVisibleHit: null when visible set lacks every hit
PASS firstVisibleHit: null for empty hits
PASS firstVisibleHit: null for missing hits
PASS firstVisibleHit: Set visibleIds works
PASS firstVisibleHit: array visibleIds works
PASS firstVisibleHit: null visibleIds = unrestricted (first hit)
PASS firstVisibleHit: returns the hit object itself
PASS firstVisibleHit: visible concept hit is pickable
PASS firstVisibleHit: bare string hits tolerated
PASS integration: 'prime' search returns hits to filter
PASS integration: first hit filtered out -> second hit picked
PASS integration: everything filtered out -> null
PASS integration: all hits visible -> top hit picked
PASS wiring: Enter uses firstVisibleHit(hits, currentVisibleIds())
PASS wiring: old focusNode(hits[0].id) gone
PASS wiring: focus goes to the picked target
PASS wiring: no visible target -> no focus call (guard return)
PASS wiring: currentVisibleIds + visibleIdSetFor defined
PASS wiring: expandFieldsFor typeof-guarded, before focusing

60 PASS, 0 FAIL
```

### Node suite: test_clusters.js

```
PASS pills: nothing collapsed -> no pills
PASS pills: null collapsed -> no pills
PASS pills: one pill for collapsed NT
PASS pills: count = visible theorems in field (3)
PASS pills: ids sorted, concepts excluded
PASS pills: centroid is the mean of member positions
PASS pills: two collapsed fields -> two pills sorted by field
PASS pills: concept with field Geometry is NOT in the Geo pill
PASS pills: filter-hidden theorems leave count + centroid
PASS pills: collapsed field with zero visible theorems -> no pill
PASS drawVisible: visible + expanded -> drawn
PASS drawVisible: visible + collapsed theorem -> hidden
PASS drawVisible: concept in a collapsed-named field still drawn
PASS drawVisible: filter-hidden stays hidden when expanded
PASS drawVisible: unknown id -> false
PASS drawVisibleSet: NT collapsed leaves Geo + concepts
PASS drawVisibleSet: default equals all nodes
PASS mirror: collapsed theorems absent, pill present once
PASS mirror: concepts unaffected by collapse
PASS mirror: nothing collapsed == mirrorIds membership
PASS mirror: filtered mirror keeps pill count honest
PASS mirrorIds: old signature still filters (regression)
PASS counter: hidden count = pill counts summed
PASS counter: summary arithmetic (visible/drawn/hidden)
PASS counter: filtered summary counts visible only
PASS fieldList: totals + visible per field, sorted
PASS toggleCollapsed: adds field, input unmutated
PASS toggleCollapsed: off removes the field
PASS expandFields: removes listed fields, input unmutated
PASS expandFor: hit in collapsed field expands it
PASS expandFor: hits across fields -> both, sorted
PASS expandFor: expanded-field hit -> nothing
PASS expandFor: concept hit never expands
PASS expandFor: unknown/empty ids ignored
PASS chainAutoExpand: selected in collapsed field expands
PASS chainAutoExpand: hover in collapsed field expands
PASS chainAutoExpand: expanded selection -> no-op
PASS collapseSideEffects: selection+focus inside clear, hover kept
PASS collapseSideEffects: outside selection/focus untouched
PASS pillText: field + count (plural + singular)
PASS pillAriaLabel: exact accessible name
PASS pillAriaLabel: singular theorem
PASS pillRect: centred on centroid, min width honoured
PASS hitTestPill: centre hits, far point misses
PASS hitTestPill: nearest pill wins on overlap
PASS pillFocusHighlight: known field -> pill, else null
PASS endpoints: plain edge resolves to node positions
PASS endpoints: collapsed endpoint resolves to pill centre
PASS endpoints: two collapsed fields -> pill to pill
PASS endpoints: same-pill edge is internal
PASS endpoints: unresolvable endpoint -> null
PASS endpoints: resolution works via pills[].ids without meta
PASS bundles: Geo->NT collapses to one pill->pill bundle x2
PASS bundles: internal edges excluded (NT x2 + Geo x1 gone)
PASS bundles: theorem->concept aggregates to pill->concept
PASS bundles: nothing collapsed -> every edge plain, count 1
PASS bundles: filter-hidden edges excluded
PASS bundles: aggregated control point is finite + clamped
PASS chainPills: pill touching the chain is flagged
PASS focus: collapsed node gets no ring (drawn-set composition)
PASS drawnBox: no collapse == visibleBox
PASS drawnBox: pill rect extends the box past node centres
PASS drawnBox: nothing drawn -> null
PASS defer: drawDecision(0,0) defers
PASS defer: action queues no frame, marks redraw pending
PASS defer: zero-size draws queue no rAF frame
PASS defer: needsRedraw records the debt
PASS defer: observer reschedule queues exactly one frame
PASS defer: queued frame runs the draw callback once
PASS defer: a sized draw clears the redraw debt
PASS defer: draw() body contains no scheduleDraw() call
PASS defer: draw() applies drawDeferAction on the defer path
PASS clusters: draw() paints pills + skips aggregated labels
PASS api: source exposes the cluster API surface

74 PASS, 0 FAIL
```

### Node suite: test_init_order.js

```
PASS A1 counter correct pre-init (no 'Showing 0')
PASS A1b wiring defines onClusterChange
PASS A2 onClusterChange fired on layout load
PASS A2 counter correct after init, no interaction
PASS A3 clusters container connected to document
PASS A3 one chip per field
PASS A3 chip counts sum to theorem total
PASS A3 all chips expanded by default
PASS A4 mirror lists every node after init
PASS A5 Number theory chip exists to click
PASS A5 chip toggle fires onClusterChange
PASS A5 counter refreshes immediately on chip toggle
PASS A5 chip pressed state
PASS A5 mirror swaps collapsed theorems for one pill
PASS A6 search auto-expands collapsed cluster
PASS A6 counter shows search state
PASS A6 mirror contains the hit
PASS A6 clearing search restores full counter
PASS A7 filter counter
PASS A7 chip visible-count follows filter
PASS A7 clearing filter restores counter
PASS A8 pill present before expand
PASS A8 pill click expands + counter refreshes
PASS B1 counter honest pre-init with hidden stage
PASS B2 counter honest while layout deferred
PASS B2 no connected chips while stage has no size
PASS B3 layout completion fires onClusterChange
PASS B3 chips connected after stage gains size
PASS B3 counter + mirror consistent after deferred layout
PASS C1 narrow counter correct pre-init
PASS C2 narrow counter + chips after init
PASS C3 narrow collapse refreshes counter

RESULT: 32 passed, 0 failed
```

### Init-order harness vs PRE-FIX baseline HTML (defect reproduction)

```
FAIL A1 counter correct pre-init (no 'Showing 0') :: counter=Showing 0 of 26 theorems
FAIL A1b wiring defines onClusterChange :: undefined
FAIL A2 onClusterChange fired on layout load :: calls=0
FAIL A2 counter correct after init, no interaction :: counter=Showing 0 of 26 theorems
FAIL A3 clusters container connected to document :: absent
FAIL A3 one chip per field :: chips=0 fields=6
FAIL A3 chip counts sum to theorem total :: sum=0
PASS A3 all chips expanded by default
PASS A4 mirror lists every node after init
FAIL A5 Number theory chip exists to click :: chip absent (container disconnected?)
FAIL A5 chip toggle fires onClusterChange :: calls 0 -> 0
FAIL A5 counter refreshes immediately on chip toggle :: counter=Showing 0 of 26 theorems
FAIL A5 chip pressed state :: 
FAIL A5 mirror swaps collapsed theorems for one pill :: mirror=33 pills=0
FAIL A6 search auto-expands collapsed cluster :: 
PASS A6 counter shows search state
PASS A6 mirror contains the hit
PASS A6 clearing search restores full counter
PASS A7 filter counter
FAIL A7 chip visible-count follows filter :: chip absent
PASS A7 clearing filter restores counter
FAIL A8 pill present before expand :: 
FAIL A8 pill click expands + counter refreshes :: counter=Showing 26 of 26 theorems
FAIL B1 counter honest pre-init with hidden stage :: counter=Showing 0 of 26 theorems
FAIL B2 counter honest while layout deferred :: counter=Showing 0 of 26 theorems
PASS B2 no connected chips while stage has no size
FAIL B3 layout completion fires onClusterChange :: calls=0
FAIL B3 chips connected after stage gains size :: chips=0
FAIL B3 counter + mirror consistent after deferred layout :: counter=Showing 0 of 26 theorems
FAIL C1 narrow counter correct pre-init :: counter=Showing 0 of 26 theorems
FAIL C2 narrow counter + chips after init :: counter=Showing 0 of 26 theorems chips=0
FAIL C3 narrow collapse refreshes counter :: counter=Showing 0 of 26 theorems

RESULT: 8 passed, 24 failed
```

## §6 Break-proofs (verbatim)

```
PASS BP-1 M1 toggle-refresh removal caught
PASS BP-1 M2 re-attach removal caught
PASS BP-1 M3 readiness removal caught (counter 0 returns)
PASS BP-1 M4 loadLayout notification removal caught
PASS BP-1 M5 callback removal caught
PASS BP-1 control: fixed HTML passes harness :: RESULT: 32 passed, 0 failed
PASS BP-2 core dot-form docs URL caught by R22 :: FAIL R22 View-in-Lean links pinned + Lean Centre queue — MN-FML-000026: slash-form docs link absent (https://leanprover-community.github.io/mathlib4_docs/Init/Data/Nat/Div/Basic.html#Nat.div_add_mod);
PASS BP-2 Mathlib dot-form docs URL caught by R22 :: FAIL R22 View-in-Lean links pinned + Lean Centre queue — MN-FML-000006: slash-form docs link absent (https://leanprover-community.github.io/mathlib4_docs/Mathlib/Data/Nat/Factors.html#Nat.primeFactors
PASS BP-2 control: fixed HTML passes R22 :: PASS R22 View-in-Lean links pinned + Lean Centre queue — 30 queue rows, all permalinks pinned
PASS BP-3 R2 bans 'Theorem 8.' :: FAIL R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+st
PASS BP-3 R2 bans 'Theorem 8.7' :: FAIL R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 1, 'Jensen\\s+st
PASS BP-3 R2 passes 'Theorem 8.3' :: PASS R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+st
PASS BP-3 R2 passes 'Theorem 81' :: PASS R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen stability / Theorem 8 / Nonlinear Quantum Extensions / Thm 8.7, regex-scoped) — counts={'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+st
PASS BP-4 T1 adjacency-across-concept: old T18b passed it (bypass proven) :: PASS T18b guided-path adjacency is edge-backed or motivates
PASS BP-4 T1 adjacency-across-concept: new T18b fails it :: FAIL T18b guided-path adjacency is edge-backed or motivates — MN-GP-000002 steps: adjacent theorems MN-THM-000022 -> MN-THM-000007 have no dependency edge and no motivates marker
PASS BP-4 T2 unbacked concept bridge caught :: FAIL T18b guided-path adjacency is edge-backed or motivates — MN-GP-000001 steps: concept step 'c-cont' is not a prerequisite concept of MN-THM-000002 (no theorem->concept edge)
PASS BP-4 T3 trailing concept caught :: FAIL T18b guided-path adjacency is edge-backed or motivates — MN-GP-000003 steps: trailing concept step(s) ['c-prime'] not followed by a theorem that uses them
PASS BP-4 T4 direct adjacency swap caught :: FAIL T18b guided-path adjacency is edge-backed or motivates — MN-GP-000002 steps: adjacent theorems MN-THM-000023 -> MN-THM-000006 have no dependency edge and no motivates marker; MN-GP-000002 steps: 
PASS BP-4 control: canonical model passes T18b :: PASS T18b guided-path adjacency is edge-backed or motivates
PASS BP-5 renamed callback caught by R27 :: FAIL R27 Cycle 22 live-fix init-order counter/cluster refresh contract — wiring cluster-change callback: 'window.onClusterChange = function' absent; graph_wiring.js not embedded verbatim in shipped HT
PASS BP-5 removed call site caught by R27 (count) :: FAIL R27 Cycle 22 live-fix init-order counter/cluster refresh contract — cb.clusterChange() call sites 3 != 4 (loadLayout/applyVisibility/setFieldCollapsed/expandFieldsFor); graph_v2.js not embedded v
PASS BP-5 control: fixed HTML passes R27 :: PASS R27 Cycle 22 live-fix init-order counter/cluster refresh contract — counter/chips/mirror consistent pre+post init, 
PASS Canonical files SHA-unchanged by break-proofs

BREAK-PROOFS: 23/23 as expected
```

## §7 Log §10 (verbatim)

## 10. Cycle 22 live-fix (6 Dec 2026, evening — disk only)

The v22 live interaction test (deployed 6 Dec ~8:55pm)
returned 6 PASS / 4 FAIL. Three FAILs were real defects;
one was a test-brief error. This section records the
fixes, all disk-only (no push, no deploy) pending Gemini
re-verification. Model JSON untouched (no record changes,
no regeneration): model SHA 31509749…, anchor 6119d780…,
chain 296 cumulative c0b1afa15c81 — unchanged.

### 10.1 Findings and root causes

1. **Counter "Showing 0 of 26 theorems" on fresh load —
   REAL BUG, parent diagnosis CONFIRMED and reproduced.**
   graph_wiring.js calls applyFilters() at script-eval
   time; graph_v2.js defers init to DOMContentLoaded
   (readyState "loading" during parsing). The pre-init
   applyFilters() called clusterSummary() over an empty
   `pos`, derived drawnTheorems = 0, printed it, and
   nothing re-ran the counter after init. Reproduced
   exactly in the Node init-order harness against the
   pre-fix HTML ("Showing 0 of 26 theorems" pre- and
   post-DOMContentLoaded; corrects only on search/filter
   interaction — matching the live observation).
2. **Cluster chips not found live — REAL DEFECT (not a
   tester miss), root cause found.** The same pre-init
   applyFilters() → applyVisibility() → buildClusterChips()
   → ensureClustersEl() created #graph-clusters while
   `stage` was still undefined, cached the DETACHED div in
   `clustersEl`, and every later buildClusterChips() built
   chips into that never-inserted element. Chips were
   therefore absent from the document at every viewport.
   The harness reproduces it: pre-fix, getElementById
   ('graph-clusters') is absent and chip count is 0 after
   init. Secondary: even with attachment fixed, chips
   built before a deferred layout load would have needed
   the post-layout rebuild — loadLayout already rebuilds
   them, and the fix makes that rebuild land in the
   document.
3. **Lean core docs link 404 — REAL BUG, wider than
   reported.** _docs_url built dot-form paths
   (Init.Data.Nat.Div.Basic.html) for ALL declarations.
   Verified live 6 Dec 2026: dot-form URLs 404 for Init
   AND Mathlib modules alike; doc-gen4 serves slash paths
   (Init/Data/Nat/Div/Basic.html#Nat.div_add_mod,
   Init/Prelude.html#Nat.mod_lt,
   Mathlib/Data/Nat/Factors.html#Nat.primeFactorsList_unique
   all serve). lean-lang.org/doc/api/… 404s for these
   paths. So every docs link in v22 was broken; the live
   test clicked the core one. The pinned GitHub source
   links were and are correct.
4. **Guided Path B "6 steps" — NOT A BUG.** Path B is
   designed as Induction concept → Well-Ordering →
   Division Algorithm → Bézout → Euclid's Lemma → FTA
   (6 steps, Step 1 = c-induct), exactly as Gemini's
   verdict describes. No change; the re-test brief should
   expect 6 steps with Step 1 the Induction concept.

### 10.2 Fixes (one consistent refresh path)

- graph_v2.js: `cb.clusterChange()` notification fired at
  the end of every state change that alters drawn counts
  — successful loadLayout(), applyVisibility(),
  setFieldCollapsed(), expandFieldsFor() (when fields
  changed). `clusterSummaryNow()` returns null before the
  first layout exists (no honest drawn count pre-init).
  `ensureClustersEl()` re-attaches the container whenever
  it is disconnected and the stage exists.
- graph_wiring.js: counter derivation extracted to
  `refreshGraphCount()` (falls back to the filter-visible
  count while clusterSummary is null, so the counter is
  never wrong at any instant); `window.onClusterChange`
  refreshes it; applyFilters() ends with the same refresh.
  Net effect: counter + chips + mirror are consistent
  immediately after init with no user interaction, and
  chip/pill toggles + search auto-expand refresh the
  "(Y in collapsed clusters)" text at once (Gemini Cycle
  23 catch (a), folded in).
- build_prototype.py: `_docs_url` emits slash paths for
  both homes (Mathlib/…, Init/…); queue copy states the
  docs site is unpinned and "View in Lean" is the
  version-exact link; detail_v20.js labels the docs link
  "documentation (online)".
- Gemini catch (b): T18b no longer resets `_prev_thm`
  across concept steps — ThmA → concept → ThmB is
  adjacency-checked (tt edge or motivates), AND each
  intervening concept step must be a real prerequisite
  concept of the following theorem (theorem→concept
  edge), unless that theorem step is motivates-marked;
  trailing concept steps fail. All three shipped paths
  pass unchanged ((√2, Pythagoras) is a real tt edge;
  √2→c-div/c-contra, Pythagoras→c-right,
  Well-Ordering→c-induct concept edges all exist).
- Gemini catch (c): R2 bare-8 lookahead tightened
  `(?![.\d])` → `(?!\.\d|\d)` in R2 and R17: sentence-
  final "Theorem 8." is now banned; Dumas "Theorem 8.3"
  and "Theorem 81" still pass; 8.7 stays banned by its
  own pattern. Self-test extended to all five cases.

### 10.3 Guards + break-proofs

- **R27 (new)**: source-shape pins for the refresh
  contract (callback definition, refreshGraphCount,
  pre-init null, isConnected re-attach, exactly 4
  cb.clusterChange() call sites, graph sources embedded
  verbatim) + runs the Node init-order harness
  (cycle22-work/livefix/test_init_order.js), which
  evaluates the shipped graph block verbatim in browser
  eval order against a DOM stub: 32 assertions over
  pre-init counter, post-init counter/chips/mirror,
  callback firing, chip toggle, search auto-expand,
  filter chip counts, pill expand, deferred-layout
  (zero-size stage → ResizeObserver completion), narrow
  layout. Against the pre-fix HTML the harness fails 24
  assertions naming the live defects (counter 0, chips
  absent) while search/filter counter assertions pass —
  exactly the live signature.
- **R22 (extended)**: exact slash-form docs URL asserted
  per formal proof with per-home root check (Mathlib/ vs
  Init/); every mathlib4_docs URL in the page swept
  against the strict slash pattern; dot-form banned
  outright.
- **R2/R17**: tightened pattern + 5-case self-test.
- **T18b**: strengthened as above.
- Break-proofs (cycle22-work/livefix/
  breakproofs_livefix.py; mutations on scratch copies,
  canonical SHAs verified unchanged): harness mutations
  (toggle-refresh, re-attach, readiness, loadLayout
  notification, callback removal) each fail naming the
  defect; R22 catches core + Mathlib dot-form regressions
  naming the FML; R2 bans "Theorem 8."/"Theorem 8.7" and
  passes "Theorem 8.3"/"Theorem 81" controls; T18b: the
  OLD rule passes the Well-Ordering → c-div → Bézout
  bypass (proving Gemini's catch), the new rule fails it,
  plus unbacked concept bridge (c-cont before √2),
  trailing concept, and direct swap all fail naming the
  defect; R27 catches renamed callback + removed call
  site. All controls pass.
- PRE-FLIGHT OK 7/7 vs the Cycle 21 base; all 8 Node
  suites pass (query 28, widgets 23, graph_v2 20,
  Part A query 47, Part A graph 29, polish22 60,
  clusters 74, init-order 32).
- Rebuilt v22: 1,058,385 bytes, SHA-256
  1fe43e937b91c46cad46265328421800a0db3d21393e557044be1af14c62282c
  (was 1,055,660 / c2ba876f…).

### 10.4 Honest limits + re-test owed

- The init-order harness proves DOM-state consistency
  (counter text, chip presence/connection/counts, mirror
  membership, callback firing) in browser eval order. It
  cannot prove pixel rendering, real canvas painting,
  real layout sizes, or canvas pointer hit-testing (the
  mirror pill button exercises the same toggleField path;
  canvas pill hit maths is pure-tested in the cluster
  suite). The parent live re-test remains the rendering
  authority and must check: counter on fresh load (expect
  "Showing 26 of 26 theorems" with no interaction), chips
  below the stage (6 fields) + collapse/expand + counter
  "(9 in collapsed clusters)" for Number theory, search
  auto-expand from a collapsed cluster, Lean core docs
  link landing on Nat.div_add_mod (and one Mathlib docs
  link), cluster-toggle counter refresh with no filter
  interaction, Guided Path B showing 6 steps (Step 1 =
  Induction concept).
- Docs links are unpinned (mathlib4_docs tracks the
  latest toolchain); the pinned GitHub permalinks remain
  the version-exact references and are labelled as such.
- L4 0/26 (MN-BL-11) unchanged; nothing in this fix
  touches evidence claims.

## §8 Honest limits + parent re-test checklist

- The init-order harness proves DOM-state consistency
  (counter text, chip presence/connection/counts, mirror
  membership, callback firing) evaluating the shipped
  graph block verbatim in browser eval order. It cannot
  prove pixel rendering, real canvas painting, real
  layout sizes, or canvas pointer hit-testing (the mirror
  pill button exercises the same toggleField path; canvas
  pill hit maths is pure-tested in the cluster suite).
- Docs links are unpinned (mathlib4_docs tracks the
  latest toolchain); pinned GitHub permalinks are the
  version-exact references and are labelled as such.
- L4 independent re-verification 0/26 (MN-BL-11)
  unchanged; no evidence claims touched.
- Parent live re-test must check: (1) counter on fresh
  load reads "Showing 26 of 26 theorems" with no
  interaction; (2) 6 field-cluster chips visible below
  the stage, collapse/expand works, Number theory
  collapse shows "(9 in collapsed clusters)" immediately;
  (3) search from a collapsed cluster auto-expands it;
  (4) Lean core docs link lands on Nat.div_add_mod and a
  Mathlib docs link lands (e.g. FTA); (5) cluster-toggle
  counter refresh with no filter interaction; (6) Guided
  Path B shows 6 steps, Step 1 = Induction concept.

--- END OF PACK ---

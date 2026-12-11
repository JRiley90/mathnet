# U1 Slim-Pack Addendum (Fix U1-1) + Fix U1-2 verification — 11 Dec 2026

Agent-R fast-fix pass answering Gemini's GO-WITH-FIXES verdict (shared Doc export49 lines 2926-3069). £0. Nothing uploaded or deployed.

## 0. Fast-fix build identity (rebuild was required)

Fix U1-2 verification found two of three items missing in `4581d320…`, so a patch + rebuild was required (Gemini: patch ONLY if missing):

- **U1-2(a) FAILED as shipped:** `tabSwitchMaxMs` measured click + `pumpFrames(2)` — first chunk plus 2 of up to 6 streamed chunk rounds, i.e. a partial-mount proxy, not full mount completion. Patched (harness + R40 spec, §2b/§2d below).
- **U1-2(b) PARTIAL:** mid-stream re-entrancy core held by code inspection (MOUNTING state machine, §2a), but no synchronous interaction flush existed — filter listeners attach only at `finishMount`. Patched (`u1_shell.js` capture-phase flush listeners, §2a) + harness proof `midstream-reentry-flush` + sabotage cases R40-6/R40-7 (§4).
- **U1-2(c) PASSED as shipped, no patch:** ticker Hide leaves the native `<button id="ticker-toggle">` visible with label "Show telemetry" and `aria-expanded="false"` (§2c); harness check `ticker-restore-affordance` added as standing proof.

- New build: `model/generated-prototype-v29a.html`, 1,950,735 bytes, SHA-256 `20cdaa829c0fe5a58173db4a66e67a9ed38b14afc6e50f18114eb5982e5bc538`, marker `v29a-0d7dc05b031f` (footer Build token matches meta; R12 asserts equality).
- Rebuild x2 cmp-identical: two stage builds produced byte-identical `.tmp` output (cmp clean) before promotion.
- Byte delta vs v28 (1,938,444B): +12,291B (ceiling +15,000B; headroom 2,709B). Fast-fix delta vs `4581d320…` (1,949,857B): +878B (flush listeners + comments in `u1_shell.js`; harness/guard changes ship no bytes).
- Critical-path: 1534168B (<= 2,150,000B, R40 two methods agree). Model SHA `867f91a8…` unchanged; chain 534; layout hard=0; counters 42 · 5.0/6 · 76/100 derived.
- Q2 records (Gemini rulings adopted): 120ms `tabSwitchMaxMs` hard spec KEPT (no ratchet); ship on §6 quiet-window + A/B evidence; local quiet-authority PRE-FLIGHT on the shipped build remains a hard blocking precondition before U2 ships (pack §10 + GOAL.md). Q3 U2 video contract = Option A (`data-videos: []` until hosting authorised + `jake_approved===true` + verbatim transcripts located; V5/V1/V2 included when eligible) — recorded in pack §10 + GOAL.md U2 prep notes.
- RSI-42 adoption (08:57 loop): mid-run saturation watchdog (`cycle24-work/check_midrun_saturation.py`, self-test 9/9) adopted into the PRE-FLIGHT runner path — `run_all_checks.py` samples loadavg1 every 15s per step; load1 > 3x cores sustained >= 180s kills the step and records DISPOSED (exit 3), never a verdict (§2e diff; gate lines §4). Freshness-gate wording patch verified (self-test 6/6).

## 1. Changed-file SHA-256 table (pre v28 -> post v29a) + upload manifest

Pre = pre-U1 backups (`cycle24-work/revamp-prep/u1-backup/`, the shipped v28 tree); post = current disk (fast-fix build). SHA-256 of file bytes.

| File | Pre (v28) SHA-256 | Post (v29a) SHA-256 |
|---|---|---|
| `model/build_prototype.py` | `889a7435a184cbd704ffa381c3c837d564abda2e29c81f00b6c9a3d435d1029e` | `be0ef5feaf45b7be8fbbce9847ee59da8a05e86bbefee24f0d7ac6cf709a6916` |
| `model/test_prototype.py` | `9036b471f036c680a72e780be55bfebaf4c2139592fa092628222d8ae069f837` | `545e0d0878365b8a202c4a678c18844ba9ffe0d0187f55a6ec129ca00f054167` |
| `model/test_load_time.js` | `8e356bd47355ffca83e582780d51bdd05b72acc1b532daf5ee5646c73c981ca1` | `114dee239717b1851dd99d8ac0b80916d079a8cc4a11b4ef01cd6d3e8f3c7ea4` |
| `model/cycle20.css` | `4292feaeac3e6a9d00c9b0b542800379094e5a8fc2cbdb2712cdf810e36fbaaf` | `a74adb5ccb7212746c144ea34107dc5f955226314d3bb012e963afa37bec288e` |
| `model/boot_v28.js` | `ada5e0250c1a39f4ff19f613b57914b3dcd916e53546786d3ffcbe738121babd` | `afcbfbb63fd5f88998196324521527e78165d475adeff31482420759ab9e40c0` |
| `model/graph_v2.js` | `1bf526c06b2a4b32e8792687b25d90f6ab75531d4d105adf7eefa03d7e8cabab` | `9fab55648062e297d0804245ea9a36dc94ef7209dff0df93448b56a37cf8da49` |
| `model/graph_wiring.js` | `2e33e03d16af8f90dfccaeb55f42a54b72b73001833044b4634b36bfc15cac49` | `2e33e03d16af8f90dfccaeb55f42a54b72b73001833044b4634b36bfc15cac49` |
| `model/detail_v20.js` | `3a07cf9633a5fd5ca54153c9b8ba9c2c0071950aa5aa2774eac35d696d5fa2ec` | `3a07cf9633a5fd5ca54153c9b8ba9c2c0071950aa5aa2774eac35d696d5fa2ec` |
| `model/prefs_v28.js` | `e2d6c1fe2b62efc89fbf061f7ce0513eb66e308a598eca2f6a0055aea3e51e6f` | `9a560880c83e32b47c6f5d6a1db874e8892715d4156bda0643b2e4fbeb8587f6` |
| `model/query_engine.js` | `007892a67f9198d3a8b14570a0345b439dcdec90daa9e5d16a47847df15ed98f` | `22a404921dc21d71f223cb3fd560a2a2380c87e1b33fb70090dcce7230a99437` |
| `model/query_ui.js` | `ae317516632a9a55968fe4fcc8c9d1c6d7c68e9a219e4a53a66b7fd4f052f9d7` | `ae317516632a9a55968fe4fcc8c9d1c6d7c68e9a219e4a53a66b7fd4f052f9d7` |
| `model/widgets.js` | `7bb5e7c2dd1c8ae5a32f1821ccd545c716464e6366e8db4f7a50c318157e8229` | `7bb5e7c2dd1c8ae5a32f1821ccd545c716464e6366e8db4f7a50c318157e8229` |
| `run_all_checks.py` | `5683ddddc44a2724c7e91815b0b9aea09d2ebed5fb73d44bd7c2502101f67309` | `a5646d4f50ef5c2d99dc908b6d77cac4f66c24d984d358ee479c1d76f8d0312a` |
| `cycle24-work/stage_theme.py` | `af53b952b0331e4b49303d3f11c65720ddb9728fdd76d3b701e48731d7f93b8e` | `08ffad9cb019e92956962039a352fbee57a20ad6e62257872b3e9487fd6ee16e` |
| `model/u1_shell.js` | `(new in U1)` | `a659c356c6750b03acdc8836eddc95757b7390c4dd8a54641de066fe573c711f` |
| `model/generated-prototype-v29a.html` | `d49aae16d79801ea96d0260f79e089dca5103ab39098443315fbddc5abb070b3` | `20cdaa829c0fe5a58173db4a66e67a9ed38b14afc6e50f18114eb5982e5bc538` |

Unchanged by U1 (backup == current, verified): `model/graph_wiring.js`, `model/detail_v20.js`, `model/query_ui.js`, `model/widgets.js`. Fast-fix-only changes (post-`4581d320…`): `model/u1_shell.js` (flush listeners), `model/test_load_time.js` (timing split + mid-stream/ticker checks), `model/test_prototype.py` (R40 spec keys), `run_all_checks.py` (RSI-42 watchdog), `cycle24-work/breakproofs/break_r40.py` (R40-6/R40-7).

Exact upload manifest (`cycle24-work/revamp-prep/u1-push-manifest.json`, 114 paths):

```
lean-test/Test.lean
lean-test/cycle24-inc3-direct-lean.txt
lean-test/cycle24-inc3-pipeline.txt
lean-test/cycle24-inc4-direct-lean.txt
lean-test/leantest/.github/workflows/lean_action_ci.yml
lean-test/leantest/.gitignore
lean-test/leantest/Leantest.lean
lean-test/leantest/Leantest/Basic.lean
lean-test/leantest/Leantest/VerifyClassics.lean
lean-test/leantest/Main.lean
lean-test/leantest/README.md
lean-test/leantest/lake-manifest.json
lean-test/leantest/lakefile.toml
lean-test/leantest/lean-toolchain
lean-test/runs/latest.json
lean-test/runs/run-20261205T201335Z.json
lean-test/runs/run-20261205T201400Z.json
lean-test/runs/run-20261205T203859150888Z.json
lean-test/runs/run-20261205T203931772472Z.json
lean-test/runs/run-20261205T211547917617Z.json
lean-test/runs/run-20261205T211733519042Z.json
lean-test/runs/run-20261205T214255968114Z.json
lean-test/runs/run-20261205T214310747845Z.json
lean-test/runs/run-20261205T214313514720Z.json
lean-test/runs/run-20261205T214339435267Z.json
lean-test/runs/run-20261205T214403561977Z.json
lean-test/runs/run-20261205T222849382221Z.json
lean-test/runs/run-20261205T223032160841Z.json
lean-test/runs/run-20261205T223445228269Z.json
lean-test/runs/run-20261205T233640059712Z.json
lean-test/runs/run-20261206T003638496123Z.json
lean-test/runs/run-20261206T010428165672Z.json
lean-test/runs/run-20261206T013649514264Z.json
lean-test/runs/run-20261206T021246938187Z.json
lean-test/runs/run-20261206T033733310315Z.json
lean-test/runs/run-20261206T134208480376Z.json
lean-test/runs/run-20261206T165059156430Z.json
lean-test/runs/run-20261206T192103696706Z.json
lean-test/runs/run-20261206T200203712818Z.json
lean-test/runs/run-20261206T200617200749Z.json
lean-test/runs/run-20261206T222542484242Z.json
lean-test/runs/run-20261206T222751128831Z.json
lean-test/runs/run-20261207T211945549205Z.json
lean-test/runs/run-20261208T031154778856Z.json
lean-test/runs/run-20261208T120426692481Z.json
lean-test/test_verify_pipeline.py
lean-test/verify_pipeline.py
model/README.md
model/ai-breakthroughs.json
model/assets/banzai-cutout.b64.txt
model/attestations/ATT-EXAMPLE.json
model/attestations/README.md
model/boot_v28.js
model/build_prototype.py
model/chain-anchor.json
model/check_anchor_history.py
model/check_committed_html.py
model/comp-checks-run.json
model/cycle20.css
model/detail_v20.js
model/evidence_layers.py
model/generated-prototype-v10.html
model/generated-prototype-v11.html
model/generated-prototype-v12.html
model/generated-prototype-v13.html
model/generated-prototype-v14.html
model/generated-prototype-v15.html
model/generated-prototype-v16.html
model/generated-prototype-v17.html
model/generated-prototype-v18.html
model/generated-prototype-v19.html
model/generated-prototype-v20.html
model/generated-prototype-v21.html
model/generated-prototype-v22.html
model/generated-prototype-v23.html
model/generated-prototype-v24.html
model/generated-prototype-v25.html
model/generated-prototype-v26.html
model/generated-prototype-v27.html
model/generated-prototype-v28.html
model/generated-prototype-v29a.html
model/generated-prototype-v5.html
model/generated-prototype-v6.html
model/generated-prototype-v7.html
model/generated-prototype-v8.html
model/generated-prototype-v9.html
model/graph_layout.py
model/graph_v2.js
model/graph_wiring.js
model/layout-cache.json
model/learn_guide.py
model/level4-copy.json
model/mathnet-model-v1.json
model/narrow_layout.py
model/prefs_v28.js
model/query_engine.js
model/query_model.py
model/query_ui.js
model/rain_glyphs.py
model/regenerate_chain.py
model/research-lab-lean/grokking_geometry_proofs.REPAIRED.lean
model/research-lab-lean/grokking_geometry_proofs.lean
model/research-lab-lean/mathlib_suite_329_330.lean
model/research-lab-lean/theorem331_proofs.lean
model/research-preprints.json
model/run_comp_checks.py
model/target-queue.json
model/test_load_time.js
model/test_model.py
model/test_prototype.py
model/u1_shell.js
model/widgets.js
run_all_checks.py
scripts/independent_verify.sh
```

## 2. Focused diffs / source excerpts

### 2a. Progressive chunked mountView + island loader + fail-loud banner (Q8c) — `model/u1_shell.js` (new in U1)

Fail-loud per-view banner + 2nd-visit persistence (`MOUNTED[name]="failed"` persists; revisit returns false and the banner stays; healthy views unaffected):

```js
  box.className = "mount-fail";
  box.setAttribute("role", "alert");
  var msg = document.createElement("p");
  msg.textContent = "This section could not load (" +
    (err && err.message ? err.message : String(err)) +
    "). The rest of MATHNET is unaffected — the evidence " +
    "records themselves are unchanged. Please reload; if " +
    "it persists, the fault is in this build, not your device.";
  box.appendChild(msg);
  var reloadBtn = document.createElement("button");
  reloadBtn.type = "button";
  reloadBtn.className = "btn";
  reloadBtn.textContent = "Reload";
  reloadBtn.addEventListener("click", function () {
    window.location.reload();
  });
  var homeBtn = document.createElement("button");
  homeBtn.type = "button";
  homeBtn.className = "btn";
  homeBtn.textContent = "Return to Universe";
  homeBtn.addEventListener("click", function () {
    showView("universe");
  });
  var resetBtn = document.createElement("button");
  resetBtn.type = "button";
  resetBtn.className = "btn";
  resetBtn.textContent = "Reset local preferences";
  resetBtn.addEventListener("click", function () {
    try {
      if (window.MathnetPrefs && MathnetPrefs.reset)
        MathnetPrefs.reset();
    } catch (e) { /* reload still helps */ }
    window.location.reload();
  });
  box.appendChild(reloadBtn);
  box.appendChild(homeBtn);
  box.appendChild(resetBtn);
  sec.appendChild(box);
}

function wireView(name, sec) {
  if (name === "lab") {
```

Progressive chunked mounting, completion, synchronous completion (anchor routing + interaction flush), and the fast-fix flush listeners (Fix U1-2b):

```js
  learn: /(?=<section[^>]*id="learn-part)/
};
var MOUNTING = {};

function finishMount(name, sec) {
  try {
    var st0 = MOUNTING[name];
    if (st0 && st0.flush) {
      sec.removeEventListener("change", st0.flush, true);
      sec.removeEventListener("input", st0.flush, true);
      sec.removeEventListener("click", st0.flush, true);
    }
    wireView(name, sec);
    var exp = MOUNT_EXPECT[name];
    if (exp) {
      var found = sec.querySelectorAll(exp.sel).length;
      if (found !== exp.count)
        throw new Error(name + " mounted " + found +
          " elements matching " + exp.sel +
          ", expected " + exp.count);
    }
    MOUNTED[name] = "ok";
    delete MOUNTING[name];
    return true;
  } catch (e) {
    delete MOUNTING[name];
    mountFail(name, e);
    return false;
  }
}

function appendChunkHtml(sec, html) {
  if (!html) return;
  var tmp = document.createElement("div");
  tmp.innerHTML = html;
  while (tmp.firstChild) sec.appendChild(tmp.firstChild);
}

function mountNextChunk(name) {
  var st = MOUNTING[name];
  if (!st) return;
  var end = Math.min(st.idx + st.size, st.parts.length);
  var html = "";
  for (var i = st.idx; i < end; i++) html += st.parts[i];
  st.idx = end;
  appendChunkHtml(st.sec, html);
  if (st.idx >= st.parts.length) finishMount(name, st.sec);
  else requestAnimationFrame(function () {
    mountNextChunk(name);
  });
}

function completeMount(name) {
  var st = MOUNTING[name];
  if (!st) return MOUNTED[name] === "ok";
  var html = "";
  for (var i = st.idx; i < st.parts.length; i++)
    html += st.parts[i];
  st.idx = st.parts.length;
  appendChunkHtml(st.sec, html);
  return finishMount(name, st.sec);
}
window.completeMount = completeMount;

function mountView(name, sync) {
  if (name === "browse") name = "explore";
  if (MOUNTED[name] === "ok") return true;
  if (MOUNTED[name] === "failed") return false;
  if (MOUNTING[name]) return sync ? completeMount(name)
                                  : true;
  var sec = document.getElementById("view-" + name);
  if (!sec) return false;
  try {
    if (name === "explore") {
      renderCards();
      var got = sec.querySelectorAll(".card").length;
      if (got !== MOUNT_EXPECT.explore.count)
        throw new Error("Browse rendered " + got +
          " cards, expected " + MOUNT_EXPECT.explore.count);
      MOUNTED[name] = "ok";
      return true;
    }
    if (ISLAND_FOR[name]) {
      var isl = document.getElementById(ISLAND_FOR[name]);
      if (!isl)
        throw new Error("missing island " + ISLAND_FOR[name]);
      window.__islandParseCount++;
      var payload = JSON.parse(isl.textContent);
      if (typeof payload !== "string")
        throw new Error("island " + ISLAND_FOR[name] +
          " payload is not a string");
      var split = CHUNK_SPLIT[name];
      if (!split || sync) {
        sec.innerHTML = payload;
        return finishMount(name, sec);
      }
      var parts = payload.split(split);
      if (parts.length <= 2) {
        sec.innerHTML = payload;
        return finishMount(name, sec);
      }
      var cards = parts.length - 1;
      var first = Math.min(2, cards);
      var size = Math.max(1, Math.ceil((cards - first) / 6));
      sec.innerHTML = parts[0] +
        parts.slice(1, 1 + first).join("");
      MOUNTING[name] = { sec: sec, parts: parts,
                         idx: 1 + first, size: size };
      MOUNTED[name] = "mounting";
      /* Mid-stream interaction flush (Fix U1-2b): any
       * filter/search/button interaction inside the view
       * before streaming finishes completes the mount
       * synchronously, so no control ever operates on a
       * half-mounted card list. Capture phase: the flush
       * (and finishMount wiring) runs before the target
       * handlers; finishMount removes these listeners. */
      var flush = function () { completeMount(name); };
      MOUNTING[name].flush = flush;
      sec.addEventListener("change", flush, true);
      sec.addEventListener("input", flush, true);
      sec.addEventListener("click", flush, true);
      requestAnimationFrame(function () {
        mountNextChunk(name);
      });
      return true;
    }
    MOUNTED[name] = "ok";
    return true;
  } catch (e) {
    mountFail(name, e);
    return false;
  }
}
window.mountView = mountView;

/* Anchor ownership: which lazy view holds an element id,
 * by the id prefixes the generator emits. The router
 * mounts that view before scrolling (zero dead hashes). */
function anchorOwnerView(aid) {
  if (/^lean-RL-/i.test(aid)) return "lab";
  if (/^lab-/i.test(aid)) return "lab";
```

Re-entrancy argument (U1-2b(i)): `mountView` returns early while `MOUNTING[name]` exists (non-sync) or `completeMount`s (sync); `st.idx` only advances in `mountNextChunk`/`completeMount`, so chunks append exactly once; `finishMount` deletes `MOUNTING` and removes the flush listeners before wiring, so a queued rAF after completion no-ops (`if (!st) return`) — no orphan chain, no double-append, `MOUNT_EXPECT` asserted once at completion. Interaction flush (U1-2b(ii)): capture-phase change/input/click listeners on the section call `completeMount(name)` synchronously before target handlers run; `finishMount` then wires the real filter listeners and runs `labFilter()` on the full list. Browse/Explore is synchronous (`renderCards`), never streamed. Harness proof: `midstream-reentry-flush` (§3) + sabotage R40-6/R40-7 (§4).

### 2b. Harness timing hook + island-mount sweep — `model/test_load_time.js`

Fix U1-2a timing split (first-chunk vs full-mount) + mid-stream proof, verbatim from the shipped harness:

```js
@@ -762,26 +820,131 @@
     badChips.map(b => b.getAttribute("data-goto")).join(","));
 
   /* ---- Phase B: controls respond ---- */
-  // Tabs (timed).
-  let tabSwitchMaxMs = 0;
-  const tabs = doc.querySelectorAll(".tab");
-  let tabsOk = tabs.length >= 6, tabDetail = `tabs=${tabs.length}`;
-  for (const tab of tabs) {
-    const view = tab.getAttribute("data-view");
+  // Tabs (timed, Fix U1-2a): first-chunk time is the
+  // synchronous click dispatch (first chunk painted);
+  // full-mount time pumps frames until the streamed
+  // mount completes (all chunks + wiring + MOUNT_EXPECT
+  // count assert). tabSwitchMaxMs keeps the 120ms hard
+  // spec on the first-chunk boundary; the full mount is
+  // asserted separately (<=350ms, R40) — never hidden
+  // past the timer.
+  let tabSwitchMaxMs = 0, tabSwitchFullMountMs = 0;
+  let tabsOk = true, tabDetail = "";
+  let fullMountOk = true, fullMountDetail = "";
+  function timeTabSwitch(view, clickFn) {
     const t0 = Date.now();
-    tab.click();
-    page.pumpFrames(2);
-    tabSwitchMaxMs = Math.max(tabSwitchMaxMs, Date.now() - t0);
+    clickFn();
+    const firstMs = Date.now() - t0;
+    let frames = 0;
+    while (frames < 40 &&
+           !(sandbox.MOUNTED && sandbox.MOUNTED[view] === "ok")) {
+      page.pumpFrames(1); frames++;
+    }
+    const fullMs = Date.now() - t0;
+    tabSwitchMaxMs = Math.max(tabSwitchMaxMs, firstMs);
+    tabSwitchFullMountMs = Math.max(tabSwitchFullMountMs, fullMs);
     const viewEl = byId("view-" + view);
-    if (!viewEl || !viewEl.classList.contains("active") ||
+    const exp = sandbox.MOUNT_EXPECT && sandbox.MOUNT_EXPECT[view];
+    const mountedOk = !!(sandbox.MOUNTED &&
+      sandbox.MOUNTED[view] === "ok");
+    const countOk = !exp || (!!viewEl &&
+      viewEl.querySelectorAll(exp.sel).length === exp.count);
+    if (!mountedOk || !countOk) {
+      fullMountOk = false;
+      fullMountDetail = `${view}: mounted=${sandbox.MOUNTED && sandbox.MOUNTED[view]} count=${exp && viewEl ? viewEl.querySelectorAll(exp.sel).length : "n/a"}/${exp ? exp.count : "n/a"} frames=${frames}`;
+    }
+    return viewEl;
+  }
+  const navDests = ["universe", "explore", "learn"];
+  for (const view of navDests) {
+    const tab = doc.querySelector(
+      `.rail-nav .nav-btn[data-view="${view}"]`);
+    const viewEl = timeTabSwitch(view, () => { if (tab) tab.click(); });
+    if (!tab || !viewEl || !viewEl.classList.contains("active") ||
         tab.getAttribute("aria-selected") !== "true") {
-      tabsOk = false; tabDetail = `tab ${view} did not activate its view`; break;
+      tabsOk = false; tabDetail = `nav ${view} did not activate its view`; break;
+    }
+  }
+  // Mid-stream re-entrancy + interaction flush (Fix
+  // U1-2b): Lab streams over ~6 frames. Switch away and
+  // back mid-stream, then fire a filter change before
+  // streaming finishes — the mount must complete
+  // synchronously (no double-append, no orphan rAF, no
+  // false MOUNT_EXPECT failure, filter applied to the
+  // full list).
+  if (tabsOk) {
+    const moreBtn0 = byId("more-btn");
+    if (moreBtn0) moreBtn0.click();
+    const labItem0 = doc.querySelector(
+      '#more-popover .more-item[data-view="lab"]');
+    if (labItem0) labItem0.click();
+    page.pumpFrames(1);
+    const midState = sandbox.MOUNTED && sandbox.MOUNTED.lab;
+    const midCards = doc.querySelectorAll(".lab-card").length;
+    const uniTab0 = doc.querySelector(
+      '.rail-nav .nav-btn[data-view="universe"]');
+    if (uniTab0) uniTab0.click();
+    page.pumpFrames(1);
+    if (moreBtn0) moreBtn0.click();
+    if (labItem0) labItem0.click();
+    page.pumpFrames(1);
+    const labPart0 = byId("lab-filter-part");
+    let flushOk = false, flushDetail = "";
+    if (labPart0) {
+      labPart0.value = "2";
+      page.fire(labPart0, "change");
+      // No frames pumped: flush must be synchronous.
+      const cardsNow = doc.querySelectorAll(".lab-card");
+      const want2 = cardsNow.filter(
+        c => c.getAttribute("data-part") === "2").length;
+      const vis2 = cardsNow.filter(
+        c => !c.classList.contains("hidden")).length;
+      flushOk = sandbox.MOUNTED.lab === "ok" &&
+        cardsNow.length === 39 && vis2 === want2 &&
+        text(byId("lab-count")).startsWith(`Showing ${want2} of `);
+      flushDetail = `mid=${midState}/${midCards} mounted=${sandbox.MOUNTED.lab} cards=${cardsNow.length} vis=${vis2} want=${want2}`;
+      labPart0.value = "all";
+      page.fire(labPart0, "change");
+      page.pumpFrames(3);
+      const cardsAfter = doc.querySelectorAll(".lab-card").length;
+      flushOk = flushOk && cardsAfter === 39 &&
+        sandbox.MOUNTED.lab === "ok" &&
+        page.pageerrors.length === 0;
+      flushDetail += ` after=${cardsAfter} errors=${page.pageerrors.length}`;
+    }
+    check("midstream-reentry-flush",
+      midState === "mounting" && midCards > 0 && midCards < 39 &&
+      flushOk, flushDetail);
+  }
+  const moreDests = ["journey", "lean", "lab", "ai", "contribute"];
+  if (tabsOk) {
+    for (const view of moreDests) {
+      const moreBtn = byId("more-btn");
+      if (moreBtn) moreBtn.click();
+      const item = doc.querySelector(
+        `#more-popover .more-item[data-view="${view}"]`);
+      const viewEl = timeTabSwitch(view, () => { if (item) item.click(); });
+      if (!item || !viewEl || !viewEl.classList.contains("active") ||
+          byId("more-btn").getAttribute("aria-selected") !== "true") {
+        tabsOk = false; tabDetail = `more ${view} did not activate its view`; break;
+      }
     }
   }
   perf.tabSwitchMaxMs = tabSwitchMaxMs;
+  perf.tabSwitchFirstChunkMs = tabSwitchMaxMs;
+  perf.tabSwitchFullMountMs = tabSwitchFullMountMs;
+  check("tab-full-mount", fullMountOk, fullMountDetail);
+  sampleLoad();
   check("tabs-switch", tabsOk, tabDetail);
-  const universeTab = doc.querySelector('.tab[data-view="universe"]');
-  const exploreTab = doc.querySelector('.tab[data-view="explore"]');
+  check("every-destination-2taps",
+    tabsOk && page.pageerrors.length === 0 &&
+    doc.querySelectorAll(".lab-card").length === 39 &&
+    doc.querySelectorAll(".ai-card").length >= 1 &&
+    doc.querySelectorAll(".guided-path").length === 3 &&
+    doc.querySelectorAll(".contrib-card").length === 4,
+    `lab=${doc.querySelectorAll(".lab-card").length} ai=${doc.querySelectorAll(".ai-card").length} paths=${doc.querySelectorAll(".guided-path").length} contrib=${doc.querySelectorAll(".contrib-card").length} errors=${page.pageerrors.slice(0, 2).join(" | ")}`);
+  const universeTab = doc.querySelector('.rail-nav .nav-btn[data-view="universe"]');
+  const exploreTab = doc.querySelector('.rail-nav .nav-btn[data-view="explore"]');
   if (universeTab) universeTab.click();
   page.pumpFrames(5);
 
@@ -1592,16 +1770,174 @@
       `errors=${pgU.pageerrors.slice(0, 2).join(" | ")} universeActive=${vU && vU.classList.contains("active")}`);
   }
 
+  // U1 hash-route specifics: map focuses the stage, ask
+  // focuses the Ask input, realm pre-filters Browse, an
+  // unknown proof shows the friendly notice.
+  {
+    const pgM = loadPage(new Map(), "#view=map");
+    await new Promise(r => setImmediate(r));
+    check("hash-route-map",
+      pgM.pageerrors.length === 0 &&
+      pgM.doc.getElementById("view-universe").classList.contains("active") &&
+      pgM.doc.activeElement === pgM.doc.getElementById("graph-stage"),
+      `errors=${pgM.pageerrors.slice(0, 2).join(" | ")} focus=${pgM.doc.activeElement && pgM.doc.activeElement.getAttribute("id")}`);
+    const pgK = loadPage(new Map(), "#view=ask");
+    await new Promise(r => setImmediate(r));
+    check("hash-route-ask",
+      pgK.pageerrors.length === 0 &&
+      pgK.doc.getElementById("view-universe").classList.contains("active") &&
+      pgK.doc.activeElement === pgK.doc.getElementById("ask-input"),
+      `errors=${pgK.pageerrors.slice(0, 2).join(" | ")} focus=${pgK.doc.activeElement && pgK.doc.activeElement.getAttribute("id")}`);
+    const pgR = loadPage(new Map(), "#realm=geometry");
+    await new Promise(r => setImmediate(r));
+    const wantGeom = proofs.filter(p => p.field === "Geometry").length;
+    check("hash-route-realm",
+      pgR.pageerrors.length === 0 &&
+      pgR.doc.getElementById("search-field").value === "Geometry" &&
+      pgR.doc.querySelectorAll("#cards .card").length === wantGeom,
+      `field=${pgR.doc.getElementById("search-field").value} cards=${pgR.doc.querySelectorAll("#cards .card").length} want=${wantGeom}`);
+    const pgN = loadPage(new Map(), "#proof=no-such-record");
+    await new Promise(r => setImmediate(r));
+    const notice = pgN.doc.getElementById("route-notice");
+    check("hash-route-unknown-proof-notice",
+      pgN.pageerrors.length === 0 && !!notice &&
+      notice.hidden === false &&
+      notice.textContent.includes("No proven record matches") &&
+      notice.textContent.includes("Search proofs") &&
+      notice.textContent.includes("Universe Home"),
+      `notice hidden=${notice && notice.hidden} text=${notice && JSON.stringify(notice.textContent.slice(0, 80))}`);
+  }
+
+  // U1 search keys: "/" and Ctrl+K focus the active
+  // view's search; "/" never steals from a typing field.
+  {
+    if (universeTab) universeTab.click();
+    page.pumpFrames(2);
+    page.fire(doc.body, "keydown", { key: "/" });
+    const slashOk = doc.activeElement === byId("graph-search");
+    page.fire(doc.body, "keydown", { key: "k", ctrlKey: true });
+    const ctrlkOk = doc.activeElement === byId("graph-search");
+    const gs = byId("graph-search");
+    if (gs) gs.focus();
+    page.fire(gs, "keydown", { key: "/" });
+    const noSteal = doc.activeElement === gs;
+    if (exploreTab) exploreTab.click();
+    page.pumpFrames(2);
+    page.fire(doc.body, "keydown", { key: "/" });
+    const browseOk = doc.activeElement === byId("search-input");
+    check("search-keys",
+      slashOk && ctrlkOk && noSteal && browseOk &&
+      page.pageerrors.filter(e => !e.includes("injected draw fault")).length === 0,
+      `slash=${slashOk} ctrlk=${ctrlkOk} noSteal=${noSteal} browse=${browseOk} errors=${page.pageerrors.slice(0, 2).join(" | ")}`);
+  }
+
+  // U1 ticker/trust equality + collapse persistence.
+  {
+    const meanD = proofs.reduce((a, p) => a + p.depth, 0) / proofs.length;
+    const meanS = Math.round(proofs.reduce((a, p) => a + p.strength, 0) / proofs.length);
+    const tickText = text(byId("ticker-text"));
+    const stripText = text(byId("trust-strip"));
+    const detailText = text(byId("trust-detail"));
+    check("ticker-equality",
+      tickText.includes(`${EXPECTED} Established`) &&
+      tickText.includes(`Depth ${meanD.toFixed(1)}/6`) &&
+      tickText.includes(`Strength ${meanS}/100`) &&
+      tickText.includes("Last Lean check:") &&
+      stripText.includes(`${EXPECTED} proven`) &&
+      detailText.includes("Last formal verification:") &&
+      detailText.includes(`Mean Strength: ${meanS}/100`),
+      `ticker=${JSON.stringify(tickText.slice(0, 120))}`);
+    const strip = byId("trust-strip"), tDetail = byId("trust-detail");
+    const trustBefore = tDetail ? tDetail.hidden : null;
+    if (strip) strip.click();
+    const trustMid = tDetail ? tDetail.hidden : null;
+    if (strip) strip.click();
+    check("trust-strip-expand",
+      !!tDetail && trustMid !== trustBefore &&
+      tDetail.hidden === trustBefore,
+      `before=${trustBefore} mid=${trustMid} after=${tDetail && tDetail.hidden}`);
+    const tStore = new Map();
+    const pgT1 = loadPage(tStore);
+    await new Promise(r => setImmediate(r));
+    const tog1 = pgT1.doc.getElementById("ticker-toggle");
+    if (tog1) tog1.click();
+    // Null-guarded so a pre-U1 build (no ticker) records the
+    // FAIL and still reaches the PERF emission — the v28
+    // timing baseline needs the same instrument (Q6 parity).
+    const tickEl1 = pgT1.doc.getElementById("ticker-text");
+    const collapsed1 = !!tickEl1 && tickEl1.hidden === true;
+    const pgT2 = loadPage(tStore);
+    await new Promise(r => setImmediate(r));
+    const tickEl2 = pgT2.doc.getElementById("ticker-text");
+    check("ticker-collapse-persists",
+      collapsed1 &&
+      !!tickEl2 && tickEl2.hidden === true &&
+      pgT2.pageerrors.length === 0,
+      `collapsed=${collapsed1} reloadedHidden=${tickEl2 && tickEl2.hidden}`);
+    // Restore affordance (Fix U1-2c): collapsing leaves a
+    // visible keyboard-accessible "Show telemetry" button
+    // (native <button>, aria-expanded=false) that restores
+    // the ticker — never a Reset-Prefs-only path.
+    const tog2 = pgT2.doc.getElementById("ticker-toggle");
+    const restoreLabel = tog2 ? text(tog2) : "";
+    const restoreExpanded = tog2 ?
+      tog2.getAttribute("aria-expanded") : null;
+    if (tog2) tog2.click();
+    const restored = !!tickEl2 && tickEl2.hidden === false &&
+      !!tog2 && text(tog2) === "Hide" &&
+      tog2.getAttribute("aria-expanded") === "true";
+    check("ticker-restore-affordance",
+      !!tog2 && tog2.tagName === "BUTTON" &&
+      restoreLabel === "Show telemetry" &&
+      restoreExpanded === "false" && restored &&
+      pgT2.pageerrors.length === 0,
+      `label=${JSON.stringify(restoreLabel)} expanded=${restoreExpanded} restored=${restored}`);
+  }
+
+  // U1 corrupt island isolation (Q8): a broken Lab
+  // island fails loud inside Lab only; healthy views
+  // keep working and the banner persists on revisit.
+  {
+    const corruptHtml = html.replace(
+      /(<script type="application\/json" id="data-preprints">)[\s\S]*?(<\/script>)/,
+      "$1{broken-json$2");
+    const pgC = loadPage(new Map(), "#view=lab", corruptHtml);
+    await new Promise(r => setImmediate(r));
+    const labSec = pgC.doc.getElementById("view-lab");
+    const failBox = labSec ? labSec.querySelector(".mount-fail") : null;
+    const uniBtn = pgC.doc.querySelector(
+      '.rail-nav .nav-btn[data-view="universe"]');
+    if (uniBtn) uniBtn.click();
+    pgC.pumpFrames(2);
+    const uniOk = pgC.doc.getElementById("view-universe")
+      .classList.contains("active") &&
+      pgC.doc.getElementById("graph-count").textContent
+        .includes(`Showing ${EXPECTED} of ${EXPECTED}`);
+    const moreC = pgC.doc.getElementById("more-btn");
+    if (moreC) moreC.click();
+    const labItem = pgC.doc.querySelector(
+      '#more-popover .more-item[data-view="lab"]');
+    if (labItem) labItem.click();
+    pgC.pumpFrames(2);
+    const stillFail = !!labSec.querySelector(".mount-fail");
+    check("corrupt-island-isolation",
+      !!failBox && failBox.textContent.includes("could not load") &&
+      uniOk && stillFail && pgC.pageerrors.length === 0,
+      `failBox=${!!failBox} uniOk=${uniOk} stillFail=${stillFail} errors=${pgC.pageerrors.slice(0, 2).join(" | ")}`);
+  }
+
   // Boot failure path: a missing required node must surface
   // the visible banner, not a silent dead page.
   const brokenHtml = html.replace('id="cards"', 'id="cards-x"');
   const page3 = loadPage(new Map(), "", brokenHtml);
   await new Promise(r => setImmediate(r));
-  const banner3 = page3.doc.getElementById("boot-banner");
+  const banner3 = page3.doc.getElementById("boot-fail-banner");
   check("boot-failure-banner",
     page3.sandbox.MATHNET_BOOT_OK === false &&
     !!banner3 && banner3.hidden === false &&
     banner3.textContent.includes("step 'data'") &&
+    banner3.textContent.includes("Reload") &&
+    banner3.textContent.includes("Reset local preferences") &&
     page3.pageerrors.length === 0,
     `ok=${page3.sandbox.MATHNET_BOOT_OK} banner=${banner3 ? JSON.stringify(banner3.textContent.slice(0, 90)) : "missing"} errors=${page3.pageerrors.slice(0, 2).join(" | ")}`);
 
```

Island-mount sweep (lazy-zero at boot, mount counts, corrupt-island isolation) excerpts:

```js
@@ -723,6 +771,16 @@
     text(byId("graph-count")) === `Showing ${EXPECTED} of ${EXPECTED} theorems`,
     `graph-count=${JSON.stringify(text(byId("graph-count")))}`);
   const cardsBox = byId("cards");
+  const lazySecs = ["view-journey", "view-learn", "view-lean",
+    "view-lab", "view-ai", "view-contribute"];
+  check("lazy-zero-at-boot",
+    !!cardsBox && cardsBox.children.length === 0 &&
+    lazySecs.every(id => byId(id) && byId(id).children.length === 0) &&
+    sandbox.__islandParseCount === 0,
+    `cards=${cardsBox && cardsBox.children.length} parseCount=${sandbox.__islandParseCount} secs=${lazySecs.map(id => id + ":" + (byId(id) ? byId(id).children.length : "missing")).join(",")}`);
+  const browseBtn0 = doc.querySelector('.rail-nav .nav-btn[data-view="explore"]');
+  if (browseBtn0) browseBtn0.click();
+  page.pumpFrames(2);
   const cards = cardsBox ? cardsBox.querySelectorAll(".card") : [];
   check("explore-cards-rendered", cards.length === EXPECTED,
     `cards=${cards.length} expected ${EXPECTED}`);
@@ -762,26 +820,131 @@
     badChips.map(b => b.getAttribute("data-goto")).join(","));
 
   /* ---- Phase B: controls respond ---- */
-  // Tabs (timed).
-  let tabSwitchMaxMs = 0;
-  const tabs = doc.querySelectorAll(".tab");
-  let tabsOk = tabs.length >= 6, tabDetail = `tabs=${tabs.length}`;
-  for (const tab of tabs) {
-    const view = tab.getAttribute("data-view");
+  // Tabs (timed, Fix U1-2a): first-chunk time is the
+  // synchronous click dispatch (first chunk painted);
+  // full-mount time pumps frames until the streamed
+  // mount completes (all chunks + wiring + MOUNT_EXPECT
+  // count assert). tabSwitchMaxMs keeps the 120ms hard
+  // spec on the first-chunk boundary; the full mount is
+  // asserted separately (<=350ms, R40) — never hidden
+  // past the timer.
+  let tabSwitchMaxMs = 0, tabSwitchFullMountMs = 0;
+  let tabsOk = true, tabDetail = "";
+  let fullMountOk = true, fullMountDetail = "";
+  function timeTabSwitch(view, clickFn) {
     const t0 = Date.now();
-    tab.click();
-    page.pumpFrames(2);
-    tabSwitchMaxMs = Math.max(tabSwitchMaxMs, Date.now() - t0);
+    clickFn();
+    const firstMs = Date.now() - t0;
+    let frames = 0;
+    while (frames < 40 &&
+           !(sandbox.MOUNTED && sandbox.MOUNTED[view] === "ok")) {
+      page.pumpFrames(1); frames++;
+    }
+    const fullMs = Date.now() - t0;
+    tabSwitchMaxMs = Math.max(tabSwitchMaxMs, firstMs);
+    tabSwitchFullMountMs = Math.max(tabSwitchFullMountMs, fullMs);
     const viewEl = byId("view-" + view);
-    if (!viewEl || !viewEl.classList.contains("active") ||
+    const exp = sandbox.MOUNT_EXPECT && sandbox.MOUNT_EXPECT[view];
+    const mountedOk = !!(sandbox.MOUNTED &&
+      sandbox.MOUNTED[view] === "ok");
+    const countOk = !exp || (!!viewEl &&
+      viewEl.querySelectorAll(exp.sel).length === exp.count);
+    if (!mountedOk || !countOk) {
+      fullMountOk = false;
+      fullMountDetail = `${view}: mounted=${sandbox.MOUNTED && sandbox.MOUNTED[view]} count=${exp && viewEl ? viewEl.querySelectorAll(exp.sel).length : "n/a"}/${exp ? exp.count : "n/a"} frames=${frames}`;
+    }
+    return viewEl;
+  }
+  const navDests = ["universe", "explore", "learn"];
+  for (const view of navDests) {
+    const tab = doc.querySelector(
+      `.rail-nav .nav-btn[data-view="${view}"]`);
+    const viewEl = timeTabSwitch(view, () => { if (tab) tab.click(); });
+    if (!tab || !viewEl || !viewEl.classList.contains("active") ||
         tab.getAttribute("aria-selected") !== "true") {
-      tabsOk = false; tabDetail = `tab ${view} did not activate its view`; break;
+      tabsOk = false; tabDetail = `nav ${view} did not activate its view`; break;
+    }
+  }
+  // Mid-stream re-entrancy + interaction flush (Fix
+  // U1-2b): Lab streams over ~6 frames. Switch away and
+  // back mid-stream, then fire a filter change before
+  // streaming finishes — the mount must complete
+  // synchronously (no double-append, no orphan rAF, no
+  // false MOUNT_EXPECT failure, filter applied to the
+  // full list).
+  if (tabsOk) {
+    const moreBtn0 = byId("more-btn");
+    if (moreBtn0) moreBtn0.click();
+    const labItem0 = doc.querySelector(
+      '#more-popover .more-item[data-view="lab"]');
+    if (labItem0) labItem0.click();
+    page.pumpFrames(1);
+    const midState = sandbox.MOUNTED && sandbox.MOUNTED.lab;
+    const midCards = doc.querySelectorAll(".lab-card").length;
+    const uniTab0 = doc.querySelector(
+      '.rail-nav .nav-btn[data-view="universe"]');
+    if (uniTab0) uniTab0.click();
+    page.pumpFrames(1);
+    if (moreBtn0) moreBtn0.click();
+    if (labItem0) labItem0.click();
+    page.pumpFrames(1);
+    const labPart0 = byId("lab-filter-part");
+    let flushOk = false, flushDetail = "";
+    if (labPart0) {
+      labPart0.value = "2";
+      page.fire(labPart0, "change");
+      // No frames pumped: flush must be synchronous.
+      const cardsNow = doc.querySelectorAll(".lab-card");
+      const want2 = cardsNow.filter(
+        c => c.getAttribute("data-part") === "2").length;
+      const vis2 = cardsNow.filter(
+        c => !c.classList.contains("hidden")).length;
+      flushOk = sandbox.MOUNTED.lab === "ok" &&
+        cardsNow.length === 39 && vis2 === want2 &&
+        text(byId("lab-count")).startsWith(`Showing ${want2} of `);
+      flushDetail = `mid=${midState}/${midCards} mounted=${sandbox.MOUNTED.lab} cards=${cardsNow.length} vis=${vis2} want=${want2}`;
+      labPart0.value = "all";
+      page.fire(labPart0, "change");
+      page.pumpFrames(3);
+      const cardsAfter = doc.querySelectorAll(".lab-card").length;
+      flushOk = flushOk && cardsAfter === 39 &&
+        sandbox.MOUNTED.lab === "ok" &&
+        page.pageerrors.length === 0;
+      flushDetail += ` after=${cardsAfter} errors=${page.pageerrors.length}`;
+    }
+    check("midstream-reentry-flush",
+      midState === "mounting" && midCards > 0 && midCards < 39 &&
+      flushOk, flushDetail);
+  }
+  const moreDests = ["journey", "lean", "lab", "ai", "contribute"];
+  if (tabsOk) {
+    for (const view of moreDests) {
+      const moreBtn = byId("more-btn");
+      if (moreBtn) moreBtn.click();
+      const item = doc.querySelector(
+        `#more-popover .more-item[data-view="${view}"]`);
+      const viewEl = timeTabSwitch(view, () => { if (item) item.click(); });
+      if (!item || !viewEl || !viewEl.classList.contains("active") ||
+          byId("more-btn").getAttribute("aria-selected") !== "true") {
+        tabsOk = false; tabDetail = `more ${view} did not activate its view`; break;
+      }
     }
   }
   perf.tabSwitchMaxMs = tabSwitchMaxMs;
+  perf.tabSwitchFirstChunkMs = tabSwitchMaxMs;
+  perf.tabSwitchFullMountMs = tabSwitchFullMountMs;
+  check("tab-full-mount", fullMountOk, fullMountDetail);
+  sampleLoad();
   check("tabs-switch", tabsOk, tabDetail);
-  const universeTab = doc.querySelector('.tab[data-view="universe"]');
-  const exploreTab = doc.querySelector('.tab[data-view="explore"]');
+  check("every-destination-2taps",
+    tabsOk && page.pageerrors.length === 0 &&
+    doc.querySelectorAll(".lab-card").length === 39 &&
+    doc.querySelectorAll(".ai-card").length >= 1 &&
+    doc.querySelectorAll(".guided-path").length === 3 &&
+    doc.querySelectorAll(".contrib-card").length === 4,
+    `lab=${doc.querySelectorAll(".lab-card").length} ai=${doc.querySelectorAll(".ai-card").length} paths=${doc.querySelectorAll(".guided-path").length} contrib=${doc.querySelectorAll(".contrib-card").length} errors=${page.pageerrors.slice(0, 2).join(" | ")}`);
+  const universeTab = doc.querySelector('.rail-nav .nav-btn[data-view="universe"]');
+  const exploreTab = doc.querySelector('.rail-nav .nav-btn[data-view="explore"]');
   if (universeTab) universeTab.click();
   page.pumpFrames(5);
 
@@ -1592,16 +1770,174 @@
       `errors=${pgU.pageerrors.slice(0, 2).join(" | ")} universeActive=${vU && vU.classList.contains("active")}`);
   }
 
+  // U1 hash-route specifics: map focuses the stage, ask
+  // focuses the Ask input, realm pre-filters Browse, an
+  // unknown proof shows the friendly notice.
+  {
+    const pgM = loadPage(new Map(), "#view=map");
+    await new Promise(r => setImmediate(r));
+    check("hash-route-map",
+      pgM.pageerrors.length === 0 &&
+      pgM.doc.getElementById("view-universe").classList.contains("active") &&
+      pgM.doc.activeElement === pgM.doc.getElementById("graph-stage"),
+      `errors=${pgM.pageerrors.slice(0, 2).join(" | ")} focus=${pgM.doc.activeElement && pgM.doc.activeElement.getAttribute("id")}`);
+    const pgK = loadPage(new Map(), "#view=ask");
+    await new Promise(r => setImmediate(r));
+    check("hash-route-ask",
+      pgK.pageerrors.length === 0 &&
+      pgK.doc.getElementById("view-universe").classList.contains("active") &&
+      pgK.doc.activeElement === pgK.doc.getElementById("ask-input"),
+      `errors=${pgK.pageerrors.slice(0, 2).join(" | ")} focus=${pgK.doc.activeElement && pgK.doc.activeElement.getAttribute("id")}`);
+    const pgR = loadPage(new Map(), "#realm=geometry");
+    await new Promise(r => setImmediate(r));
+    const wantGeom = proofs.filter(p => p.field === "Geometry").length;
+    check("hash-route-realm",
+      pgR.pageerrors.length === 0 &&
+      pgR.doc.getElementById("search-field").value === "Geometry" &&
+      pgR.doc.querySelectorAll("#cards .card").length === wantGeom,
+      `field=${pgR.doc.getElementById("search-field").value} cards=${pgR.doc.querySelectorAll("#cards .card").length} want=${wantGeom}`);
+    const pgN = loadPage(new Map(), "#proof=no-such-record");
+    await new Promise(r => setImmediate(r));
+    const notice = pgN.doc.getElementById("route-notice");
+    check("hash-route-unknown-proof-notice",
+      pgN.pageerrors.length === 0 && !!notice &&
+      notice.hidden === false &&
+      notice.textContent.includes("No proven record matches") &&
+      notice.textContent.includes("Search proofs") &&
+      notice.textContent.includes("Universe Home"),
+      `notice hidden=${notice && notice.hidden} text=${notice && JSON.stringify(notice.textContent.slice(0, 80))}`);
+  }
+
+  // U1 search keys: "/" and Ctrl+K focus the active
+  // view's search; "/" never steals from a typing field.
+  {
+    if (universeTab) universeTab.click();
+    page.pumpFrames(2);
+    page.fire(doc.body, "keydown", { key: "/" });
+    const slashOk = doc.activeElement === byId("graph-search");
+    page.fire(doc.body, "keydown", { key: "k", ctrlKey: true });
+    const ctrlkOk = doc.activeElement === byId("graph-search");
+    const gs = byId("graph-search");
+    if (gs) gs.focus();
+    page.fire(gs, "keydown", { key: "/" });
+    const noSteal = doc.activeElement === gs;
+    if (exploreTab) exploreTab.click();
+    page.pumpFrames(2);
+    page.fire(doc.body, "keydown", { key: "/" });
+    const browseOk = doc.activeElement === byId("search-input");
+    check("search-keys",
+      slashOk && ctrlkOk && noSteal && browseOk &&
+      page.pageerrors.filter(e => !e.includes("injected draw fault")).length === 0,
+      `slash=${slashOk} ctrlk=${ctrlkOk} noSteal=${noSteal} browse=${browseOk} errors=${page.pageerrors.slice(0, 2).join(" | ")}`);
+  }
+
+  // U1 ticker/trust equality + collapse persistence.
+  {
+    const meanD = proofs.reduce((a, p) => a + p.depth, 0) / proofs.length;
+    const meanS = Math.round(proofs.reduce((a, p) => a + p.strength, 0) / proofs.length);
+    const tickText = text(byId("ticker-text"));
+    const stripText = text(byId("trust-strip"));
+    const detailText = text(byId("trust-detail"));
+    check("ticker-equality",
+      tickText.includes(`${EXPECTED} Established`) &&
+      tickText.includes(`Depth ${meanD.toFixed(1)}/6`) &&
+      tickText.includes(`Strength ${meanS}/100`) &&
+      tickText.includes("Last Lean check:") &&
+      stripText.includes(`${EXPECTED} proven`) &&
+      detailText.includes("Last formal verification:") &&
+      detailText.includes(`Mean Strength: ${meanS}/100`),
+      `ticker=${JSON.stringify(tickText.slice(0, 120))}`);
+    const strip = byId("trust-strip"), tDetail = byId("trust-detail");
+    const trustBefore = tDetail ? tDetail.hidden : null;
+    if (strip) strip.click();
+    const trustMid = tDetail ? tDetail.hidden : null;
+    if (strip) strip.click();
+    check("trust-strip-expand",
+      !!tDetail && trustMid !== trustBefore &&
+      tDetail.hidden === trustBefore,
+      `before=${trustBefore} mid=${trustMid} after=${tDetail && tDetail.hidden}`);
+    const tStore = new Map();
+    const pgT1 = loadPage(tStore);
+    await new Promise(r => setImmediate(r));
+    const tog1 = pgT1.doc.getElementById("ticker-toggle");
+    if (tog1) tog1.click();
+    // Null-guarded so a pre-U1 build (no ticker) records the
+    // FAIL and still reaches the PERF emission — the v28
+    // timing baseline needs the same instrument (Q6 parity).
+    const tickEl1 = pgT1.doc.getElementById("ticker-text");
+    const collapsed1 = !!tickEl1 && tickEl1.hidden === true;
+    const pgT2 = loadPage(tStore);
+    await new Promise(r => setImmediate(r));
+    const tickEl2 = pgT2.doc.getElementById("ticker-text");
+    check("ticker-collapse-persists",
+      collapsed1 &&
+      !!tickEl2 && tickEl2.hidden === true &&
+      pgT2.pageerrors.length === 0,
+      `collapsed=${collapsed1} reloadedHidden=${tickEl2 && tickEl2.hidden}`);
+    // Restore affordance (Fix U1-2c): collapsing leaves a
+    // visible keyboard-accessible "Show telemetry" button
+    // (native <button>, aria-expanded=false) that restores
+    // the ticker — never a Reset-Prefs-only path.
+    const tog2 = pgT2.doc.getElementById("ticker-toggle");
+    const restoreLabel = tog2 ? text(tog2) : "";
+    const restoreExpanded = tog2 ?
+      tog2.getAttribute("aria-expanded") : null;
+    if (tog2) tog2.click();
+    const restored = !!tickEl2 && tickEl2.hidden === false &&
+      !!tog2 && text(tog2) === "Hide" &&
+      tog2.getAttribute("aria-expanded") === "true";
+    check("ticker-restore-affordance",
+      !!tog2 && tog2.tagName === "BUTTON" &&
+      restoreLabel === "Show telemetry" &&
+      restoreExpanded === "false" && restored &&
+      pgT2.pageerrors.length === 0,
+      `label=${JSON.stringify(restoreLabel)} expanded=${restoreExpanded} restored=${restored}`);
+  }
+
+  // U1 corrupt island isolation (Q8): a broken Lab
+  // island fails loud inside Lab only; healthy views
+  // keep working and the banner persists on revisit.
+  {
+    const corruptHtml = html.replace(
+      /(<script type="application\/json" id="data-preprints">)[\s\S]*?(<\/script>)/,
+      "$1{broken-json$2");
+    const pgC = loadPage(new Map(), "#view=lab", corruptHtml);
+    await new Promise(r => setImmediate(r));
+    const labSec = pgC.doc.getElementById("view-lab");
+    const failBox = labSec ? labSec.querySelector(".mount-fail") : null;
+    const uniBtn = pgC.doc.querySelector(
+      '.rail-nav .nav-btn[data-view="universe"]');
+    if (uniBtn) uniBtn.click();
+    pgC.pumpFrames(2);
+    const uniOk = pgC.doc.getElementById("view-universe")
+      .classList.contains("active") &&
+      pgC.doc.getElementById("graph-count").textContent
+        .includes(`Showing ${EXPECTED} of ${EXPECTED}`);
+    const moreC = pgC.doc.getElementById("more-btn");
+    if (moreC) moreC.click();
+    const labItem = pgC.doc.querySelector(
+      '#more-popover .more-item[data-view="lab"]');
+    if (labItem) labItem.click();
+    pgC.pumpFrames(2);
+    const stillFail = !!labSec.querySelector(".mount-fail");
+    check("corrupt-island-isolation",
+      !!failBox && failBox.textContent.includes("could not load") &&
+      uniOk && stillFail && pgC.pageerrors.length === 0,
+      `failBox=${!!failBox} uniOk=${uniOk} stillFail=${stillFail} errors=${pgC.pageerrors.slice(0, 2).join(" | ")}`);
+  }
+
   // Boot failure path: a missing required node must surface
   // the visible banner, not a silent dead page.
   const brokenHtml = html.replace('id="cards"', 'id="cards-x"');
   const page3 = loadPage(new Map(), "", brokenHtml);
   await new Promise(r => setImmediate(r));
-  const banner3 = page3.doc.getElementById("boot-banner");
+  const banner3 = page3.doc.getElementById("boot-fail-banner");
   check("boot-failure-banner",
     page3.sandbox.MATHNET_BOOT_OK === false &&
     !!banner3 && banner3.hidden === false &&
     banner3.textContent.includes("step 'data'") &&
+    banner3.textContent.includes("Reload") &&
+    banner3.textContent.includes("Reset local preferences") &&
     page3.pageerrors.length === 0,
     `ok=${page3.sandbox.MATHNET_BOOT_OK} banner=${banner3 ? JSON.stringify(banner3.textContent.slice(0, 90)) : "missing"} errors=${page3.pageerrors.slice(0, 2).join(" | ")}`);
 
```

### 2c. Desktop ticker Hide/restore + Q1-Q4/Q9 router/search wiring

Ticker toggle wiring (`model/u1_shell.js`): Hide swaps the button label to "Show telemetry" and `aria-expanded` to "false"; only `#ticker-text` hides — the button itself stays visible and keyboard-focusable (native `<button>`):

```js
    var inPanel = t && t.closest &&
      (t.closest("#more-popover") || t.closest("#more-sheet"));
    if (!inPanel) closeMore();
  });
  var toggle = document.getElementById("ticker-toggle");
  var tickerText = document.getElementById("ticker-text");
  function applyTicker(collapsed) {
    if (tickerText) tickerText.hidden = !!collapsed;
    if (toggle) {
      toggle.setAttribute("aria-expanded",
        collapsed ? "false" : "true");
      toggle.textContent = collapsed ? "Show telemetry" : "Hide";
    }
  }
  if (toggle) {
    var collapsed = false;
    try {
      collapsed = !!(window.MathnetPrefs &&
        MathnetPrefs.get().tickerCollapsed);
    } catch (e) { collapsed = false; }
    applyTicker(collapsed);
    toggle.addEventListener("click", function () {
      collapsed = !collapsed;
      applyTicker(collapsed);
      try {
        if (window.MathnetPrefs)
          MathnetPrefs.set({ tickerCollapsed: collapsed });
      } catch (e) { /* in-memory only */ }
    });
  }
  var strip = document.getElementById("trust-strip");
  var detail = document.getElementById("trust-detail");
  if (strip && detail) {
    strip.addEventListener("click", function () {
      var open = detail.hidden;
      detail.hidden = !open;
      strip.setAttribute("aria-expanded",
        open ? "true" : "false");
    });
  }
})();
```

Search keys (Q3) + More sheet/popover wiring:

```js
  var sel = document.getElementById("search-field");
  if (sel) sel.value = field;
  renderCards();
}

/* Search keys (Q3): "/" and Ctrl/Cmd+K focus the active
 * view's search box; a view with no search box routes to
 * Browse. "/" never steals focus from a typing context. */
function focusSearch() {
  var active = document.querySelector(".view.active");
  if (active && active.id === "view-universe") {
    var g = document.getElementById("graph-search");
    if (g) { g.focus(); return; }
  }
  if (active && active.id === "view-explore") {
    var s0 = document.getElementById("search-input");
    if (s0) { s0.focus(); return; }
  }
  showView("explore");
  var s = document.getElementById("search-input");
  if (s) s.focus();
}

document.addEventListener("keydown", function (ev) {
  var t = ev.target;
  var tag = t && t.tagName ? String(t.tagName).toLowerCase() : "";
  var typing = tag === "input" || tag === "textarea" ||
    tag === "select" || !!(t && t.isContentEditable);
  if ((ev.ctrlKey || ev.metaKey) &&
      (ev.key === "k" || ev.key === "K")) {
    ev.preventDefault();
    focusSearch();
    return;
  }
  if (ev.key === "/" && !typing && !ev.ctrlKey &&
      !ev.metaKey && !ev.altKey) {
    ev.preventDefault();
    focusSearch();
  }
  if (ev.key === "Escape") closeMore();
});

function closeMore() {
  ["more-popover", "more-sheet"].forEach(function (id) {
    var el = document.getElementById(id);
    if (el) el.hidden = true;
  });
  ["more-btn", "more-btn-mobile"].forEach(function (id) {
    var b = document.getElementById(id);
    if (b) b.setAttribute("aria-expanded", "false");
  });
}

function toggleMore(panelId, btnId) {
  var panel = document.getElementById(panelId);
  var btn = document.getElementById(btnId);
  if (!panel) return;
  var willOpen = panel.hidden;
  closeMore();
  panel.hidden = !willOpen;
  if (btn) btn.setAttribute("aria-expanded",
    willOpen ? "true" : "false");
}

```

Router (`showView` replacement + hash parsing incl. `#view=map` wired, `#realm=`, anchor sync-mount) — diff hunks from `model/build_prototype.py`:

```diff
@@ -4370,11 +4368,451 @@
     "\n\n/* ================= CYCLE 23: LEARN WIRING ================= */",
     "C24-BOOT")
 
+# ---- Revamp U1 (v29a): navigation shell, router, lazy
+# islands (Gemini rulings Q1-Q12). One Python telemetry
+# derivation feeds the desktop ticker, the phone trust
+# strip and the footer, so the three surfaces cannot
+# drift (Q11); R12/R19 recompute the equality.
+_ticker_text = (
+    f'<b>{_EST_COUNT}</b> Established · <b>0</b> Conjectures · '
+    f'<b>0</b> Open Problems · Depth <b>{_MEAN_DEPTH:.1f}/6</b> · '
+    f'Strength <b>{_MEAN_STRENGTH}/100</b> · Last Lean check: '
+    f'<b>{_last_vrf_s}</b>')
+_trust_text = (
+    f'<b>{_EST_COUNT}</b> proven · <b>0</b> conjectures · '
+    f'<b>{_MEAN_DEPTH:.1f}/6</b> evidence · Lean checked')
+_trust_detail = (
+    f'<p><b>{_EST_COUNT}</b> Established Proven Results · '
+    f'<b>0</b> Conjectures · <b>0</b> Open Problems</p>'
+    f'<p>Average Evidence Depth: <b>{_MEAN_DEPTH:.1f} of 6 '
+    f'layers</b> · Mean Strength: <b>{_MEAN_STRENGTH}/100</b></p>'
+    f'<p>Last formal verification: <b>{_last_vrf_s}</b></p>'
+    '<p>We do not host conjectures. We do not host open '
+    'problems. We do not host results that are ‘almost proven’ '
+    'or ‘accepted by experts’. Every node here has a complete, '
+    'inspectable evidence trail. Proposed frameworks stay '
+    'proposed until they earn the right to glow.</p>')
+_more_items_desktop = (
+    '<button class="more-item" data-view="journey">Proof Journeys</button>'
+    '<button class="more-item" data-action="ask">Ask MATHNET</button>'
+    '<button class="more-item" data-view="lean">Lean Centre</button>'
+    '<button class="more-item" data-view="lab">Research Lab'
+    '<span class="unref-badge">Unrefereed</span></button>'
+    '<button class="more-item" data-view="ai">AI/SI Breakthroughs</button>'
+    '<button class="more-item" data-view="contribute">Contribute</button>')
+_more_items_phone = (
+    _more_items_desktop +
+    '<button class="more-item" data-action="reset">'
+    'Settings / Reset Prefs</button>')
+_u1_chrome = (
+    '<header class="top">\n'
+    '  <div class="rail"><div class="rail-inner">'
+    '<div class="rail-brand"><span class="banzai-avatar" role="img" '
+    'aria-label="Banzai, the MATHNET mascot"></span><div>'
+    '<h1 class="title">MATHNET</h1>'
+    '<p class="subtitle">The Mathematical Intelligence Network</p>'
+    '</div></div>'
+    '<nav class="rail-nav" aria-label="Main">'
+    '<button class="nav-btn" data-view="universe" aria-selected="true" '
+    'aria-current="page">Universe</button>'
+    '<button class="nav-btn" data-view="explore" aria-selected="false">Browse</button>'
+    '<button class="nav-btn" data-view="learn" aria-selected="false">Learn</button>'
+    '<button class="nav-btn" id="more-btn" aria-haspopup="true" '
+    'aria-expanded="false">More ▾</button>'
+    '</nav>'
+    '<button class="search-pill" id="search-pill">'
+    '<span class="search-pill-label">Search</span> <kbd>/</kbd></button>'
+    '<button class="search-icon-btn" id="search-icon-btn" aria-label="Search">'
+    '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" '
+    'stroke="currentColor" stroke-width="2" aria-hidden="true">'
+    '<circle cx="11" cy="11" r="7"/><line x1="16.5" y1="16.5" x2="21" y2="21"/></svg>'
+    '</button>'
+    '<button class="theme-toggle" id="theme-toggle" '
+    'aria-label="Toggle light/dark theme">Light mode</button>'
+    '</div></div>\n'
+    '  <div class="ticker" id="ticker"><div class="ticker-inner">'
+    f'<span id="ticker-text">{_ticker_text}</span>'
+    '<button class="ticker-toggle" id="ticker-toggle" '
+    'aria-expanded="true">Hide</button>'
+    '</div></div>\n'
+    '</header>\n'
+    '<div class="more-popover" id="more-popover" hidden>'
+    + _more_items_desktop + '</div>\n'
+    '<nav class="bottom-bar" aria-label="Main">'
+    '<button class="nav-btn" data-view="universe" aria-selected="true" '
+    'aria-current="page">Universe</button>'
+    '<button class="nav-btn" data-view="explore" aria-selected="false">Browse</button>'
+    '<button class="nav-btn" data-view="learn" aria-selected="false">Learn</button>'
+    '<button class="nav-btn" id="more-btn-mobile" aria-haspopup="true" '
+    'aria-expanded="false">More</button>'
+    '</nav>\n'
+    '<div class="more-sheet" id="more-sheet" hidden>'
+    + _more_items_phone + '</div>\n')
+_html_before = html
+html = re.sub(r'<header class="top">.*?</nav>',
+              lambda _mm: _u1_chrome, html, count=1, flags=re.S)
+assert html != _html_before and 'class="rail"' in html, \
+    "U1-CHROME: header/nav replacement failed"
+assert 'class="tab"' not in html.split('<div class="wrap">')[0], \
+    "U1-CHROME: legacy tab buttons remain in chrome"
+patch_once(
+    '<section class="view active" id="view-universe" '
+    'aria-label="Mathematical Universe">\n'
+    '    <h2 class="section">Mathematical Universe</h2>',
+    '<section class="view active" id="view-universe" '
+    'aria-label="Mathematical Universe">\n'
+    f'    <p class="tagline">A living map of only what has been '
+    f'proven. {_EST_COUNT} records here are established results '
+    'with traceable proofs. No conjectures. No open problems. '
+    "Nothing dressed up as proved when it isn't.</p>\n"
+    '    <button class="trust-strip" id="trust-strip" '
+    'aria-expanded="false">' + _trust_text + '</button>\n'
+    '    <div class="trust-detail" id="trust-detail" hidden>'
+    + _trust_detail + '</div>\n'
+    '    <h2 class="section">Mathematical Universe</h2>',
+    "U1-TAGLINE-TRUST")
+patch_once(
+    '<div class="wrap">\n<main>\n',
+    '<div class="wrap">\n<main>\n'
+    '  <div class="route-notice" id="route-notice" hidden></div>\n',
+    "U1-ROUTE-NOTICE")
+patch_once(
+    '</footer>',
+    f'    <p class="footer-build">Build: {_BUILD_MARKER}</p>\n'
+    '  </footer>',
+    "U1-FOOTER-BUILD")
+patch_once("← Back to Explore", "← Back to Browse",
+           "U1-BACK-LABEL")
+
+# U1 router: showView mounts lazy views, syncs the new
+# chrome, keeps the RSI-21 rain kicks verbatim.
+_new_show_view = (
+    "var _viewSecs = null, _navBtns = null, _activeSec = null;\n"
+    "function syncNav(name){\n"
+    "  if (!_navBtns) _navBtns = document.querySelectorAll('.nav-btn[data-view]');\n"
+    "  _navBtns.forEach(function(t){\n"
+    "    var on = t.getAttribute('data-view') === name;\n"
+    "    t.setAttribute('aria-selected', on ? 'true' : 'false');\n"
+    "    if (on) t.setAttribute('aria-current','page');\n"
+    "    else t.removeAttribute('aria-current');\n"
+    "  });\n"
+    "  var inMore = ['journey','lean','lab','ai','contribute']"
+    ".indexOf(name) >= 0;\n"
+    "  ['more-btn','more-btn-mobile'].forEach(function(id){\n"
+    "    var b = document.getElementById(id);\n"
+    "    if (b) b.setAttribute('aria-selected', inMore ? 'true' : 'false');\n"
+    "  });\n"
+    "}\n"
+    "function showView(name){\n"
+    "  if (name === 'graph' || name === 'map') name = 'universe';\n"
+    "  if (name === 'browse') name = 'explore';\n"
+    "  if (name === 'ask') name = 'universe';\n"
+    "  if (name !== 'detail') mountView(name);\n"
+    "  if (!_viewSecs){\n"
+    "    _viewSecs = document.querySelectorAll('.view');\n"
+    "    _viewSecs.forEach(function(v){ v.classList.remove('active'); });\n"
+    "  } else if (_activeSec) _activeSec.classList.remove('active');\n"
+    "  var sec = document.getElementById('view-'+name);\n"
+    "  if (sec) sec.classList.add('active');\n"
+    "  _activeSec = sec;\n"
+    "  syncNav(name);\n"
+    "  if (typeof closeMore === 'function') closeMore();\n"
+    "  if (name!==\"detail\") setHash('#view=' + (name === 'explore' ? 'browse' : name));\n"
+    "  if (name === \"universe\" && window.MathnetGraph){\n"
+    "    MathnetGraph.scheduleDraw();\n"
+    "    if (MathnetGraph.kickAtmo) MathnetGraph.kickAtmo();\n"
+    "    requestAnimationFrame(function(){\n"
+    "      if (window.MathnetGraph && MathnetGraph.kickAtmo)\n"
+    "        MathnetGraph.kickAtmo();\n"
+    "    });\n"
+    "  }\n"
+    "  if (name!==\"detail\") { if (backFromDetail) { backFromDetail = false; window.scrollTo({top:detailReturnScroll}); } else { window.scrollTo({top:0}); } }\n"
+    "}\n"
+    "document.querySelectorAll('.nav-btn[data-view]').forEach(function(t){\n"
+    "  t.addEventListener('click',function(){ showView(t.getAttribute('data-view')); });\n"
+    "});\n")
+_html_before = html
+html = re.sub(
+    r"function showView\(name\)\{.*?\n\}\n"
+    r"document\.querySelectorAll\('\.tab'\)\.forEach\(function\(t\)\{\n"
+    r"  t\.addEventListener\('click',function\(\)\{ showView\(t\.getAttribute\('data-view'\)\); \}\);\n"
+    r"\}\);\n",
+    lambda _mm: _new_show_view, html, count=1, flags=re.S)
+assert html != _html_before and "function syncNav" in html, \
+    "U1-SHOWVIEW: replacement failed"
+patch_once(
+    "m = /^#view=(universe|explore|journey|learn|lean|lab|ai|contribute)$/i.exec(h);\n"
+    "  if (m) return {view:m[1].toLowerCase(), proof:null};",
+    "m = /^#view=(universe|explore|browse|map|ask|graph|journey|learn|lean|lab|ai|contribute)$/i.exec(h);\n"
+    "  if (m) return {view:m[1].toLowerCase(), proof:null};\n"
+    "  m = /^#realm=(.+)$/i.exec(h);\n"
+    "  if (m){ var realm = m[1];\n"
+    "    try { realm = decodeURIComponent(realm); } catch (e) {}\n"
+    "    return {view:'explore', proof:null, realm:realm}; }",
+    "U1-PARSEHASH")
+_new_apply_hash = (
+    "function applyHash(){\n"
+    "  var r = parseHash(location.hash);\n"
+    "  if (!r){\n"
+    "    var wantHash = location.hash;\n"
+    "    var aid = wantHash ? wantHash.slice(1) : '';\n"
+    "    var anchorEl = aid? document.getElementById(aid): null;\n"
+    "    if (!anchorEl && aid){\n"
+    "      var ownerView = anchorOwnerView(aid);\n"
+    "      if (ownerView){ mountView(ownerView, true);\n"
+    "        anchorEl = document.getElementById(aid); }\n"
+    "    }\n"
+    "    if (!anchorEl && aid){\n"
+    "      for (var vi = 0; vi < SECONDARY_VIEWS.length && !anchorEl; vi++){\n"
+    "        mountView(SECONDARY_VIEWS[vi], true);\n"
+    "        anchorEl = document.getElementById(aid);\n"
+    "      }\n"
+    "    }\n"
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
+    "  }\n"
+    "  if (r.view === 'detail'){\n"
+    "    var pid = resolveProofRef(r.proofRef, PROOFS);\n"
+    "    if (pid){ hideRouteNotice(); openDetail(pid, 'explore'); return; }\n"
+    "    showRouteNotice('No proven record matches \"' + r.proofRef +\n"
+    "      '\". MATHNET only lists results with traceable proofs, so ' +\n"
+    "      'an empty result is an honest answer — try a search instead.');\n"
+    "    return;\n"
+    "  }\n"
+    "  if (r.view === 'map' || r.view === 'graph'){\n"
+    "    hideRouteNotice(); showView('universe');\n"
+    "    focusGraphStage(); setHash('#view=map'); return;\n"
+    "  }\n"
+    "  if (r.view === 'ask'){\n"
+    "    hideRouteNotice(); showView('universe');\n"
+    "    focusAsk(); setHash('#view=ask'); return;\n"
+    "  }\n"
+    "  if (r.view === 'explore' || r.view === 'browse'){\n"
+    "    hideRouteNotice(); showView('explore');\n"
+    "    if (r.realm !== undefined){ applyRealm(r.realm);\n"
+    "      setHash('#realm=' + encodeURIComponent(r.realm)); }\n"
+    "    return;\n"
+    "  }\n"
+    "  hideRouteNotice();\n"
+    "  showView(r.view);\n"
+    "  if (r.item){\n"
+    "    if (typeof completeMount === 'function') completeMount(r.view);\n"
+    "    var el = document.getElementById(r.item);\n"
+    "    if (el){ el.scrollIntoView(); el.classList.add('flash');\n"
+    "      setTimeout(function(){ el.classList.remove('flash'); }, 1800);\n"
+    "      setHash(r.hash); }\n"
+    "    else {\n"
+    "      showRouteNotice('No record matches \"' + r.item +\n"
+    "        '\" in this section. Try a search instead.', true);\n"
+    "    }\n"
+    "  }\n"
+    "}\n")
+_html_before = html
+html = re.sub(r"function applyHash\(\)\{.*?\n\}\n"
+              r"window\.addEventListener\('hashchange', applyHash\);",
+              lambda _mm: _new_apply_hash +
+              "window.addEventListener('hashchange', applyHash);",
+              html, count=1, flags=re.S)
+assert html != _html_before and "anchorOwnerView(aid)" in html, \
+    "U1-APPLYHASH: replacement failed"
+
+# U1 wiring moves: eval-time wiring for islanded views
+# becomes mounter-scoped functions (Q7). Definitions stay
+# at eval; execution moves to first mount.
+patch_once(
+    "document.querySelectorAll('.term').forEach(function(term){",
+    "function wireTermCopy(root){\n"
+    "(root || document).querySelectorAll('.term').forEach(function(term){",
+    "U1-WIRE-TERM")
+patch_once(
+    "  head.appendChild(btn);\n});\n/* MATHNET deterministic boot",
+    "  head.appendChild(btn);\n});\n}\n/* MATHNET deterministic boot",
+    "U1-WIRE-TERM-CLOSE")
+patch_once(
+    "document.querySelectorAll('[data-copy]').forEach(function(b){",
+    "function wireDataCopy(root){\n"
+    "(root || document).querySelectorAll('[data-copy]').forEach(function(b){",
+    "U1-WIRE-COPY")
+patch_once(
+    "    if (el) copyText(el.textContent, b);\n  });\n});\n</script>",
+    "    if (el) copyText(el.textContent, b);\n  });\n});\n}\n</script>",
+    "U1-WIRE-COPY-CLOSE")
+patch_once(
+    "/* ================= CYCLE 23: LEARN WIRING ================= */\n"
+    "document.querySelectorAll('[data-learn-goto]')",
+    "/* ================= CYCLE 23: LEARN WIRING ================= */\n"
+    "function wireLearn(root){\n"
+    "(root || document).querySelectorAll('[data-learn-goto]')",
+    "U1-WIRE-LEARN")
+patch_once(
+    "document.querySelectorAll('[data-learn-view]')",
+    "(root || document).querySelectorAll('[data-learn-view]')",
+    "U1-WIRE-LEARN-VIEW")
+patch_once(
+    "document.querySelectorAll('.learn-nav a[href^=\"#learn-\"]')",
+    "(root || document).querySelectorAll('.learn-nav a[href^=\"#learn-\"]')",
+    "U1-WIRE-LEARN-NAV")
+patch_once(
+    "  });\n});\n\n/* ================= CYCLE 19 INTEGRATION: LAB FILTERS + COPY ================= */",
+    "  });\n});\n}\n\n/* ================= CYCLE 19 INTEGRATION: LAB FILTERS + COPY ================= */",
+    "U1-WIRE-LEARN-CLOSE")
+patch_once(
+    "  document.querySelectorAll('.lab-card').forEach(function(c){",
+    "  labCards().forEach(function(c){",
+    "U1-LABFILTER-CACHE")
+patch_once(
+    "    document.querySelectorAll('.lab-card').length + ' preprints';",
+    "    labCards().length + ' preprints';",
+    "U1-LABFILTER-COUNT")
+patch_once(
+    "function labFilter(){",
+    "var _labCardsCache = null;\n"
+    "function labCards(){\n"
+    "  if (!_labCardsCache) _labCardsCache = "
+    "Array.prototype.slice.call("
+    "document.querySelectorAll('.lab-card'));\n"
+    "  return _labCardsCache;\n"
+    "}\n"
+    "function labFilter(){",
+    "U1-LABFILTER-DEF")
+patch_once(
+    "  document.querySelectorAll('.guided-path[data-step-count]')",
+    "  (document.getElementById('view-journey') || document)"
+    ".querySelectorAll('.guided-path[data-step-count]')",
+    "U1-STEPPER-SCOPE")
+patch_once(
+    "document.getElementById('lab-filter-part').addEventListener('change', labFilter);\n"
+    "document.getElementById('lab-filter-lean').addEventListener('change', labFilter);\n",
+    "",
+    "U1-LAB-LISTENERS-MOVED")
+patch_once(
+    "document.querySelectorAll('[data-path-goto]').forEach(function(b){b.addEventListener('click',function(){openDetail(b.getAttribute('data-path-goto'),'journey');});});",
+    "function wirePathGoto(root){(root || document).querySelectorAll('[data-path-goto]').forEach(function(b){b.addEventListener('click',function(){openDetail(b.getAttribute('data-path-goto'),'journey');});});}",
+    "U1-WIRE-PATH")
+patch_once(
+    "var levelsBox=document.getElementById('levels');\n"
+    "levelsBox.innerHTML = LEVELS.map(function(L){",
+    "function renderLevels(){\n"
+    "var levelsBox=document.getElementById('levels');\n"
+    "if(!levelsBox) return;\n"
+    "levelsBox.innerHTML = LEVELS.map(function(L){",
+    "U1-WIRE-LEVELS")
+patch_once(
+    "  });\n});\n\n"
+    "/* ================= VIEW SWITCHING ================= */",
+    "  });\n});\n}\n\n"
+    "/* ================= VIEW SWITCHING ================= */",
+    "U1-WIRE-LEVELS-CLOSE")
+patch_once(
+    "document.querySelectorAll('[data-queue-goto]').forEach(function(b){b.addEventListener('click',function(){openDetail(b.getAttribute('data-queue-goto'),'lean');});});",
+    "function wireQueueGoto(root){(root || document).querySelectorAll('[data-queue-goto]').forEach(function(b){b.addEventListener('click',function(){openDetail(b.getAttribute('data-queue-goto'),'lean');});});}",
+    "U1-WIRE-QUEUE")
+
+# U1 islands: extract each secondary view's inner HTML
+# into an inert JSON island; the shipped section stays
+# empty until first mount (boot asserts this).
+def _u1_class_token_count(fragment, token):
+    _n = 0
+    for _cm in re.finditer(r'class="([^"]*)"', fragment):
+        if token in _cm.group(1).split():
+            _n += 1
+    return _n
+
+
+def _u1_extract_section(view_id):
+    _m = re.search(r'<section[^>]*id="%s"[^>]*>' % view_id, html)
+    assert _m, f"U1-ISLAND: section {view_id} not found"
+    _start = _m.end()
+    _depth = 1
+    _pos = _start
+    while _depth > 0:
+        _next_open = html.find("<section", _pos)
+        _next_close = html.find("</section>", _pos)
+        assert _next_close >= 0, \
+            f"U1-ISLAND: unclosed section {view_id}"
+        if 0 <= _next_open < _next_close:
+            _depth += 1
+            _pos = _next_open + len("<section")
+        else:
+            _depth -= 1
+            if _depth == 0:
+                return _m.group(0), html[_start:_next_close], _next_close
+            _pos = _next_close + len("</section>")
+
+
+_u1_views = [
+    ("journey", "view-journey", "data-journey",
+     ".guided-path", "guided-path"),
+    ("learn", "view-learn", "data-learn",
+     '[id^="learn-part"]', None),
+    ("lean", "view-lean", "data-lean", ".term", "term"),
+    ("lab", "view-lab", "data-preprints",
+     ".lab-card", "lab-card"),
+    ("ai", "view-ai", "data-ai", ".ai-card", "ai-card"),
+    ("contribute", "view-contribute", "data-contribute",
+     ".contrib-card", "contrib-card"),
+]
+_u1_expect = {"explore": {"sel": ".card",
+                           "count": len(m["theorems"])}}
+_u1_islands = ""
+for _vname, _vid, _iid, _sel, _tok in _u1_views:
+    _open_tag, _inner, _close_at = _u1_extract_section(_vid)
+    if _tok is not None:
+        _cnt = _u1_class_token_count(_inner, _tok)
+    else:
+        _cnt = len(re.findall(r'id="learn-part\d+"', _inner))
+    assert _cnt > 0, f"U1-ISLAND: {_vname} expect count is 0"
+    _u1_expect[_vname] = {"sel": _sel, "count": _cnt}
+    _payload = json.dumps(_inner, ensure_ascii=False, separators=(",", ":"))
+    _payload = re.sub(r"</script", r"<\\/script", _payload, flags=re.I)
+    _u1_islands += (
+        f'<script type="application/json" id="{_iid}">'
+        f'{_payload}</script>\n')
+    html = (html[:len(html) - len(html)] + html)
+    _m2 = re.search(r'<section[^>]*id="%s"[^>]*>' % _vid, html)
+    html = (html[:_m2.end()] +
+            html[_m2.end() + len(_inner):])
+    assert f'id="{_vid}"' in html
+patch_once(
+    "</main>",
+    _u1_islands + "</main>",
+    "U1-ISLANDS")
+_u1_js = (_HERE / "u1_shell.js").read_text(encoding="utf-8")
+_u1_js = _u1_js.replace(
+    "__MOUNT_EXPECT_JSON__",
+    json.dumps(_u1_expect, ensure_ascii=False, separators=(",", ":")))
+assert "__MOUNT_EXPECT_JSON__" not in _u1_js
+patch_once(
+    "/* MATHNET deterministic boot",
+    _u1_js + "\n/* MATHNET deterministic boot",
+    "U1-SHELL-JS")
+print("U1 MOUNT_EXPECT:", _u1_expect)
+
 open(_HERE / (OUT + ".tmp"), "w").write(html)
 print(f"WROTE {OUT}.tmp ({len(html.encode('utf-8'))} bytes; {len(html)} chars)")
+if os.environ.get("MATHNET_SKIP_SUITE") == "1":
+    # Byte-only rebuild for freshness comparison and
+    # perf A/B attribution: tmp stays on disk, the
+    # committed output is untouched, no suite runs.
+    print("SKIP-SUITE: tmp left for byte comparison")
+    sys.exit(0)
 print("Checks:")
 print("  MN ids present:", sum(1 for t in m['theorems'] if t['id'] in html), f"/ {len(m['theorems'])}")
-print("  theorem->theorem edge present:", '"from": "sqrt2", "to": "pythagoras"' in html)
+print("  theorem->theorem edge present:", '"from":"sqrt2","to":"pythagoras"' in html)
 _banned = {p: len(re.findall(p, html, re.I)) for p in
            (r"\bNQE\b", r"Theorem\s+8\.7\b", r"Jensen\s+stability",
             r"Theorem\s+8(?![.\d])", r"Nonlinear\s+Quantum\s+Extensions",
```

### 2d. Guards R36, R37, R40, R40-IDX — `model/test_prototype.py`

R36 design-token integrity (lines 5501-5577):

```python
    # --- R36: design-token integrity (Revamp U1) ---
    # Strict token inventory (sources + compiled), WCAG
    # contrast v2, Lab quarantine, grid alpha, reduced
    # motion and backdrop-filter rationing. R36 is
    # strictly stronger than the R34 token pins it sits
    # beside (R34 pins values; R36 bans strays outright).
    r36_detail = []
    import subprocess as _sp36
    _root36 = _HERE.parent
    def _fail_lines36(out):
        # RSI-29: embed the sub-tool's discriminating lines,
        # not a 300-char tail. The tail discarded the FAIL
        # pair lines, so distinct mutations recorded
        # identical signatures (R36-4/R36-7).
        lines = [ln.strip() for ln in out.splitlines()
                 if "FAIL" in ln or "unallowlisted" in ln]
        return " | ".join(lines)[:600] if lines \
            else out[-300:]
    for _args36, _label36 in (
            (["--strict"], "token inventory sources"),
            (["--html", str(HTML), "--strict"],
             "token inventory compiled")):
        _r36 = _sp36.run(
            [sys.executable,
             str(_root36 / "cycle24-work" / "token_inventory.py")]
            + _args36, capture_output=True, text=True)
        if _r36.returncode != 0:
            r36_detail.append(
                f"{_label36} failed: "
                + _fail_lines36(_r36.stdout + _r36.stderr))
    _r36c = _sp36.run(
        [sys.executable,
         str(_root36 / "cycle24-work" / "token_contrast_guard.py")],
        capture_output=True, text=True)
    if _r36c.returncode != 0:
        r36_detail.append(
            "token contrast guard failed: "
            + _fail_lines36(_r36c.stdout + _r36c.stderr))
    _lab_rules36 = re.findall(
        r"([^{}]{0,200}\blab-[^{}]{0,200}|\.lab-card[^{}]{0,200})\{([^}]{0,2000})\}",
        html_shipped)
    for _sel36, _body36 in _lab_rules36:
        for _bad36 in ("var(--cyan)", "var(--phosphor)",
                       "var(--glow-cyan)", "var(--line-glow)"):
            if _bad36 in _body36:
                r36_detail.append(
                    f"Lab rule {_sel36.strip()[-50:]!r} uses "
                    f"{_bad36} (quarantine breach)")
    if "border:1px dashed var(--amber-border)" not in html_shipped:
        r36_detail.append("Lab dashed amber border absent")
    if "border-left:3px dashed var(--amber)" not in html_shipped:
        r36_detail.append("Lab dashed amber spine absent")
    for _gm36 in re.finditer(r"--grid-page:rgba\(([^)]+)\)",
                             html_shipped):
        _alpha36 = float(_gm36.group(1).rsplit(",", 1)[-1])
        if _alpha36 > 0.04:
            r36_detail.append(
                f"--grid-page alpha {_alpha36} > 0.04")
    if "prefers-reduced-motion:reduce" not in html_shipped:
        r36_detail.append("reduced-motion guard absent (R36)")
    _bf_allow36 = (".rail", ".ticker", ".bottom-bar",
                   ".more-popover", ".more-sheet", ".modal",
                   "nav.tabs", ".status-bar")
    for _sel36 in re.findall(r"([^{}]{1,200})\{[^}]{0,2000}backdrop-filter",
                             html_shipped):
        if not any(k in _sel36 for k in _bf_allow36):
            r36_detail.append(
                f"backdrop-filter outside rationing allowlist: "
                f"{_sel36.strip()[-60:]!r}")
    check("R36 design-token integrity (Revamp U1)",
          not r36_detail,
          "; ".join(r36_detail[:12]) if r36_detail else
          "strict inventory 0 unallowlisted (sources + "
          "compiled); contrast v2 pass; Lab quarantine "
          "dashed amber, zero cyan/phosphor; grid alpha "
          "<=0.04; backdrop rationed")

```

R37 navigation shell geometry (lines 5578-5723):

```python
    # --- R37: navigation shell geometry (Revamp U1) ---
    r37_detail = []
    _bb37 = re.search(r'<nav class="bottom-bar".*?</nav>',
                      html_shipped, re.S)
    _bb_btns37 = re.findall(
        r'class="nav-btn"[^>]*>([^<]+)</button>',
        _bb37.group(0)) if _bb37 else []
    if _bb_btns37 != ["Universe", "Browse", "Learn", "More"]:
        r37_detail.append(
            f"bottom bar items {_bb_btns37} != "
            "[Universe, Browse, Learn, More]")
    for _frag37, _why37 in (
            (".bottom-bar .nav-btn{flex:1;min-height:48px;"
             "min-width:48px", "bottom targets >=48px"),
            (".search-icon-btn{display:inline-flex",
             "phone search icon shown"),
            (".rail-nav{display:none}", "phone rail nav hidden"),
            (".ticker{display:none}", "phone ticker hidden"),
            ("max-width:96px", "tablet search pill <=96px")):
        if _frag37 not in html_shipped:
            r37_detail.append(f"{_why37} absent ({_frag37!r})")
    # RSI-30/RSI-33: bare fragments (gap:8px x25, clearance
    # x2, icon 48x48 x4, min-height:44px x2) were proxies —
    # unrelated rules could satisfy them while the target
    # rule drifted. Rule-scoped cascade-effective value
    # extraction replaces each one; sabotage R37-5/7/8/9
    # proves each extraction catches its own drift.
    _floors37 = re.findall(
        r"\.trust-strip\{[^}]{0,2000}min-height:(\d+)px",
        html_shipped)
    _floor37 = _floors37[-1] if _floors37 else None
    if _floor37 is None or int(_floor37) < 44:
        r37_detail.append(
            "44px touch floor rule value: "
            f"{_floor37 if _floor37 else 'absent'}")
    _gaps37 = re.findall(
        r"\.bottom-bar\{[^}]{0,2000}?gap:(\d+)px",
        html_shipped)
    _gap37 = _gaps37[-1] if _gaps37 else None
    if _gap37 is None or int(_gap37) < 8:
        r37_detail.append(
            "bottom spacing gap value: "
            f"{_gap37 if _gap37 else 'absent'} "
            "(expected >=8px)")
    _clrs37 = re.findall(
        r"\.wrap\{padding-bottom:calc\((\d+)px \+ "
        r"env\(safe-area-inset-bottom\)\)\}",
        html_shipped)
    _clr37 = _clrs37[-1] if _clrs37 else None
    if _clr37 is None or int(_clr37) != 72:
        r37_detail.append(
            "bottom clearance value: "
            f"{_clr37 if _clr37 else 'absent'} "
            "(expected 72px+safe-area)")
    _icons37 = re.findall(
        r"\.search-icon-btn\{[^}]{0,2000}?width:(\d+)px;"
        r"height:(\d+)px",
        html_shipped)
    _icon37 = _icons37[-1] if _icons37 else None
    if _icon37 != ("48", "48"):
        r37_detail.append(
            "search icon size: "
            f"{(_icon37[0] + 'x' + _icon37[1]) if _icon37 else 'absent'} "
            "(expected 48x48)")
    _rail37 = re.search(r'<nav class="rail-nav".*?</nav>',
                        html_shipped, re.S)
    _rail_labels37 = re.findall(
        r'class="nav-btn"[^>]*>([^<]+)</button>',
        _rail37.group(0)) if _rail37 else []
    if _rail_labels37 != ["Universe", "Browse", "Learn",
                           "More ▾"]:
        r37_detail.append(
            f"rail items {_rail_labels37} != 4-item U1 rail")
    def _rail_width37(labels, viewport):
        # Width model from shipped CSS: tablet band
        # (768-1023px) hides the brand subtitle, tightens
        # nav padding to 8px 6px at .85rem and reduces the
        # search pill to its kbd chip; desktop keeps the
        # full brand block and pill. Char widths are
        # conservative per-band estimates; +10% cross-OS
        # factor (G17b) applies on top.
        if viewport < 1024:
            _char, _pad, _brand, _pill, _toggle = \
                7.0, 14, 146, 52, 92
        else:
            _char, _pad, _brand, _pill, _toggle = \
                7.6, 22, 240, 140, 92
        _w = sum(len(t) * _char + _pad for t in labels)
        _w += 8 * max(0, len(labels) - 1)
        _w += _brand + _pill + _toggle + 32
        return _w * 1.10
    for _vp37 in (768, 901, 960, 1280):
        _inner37 = min(_vp37, 1180) - 40
        if _rail_width37(_rail_labels37, _vp37) > _inner37:
            r37_detail.append(
                f"rail wraps at {_vp37}px (projected "
                f"{_rail_width37(_rail_labels37, _vp37):.0f}px "
                f"> {_inner37}px)")
        _synth37 = _rail_labels37[:3] + ["Full Map"] + \
            _rail_labels37[3:]
        if _rail_width37(_synth37, _vp37) > _inner37:
            r37_detail.append(
                f"synthetic 5-item rail wraps at {_vp37}px "
                f"(projected "
                f"{_rail_width37(_synth37, _vp37):.0f}px > "
                f"{_inner37}px)")
    _rail_h37 = re.search(
        r"\.rail-inner\{[^}]*min-height:(\d+)px",
        html_shipped)
    if not _rail_h37 or int(_rail_h37.group(1)) + 1 > 64:
        r37_detail.append(
            "rail height exceeds 64px guard: "
            f"{_rail_h37.group(1) if _rail_h37 else 'absent'}")
    _sheet37 = re.search(r'id="more-sheet"[^>]*>(.*?)</div>',
                         html_shipped, re.S)
    _sheet_items37 = re.findall(r'class="more-item"',
                                _sheet37.group(1)) \
        if _sheet37 else []
    if len(_sheet_items37) != 7:
        r37_detail.append(
            f"More sheet items {len(_sheet_items37)} != 7")
    if _sheet37 and "unref-badge" not in _sheet37.group(1):
        r37_detail.append("More sheet Lab UNREFEREED badge absent")
    if _sheet37 and "Settings / Reset Prefs" not in \
            _sheet37.group(1):
        r37_detail.append("More sheet Settings item absent")
    _pop37 = re.search(r'id="more-popover"[^>]*>(.*?)</div>',
                       html_shipped, re.S)
    if not _pop37 or len(re.findall(r'class="more-item"',
                                    _pop37.group(1))) != 6:
        r37_detail.append("More popover items != 6")
    for _dest37 in ("journey", "lean", "lab", "ai",
                    "contribute"):
        if f'data-view="{_dest37}"' not in html_shipped:
            r37_detail.append(
                f"More destination {_dest37} unreachable")
    if 'data-action="ask"' not in html_shipped:
        r37_detail.append("More Ask MATHNET action absent")
    check("R37 navigation shell geometry (Revamp U1)",
          not r37_detail,
          "; ".join(r37_detail[:6]) if r37_detail else
          "bottom bar 4x48px + 8px gaps + 72px clearance; "
          "rail single-row incl. synthetic Full Map at "
          "768/901/960/1280 (+10% labels); More sheet 7 / "
          "popover 6; every destination <=2 taps")

```

R40 performance engine structure incl. Fix U1-2a spec keys (lines 5724-5875):

```python
    # --- R40: performance engine structure (Revamp U1) ---
    r40_detail = []
    _islands40 = {}
    for _iid40 in ("data-preprints", "data-ai", "data-learn",
                   "data-lean", "data-journey",
                   "data-contribute"):
        _im40 = re.search(
            r'<script type="application/json" id="' + _iid40
            + r'">(.*?)</script>', html_shipped, re.S)
        if not _im40:
            r40_detail.append(f"island {_iid40} absent")
            continue
        try:
            _pl40 = json.loads(_im40.group(1))
        except ValueError:
            _pl40 = None
        if not isinstance(_pl40, str):
            r40_detail.append(
                f"island {_iid40} payload not a JSON string")
            continue
        _islands40[_iid40] = _im40.group(0)
    for _vid40 in ("view-journey", "view-learn", "view-lean",
                   "view-lab", "view-ai", "view-contribute"):
        _sm40 = re.search(r'<section[^>]*id="' + _vid40
                          + r'"[^>]*>(.*?)</section>',
                          html_shipped, re.S)
        if not _sm40 or _sm40.group(1).strip():
            r40_detail.append(
                f"secondary section {_vid40} not empty "
                "in shipped HTML (eager DOM)")
    _total40 = len(html_shipped.encode("utf-8"))
    _excl40 = sum(len(_islands40[i].encode("utf-8"))
                  for i in ("data-preprints", "data-ai",
                            "data-learn", "data-lean")
                  if i in _islands40)
    _crit40 = _total40 - _excl40
    _excl40b = sum(len(m.group(0).encode("utf-8"))
                   for m in re.finditer(
                       r'<script type="application/json" '
                       r'id="data-(?:preprints|ai|learn|lean)">'
                       r'.*?</script>', html_shipped, re.S))
    if _excl40 != _excl40b:
        r40_detail.append(
            f"critical-path methods disagree: {_excl40} "
            f"vs {_excl40b}")
    if _crit40 > 2150000:
        r40_detail.append(
            f"critical-path {_crit40}B > 2,150,000B")
    if _total40 > 1953444:
        r40_detail.append(
            f"total {_total40}B > U1 ceiling 1,953,444B "
            f"(baseline 1,938,444 + 15,000)")
    if _total40 > 2600000:
        r40_detail.append(
            f"total {_total40}B > hard ceiling 2,600,000B")
    _ids40 = set(re.findall(r'id="([^"]+)"', html))
    for _a40 in sorted(set(re.findall(r'href="#([^"]+)"',
                                      html))):
        if "=" in _a40:
            _k40, _, _it40 = _a40.partition("=")
            if _k40 in ("ai", "lab"):
                if f"{_k40}-{_it40}" not in _ids40:
                    r40_detail.append(
                        f"router link #{_a40} has no target")
            elif _k40 == "view":
                if _it40.lower() not in (
                        "universe", "explore", "browse",
                        "map", "ask", "graph", "journey",
                        "learn", "lean", "lab", "ai",
                        "contribute"):
                    r40_detail.append(
                        f"unknown view route #{_a40}")
            elif _k40 not in ("proof", "realm"):
                r40_detail.append(
                    f"unknown router fragment #{_a40}")
        elif _a40 not in _ids40:
            r40_detail.append(
                f"anchor #{_a40} has no target id "
                "(DOM+islands union)")
    _perf40 = {}
    _index40 = None
    import subprocess as _sp40
    import shutil as _sh40
    _node40 = _sh40.which("node")
    if not _node40:
        r40_detail.append("node not on PATH for R40")
    else:
        _runs40 = []
        for _run40 in range(3):
            _r40 = _sp40.run(
                [_node40, str(_HERE / "test_load_time.js"),
                 str(HTML), str(len(model["theorems"]))],
                capture_output=True, text=True)
            _pm40 = re.search(r"PERF (\{.*\})", _r40.stdout)
            _im40 = re.search(r"INDEXJSON (\{.*\})",
                              _r40.stdout)
            if _im40:
                _index40 = json.loads(_im40.group(1))
            if _r40.returncode != 0 or not _pm40:
                _fails40 = [ln for ln in
                            _r40.stdout.splitlines()
                            if ln.startswith("FAIL")]
                r40_detail.append(
                    f"R40 harness run failed rc="
                    f"{_r40.returncode}: "
                    + ("; ".join(_fails40[:3]) or
                       (_r40.stdout + _r40.stderr)[-300:]))
                break
            _runs40.append(json.loads(_pm40.group(1)))
        if len(_runs40) == 3:
            # RSI-39 LOADMAX: worst in-window load across
            # the 3 median runs (quiet = load1max < cores).
            _lm40 = max((r.get("loadMax1") or 0)
                        for r in _runs40)
            import os as _os40
            print(f"LOADMAX load1max={_lm40:.2f} "
                  f"cores={_os40.cpu_count()} "
                  f"(R40 median-of-3 window)")
            for _k40 in _runs40[0]:
                _vals40 = sorted(r[_k40] for r in _runs40
                                 if isinstance(r.get(_k40),
                                               (int, float)))
                if _vals40:
                    _perf40[_k40] = _vals40[len(_vals40) // 2]
            # Fix U1-2a: tabSwitchMaxMs is the first-chunk
            # boundary (120ms hard spec kept, Q2b); the
            # streamed full mount is asserted separately
            # at <=350ms so chunked mounting can never
            # hide mount cost past the timer (G20b).
            _spec40 = {"parseMs": 350, "evalMs": 600,
                       "firstPaintMs": 1200, "settleMs": 1800,
                       "tabSwitchMaxMs": 120,
                       "tabSwitchFirstChunkMs": 120,
                       "tabSwitchFullMountMs": 350,
                       "detailOpenMaxMs": 350,
                       "searchLatencyMs": 25,
                       "frameAvgMs": 10.0}
            for _k40, _b40 in sorted(_spec40.items()):
                _v40 = _perf40.get(_k40)
                if _v40 is None or _v40 > _b40:
                    r40_detail.append(
                        f"perf median {_k40}={_v40}ms "
                        f"exceeds U1 hard spec {_b40}ms")
    check("R40 performance engine structure (Revamp U1)",
          not r40_detail,
          "; ".join(r40_detail[:6]) if r40_detail else
          f"islands inert + sections empty; total "
          f"{_total40}B <= 1,953,444B; critical-path "
          f"{_crit40}B <= 2,150,000B (two methods agree); "
          f"anchors resolve over DOM+islands; perf medians "
          f"of 3 inside hard spec {_perf40}")

```

R40-IDX boot indexes recomputed (lines 5876-6015):

```python
    # --- R40-IDX: boot indexes recomputed from the model ---
    r40i_detail = []
    if _index40 is None:
        r40i_detail.append("harness emitted no INDEXJSON")
    else:
        _nodes40 = [p["id"] for p in proofs] + \
            [c["id"] for c in concepts]
        _adj_out40 = {n: set() for n in _nodes40}
        _adj_in40 = {n: set() for n in _nodes40}
        for _e40 in edges:
            _f40, _t40 = _e40["from"], _e40["to"]
            if _f40 in _adj_out40 and _t40 in _adj_in40:
                _adj_out40[_f40].add(_t40)
                _adj_in40[_t40].add(_f40)
        _exp_adj_out = {n: sorted(v)
                        for n, v in _adj_out40.items()}
        _exp_adj_in = {n: sorted(v)
                       for n, v in _adj_in40.items()}
        def _cone40(start, adj):
            _dist = {start: 0}
            _queue = [start]
            while _queue:
                _nxt = []
                for _n in _queue:
                    for _m in adj.get(_n, ()):
                        if _m not in _dist:
                            _dist[_m] = _dist[_n] + 1
                            _nxt.append(_m)
                _queue = _nxt
            return sorted(
                ([_k, _v] for _k, _v in _dist.items()
                 if _k != start),
                key=lambda kv: (kv[1], kv[0]))
        _exp_anc = {n: _cone40(n, _exp_adj_out)
                    for n in _nodes40}
        _exp_desc = {n: _cone40(n, _exp_adj_in)
                     for n in _nodes40}
        _thm40 = {p["id"] for p in proofs}
        _depth40 = {}
        def _depth_of40(nid, seen):
            if nid in _depth40:
                return _depth40[nid]
            if nid not in _thm40:
                _depth40[nid] = 0
                return 0
            _pre = [x for x in _exp_adj_out[nid]
                    if x in _thm40 and x not in seen]
            _d = 1 if not _pre else 1 + max(
                _depth_of40(x, seen | {nid}) for x in _pre)
            _depth40[nid] = _d
            return _d
        for _n40 in _nodes40:
            _depth_of40(_n40, set())
        def _era40(when):
            _txt = str(when or "")
            if re.search(r"(\d+)\s*BCE", _txt, re.I):
                return "ancient"
            _cent = re.search(
                r"(\d+)(?:st|nd|rd|th)[\u2013-]"
                r"(\d+)(?:st|nd|rd|th)\s*century\s*CE",
                _txt, re.I)
            _year = None
            if _cent:
                _year = int(_cent.group(1)) * 100
            else:
                _ym = re.search(r"\b(\d{3,4})\b", _txt)
                if _ym:
                    _year = int(_ym.group(1))
                else:
                    _cm = re.search(
                        r"(\d+)(?:st|nd|rd|th)\s*century",
                        _txt, re.I)
                    if _cm:
                        _year = int(_cm.group(1)) * 100
            if _year is None:
                return "unknown"
            if _year <= 500:
                return "ancient"
            if _year <= 1600:
                return "medieval"
            if _year <= 1800:
                return "early-modern"
            if _year <= 1900:
                return "modern"
            return "contemporary"
        _fac40 = {"field": {}, "difficulty": {}, "era": {},
                  "layer": {L: {} for L in
                            ("L1", "L2", "L3", "L4", "L5",
                             "L6")},
                  "gate": {}}
        def _post40(mp, key, pid):
            mp.setdefault(key, []).append(pid)
        _tok40 = {}
        for _p40 in proofs:
            _post40(_fac40["field"], _p40["field"],
                    _p40["id"])
            _post40(_fac40["difficulty"], str(_p40["level"]),
                    _p40["id"])
            _post40(_fac40["era"], _era40(_p40["when"]),
                    _p40["id"])
            _post40(_fac40["gate"], _p40["gate"], _p40["id"])
            for _L40 in ("L1", "L2", "L3", "L4", "L5", "L6"):
                _st40 = ((_p40.get("layers") or {}).get(_L40)
                         or {}).get("status", "absent")
                _post40(_fac40["layer"][_L40], _st40,
                        _p40["id"])
            _text40 = " ".join(
                str(_p40.get(k) or "") for k in
                ("title", "field", "statement", "plain",
                 "technique", "discipline")).lower()
            _text40 = _text40.replace("\u2018", "'").replace(
                "\u2019", "'")
            _text40 = re.sub(r"\s+", " ", _text40).strip()
            _seen40 = set()
            for _t40 in re.split(
                    r"[^a-z0-9\u00e0-\u00ff\u221a]+", _text40):
                if len(_t40) > 1 and _t40 not in _seen40:
                    _seen40.add(_t40)
                    _post40(_tok40, _t40, _p40["id"])
        for _t40 in _tok40:
            _tok40[_t40] = sorted(set(_tok40[_t40]))
        _exp40 = {"adjOut": _exp_adj_out,
                  "adjIn": _exp_adj_in, "anc": _exp_anc,
                  "desc": _exp_desc, "depth": _depth40,
                  "facets": _fac40, "tokenIndex": _tok40,
                  "tokenList": sorted(_tok40)}
        for _k40, _want40 in _exp40.items():
            if _index40.get(_k40) != _want40:
                r40i_detail.append(
                    f"index {_k40} != Python recomputation")
    check("R40-IDX boot indexes recomputed (Revamp U1)",
          not r40i_detail,
          "; ".join(r40i_detail[:6]) if r40i_detail else
          "adjacency/cones/depth/facets/era/tokenIndex "
          "exactly match independent Python recomputation "
          "from the model")

except Exception as exc:  # the suite fails with a named check, never crashes
    import traceback as _tb
    check("suite_error", False,
```

### 2e. RSI-42 mid-run saturation watchdog adoption — `run_all_checks.py`

```diff
@@ -28,6 +28,15 @@
 Prints [PASS] / [FAIL] per step. Exits 0 only if all 7 pass
 ("PRE-FLIGHT OK: all 7 checks passed."); otherwise prints
 "PRE-FLIGHT FAILED (k/7): [failed labels]" and exits 1.
+
+Mid-run saturation watchdog (RSI-42, adopted 11 Dec 2026;
+reference implementation cycle24-work/check_midrun_saturation.py,
+self-test 9/9): a launch-time quiet check proves nothing about
+the window (rerun12 launched at load1 0.82, saturated to 67-78
+mid-suite). While each step runs, loadavg1 is sampled every
+15s; load1 > 3x cores sustained >= 180s means the perf window
+is contaminated by construction — the step is killed and the
+run recorded DISPOSED (exit 3), never a verdict.
 """
 import subprocess
 import sys
@@ -35,6 +44,70 @@
 
 ROOT = Path(__file__).resolve().parent
 
+# RSI-42 mid-run saturation watchdog constants (mirror
+# cycle24-work/check_midrun_saturation.py).
+_WD_SAMPLE_S = 15
+_WD_MULT = 3.0
+_WD_SUSTAIN_S = 180
+
+
+def _run_step_watched(cmd, label):
+    """Run one step under the mid-run saturation watchdog.
+
+    Returns (returncode, output, disposed, max_load1).
+    On sustained saturation the step's process group is
+    killed and disposed=True: the run is contaminated,
+    never a verdict.
+    """
+    import os
+    import signal
+    import tempfile
+    import time
+    cores = os.cpu_count() or 1
+    thresh = _WD_MULT * cores
+    max_load1 = 0.0
+    disposed = False
+    with tempfile.TemporaryFile(mode="w+") as tf:
+        proc = subprocess.Popen(
+            cmd, cwd=str(ROOT), stdout=tf,
+            stderr=subprocess.STDOUT, text=True,
+            start_new_session=True)
+        span_start = None
+        last_sample = 0.0
+        while True:
+            rc = proc.poll()
+            now = time.time()
+            if now - last_sample >= _WD_SAMPLE_S or rc is not None:
+                last_sample = now
+                try:
+                    load1 = os.getloadavg()[0]
+                except OSError:
+                    load1 = 0.0
+                max_load1 = max(max_load1, load1)
+                if load1 > thresh:
+                    if span_start is None:
+                        span_start = now
+                    elif now - span_start >= _WD_SUSTAIN_S:
+                        disposed = True
+                else:
+                    span_start = None
+            if disposed:
+                try:
+                    os.killpg(proc.pid, signal.SIGKILL)
+                except (ProcessLookupError, PermissionError):
+                    pass
+                proc.wait()
+                break
+            if rc is not None:
+                break
+            time.sleep(2)
+        tf.seek(0)
+        out = tf.read()
+    print(f"MIDRUN-WATCHDOG step={label} maxload1={max_load1:.2f} "
+          f"thresh={thresh:.0f} sustain={_WD_SUSTAIN_S}s "
+          f"verdict={'DISPOSED' if disposed else 'clean'}")
+    return proc.returncode, out, disposed, max_load1
+
 
 def _parse_base_args(argv):
     base_model = None
@@ -87,18 +179,36 @@
     ]
     failed = []
     for label, cmd in steps:
-        proc = subprocess.run(cmd, cwd=str(ROOT),
-                              capture_output=True, text=True)
+        # RSI-37/39 LOADSTAMP: execution-time machine load
+        # before each step, so perf verdicts in this log
+        # are attributable (quiet = load1 < cores). The
+        # freshness gate refuses loaded PASSes as perf
+        # authority; stamps make quiet provable.
+        try:
+            import os
+            _la = os.getloadavg()
+            print(f"LOADSTAMP load1={_la[0]:.2f} "
+                  f"cores={os.cpu_count()} step={label}")
+        except OSError:
+            print(f"LOADSTAMP load1=unavailable "
+                  f"step={label}")
+        rc, out, disposed, _maxl = _run_step_watched(cmd, label)
         # Show the suite's own output (its PASS lines / failure detail)
         # so a failure is diagnosable without re-running the suite.
-        if proc.stdout:
-            print(proc.stdout, end="")
-        if proc.stderr:
-            print(proc.stderr, end="", file=sys.stderr)
-        if proc.returncode == 0:
+        if out:
+            print(out, end="")
+        if disposed:
+            print(f"[DISPOSED] {label}: mid-run saturation "
+                  f"(load1 > {_WD_MULT:.0f}x cores sustained "
+                  f">= {_WD_SUSTAIN_S}s) — contaminated window, "
+                  f"never a verdict (RSI-42).")
+            print("PRE-FLIGHT DISPOSED: contaminated mid-run "
+                  "window; rerun in a quiet window.")
+            return 3
+        if rc == 0:
             print(f"[PASS] {label}")
         else:
-            print(f"[FAIL] {label} (exit {proc.returncode})")
+            print(f"[FAIL] {label} (exit {rc})")
             failed.append(label)
     if failed:
         print(f"PRE-FLIGHT FAILED ({len(failed)}/7): {failed}")
```

## 3. Verbatim logs

### 3a. `build-chunk3-20261210.log` (quiet-window authority for `4581d320…`; LOADMAX 2.36 < 4)

```
Back-nav fix (§19.1) confirmed present in template — not re-applied.
  [skip card MN id: already applied]
  [skip detail MN id: already applied]
v6 fixes confirmed in generated output (scroll restoration + evidence wrap).
v7 fix confirmed in generated output (lean code block wrap).
U1 MOUNT_EXPECT: {'explore': {'sel': '.card', 'count': 42}, 'journey': {'sel': '.guided-path', 'count': 3}, 'learn': {'sel': '[id^="learn-part"]', 'count': 3}, 'lean': {'sel': '.term', 'count': 4}, 'lab': {'sel': '.lab-card', 'count': 39}, 'ai': {'sel': '.ai-card', 'count': 14}, 'contribute': {'sel': '.contrib-card', 'count': 4}}
WROTE generated-prototype-v29a.html.tmp (1949857 bytes; 1921106 chars)
Checks:
  MN ids present: 42 / 42
  theorem->theorem edge present: True
  quarantine regex counts (must be 0): {'\\bNQE\\b': 0, 'Theorem\\s+8\\.7\\b': 0, 'Jensen\\s+stability': 0, 'Theorem\\s+8(?![.\\d])': 0, 'Nonlinear\\s+Quantum\\s+Extensions': 0, '\\bThm\\.?\\s*8\\.7\\b': 0}
  back-nav fix present: True
  detailOrigin occurrences: 8
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=generated-prototype-v29a.html.tmp model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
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
PASS R12 hero + Lean Centre + ticker/trust copy derived from the model (counts, evidence depth, last verification, manifesto verbatim, avatar once, VerifyClassics examples, axiom audit, run date) — 42 theorems, 42 formalised, 55 formal proofs
PASS R13 desktop graph geometry (LAYOUT glyph boxes + 2-unit margin, zero curve crossings, >=11px titles at 804px, canvas paint order labels last) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R14 graph + inspector interactivity present (canvas, mirror keyboard list, cones, pin-path, 7 tabs, levels, query box, filters) — 56 fragments + 7 tabs + levels ok
PASS R15 field-filter parity (options derived from the model: set equality, "All areas" first, model == page, both selects agree) — 42 fields, options == model fields ['Number theory', 'Algebra & series', 'Geometry', 'Combinatorics', 'Set theory & logic', 'Analysis']
PASS R16 narrow portrait layout (zero hard geometry violations, >=11px titles at 350px, aspect-fit stage, scroll pass-through) — counts={'a_outside': 0, 'b_overlap': 0, 'c_core': 0, 'd_edge_label': 0, 'e_edge_overlap': 0, 'f_curve_crossings': 0}
PASS R17 Research Lab segregation + honesty (disjoint ids, counts exclude preprints, banner verbatim, per-item chips + statements, quarantine regexes, RL-036 failure stated) — 39 preprints, 6 with Lean bundles, 0 human-refereed
PASS R18 AI/SI Breakthroughs guards (schema, two distinct sources, status enum, sourced numbers, Banzai bubbles verbatim, segregation, no proof language) — 14 breakthroughs, bubbles verbatim, sources linked
PASS R19 six-layer evidence derivations recomputed (layers, strength, depth, gate, ticker/trust) — 42 theorems recomputed, ticker/trust match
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
LOADMAX load1max=2.08 cores=4 (R35 harness run)
PASS R35 load-time execution guard (Cycle 24 Theme live-check fix) — page executes clean (0 pageerrors, every card/chip/link lands, filters+Ask+deep links ok); weight 1949857B of 2600000B budget (headroom 650143B); perf settle=397ms firstPaint=127ms tab=89ms detail=101ms frame=3.02ms
PASS R36 design-token integrity (Revamp U1) — strict inventory 0 unallowlisted (sources + compiled); contrast v2 pass; Lab quarantine dashed amber, zero cyan/phosphor; grid alpha <=0.04; backdrop rationed
PASS R37 navigation shell geometry (Revamp U1) — bottom bar 4x48px + 8px gaps + 72px clearance; rail single-row incl. synthetic Full Map at 768/901/960/1280 (+10% labels); More sheet 7 / popover 6; every destination <=2 taps
LOADMAX load1max=2.36 cores=4 (R40 median-of-3 window)
PASS R40 performance engine structure (Revamp U1) — islands inert + sections empty; total 1949857B <= 1,953,444B; critical-path 1533290B <= 2,150,000B (two methods agree); anchors resolve over DOM+islands; perf medians of 3 inside hard spec {'parseMs': 15, 'evalMs': 61, 'firstPaintMs': 111, 'settleMs': 382, 'tabSwitchMaxMs': 81, 'searchLatencyMs': 8, 'detailOpenMaxMs': 79, 'frameAvgMs': 3.066666666666667, 'loadMax1': 1.79}
PASS R40-IDX boot indexes recomputed (Revamp U1) — adjacency/cones/depth/facets/era/tokenIndex exactly match independent Python recomputation from the model

RESULT: ALL CHECKS PASS
SHIPPED generated-prototype-v29a.html
Generated-HTML test suite (MN-BL-02) PASS on generated output.
```

### 3b. `ab-perf-20261210.log` (interleaved A/B, 5 samples each)

```
sample old 0: tab=159 search=6 detail=253 loadmax=7.02
sample new 0: tab=114 search=7 detail=162 loadmax=5.81
sample old 1: tab=153 search=5 detail=177 loadmax=3.94
sample new 1: tab=107 search=6 detail=202 loadmax=2.59
sample old 2: tab=244 search=8 detail=217 loadmax=3.21
sample new 2: tab=96 search=7 detail=130 loadmax=2.87
sample old 3: tab=106 search=5 detail=276 loadmax=10.11
sample new 3: tab=110 search=6 detail=191 loadmax=8.33
sample old 4: tab=75 search=6 detail=97 loadmax=4.54
sample new 4: tab=85 search=6 detail=129 loadmax=2.73
AB-PERF metric=tab old_median=153.0 new_median=107.0 samples=5
AB-PERF metric=search old_median=6.0 new_median=6.0 samples=5
AB-PERF metric=detail old_median=217.0 new_median=162.0 samples=5
```

### 3c. `preflight-u1-rerun10-20261211.log` — terminal summary + 6 non-perf PASS lines (4581d320…; the one FAIL is R40 perf medians under LOADMAX 48.20)

```
1: LOADSTAMP load1=2.22 cores=4 step=model suite (T1-T19)
1473: RESULT: ALL TESTS PASS
1474: [PASS] model suite (T1-T19)
1475: LOADSTAMP load1=2.22 cores=4 step=pipeline unit suite
1566: [PASS] pipeline unit suite
1567: LOADSTAMP load1=2.22 cores=4 step=generated-HTML suite (R0-R35)
1610: LOADMAX load1max=11.31 cores=4 (R35 harness run)
1614: LOADMAX load1max=48.20 cores=4 (R40 median-of-3 window)
1615: FAIL R40 performance engine structure (Revamp U1) — perf median detailOpenMaxMs=1591ms exceeds U1 hard spec 350ms; perf median evalMs=812ms exceeds U1 hard spec 600ms; perf median frameAvgMs=16.566666666666666ms exceeds U1 hard spec 10.0ms; perf median searchLatencyMs=200ms exceeds U1 hard spec 25ms; perf median settleMs=2722ms exceeds U1 hard spec 1800ms; perf median tabSwitchMaxMs=496ms exceeds U1 hard spec 120ms
1618: RESULT: 1 FAILING CHECK(S): ['R40 performance engine structure (Revamp U1)']
1619: [FAIL] generated-HTML suite (R0-R35) (exit 1)
1620: LOADSTAMP load1=48.34 cores=4 step=committed HTML freshness
1632: RESULT: FRESH — generated-prototype-v29a.html is byte-identical to a fresh rebuild and matches latest.json.
1633: [PASS] committed HTML freshness
1634: LOADSTAMP load1=53.83 cores=4 step=model query
1977: [PASS] model query
1978: LOADSTAMP load1=54.08 cores=4 step=chain verify-only
1981: [PASS] chain verify-only
1982: LOADSTAMP load1=53.84 cores=4 step=anchor history
1984: RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, continuity holds, no count decreased
1985: [PASS] anchor history
1986: PRE-FLIGHT FAILED (1/7): ['generated-HTML suite (R0-R35)']
```

### 3d. Fast-fix build evidence (new build)

```
stage run 3 (cycle24-work/revamp-prep/stage-u1-fastfix3-20261211.log, launched 11 Dec 2026 10:16Z at load1 3.30; watchdog self-armed pid=15211):
PASS R35 load-time execution guard — weight 1950735B of 2600000B budget (headroom 649265B); perf settle=602ms firstPaint=154ms tab=94ms detail=271ms frame=6.7ms (LOADMAX load1max=4.07 cores=4)
PASS R36 design-token integrity (Revamp U1) — strict inventory 0 unallowlisted (sources + compiled); contrast v2 pass; Lab quarantine dashed amber, zero cyan/phosphor; grid alpha <=0.04; backdrop rationed
PASS R37 navigation shell geometry (Revamp U1) — bottom bar 4x48px + 8px gaps + 72px clearance; rail single-row incl. synthetic Full Map at 768/901/960/1280 (+10% labels); More sheet 7 / popover 6; every destination <=2 taps
PASS R40 performance engine structure (Revamp U1) — islands inert + sections empty; total 1950735B <= 1,953,444B; critical-path 1534168B <= 2,150,000B (two methods agree); anchors resolve over DOM+islands; perf medians of 3 inside hard spec {'parseMs': 20, 'evalMs': 99, 'firstPaintMs': 190, 'settleMs': 552, 'tabSwitchMaxMs': 102, 'tabSwitchFirstChunkMs': 102, 'tabSwitchFullMountMs': 102, 'searchLatencyMs': 8, 'detailOpenMaxMs': 281, 'frameAvgMs': 5.066666666666666, 'loadMax1': 5.3} (LOADMAX load1max=5.42 cores=4)
PASS R40-IDX boot indexes recomputed (Revamp U1) — adjacency/cones/depth/facets/era/tokenIndex exactly match independent Python recomputation from the model
RESULT: ALL CHECKS PASS
SHIPPED generated-prototype-v29a.html
v29a: 1950735 bytes SHA-256 20cdaa829c0fe5a58173db4a66e67a9ed38b14afc6e50f18114eb5982e5bc538
```

Harness Fix U1-2 checks (verbatim):

```
node model/test_load_time.js model/generated-prototype-v29a.html 42 -> exit 0 (cycle24-work/revamp-prep/harness-fastfix-20261211.log; 85 PASS, 0 FAIL)
PASS midstream-reentry-flush
PASS tab-full-mount
PASS ticker-restore-affordance
LOADMAX load1max=6.01 cores=4
PERF {"parseMs":45,"evalMs":301,"firstPaintMs":417,"settleMs":1034,"tabSwitchMaxMs":113,"tabSwitchFirstChunkMs":113,"tabSwitchFullMountMs":187,"searchLatencyMs":74,"detailOpenMaxMs":519,"frameAvgMs":6.75,"loadMax1":6.01}
```

## 4. G11 / G12 + gate lines (verbatim)

G11 — `cycle24-work/check_push_manifest.py` vs live remote HEAD:

```
RSI-16 MANIFEST GATE PASS (114 manifest paths verified against remote blob SHAs + CI refs)
(remote tree: cycle24-work/revamp-prep/remote-tree-20261211.json, 1016 files at live HEAD 8cff9084810c6cf8075861faf9bde19ee161e4c4 via list_commits 11 Dec 2026; manifest: cycle24-work/revamp-prep/u1-push-manifest.txt extracted from u1-push-manifest.json files list)
```

G12 — `cycle24-work/check_pending_push.py` (fresh <=300s snapshot):

```
RSI-17 PASS: fresh snapshot (age=0.4s), 0 conflicting pending pushes for JRiley90/mathnet
(snapshot: cycle24-work/revamp-prep/pending-snapshot-20261211.json captured 2026-12-11T10:43:05Z via permissions.list_pending — 0 pending approvals)
```

Sabotage + gate lines on the fast-fix triple (verbatim):

```
PASS breakproof completeness: 7/7 cases satisfied (7 CAUGHT)
PASS breakproof completeness: 9/9 cases satisfied (9 CAUGHT)
PASS breakproof completeness: 16/16 cases satisfied (15 CAUGHT, 1 HELD negative control(s))
PASS breakproof completeness: 10/10 cases satisfied (10 CAUGHT)
PASS breakproof completeness: 41/41 cases satisfied (40 CAUGHT, 1 HELD negative control(s))
SIGNATURE GATE PASS
FRAGMENT-PROXY GATE PASS
DUPLICATE-SELECTOR GATE PASS: every duplicated pair cascade-sound, backstopped, or hygiene-listed
ADOPTION GATE PASS: every active source-mutating runner persists manifest+backup before mutating (4 retired runner(s) named above; adoption owed before reuse)
DOOM GATE PASS: no in-flight segment is triple-doomed
QUEUE-HEALTH-V2 PASS
CARRIED-LOAD GATE PASS: every carried verdict is load-valid
QUIET-AUTHORITY GATE PASS: no stamp-quiet OK run is refuted or left unverifiable by in-window LOADMAX evidence
CLAIM-CONTEXT GATE PASS: current claims bound by context; history mentions exempt; pasted gate lines agree with disk
PREFLIGHT-WATCHDOG GATE PASS: no silent in-flight run; no unverifiable perf log
CITATION GATE PASS: 19 cited logs, every pass claim matches its log's terminal verdict
PERF-ATTRIBUTION GATE PASS: every perf reading is window-proven and attributed
TRIPLE-BINDING GATE PASS: pack sabotage claim bound to disk triple; every latest segment complete under it
PASS source integrity: 25/25 blob SHAs match
FRESHNESS GATE PASS
PASS loop-dispatch: single/no ACTIVE writer, watchdog armed if stage running, no unnamed chat MATHNET writer
(full battery: cycle24-work/revamp-prep/gates-fastfix-20261211.log, 22/22 exit=0; quiet-authority PRE-FLIGHT: cycle24-work/revamp-prep/preflight-u1-fastfix-20261211.log — PRE-FLIGHT OK: all 7 checks passed, LOADMAX 2.63/2.64 < cores=4, R40 medians tabSwitchFirstChunkMs 71 / tabSwitchFullMountMs 106)
```

RSI-42 watchdog adoption evidence (verbatim):

```
check_midrun_saturation.py --self-test (RSI-42):
PASS quiet: saturated=False worst_span=0s expect=False
PASS sustained: saturated=True worst_span=195s expect=True
PASS brief-spike: saturated=False worst_span=45s expect=False
PASS at-thresh: saturated=False worst_span=0s expect=False
PASS two-spans: saturated=False worst_span=105s expect=False
PASS rerun12-shape: saturated=True worst_span=195s expect=True
PASS parse-empty: fail-closed
PASS parse-garbage: fail-closed
PASS parse-one-field: fail-closed
Live adoption proof (preflight-u1-fastfix-20261211.log):
MIDRUN-WATCHDOG step=model suite (T1-T19) maxload1=2.15 thresh=12 sustain=180s verdict=clean
MIDRUN-WATCHDOG step=committed HTML freshness maxload1=2.80 thresh=12 sustain=180s verdict=clean
MIDRUN-WATCHDOG step=model query maxload1=2.80 thresh=12 sustain=180s verdict=clean
MIDRUN-WATCHDOG step=chain verify-only maxload1=2.74 thresh=12 sustain=180s verdict=clean
MIDRUN-WATCHDOG step=anchor history maxload1=2.74 thresh=12 sustain=180s verdict=clean
Stage-path arming proof (stage-u1-fastfix3-20261211.log): MIDRUN-WATCHDOG armed pid=15211 (stage_theme.py self-arms on own pid; RSI-44 entry-point adoption)
```

## 6. SHA-256 bindings for cited evidence (pack-completeness gate)

Live SHA-256 of every evidence file cited in this addendum, computed at assembly time. The pack-completeness gate (`check_pack_completeness.py`, self-test 13/13) requires every citation to be verbatim-embedded, SHA-bound, or diff-embedded; this table SHA-binds the excerpt-cited files.

| Cited file | SHA-256 (live at assembly) |
|---|---|
| `cycle24-work/breakproofs/break_r40.py` | `a2ca46538d158cdf72b7414570243673b873df4731085982ef3f3773d38a709a` |
| `cycle24-work/check_midrun_saturation.py` | `03879a28784f44ba5a74468644b7186348927e616f25f61080d8d475a81aaebe` |
| `cycle24-work/check_pending_push.py` | `a5c5e70445dd225ce26ef8e814574431932eb406834ba66171ab545c87fe1436` |
| `cycle24-work/check_push_manifest.py` | `d7181a7e294eba8fb2d55e41ca438a16426ab6976a0eefedd7b96127f8af3528` |
| `cycle24-work/revamp-prep/ab-perf-20261210.log` | `f5e33492253f3b383ed8401720d3ab91098d859dee7b67136b5768e8744da44d` |
| `cycle24-work/revamp-prep/build-chunk3-20261210.log` | `e82f5c2582e1d2312dc2825db56bb7041b3cfaca481577ced18a80ebdbb1dcc9` |
| `cycle24-work/revamp-prep/gates-fastfix-20261211.log` | `ccee77fc89000b86314c4df0f64c3b3e7508e42adc5e9916e2ec1098e33243d7` |
| `cycle24-work/revamp-prep/harness-fastfix-20261211.log` | `bf37ce0fbe60681140d0fee87142103ea69bc9b298490767887fe557457ba0a8` |
| `cycle24-work/revamp-prep/pending-snapshot-20261211.json` | `6ba8cbbe1d73c55eeaa073eefc260f1b7a2217511935f8e35eab71702e10dfd7` |
| `cycle24-work/revamp-prep/preflight-u1-fastfix-20261211.log` | `04ce9a323f2d060087fe95dfd8ad44bd4612b7509522a3fed132fa1df304add0` |
| `cycle24-work/revamp-prep/preflight-u1-rerun10-20261211.log` | `6a909e0c01989063e0e101dbcce8462a9e181c46404be70a4fd30768034808be` |
| `cycle24-work/revamp-prep/remote-tree-20261211.json` | `e275123b4937a4aeb7d28c032e0ca4312778efaf671019d7ab11833dee2a02aa` |
| `cycle24-work/revamp-prep/stage-u1-fastfix3-20261211.log` | `f64584ba2c22cfed954060d057fb72c479c89cad74b3ec17378701daef0921ef` |
| `cycle24-work/revamp-prep/u1-push-manifest.json` | `1a5b6263bdf297b2cbf7f39cdca91d9948a4ed979dba300b27f533c4ff12fb95` |
| `cycle24-work/revamp-prep/u1-push-manifest.txt` | `92ea98b87682e669e7ccb56fdb2df81afff3745f44fd78f4e535976442123db9` |
| `cycle24-work/stage_theme.py` | `08ffad9cb019e92956962039a352fbee57a20ad6e62257872b3e9487fd6ee16e` |
| `model/README.md` | `db667b39f413a5e459b4d3d1bf8e05b44fe499b0eda20f8640c3293ed674ce33` |
| `model/ai-breakthroughs.json` | `134205bbb7e65058068c2db650a2eaa2404e49380da718ba1dc76f18efcf1318` |
| `model/assets/banzai-cutout.b64.txt` | `a5423bd41ef477a1529c7106eab302207e653797efbd9ebf46d89153cdcaca79` |
| `model/attestations/ATT-EXAMPLE.json` | `a6aa4df075667cc1d21dc251b38eec2c82d1ac8f438f555ea526517fa9d00dd7` |
| `model/attestations/README.md` | `660af02544d6f67f48ee9bbc95161afe0b942a0916d37f2b835cdc4d125312d2` |
| `model/boot_v28.js` | `afcbfbb63fd5f88998196324521527e78165d475adeff31482420759ab9e40c0` |
| `model/build_prototype.py` | `be0ef5feaf45b7be8fbbce9847ee59da8a05e86bbefee24f0d7ac6cf709a6916` |
| `model/chain-anchor.json` | `084ee3e3f817bac7981dad83b5b5d0d86aef6bfae353acae56312d75e9e07e77` |
| `model/check_anchor_history.py` | `78aad29c3688cf792e02b549dd162f63beb31123ba3822ea786504b05c59ba1e` |
| `model/check_committed_html.py` | `a5e40daff6f5733a7655a0269c94dbacc5a3d163636a0834df605616ea498c51` |
| `model/comp-checks-run.json` | `257e92e6a9a6e21fce2bcb09978c21fe102e1a01d50114b136318691c349cf76` |
| `model/cycle20.css` | `a74adb5ccb7212746c144ea34107dc5f955226314d3bb012e963afa37bec288e` |
| `model/detail_v20.js` | `3a07cf9633a5fd5ca54153c9b8ba9c2c0071950aa5aa2774eac35d696d5fa2ec` |
| `model/evidence_layers.py` | `f5a194803a0bdcdb16a13e8d11c73ae86e615915eed01f4d9e26e5610c0399db` |
| `model/generated-prototype-v10.html` | `4ae3571aaea11450b9bbf7abc3aae55118bd94106a9e28373dca55fd310a4e1d` |
| `model/generated-prototype-v11.html` | `5e383c6436bda67711cb2a59907fd3ab43d433a4dcb87cedea48600aeef9820f` |
| `model/generated-prototype-v12.html` | `5e383c6436bda67711cb2a59907fd3ab43d433a4dcb87cedea48600aeef9820f` |
| `model/generated-prototype-v13.html` | `843531a2f38fd5ebb0a09ef60e14f98d085eff9e895c4324b79aa2b95474dc91` |
| `model/generated-prototype-v14.html` | `fd7cfcbf4df90f4ad02d581ba7f9d89e5c97b704e1185d80f58b11c79572e199` |
| `model/generated-prototype-v15.html` | `a8e4146215588e68807c0e5d1994f71d336998fea1049cd51dc236980630d402` |
| `model/generated-prototype-v16.html` | `c14ee7d9d95ce834988f7cc5eceb857559f671e1bc133cca100f73ed4aba08de` |
| `model/generated-prototype-v17.html` | `6a644a57a77b4f2be0be2eb32cea8c2d7b6de311083f805184ef2672c74e051d` |
| `model/generated-prototype-v18.html` | `691beed99417e0864883b6a4950232251dac92029081c7de3f9565c1d43e0d55` |
| `model/generated-prototype-v19.html` | `2f992547dffb5804145baeeb49dc4be7e65528ad0703d5b09cd1553a80057f92` |
| `model/generated-prototype-v20.html` | `18ac474cda53db5ff14f246b4ed77eebb61c071fac03c0d560b1abfdb1e225de` |
| `model/generated-prototype-v21.html` | `f53be419fc7ba3d4bcdf6c1dbd9ba752bf9a7af5e2f8e00d76604730db53b9d8` |
| `model/generated-prototype-v22.html` | `1fe43e937b91c46cad46265328421800a0db3d21393e557044be1af14c62282c` |
| `model/generated-prototype-v23.html` | `ea6855ddad49d0c141909c7ca0788e6263444319ca9be8a81bb8da8b7097d2fa` |
| `model/generated-prototype-v24.html` | `534895f9032770ac1d4fa5aff98bcac9f0306a80e59c538b4ace650182e6994c` |
| `model/generated-prototype-v25.html` | `bb92e83c34ce69de9a855b37c6a8b7aad6bef320a0b848700fd10713798a48ae` |
| `model/generated-prototype-v26.html` | `8df1adfc89988e15d61a4e7b613b8892022994657e8bbded78e09195840d7194` |
| `model/generated-prototype-v27.html` | `df9bfb0583a3db22451a9bd88d82b0eec0c07da19bd05cf0d44d7772e5304167` |
| `model/generated-prototype-v28.html` | `d49aae16d79801ea96d0260f79e089dca5103ab39098443315fbddc5abb070b3` |
| `model/generated-prototype-v29a.html` | `20cdaa829c0fe5a58173db4a66e67a9ed38b14afc6e50f18114eb5982e5bc538` |
| `model/generated-prototype-v5.html` | `0cf980e565c7514118da484abc32c694ecfbdad399ebb8931976469b0fb9328d` |
| `model/generated-prototype-v6.html` | `22134c0b7e9ed58a84d44fb787b64b0d161fa04c8982bfbbf59e80451f5aa1b7` |
| `model/generated-prototype-v7.html` | `69b97e71a51bb2ad64db25753668a2843848e8cd54afa282919a250abc8c0a10` |
| `model/generated-prototype-v8.html` | `aa1d74c80819fdd8d0ca5e11af86fba88f2ce5a96d429b16967cb3f26ef50db4` |
| `model/generated-prototype-v9.html` | `d47f6ad570fa3d1971903be82e7f0e3ea76c26e6ebf7226353fcf6c882d82bfd` |
| `model/graph_layout.py` | `8b11bec53b85102a6f2dd954ddee92eb016ca27efb4135c9e3a48a6cde539dc3` |
| `model/graph_v2.js` | `9fab55648062e297d0804245ea9a36dc94ef7209dff0df93448b56a37cf8da49` |
| `model/graph_wiring.js` | `2e33e03d16af8f90dfccaeb55f42a54b72b73001833044b4634b36bfc15cac49` |
| `model/layout-cache.json` | `a8f55ddda6219943fefeb28ad3446dc0f5b128c673b8c41f5a057cbfcae1cfd0` |
| `model/learn_guide.py` | `9d4e282066090485e3c3fdd79991605d694a33638291ef2dbd9abd5796b3c5ef` |
| `model/level4-copy.json` | `024d05bd5f06b96867578428e5943fb22a3bf1622c275040364f56e6a9f3bc27` |
| `model/mathnet-model-v1.json` | `867f91a80a655a69bb64de21a8bd248c54960f6ddd353739ad301bf4a68f0659` |
| `model/narrow_layout.py` | `7fa7a8144997c80fa4a0131b02f6fc4f0eeb1e7c567186ba2e8288082789a6d8` |
| `model/prefs_v28.js` | `9a560880c83e32b47c6f5d6a1db874e8892715d4156bda0643b2e4fbeb8587f6` |
| `model/query_engine.js` | `22a404921dc21d71f223cb3fd560a2a2380c87e1b33fb70090dcce7230a99437` |
| `model/query_model.py` | `a2f88b58f8058fbcaaa87488945195797f1b4ecc6313123aa3d68024a237ed36` |
| `model/query_ui.js` | `ae317516632a9a55968fe4fcc8c9d1c6d7c68e9a219e4a53a66b7fd4f052f9d7` |
| `model/rain_glyphs.py` | `84f092f688f7cb5b089396cdecd0d9a7da147e62260736445cb279b2db784e6b` |
| `model/regenerate_chain.py` | `0eb7394f716c34f65a93688c60058d8c8c2cfe8a7ccc0c7cf29eb33240de41a7` |
| `model/research-preprints.json` | `69b1d29ffd40bff56f73c10e5f9795b9eb7a2574b92609a4019d083674dd6778` |
| `model/run_comp_checks.py` | `9814cae76a3f2b9e98b886d866fc97381e07471a00fece9031f0ce23315c7bc0` |
| `model/target-queue.json` | `0bde5a979a6b2ccb498a3a017acff0912836f24117c2ef3088b8f3dd05a7dcb4` |
| `model/test_load_time.js` | `114dee239717b1851dd99d8ac0b80916d079a8cc4a11b4ef01cd6d3e8f3c7ea4` |
| `model/test_model.py` | `02ee8148029278675e88bafe839806e3558e69d0d2807fc0c62eb693e118c51e` |
| `model/test_prototype.py` | `545e0d0878365b8a202c4a678c18844ba9ffe0d0187f55a6ec129ca00f054167` |
| `model/u1_shell.js` | `a659c356c6750b03acdc8836eddc95757b7390c4dd8a54641de066fe573c711f` |
| `model/widgets.js` | `7bb5e7c2dd1c8ae5a32f1821ccd545c716464e6366e8db4f7a50c318157e8229` |

Pack-completeness gate result on this addendum (verbatim):

```
PASS pack-completeness: 77 cited evidence files embedded/SHA-bound/diff-embedded; END OF PACK + build identity present
(check_pack_completeness.py self-test 13/13; run on this addendum at assembly, --root mathnet tree; re-verified PASS after this line was inserted)
```

## 7. CI-fix note (11 Dec 2026, post-clearance; build bytes unchanged)

CI run #98 on commit `8081e3db` failed at "Committed HTML freshness": `model/build_prototype.py` resolves its TEMPLATE via the operator-VM `your_files` export path, absent on a clean runner (failure class CI-ENVIRONMENT PATH ASSUMPTION; RSI-47). Fix: `.github/workflows/mathnet-ci.yml` now runs `cycle24-work/materialize_ci_template.py` before the freshness step, copying the repo-local template (`cycle24-work/base-template/`, SHA-256 `27bc06eb66b7d63bf6ff1d32d5c66e45739c51429fde4ba513ffc411e652c29a`) to the legacy path — CI rebuilds from exactly the template bytes committed in the repo. Repo-local TEMPLATE resolution inside `build_prototype.py` is deferred to the U2 build: the RSI-14 marker hashes the generator source, so editing it now would move the marker and change the cleared HTML bytes. Shipped build unchanged: `model/generated-prototype-v29a.html` SHA-256 `20cdaa829c0fe5a58173db4a66e67a9ed38b14afc6e50f18114eb5982e5bc538`, marker `v29a-0d7dc05b031f`; Gemini clearance stands. New mechanical gate: `cycle24-work/check_cleanroom_rebuild.py` (repo-only runner simulation; self-test clean=PASS, sabotage=FAIL). Gate battery re-run: `cycle24-work/revamp-prep/gates-cifix-20261211.log`.

Updated SHA-256 bindings (files changed after §6 assembly by Fix U1-3 and this CI fix):

| Cited file | SHA-256 (live 11 Dec 2026 CI-fix) |
|---|---|
| `cycle24-work/check_push_manifest.py` | `a172d24bc187c2a89d69cb15c101d040c431508e0a6d85eefee29b5d18dbf12d` |
| `cycle24-work/revamp-prep/u1-push-manifest.json` | `82095edce785c0b4a9353c9ff84b750c1ca7a231c67b4ee6aa1c780dedc55dbb` |
| `cycle24-work/revamp-prep/u1-push-manifest.txt` | `03a53992baa7bd28173dd05dd0187e737943fa18ca0b0beffbce58086ca19502` |
| `cycle24-work/materialize_ci_template.py` | `0ba08360a9a03f3bf9a1580beb93598b46a79c724d819db688b2df7b2350bebf` |
| `cycle24-work/check_cleanroom_rebuild.py` | `64218ae8a3236cd2e721afc61fd4c724f4409925713eed67bd2e57e215dda57b` |
| `.github/workflows/mathnet-ci.yml` | `396951f764b705e419fd19bc4cda0720762699572afe9de02f97a8b261896593` |
| `cycle24-work/revamp-prep/gates-cifix-20261211.log` | `893d85387bc7e6015371ef7e7517b8f8a82b440ccb508b124ba605d5a0cbbd29` |

--- END OF PACK ---

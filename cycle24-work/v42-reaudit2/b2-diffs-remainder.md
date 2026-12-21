# MATHNET v42 reaudit2 — B2-rem diffs remainder
Identity UNCHANGED: shell 2030874B SHA-256 5450b362d2a73b77dee26449eb51564f9940fc67b6eefefa7f22d83ad62b1356 marker v42-82434c901911 x2. Counts 87/94/25/81/5,000. £0, no push/publish in this leg.

## 1. mono.js (was missing from reaudit B2: not in 37-file backup universe, changed 21 Dec 05:11 during v42)
Pin: model/mono.js 5141B SHA-256 e3787034038585056c503df753f2695ab56df4d181a32bff53c8648183ed909e
It is a _BUILD_INPUTS entry in model/build_prototype.py (marker hashes it) and inlined into the shell; no pre-v42 backup copy exists locally, so no honest unified diff vs backup can be produced — full current file verbatim below instead (5,141B), pin above. It MUST be in push manifest or CI freshness rebuild uses stale remote mono.js and marker/bytes diverge.
```js
/* MATHNET Monograph Phase 1 (v30): Archive catalogue
 * filtering/sorting + figure slot. Deterministic, no network. */
(function () {
  "use strict";
  var rows = Array.prototype.slice.call(
    document.querySelectorAll("[data-cat-row]"));
  if (!rows.length) return;
  var q = document.getElementById("cat-q");
  var field = document.getElementById("cat-field");
  var basis = document.getElementById("cat-basis");
  var sort = document.getElementById("cat-sort");
  var count = document.getElementById("cat-count");
  var tbody = document.getElementById("cat-body");
  function apply() {
    var needle = (q && q.value || "").toLowerCase();
    var shown = 0;
    rows.forEach(function (r) {
      var ok = (!needle ||
          r.getAttribute("data-search").indexOf(needle) >= 0) &&
        (!field.value || r.getAttribute("data-field") === field.value) &&
        (!basis.value || r.getAttribute("data-basis") === basis.value);
      r.style.display = ok ? "" : "none";
      if (ok) shown += 1;
    });
    if (count) count.textContent =
      shown + " of " + rows.length + " theorems";
  }
  function resort() {
    var key = sort.value;
    rows.slice().sort(function (a, b) {
      if (key === "strength")
        return (+b.getAttribute("data-strength")) -
          (+a.getAttribute("data-strength"));
      if (key === "depth")
        return (+b.getAttribute("data-depth")) -
          (+a.getAttribute("data-depth"));
      if (key === "field")
        return a.getAttribute("data-field").localeCompare(
          b.getAttribute("data-field")) ||
          a.getAttribute("data-id").localeCompare(
            b.getAttribute("data-id"));
      return a.getAttribute("data-id").localeCompare(
        b.getAttribute("data-id"));
    }).forEach(function (r) { tbody.appendChild(r); });
  }
  [q, field, basis].forEach(function (el) {
    if (el) el.addEventListener("input", apply);
    if (el) el.addEventListener("change", apply);
  });
  if (sort) sort.addEventListener("change", function () {
    resort(); apply();
  });
  rows.forEach(function (r) {
    var btn = r.querySelector("[data-cat-open]");
    if (btn) btn.addEventListener("click", function () {
      if (typeof openDetail === "function")
        openDetail(r.getAttribute("data-legacy"), "universe");
    });
  });
  apply();
})();
/* v42: FIGURES registry is a lazy asset (critical-path
 * ceiling), fetched on first detail open; slots fill async
 * and fail honest (labelled unavailable, never silent). */
var _figuresState = "idle"; /* idle|loading|ok|failed */
function _figureEntry(p) {
  var reg = (typeof FIGURES !== "undefined") ? FIGURES : [];
  var f = null;
  reg.forEach(function (x) {
    if (x.theorem_legacy_id === p.id) f = x;
  });
  return f;
}
function _figureInner(f) {
  var prov = f.provenance_type === "illustrative"
    ? "Illustrative diagram — not a formal proof"
    : "Deterministic figure — " + f.verified_by;
  return f.svg + '<figcaption>' + escHTML(f.caption) +
    '<span class="fig-prov">' + escHTML(prov) +
    '</span></figcaption>';
}
function _fillFigureSlots() {
  document.querySelectorAll("[data-fig-slot]").forEach(
    function (slot) {
      var f = _figureEntry(
        { id: slot.getAttribute("data-fig-slot") });
      if (f) slot.innerHTML = _figureInner(f);
      else if (_figuresState === "failed")
        slot.innerHTML = "<figcaption>Figure unavailable " +
          "(asset failed to load).</figcaption>";
    });
}
function _ensureFigures() {
  if (_figuresState !== "idle") return;
  _figuresState = "loading";
  (typeof fetch === "function"
    ? fetch(FIGURES_ASSET)
    : Promise.reject(new Error("no fetch")))
    .then(function (r) {
      if (!r.ok) throw new Error(FIGURES_ASSET + " HTTP " + r.status);
      return r.json();
    })
    .then(function (data) {
      if (!Array.isArray(data))
        throw new Error("figures asset is not a list");
      FIGURES = data;
      _figuresState = "ok";
      _fillFigureSlots();
    })
    .catch(function () {
      _figuresState = "failed";
      _fillFigureSlots();
    });
}
function figureHTML(p) {
  var f = _figureEntry(p);
  if (f)
    return '<figure class="mono-fig">' + _figureInner(f) +
      '</figure>';
  _ensureFigures();
  if (_figuresState === "failed")
    return '<figure class="mono-fig" data-fig-slot="' + p.id +
      '"><figcaption>Figure unavailable ' +
      '(asset failed to load).</figcaption></figure>';
  return '<figure class="mono-fig" data-fig-slot="' + p.id +
    '"><figcaption>Loading figure\u2026</figcaption></figure>';
}

/* Phase 4 print-paper: expand closed <details> for print, restore
 * afterwards. Outside the catalogue IIFE (which returns early when
 * no catalogue rows exist) so theorem pages always get it. */
(function () {
  var opened = [];
  window.addEventListener("beforeprint", function () {
    opened = Array.prototype.slice.call(
      document.querySelectorAll("details:not([open])"));
    opened.forEach(function (d) { d.open = true; });
  });
  window.addEventListener("afterprint", function () {
    opened.forEach(function (d) { d.open = false; });
    opened = [];
  });
})();
```

## 2. Other changed build/CI inputs missing from B2 universe + old push manifest
- `model/boot_v28.js` 14752B SHA-256 `e0e65e4f466d9859787998ab3329fc324fbdddd0fc65ba1e0ca191c4005850ba` (changed 21 Dec, no backup baseline; pin + manifest inclusion is the fix)
- `model/query_engine.js` 39597B SHA-256 `6479c5cc1468ed779060b8aea5bcf1ed9aa56284e647a7ca7b319356128909d0` (changed 21 Dec, no backup baseline; pin + manifest inclusion is the fix)
- `model/layout-cache.json` 62781B SHA-256 `813b761ed959ba82f4d07e055a54886858d0b82c5b6718b6a32428a46243517d` (changed 21 Dec, no backup baseline; pin + manifest inclusion is the fix)
- `model/test_load_time.js` 101685B SHA-256 `f82d3ae4779c9219bcdf09118e3850d5db50fca32b1a892218f771e8cfc31779` (changed 21 Dec, no backup baseline; pin + manifest inclusion is the fix)
- `lean-test/runs/latest.json` 68107B SHA-256 `1747549873a462f69e80747b46f1256a56ab67de5c32708335b287c35bae18d5` (changed 21 Dec, no backup baseline; pin + manifest inclusion is the fix)
- `lean-test/runs/run-20261221T042930983270Z.json` 68107B SHA-256 `1747549873a462f69e80747b46f1256a56ab67de5c32708335b287c35bae18d5` (changed 21 Dec, no backup baseline; pin + manifest inclusion is the fix)

boot_v28.js/query_engine.js/layout-cache.json are _BUILD_INPUTS (marker-hashed, inlined/derived); test_load_time.js is the R35/R40 harness executed by test_prototype.py in CI (v40 CI-red lesson: omitted harness = red CI); latest.json + its run file MUST commit together (CI workflow comment + test_model T12c).

## 3. test_prototype.py diff remainder (B2 capped at 350 of 563 diff lines; lines 351-563 verbatim, incl. R13/R16 pin changes in first part)
```diff
-                      html_shipped, re.S)
-    _learn49 = re.search(r'id="data-learn">(.*?)</script>',
-                         html_shipped, re.S)
-    _ai49t = json.loads(_ai49.group(1)) if _ai49 else ""
-    _learn49t = json.loads(_learn49.group(1)) if _learn49 else ""
+    # v42: Briefings/Learn islands are external lazy assets.
+    def _island49(_name49):
+        try:
+            _v49 = json.loads((_html_dir / "assets" / _name49)
+                              .read_text(encoding="utf-8"))
+        except (OSError, ValueError):
+            return ""
+        return _v49 if isinstance(_v49, str) else ""
+    _ai49t = _island49("island-ai-v42.json")
+    _learn49t = _island49("island-learn-v42.json")
     if not _ai49t or not _learn49t:
         r49_detail.append("Briefings/Learn island absent")
     for _frag49, _why49 in (
@@ -6662,9 +6747,13 @@
               "fundamental-theorem-of-calculus",
               "bolzano-weierstrass", "completeness",
               "archimedean", "harmonic", "basel-problem"}
-    _figm49 = re.search(r'var FIGURES = (\[.*?\]);\n',
-                        html_shipped, re.S)
-    _figs49 = json.loads(_figm49.group(1)) if _figm49 else []
+    _figm49 = None  # v42: FIGURES is a lazy asset
+    try:
+        _figs49 = json.loads((_html_dir / "assets"
+                               / "figures-v42.json")
+                              .read_text(encoding="utf-8"))
+    except (OSError, ValueError):
+        _figs49 = []
     _have49 = {f["theorem_legacy_id"] for f in _figs49}
     if not _tier2 <= _have49:
         r49_detail.append(f"Tier 2 figures missing {_tier2 - _have49}")
@@ -6696,21 +6785,21 @@
     r50_detail = []
     _lab50 = json.loads((_HERE / "research-preprints.json")
                         .read_text(encoding="utf-8"))["items"]
-    if len(_lab50) != 59:
-        r50_detail.append(f"Lab count {len(_lab50)} != 59")
+    if len(_lab50) != 94:
+        r50_detail.append(f"Lab count {len(_lab50)} != 94")
     _lab_ids50 = [i["id"] for i in _lab50]
     for _rid in ("RL-040", "RL-041", "RL-042", "RL-043", "RL-044", "RL-045"):
         if _rid not in _lab_ids50:
             r50_detail.append(f"{_rid} missing")
-        if _rid not in html_shipped:
-            r50_detail.append(f"{_rid} absent from shipped HTML")
+        if _rid not in html:
+            r50_detail.append(f"{_rid} absent from island-expanded HTML")
     if any(i["verification"]["human_refereed"] for i in _lab50):
         r50_detail.append("Lab item claims human refereeing")
     _rl038 = next((i for i in _lab50 if i["id"] == "RL-038"), {})
     if "√(2/3)" not in _rl038.get("statement", ""):
         r50_detail.append("RL-038 sqrt(2/3) fix absent")
-    if len(model["theorems"]) != 63:
-        r50_detail.append(f"Established {len(model["theorems"])} != 63")
+    if len(model["theorems"]) != 87:
+        r50_detail.append(f"Established {len(model["theorems"])} != 87")
     _legacy50 = {t["legacy_id"] for t in model["theorems"]}
     for _lid in ("quadratic-reciprocity", "sum-two-squares",
                  "four-squares", "flt-four", "taylor-remainder",
@@ -6718,14 +6807,18 @@
                  "weil-conjectures"):
         if _lid not in _legacy50:
             r50_detail.append(f"{_lid} missing")
-    _figm50 = re.search(r'var FIGURES = (\[.*?\]);\n',
-                        html_shipped, re.S)
-    _figs50 = json.loads(_figm50.group(1)) if _figm50 else []
-    if len(_figs50) != 63 or len({f["theorem_legacy_id"]
-                                  for f in _figs50}) != 63:
-        r50_detail.append(f"figure registry {len(_figs50)} != 63 unique")
+    _figm50 = None  # v42: FIGURES is a lazy asset
+    try:
+        _figs50 = json.loads((_html_dir / "assets"
+                               / "figures-v42.json")
+                              .read_text(encoding="utf-8"))
+    except (OSError, ValueError):
+        _figs50 = []
+    if len(_figs50) != 87 or len({f["theorem_legacy_id"]
+                                  for f in _figs50}) != 87:
+        r50_detail.append(f"figure registry {len(_figs50)} != 87 unique")
     if {f["theorem_legacy_id"] for f in _figs50} != _legacy50:
-        r50_detail.append("figures do not cover exactly the 63 theorems")
+        r50_detail.append("figures do not cover exactly the 87 theorems")
     if any(f["theorem_legacy_id"].startswith("RL-")
            for f in _figs50):
         r50_detail.append("Lab record leaked into figures registry")
@@ -6789,7 +6882,10 @@
              "Weil synonym"),
             ('"deligne": "weil-conjectures"',
              "Deligne synonym")):
-        if _frag50 not in html_shipped:
+        _hay50 = (json.dumps(_figs50, ensure_ascii=False)
+                  if _why50.startswith("Weil figure caption")
+                  else html_shipped)
+        if _frag50 not in _hay50:
             r50_detail.append(f"{_why50} absent ({_frag50})")
     _print50 = re.search(r"@media print\{(.*?)\n\}", html_shipped, re.S)
     if not _print50 or "--ink:#111827" not in _print50.group(1):
@@ -6830,11 +6926,11 @@
                            ("weil-conjectures", "P₁(t) = 1 − 2t + 5t²")):
         if _val50 not in _cap50.get(_tid50, ""):
             r50_detail.append(f"{_tid50} caption value {_val50} absent")
-    check("R50 Lab49 Established51 Weil StudySheet print figures",
+    check("R50 Lab94 Established87 Weil StudySheet print figures",
           not r50_detail,
           "; ".join(r50_detail[:6]) if r50_detail else
-          "Lab 49 unrefereed + RL-038 fix; Established 51 "
-          "(Weil, Betti excluded); figures 51/51; blueprint "
+          "Lab 94 unrefereed + RL-038 fix; Established 87 "
+          "(Weil, Betti excluded); figures 87/87; blueprint "
           "palette + rain alphas; print exact values + light "
           "cascade; Study Sheet guarded print")
 
@@ -6935,9 +7031,9 @@
     try:
         _lab52 = json.loads((_HERE / "research-preprints.json").read_text(encoding="utf-8"))
         _by52 = {i["id"]: i for i in _lab52["items"]}
-        if len(_lab52["items"]) != 59:
-            r52_detail.append("Lab count != 59")
-        for _rid52 in [f"RL-0{n}" for n in range(50, 60)]:
+        if len(_lab52["items"]) != 94:
+            r52_detail.append("Lab count != 94")
+        for _rid52 in [f"RL-{n:03d}" for n in range(50, 95)]:
             _svg52 = (_by52.get(_rid52, {}).get("figure") or {}).get("svg", "")
             if not _svg52.startswith('<svg viewBox="0 0 340 200"'):
                 r52_detail.append(f"{_rid52} svg missing/viewBox")
@@ -6969,9 +7065,18 @@
             r52_detail.append("RL-053 Stage1 SHA absent")
     except Exception as _e52:
         r52_detail.append(f"R52 error {_e52}")
-    check("R52 v40 Lab SVG bounds + Lean pins", not r52_detail,
+    for _rid52 in [f"RL-{n:03d}" for n in range(60, 95)]:
+        _it52 = _by52.get(_rid52, {})
+        if (_it52.get("verification") or {}).get(
+                "lean_bundle") != "none":
+            r52_detail.append(f"{_rid52} lean_bundle != none")
+        if (_it52.get("verification") or {}).get(
+                "human_refereed"):
+            r52_detail.append(f"{_rid52} claims human refereeing")
+    check("R52 Lab SVG bounds + Lean pins (v42 RL-060..094)",
+          not r52_detail,
           "; ".join(r52_detail[:6]) if r52_detail else
-          "RL-050..059 SVG coords in viewBox; EMO-3/5/6 labels; table-layer Lean SHA pins")
+          "RL-050..094 SVG coords in viewBox; EMO-3/5/6 labels; table-layer Lean SHA pins; RL-060..094 hand-proof only")
 
 
     # --- R53: Tier I Mathlib Index (v41, Gemini IB1-5 + BF-2..BF-5) ---
@@ -7008,17 +7113,17 @@
         for _fq53 in ("Nat.multinomial","Finsupp.multinomial","List.multinomial"):
             if _fq53 not in _names53: errs.append(f"missing fq {_fq53}")
         if "multinomial" in _names53: errs.append("bare multinomial")
-        for need in ('id="view-bridge"',"assets/mathlib-bridge-v41.json.gz","DecompressionStream",
+        for need in ('id="view-bridge"',"assets/mathlib-bridge-v42.json.gz","DecompressionStream",
                      'data-view="bridge"',"Not audited by MATHNET","excluded from Established counts",
-                     "Tier I","assets/third-party-notices-v41.txt","assets/mathlib-bridge-v41.manifest.json",
+                     "Tier I","assets/third-party-notices-v42.txt","assets/mathlib-bridge-v42.manifest.json",
                      "Nominate for MATHNET full bar","View in Lean (pinned source)","documentation (online)",
-                     _REV53,"63","59"):
+                     _REV53,"87","94"):
             if need not in shell: errs.append(f"shell missing {need}")
         # segregation: Tier-I count never in Established hero/status text
-        if "5063" in shell or "5,063" in shell: errs.append("count segregation leak")
+        if "5087" in shell or "5,087" in shell: errs.append("count segregation leak")
         # 0 boot fetch: bridge fetch only inside load(), no preload/prefetch of bridge asset
         if any("mathlib-bridge" in t for t in re.findall(r'<link[^>]*rel="(?:preload|prefetch)"[^>]*>', shell)): errs.append("bridge preload")
-        if shell.count("mathlib-bridge-v41.json")>3: errs.append("bridge fetch sites")
+        if shell.count("mathlib-bridge-v42.json")>3: errs.append("bridge fetch sites")
         # R2 quarantine scan on bridge/notices/shell bridge section
         blob=json.dumps(asset)+nots
         for bad in ("8.7","NQE",'"proof_body"','"docstring"'):
@@ -7036,9 +7141,9 @@
         return errs
     try:
         import gzip as _gz53, copy as _cp53
-        _raw53=(_HERE/"assets"/"mathlib-bridge-v41.json").read_bytes()
-        _man53=json.loads((_HERE/"assets"/"mathlib-bridge-v41.manifest.json").read_text())
-        _gzpath53=_HERE/"assets"/"mathlib-bridge-v41.json.gz"
+        _raw53=(_HERE/"assets"/"mathlib-bridge-v42.json").read_bytes()
+        _man53=json.loads((_HERE/"assets"/"mathlib-bridge-v42.manifest.json").read_text())
+        _gzpath53=_HERE/"assets"/"mathlib-bridge-v42.json.gz"
         if not _gzpath53.exists():
             # Binary .gz cannot travel through the UTF-8 snapshot push;
             # materialise it deterministically (gzip level 9, mtime 0,
@@ -7051,7 +7156,7 @@
                 _gzpath53.write_bytes(_gen53)
         _gzraw53=_gzpath53.read_bytes()
         _asset53=json.loads(_raw53)
-        _not53=(_HERE/"assets"/"third-party-notices-v41.txt").read_text()
+        _not53=(_HERE/"assets"/"third-party-notices-v42.txt").read_text()
         r53_detail+=_r53(_asset53,html,_man53,_not53)[:6]
         if _man53.get("sha256")!=_hashlib19.sha256(_raw53).hexdigest(): r53_detail.append("manifest sha")
         if _man53.get("gzip_bytes")!=len(_gzraw53) or _man53.get("raw_bytes")!=len(_raw53): r53_detail.append("manifest sizes")
@@ -7074,7 +7179,7 @@
 const els={"bridge-q":{disabled:true,value:""},"bridge-list":{innerHTML:""},"bridge-status":{textContent:""}};
 global.document={readyState:"complete",getElementById:id=>els[id],addEventListener:()=>{}};
 global.window={addEventListener:()=>{}};global.location={hash:"#view=bridge"};
-const gz=fs.readFileSync(dir+"/mathlib-bridge-v41.json.gz"),plain=fs.readFileSync(dir+"/mathlib-bridge-v41.json");
+const gz=fs.readFileSync(dir+"/mathlib-bridge-v42.json.gz"),plain=fs.readFileSync(dir+"/mathlib-bridge-v42.json");
 global.fetch=u=>{if(u.endsWith(".gz")){const b=(mode==="gz")?gz:plain;
  return Promise.resolve({ok:true,body:new ReadableStream({start(c){c.enqueue(new Uint8Array(b));c.close();}})});}
  return Promise.resolve({ok:true,json:()=>Promise.resolve(JSON.parse(plain.toString()))});};
@@ -7088,7 +7193,7 @@
             with _tf53.TemporaryDirectory() as _td53:
                 _p53=Path(_td53); (_p53/"bridge-shipped.js").write_text(_scripts53[0])
                 (_p53/"stub.js").write_text(_stub53)
-                for _f53 in ("mathlib-bridge-v41.json","mathlib-bridge-v41.json.gz"):
+                for _f53 in ("mathlib-bridge-v42.json","mathlib-bridge-v42.json.gz"):
                     (_p53/_f53).write_bytes((_HERE/"assets"/_f53).read_bytes())
                 for _mode53 in ("gz","fallback"):
                     _r53x=_sp53.run(["node",str(_p53/"stub.js"),_mode53,str(_p53)],
```

## 4. Notices diff v41 -> v42 (verbatim, complete)
```diff
--- /home/hatch/workspace/commercial/mathnet/model/assets/third-party-notices-v41.txt	2026-12-19 09:03:27.430067788 +0000
+++ /home/hatch/workspace/commercial/mathnet/model/assets/third-party-notices-v42.txt	2026-12-21 03:15:35.962633048 +0000
@@ -1,4 +1,4 @@
-Third-Party Notices — MATHNET v41
+Third-Party Notices — MATHNET v42
 MATHNET original exposition (c) J. Riley. Outbound: Apache-2.0 tooling + CC-BY-4.0 original metadata/index.
 Tier I Mathlib Index: metadata only (fully-qualified name/kind/module/file/line/copyright+authors headers; docs/source URLs derived client-side), no proof bodies or documentation prose. SPDX allowlist for Tier I: Apache-2.0 only; every other licence is forbidden in the Tier I asset (gate R53, fail-closed). Every included file's header was verified at extraction: a Copyright line plus "Released under Apache 2.0 license as described in the file LICENSE."; files without that header are excluded and listed in the manifest.
 Modification notice (Apache-2.0 §4(b)): MATHNET modified Mathlib material as follows — declaration metadata was extracted, selected (5,000-entry slice), re-serialised as JSON/gzip and indexed for search; no proof bodies were altered or reproduced. Original copyright and authors headers are retained per entry.
```
Only the title line changes; Apache/Perseus/Joyce/4(b) body byte-identical. Pins: v41 274ff843eb3f3ee631f1574d36fe479a79ff9bcaa961999f8b055c5e25bb9444 -> v42 0116d7b0c3abba91e6e5e81ce1558ba3d8b4c7f44422de3825eb37d0cb1160a0.

## 5. Bridge manifest diff v41 -> v42 (verbatim, complete)
```diff
--- /home/hatch/workspace/commercial/mathnet/model/assets/mathlib-bridge-v41.manifest.json	2026-12-19 09:03:27.429762530 +0000
+++ /home/hatch/workspace/commercial/mathnet/model/assets/mathlib-bridge-v42.manifest.json	2026-12-21 03:15:41.129133665 +0000
@@ -1,8 +1,8 @@
 {
- "asset": "assets/mathlib-bridge-v41.json",
- "gzip_asset": "assets/mathlib-bridge-v41.json.gz",
+ "asset": "assets/mathlib-bridge-v42.json",
+ "gzip_asset": "assets/mathlib-bridge-v42.json.gz",
  "tier": "I",
- "label": "Indexed from Mathlib (commit fc4f59e) \u00b7 Not audited by MATHNET",
+ "label": "Indexed from Mathlib (commit fc4f59e) · Not audited by MATHNET",
  "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
  "count": 5000,
  "raw_bytes": 1746503,
```
Bridge JSON and .gz are byte-identical v41=v42 (json SHA f387e0403272d96147e16e1fcaaf7e55d9caf2486372fdc4f647d6cb83cf2cf8, gz SHA 81e03e09e32dece59e55f2bdc7673b8000b40ec67bc2c2ec72ab4599a59e59ee); manifest changes are asset rename + label encoding only.

## 6. gz handling
model/assets/mathlib-bridge-v42.json.gz 63770B SHA-256 81e03e09e32dece59e55f2bdc7673b8000b40ec67bc2c2ec72ab4599a59e59ee; gzip-decompress == raw bridge JSON byte-identical (verified this leg). It is a _BUILD_INPUTS entry and R53 checks gz roundtrip in CI, so it MUST push with the shell (binary path in manifest, part 1 with shell+assets). v41 manifest omitting .gz was the same hole; do not repeat. Deploy: ship beside shell under assets/ (runtime fetch + DecompressionStream, raw JSON fallback).
--- END B2-REM ---

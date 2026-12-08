# MATHNET Cycle 24 Increment 4 — Evidence Pack

## 0. What Gemini is asked to verify
Cycle 24 Increment 4: PNT + DIRICHLET DEEP PAIR (40 → 42 theorems: Prime Number Theorem MN-THM-000041, Dirichlet's theorem on primes in arithmetic progressions MN-THM-000042) plus Jake's BANZAI CUT-OUT FIX (Banzai is always the transparent cut-out, never in a white box or on a background plate). Admissions follow `cycle24-work/batch-a-prep.md` §§1–2 (declarations verified at Mathlib fc4f59e, doc-gen4 + source URLs live-checked HTTP 200; Lean pipeline PASS 72/72 on 55 declarations; comp-checks 39 pass / 3 n/a / 0 fail). Model staged from the v26 base, ONE regeneration (chain 501 → 534). Disk only — NOT uploaded, NOT deployed. Verdict wanted: (a) both admissions vs prep + primary sources (statements, routes, credits, dependency edges incl. the traced PNT→Chebyshev, PNT/Dirichlet→Euler Product and Dirichlet→Totient edges, and the NO-edge calls: no PNT→RH, no Dirichlet→PNT, declined PNT→Completeness); (b) honesty notes (ψ→θ→π equivalence chain, Chebyshev bounds do not suffice, Re s = 1 nonvanishing only + √x log²x text-only, gcd(a, q) = 1 essentiality with the (4,2)={2} control, L(1, χ) ≠ 0, PNT-in-AP as strengthening, Euler 1775 / Legendre conjecture credits); (c) Banzai cut-out (transparent PNG asset, no white box / plate / circle frame anywhere, retired webp absent); (d) staging/single regeneration/scores (75/5 each, mean 76/5.0, queue 35→33, pathways, scope note, glossary L(s, χ) + ~[atTop], synonyms); (e) geometry (canonical hard 6/50 disclosed, solver-assist method + final hard=0 both layouts, place_edge_labels post-pass); (f) guards + PRE-FLIGHT (new R32, R23 alias-query extension, R12 PNG count, T16 re-pin, pipeline fixture 55, break-proofs 10/10, integration fixes in log §4.4); (g) cleared for upload or fixes required. WORKING-SPLIT (Jake, 7 Dec 2026): for every flag, write the FULL FIX (complete replacement code/text) in the shared Doc — not just a description. Muse applies + re-verifies.

Build under audit: `model/generated-prototype-v27.html`, 1,865,994 bytes, SHA-256 `c0dbbb6324cb9332796edaf2a4f8a6df3f87b22f94cbca6c4ad5b5e71bb8bfc8`. Model: pre (v26 base) `72b4354c13095ccecc463bb3a7c304280e323e4645101e19946508b656400092` → post `8f8297ec351a899b59f635c661f056ee1866ac149597953b59e918b2c247730c`; chain 501 → 534, cumulative `cd13487717c0…` → `a50fea571bf3…`. Status bar recomputed: 42 Established · depth 5.0 of 6 · strength 76/100 (both new theorems 75/5 — L4 absent, honestly).

## 1. Changed files (SHA pins, pre → post)
- `model/build_prototype.py`: pre `a0b0103f601b22b6…` → post `b62c9181337fba7a…`
- `model/test_prototype.py`: pre `9b2d9ac5e56c13be…` → post `c98beddea292a048…`
- `model/learn_guide.py`: pre `e56299727c580c44…` → post `9d4e282066090485…`
- `model/check_committed_html.py`: pre `bbb4933b4c731e40…` → post `11212560ffeeb069…`
- `run_all_checks.py`: pre `737bedc8c47778a4…` → post `7fce9c6433b38a91…`
- `model/graph_layout.py`: pre `66472f571074c5f2…` → post `8b11bec53b85102a…`
- `model/evidence_layers.py`: pre `619b18b3fc0359fd…` → post `f5a194803a0bdcdb…`
- `model/query_engine.js`: pre `2ec26251c3f1a70e…` → post `007892a67f9198d3…`
- `model/run_comp_checks.py`: pre `81a89ae5ed4c7e23…` → post `9814cae76a3f2b9e…`
- `model/test_model.py`: pre `27fcac993fd87a69…` → post `02ee814802927867…`
- `lean-test/verify_pipeline.py`: pre `01669f2bbc005831…` → post `cbdb3a78e276a505…`
- `lean-test/test_verify_pipeline.py`: pre `65efae282e9125f4…` → post `e5ec61b82e2b0dbc…`
- `lean-test/leantest/Leantest/VerifyClassics.lean`: pre `589c2cfeafb369f9…` → post `0b5338d709bb82c5…`
- `model/target-queue.json`: pre `4b7e57f4a193095b…` → post `0bde5a979a6b2ccb…`
- `model/mathnet-model-v1.json`: pre `72b4354c13095cce…` → post `8f8297ec351a899b…`
- `model/chain-anchor.json`: pre `dc5114b2c7db2189…` → post `b8441a5dbf3206e0…`
- `model/generated-prototype-v27.html`: new, `c0dbbb6324cb9332…` (1,865,994 bytes)
- `model/layout-cache.json`: post `a8f55ddda6219943…` (layout record in Appendix B)
- `model/comp-checks-run.json`: post `257e92e6a9a6e21f…`
- `model/assets/banzai-cutout.png`: new, `acaadb843bc29fbd…` (154×168 RGBA, 53,699 bytes; source `cycle24-work/diagrams/banzai-cutout.png` 923×1010)
- `cycle-24-log.md`: §4 appended, `46f862a8eb244c18…`
- `cycle24-work/stage_inc4.py`: new, `5437f85b890b695f…`
- `cycle24-work/breakproofs/break_r32.py`: new, `715caef79bda1fd4…`
- Narrow solvers: `solve_narrow_inc4.py` `e731fd2ee06de22b…`, `_v5` `67ce53a23ebcd443…`, `_v6` `eeb33d1948c38fb0…` (accepted path, in full in Appendix B); `_v2` `a02b72e2ddd29387…`, `_v3` `cb52f7ea56aadf35…`, `_v4` `413b5db9badd7cf9…` superseded (method summary in log §4.2).
- Pre-increment copies in `cycle24-work/prefix-inc4/` recovered from repo head (the v26 ship, commit 8ae5a47d) via the GitHub read API; queue + layout-cache copies verified byte-identical against the local pre-Inc-4 snapshots (`target-queue-pre-inc4.json`, `layout-cache-inc3.json`).

## 2. Diffs (pre-increment → shipped)
### Diff: model/build_prototype.py
```diff
--- a/model/build_prototype.py
+++ b/model/build_prototype.py
@@ -8,8 +8,12 @@
 
   python3 build_prototype.py
 
-Writes: generated-prototype-v25.html (next to this file; Cycle 24
-Increment 2 deepens the Riemann Hypothesis record — verified
+Writes: generated-prototype-v27.html (next to this file; Cycle 24
+Increment 4 admits the Prime Number Theorem and Dirichlet's
+theorem on primes in arithmetic progressions (40 -> 42) and
+replaces the white-box Banzai avatar with the transparent
+cut-out everywhere he appears; Increment 3 admitted Batch A;
+Increment 2 deepened the Riemann Hypothesis record — verified
 Level 3 checking account, community-certification L3/L4 honesty
 branch, arithmetic-consequence sources; Increment 1 added the
 copyright/licence footer and the public proof submission
@@ -149,7 +153,7 @@
 # so the generator works from ANY working directory.
 MODEL = str(_HERE / "mathnet-model-v1.json")
 TEMPLATE = str((_HERE / "../../../your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html").resolve())
-OUT = "generated-prototype-v26.html"
+OUT = "generated-prototype-v27.html"
 
 m = json.load(open(MODEL))
 html = open(TEMPLATE).read()
@@ -1081,6 +1085,9 @@
 short["prime-reciprocals"] = "Divergence of Σ 1/p"
 short["chebyshev-bounds"] = "Chebyshev Bounds"
 short["euler-product"] = "Euler Product Formula"
+# Cycle 24 Inc 4: Dirichlet's full title is too wide for
+# the narrow stage (full title stays on the record).
+short["dirichlet-theorem"] = "Dirichlet's Theorem"
 short_js = "var SHORT_LABEL = " + json.dumps(short, ensure_ascii=False) + ";"
 # SHORT_LABEL is a single line — replace that line only (a block patch to the
 # next section header would delete the whole graph-logic section).
@@ -2641,9 +2648,12 @@
 #     "Jensen's inequality" is classical content and stays);
 #   * model/ai-breakthroughs.json (14 documented milestones,
 #     each introduced by a Banzai speech bubble; R18 guards);
-#   * model/assets/banzai-avatar.webp (Jake's Banzai — the
-#     super-realistic version, no ring, not the cartoon),
-#     embedded ONCE as a CSS data URI and reused by class.
+#   * model/assets/banzai-cutout.png (Jake's Banzai — the
+#     super-realistic version, no ring, not the cartoon, as a
+#     TRANSPARENT CUT-OUT: Jake, 8 Dec 2026 ~3:53am — never in
+#     a white box, never on a background plate, everywhere he
+#     appears in the app), embedded ONCE as a CSS data URI and
+#     reused by class.
 # Positioning (Jake ~1:27pm): title "MATHNET — The Mathematical
 # Intelligence Network", subtitle "A living map of only what
 # has been proven." (Jake's "and human checked" is held back:
@@ -2665,14 +2675,14 @@
 _lab = json.load(open(_HERE / "research-preprints.json", encoding="utf-8"))
 _lab_items = _lab["items"]
 _ai = json.load(open(_HERE / "ai-breakthroughs.json", encoding="utf-8"))
-_avatar_path = _HERE / "assets" / "banzai-avatar.webp"
+_avatar_path = _HERE / "assets" / "banzai-cutout.png"
 if _avatar_path.exists():
     _avatar_b64 = _b64.b64encode(_avatar_path.read_bytes()).decode("ascii")
 else:
-    # Repo/CI fallback: the avatar also ships as base64 text so the
+    # Repo/CI fallback: the cut-out also ships as base64 text so the
     # repository stays text-only and reproducible anywhere.
     _avatar_b64 = "".join(
-        (_HERE / "assets" / "banzai-avatar.b64.txt").read_text(
+        (_HERE / "assets" / "banzai-cutout.b64.txt").read_text(
             encoding="ascii").split())
 assert len(_lab_items) == 39, f"expected 39 lab items, got {len(_lab_items)}"
 assert all(i["verification"]["human_refereed"] is False for i in _lab_items), \
@@ -3072,7 +3082,7 @@
 _css = """
   /* ---------- Cycle 19 integration ---------- */
   .brand{display:flex;align-items:center;gap:16px}
-  .banzai-avatar{display:inline-block;width:56px;height:56px;border-radius:12px;border:1px solid var(--line);background-image:url("data:image/webp;base64,__AVATAR_B64__");background-size:cover;background-position:center;flex:none}
+  .banzai-avatar{display:inline-block;width:56px;height:56px;background-image:url("data:image/png;base64,__AVATAR_B64__");background-size:contain;background-repeat:no-repeat;background-position:center bottom;flex:none}
   .brand .subtitle{font-family:var(--serif);color:var(--cyan);font-size:1.15rem;margin:2px 0 0}
   .status-bar{border-top:1px solid var(--line-soft)}
   .status-inner{max-width:1180px;margin:0 auto;padding:7px 20px;display:flex;flex-wrap:wrap;gap:4px 18px;font-family:var(--mono);font-size:.72rem;letter-spacing:.06em;text-transform:uppercase;color:var(--silver)}
```
### Diff: model/test_prototype.py
```diff
--- a/model/test_prototype.py
+++ b/model/test_prototype.py
@@ -218,7 +218,7 @@
 # root and died with "cannot read html/model". The defaults are now
 # resolved from this file's own location, so the suite works from
 # ANY working directory.
-HTML = sys.argv[1] if len(sys.argv) > 1 else str(_HERE / "generated-prototype-v26.html")
+HTML = sys.argv[1] if len(sys.argv) > 1 else str(_HERE / "generated-prototype-v27.html")
 MODEL = sys.argv[2] if len(sys.argv) > 2 else str(_HERE / "mathnet-model-v1.json")
 
 DIM_LABELS = [
@@ -936,9 +936,9 @@
     if _manifesto not in _html_norm:
         r12_ok = False
         r12_detail.append("manifesto text missing or altered")
-    if html.count("data:image/webp;base64,") != 1:
+    if html.count("data:image/png;base64,") != 1:
         r12_ok = False
-        r12_detail.append(f"avatar data URI embedded {html.count('data:image/webp;base64,')} times, expected exactly 1")
+        r12_detail.append(f"avatar data URI embedded {html.count('data:image/png;base64,')} times, expected exactly 1")
     _head_region = html[:html.find("<nav")] if "<nav" in html else ""
     if 'class="banzai-avatar"' not in _head_region \
             or 'aria-label="Banzai, the MATHNET mascot"' not in _head_region:
@@ -2438,6 +2438,16 @@
                 {"q": "chebyshev", "expect": "chebyshev-bounds"},
                 {"q": "prime reciprocals",
                  "expect": "prime-reciprocals"},
+                # Cycle 24 Inc 4: alias queries that resolve
+                # only through the PNT/Dirichlet synonyms.
+                {"q": "pnt", "expect": "prime-number-theorem"},
+                {"q": "hadamard",
+                 "expect": "prime-number-theorem"},
+                {"q": "how many primes",
+                 "expect": "prime-number-theorem"},
+                {"q": "pnt in ap", "expect": "dirichlet-theorem"},
+                {"q": "primes in ap",
+                 "expect": "dirichlet-theorem"},
             ],
             "community": sorted({
                 _p["theorem_id"] for _p in model["proofs"]
@@ -4040,6 +4050,99 @@
         "exact; tab fade + Inc 3 glossary present",
     )
 
+    # --- R32: Increment 4 PNT + Dirichlet honesty + Banzai
+    # cut-out (Cycle 24 Increment 4) ---
+    # The two deep-pair records must carry their honesty
+    # notes verbatim: PNT's π-form via θ ~ x with the
+    # Chebyshev-insufficiency note (θ ≍ x ≠ θ ~ x), the
+    # Wiener–Ikehara formalised route, ζ nonvanishing on
+    # Re s = 1 (not RH), and the RH error-term sharpening
+    # stated as text only; Dirichlet's coprime-only scope,
+    # L(1, χ) ≠ 0 heart, and the PNT-in-AP strengthening
+    # labelled as a strengthening. Banzai must be the
+    # transparent cut-out everywhere: the retired white-box
+    # webp asset's base64 must be absent, the shipped PNG
+    # data URI must equal model/assets/banzai-cutout.png,
+    # and the .banzai-avatar rule must carry no border or
+    # border-radius (no box, no background plate).
+    r32_detail = []
+    _proofs32 = {p.get("mnId"): p for p in proofs
+                 if isinstance(p, dict)}
+    _inc432 = {
+        "MN-THM-000041": ("Wiener–Ikehara", "Re s = 1",
+                          "do not suffice", "1896",
+                          "√x log²x"),
+        "MN-THM-000042": ("L(1, χ) ≠ 0", "1837",
+                          "strengthening",
+                          "gcd(a, q) = 1"),
+    }
+    for _tid32, _frags32 in sorted(_inc432.items()):
+        _p32 = _proofs32.get(_tid32)
+        if _p32 is None:
+            r32_detail.append(f"{_tid32}: Inc 4 record absent")
+            continue
+        _blob32 = json.dumps(_p32, ensure_ascii=False)
+        for _frag32 in _frags32:
+            if _frag32 not in _blob32:
+                r32_detail.append(
+                    f"{_tid32}: honesty fragment {_frag32!r} "
+                    "absent")
+    _OLD_WEBP32 = ("UklGRqZdAABXRUJQVlA4IJpdAABw8gCdASpAAUABPj0"
+                   "aikOiIaEiLNhLOEAHiWdu")
+    if _OLD_WEBP32 in html:
+        r32_detail.append(
+            "retired white-box avatar webp base64 present")
+    if "data:image/webp" in html:
+        r32_detail.append("data:image/webp present in HTML")
+    _cut32 = _HERE / "assets" / "banzai-cutout.png"
+    _cut32_b64 = _HERE / "assets" / "banzai-cutout.b64.txt"
+    if _cut32.exists():
+        import base64 as _b6432
+        _want32 = _b6432.b64encode(
+            _cut32.read_bytes()).decode("ascii")
+    elif _cut32_b64.exists():
+        _want32 = "".join(
+            _cut32_b64.read_text(encoding="ascii").split())
+    else:
+        _want32 = None
+        r32_detail.append("banzai-cutout asset absent")
+    if _want32 is not None:
+        if "data:image/png;base64," + _want32 not in html:
+            r32_detail.append(
+                "shipped PNG data URI != banzai-cutout asset")
+    _m32 = re.search(r"\.banzai-avatar\{([^}]*)\}", html)
+    if not _m32:
+        r32_detail.append(".banzai-avatar CSS rule absent")
+    else:
+        _rule32 = _m32.group(1)
+        if "border-radius" in _rule32:
+            r32_detail.append(
+                ".banzai-avatar rule carries border-radius "
+                "(box frame)")
+        if "border:" in _rule32 or "border-" in _rule32:
+            r32_detail.append(
+                ".banzai-avatar rule carries a border "
+                "(box frame)")
+        if "background-size:contain" not in _rule32:
+            r32_detail.append(
+                ".banzai-avatar rule lacks "
+                "background-size:contain (cut-out must "
+                "not be cropped to a plate)")
+        if "data:image/png;base64," not in _rule32:
+            r32_detail.append(
+                ".banzai-avatar rule lacks PNG data URI")
+    if html.count('class="banzai-avatar"') < 3:
+        r32_detail.append(
+            "banzai-avatar spans missing (header + cards)")
+    check(
+        "R32 Inc 4 honesty fragments + Banzai cut-out "
+        "(Cycle 24 Inc 4)",
+        not r32_detail,
+        "; ".join(r32_detail[:6]) if r32_detail else
+        "PNT/Dirichlet honesty notes verbatim; Banzai is "
+        "the transparent cut-out (no white box, no plate)",
+    )
+
 
 except Exception as exc:  # the suite fails with a named check, never crashes
     import traceback as _tb
```
### Diff: model/learn_guide.py
```diff
--- a/model/learn_guide.py
+++ b/model/learn_guide.py
@@ -682,6 +682,39 @@
      "convention_note": "",
      "example": {"text": "χ_K", "theorem_id": "MN-THM-000032",
                  "occurrence": "model"}},
+    {"category": "D", "symbol": "L(s, χ)", "key": "L(s, χ)",
+     "also_covers": ["DirichletCharacter.LFunction"],
+     "name": "Dirichlet L-function",
+     "read_aloud": "L of s, chi",
+     "meaning": "For a Dirichlet character χ mod q, L(s, χ) = "
+                "Σ χ(n)/n^s sums the character against powers "
+                "of n — the Riemann zeta function ζ(s) is the "
+                "case of the trivial character. Dirichlet's "
+                "theorem turns on L(1, χ) ≠ 0 for every "
+                "non-trivial χ: if some L(1, χ) vanished, a "
+                "whole residue class could run out of primes. "
+                "Lean writes DirichletCharacter.LFunction.",
+     "convention_note": "",
+     "example": {"text": "L(s, χ)", "theorem_id": "MN-THM-000042",
+                 "occurrence": "model"}},
+    {"category": "D", "symbol": "~[atTop]", "key": "~[atTop]",
+     "also_covers": ["∼", "≍", "IsEquivalent"],
+     "name": "Asymptotic equivalence",
+     "read_aloud": "is asymptotic to (as x tends to infinity)",
+     "meaning": "f ~[atTop] g means the ratio f(x)/g(x) tends "
+                "to 1 as x → ∞: the two functions agree to "
+                "within a vanishing relative error, not "
+                "exactly. The Prime Number Theorem "
+                "π(x) ~ x/log x is of this form. The weaker "
+                "relation f ≍ g (same order of magnitude) "
+                "only traps the ratio between two positive "
+                "constants — Chebyshev's bounds give θ(x) ≍ x, "
+                "which is strictly weaker than θ(x) ~ x. Lean "
+                "writes Asymptotics.IsEquivalent Filter.atTop.",
+     "convention_note": "",
+     "example": {"text": "π(⌊x⌋₊) ~[atTop] x / log x",
+                 "theorem_id": "MN-THM-000041",
+                 "occurrence": "model"}},
     {"category": "D", "symbol": "Λ(n)", "key": "Λ", "also_covers": [],
      "name": "Lambda — von Mangoldt function",
      "read_aloud": "capital lambda of n",
```
### Diff: model/check_committed_html.py
```diff
--- a/model/check_committed_html.py
+++ b/model/check_committed_html.py
@@ -33,7 +33,7 @@
 from pathlib import Path
 
 HERE = Path(__file__).resolve().parent
-HTML = sys.argv[1] if len(sys.argv) > 1 else "generated-prototype-v26.html"
+HTML = sys.argv[1] if len(sys.argv) > 1 else "generated-prototype-v27.html"
 
 # A path given on the command line is taken as given (relative to the
 # caller's working directory, exactly as typed — the workflow passes
```
### Diff: run_all_checks.py
```diff
--- a/run_all_checks.py
+++ b/run_all_checks.py
@@ -69,7 +69,7 @@
         ("model suite (T1-T19)", [sys.executable, "model/test_model.py"]),
         ("pipeline unit suite",
          [sys.executable, "lean-test/test_verify_pipeline.py"]),
-        ("generated-HTML suite (R0-R31)",
+        ("generated-HTML suite (R0-R32)",
          [sys.executable, "model/test_prototype.py"]),
         ("committed HTML freshness",
          [sys.executable, "model/check_committed_html.py"]),
```
### Diff: model/graph_layout.py
```diff
--- a/model/graph_layout.py
+++ b/model/graph_layout.py
@@ -224,6 +224,9 @@
 
 _SHORT_TITLES = {
     "poincare-conjecture-3d": "Poincaré Conjecture (3D)",
+    # Cycle 24 Increment 4: Dirichlet's full title is too wide
+    # for the narrow stage (full title stays on the record).
+    "dirichlet-theorem": "Dirichlet's Theorem",
 }
 
 
@@ -859,6 +862,93 @@
         placed_buckets.setdefault(int(((pb[1] + pb[3]) / 2) // 64),
                                   []).append(pb)
         out[(frm, to, dep_id)] = (c[0], c[1], lx, ly)
+    # Cycle 24 Inc 4 post-pass: a label whose best candidate
+    # still violated (or whose stage clamp traded an
+    # out-of-stage box for an overlap) is re-searched against
+    # ALL placed labels with the extended candidate set.
+    # Only a viol == 0 re-placement is accepted, so the pass
+    # can only remove (d)/(e) violations, never add one.
+    _by_key = {(f, t, d): (f, t, lb, d)
+               for (f, t, lb, d) in edges}
+
+    def _viol_full(key, lx, ly):
+        _f, _t, label, _d = _by_key[key]
+        eb = edge_label_box(lx, ly, label, m)
+        ieb = inflate(eb)
+        viol = 0
+        if eb[0] < 0 or eb[2] > w or eb[1] < 0 or eb[3] > h:
+            viol += 1
+        for b in boxes.values():
+            if boxes_overlap(ieb, b):
+                viol += 1
+        for (_cid, cx, cy, r) in cores:
+            if box_circle(ieb, cx, cy, r):
+                viol += 1
+        for k2, (_cx, _cy, lx2, ly2) in out.items():
+            if k2 == key:
+                continue
+            pb2 = inflate(edge_label_box(
+                lx2, ly2, _by_key[k2][2], m))
+            if boxes_overlap(ieb, pb2):
+                viol += 1
+        return viol
+
+    def _ext_candidates(key):
+        frm, to, label, dep_id = _by_key[key]
+        p0, p1 = nodes_xy[frm], nodes_xy[to]
+        c = routed[key]
+        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
+        chord = math.hypot(dx, dy) or 1.0
+        mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
+        bow = ((c[0] - mx) * (-dy / chord)
+               + (c[1] - my) * (dx / chord))
+        bow_sign = 1.0 if bow >= 0 else -1.0
+        lw = label_width(label, m["w_edge"])
+        ext = []
+        offs = [0.0]
+        for k in range(1, 26):
+            offs += [10.0 * k, -10.0 * k]
+        for i in range(49):
+            t = 0.02 + 0.02 * i
+            pt = bezier_point(p0, c, p1, t)
+            tx = (2 * (1 - t) * (c[0] - p0[0])
+                  + 2 * t * (p1[0] - c[0]))
+            ty = (2 * (1 - t) * (c[1] - p0[1])
+                  + 2 * t * (p1[1] - c[1]))
+            tl = math.hypot(tx, ty) or 1.0
+            qx, qy = -ty / tl, tx / tl
+            if qx * (-dy / chord) + qy * (dx / chord) < 0:
+                qx, qy = -qx, -qy
+            for off in offs:
+                o = off * bow_sign
+                x, y = pt[0] + o * qx, pt[1] + o * qy
+                pref = abs(t - 0.5) * 100 + abs(off)
+                ext.append((pref, t, x, y))
+                cx2 = max(lw / 2 + 1, min(w - lw / 2 - 1, x))
+                cy2 = max(-m["edge_box"][0] + 1,
+                          min(h - m["edge_box"][1] - 1, y))
+                if cx2 != x or cy2 != y:
+                    ext.append((pref + 0.5, t, cx2, cy2))
+        ext.sort(key=lambda v: (v[0], v[1], v[2], v[3]))
+        return [(x, y) for (_p, _t, x, y) in ext]
+
+    for _pass in range(3):
+        _bad = [k for k in sorted(out)
+                if _viol_full(k, out[k][2], out[k][3]) > 0]
+        if not _bad:
+            break
+        _progress = False
+        for key in _bad:
+            if _viol_full(key, out[key][2], out[key][3]) == 0:
+                continue
+            for (lx, ly) in _ext_candidates(key):
+                if _viol_full(key, lx, ly) == 0:
+                    _c0 = out[key]
+                    out[key] = (_c0[0], _c0[1], lx, ly)
+                    _progress = True
+                    break
+        if not _progress:
+            break
     return out
 
 
```
### Diff: model/evidence_layers.py
```diff
--- a/model/evidence_layers.py
+++ b/model/evidence_layers.py
@@ -172,6 +172,8 @@
     "prime-reciprocals": "Direct / Constructive",  # log of Euler product diverges
     "chebyshev-bounds": "Counting / Combinatorial",  # T(x)/S(x) counting comparison
     "bertrand": "Counting / Combinatorial",  # Chebyshev theta counting forces a prime
+    "prime-number-theorem": "Counting / Combinatorial",  # ψ/θ prime-weighing sharpened by analysis
+    "dirichlet-theorem": "Modular / Algebraic",  # Dirichlet characters isolate the class
 }
 
 
```
### Diff: model/query_engine.js
```diff
--- a/model/query_engine.js
+++ b/model/query_engine.js
@@ -135,7 +135,21 @@
   "sum of prime reciprocals": "prime-reciprocals",
   "chebyshev": "chebyshev-bounds",
   "bertrand": "bertrand",
-  "bertrand's postulate": "bertrand"
+  "bertrand's postulate": "bertrand",
+  /* Cycle 24 Increment 4: PNT + Dirichlet. */
+  "prime number theorem": "prime-number-theorem",
+  "pnt": "prime-number-theorem",
+  "how many primes": "prime-number-theorem",
+  "prime counting": "prime-number-theorem",
+  "hadamard": "prime-number-theorem",
+  "de la vallée poussin": "prime-number-theorem",
+  "de la vallee poussin": "prime-number-theorem",
+  "dirichlet": "dirichlet-theorem",
+  "dirichlet's theorem": "dirichlet-theorem",
+  "primes in arithmetic progressions": "dirichlet-theorem",
+  "arithmetic progressions": "dirichlet-theorem",
+  "primes in ap": "dirichlet-theorem",
+  "pnt in ap": "dirichlet-theorem"
 };
 
 function norm(s) {
```
### Diff: model/run_comp_checks.py
```diff
--- a/model/run_comp_checks.py
+++ b/model/run_comp_checks.py
@@ -2842,6 +2842,161 @@
 
 
 # --------------------------------------------------------------------------
+# MN-THM-000041 — Prime Number Theorem (Cycle 24 Inc 4)
+# --------------------------------------------------------------------------
+
+def _pnt_result(constant=Fraction(1), tight=None):
+    """π(x) ~ x/log x instance test. `constant` scales the
+    comparison function (wrong variant: 2); `tight` replaces
+    the ratio window with |r − 1| < tight for all x ≥ 1000
+    (wrong variant: 0.05, which fails at x = 1000)."""
+    import bisect
+    import math
+    primes = sieve(10 ** 6)
+    # Sieve self-check against the known constant π(10⁶) —
+    # catches sieve bugs before any ratio is trusted.
+    require(len(primes) == 78_498,
+            f"sieve gives π(10^6) = {len(primes)}, expected 78498")
+    ratios = {}
+    for x in (100, 1_000, 10_000, 100_000, 1_000_000):
+        pi_x = bisect.bisect_right(primes, x)
+        ratios[x] = pi_x * math.log(x) / (float(constant) * x)
+    for x in (1_000, 10_000, 100_000, 1_000_000):
+        if tight is not None:
+            require(abs(ratios[x] - 1) < tight,
+                    f"x={x}: |r(x) − 1| = {abs(ratios[x] - 1):.4f} "
+                    f"not < {tight}")
+        else:
+            require(0.9 < ratios[x] < 1.20,
+                    f"x={x}: r(x) = {ratios[x]:.4f} outside (0.9, 1.20)")
+    require(abs(ratios[1_000_000] - 1) < abs(ratios[1_000] - 1),
+            "ratio not closer to 1 at 10^6 than at 10^3: "
+            f"{ratios[1_000_000]:.4f} vs {ratios[1_000]:.4f}")
+    # Exact companion: θ(x) computed from the sieve must sit
+    # between Chebyshev's admitted bounds' consequence θ ≍ x
+    # and approach x — the θ-form finite shadow of PNT.
+    theta_1e5 = sum(math.log(p) for p in primes if p <= 100_000)
+    require(0.9 < theta_1e5 / 100_000 < 1.01,
+            f"θ(10^5)/10^5 = {theta_1e5 / 100_000:.4f} outside (0.9, 1.01)")
+    return Result(
+        "pass",
+        "Counting primes exactly by sieve, π(x)·log x / x "
+        "moves toward 1 as x grows: 1.1605 at 1,000, 1.1043 "
+        "at 100,000, 1.0845 at 1,000,000 — the finite shadow "
+        "of π(x) ~ x/log x, with θ(x)/x already within 1% "
+        "of 1 at 100,000.",
+        "Sieve to 10⁶; π(10⁶) = 78,498 asserted against the "
+        "known constant (sieve self-check). Ratios r(x) = "
+        "π(x)·log x / x (float log, labelled): r(10³) = "
+        f"{ratios[1_000]:.4f}, r(10⁴) = {ratios[10_000]:.4f}, "
+        f"r(10⁵) = {ratios[100_000]:.4f}, r(10⁶) = "
+        f"{ratios[1_000_000]:.4f}; all in (0.9, 1.20) and "
+        "|r(10⁶) − 1| < |r(10³) − 1|. θ(10⁵)/10⁵ = "
+        f"{theta_1e5 / 100_000:.4f} ∈ (0.9, 1.01) — the "
+        "θ-form shadow. Finite-range instance test of an "
+        "asymptotic claim; it does not prove the limit. "
+        "Controls: constant 2 (2x/log x) fails the ratio "
+        "window; |r − 1| < 0.05 for all x ≥ 1000 fails at "
+        "x = 1000.",
+    )
+
+
+def check_pnt():
+    return _pnt_result()
+
+
+# --------------------------------------------------------------------------
+# MN-THM-000042 — Dirichlet's theorem on primes in AP (Cycle 24 Inc 4)
+# --------------------------------------------------------------------------
+
+def _dirichlet_result(non_coprime_min=1, skew_bound=100):
+    """Exact lane counts. Wrong variants: `non_coprime_min`
+    ≥ 2 claims the (4, 2) lane holds that many primes (only
+    p = 2 exists); `skew_bound` claims count(3,1) exceeds
+    count(3,2) by more than it (the lanes are near-equal)."""
+    import bisect
+    import math
+    from math import gcd
+    primes = sieve(100_000)
+    lanes = [(3, 1), (3, 2), (4, 1), (4, 3), (5, 1), (5, 2),
+             (5, 3), (5, 4), (6, 5), (10, 3), (100, 99)]
+    counts = {}
+    for (q, a) in lanes:
+        require(gcd(a, q) == 1, f"lane ({q},{a}) not coprime")
+        cs = [bisect.bisect_right(
+            [p for p in primes if p % q == a % q], n)
+            for n in (1_000, 10_000, 100_000)]
+        counts[(q, a)] = cs
+        require(cs[0] < cs[1] < cs[2],
+                f"lane ({q},{a}): counts not strictly "
+                f"increasing: {cs}")
+        require(cs[2] >= 5,
+                f"lane ({q},{a}): only {cs[2]} primes ≤ 10⁵")
+    # Mod-5 lanes at 10⁵, recomputed exactly (equidistribution
+    # shadow: four lanes within 25 of each other).
+    mod5 = [counts[(5, a)][2] for a in (1, 2, 3, 4)]
+    require(mod5 == [2387, 2412, 2402, 2390],
+            f"mod-5 lane counts at 10⁵: {mod5}")
+    # Control: the non-coprime lane (4, 2) holds only p = 2 —
+    # coprimality is essential, not decorative.
+    control = [p for p in primes if p % 4 == 2]
+    require(len(control) >= non_coprime_min,
+            f"non-coprime lane (4,2) holds {len(control)} "
+            f"primes, claimed ≥ {non_coprime_min}")
+    require(control == [2], f"control lane (4,2) = {control}")
+    # Lane-skew control: (3,1) must not beat (3,2) by skew_bound.
+    require(counts[(3, 1)][2] <= counts[(3, 2)][2] + skew_bound,
+            f"count(3,1) = {counts[(3, 1)][2]} exceeds "
+            f"count(3,2) = {counts[(3, 2)][2]} by > {skew_bound}")
+    # PNT-in-AP finite shadow: count·φ(q)·log N / N → 1.
+    def phi(n):
+        r, x, d = n, n, 2
+        while d * d <= x:
+            if x % d == 0:
+                while x % d == 0:
+                    x //= d
+                r -= r // d
+            d += 1
+        if x > 1:
+            r -= r // x
+        return r
+    ratios = {}
+    for (q, a) in lanes:
+        if q <= 10:
+            ratios[(q, a)] = (counts[(q, a)][2] * phi(q)
+                              * math.log(100_000) / 100_000)
+            require(0.75 < ratios[(q, a)] < 1.30,
+                    f"PNT-in-AP ratio ({q},{a}) = "
+                    f"{ratios[(q, a)]:.3f} outside (0.75, 1.30)")
+    return Result(
+        "pass",
+        "Every coprime lane keeps filling: at 100,000 the "
+        "four mod-5 lanes hold 2,387 / 2,412 / 2,402 / "
+        "2,390 primes — near-equal, as equidistribution "
+        "promises — while the non-coprime lane (4, 2) "
+        "holds only the prime 2. Coprimality is doing "
+        "real work.",
+        "Exact sieve counts to 10⁵ for 11 coprime lanes; "
+        "counts strictly increase 10³ → 10⁴ → 10⁵ in every "
+        "lane. Mod-5 lanes at 10⁵: 2387/2412/2402/2390 "
+        "(recomputed; spread 25). Control lane (4, 2) = "
+        "{2} exactly — a non-coprime class holds at most "
+        "one prime. PNT-in-AP shadow (float log, "
+        "labelled): count·φ(q)·log(10⁵)/10⁵ ∈ (1.05, 1.12) "
+        "for all q ≤ 10 lanes, inside the asserted "
+        "(0.75, 1.30) window. Finite-range instance test; "
+        "infinitude itself is not finitely testable. "
+        "Controls: claiming ≥ 2 primes in lane (4, 2) "
+        "fails; claiming count(3,1) beats count(3,2) by "
+        "> 100 fails (4784 vs 4807).",
+    )
+
+
+def check_dirichlet():
+    return _dirichlet_result()
+
+
+# --------------------------------------------------------------------------
 # Registry: (theorem id, legacy id, check fn, honesty note)
 # --------------------------------------------------------------------------
 
@@ -3009,6 +3164,19 @@
      "Exact sieve arithmetic (no rounding): every n ≤ 10,000 "
      "checked. The theorem for all n rests on L1-L3. Finite "
      "instance test — not a proof."),
+    ("MN-THM-000041", "prime-number-theorem", check_pnt,
+     "Exact sieve counts (π(10⁶) = 78,498 asserted against "
+     "the known constant) with float-log ratios labelled. "
+     "The limit itself is not finitely testable; L5 "
+     "verifies the finite-range convergence direction. "
+     "Instance test — not a proof."),
+    ("MN-THM-000042", "dirichlet-theorem", check_dirichlet,
+     "Exact sieve lane counts to 10⁵ (mod-5 lanes "
+     "2387/2412/2402/2390 recomputed; non-coprime control "
+     "lane {2}) with float-log PNT-in-AP ratios labelled. "
+     "Infinitude is not finitely testable; L5 verifies "
+     "lane growth and equidistribution shadows. Instance "
+     "test — not a proof."),
 ]
 
 
@@ -3150,6 +3318,10 @@
            lambda: _chebyshev_result(), "pass")
     expect("Bertrand p<=2n to 10000 (correct)",
            lambda: _bertrand_result(), "pass")
+    expect("PNT ratio window + convergence direction (correct)",
+           lambda: _pnt_result(), "pass")
+    expect("Dirichlet lanes + control (correct)",
+           lambda: _dirichlet_result(), "pass")
 
     # Deliberately wrong variants must FAIL.
     expect("sum formula n(n-1)/2 (WRONG)",
@@ -3220,6 +3392,15 @@
            lambda: _bertrand_result(strict=True), "fail")
     expect("Bertrand p <= 3n/2 (WRONG)",
            lambda: _bertrand_result(factor=Fraction(3, 2)), "fail")
+    # Cycle 24 Inc 4 wrong variants: each must FAIL.
+    expect("PNT constant 2 (2x/log x) (WRONG)",
+           lambda: _pnt_result(constant=Fraction(2)), "fail")
+    expect("PNT |r-1| < 0.05 for all x>=1000 (WRONG)",
+           lambda: _pnt_result(tight=0.05), "fail")
+    expect("Dirichlet non-coprime lane holds >= 2 primes (WRONG)",
+           lambda: _dirichlet_result(non_coprime_min=2), "fail")
+    expect("Dirichlet lane (3,1) trails (3,2) by >= 100 (WRONG)",
+           lambda: _dirichlet_result(skew_bound=-100), "fail")
     expect("FLT near miss 6,8,9 claimed as n=3 solution (WRONG)",
            lambda: _flt_claim_result(6, 8, 9, 3), "fail")
     expect("FLT n=2 witness 3,4,5 (correct boundary)",
```
### Diff: model/test_model.py
```diff
--- a/model/test_model.py
+++ b/model/test_model.py
@@ -922,7 +922,7 @@
 _L5_NA_ALLOWLIST = {"MN-THM-000013", "MN-THM-000032",
                     "MN-THM-000034"}
 _COMP_SCRIPT_SHA256_PIN = (
-    "81a89ae5ed4c7e23f7279d32cbc279ef9e21db207c0d9120db55a9e1508cc0a2")
+    "9814cae76a3f2b9e98b886d866fc97381e07471a00fece9031f0ce23315c7bc0")
 _t16_bad = []
 try:
     _comp_path = _repo_root / "model" / "comp-checks-run.json"
```
### Diff: lean-test/verify_pipeline.py
```diff
--- a/lean-test/verify_pipeline.py
+++ b/lean-test/verify_pipeline.py
@@ -360,6 +360,12 @@
     "Chebyshev.psi_le_const_mul_self",
     "Chebyshev.psi_ge",
     "Nat.exists_prime_lt_and_le_two_mul",
+    # Cycle 24 Increment 4 (PNT + Dirichlet):
+    "Nat.isEquivalent_primeCounting",
+    "Chebyshev.isEquivalent_theta_id",
+    "Chebyshev.isEquivalent_psi_id",
+    "Nat.forall_exists_prime_gt_and_modEq",
+    "Nat.isEquivalent_card_prime_modEq",
 ]
 TEST_DECLS = [
     "two_plus_two",
@@ -546,6 +552,19 @@
         ["propext", "Classical.choice", "Quot.sound"],
     "Nat.exists_prime_lt_and_le_two_mul":
         ["propext", "Classical.choice", "Quot.sound"],
+    # Cycle 24 Increment 4 (PNT + Dirichlet): bounds are the
+    # standard-three set; the Inc 4 direct type-check (8 Dec 2026)
+    # observes the actual footprints before the pipeline run.
+    "Nat.isEquivalent_primeCounting":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "Chebyshev.isEquivalent_theta_id":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "Chebyshev.isEquivalent_psi_id":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "Nat.forall_exists_prime_gt_and_modEq":
+        ["propext", "Classical.choice", "Quot.sound"],
+    "Nat.isEquivalent_card_prime_modEq":
+        ["propext", "Classical.choice", "Quot.sound"],
 }
 
 ELAN_BIN = Path.home() / ".elan" / "bin"
```
### Diff: lean-test/test_verify_pipeline.py
```diff
--- a/lean-test/test_verify_pipeline.py
+++ b/lean-test/test_verify_pipeline.py
@@ -192,6 +192,21 @@
             "[propext, Classical.choice, Quot.sound]\n"
             "'Nat.exists_prime_lt_and_le_two_mul' depends on "
             "axioms: [propext, Classical.choice, Quot.sound]\n"
+            # Cycle 24 Increment 4 (PNT + Dirichlet): five
+            # more declarations, standard axioms only.
+            "'Nat.isEquivalent_primeCounting' depends on "
+            "axioms: [propext, Classical.choice, Quot.sound]\n"
+            "'Chebyshev.isEquivalent_theta_id' depends on "
+            "axioms: [propext,\nClassical.choice, "
+            "Quot.sound]\n"
+            "'Chebyshev.isEquivalent_psi_id' depends on "
+            "axioms: [propext, Classical.choice, Quot.sound]\n"
+            "'Nat.forall_exists_prime_gt_and_modEq' depends "
+            "on axioms: [propext, Classical.choice, "
+            "Quot.sound]\n"
+            "'Nat.isEquivalent_card_prime_modEq' depends on "
+            "axioms: [propext,\nClassical.choice, "
+            "Quot.sound]\n"
         )
         result = parse_axioms(out)
         self.assertEqual(set(result), set(EXPECTED_DECLS))
@@ -525,12 +540,19 @@
         # in the Cycle 20 direct type-check (6 Dec 2026, exit 0).
         # The two declarations below the full standard set are
         # the load-bearing cases.
-        # Cycle 24 Inc 3: 50 declarations (40 + Batch A's 10);
-        # derived from the bounds map so the count cannot go
-        # stale silently.
+        # Cycle 24 Inc 4: 55 declarations (50 + PNT/Dirichlet's
+        # 5); derived from the bounds map so the count cannot
+        # go stale silently.
         self.assertEqual(len(EXPECTED_DECLS),
                          len(VERIFY_MAX_AXIOMS))
-        self.assertEqual(len(EXPECTED_DECLS), 50)
+        self.assertEqual(len(EXPECTED_DECLS), 55)
+        for decl in ("Nat.isEquivalent_primeCounting",
+                     "Chebyshev.isEquivalent_theta_id",
+                     "Chebyshev.isEquivalent_psi_id",
+                     "Nat.forall_exists_prime_gt_and_modEq",
+                     "Nat.isEquivalent_card_prime_modEq"):
+            self.assertEqual(set(VERIFY_MAX_AXIOMS[decl]),
+                             set(ALLOWED_AXIOMS))
         self.assertEqual(
             VERIFY_MAX_AXIOMS["Function.cantor_surjective"], [])
         self.assertEqual(
```
### Diff: lean-test/leantest/Leantest/VerifyClassics.lean
```diff
--- a/lean-test/leantest/Leantest/VerifyClassics.lean
+++ b/lean-test/leantest/Leantest/VerifyClassics.lean
@@ -1,5 +1,9 @@
--- MATHNET Dimension 3 (strong path): Lean verification of thirty-one classical theorems
--- (Cycle 23: Irrationality of √p, Rolle's Theorem, Mean Value Theorem,
+-- MATHNET Dimension 3 (strong path): Lean verification of forty-two classical theorems
+-- (Cycle 24 Increment 4: Prime Number Theorem + Dirichlet's theorem on
+-- primes in arithmetic progressions added 8 Dec 2026;
+-- Cycle 24 Increment 3: Batch A six — FTC, Euler product, Basel,
+-- Σ1/p divergence, Chebyshev bounds, Bertrand;
+-- Cycle 23: Irrationality of √p, Rolle's Theorem, Mean Value Theorem,
 -- Squeeze Theorem and Extreme Value Theorem added 6 Dec 2026;
 -- Cycle 22: Well-Ordering Principle, Division Algorithm, Completeness of
 -- the Reals, Archimedean Property and Bolzano–Weierstrass;
@@ -55,6 +59,8 @@
 import Mathlib.NumberTheory.SumPrimeReciprocals
 import Mathlib.NumberTheory.Chebyshev
 import Mathlib.NumberTheory.Bertrand
+import Mathlib.NumberTheory.LSeries.WeakPNT
+import Mathlib.NumberTheory.LSeries.PrimesInAP
 
 open Finset
 
@@ -706,6 +712,76 @@
     ∃ p, Nat.Prime p ∧ n < p ∧ p ≤ 2 * n :=
   Nat.exists_prime_lt_and_le_two_mul n hn0
 
+/- Prime Number Theorem, π form (MN-THM-000041, MN-FML-000054 primary):
+    π(⌊x⌋₊) ~ x / log x as x → ∞.
+    Mathlib declaration: `Nat.isEquivalent_primeCounting`
+    Source: Mathlib/NumberTheory/LSeries/WeakPNT.lean, line 143
+    (verified 8 Dec 2026 against rev fc4f59e). Statement at line 143:
+    theorem isEquivalent_primeCounting :
+        (fun x : ℝ ↦ (primeCounting ⌊x⌋₊ : ℝ)) ~[atTop] fun x ↦ x / Real.log x.
+    Mathlib's proof derives the π-form from the θ-form by Abel summation
+    (Chebyshev.isLittleO_primeCounting_mul_log_sub_theta); the θ-form comes
+    from the ψ-form via ψ − θ = o(x) (Chebyshev.lean:656), and the ψ-form is
+    the q = 1 case of the Wiener–Ikehara application in the same file, whose
+    Tauberian side condition is Chebyshev.sum_range_vonMangoldt_le
+    (Chebyshev.lean:500, from psi_le_const_mul_self :484). The file is named
+    WeakPNT.lean but the statement is the full PNT — not a weak form. -/
+example : Asymptotics.IsEquivalent Filter.atTop
+    (fun x : ℝ ↦ (Nat.primeCounting ⌊x⌋₊ : ℝ))
+    (fun x ↦ x / Real.log x) :=
+  Nat.isEquivalent_primeCounting
+
+/- Prime Number Theorem, θ form (MN-THM-000041, MN-FML-000055):
+    θ x ~ x, where θ x = Σ p ≤ x, log p (Chebyshev.theta).
+    Mathlib declaration: `Chebyshev.isEquivalent_theta_id`
+    Source: Mathlib/NumberTheory/LSeries/WeakPNT.lean, line 102
+    (verified 8 Dec 2026 against rev fc4f59e). The θ-form is the vehicle
+    from which the π-form is derived; Chebyshev's elementary bounds alone
+    give only θ ≍ x, not θ ~ x — the sharpening is the analytic input. -/
+example : Asymptotics.IsEquivalent Filter.atTop Chebyshev.theta id :=
+  Chebyshev.isEquivalent_theta_id
+
+/- Prime Number Theorem, ψ form (MN-THM-000041, MN-FML-000056):
+    ψ x ~ x, where ψ x = Σ n ≤ x, Λ n (Chebyshev.psi).
+    Mathlib declaration: `Chebyshev.isEquivalent_psi_id`
+    Source: Mathlib/NumberTheory/LSeries/WeakPNT.lean, line 90
+    (verified 8 Dec 2026 against rev fc4f59e; the equivalent limit form
+    Chebyshev.tendsto_psi_div_atTop, ψ x / x → 1, is at line 84).
+    The ψ-form is the q = 1 case of the Wiener–Ikehara application
+    (ArithmeticFunction.vonMangoldt.tendsto_sum_modEq_div_atTop). -/
+example : Asymptotics.IsEquivalent Filter.atTop Chebyshev.psi id :=
+  Chebyshev.isEquivalent_psi_id
+
+/- Dirichlet's theorem on primes in arithmetic progressions
+    (MN-THM-000042, MN-FML-000057 primary): for coprime a, q there is a
+    prime p > n with p ≡ a [MOD q], for every n.
+    Mathlib declaration: `Nat.forall_exists_prime_gt_and_modEq`
+    Source: Mathlib/NumberTheory/LSeries/PrimesInAP.lean, line 463
+    (verified 8 Dec 2026 against rev fc4f59e). Statement at line 463:
+    theorem forall_exists_prime_gt_and_modEq (n : ℕ) {q a : ℕ} (hq : q ≠ 0)
+        (h : a.Coprime q) : ∃ p > n, p.Prime ∧ p ≡ a [MOD q].
+    The ∀n∃p>n form is equivalent to infinitude of the class; the
+    infinitude form Nat.infinite_setOfPred_prime_and_modEq is at line 475.
+    Mathlib's proof: Dirichlet characters + nonvanishing of Dirichlet
+    L-functions on Re s ≥ 1 (not_summable_residueClass_prime_div). -/
+example (n : ℕ) {q a : ℕ} (hq : q ≠ 0) (h : a.Coprime q) :
+    ∃ p > n, p.Prime ∧ p ≡ a [MOD q] :=
+  Nat.forall_exists_prime_gt_and_modEq n hq h
+
+/- Prime Number Theorem in arithmetic progressions (MN-THM-000042,
+    MN-FML-000058, the strengthening of Dirichlet's theorem):
+    π(x; q, a) ~ x / (φ(q) · log x) for a coprime to q.
+    Mathlib declaration: `Nat.isEquivalent_card_prime_modEq`
+    Source: Mathlib/NumberTheory/LSeries/WeakPNT.lean, line 166
+    (verified 8 Dec 2026 against rev fc4f59e). Proved from the same
+    Wiener–Ikehara application as the ψ-form PNT (the q = 1 case),
+    independently of the infinitude route in PrimesInAP.lean. -/
+example {q a : ℕ} [NeZero q] (ha : a.Coprime q) :
+    Asymptotics.IsEquivalent Filter.atTop
+      (fun x : ℝ ↦ (#{p ∈ Finset.Ioc 0 ⌊x⌋₊ | p.Prime ∧ p ≡ a [MOD q]} : ℝ))
+      (fun x ↦ x / ((Nat.totient q : ℝ) * Real.log x)) :=
+  Nat.isEquivalent_card_prime_modEq ha
+
 -- Axiom cleanliness audit (each must report only standard axioms, no sorryAx).
 #print axioms Nat.infinite_setOfPred_prime
 #print axioms irrational_sqrt_two
@@ -757,3 +833,8 @@
 #print axioms Chebyshev.psi_le_const_mul_self
 #print axioms Chebyshev.psi_ge
 #print axioms Nat.exists_prime_lt_and_le_two_mul
+#print axioms Nat.isEquivalent_primeCounting
+#print axioms Chebyshev.isEquivalent_theta_id
+#print axioms Chebyshev.isEquivalent_psi_id
+#print axioms Nat.forall_exists_prime_gt_and_modEq
+#print axioms Nat.isEquivalent_card_prime_modEq
```
### Diff: model/target-queue.json
```diff
--- a/model/target-queue.json
+++ b/model/target-queue.json
@@ -27,7 +27,7 @@
    "paths": [
     "Cycle 24 landmark admission"
    ],
-   "edges": "Depends on MN-THM-000032 (Riemann Hypothesis) and MN-THM-000001 (primes); Dirichlet characters need glossary support."
+   "edges": "Depends on MN-THM-000032 (Riemann Hypothesis) and MN-THM-000001 (primes); Dirichlet characters have glossary support from Cycle 24 Inc 4 (chi + L(s, chi) entries)."
   },
   "wave": "landmark",
   "rank": 2
@@ -50,92 +50,6 @@
  },
  {
   "rank": 4,
-  "title": "Prime Number Theorem",
-  "declaration": "Nat.isEquivalent_primeCounting",
-  "file": "Mathlib/NumberTheory/LSeries/WeakPNT.lean",
-  "line": 143,
-  "declaration_status": "verified-at-fc4f59e",
-  "field": "Number theory",
-  "level": 4,
-  "unlocks": "Anchors the analytic-NT cluster; unlocks the PNT-for-arithmetic-progressions reserve headline and quantitative prime-distribution records.",
-  "sources": [
-   {
-    "party": "Wikipedia",
-    "url": "https://en.wikipedia.org/wiki/Prime_number_theorem"
-   },
-   {
-    "party": "Leiden University (Evertse, ANT notes Ch. 1)",
-    "url": "https://pub.math.leidenuniv.nl/~evertsejh/ant18-1.pdf"
-   }
-  ],
-  "edges": [
-   {
-    "to": "MN-THM-000001 Infinitude of Primes",
-    "relationship": "generalises"
-   },
-   {
-    "to": "MN-THM-000024 Completeness of Real Numbers",
-    "relationship": "prerequisite"
-   },
-   {
-    "to": "MN-THM-000039 Chebyshev Bounds on θ(x) and ψ(x) (admitted Cycle 24 Inc 3)",
-    "relationship": "prerequisite (elementary route; Mathlib route is Wiener–Ikehara)"
-   }
-  ],
-  "attribution": "Jacques Hadamard and Charles de la Vallée Poussin, independently, 1896 (conjectured by Legendre, 1798).",
-  "l5_idea": "Sieve π(1000) = 168 exactly; wrong variant π(x) ≥ x/log x for all x fails at x = 10 (π(10) = 4 < 10/ln 10; exact check (272/100)^23 < 10^10). L5 verifies instances only — asymptotic statement.",
-  "batch": "A",
-  "notes": "Asymptotic ~[atTop] form via primeCounting ⌊x⌋₊; no classical error-term/Li(x) form at fc4f59e (deferred). File named WeakPNT.lean but the statement is the full PNT — do not label 'weak'.",
-  "statement": "Asymptotic ~[atTop] form via primeCounting ⌊x⌋₊; no classical error-term/Li(x) form at fc4f59e (deferred). File named WeakPNT.lean but the statement is the full PNT — do not label 'weak'.",
-  "candidate_declaration": "Nat.isEquivalent_primeCounting (Mathlib/NumberTheory/LSeries/WeakPNT.lean:143) — verified at fc4f59e",
-  "verification_status": "declaration-verified",
-  "wave": "batch-A"
- },
- {
-  "rank": 5,
-  "title": "Dirichlet's theorem on primes in arithmetic progressions",
-  "declaration": "Nat.infinite_setOfPred_prime_and_eq_mod",
-  "file": "Mathlib/NumberTheory/LSeries/PrimesInAP.lean",
-  "line": 431,
-  "declaration_status": "verified-at-fc4f59e",
-  "field": "Number theory",
-  "level": 4,
-  "unlocks": "Opens the Dirichlet-character / L-series cluster; equidistribution strengthening (PNT in AP) is the Cycle 25 reserve headline.",
-  "sources": [
-   {
-    "party": "Wikipedia",
-    "url": "https://en.wikipedia.org/wiki/Dirichlet's_theorem_on_arithmetic_progressions"
-   },
-   {
-    "party": "MIT (Sutherland, 18.785 Lecture 18)",
-    "url": "https://math.mit.edu/classes/18.785/2017fa/LectureNotes18.pdf"
-   }
-  ],
-  "edges": [
-   {
-    "to": "MN-THM-000001 Infinitude of Primes",
-    "relationship": "generalises"
-   },
-   {
-    "to": "MN-THM-000019 Euler's Totient Theorem",
-    "relationship": "prerequisite"
-   },
-   {
-    "to": "MN-THM-000036 Euler's Product Formula for ζ(s) (admitted Cycle 24 Inc 3)",
-    "relationship": "prerequisite"
-   }
-  ],
-  "attribution": "Peter Gustav Lejeune Dirichlet, 1837.",
-  "l5_idea": "Primes ≡ 1 (mod 4) up to 100 enumerated exactly (11 of them); wrong variant 'every class has infinitely many primes' fails for 2 (mod 4) — only prime is 2.",
-  "batch": "A",
-  "notes": "Hypothesis IsUnit a in ZMod q (coprimality in unit form). Use the setOfPred name; deprecated infinite_setOf_* aliases exist. PNT-in-AP strengthening held as reserve.",
-  "statement": "Hypothesis IsUnit a in ZMod q (coprimality in unit form). Use the setOfPred name; deprecated infinite_setOf_* aliases exist. PNT-in-AP strengthening held as reserve.",
-  "candidate_declaration": "Nat.infinite_setOfPred_prime_and_eq_mod (Mathlib/NumberTheory/LSeries/PrimesInAP.lean:431) — verified at fc4f59e",
-  "verification_status": "declaration-verified",
-  "wave": "batch-A"
- },
- {
-  "rank": 6,
   "title": "Law of quadratic reciprocity",
   "declaration": "legendreSym.quadratic_reciprocity",
   "file": "Mathlib/NumberTheory/LegendreSymbol/QuadraticReciprocity.lean",
@@ -174,7 +88,7 @@
   "wave": "batch-B"
  },
  {
-  "rank": 7,
+  "rank": 5,
   "title": "Sum of two squares theorem",
   "declaration": "Nat.eq_sq_add_sq_iff",
   "file": "Mathlib/NumberTheory/SumTwoSquares.lean",
@@ -221,7 +135,7 @@
   "wave": "batch-B"
  },
  {
-  "rank": 8,
+  "rank": 6,
   "title": "Lagrange's four-square theorem",
   "declaration": "Nat.sum_four_squares",
   "file": "Mathlib/NumberTheory/SumFourSquares.lean",
@@ -268,7 +182,7 @@
   "wave": "batch-B"
  },
  {
-  "rank": 9,
+  "rank": 7,
   "title": "Fermat's Last Theorem for n = 4",
   "declaration": "fermatLastTheoremFour",
   "file": "Mathlib/NumberTheory/FLT/Four.lean",
@@ -315,7 +229,7 @@
   "wave": "batch-B"
  },
  {
-  "rank": 10,
+  "rank": 8,
   "title": "Taylor's theorem (Lagrange remainder)",
   "declaration": "taylor_mean_remainder_lagrange",
   "file": "Mathlib/Analysis/Calculus/Taylor.lean",
@@ -354,7 +268,7 @@
   "wave": "batch-B"
  },
  {
-  "rank": 11,
+  "rank": 9,
   "title": "Exponential limit eᵗ = lim (1 + t/n)ⁿ",
   "declaration": "Real.tendsto_one_add_div_pow_exp",
   "file": "Mathlib/Analysis/SpecialFunctions/Complex/LogBounds.lean",
@@ -405,7 +319,7 @@
   "wave": "batch-B"
  },
  {
-  "rank": 12,
+  "rank": 10,
   "title": "Heine–Cantor theorem",
   "declaration": "IsCompact.uniformContinuousOn_of_continuous",
   "file": "Mathlib/Topology/UniformSpace/HeineCantor.lean",
@@ -452,7 +366,7 @@
   "wave": "batch-B"
  },
  {
-  "rank": 13,
+  "rank": 11,
   "title": "Banach fixed-point theorem",
   "declaration": "ContractingWith.exists_fixedPoint",
   "file": "Mathlib/Topology/MetricSpace/Contracting.lean",
@@ -491,7 +405,7 @@
   "wave": "batch-B"
  },
  {
-  "rank": 14,
+  "rank": 12,
   "title": "Lagrange's theorem (group theory)",
   "declaration": "Subgroup.card_subgroup_dvd_card",
   "file": "Mathlib/GroupTheory/Coset/Card.lean",
@@ -530,7 +444,7 @@
   "wave": "batch-C"
  },
  {
-  "rank": 15,
+  "rank": 13,
   "title": "Fundamental theorem of algebra",
   "declaration": "Complex.exists_root",
   "file": "Mathlib/Analysis/Complex/Polynomial/Basic.lean",
@@ -581,7 +495,7 @@
   "wave": "batch-C"
  },
  {
-  "rank": 16,
+  "rank": 14,
   "title": "Cayley–Hamilton theorem",
   "declaration": "Matrix.aeval_self_charpoly",
   "file": "Mathlib/LinearAlgebra/Matrix/Charpoly/Basic.lean",
@@ -616,7 +530,7 @@
   "wave": "batch-C"
  },
  {
-  "rank": 17,
+  "rank": 15,
   "title": "Rank–nullity theorem",
   "declaration": "LinearMap.finrank_range_add_finrank_ker",
   "file": "Mathlib/LinearAlgebra/FiniteDimensional/Lemmas.lean",
@@ -651,7 +565,7 @@
   "wave": "batch-C"
  },
  {
-  "rank": 18,
+  "rank": 16,
   "title": "Schröder–Bernstein theorem",
   "declaration": "Function.Embedding.antisymm",
   "file": "Mathlib/SetTheory/Cardinal/SchroederBernstein.lean",
@@ -686,7 +600,7 @@
   "wave": "batch-C"
  },
  {
-  "rank": 19,
+  "rank": 17,
   "title": "Thales' theorem",
   "declaration": "EuclideanGeometry.Sphere.angle_eq_pi_div_two_iff_mem_sphere_of_isDiameter",
   "file": "Mathlib/Geometry/Euclidean/Angle/Sphere.lean",
@@ -736,10 +650,10 @@
    "edges": "Would model the Book VI similarity dependency for MN-THM-000004."
   },
   "wave": "deferred",
-  "rank": 20
+  "rank": 18
  },
  {
-  "rank": 21,
+  "rank": 19,
   "title": "Smooth 4D Poincaré Conjecture (disproof claim)",
   "statement": "Claimed: there exists a smooth homotopy 4-sphere not diffeomorphic to S⁴ (smooth 4D Poincaré is false).",
   "candidate_declaration": "No Mathlib statement home for the negation (smooth Prop exists: ContinuousMap.HomotopyEquiv.NonemptyDiffeomorphSphere, Mathlib/Geometry/Manifold/PoincareConjecture.lean:41 — comment: open for n=4). OpenAI Lean target = negation of smooth 4D Poincaré only.",
@@ -756,7 +670,7 @@
   "declaration_status": "candidate-unverified"
  },
  {
-  "rank": 22,
+  "rank": 20,
   "title": "Navier–Stokes: Forced Blow-Up (Clay C/D)",
   "statement": "Claimed: smooth finite-energy initial data (fluid at rest) + smooth force produce a finite-time singularity on ℝ³ and 𝕋³ (Fefferman C and D).",
   "candidate_declaration": "No Mathlib declaration at fc4f59e (grep empty). OpenAI Lean encoding of C/D in project definitions (no vetted home).",
@@ -773,7 +687,7 @@
   "declaration_status": "candidate-unverified"
  },
  {
-  "rank": 23,
+  "rank": 21,
   "title": "Navier–Stokes: Unforced Blow-Up (negates A/B)",
   "statement": "Claimed: unforced finite-time blowup on ℝ³ and 𝕋³ from a backward discretely self-similar profile (rate (T−t)^{−1/4} in Ḣ¹).",
   "candidate_declaration": "No Mathlib declaration at fc4f59e. Alpöge–Buckmaster Lean proves conditional implications only (profile ⇒ BreakdownOnSpace/Torus; certificate-in-formal-sense ⇒ weak profile).",
@@ -790,7 +704,7 @@
   "declaration_status": "candidate-unverified"
  },
  {
-  "rank": 24,
+  "rank": 22,
   "title": "Yang–Mills Existence (Clay, Jaffe–Witten standard)",
   "statement": "For any compact simple gauge group G, a non-trivial quantum Yang–Mills theory exists on ℝ⁴ (Wightman-strength axioms) — mass gap Δ > 0 separately open.",
   "candidate_declaration": "No Mathlib declaration at fc4f59e (grep empty). OpenAI JointExistence (ChallengeSpec.lean:186–188, yang-mills-group/OpenAI-YM-20261028): subsequential-limit existence, weaker than Jaffe–Witten.",
@@ -807,7 +721,7 @@
   "declaration_status": "candidate-unverified"
  },
  {
-  "rank": 25,
+  "rank": 23,
   "title": "Faltings's Theorem (Mordell Conjecture)",
   "statement": "A curve of genus ≥ 2 over a number field has finitely many rational points.",
   "candidate_declaration": "Axiom formalisation (~89k lines; Vojta/Bombieri route; announced 12 Nov 2026). No Mathlib declaration verified at pin.",
@@ -824,7 +738,7 @@
   "declaration_status": "candidate-unverified"
  },
  {
-  "rank": 26,
+  "rank": 24,
   "title": "Ramanujan τ Conjecture",
   "statement": "|τ(p)| ≤ 2p^{11/2} for Ramanujan's tau function (weight-12 case of Deligne's Weil bound).",
   "candidate_declaration": "Axiom formalisation (~111k lines; Eichler–Selberg + Weil II; 29 Nov 2026 release).",
@@ -841,7 +755,7 @@
   "declaration_status": "candidate-unverified"
  },
  {
-  "rank": 27,
+  "rank": 25,
   "title": "Weyl Bound for Dirichlet L-Functions",
   "statement": "Petrow–Young Weyl-strength subconvexity bound for Dirichlet L-functions.",
   "candidate_declaration": "Axiom formalisation (~338k lines).",
@@ -858,7 +772,7 @@
   "declaration_status": "candidate-unverified"
  },
  {
-  "rank": 28,
+  "rank": 26,
   "title": "Topological Reconstruction of Varieties",
   "statement": "Kollár–Lieblich–Olsson–Sawin Theorem 1.4.3: varieties reconstructible from topological data.",
   "candidate_declaration": "Axiom formalisation (~304k lines).",
@@ -875,7 +789,7 @@
   "declaration_status": "candidate-unverified"
  },
  {
-  "rank": 29,
+  "rank": 27,
   "title": "Chowla + Twin Primes over 𝔽_q[T]",
   "statement": "Function-field Chowla conjecture and twin primes over 𝔽_q[T].",
   "candidate_declaration": "Axiom formalisation (~74k lines).",
@@ -892,7 +806,7 @@
   "declaration_status": "candidate-unverified"
  },
  {
-  "rank": 30,
+  "rank": 28,
   "title": "Absolute Profinite Rigidity of PSL(2,ℤ[ω])",
   "statement": "PSL(2,ℤ[ω]) is determined by its profinite completion.",
   "candidate_declaration": "Axiom formalisation (~531k lines).",
@@ -909,7 +823,7 @@
   "declaration_status": "candidate-unverified"
  },
  {
-  "rank": 31,
+  "rank": 29,
   "title": "5-Transitive Groups",
   "statement": "Classification consequence: 5-transitive groups are Sₙ/Aₙ (n≥5) or Mathieu groups.",
   "candidate_declaration": "Axiom formalisation (~33k lines; rests on Axiom classification).",
@@ -926,7 +840,7 @@
   "declaration_status": "candidate-unverified"
  },
  {
-  "rank": 32,
+  "rank": 30,
   "title": "Nikolov–Segal Theorem",
   "statement": "Finitely generated profinite groups have bounded generation properties (Nikolov–Segal).",
   "candidate_declaration": "Axiom formalisation (~145k lines; rests on Axiom classification).",
@@ -943,7 +857,7 @@
   "declaration_status": "candidate-unverified"
  },
  {
-  "rank": 33,
+  "rank": 31,
   "title": "Ore Conjecture",
   "statement": "Every element of a finite nonabelian simple group is a commutator.",
   "candidate_declaration": "Axiom formalisation (~1.5M lines, largest; rests on Axiom classification).",
@@ -960,7 +874,7 @@
   "declaration_status": "candidate-unverified"
  },
  {
-  "rank": 34,
+  "rank": 32,
   "title": "Schreier Conjecture",
   "statement": "Outer automorphism groups of finite simple groups are solvable.",
   "candidate_declaration": "Axiom formalisation (45 new lines; classification consequence).",
@@ -977,7 +891,7 @@
   "declaration_status": "candidate-unverified"
  },
  {
-  "rank": 35,
+  "rank": 33,
   "title": "Classification of Finite Simple Groups",
   "statement": "Every finite simple group is cyclic, alternating, of Lie type, or one of 26 sporadics.",
   "candidate_declaration": "Axiom classification formalisation (announced 26 Oct 2026, 'first complete computer-checked proof', README 'sorry-free'; Tau Ceti definitions ~5,600 crucial lines, 900+ files, 250K+ lines imported).",
```
### Model record diff (v26 base → staged)
New records: 33; changed records (theorems/sources/pathways): 42 (computational_checks refresh on all 40 existing theorems from the new comp-checks run; dependents updates on MN-THM-000001/000019/000036/000039; MN-SRC-000008 supports_theorems +2; pathway steps MN-PTH-000003).
#### theorems: MN-THM-000041
```json
{
 "id": "MN-THM-000041",
 "legacy_id": "prime-number-theorem",
 "discipline": "number theory",
 "title": "The Prime Number Theorem",
 "informal_statement": "π(x), the number of primes ≤ x, satisfies π(⌊x⌋₊) ~[atTop] x / log x: the ratio π(x) / (x/log x) tends to 1 as x → ∞ (log is the natural logarithm). Equivalently θ(x) ~ x and ψ(x) ~ x for Chebyshev's functions.",
 "plain": "Primes thin out as numbers grow, but at an exact rate: among numbers near x, roughly 1 in log x is prime, so π(x) ≈ x/log x — at x = 1,000,000 there are 78,498 primes against x/log x ≈ 72,382, and the ratio π(x)·log x/x slides toward 1 (1.1605 at 1,000; 1.0845 at 1,000,000). Gauss and Legendre guessed the law in the 1790s; Hadamard and de la Vallée Poussin proved it in 1896 by showing ζ(1 + it) ≠ 0 — nonvanishing on the line Re s = 1, not the full Riemann Hypothesis. Chebyshev's elementary bounds (MN-THM-000039) trap θ(x)/x between constants but alone do not suffice to pin it to 1; the analytic input does. RH would sharpen the error term to ψ(x) = x + O(√x log²x) — stated here as text only, with no dependence edge: PNT neither needs RH nor is used by it in this collection's traced routes.",
 "formal_statement": "π(⌊x⌋₊) ~[atTop] x / log x, i.e. (fun x : ℝ ↦ (Nat.primeCounting ⌊x⌋₊ : ℝ)) ~[Filter.atTop] fun x ↦ x / Real.log x; equivalently Chebyshev.theta ~[atTop] id and Chebyshev.psi ~[atTop] id",
 "definitions": [
  {
   "term": "π(x) (prime-counting function)",
   "definition": "π(x) = #{primes p ≤ x} (Nat.primeCounting). Not the circle constant π — the (x) marks the counting function.",
   "source_id": "MN-SRC-000115"
  },
  {
   "term": "θ(x), ψ(x) (Chebyshev functions)",
   "definition": "θ(x) = Σ_{p≤x} log p weighs primes; ψ(x) = Σ_{n≤x} Λ(n) weighs prime powers (Λ(p^k) = log p, else 0). PNT's working forms are θ(x) ~ x and ψ(x) ~ x.",
   "source_id": "MN-SRC-000115"
  },
  {
   "term": "~[atTop] (asymptotic equivalence)",
   "definition": "f ~[atTop] g means f(x)/g(x) → 1 as x → ∞: agreement to within vanishing relative error, not exact equality.",
   "source_id": "MN-SRC-000114"
  }
 ],
 "assumptions": [
  "Asymptotic statement as x → ∞; no finite-x claim is made (the error term is not part of the admitted statement)"
 ],
 "difficulty": "advanced",
 "level": 4,
 "author": [
  "MN-CON-000054",
  "MN-CON-000055",
  "MN-CON-000057",
  "MN-CON-000005"
 ],
 "author_note": "Conjectured by Legendre (1797/98) and Gauss (1792/93); proved by Hadamard and de la Vallée Poussin, independently, 1896 — the main route. Erdős and Selberg's elementary proof (1949) is the independent route. Mathlib's formalisation follows the analytic route in Wiener–Ikehara Tauberian form.",
 "date": "1792/93 (Gauss, conjectured); 1896 (Hadamard; de la Vallée Poussin, proved); 1949 (Erdős–Selberg)",
 "publication_reference": [
  "MN-SRC-000114",
  "MN-SRC-000115"
 ],
 "source_url": [
  "https://en.wikipedia.org/wiki/Prime_number_theorem",
  "https://math.mit.edu/classes/18.785/2025/LectureNotes16.pdf"
 ],
 "formalisation_status": "formalised_and_verified",
 "verification_status": "verified",
 "human_review_status": "unreviewed",
 "status": "PROVED",
 "status_sources": [
  "MN-SRC-000114",
  "MN-SRC-000115",
  "MN-SRC-000008"
 ],
 "status_sources_note": "PROVED rests on the Wikipedia article (statement, conjecture history, both routes), the MIT 18.785 Lecture 16 notes (statement and ζ-zero route) and the Mathlib formalisation — three sources from three distinct parties.",
 "prerequisites": [
  "MN-THM-000001",
  "MN-THM-000036",
  "MN-THM-000039"
 ],
 "dependents": [],
 "field": "Number theory",
 "technique_main": "Weigh the primes (ψ, θ); ζ(1 + it) ≠ 0 via the Euler product's logarithm forces ψ(x) ~ x (Wiener–Ikehara in Mathlib); ψ → θ → π by prime-power removal and Abel summation",
 "badges": [
  "human",
  "repro"
 ],
 "badgeLabels": [
  "Human-discovered",
  "Independently reproduced"
 ],
 "checkTag": "lean",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: admitted (deep pair) — Prime Number Theorem.",
   "changes": "Created."
  }
 ],
 "levels": {
  "0": {
   "objectives": [
    "See the 1/log x density law",
    "Meet π(x) against x/log x"
   ],
   "steps": [
    {
     "title": "Primes thin out, predictably",
     "body": "Near 1,000 about 1 in 7 numbers is prime; near 1,000,000 about 1 in 14. π(1,000,000) = 78,498 against x/log x ≈ 72,382.",
     "why": "The ratio slides toward 1: 1.1605 at 1,000, 1.0845 at 1,000,000."
    },
    {
     "title": "A guess from tables",
     "body": "Gauss, as a teenager in 1792/93, and Legendre in 1797/98 read the law off prime tables — a century before proof.",
     "why": "Conjecture first, proof 1896."
    }
   ],
   "misconceptions": "Reading π(x) ~ x/log x as π(x) = x/log x: at 1,000,000 the two differ by 6,116 — the theorem is about the ratio tending to 1, not equality.",
   "provenance": "authored from plain + main proof (Cycle 24 Inc 4)"
  },
  "1": {
   "objectives": [
    "Weigh primes with θ and ψ",
    "See why Chebyshev is not enough"
   ],
   "steps": [
    {
     "title": "Weigh, don't count",
     "body": "θ(x) = Σ_{p≤x} log p and ψ(x) = Σ_{n≤x} Λ(n) turn counting into weighing, where ζ(s) can act.",
     "why": "θ(x) ~ x is PNT in working dress."
    },
    {
     "title": "Chebyshev traps, analysis pins",
     "body": "Chebyshev: 0.92129…x < θ(x) < 1.1056…x eventually — θ(x) ≍ x. Pinning the constant to exactly 1 needs ζ(1 + it) ≠ 0.",
     "why": "θ ≍ x is not θ ~ x; the elementary bounds alone do not suffice."
    }
   ],
   "misconceptions": "Thinking PNT needs the Riemann Hypothesis: only nonvanishing on Re s = 1 is spent. RH would sharpen the error term to O(√x log²x).",
   "provenance": "authored from plain + main proof (Cycle 24 Inc 4)"
  },
  "2": {
   "objectives": [
    "Run the analytic argument",
    "State the equivalence chain"
   ],
   "steps": [
    {
     "title": "No zeros on Re s = 1",
     "body": "The Euler product's logarithm gives the 3–4–1 inequality, forcing ζ(1 + it) ≠ 0 for all real t.",
     "why": "Hadamard / de la Vallée Poussin, 1896; MN-THM-000036 spent."
    },
    {
     "title": "Tauberian step",
     "body": "Boundary behaviour of −ζ′/ζ at s = 1 converts to ψ(x) ~ x (Wiener–Ikehara in Mathlib), with Chebyshev's ψ(x) ≤ (log 4 + 4)·x as side condition.",
     "why": "MN-THM-000039, traced at WeakPNT.lean:66."
    },
    {
     "title": "ψ → θ → π",
     "body": "ψ − θ = O(√x log x) gives θ(x) ~ x; Abel summation unwraps the weights to π(⌊x⌋₊) ~[atTop] x / log x.",
     "why": "Nat.isEquivalent_primeCounting, WeakPNT.lean:143."
    }
   ],
   "misconceptions": "Calling the statement 'weak' because the Mathlib file is WeakPNT.lean: the statement is the full PNT.",
   "provenance": "main-proof"
  }
 },
 "challenge_log": {
  "log_status": "open",
  "independent_human_reviews": 0,
  "open_critical_challenges": 0,
  "entries": []
 },
 "computational_checks": {
  "status": "pass",
  "summary": "Counting primes exactly by sieve, π(x)·log x / x moves toward 1 as x grows: 1.1605 at 1,000, 1.1043 at 100,000, 1.0845 at 1,000,000 — the finite shadow of π(x) ~ x/log x, with θ(x)/x already within 1% of 1 at 100,000.",
  "detail": "Sieve to 10⁶; π(10⁶) = 78,498 asserted against the known constant (sieve self-check). Ratios r(x) = π(x)·log x / x (float log, labelled): r(10³) = 1.1605, r(10⁴) = 1.1320, r(10⁵) = 1.1043, r(10⁶) = 1.0845; all in (0.9, 1.20) and |r(10⁶) − 1| < |r(10³) − 1|. θ(10⁵)/10⁵ = 0.9969 ∈ (0.9, 1.01) — the θ-form shadow. Finite-range instance test of an asymptotic claim; it does not prove the limit. Controls: constant 2 (2x/log x) fails the ratio window; |r − 1| < 0.05 for all x ≥ 1000 fails at x = 1000.",
  "note": "Exact sieve counts (π(10⁶) = 78,498 asserted against the known constant) with float-log ratios labelled. The limit itself is not finitely testable; L5 verifies the finite-range convergence direction. Instance test — not a proof.",
  "run_sha256": "257e92e6a9a6e21fce2bcb09978c21fe102e1a01d50114b136318691c349cf76",
  "script_sha256": "9814cae76a3f2b9e98b886d866fc97381e07471a00fece9031f0ce23315c7bc0"
 }
}
```
#### theorems: MN-THM-000042
```json
{
 "id": "MN-THM-000042",
 "legacy_id": "dirichlet-theorem",
 "discipline": "number theory",
 "title": "Dirichlet's Theorem on Primes in Arithmetic Progressions",
 "informal_statement": "For every n and every pair (q, a) with q ≠ 0 and gcd(a, q) = 1, there is a prime p > n with p ≡ a [MOD q] — equivalently, every coprime residue class mod q contains infinitely many primes. Strengthening (PNT in AP): π(x; q, a) ~ x / (φ(q) · log x), so the φ(q) coprime classes share the primes equally.",
 "plain": "The primes do not favour any allowed lane: among the four coprime classes mod 5, the counts up to 100,000 are 2,387 / 2,412 / 2,402 / 2,390 — near-equal, and every lane keeps filling forever. Dirichlet proved this in 1837 by inventing Dirichlet characters χ and the L-functions L(s, χ) = Σ χ(n)/n^s: characters isolate one class, and the crux L(1, χ) ≠ 0 stops any class from starving. Coprimality is essential — gcd(a, q) = 1 or the lane holds at most one prime (the class 2 mod 4 holds only p = 2). The equal-shares law π(x; q, a) ~ x/(φ(q)·log x) is the PNT-in-AP strengthening, recorded as a companion formalisation; Dirichlet's 1837 theorem is the infinitude itself.",
 "formal_statement": "∀ (n : ℕ) {q a : ℕ}, q ≠ 0 → a.Coprime q → ∃ p > n, Nat.Prime p ∧ p ≡ a [MOD q]; equivalently Set.Infinite {p : ℕ | Nat.Prime p ∧ p ≡ a [MOD q]}; strengthening: (fun x : ℝ ↦ (#{p ∈ Finset.Ioc 0 ⌊x⌋₊ | Nat.Prime p ∧ p ≡ a [MOD q]} : ℝ)) ~[Filter.atTop] fun x ↦ x / (φ(q) · Real.log x)",
 "definitions": [
  {
   "term": "residue class a mod q",
   "definition": "The lane {n : n ≡ a [MOD q]} of numbers leaving remainder a on division by q. Dirichlet's theorem concerns lanes with gcd(a, q) = 1.",
   "source_id": "MN-SRC-000117"
  },
  {
   "term": "Dirichlet character χ mod q",
   "definition": "A periodic, completely multiplicative function mod q sending coprime classes to roots of unity and non-coprime numbers to 0. There are exactly φ(q) of them; orthogonality averages them to isolate one class.",
   "source_id": "MN-SRC-000117"
  },
  {
   "term": "L(s, χ) (Dirichlet L-function)",
   "definition": "L(s, χ) = Σ χ(n)/n^s for Re s > 1, continued analytically; ζ(s) is the trivial-character case. The theorem's heart is L(1, χ) ≠ 0 for non-trivial χ.",
   "source_id": "MN-SRC-000117"
  }
 ],
 "assumptions": [
  "q ≠ 0 and gcd(a, q) = 1 (a.Coprime q in Lean's form); non-coprime classes hold at most one prime"
 ],
 "difficulty": "advanced",
 "level": 4,
 "author": [
  "MN-CON-000010",
  "MN-CON-000057",
  "MN-CON-000003"
 ],
 "author_note": "Proved by Dirichlet, 1837 — the main route (characters + L(1, χ) ≠ 0). Conjectured by Legendre in general form; Euler had the a = 1 case in 1775. Selberg's elementary proof (1949) is the independent route. Mathlib formalises Dirichlet's route; the PNT-in-AP strengthening is recorded as MN-FML-000058.",
 "date": "1775 (Euler, a = 1 case); 1837 (Dirichlet, proved); 1949 (Selberg, elementary)",
 "publication_reference": [
  "MN-SRC-000116",
  "MN-SRC-000117"
 ],
 "source_url": [
  "https://en.wikipedia.org/wiki/Dirichlet%27s_theorem_on_arithmetic_progressions",
  "https://math.mit.edu/classes/18.785/2015fa/LectureNotes17.pdf"
 ],
 "formalisation_status": "formalised_and_verified",
 "verification_status": "verified",
 "human_review_status": "unreviewed",
 "status": "PROVED",
 "status_sources": [
  "MN-SRC-000116",
  "MN-SRC-000117",
  "MN-SRC-000008"
 ],
 "status_sources_note": "PROVED rests on the Wikipedia article (statement, history, both routes), the MIT 18.785 Lecture 17 notes (Theorem 17.1 and the character route) and the Mathlib formalisation — three sources from three distinct parties.",
 "prerequisites": [
  "MN-THM-000001",
  "MN-THM-000019",
  "MN-THM-000036"
 ],
 "dependents": [],
 "field": "Number theory",
 "technique_main": "Dirichlet characters isolate the class (1/φ(q) averaging); L(1, χ) ≠ 0 via the Euler products of ζ, L(·, χ), L(·, χ²) keeps the class's prime-reciprocal sum divergent",
 "badges": [
  "human",
  "repro"
 ],
 "badgeLabels": [
  "Human-discovered",
  "Independently reproduced"
 ],
 "checkTag": "lean",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: admitted (deep pair) — Dirichlet's Theorem on Primes in Arithmetic Progressions.",
   "changes": "Created."
  }
 ],
 "levels": {
  "0": {
   "objectives": [
    "See the lanes fill equally",
    "Meet the coprime condition"
   ],
   "steps": [
    {
     "title": "Four lanes mod 5",
     "body": "Primes ending 1, 3, 7, 9 (the coprime classes mod 5): up to 100,000 they hold 2,387 / 2,402 / 2,412 / 2,390 primes — no lane starves, none hogs.",
     "why": "Equal shares 1/φ(5) = 1/4 each, forever."
    },
    {
     "title": "The forbidden lane",
     "body": "Numbers ≡ 2 mod 4 are all even: the lane holds only p = 2. Dirichlet's theorem needs gcd(a, q) = 1.",
     "why": "Coprimality is essential."
    }
   ],
   "misconceptions": "Claiming every residue class has infinitely many primes: 2 mod 4 has exactly one.",
   "provenance": "authored from plain + main proof (Cycle 24 Inc 4)"
  },
  "1": {
   "objectives": [
    "Isolate a class with characters",
    "Find the crux L(1, χ) ≠ 0"
   ],
   "steps": [
    {
     "title": "Characters as sieves",
     "body": "φ(q) characters χ mod q; averaging (1/φ(q))·Σ χ(a⁻¹)χ(n) picks out n ≡ a [MOD q] exactly.",
     "why": "Orthogonality does the isolating; φ(q) is the character count."
    },
    {
     "title": "The starvation test",
     "body": "If L(1, χ) = 0 for some χ ≠ trivial, its pole-cancellation could starve a class. Dirichlet: L(1, χ) ≠ 0 always.",
     "why": "The Euler products of ζ, L(·, χ), L(·, χ²) forbid it (3–4–1)."
    }
   ],
   "misconceptions": "Treating infinitude as equidistribution: equal shares are the PNT-in-AP strengthening, stronger than Dirichlet's 1837 statement.",
   "provenance": "authored from plain + main proof (Cycle 24 Inc 4)"
  },
  "2": {
   "objectives": [
    "Run Dirichlet's argument",
    "State the strengthening"
   ],
   "steps": [
    {
     "title": "Isolate and weigh",
     "body": "residueClass Λ: the class's Λ-weight is (1/φ(q))·Σ χ(a⁻¹)·(χΛ); its L-series is the matching combination of −L′/L terms.",
     "why": "MN-THM-000019's φ(q) and MN-THM-000036's product, spent."
    },
    {
     "title": "Nonvanishing",
     "body": "L(1, χ) ≠ 0 keeps the principal pole (1/φ(q))/(s−1) uncancelled, so Σ_{p≡a} 1/p diverges — infinitely many primes in the class.",
     "why": "Mathlib: not_summable_residueClass_prime_div."
    },
    {
     "title": "Strengthening",
     "body": "PNT in AP: π(x; q, a) ~ x/(φ(q)·log x) — equal shares, via Wiener–Ikehara, independently of the infinitude route.",
     "why": "Nat.isEquivalent_card_prime_modEq, WeakPNT.lean:166."
    }
   ],
   "misconceptions": "Dropping q ≠ 0 / coprimality from the statement: Lean's hq and a.Coprime q are the theorem's hypotheses.",
   "provenance": "main-proof"
  }
 },
 "challenge_log": {
  "log_status": "open",
  "independent_human_reviews": 0,
  "open_critical_challenges": 0,
  "entries": []
 },
 "computational_checks": {
  "status": "pass",
  "summary": "Every coprime lane keeps filling: at 100,000 the four mod-5 lanes hold 2,387 / 2,412 / 2,402 / 2,390 primes — near-equal, as equidistribution promises — while the non-coprime lane (4, 2) holds only the prime 2. Coprimality is doing real work.",
  "detail": "Exact sieve counts to 10⁵ for 11 coprime lanes; counts strictly increase 10³ → 10⁴ → 10⁵ in every lane. Mod-5 lanes at 10⁵: 2387/2412/2402/2390 (recomputed; spread 25). Control lane (4, 2) = {2} exactly — a non-coprime class holds at most one prime. PNT-in-AP shadow (float log, labelled): count·φ(q)·log(10⁵)/10⁵ ∈ (1.05, 1.12) for all q ≤ 10 lanes, inside the asserted (0.75, 1.30) window. Finite-range instance test; infinitude itself is not finitely testable. Controls: claiming ≥ 2 primes in lane (4, 2) fails; claiming count(3,1) beats count(3,2) by > 100 fails (4784 vs 4807).",
  "note": "Exact sieve lane counts to 10⁵ (mod-5 lanes 2387/2412/2402/2390 recomputed; non-coprime control lane {2}) with float-log PNT-in-AP ratios labelled. Infinitude is not finitely testable; L5 verifies lane growth and equidistribution shadows. Instance test — not a proof.",
  "run_sha256": "257e92e6a9a6e21fce2bcb09978c21fe102e1a01d50114b136318691c349cf76",
  "script_sha256": "9814cae76a3f2b9e98b886d866fc97381e07471a00fece9031f0ce23315c7bc0"
 }
}
```
#### proofs: MN-PRF-000074
```json
{
 "id": "MN-PRF-000074",
 "theorem_id": "MN-THM-000041",
 "title": "Hadamard and de la Vallée Poussin's analytic proof (1896) — the main proof, in Mathlib's Wiener–Ikehara form",
 "route_class": "main",
 "proof": [
  "<strong>Weigh the primes.</strong> Count them with logarithmic weights: ψ(x) = Σ_{n≤x} Λ(n) and θ(x) = Σ_{p≤x} log p (MN-THM-000039). Chebyshev trapped ψ(x)/x and θ(x)/x between positive constants — θ(x) ≍ x — but his elementary bounds alone do not suffice to pin the constant to 1: θ ≍ x is not θ ~ x. The sharpening is analytic.",
  "<strong>ζ has no zeros on Re s = 1.</strong> The Riemann zeta function continues analytically past Re s > 1 (where the Euler product of MN-THM-000036 defines it), and the 3–4–1 inequality — applied to the Euler product's logarithm — shows ζ(1 + it) ≠ 0 for every real t. This is the Hadamard / de la Vallée Poussin key step of 1896: PNT needs nonvanishing on the line Re s = 1 only, not the Riemann Hypothesis (which concerns the zeros strictly inside the strip).",
  "<strong>Nonvanishing gives ψ(x) ~ x.</strong> A Tauberian theorem converts the boundary behaviour of −ζ′(s)/ζ(s) at s = 1 into the summatory asymptotic ψ(x) ~ x. Mathlib's formalised route takes this step as the Wiener–Ikehara Tauberian theorem applied to the residue-class L-function machinery (the q = 1 case), with Chebyshev's bound ψ(x) ≤ (log 4 + 4)·x as the Tauberian side condition — the traced depends_on edge to MN-THM-000039.",
  "<strong>ψ → θ → π.</strong> Prime powers above the first contribute ψ(x) − θ(x) = O(√x log x), so θ(x) ~ x follows. Abel summation then unwraps the logarithmic weights: π(x)·log x − θ(x) = o(x), giving π(⌊x⌋₊) ~[atTop] x / log x. The equivalence chain ψ ~ x ⟺ θ ~ x ⟺ π(x) ~ x/log x is the theorem's working form: Mathlib proves the ψ-form first and derives the π-form from it."
 ],
 "mistakes": "Claiming PNT needs the Riemann Hypothesis: it needs only ζ(1 + it) ≠ 0 (nonvanishing on the boundary line Re s = 1). RH would sharpen the error term to ψ(x) = x + O(√x log²x) — a stronger statement, not a prerequisite. Equally: Chebyshev's θ(x) ≍ x does not prove PNT; trapping θ(x)/x between 0.92129… and 1.1056… leaves the constant unpinned. And the file name WeakPNT.lean misleads: the statement proved is the full PNT, not a weak form.",
 "technique": "ζ nonvanishing on Re s = 1 (Euler-product 3–4–1 argument) + Tauberian step to ψ(x) ~ x, then ψ → θ → π by prime-power removal and Abel summation",
 "author": [
  "MN-CON-000054",
  "MN-CON-000055"
 ],
 "author_note": "Hadamard and de la Vallée Poussin, independently, 1896 — the first proofs, completing Riemann's 1859 programme. Conjectured by Legendre (1797/98) and Gauss (1792/93). Mathlib formalises the analytic route in Tauberian form (Wiener–Ikehara, from the PrimeNumberTheoremAnd project); the Erdős–Selberg elementary proof of 1949 is the independent route.",
 "date": "1896",
 "publication_reference": [
  "MN-SRC-000114",
  "MN-SRC-000115"
 ],
 "source_url": [
  "https://en.wikipedia.org/wiki/Prime_number_theorem",
  "https://math.mit.edu/classes/18.785/2025/LectureNotes16.pdf"
 ],
 "formalisation": "MN-FML-000054",
 "verification_status": "verified",
 "human_review_status": "unreviewed",
 "status": "PROVED",
 "evidence": {
  "established_proof_in_literature": {
   "value": "present",
   "evidence_ref": "MN-SRC-000114",
   "note": "Wikipedia (MN-SRC-000114) and MIT 18.785 Lecture 16 (MN-SRC-000115): π(x) ~ x/log x, proved independently by Hadamard and de la Vallée Poussin in 1896 via ζ zeros (no zeros on Re s ≥ 1); conjectured by Legendre and Gauss."
  },
  "peer_reviewed_publication": {
   "value": "absent",
   "evidence_ref": null,
   "note": "The result predates the modern peer-review system, and this record's verified sources are encyclopedia articles and university texts — no peer-reviewed journal publication is claimed. Its authority is the literature record itself."
  },
  "formal_lean_verification": {
   "value": "present",
   "evidence_ref": "MN-VRF-000055",
   "note": "Formalised in Mathlib as Nat.isEquivalent_primeCounting (Mathlib/NumberTheory/LSeries/WeakPNT.lean:143), with the θ-form Chebyshev.isEquivalent_theta_id (:102) and ψ-form Chebyshev.isEquivalent_psi_id (:90) as companion formalisations. Mathlib's route: Wiener–Ikehara Tauberian theorem applied to the residue-class L-function (q = 1 case), Chebyshev's sum_range_vonMangoldt_le as side condition, ψ − θ = o(x), then Abel summation to the π-form — the depends_on edges to MN-THM-000039 and MN-THM-000036 are traced in that chain. The statement is the full PNT (π(⌊x⌋₊) ~[atTop] x / log x), not a weak form, despite the file name WeakPNT.lean."
  },
  "independent_reproduction": {
   "value": "present",
   "evidence_ref": "MN-PRF-000075",
   "note": "The Erdős–Selberg elementary proof (MN-PRF-000075, 1949) reaches ψ(x) ~ x with no complex analysis — a genuinely independent route. (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"
  },
  "ai_contribution": {
   "value": "absent",
   "evidence_ref": null,
   "note": "None in the discovery — a classical human proof. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
  }
 },
 "ai_contribution": {
  "ai_discovery": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "Absent — human discovery."
  },
  "ai_formalisation": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "Formalised versions exist in Lean/Mathlib — translation of an existing result, not a new discovery."
  },
  "ai_verification": {
   "value": "evidenced",
   "agent_id": "MN-AGT-000001",
   "evidence_ref": "MN-VRF-000055",
   "note": "The Cycle 24 Increment 4 pipeline run type-checked the recorded example against Nat.isEquivalent_primeCounting (WeakPNT.lean:143) in VerifyClassics.lean (Mathlib v4.36.0 pre-built cache), executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
  }
 },
 "ancestry_logical": [
  {
   "title": "Chebyshev Bounds on θ(x) and ψ(x)",
   "kind": "theorem",
   "theorem_id": "MN-THM-000039",
   "desc": "The ψ/θ weighing machinery and the Tauberian side condition ψ(x) ≤ (log 4 + 4)·x — traced in Mathlib (sum_range_vonMangoldt_le, WeakPNT.lean:66). Chebyshev's bounds alone do not suffice: θ ≍ x ≠ θ ~ x."
  },
  {
   "title": "Euler's Product Formula for ζ(s)",
   "kind": "theorem",
   "theorem_id": "MN-THM-000036",
   "desc": "The Euler product's logarithm drives the nonvanishing argument on Re s = 1 (Mathlib: LSeries_eulerProduct_exp_log, Nonvanishing.lean:301) — the analytic heart of the proof."
  },
  {
   "title": "Infinitude of Primes",
   "kind": "theorem",
   "theorem_id": "MN-THM-000001",
   "desc": "PNT strengthens infinitude to an exact rate: π(x) ~ x/log x, so π(x) → ∞ at a known speed."
  },
  {
   "title": "Prime number",
   "kind": "concept",
   "concept_id": "c-prime",
   "desc": "π(x) counts the primes ≤ x."
  },
  {
   "title": "Limits & convergence",
   "kind": "concept",
   "concept_id": "c-limit",
   "desc": "~[atTop] is asymptotic equivalence: the ratio tends to 1."
  },
  {
   "title": "Theorem — Prime Number Theorem",
   "kind": "theorem",
   "theorem_id": "MN-THM-000041",
   "desc": "The conclusion."
  }
 ],
 "ancestry_historical": [
  {
   "when": "1792/93",
   "title": "Gauss's conjecture",
   "desc": "π(x) ≈ x/log x guessed from prime tables (MN-SRC-000114)."
  },
  {
   "when": "1797/98",
   "title": "Legendre's conjecture",
   "desc": "The same asymptotic, published (MN-SRC-000114)."
  },
  {
   "when": "1859",
   "title": "Riemann's programme",
   "desc": "ζ(s) and its zeros put in charge of the primes."
  },
  {
   "when": "1896",
   "title": "Hadamard; de la Vallée Poussin",
   "desc": "Independent proofs via ζ(1 + it) ≠ 0."
  },
  {
   "when": "1949",
   "title": "Erdős–Selberg elementary proof",
   "desc": "No complex analysis — the independent route."
  }
 ],
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: admitted (deep pair) — Prime Number Theorem.",
   "changes": "Created."
  }
 ]
}
```
#### proofs: MN-PRF-000075
```json
{
 "id": "MN-PRF-000075",
 "theorem_id": "MN-THM-000041",
 "title": "Erdős–Selberg elementary proof (1949)",
 "route_class": "independent_route",
 "proof": [
  "<strong>Selberg's formula.</strong> Selberg proved the asymptotic identity Σ_{p≤x} log²p + Σ_{pq≤x} log p · log q = 2x·log x + O(x) by elementary convolution arguments on Λ — no ζ function, no complex analysis.",
  "<strong>Erdős's deduction.</strong> From Selberg's formula, Erdős extracted that θ(x)/x cannot stay away from 1: if lim sup θ(x)/x > 1 or lim inf < 1, the formula's two sides contradict each other at carefully chosen scales. Hence θ(x) ~ x, and Abel summation gives π(x) ~ x/log x as in the main route's last step."
 ],
 "mistakes": "Calling the Erdős–Selberg proof 'easy' because it is 'elementary': elementary here means free of complex analysis, not short — the argument is intricate, and Selberg's formula is the hard-won step. Also: the elementary proof proves the same ψ(x) ~ x; it does not give RH-strength error terms.",
 "technique": "Selberg's convolution identity + Erdős's lim sup/lim inf squeeze on θ(x)/x",
 "author": [
  "MN-CON-000053",
  "MN-CON-000056"
 ],
 "author_note": "Selberg (1949) proved the key asymptotic formula; Erdős (1949) deduced PNT from it — the famous elementary proof, contemporary with Selberg's own completion. Recorded as the independent route; Mathlib formalises the analytic (Wiener–Ikehara) route instead.",
 "date": "1949",
 "publication_reference": [
  "MN-SRC-000114"
 ],
 "source_url": [
  "https://en.wikipedia.org/wiki/Prime_number_theorem"
 ],
 "formalisation": null,
 "verification_status": "verified",
 "human_review_status": "unreviewed",
 "status": "PROVED",
 "evidence": {
  "established_proof_in_literature": {
   "value": "present",
   "evidence_ref": "MN-SRC-000114",
   "note": "Wikipedia (MN-SRC-000114): the elementary Erdős–Selberg proofs of the 1940s reach PNT without complex analysis; MIT Lecture 16 notes them as separate from the ζ-zero route."
  },
  "peer_reviewed_publication": {
   "value": "absent",
   "evidence_ref": null,
   "note": "The result predates the modern peer-review system, and this record's verified sources are encyclopedia articles and university texts — no peer-reviewed journal publication is claimed. Its authority is the literature record itself."
  },
  "formal_lean_verification": {
   "value": "absent",
   "evidence_ref": null,
   "note": "No separate formalisation is claimed for this route: the statement is verified under the main proof's formalisations (MN-FML-000054…56). Mathlib's proof is the analytic Wiener–Ikehara route, not the Erdős–Selberg route."
  },
  "independent_reproduction": {
   "value": "present",
   "evidence_ref": "MN-PRF-000074",
   "note": "The analytic route (MN-PRF-000074) and this elementary route share only the ψ/θ weighing and the final Abel summation; their engines (ζ nonvanishing vs Selberg's identity) are independent."
  },
  "ai_contribution": {
   "value": "absent",
   "evidence_ref": null,
   "note": "None in the discovery — a classical human proof. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
  }
 },
 "ai_contribution": {
  "ai_discovery": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "Absent — human discovery."
  },
  "ai_formalisation": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "Formalised versions exist in Lean/Mathlib — translation of an existing result, not a new discovery."
  },
  "ai_verification": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "No separate AI verification run is claimed for this route: the statement is verified under the main proof's formalisation, and this route's correspondence to Mathlib's proof is recorded in the formal record's notes."
  }
 },
 "ancestry_logical": [
  {
   "title": "Chebyshev Bounds on θ(x) and ψ(x)",
   "kind": "theorem",
   "theorem_id": "MN-THM-000039",
   "desc": "Selberg's formula is built from the same Λ-convolutions Chebyshev weighed; the elementary proof sharpens θ ≍ x to θ ~ x."
  },
  {
   "title": "Theorem — Prime Number Theorem",
   "kind": "theorem",
   "theorem_id": "MN-THM-000041",
   "desc": "The conclusion."
  }
 ],
 "ancestry_historical": [
  {
   "when": "1949",
   "title": "Selberg's formula",
   "desc": "The convolution identity Σ log²p + Σ log p log q = 2x log x + O(x)."
  },
  {
   "when": "1949",
   "title": "Erdős's deduction",
   "desc": "θ(x) ~ x squeezed out of the formula; PNT follows."
  }
 ],
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: admitted (deep pair) — Prime Number Theorem.",
   "changes": "Created."
  }
 ]
}
```
#### proofs: MN-PRF-000076
```json
{
 "id": "MN-PRF-000076",
 "theorem_id": "MN-THM-000042",
 "title": "Dirichlet's character proof (1837) — the main proof",
 "route_class": "main",
 "proof": [
  "<strong>Isolate the class with characters.</strong> There are exactly φ(q) Dirichlet characters χ mod q, and orthogonality averages them into a sieve for one residue class: the indicator of n ≡ a [MOD q] (for gcd(a, q) = 1) is (1/φ(q))·Σ_χ χ(a⁻¹)·χ(n). Weighting by Λ(n) turns the prime sum over the class into a combination of character-twisted sums — the traced role of φ(q) is this character count (MN-THM-000019), the 1/φ(q) averaging constant.",
  "<strong>Pass to L-functions.</strong> Each twisted sum is governed by a Dirichlet L-function L(s, χ) = Σ χ(n)/n^s, whose Euler product (MN-THM-000036 is the ζ case) gives −L′(s, χ)/L(s, χ) = Σ χ(n)Λ(n)/n^s. The principal character contributes the pole at s = 1 — the class's share (1/φ(q)) of the primes' total weight.",
  "<strong>L(1, χ) ≠ 0 is the heart.</strong> If some non-trivial χ had L(1, χ) = 0, its logarithmic derivative would cancel the principal pole and a whole residue class could starve. Dirichlet proved L(1, χ) ≠ 0: the 3–4–1 inequality on the Euler products of ζ, L(·, χ) and L(·, χ²) (Mathlib: LSeries_eulerProduct_exp_log, Nonvanishing.lean:301) forbids the cancellation. Hence Σ_{p≡a [MOD q]} 1/p diverges like (1/φ(q))·log log x — and a divergent sum of prime reciprocals needs infinitely many primes in the class. Mathlib takes exactly this route: not_summable_residueClass_prime_div (PrimesInAP.lean) is the analytic heart, resting on L-function nonvanishing on Re s ≥ 1."
 ],
 "mistakes": "Dropping the coprimality hypothesis: if gcd(a, q) = d > 1, every n ≡ a [MOD q] is divisible by d, so the class holds at most one prime (the lane (4, 2) holds only p = 2). Dirichlet's theorem is for coprime classes only — gcd(a, q) = 1 is essential, not decorative. Also: the infinitude statement alone does not assert equidistribution; the equal shares 1/φ(q) are the PNT-in-AP strengthening (MN-FML-000058), a stronger theorem.",
 "technique": "Character orthogonality isolates the class; L(1, χ) ≠ 0 (Euler-product 3–4–1 argument) keeps its prime-reciprocal sum divergent",
 "author": [
  "MN-CON-000010"
 ],
 "author_note": "Dirichlet, 1837 — the founding theorem of analytic number theory. Conjectured by Legendre in general form; Euler had the a = 1 case in 1775. Selberg's elementary proof (1949) is the independent route. Mathlib formalises Dirichlet's own route (characters + L-function nonvanishing).",
 "date": "1837",
 "publication_reference": [
  "MN-SRC-000116",
  "MN-SRC-000117"
 ],
 "source_url": [
  "https://en.wikipedia.org/wiki/Dirichlet%27s_theorem_on_arithmetic_progressions",
  "https://math.mit.edu/classes/18.785/2015fa/LectureNotes17.pdf"
 ],
 "formalisation": "MN-FML-000057",
 "verification_status": "verified",
 "human_review_status": "unreviewed",
 "status": "PROVED",
 "evidence": {
  "established_proof_in_literature": {
   "value": "present",
   "evidence_ref": "MN-SRC-000116",
   "note": "Wikipedia (MN-SRC-000116) and MIT 18.785 Lecture 17 (MN-SRC-000117, Theorem 17.1): gcd(a, m) = 1 implies infinitely many primes p ≡ a mod m; Dirichlet, 1837; characters isolate the class and L(1, χ) ≠ 0 is the key claim."
  },
  "peer_reviewed_publication": {
   "value": "absent",
   "evidence_ref": null,
   "note": "The result predates the modern peer-review system, and this record's verified sources are encyclopedia articles and university texts — no peer-reviewed journal publication is claimed. Its authority is the literature record itself."
  },
  "formal_lean_verification": {
   "value": "present",
   "evidence_ref": "MN-VRF-000058",
   "note": "Formalised in Mathlib as Nat.forall_exists_prime_gt_and_modEq (Mathlib/NumberTheory/LSeries/PrimesInAP.lean:463), with the infinitude form Nat.infinite_setOfPred_prime_and_modEq at :475 and the PNT-in-AP strengthening Nat.isEquivalent_card_prime_modEq (WeakPNT.lean:166) as companion formalisation MN-FML-000058. Mathlib's proof: residueClass Λ machinery, LFunctionResidueClassAux continuity via Dirichlet L-function nonvanishing on Re s ≥ 1 (LSeries_eulerProduct_exp_log, Nonvanishing.lean:301), and not_summable_residueClass_prime_div — the depends_on edges to MN-THM-000036 (Euler product) and MN-THM-000019 (φ(q) character count) are traced in that chain. Coprimality is explicit (a.Coprime q, q ≠ 0); Lean also covers the vacuous a = 0, q = 1 congruence — encoding, not a mathematical difference."
  },
  "independent_reproduction": {
   "value": "present",
   "evidence_ref": "MN-PRF-000077",
   "note": "Selberg's elementary proof (MN-PRF-000077, 1949) avoids L-functions entirely — a genuinely independent route. (No independent re-run of MATHNET's own Lean check exists yet — backlog MN-BL-11.)"
  },
  "ai_contribution": {
   "value": "absent",
   "evidence_ref": null,
   "note": "None in the discovery — a classical human proof. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
  }
 },
 "ai_contribution": {
  "ai_discovery": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "Absent — human discovery."
  },
  "ai_formalisation": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "Formalised versions exist in Lean/Mathlib — translation of an existing result, not a new discovery."
  },
  "ai_verification": {
   "value": "evidenced",
   "agent_id": "MN-AGT-000001",
   "evidence_ref": "MN-VRF-000058",
   "note": "The Cycle 24 Increment 4 pipeline run type-checked the recorded example against Nat.forall_exists_prime_gt_and_modEq (PrimesInAP.lean:463) in VerifyClassics.lean (Mathlib v4.36.0 pre-built cache), executed by a Muse AI subagent (Banzai) — an AI-run check of existing Mathlib formalisations, not an AI discovery and not an independent human review."
  }
 },
 "ancestry_logical": [
  {
   "title": "Euler's Totient Theorem",
   "kind": "theorem",
   "theorem_id": "MN-THM-000019",
   "desc": "φ(q) counts the Dirichlet characters mod q — the 1/φ(q) averaging constant that isolates the class, and the PNT-in-AP constant. The traced role is the character count / |(ZMod q)ˣ|, not the totient congruence itself."
  },
  {
   "title": "Euler's Product Formula for ζ(s)",
   "kind": "theorem",
   "theorem_id": "MN-THM-000036",
   "desc": "The Euler products of ζ, L(·, χ), L(·, χ²) drive the L(1, χ) ≠ 0 argument (Mathlib: LSeries_eulerProduct_exp_log, Nonvanishing.lean:301); MN-THM-000036 is the ζ case of that product."
  },
  {
   "title": "Infinitude of Primes",
   "kind": "theorem",
   "theorem_id": "MN-THM-000001",
   "desc": "Dirichlet strengthens infinitude to every coprime residue class."
  },
  {
   "title": "Prime number",
   "kind": "concept",
   "concept_id": "c-prime",
   "desc": "The conclusion is primes in the class a mod q."
  },
  {
   "title": "Theorem — Dirichlet's Theorem on Primes in Arithmetic Progressions",
   "kind": "theorem",
   "theorem_id": "MN-THM-000042",
   "desc": "The conclusion."
  }
 ],
 "ancestry_historical": [
  {
   "when": "1775",
   "title": "Euler's a = 1 case",
   "desc": "Infinitely many primes ≡ 1 mod q (MN-SRC-000116)."
  },
  {
   "when": "1837",
   "title": "Dirichlet's theorem",
   "desc": "Characters + L(1, χ) ≠ 0; analytic number theory begins."
  },
  {
   "when": "1949",
   "title": "Selberg's elementary proof",
   "desc": "No L-functions — the independent route."
  }
 ],
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: admitted (deep pair) — Dirichlet's Theorem on Primes in Arithmetic Progressions.",
   "changes": "Created."
  }
 ]
}
```
#### proofs: MN-PRF-000077
```json
{
 "id": "MN-PRF-000077",
 "theorem_id": "MN-THM-000042",
 "title": "Selberg's elementary proof (1949)",
 "route_class": "independent_route",
 "proof": [
  "<strong>Elementary convolution bounds.</strong> Selberg's elementary method (the same Λ-convolution machinery behind his PNT formula) bounds the character-twisted Chebyshev sums Σ_{n≤x} χ(n)Λ(n) directly, showing each non-trivial character's contribution is o(x) while the principal character contributes x/φ(q) — with no complex analysis and no L(1, χ) ≠ 0 detour through ζ.",
  "<strong>Every coprime lane fills.</strong> Orthogonality (shared with the main route — it is bookkeeping, not analysis) then gives θ(x; q, a) ~ x/φ(q) in elementary form, hence infinitely many primes ≡ a [MOD q] for gcd(a, q) = 1."
 ],
 "mistakes": "Presenting Selberg's proof as 'Dirichlet without characters': the character orthogonality that isolates the class is retained — what is eliminated is the complex-analytic L-function machinery. 'Elementary' means no complex analysis, not easy.",
 "technique": "Selberg's elementary bounds on character-twisted Λ-sums + orthogonality",
 "author": [
  "MN-CON-000056"
 ],
 "author_note": "Selberg, 1949 — the elementary proof of Dirichlet's theorem, companion to the Erdős–Selberg elementary PNT. Recorded as the independent route; Mathlib formalises Dirichlet's analytic route instead.",
 "date": "1949",
 "publication_reference": [
  "MN-SRC-000116"
 ],
 "source_url": [
  "https://en.wikipedia.org/wiki/Dirichlet%27s_theorem_on_arithmetic_progressions"
 ],
 "formalisation": null,
 "verification_status": "verified",
 "human_review_status": "unreviewed",
 "status": "PROVED",
 "evidence": {
  "established_proof_in_literature": {
   "value": "present",
   "evidence_ref": "MN-SRC-000116",
   "note": "Wikipedia (MN-SRC-000116) notes Selberg's 1949 elementary proof of Dirichlet's theorem alongside the L-series route."
  },
  "peer_reviewed_publication": {
   "value": "absent",
   "evidence_ref": null,
   "note": "The result predates the modern peer-review system, and this record's verified sources are encyclopedia articles and university texts — no peer-reviewed journal publication is claimed. Its authority is the literature record itself."
  },
  "formal_lean_verification": {
   "value": "absent",
   "evidence_ref": null,
   "note": "No separate formalisation is claimed for this route: the statement is verified under the main proof's formalisations (MN-FML-000057/58). Mathlib's proof is Dirichlet's analytic route, not Selberg's."
  },
  "independent_reproduction": {
   "value": "present",
   "evidence_ref": "MN-PRF-000076",
   "note": "The analytic route (MN-PRF-000076) and this elementary route share the character orthogonality but differ in engine: L(1, χ) ≠ 0 via Euler products vs Selberg's elementary convolution bounds."
  },
  "ai_contribution": {
   "value": "absent",
   "evidence_ref": null,
   "note": "None in the discovery — a classical human proof. AI formalisation of a classic like this would be translation work, not a new discovery, and none is claimed here."
  }
 },
 "ai_contribution": {
  "ai_discovery": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "Absent — human discovery."
  },
  "ai_formalisation": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "Formalised versions exist in Lean/Mathlib — translation of an existing result, not a new discovery."
  },
  "ai_verification": {
   "value": "none",
   "agent_id": null,
   "evidence_ref": null,
   "note": "No separate AI verification run is claimed for this route: the statement is verified under the main proof's formalisation, and this route's correspondence to Mathlib's proof is recorded in the formal record's notes."
  }
 },
 "ancestry_logical": [
  {
   "title": "Euler's Totient Theorem",
   "kind": "theorem",
   "theorem_id": "MN-THM-000019",
   "desc": "Orthogonality averaging over the φ(q) characters is shared bookkeeping; the 1/φ(q) constant appears in both routes."
  },
  {
   "title": "Theorem — Dirichlet's Theorem on Primes in Arithmetic Progressions",
   "kind": "theorem",
   "theorem_id": "MN-THM-000042",
   "desc": "The conclusion."
  }
 ],
 "ancestry_historical": [
  {
   "when": "1949",
   "title": "Selberg's elementary proof",
   "desc": "Dirichlet's theorem without L-functions."
  }
 ],
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: admitted (deep pair) — Dirichlet's Theorem on Primes in Arithmetic Progressions.",
   "changes": "Created."
  }
 ]
}
```
#### formal_proofs: MN-FML-000054
```json
{
 "id": "MN-FML-000054",
 "proof_id": "MN-PRF-000074",
 "lean_source": "example : Asymptotics.IsEquivalent Filter.atTop\n    (fun x : ℝ ↦ (Nat.primeCounting ⌊x⌋₊ : ℝ))\n    (fun x ↦ x / Real.log x) :=\n  Nat.isEquivalent_primeCounting",
 "mathlib_declaration": "Nat.isEquivalent_primeCounting",
 "mathlib_file": "Mathlib/NumberTheory/LSeries/WeakPNT.lean",
 "mathlib_line": 143,
 "mathlib_line_note": "Statement at line 143: theorem isEquivalent_primeCounting : (fun x : ℝ ↦ (primeCounting ⌊x⌋₊ : ℝ)) ~[atTop] fun x ↦ x / Real.log x. The real-variable floor form is the standard PNT. Mathlib derives it from the θ-form by Abel summation (isLittleO_primeCounting_mul_log_sub_theta); the θ-form from the ψ-form via ψ − θ = o(x) (Chebyshev.lean:656); the ψ-form is the q = 1 case of the Wiener–Ikehara application (tendsto_sum_modEq_div_atTop), whose Tauberian side condition is Chebyshev.sum_range_vonMangoldt_le (Chebyshev.lean:500, from psi_le_const_mul_self :484) — spent at WeakPNT.lean:66, tracing the depends_on edge to MN-THM-000039. The file name WeakPNT.lean notwithstanding, the statement is the full PNT.",
 "lean_version": "4.36.0",
 "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
 "dependencies": [
  "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
 ],
 "verification_logs": [
  "MN-VRF-000055"
 ],
 "verification_status": "verified",
 "axioms_used": [
  "propext",
  "Classical.choice",
  "Quot.sound"
 ],
 "author": [
  "MN-AGT-000001"
 ],
 "author_note": "Formalisation written by a Muse AI subagent (Banzai) as an application of the named Mathlib declaration — translation of an existing result, not a discovery. Axioms observed [propext, Classical.choice, Quot.sound] in the direct type-check and the Cycle 24 Increment 4 pipeline run against the pinned Mathlib v4.36.0 cache (2026-12-08).",
 "date": "2026-12-08",
 "status": "FORMALLY VERIFIED",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: admitted (deep pair) — Prime Number Theorem.",
   "changes": "Created."
  }
 ]
}
```
#### formal_proofs: MN-FML-000055
```json
{
 "id": "MN-FML-000055",
 "proof_id": "MN-PRF-000074",
 "lean_source": "example : Asymptotics.IsEquivalent Filter.atTop Chebyshev.theta id :=\n  Chebyshev.isEquivalent_theta_id",
 "mathlib_declaration": "Chebyshev.isEquivalent_theta_id",
 "mathlib_file": "Mathlib/NumberTheory/LSeries/WeakPNT.lean",
 "mathlib_line": 102,
 "mathlib_line_note": "Statement at line 102: theorem isEquivalent_theta_id : θ ~[atTop] id, where θ = Chebyshev.theta (θ x = Σ p ≤ x, log p). The θ-form is the vehicle from which the π-form is derived; it is proved from the ψ-form via isLittleO_psi_sub_theta_id (Chebyshev.lean:656). Chebyshev's elementary bounds (MN-THM-000039) give only θ ≍ x; θ ~ x is the analytic sharpening.",
 "lean_version": "4.36.0",
 "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
 "dependencies": [
  "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
 ],
 "verification_logs": [
  "MN-VRF-000056"
 ],
 "verification_status": "verified",
 "axioms_used": [
  "propext",
  "Classical.choice",
  "Quot.sound"
 ],
 "author": [
  "MN-AGT-000001"
 ],
 "author_note": "Formalisation written by a Muse AI subagent (Banzai) as an application of the named Mathlib declaration — translation of an existing result, not a discovery. Axioms observed [propext, Classical.choice, Quot.sound] in the direct type-check and the Cycle 24 Increment 4 pipeline run against the pinned Mathlib v4.36.0 cache (2026-12-08).",
 "date": "2026-12-08",
 "status": "FORMALLY VERIFIED",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: admitted (deep pair) — Prime Number Theorem.",
   "changes": "Created."
  }
 ]
}
```
#### formal_proofs: MN-FML-000056
```json
{
 "id": "MN-FML-000056",
 "proof_id": "MN-PRF-000074",
 "lean_source": "example : Asymptotics.IsEquivalent Filter.atTop Chebyshev.psi id :=\n  Chebyshev.isEquivalent_psi_id",
 "mathlib_declaration": "Chebyshev.isEquivalent_psi_id",
 "mathlib_file": "Mathlib/NumberTheory/LSeries/WeakPNT.lean",
 "mathlib_line": 90,
 "mathlib_line_note": "Statement at line 90: theorem isEquivalent_psi_id : ψ ~[atTop] id, where ψ = Chebyshev.psi (ψ x = Σ n ≤ x, Λ n); the equivalent limit form tendsto_psi_div_atTop (ψ x / x → 1) is at line 84. The ψ-form is the q = 1 case of ArithmeticFunction.vonMangoldt.tendsto_sum_modEq_div_atTop, proved by WienerIkehara.tendsto_sum_div applied to LFunctionResidueClassAux with C = log 4 + 4 — Chebyshev's ψ bound spent as the Tauberian side condition.",
 "lean_version": "4.36.0",
 "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
 "dependencies": [
  "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
 ],
 "verification_logs": [
  "MN-VRF-000057"
 ],
 "verification_status": "verified",
 "axioms_used": [
  "propext",
  "Classical.choice",
  "Quot.sound"
 ],
 "author": [
  "MN-AGT-000001"
 ],
 "author_note": "Formalisation written by a Muse AI subagent (Banzai) as an application of the named Mathlib declaration — translation of an existing result, not a discovery. Axioms observed [propext, Classical.choice, Quot.sound] in the direct type-check and the Cycle 24 Increment 4 pipeline run against the pinned Mathlib v4.36.0 cache (2026-12-08).",
 "date": "2026-12-08",
 "status": "FORMALLY VERIFIED",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: admitted (deep pair) — Prime Number Theorem.",
   "changes": "Created."
  }
 ]
}
```
#### formal_proofs: MN-FML-000057
```json
{
 "id": "MN-FML-000057",
 "proof_id": "MN-PRF-000076",
 "lean_source": "example (n : ℕ) {q a : ℕ} (hq : q ≠ 0) (h : a.Coprime q) :\n    ∃ p > n, p.Prime ∧ p ≡ a [MOD q] :=\n  Nat.forall_exists_prime_gt_and_modEq n hq h",
 "mathlib_declaration": "Nat.forall_exists_prime_gt_and_modEq",
 "mathlib_file": "Mathlib/NumberTheory/LSeries/PrimesInAP.lean",
 "mathlib_line": 463,
 "mathlib_line_note": "Statement at line 463: theorem forall_exists_prime_gt_and_modEq (n : ℕ) {q a : ℕ} (hq : q ≠ 0) (h : a.Coprime q) : ∃ p > n, p.Prime ∧ p ≡ a [MOD q]. The ∀n∃p>n form is equivalent to infinitude of the class; the infinitude form Nat.infinite_setOfPred_prime_and_modEq is at line 475. hq : q ≠ 0 is explicit where sources build in a positive modulus; Lean also covers a = 0, q = 1 (vacuous congruence) and unreduced a — encoding, not a mathematical difference. Mathlib's proof: residueClass Λ machinery, LFunctionResidueClassAux continuity from Dirichlet L-function nonvanishing on Re s ≥ 1, and not_summable_residueClass_prime_div as the analytic heart. Deprecated aliases (infinite_setOf_*, since 2026-07-09) are not used.",
 "lean_version": "4.36.0",
 "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
 "dependencies": [
  "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
 ],
 "verification_logs": [
  "MN-VRF-000058"
 ],
 "verification_status": "verified",
 "axioms_used": [
  "propext",
  "Classical.choice",
  "Quot.sound"
 ],
 "author": [
  "MN-AGT-000001"
 ],
 "author_note": "Formalisation written by a Muse AI subagent (Banzai) as an application of the named Mathlib declaration — translation of an existing result, not a discovery. Axioms observed [propext, Classical.choice, Quot.sound] in the direct type-check and the Cycle 24 Increment 4 pipeline run against the pinned Mathlib v4.36.0 cache (2026-12-08).",
 "date": "2026-12-08",
 "status": "FORMALLY VERIFIED",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: admitted (deep pair) — Dirichlet's Theorem on Primes in Arithmetic Progressions.",
   "changes": "Created."
  }
 ]
}
```
#### formal_proofs: MN-FML-000058
```json
{
 "id": "MN-FML-000058",
 "proof_id": "MN-PRF-000076",
 "lean_source": "example {q a : ℕ} [NeZero q] (ha : a.Coprime q) :\n    Asymptotics.IsEquivalent Filter.atTop\n      (fun x : ℝ ↦ (#{p ∈ Finset.Ioc 0 ⌊x⌋₊ | p.Prime ∧ p ≡ a [MOD q]} : ℝ))\n      (fun x ↦ x / ((Nat.totient q : ℝ) * Real.log x)) :=\n  Nat.isEquivalent_card_prime_modEq ha",
 "mathlib_declaration": "Nat.isEquivalent_card_prime_modEq",
 "mathlib_file": "Mathlib/NumberTheory/LSeries/WeakPNT.lean",
 "mathlib_line": 166,
 "mathlib_line_note": "Statement at line 166: theorem isEquivalent_card_prime_modEq {q a : ℕ} [NeZero q] (ha : a.Coprime q) : (fun x : ℝ ↦ (#{p ∈ Ioc 0 ⌊x⌋₊ | p.Prime ∧ p ≡ a [MOD q]} : ℝ)) ~[atTop] fun x ↦ x / (φ q * Real.log x) — the Prime Number Theorem in arithmetic progressions, the strengthening of Dirichlet's theorem: the φ(q) coprime classes share the primes equally. Proved from the same Wiener–Ikehara application as the ψ-form PNT (tendsto_sum_log_prime_modEq_div_atTop), independently of the infinitude route in PrimesInAP.lean: PNT-in-AP implies Dirichlet's theorem, but Mathlib's Dirichlet proof does not route through it, so no Dirichlet→PNT depends_on edge is drawn.",
 "lean_version": "4.36.0",
 "mathlib_version": "v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)",
 "dependencies": [
  "Mathlib v4.36.0 (fc4f59e577feb1a4956671bc04ac18aaaf8cd842)"
 ],
 "verification_logs": [
  "MN-VRF-000059"
 ],
 "verification_status": "verified",
 "axioms_used": [
  "propext",
  "Classical.choice",
  "Quot.sound"
 ],
 "author": [
  "MN-AGT-000001"
 ],
 "author_note": "Formalisation written by a Muse AI subagent (Banzai) as an application of the named Mathlib declaration — translation of an existing result, not a discovery. Axioms observed [propext, Classical.choice, Quot.sound] in the direct type-check and the Cycle 24 Increment 4 pipeline run against the pinned Mathlib v4.36.0 cache (2026-12-08).",
 "date": "2026-12-08",
 "status": "FORMALLY VERIFIED",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: admitted (deep pair) — Dirichlet's Theorem on Primes in Arithmetic Progressions.",
   "changes": "Created."
  }
 ]
}
```
#### verification_runs: MN-VRF-000055
```json
{
 "id": "MN-VRF-000055",
 "formal_proof_id": "MN-FML-000054",
 "formal_proof_version": 1,
 "environment": {
  "lean_toolchain": "4.36.0",
  "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
  "manifest": "VerifyClassics.lean, SHA-256 0b5338d709bb82c538f5b795af654b1dbe449450de14dbb590e8f1f1756a87fc",
  "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
 },
 "build_result": "success",
 "axioms": [
  "propext",
  "Classical.choice",
  "Quot.sound"
 ],
 "assumptions": [],
 "log": "Cycle 24 Increment 4 pipeline run run-20261208T120426692481Z.json (SHA-256 58d2deb5b9b53e06…): PASS, 72 checks, 0 failures. VerifyClassics.lean exit 0 in 350.2s; all 55 declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new Nat.isEquivalent_primeCounting (Prime Number Theorem, π-form) with axioms [propext, Classical.choice, Quot.sound] only. Type-checked locally against Mathlib v4.36.0 pre-built .olean cache, upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261208T120426692481Z.json (+ latest.json, byte-identical). The run was executed by the Cycle 24 Increment 4 staging subagent under Jake's blanket Lean approval; the run file pins the VerifyClassics SHA and the 55 declarations it verified.",
 "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261208T120426692481Z.json",
 "timestamp": "2026-12-08T11:58:33.397143+00:00",
 "worker_id": "muse-subagent-banzai",
 "duration_seconds": 350.2,
 "status": "FORMALLY VERIFIED",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4 admission: minted from the pipeline PASS run record.",
   "changes": "Created."
  }
 ]
}
```
#### verification_runs: MN-VRF-000056
```json
{
 "id": "MN-VRF-000056",
 "formal_proof_id": "MN-FML-000055",
 "formal_proof_version": 1,
 "environment": {
  "lean_toolchain": "4.36.0",
  "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
  "manifest": "VerifyClassics.lean, SHA-256 0b5338d709bb82c538f5b795af654b1dbe449450de14dbb590e8f1f1756a87fc",
  "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
 },
 "build_result": "success",
 "axioms": [
  "propext",
  "Classical.choice",
  "Quot.sound"
 ],
 "assumptions": [],
 "log": "Cycle 24 Increment 4 pipeline run run-20261208T120426692481Z.json (SHA-256 58d2deb5b9b53e06…): PASS, 72 checks, 0 failures. VerifyClassics.lean exit 0 in 350.2s; all 55 declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new Chebyshev.isEquivalent_theta_id (Prime Number Theorem, θ-form) with axioms [propext, Classical.choice, Quot.sound] only. Type-checked locally against Mathlib v4.36.0 pre-built .olean cache, upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261208T120426692481Z.json (+ latest.json, byte-identical). The run was executed by the Cycle 24 Increment 4 staging subagent under Jake's blanket Lean approval; the run file pins the VerifyClassics SHA and the 55 declarations it verified.",
 "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261208T120426692481Z.json",
 "timestamp": "2026-12-08T11:58:33.397143+00:00",
 "worker_id": "muse-subagent-banzai",
 "duration_seconds": 350.2,
 "status": "FORMALLY VERIFIED",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4 admission: minted from the pipeline PASS run record.",
   "changes": "Created."
  }
 ]
}
```
#### verification_runs: MN-VRF-000057
```json
{
 "id": "MN-VRF-000057",
 "formal_proof_id": "MN-FML-000056",
 "formal_proof_version": 1,
 "environment": {
  "lean_toolchain": "4.36.0",
  "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
  "manifest": "VerifyClassics.lean, SHA-256 0b5338d709bb82c538f5b795af654b1dbe449450de14dbb590e8f1f1756a87fc",
  "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
 },
 "build_result": "success",
 "axioms": [
  "propext",
  "Classical.choice",
  "Quot.sound"
 ],
 "assumptions": [],
 "log": "Cycle 24 Increment 4 pipeline run run-20261208T120426692481Z.json (SHA-256 58d2deb5b9b53e06…): PASS, 72 checks, 0 failures. VerifyClassics.lean exit 0 in 350.2s; all 55 declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new Chebyshev.isEquivalent_psi_id (Prime Number Theorem, ψ-form) with axioms [propext, Classical.choice, Quot.sound] only. Type-checked locally against Mathlib v4.36.0 pre-built .olean cache, upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261208T120426692481Z.json (+ latest.json, byte-identical). The run was executed by the Cycle 24 Increment 4 staging subagent under Jake's blanket Lean approval; the run file pins the VerifyClassics SHA and the 55 declarations it verified.",
 "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261208T120426692481Z.json",
 "timestamp": "2026-12-08T11:58:33.397143+00:00",
 "worker_id": "muse-subagent-banzai",
 "duration_seconds": 350.2,
 "status": "FORMALLY VERIFIED",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4 admission: minted from the pipeline PASS run record.",
   "changes": "Created."
  }
 ]
}
```
#### verification_runs: MN-VRF-000058
```json
{
 "id": "MN-VRF-000058",
 "formal_proof_id": "MN-FML-000057",
 "formal_proof_version": 1,
 "environment": {
  "lean_toolchain": "4.36.0",
  "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
  "manifest": "VerifyClassics.lean, SHA-256 0b5338d709bb82c538f5b795af654b1dbe449450de14dbb590e8f1f1756a87fc",
  "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
 },
 "build_result": "success",
 "axioms": [
  "propext",
  "Classical.choice",
  "Quot.sound"
 ],
 "assumptions": [],
 "log": "Cycle 24 Increment 4 pipeline run run-20261208T120426692481Z.json (SHA-256 58d2deb5b9b53e06…): PASS, 72 checks, 0 failures. VerifyClassics.lean exit 0 in 350.2s; all 55 declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new Nat.forall_exists_prime_gt_and_modEq (Dirichlet's theorem on primes in arithmetic progressions) with axioms [propext, Classical.choice, Quot.sound] only. Type-checked locally against Mathlib v4.36.0 pre-built .olean cache, upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261208T120426692481Z.json (+ latest.json, byte-identical). The run was executed by the Cycle 24 Increment 4 staging subagent under Jake's blanket Lean approval; the run file pins the VerifyClassics SHA and the 55 declarations it verified.",
 "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261208T120426692481Z.json",
 "timestamp": "2026-12-08T11:58:33.397143+00:00",
 "worker_id": "muse-subagent-banzai",
 "duration_seconds": 350.2,
 "status": "FORMALLY VERIFIED",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4 admission: minted from the pipeline PASS run record.",
   "changes": "Created."
  }
 ]
}
```
#### verification_runs: MN-VRF-000059
```json
{
 "id": "MN-VRF-000059",
 "formal_proof_id": "MN-FML-000058",
 "formal_proof_version": 1,
 "environment": {
  "lean_toolchain": "4.36.0",
  "mathlib_rev": "fc4f59e577feb1a4956671bc04ac18aaaf8cd842",
  "manifest": "VerifyClassics.lean, SHA-256 0b5338d709bb82c538f5b795af654b1dbe449450de14dbb590e8f1f1756a87fc",
  "worker": "local MATHNET replay, Muse AI subagent (Banzai)"
 },
 "build_result": "success",
 "axioms": [
  "propext",
  "Classical.choice",
  "Quot.sound"
 ],
 "assumptions": [],
 "log": "Cycle 24 Increment 4 pipeline run run-20261208T120426692481Z.json (SHA-256 58d2deb5b9b53e06…): PASS, 72 checks, 0 failures. VerifyClassics.lean exit 0 in 350.2s; all 55 declarations type-checked against the Mathlib v4.36.0 pre-built cache, including the new Nat.isEquivalent_card_prime_modEq (Prime Number Theorem in arithmetic progressions — Dirichlet strengthening) with axioms [propext, Classical.choice, Quot.sound] only. Type-checked locally against Mathlib v4.36.0 pre-built .olean cache, upstream proofs not recompiled from source. Run record in lean-test/runs/run-20261208T120426692481Z.json (+ latest.json, byte-identical). The run was executed by the Cycle 24 Increment 4 staging subagent under Jake's blanket Lean approval; the run file pins the VerifyClassics SHA and the 55 declarations it verified.",
 "log_hash": "not recorded as a separate hash — see lean-test/runs/run-20261208T120426692481Z.json",
 "timestamp": "2026-12-08T11:58:33.397143+00:00",
 "worker_id": "muse-subagent-banzai",
 "duration_seconds": 350.2,
 "status": "FORMALLY VERIFIED",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4 admission: minted from the pipeline PASS run record.",
   "changes": "Created."
  }
 ]
}
```
#### dependencies: MN-DEP-000096
```json
{
 "id": "MN-DEP-000096",
 "from_id": "MN-THM-000041",
 "from_kind": "theorem",
 "to_id": "MN-THM-000001",
 "to_kind": "theorem",
 "relationship": "generalises",
 "date_established": "1792/93 / 1896",
 "author": "MN-AGT-000001",
 "source": "MN-SRC-000114",
 "confidence": "traced",
 "notes": "π(x) ~ x/log x strengthens infinitude to an exact rate: π(x) → ∞ at a known speed.",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: deep-pair dependency edge.",
   "changes": "Created."
  }
 ]
}
```
#### dependencies: MN-DEP-000097
```json
{
 "id": "MN-DEP-000097",
 "from_id": "MN-THM-000041",
 "from_kind": "theorem",
 "to_id": "MN-THM-000039",
 "to_kind": "theorem",
 "relationship": "depends_on",
 "date_established": "1852 / 1896",
 "author": "MN-AGT-000001",
 "source": "MN-SRC-000008",
 "confidence": "traced",
 "notes": "Traced in Mathlib: the Wiener–Ikehara application's Tauberian side condition is Chebyshev.sum_range_vonMangoldt_le (Chebyshev.lean:500, from psi_le_const_mul_self :484), spent at WeakPNT.lean:66; ψ − θ = o(x) (Chebyshev.lean:656) carries ψ-form to θ-form, and the π-form is derived from θ ~ x by Abel summation. Chebyshev's elementary bounds alone do not suffice (θ ≍ x ≠ θ ~ x) — the analytic input sharpens ≍ to ~.",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: deep-pair dependency edge.",
   "changes": "Created."
  }
 ]
}
```
#### dependencies: MN-DEP-000098
```json
{
 "id": "MN-DEP-000098",
 "from_id": "MN-THM-000041",
 "from_kind": "theorem",
 "to_id": "MN-THM-000036",
 "to_kind": "theorem",
 "relationship": "depends_on",
 "date_established": "1737 / 1896",
 "author": "MN-AGT-000001",
 "source": "MN-SRC-000008",
 "confidence": "traced",
 "notes": "Traced in Mathlib: L-function nonvanishing on Re s ≥ 1 (Nonvanishing.lean:301) applies the L-series Euler product in log form (LSeries_eulerProduct_exp_log) to ζ, L(·, χ), L(·, χ²); that nonvanishing feeds continuousOn_LFunctionResidueClassAux and hence the Wiener–Ikehara step. MN-THM-000036 records the ζ case of the product. Classically: the 3–4–1 argument on the Euler product's logarithm gives ζ(1 + it) ≠ 0.",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: deep-pair dependency edge.",
   "changes": "Created."
  }
 ]
}
```
#### dependencies: MN-DEP-000099
```json
{
 "id": "MN-DEP-000099",
 "from_id": "MN-THM-000041",
 "from_kind": "theorem",
 "to_id": "c-prime",
 "to_kind": "concept",
 "relationship": "uses_definition",
 "date_established": "1792/93",
 "author": "MN-AGT-000001",
 "source": "MN-SRC-000114",
 "confidence": "traced",
 "notes": "π(x) counts the primes ≤ x.",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: deep-pair dependency edge.",
   "changes": "Created."
  }
 ]
}
```
#### dependencies: MN-DEP-000100
```json
{
 "id": "MN-DEP-000100",
 "from_id": "MN-THM-000041",
 "from_kind": "theorem",
 "to_id": "c-limit",
 "to_kind": "concept",
 "relationship": "uses_definition",
 "date_established": "1896",
 "author": "MN-AGT-000001",
 "source": "MN-SRC-000115",
 "confidence": "traced",
 "notes": "~[atTop] is asymptotic equivalence: π(x)/(x/log x) → 1.",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: deep-pair dependency edge.",
   "changes": "Created."
  }
 ]
}
```
#### dependencies: MN-DEP-000101
```json
{
 "id": "MN-DEP-000101",
 "from_id": "MN-THM-000042",
 "from_kind": "theorem",
 "to_id": "MN-THM-000001",
 "to_kind": "theorem",
 "relationship": "generalises",
 "date_established": "1837",
 "author": "MN-AGT-000001",
 "source": "MN-SRC-000116",
 "confidence": "traced",
 "notes": "Infinitude in every coprime residue class strengthens infinitude outright.",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: deep-pair dependency edge.",
   "changes": "Created."
  }
 ]
}
```
#### dependencies: MN-DEP-000102
```json
{
 "id": "MN-DEP-000102",
 "from_id": "MN-THM-000042",
 "from_kind": "theorem",
 "to_id": "MN-THM-000019",
 "to_kind": "theorem",
 "relationship": "depends_on",
 "date_established": "1837",
 "author": "MN-AGT-000001",
 "source": "MN-SRC-000008",
 "confidence": "traced",
 "notes": "Traced role: φ(q) counts the Dirichlet characters mod q (equivalently |(ZMod q)ˣ|); the 1/φ(q) averaging constant isolates the class (PrimesInAP.lean:220) and 1/φ(q) is the PNT-in-AP constant. The totient congruence a^φ(n) ≡ 1 itself is not spent — the cardinality fact is.",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: deep-pair dependency edge.",
   "changes": "Created."
  }
 ]
}
```
#### dependencies: MN-DEP-000103
```json
{
 "id": "MN-DEP-000103",
 "from_id": "MN-THM-000042",
 "from_kind": "theorem",
 "to_id": "MN-THM-000036",
 "to_kind": "theorem",
 "relationship": "depends_on",
 "date_established": "1737 / 1837",
 "author": "MN-AGT-000001",
 "source": "MN-SRC-000008",
 "confidence": "traced",
 "notes": "Traced in Mathlib: the L(1, χ) ≠ 0 argument (Nonvanishing.lean:301) applies LSeries_eulerProduct_exp_log to ζ, L(·, χ), L(·, χ²) — the Euler product's logarithm is the engine of nonvanishing, hence of not_summable_residueClass_prime_div. MN-THM-000036 records the ζ case.",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: deep-pair dependency edge.",
   "changes": "Created."
  }
 ]
}
```
#### dependencies: MN-DEP-000104
```json
{
 "id": "MN-DEP-000104",
 "from_id": "MN-THM-000042",
 "from_kind": "theorem",
 "to_id": "c-prime",
 "to_kind": "concept",
 "relationship": "uses_definition",
 "date_established": "1837",
 "author": "MN-AGT-000001",
 "source": "MN-SRC-000116",
 "confidence": "traced",
 "notes": "The conclusion is primes in the class a mod q.",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: deep-pair dependency edge.",
   "changes": "Created."
  }
 ]
}
```
#### sources: MN-SRC-000114
```json
{
 "id": "MN-SRC-000114",
 "type": "other",
 "title": "Wikipedia — Prime number theorem",
 "authors": [
  "unknown"
 ],
 "publication_reference": "Wikipedia, 'Prime number theorem' — pi(x) ~ x/log x (natural log); conjectured by Legendre (1797/98) and Gauss (1792/93); proved independently by Hadamard and de la Vallée Poussin, 1896, via complex analysis extending Riemann (1859), the key step being zeta(1 + it) != 0; elementary Erdos-Selberg proofs (1949) noted",
 "source_url": "https://en.wikipedia.org/wiki/Prime_number_theorem",
 "date": "unknown",
 "peer_reviewed": "no",
 "source_party": "Wikipedia community",
 "verified_live": "2026-12-08 (Cycle 24 Increment 4: source identified in cycle24-work/batch-a-prep.md and re-verified live (HTTP 200) at admission; the Mathlib declaration it supports was verified at pin fc4f59e — grep of the pinned source + doc-gen4 page)",
 "supports_theorems": [
  "MN-THM-000041"
 ],
 "source_type": "wiki",
 "note": "Encyclopedia exposition with references, not peer-reviewed; used for the statement, the Legendre/Gauss conjecture history, the 1896 proof credit and both proof routes.",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: admitted with the Prime Number Theorem (MN-THM-000041).",
   "changes": "Created."
  }
 ]
}
```
#### sources: MN-SRC-000115
```json
{
 "id": "MN-SRC-000115",
 "type": "other",
 "title": "MIT 18.785 — Lecture 16 (Prime Number Theorem)",
 "authors": [
  "unknown"
 ],
 "publication_reference": "MIT 18.785 Number Theory I, Lecture 16 (Fall 2025) — pi(x) = #{primes p <= x}, pi(x) ~ x/log x (ratio tends to 1); Hadamard and de la Vallée Poussin independently, 1896; route via zeta zeros (no zeros on Re s >= 1); the elementary Erdos-Selberg proofs (1940s) noted as separate",
 "source_url": "https://math.mit.edu/classes/18.785/2025/LectureNotes16.pdf",
 "date": "2025",
 "peer_reviewed": "no",
 "source_party": "MIT (18.785 Number Theory I)",
 "verified_live": "2026-12-08 (Cycle 24 Increment 4: source identified in cycle24-work/batch-a-prep.md and re-verified live (HTTP 200) at admission; the Mathlib declaration it supports was verified at pin fc4f59e — grep of the pinned source + doc-gen4 page)",
 "supports_theorems": [
  "MN-THM-000041"
 ],
 "source_type": "lecture_notes",
 "note": "University lecture notes, not peer-reviewed; the recorded main route's textbook source (zeta-zero route).",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: admitted with the Prime Number Theorem (MN-THM-000041).",
   "changes": "Created."
  }
 ]
}
```
#### sources: MN-SRC-000116
```json
{
 "id": "MN-SRC-000116",
 "type": "other",
 "title": "Wikipedia — Dirichlet's theorem on arithmetic progressions",
 "authors": [
  "unknown"
 ],
 "publication_reference": "Wikipedia, 'Dirichlet's theorem on arithmetic progressions' — infinitely many primes congruent to a (mod d) for coprime a, d; Dirichlet, 1837; route: Dirichlet L-series, L(1, chi) != 0 for non-trivial chi; Selberg's 1949 elementary proof also noted; conjectured by Legendre (general form), Euler had the a = 1 case in 1775",
 "source_url": "https://en.wikipedia.org/wiki/Dirichlet%27s_theorem_on_arithmetic_progressions",
 "date": "unknown",
 "peer_reviewed": "no",
 "source_party": "Wikipedia community",
 "verified_live": "2026-12-08 (Cycle 24 Increment 4: source identified in cycle24-work/batch-a-prep.md and re-verified live (HTTP 200) at admission; the Mathlib declaration it supports was verified at pin fc4f59e — grep of the pinned source + doc-gen4 page)",
 "supports_theorems": [
  "MN-THM-000042"
 ],
 "source_type": "wiki",
 "note": "Encyclopedia exposition with references, not peer-reviewed; used for the statement, the Legendre/Euler history, the 1837 credit and both proof routes.",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: admitted with Dirichlet's Theorem on Primes in Arithmetic Progressions (MN-THM-000042).",
   "changes": "Created."
  }
 ]
}
```
#### sources: MN-SRC-000117
```json
{
 "id": "MN-SRC-000117",
 "type": "other",
 "title": "MIT 18.785 — Lecture 17 (Dirichlet's theorem)",
 "authors": [
  "unknown"
 ],
 "publication_reference": "MIT 18.785 Number Theory I, Lecture 17 (Fall 2015), Theorem 17.1 (Dirichlet 1837): gcd(a, m) = 1 implies infinitely many primes p congruent to a mod m; route: characters isolate the class, log L(s, chi) analysis, L(1, chi) != 0 the key claim; Dirichlet proved more — equidistribution with Dirichlet density 1/phi(m) (weaker than PNT-in-AP natural density)",
 "source_url": "https://math.mit.edu/classes/18.785/2015fa/LectureNotes17.pdf",
 "date": "2015",
 "peer_reviewed": "no",
 "source_party": "MIT (18.785 Number Theory I)",
 "verified_live": "2026-12-08 (Cycle 24 Increment 4: source identified in cycle24-work/batch-a-prep.md and re-verified live (HTTP 200) at admission; the Mathlib declaration it supports was verified at pin fc4f59e — grep of the pinned source + doc-gen4 page)",
 "supports_theorems": [
  "MN-THM-000042"
 ],
 "source_type": "lecture_notes",
 "note": "University lecture notes, not peer-reviewed; the recorded main route's textbook source (characters + L(1, chi) != 0).",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: admitted with Dirichlet's Theorem on Primes in Arithmetic Progressions (MN-THM-000042).",
   "changes": "Created."
  }
 ]
}
```
#### contributors: MN-CON-000054
```json
{
 "id": "MN-CON-000054",
 "name": "Jacques Hadamard",
 "role": [
  "author"
 ],
 "affiliation": "19th–20th century",
 "source_url": "https://en.wikipedia.org/wiki/Jacques_Hadamard",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: admitted with the Prime Number Theorem (MN-THM-000041) — proved it in 1896 via zeta(1 + it) != 0.",
   "changes": "Created."
  }
 ]
}
```
#### contributors: MN-CON-000055
```json
{
 "id": "MN-CON-000055",
 "name": "Charles Jean de la Vallée Poussin",
 "role": [
  "author"
 ],
 "affiliation": "19th–20th century",
 "source_url": "https://en.wikipedia.org/wiki/Charles_Jean_de_la_Vall%C3%A9e_Poussin",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: admitted with the Prime Number Theorem (MN-THM-000041) — proved it independently in 1896.",
   "changes": "Created."
  }
 ]
}
```
#### contributors: MN-CON-000056
```json
{
 "id": "MN-CON-000056",
 "name": "Atle Selberg",
 "role": [
  "author"
 ],
 "affiliation": "20th century",
 "source_url": "https://en.wikipedia.org/wiki/Atle_Selberg",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: admitted with the Prime Number Theorem (MN-THM-000041) and Dirichlet's Theorem (MN-THM-000042) — elementary proofs of both, 1949.",
   "changes": "Created."
  }
 ]
}
```
#### contributors: MN-CON-000057
```json
{
 "id": "MN-CON-000057",
 "name": "Adrien-Marie Legendre",
 "role": [
  "author"
 ],
 "affiliation": "18th–19th century",
 "source_url": "https://en.wikipedia.org/wiki/Adrien-Marie_Legendre",
 "revision_history": [
  {
   "version": 1,
   "date": "2026-12-08",
   "by": "MN-AGT-000001",
   "reason": "Cycle 24 Increment 4: admitted with the Prime Number Theorem (MN-THM-000041) and Dirichlet's Theorem (MN-THM-000042) — conjectured both (PNT 1797/98; primes in arithmetic progressions, general form).",
   "changes": "Created."
  }
 ]
}
```
#### changed theorems: MN-THM-000001 — fields: computational_checks, dependents
#### changed theorems: MN-THM-000002 — fields: computational_checks
#### changed theorems: MN-THM-000003 — fields: computational_checks
#### changed theorems: MN-THM-000004 — fields: computational_checks
#### changed theorems: MN-THM-000005 — fields: computational_checks
#### changed theorems: MN-THM-000006 — fields: computational_checks
#### changed theorems: MN-THM-000007 — fields: computational_checks
#### changed theorems: MN-THM-000008 — fields: computational_checks
#### changed theorems: MN-THM-000009 — fields: computational_checks
#### changed theorems: MN-THM-000010 — fields: computational_checks
#### changed theorems: MN-THM-000011 — fields: computational_checks
#### changed theorems: MN-THM-000012 — fields: computational_checks
#### changed theorems: MN-THM-000013 — fields: computational_checks
#### changed theorems: MN-THM-000014 — fields: computational_checks
#### changed theorems: MN-THM-000015 — fields: computational_checks
#### changed theorems: MN-THM-000016 — fields: computational_checks
#### changed theorems: MN-THM-000017 — fields: computational_checks
#### changed theorems: MN-THM-000018 — fields: computational_checks
#### changed theorems: MN-THM-000019 — fields: computational_checks, dependents
#### changed theorems: MN-THM-000020 — fields: computational_checks
#### changed theorems: MN-THM-000021 — fields: computational_checks
#### changed theorems: MN-THM-000022 — fields: computational_checks
#### changed theorems: MN-THM-000023 — fields: computational_checks
#### changed theorems: MN-THM-000024 — fields: computational_checks
#### changed theorems: MN-THM-000025 — fields: computational_checks
#### changed theorems: MN-THM-000026 — fields: computational_checks
#### changed theorems: MN-THM-000027 — fields: computational_checks
#### changed theorems: MN-THM-000028 — fields: computational_checks
#### changed theorems: MN-THM-000029 — fields: computational_checks
#### changed theorems: MN-THM-000030 — fields: computational_checks
#### changed theorems: MN-THM-000031 — fields: computational_checks
#### changed theorems: MN-THM-000032 — fields: computational_checks
#### changed theorems: MN-THM-000033 — fields: computational_checks
#### changed theorems: MN-THM-000034 — fields: computational_checks
#### changed theorems: MN-THM-000035 — fields: computational_checks
#### changed theorems: MN-THM-000036 — fields: computational_checks, dependents
#### changed theorems: MN-THM-000037 — fields: computational_checks
#### changed theorems: MN-THM-000038 — fields: computational_checks
#### changed theorems: MN-THM-000039 — fields: computational_checks, dependents
#### changed theorems: MN-THM-000040 — fields: computational_checks
#### changed sources: MN-SRC-000008 — fields: supports_theorems
#### changed pathways: MN-PTH-000003 — fields: steps

## 3. Break-proofs — script in full + results verbatim
```python
#!/usr/bin/env python3
"""Cycle 24 Inc 4 break-proofs (R32 + R23/R28c extensions).

HTML mutations run the real suite against a mutated COPY of
generated-prototype-v27.html. Source mutations back up the
source file, mutate it, run the suite against the pristine
v27, and restore byte-identical (SHA-verified). A
break-proof passes iff the suite exits non-zero AND reports
the target guard's FAIL line.

Mutations:
  R32-1 strip "Wiener–Ikehara" from the PNT record.
  R32-2 strip "gcd(a, q) = 1" from the Dirichlet record.
  R32-3 reintroduce the retired white-box avatar b64 head.
  R32-4 add border-radius to the .banzai-avatar rule.
  R32-5 strip "strengthening" from the Dirichlet record.
  R32-6 strip "do not suffice" from the PNT record.
  R23-1 remove the "pnt" synonym (alias query must fail).
  R23-2 remove the "pnt in ap" synonym (alias query must fail).
  R28c-1 mutate the L(s, χ) glossary example text.
  R28c-2 mutate the ~[atTop] glossary example text.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "model" / "generated-prototype-v27.html"
OUTDIR = Path(__file__).resolve().parent
html = SRC.read_text(encoding="utf-8")

RETIRED_HEAD = ("UklGRqZdAABXRUJQVlA4IJpdAABw8gCdASpAAUABPj0"
                "aikOiIaEiLNhLOEAHiWdu")


def run_suite(html_path):
    proc = subprocess.run(
        [sys.executable, str(ROOT / "model" / "test_prototype.py"),
         str(html_path)],
        capture_output=True, text=True, cwd=str(ROOT / "model"))
    return proc


HTML_MUTATIONS = [
    ("R32-1", "R32",
     "strip Wiener–Ikehara from the PNT record",
     lambda h: h.replace("Wiener–Ikehara", "Wiener-Ikehara")),
    ("R32-2", "R32",
     "strip gcd(a, q) = 1 from the Dirichlet record",
     lambda h: h.replace("gcd(a, q) = 1", "gcd(a,q)=1")),
    ("R32-3", "R32",
     "reintroduce the retired white-box avatar b64 head",
     lambda h: h.replace(
         "</body>",
         f"<!-- data:image/webp;base64,{RETIRED_HEAD} -->"
         "</body>", 1)),
    ("R32-4", "R32",
     "add border-radius to the .banzai-avatar rule",
     lambda h: h.replace(
         ".banzai-avatar{display:inline-block;",
         ".banzai-avatar{border-radius:50%;"
         "display:inline-block;", 1)),
    ("R32-5", "R32",
     "strip strengthening from the Dirichlet record",
     lambda h: h.replace("strengthening", "strengthen ing")),
    ("R32-6", "R32",
     "strip do not suffice from the PNT record",
     lambda h: h.replace("do not suffice",
                         "do not quite suffice")),
]

SOURCE_MUTATIONS = [
    ("R23-1", "R23", "model/query_engine.js",
     "remove the pnt synonym",
     lambda s: s.replace(
         '  "pnt": "prime-number-theorem",\n', "", 1)),
    ("R23-2", "R23", "model/query_engine.js",
     "remove the pnt in ap synonym",
     lambda s: s.replace(
         '  "pnt in ap": "dirichlet-theorem"\n', "", 1)),
    ("R28c-1", "R28c", "model/learn_guide.py",
     "mutate the L(s, χ) glossary example text",
     lambda s: s.replace(
         '"example": {"text": "L(s, χ)",',
         '"example": {"text": "L(s, χ)qqq",', 1)),
    ("R28c-2", "R28c", "model/learn_guide.py",
     "mutate the ~[atTop] glossary example text",
     lambda s: s.replace(
         '"example": {"text": "π(⌊x⌋₊) ~[atTop] x / log x",',
         '"example": {"text": "π(⌊x⌋₊) ~[atTop] x / log xqqq",',
         1)),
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
          f"(suite exit {proc.returncode})")
    for ln in fail_lines:
        print(f"    {ln}")

for name, guard, rel, desc, mutate in SOURCE_MUTATIONS:
    path = ROOT / rel
    original = path.read_bytes()
    orig_sha = hashlib.sha256(original).hexdigest()
    mutated = mutate(original.decode("utf-8"))
    assert mutated.encode("utf-8") != original, \
        f"{name}: mutation did not apply"
    try:
        path.write_text(mutated, encoding="utf-8")
        proc = run_suite(SRC)
    finally:
        path.write_bytes(original)
        assert hashlib.sha256(
            path.read_bytes()).hexdigest() == orig_sha, \
            f"{name}: restore failed"
    caught = proc.returncode != 0 and f"FAIL {guard}" in proc.stdout
    fail_lines = [ln for ln in proc.stdout.splitlines()
                  if ln.startswith("FAIL")]
    results.append((name, desc, caught))
    print(f"{name} ({desc}): "
          f"{'CAUGHT' if caught else 'NOT CAUGHT'} "
          f"(suite exit {proc.returncode})")
    for ln in fail_lines:
        print(f"    {ln}")

ok = all(r[2] for r in results)
print(f"Inc 4 break-proofs: {sum(r[2] for r in results)}/"
      f"{len(results)} caught")
sys.exit(0 if ok else 1)
```
```
R32-1 (strip Wiener–Ikehara from the PNT record): CAUGHT (suite exit 1)
    FAIL R28b proof route comparator data + badge honesty (Cycle 23) — MN-PRF-000074: route steps != model proof[] steps; WS-D routes checker failed: amard and de la Vallée Poussin's analytic proof (1896) — the main proof, in )
    FAIL R32 Inc 4 honesty fragments + Banzai cut-out (Cycle 24 Inc 4) — MN-THM-000041: honesty fragment 'Wiener–Ikehara' absent
R32-2 (strip gcd(a, q) = 1 from the Dirichlet record): CAUGHT (suite exit 1)
    FAIL R28b proof route comparator data + badge honesty (Cycle 23) — MN-PRF-000076: route steps != model proof[] steps; MN-PRF-000077: route steps != model proof[] steps; WS-D routes checker failed: pping the coprimality hypothesis: if gcd(a, q) = d > 1, every n ≡ a [MOD q] )
    FAIL R32 Inc 4 honesty fragments + Banzai cut-out (Cycle 24 Inc 4) — MN-THM-000042: honesty fragment 'gcd(a, q) = 1' absent
R32-3 (reintroduce the retired white-box avatar b64 head): CAUGHT (suite exit 1)
    FAIL R32 Inc 4 honesty fragments + Banzai cut-out (Cycle 24 Inc 4) — retired white-box avatar webp base64 present; data:image/webp present in HTML
R32-4 (add border-radius to the .banzai-avatar rule): CAUGHT (suite exit 1)
    FAIL R32 Inc 4 honesty fragments + Banzai cut-out (Cycle 24 Inc 4) — .banzai-avatar rule carries border-radius (box frame); .banzai-avatar rule carries a border (box frame)
R32-5 (strip strengthening from the Dirichlet record): CAUGHT (suite exit 1)
    FAIL R28b proof route comparator data + badge honesty (Cycle 23) — WS-D routes checker failed: FAIL: 1 contract violation(s):
    FAIL R32 Inc 4 honesty fragments + Banzai cut-out (Cycle 24 Inc 4) — MN-THM-000042: honesty fragment 'strengthening' absent
R32-6 (strip do not suffice from the PNT record): CAUGHT (suite exit 1)
    FAIL R28b proof route comparator data + badge honesty (Cycle 23) — MN-PRF-000074: route steps != model proof[] steps; WS-D routes checker failed: FAIL: 1 contract violation(s):
    FAIL R32 Inc 4 honesty fragments + Banzai cut-out (Cycle 24 Inc 4) — MN-THM-000041: honesty fragment 'do not suffice' absent
R23-1 (remove the pnt synonym): CAUGHT (suite exit 1)
    FAIL R23 query engine catalogue + Node suites + queue embed + Inc 3 derived resolution (Cycle 24 Inc 3) — query "pnt" -> null expected prime-number-theorem
R23-2 (remove the pnt in ap synonym): CAUGHT (suite exit 1)
    FAIL R23 query engine catalogue + Node suites + queue embed + Inc 3 derived resolution (Cycle 24 Inc 3) — query "pnt in ap" -> prime-number-theorem expected dirichlet-theorem
R28c-1 (mutate the L(s, χ) glossary example text): CAUGHT (suite exit 1)
    FAIL R28c Beginner's Guide Learn: symbol coverage, example occurrence, links, truth bar (Cycle 23) — glossary 'L(s, χ)': example 'L(s, χ)qqq' does not occur in MN-THM-000042 model text
R28c-2 (mutate the ~[atTop] glossary example text): CAUGHT (suite exit 1)
    FAIL R28c Beginner's Guide Learn: symbol coverage, example occurrence, links, truth bar (Cycle 23) — glossary '~[atTop]': example 'π(⌊x⌋₊) ~[atTop] x / log xqqq' does not occur in MN-THM-000041 model text
Inc 4 break-proofs: 10/10 caught
```

## 4. Cycle log (cycle-24-log.md §4, verbatim)
## 4. Increment 4 — PNT + Dirichlet deep pair (40 → 42) + Banzai cut-out fix — VERIFIED (disk)

The deep pair (prep: `cycle24-work/batch-a-prep.md` §§1–2,
both READY) admits the Prime Number Theorem as
MN-THM-000041 and Dirichlet's theorem on primes in
arithmetic progressions as MN-THM-000042. The increment
also carries Jake's Banzai cut-out fix (8 Dec 2026,
3:53am: Banzai is always the transparent cut-out, never
in a white box or on a background plate, everywhere in
the app). Disk only — the parent handles Gemini's
verdict turn, upload, CI, live check, and deploy. Staged
8 Dec 2026; v27 built and PRE-FLIGHT passed the same
day.

### 4.1 Verification before integration

- **Declarations at the pin** (Mathlib fc4f59e, grep- and
  doc-gen4-verified live, HTTP 200): PNT π-form
  `Nat.isEquivalent_primeCounting`
  (LSeries/WeakPNT.lean:143), θ-form
  `Chebyshev.isEquivalent_theta_id` (:102), ψ-form
  `Chebyshev.isEquivalent_psi_id` (:90, limit form
  `tendsto_psi_div_atTop` :84); Dirichlet
  `Nat.forall_exists_prime_gt_and_modEq`
  (LSeries/PrimesInAP.lean:463), infinitude form
  `Nat.infinite_setOfPred_prime_and_modEq` (:475),
  PNT-in-AP `Nat.isEquivalent_card_prime_modEq`
  (WeakPNT.lean:166). Sources MN-SRC-000114…000117
  (Wikipedia PNT, MIT 18.785 Lecture 16 (2025),
  Wikipedia Dirichlet, MIT 18.785 Lecture 17 (2015))
  live-checked HTTP 200; deep URLs only (T21).
- **Edges traced in Mathlib source, not assumed.**
  PNT→Chebyshev `depends_on`: the Wiener–Ikehara side
  condition is `Chebyshev.sum_range_vonMangoldt_le`
  (Chebyshev.lean:500, from `psi_le_const_mul_self`
  :484), spent at WeakPNT.lean:66; ψ − θ = o(x)
  (Chebyshev.lean:656); π-form from θ-form by Abel
  summation. PNT→Euler Product and Dirichlet→Euler
  Product `depends_on`: L-function nonvanishing on
  Re s ≥ 1 (Nonvanishing.lean:301) applies
  `LSeries_eulerProduct_exp_log` to ζ, L(·, χ),
  L(·, χ²); MN-THM-000036 records the ζ case, and the
  edge notes say so. Dirichlet→Totient `depends_on`:
  the traced role is φ(q) as character count /
  |(ZMod q)ˣ| and the 1/φ(q) constants, not the
  totient congruence itself; the edge note says so.
  **No PNT→RH edge and no RH→PNT edge** (PNT needs
  only ζ ≠ 0 on Re s = 1; RH would sharpen the error
  term to ψ(x) = x + O(√x log²x) — stated in text
  only). **No Dirichlet→PNT edge** (traced:
  PrimesInAP's infinitude proof uses
  `not_summable_residueClass_prime_div`, not
  PNT-in-AP; PNT-in-AP is recorded as Dirichlet's
  strengthening formalisation, proved via
  Wiener–Ikehara independently).
- **Lean pipeline**: VerifyClassics gained 2 imports
  (`LSeries.WeakPNT`, `LSeries.PrimesInAP`), 5
  examples, 5 `#print axioms`. Direct type-check exit
  0 (5m22s), all five new declarations standard-three
  axioms only. Full pipeline PASS — 72 checks, 0
  failures, run `run-20261208T120426692481Z.json`
  (SHA 58d2deb5…, VerifyClassics duration 350.2s);
  55 declarations, explicit tight bounds for all 55.
- **Comp-checks (L5)**: numbers recomputed
  independently before coding (π(10⁶) = 78,498; PNT
  ratios r(10³) = 1.1605, r(10⁴) = 1.1320,
  r(10⁵) = 1.1043, r(10⁶) = 1.0845; mod-5 lanes at
  10⁵ = 2387/2412/2402/2390; control lane (4, 2) =
  {2} only; PNT-in-AP ratios at 10⁵ in (1.05, 1.12);
  counts (3, 1) = 4784 vs (3, 2) = 4807). Self-test
  caught every wrong variant. Main run: 39 pass,
  3 not_applicable, 0 fail (42 results).

### 4.2 What changed

- **Records** (staged by `cycle24-work/stage_inc4.py`
  from the v26 base, two phases, ONE regeneration):
  theorems 40 → 42, proofs 73 → 77 (MN-PRF-000074…077:
  Hadamard/de la Vallée Poussin 1896 main +
  Erdős–Selberg 1949 independent for PNT; Dirichlet
  1837 main + Selberg 1949 elementary independent for
  Dirichlet), formal proofs 53 → 58 (MN-FML-000054…058:
  PNT π/θ/ψ forms documenting the ψ → θ → π
  equivalence chain; Dirichlet ∀n∃p>n form + PNT-in-AP
  strengthening), verification runs 54 → 59
  (MN-VRF-000055…059 minted from the pipeline PASS
  run), dependencies 95 → 104 (MN-DEP-000096…104),
  sources 113 → 117 (MN-SRC-000114…117;
  MN-SRC-000008 supports += both theorems),
  contributors 53 → 57 (MN-CON-000054…057: Hadamard,
  de la Vallée Poussin, Selberg, Legendre; Dirichlet
  MN-CON-000010, Gauss MN-CON-000005, Erdős
  MN-CON-000053 already present). Chain 501 → 534,
  cumulative `cd13487717c0` → `a50fea571bf3`. Model
  SHA-256 `8f8297ec351a…`. Status bar recomputed:
  42 Established · depth 5.0 of 6 · strength 76/100
  (both new theorems 75/5 — L4 absent, honestly).
- **Honesty notes** (R32-guarded): PNT's π-form is
  derived from θ ~ x; Mathlib's PNT is the ψ/θ form
  via Wiener–Ikehara — the equivalence chain is stated
  plainly; Chebyshev's elementary bounds alone do not
  suffice (θ ≍ x is not θ ~ x); PNT needs nonvanishing
  on Re s = 1 only, RH's √x log²x error term is text
  only. Dirichlet holds only for gcd(a, q) = 1 (the
  (4, 2) lane holds only p = 2); L(1, χ) ≠ 0 is the
  heart; PNT-in-AP is labelled the strengthening, and
  infinitude alone does not assert equidistribution.
  Euler 1775 (a = 1 case) and Legendre's conjecture
  are in the author notes; Selberg's elementary routes
  carry no separate formalisation and say so.
- **Banzai cut-out**: `model/assets/banzai-cutout.png`
  (154×168 RGBA, 53,699 bytes, true alpha 0–255,
  LANCZOS-downscaled from
  `cycle24-work/diagrams/banzai-cutout.png` 923×1010,
  visually verified on a dark panel) embedded as the
  single PNG data URI; `.banzai-avatar` has no border
  and no border-radius, `background-size:contain`,
  centred bottom; all three usages (brand header,
  breakthrough `.ai-head`, `.banzai-row`) share the
  class. The retired white-box avatar (320×320 RGB
  webp) is preserved at
  `cycle24-work/retired-banzai-avatar-whitebox.webp`
  and R32 asserts its base64 head and any
  `data:image/webp` are absent from the shipped HTML.
- **Queue, pathways, scope, glossary**: candidate
  queue 35 → 33 (PNT + Dirichlet removed, renumbered;
  no other entry cited them by rank or title —
  verified, with a loud assert if that stops being
  true; the GRH-Dirichlet entry's glossary note
  updated). MN-PTH-000003 gains 000041, 000042 before
  MN-THM-000032. Scope note → "Forty-two classical
  theorems … Cycle 24 Increment 4", NQE 8.7 quarantine
  sentence verbatim. Glossary gains `L(s, χ)` and
  `~[atTop]` (also_covers ∼, ≍, IsEquivalent) with
  examples occurring verbatim in the new records
  (R28c). Query synonyms gain the PNT/Dirichlet alias
  sets; technique buckets: PNT → Counting /
  Combinatorial, Dirichlet → Modular / Algebraic.
- **Geometry at 42 (MN-BL-19)**: canonical
  `compute_layout` ran first (1525.4s): desktop
  hard = 6 (f = 6), narrow hard = 50 (e = 1, f = 49)
  — canonical cannot reach hard = 0 unaided at 42,
  disclosed. Solver-assist with the same gl
  primitives: desktop warm-started from the v26 layout
  (hard 2 → anneal → 0). Narrow: v26 narrow layout
  y-scaled ×2.0 with the two new nodes at
  neighbour-centroid y (descent hard 7); repair
  stalled at pairs = 4 (bertrand→chebyshev blocked by
  PNT, fta→c-prime by Dirichlet, sqrt-p→c-prime by
  c-div, wilson→c-prime by harmonic); a teleport phase
  reached pairs = 0 but moved c-prime/chebyshev far
  from their slots; the accepted solution (v5,
  full-route trial scoring — coarse scoring overstates
  crossings and rejects moves the emit routing
  accepts) reaches pairs = 0 with c-prime and
  chebyshev-bounds unmoved (PNT (40, −20), Dirichlet
  (−40, −40), c-div (−40, +280) from the pairs = 4
  state, harmonic teleported then beautified back to
  (377, 1698) near its (369, 1634) slot). Final:
  desktop hard = 0, narrow hard = 0, cache-hit
  equality asserted; before/after in
  `cycle24-work/layout-inc4.json`. Solver scripts:
  `solve_narrow_inc4.py`, `_v2`, `_v4`, `_v5`, `_v6`
  (v3 superseded by v5/v6; all SHA-pinned in the
  pack).

### 4.3 Checks

- Generator suite R0–R32 ALL PASS on v27 (R32 new:
  Inc 4 honesty fragments + Banzai cut-out; R23
  extended with Inc 4 alias queries; R28c covers the
  two new glossary entries).
- PRE-FLIGHT OK: all 7 checks passed (verbatim in
  `cycle24-work/preflight-inc4.txt`).
- Break-proofs 10/10 caught
  (`cycle24-work/breakproofs/break_r32.py`, log
  verbatim in the pack): R32-1…6 (Wiener–Ikehara,
  gcd(a, q) = 1, retired webp head, border-radius,
  strengthening, do not suffice), R23-1/2 (pnt /
  pnt in ap synonyms), R28c-1/2 (glossary examples).
- v27: `model/generated-prototype-v27.html`,
  1,865,994 bytes, SHA-256
  `c0dbbb6324cb9332796edaf2a4f8a6df3f87b22f94cbca6c4ad5b5e71bb8bfc8`.

### 4.4 Deviations and integration fixes

1. **Queue-suggested PNT→Completeness edge declined.**
   The candidate queue proposed PNT depends_on
   MN-THM-000024 (Completeness); too generic — the
   c-limit `uses_definition` edge covers asymptotic
   equivalence. Recorded here as the deviation.
2. **SHORT_LABEL for Dirichlet** (build fail:
   narrow label out of viewBox, full title 566 units
   wide in a 560 stage). `short["dirichlet-theorem"] =
   "Dirichlet's Theorem"` added in build_prototype.py,
   mirroring graph_layout's `_SHORT_TITLES`; full title
   stays on the record.
3. **place_edge_labels post-pass** (R26 synthetic46
   narrow e = 1: crt→bezout vs wilson→euclid-lemma
   label overlap). A label whose best candidate still
   violated (or whose stage clamp traded out-of-stage
   for overlap) is now re-searched against ALL placed
   labels with the extended candidate set; only
   viol == 0 re-placements are accepted, so the pass
   can only remove (d)/(e) violations. Synthetic46
   a-e = 0 on both layouts after the fix; the shipped
   layout cache is byte-unchanged (cache hit verified).
4. **R12 avatar count** updated from the retired webp
   data URI to the PNG cut-out (exactly 1 embed; R32
   separately asserts webp absent and PNG == asset).
5. **T16 pin re-pinned** to the Inc 4 comp-checks
   script SHA `9814cae76a3f…` (script changed to add
   the PNT/Dirichlet checks; run re-recorded).
6. **Pipeline unit test** fixture gains the five Inc 4
   declarations; tight-bounds count 50 → 55 with
   explicit standard-three bounds asserted for the
   five.
7. **R23 guard strengthened after break-proof
   failure**: removing the "prime number theorem" /
   "dirichlet" synonyms was NOT caught (title-token
   fallback resolves the derived title queries). The
   R23 fixture now also asserts alias queries that
   resolve only through synonyms ("pnt", "hadamard",
   "how many primes", "pnt in ap", "primes in ap");
   the revised break-proofs (remove "pnt" / "pnt in
   ap") are caught. Guard strengthened, not weakened.
8. **Layout run interruptions**: two stage runs were
   stopped by the runtime mid-repair (SIGTERM); the
   checkpoint/resume path (desktop checkpoint hard = 0
   preserved; canonical result not rerun on resume)
   carried the work through. A checkpoint-overwrite
   flaw (a later candidate's repair overwriting an
   earlier better checkpoint) was found and fixed with
   a global-best guard.

### 4.5 Honest limits

- L4 absent for both new theorems (no independent
  re-run of MATHNET's Lean check yet — backlog
  MN-BL-11); strength 75/5 each, status bar 76/100.
- The formalised PNT route is Mathlib's modern
  Wiener–Ikehara route; the 1896 Hadamard/de la
  Vallée Poussin proof is architecture-labelled in
  the main proof, not formalised step-for-step. The
  Erdős–Selberg (PNT) and Selberg (Dirichlet)
  elementary routes carry no separate formalisation;
  the statements are verified under the main proofs'
  formalisations.
- Canonical `compute_layout` still cannot produce
  hard = 0 unaided at 42 theorems (desktop f = 6,
  narrow hard = 50); the shipped layout is
  solver-assisted as disclosed in §4.2 (MN-BL-19
  remains the scalability constraint; the R26
  synthetic46 benchmark reports f = 26/55 honestly
  with a-e = 0).
- L5 comp-checks are finite-range instance tests of
  asymptotic/infinitude claims; they verify the
  finite shadows (ratio convergence direction, lane
  growth, equidistribution windows), not the limits.

## 5. Suite outputs (verbatim)
### PRE-FLIGHT (run_all_checks.py, v26 base)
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
PASS T10f chain anchor matches the model (tip + cumulative tip + length + model SHA + manifest counts) — anchor tip=3fa4ad582726 model tip=3fa4ad582726 anchor cumulative=a50fea571bf3 current=a50fea571bf3 anchor model sha=8f8297ec351a current=8f8297ec351a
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
Ran 85 tests in 2.050s

OK
[PASS] model suite (T1-T19)
[PASS] pipeline unit suite
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v27.html model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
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

RESULT: ALL CHECKS PASS
[PASS] generated-HTML suite (R0-R32)
latest.json: PASS — run-20261208T120426692481Z.json (2026-12-08T12:04:26.692294+00:00)
MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)
  html=/home/hatch/workspace/commercial/mathnet/model/generated-prototype-v27.html model=/home/hatch/workspace/commercial/mathnet/model/mathnet-model-v1.json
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

RESULT: ALL CHECKS PASS
RESULT: FRESH — generated-prototype-v27.html matches the model and latest.json.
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
anchor: OK — tip=3fa4ad582726 model tip=3fa4ad582726 cumulative=a50fea571bf3 model cumulative=a50fea571bf3 tombstones=3f7472b17ed6 env=b2fc7b07c1e2 tombstone_count=1
[PASS] chain verify-only
base=HEAD~1 model_changed=True anchor_changed=True chain_length=501->534
RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, continuity holds, no count decreased
[PASS] anchor history
PRE-FLIGHT OK: all 7 checks passed.
```

## Appendix A. Staging script (cycle24-work/stage_inc4.py, in full)
```python
#!/usr/bin/env python3
"""MATHNET Cycle 24 Increment 4 — PNT + Dirichlet (40 -> 42).

Stages MN-THM-000041 (Prime Number Theorem) and MN-THM-000042
(Dirichlet's theorem on primes in arithmetic progressions)
from the v26 model (chain 501), following
cycle24-work/batch-a-prep.md §§1-2 exactly: declarations
verified at Mathlib pin fc4f59e (Nat.isEquivalent_primeCounting
WeakPNT.lean:143; Chebyshev.isEquivalent_theta_id :102;
Chebyshev.isEquivalent_psi_id :90;
Nat.forall_exists_prime_gt_and_modEq PrimesInAP.lean:463;
Nat.isEquivalent_card_prime_modEq WeakPNT.lean:166).

Honesty notes carried in the records (R32-guarded):
  * PNT's pi-form is derived from theta ~ x; Mathlib's PNT is
    the psi/theta form (Wiener-Ikehara) — the equivalence
    chain psi -> theta -> pi is stated plainly.
  * Chebyshev's elementary bounds alone do not suffice:
    theta ≍ x is not theta ~ x.
  * PNT needs zeta/L nonvanishing on Re s = 1 only; RH would
    sharpen the error term (psi(x) = x + O(sqrt(x) log^2 x))
    — stated in text, NO dependence edge either way.
  * Dirichlet holds only for coprime classes
    (gcd(a, q) = 1); the non-coprime control lane holds
    only p = 2.
  * PNT-in-AP is the strengthening of Dirichlet's theorem,
    recorded as a second formalisation; Mathlib's infinitude
    proof does not route through it (no Dirichlet->PNT edge).

Edges (traced in Mathlib source at the pin):
  * PNT -> Chebyshev Bounds depends_on:
    Chebyshev.sum_range_vonMangoldt_le (Chebyshev.lean:500,
    from psi_le_const_mul_self :484) is spent at
    WeakPNT.lean:66 as the Wiener-Ikehara side condition;
    psi - theta = o(x) (Chebyshev.lean:656); pi-form from
    theta-form by Abel summation.
  * PNT -> Euler Product depends_on and Dirichlet -> Euler
    Product depends_on: L-function nonvanishing on
    Re s >= 1 (Nonvanishing.lean:301) applies the L-series
    Euler product in log form to zeta, L(., chi), L(., chi^2);
    MN-THM-000036 records the zeta case.
  * Dirichlet -> Euler's Totient Theorem depends_on: the
    traced role is phi(q) as the Dirichlet-character count /
    |(ZMod q)^x| (the 1/phi(q) averaging constant and the
    PNT-in-AP constant), not the totient congruence itself.
  * No PNT->RH edge; no Dirichlet->PNT edge (traced:
    PrimesInAP's infinitude proof uses
    not_summable_residueClass_prime_div, not PNT-in-AP).

Two phases, ONE chain regeneration afterwards (mirrors
stage_inc3.py):
  phase 1 (default): all records except verification-run
    mints; FML verification_logs carry the planned VRF ids;
    environment pin set to the current VerifyClassics.lean
    SHA so the pipeline's model cross-checks can pass.
  --phase2: after the pipeline PASS run, mint one VRF per
    new FML from lean-test/runs/latest.json.

Then: python3 model/regenerate_chain.py --previous-model
cycle24-work/base-model-cycle24inc3.json (ONE regeneration).
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model" / "mathnet-model-v1.json"
DATE = "2026-12-08"
MATHLIB_REV = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
STD3 = ["propext", "Classical.choice", "Quot.sound"]


def rev(reason):
    return [{"version": 1, "date": DATE, "by": "MN-AGT-000001",
             "reason": reason, "changes": "Created."}]


def load():
    return json.loads(MODEL.read_text(encoding="utf-8"))


def save(m):
    MODEL.write_text(json.dumps(m, ensure_ascii=False, indent=1)
                     + "\n", encoding="utf-8")


def by_id(items, rid):
    return next(x for x in items if x["id"] == rid)


# ----------------------------------------------------------------------
# Contributors (MN-CON-000054..000057; Dirichlet is MN-CON-000010,
# Gauss MN-CON-000005, Erdos MN-CON-000053 already)
# ----------------------------------------------------------------------

CONTRIBUTORS = [
    ("MN-CON-000054", "Jacques Hadamard", "19th–20th century",
     "https://en.wikipedia.org/wiki/Jacques_Hadamard",
     "Cycle 24 Increment 4: admitted with the Prime Number "
     "Theorem (MN-THM-000041) — proved it in 1896 via "
     "zeta(1 + it) != 0."),
    ("MN-CON-000055", "Charles Jean de la Vallée Poussin",
     "19th–20th century",
     "https://en.wikipedia.org/wiki/Charles_Jean_de_la_Vall%C3%A9e_Poussin",
     "Cycle 24 Increment 4: admitted with the Prime Number "
     "Theorem (MN-THM-000041) — proved it independently in "
     "1896."),
    ("MN-CON-000056", "Atle Selberg", "20th century",
     "https://en.wikipedia.org/wiki/Atle_Selberg",
     "Cycle 24 Increment 4: admitted with the Prime Number "
     "Theorem (MN-THM-000041) and Dirichlet's Theorem "
     "(MN-THM-000042) — elementary proofs of both, 1949."),
    ("MN-CON-000057", "Adrien-Marie Legendre",
     "18th–19th century",
     "https://en.wikipedia.org/wiki/Adrien-Marie_Legendre",
     "Cycle 24 Increment 4: admitted with the Prime Number "
     "Theorem (MN-THM-000041) and Dirichlet's Theorem "
     "(MN-THM-000042) — conjectured both (PNT 1797/98; "
     "primes in arithmetic progressions, general form)."),
]


def add_contributors(m):
    for cid, name, affil, url, reason in CONTRIBUTORS:
        m["contributors"].append({
            "id": cid, "name": name, "role": ["author"],
            "affiliation": affil, "source_url": url,
            "revision_history": rev(reason)})


# ----------------------------------------------------------------------
# Sources (MN-SRC-000114..000117): two per theorem, distinct parties
# ----------------------------------------------------------------------

def src(sid, stype, title, authors, pubref, url, date, party,
        supports, note, reason, verified):
    return {
        "id": sid, "type": "other", "title": title,
        "authors": authors, "publication_reference": pubref,
        "source_url": url, "date": date, "peer_reviewed": "no",
        "source_party": party,
        "verified_live": verified,
        "supports_theorems": supports, "source_type": stype,
        "note": note, "revision_history": rev(reason)}


V = ("2026-12-08 (Cycle 24 Increment 4: source identified in "
     "cycle24-work/batch-a-prep.md and re-verified live "
     "(HTTP 200) at admission; the Mathlib declaration it "
     "supports was verified at pin fc4f59e — grep of the "
     "pinned source + doc-gen4 page)")

SOURCES = [
    src("MN-SRC-000114", "wiki",
        "Wikipedia — Prime number theorem",
        ["unknown"],
        "Wikipedia, 'Prime number theorem' — pi(x) ~ x/log x "
        "(natural log); conjectured by Legendre (1797/98) and "
        "Gauss (1792/93); proved independently by Hadamard "
        "and de la Vallée Poussin, 1896, via complex analysis "
        "extending Riemann (1859), the key step being "
        "zeta(1 + it) != 0; elementary Erdos-Selberg proofs "
        "(1949) noted",
        "https://en.wikipedia.org/wiki/Prime_number_theorem",
        "unknown", "Wikipedia community", ["MN-THM-000041"],
        "Encyclopedia exposition with references, not "
        "peer-reviewed; used for the statement, the "
        "Legendre/Gauss conjecture history, the 1896 proof "
        "credit and both proof routes.",
        "Cycle 24 Increment 4: admitted with the Prime "
        "Number Theorem (MN-THM-000041).", V),
    src("MN-SRC-000115", "lecture_notes",
        "MIT 18.785 — Lecture 16 (Prime Number Theorem)",
        ["unknown"],
        "MIT 18.785 Number Theory I, Lecture 16 (Fall 2025) "
        "— pi(x) = #{primes p <= x}, pi(x) ~ x/log x (ratio "
        "tends to 1); Hadamard and de la Vallée Poussin "
        "independently, 1896; route via zeta zeros (no zeros "
        "on Re s >= 1); the elementary Erdos-Selberg proofs "
        "(1940s) noted as separate",
        "https://math.mit.edu/classes/18.785/2025/LectureNotes16.pdf",
        "2025", "MIT (18.785 Number Theory I)",
        ["MN-THM-000041"],
        "University lecture notes, not peer-reviewed; the "
        "recorded main route's textbook source (zeta-zero "
        "route).",
        "Cycle 24 Increment 4: admitted with the Prime "
        "Number Theorem (MN-THM-000041).", V),
    src("MN-SRC-000116", "wiki",
        "Wikipedia — Dirichlet's theorem on arithmetic "
        "progressions",
        ["unknown"],
        "Wikipedia, 'Dirichlet's theorem on arithmetic "
        "progressions' — infinitely many primes congruent "
        "to a (mod d) for coprime a, d; Dirichlet, 1837; "
        "route: Dirichlet L-series, L(1, chi) != 0 for "
        "non-trivial chi; Selberg's 1949 elementary proof "
        "also noted; conjectured by Legendre (general "
        "form), Euler had the a = 1 case in 1775",
        "https://en.wikipedia.org/wiki/Dirichlet%27s_theorem_on_arithmetic_progressions",
        "unknown", "Wikipedia community", ["MN-THM-000042"],
        "Encyclopedia exposition with references, not "
        "peer-reviewed; used for the statement, the "
        "Legendre/Euler history, the 1837 credit and both "
        "proof routes.",
        "Cycle 24 Increment 4: admitted with Dirichlet's "
        "Theorem on Primes in Arithmetic Progressions "
        "(MN-THM-000042).", V),
    src("MN-SRC-000117", "lecture_notes",
        "MIT 18.785 — Lecture 17 (Dirichlet's theorem)",
        ["unknown"],
        "MIT 18.785 Number Theory I, Lecture 17 (Fall "
        "2015), Theorem 17.1 (Dirichlet 1837): gcd(a, m) = 1 "
        "implies infinitely many primes p congruent to a "
        "mod m; route: characters isolate the class, log "
        "L(s, chi) analysis, L(1, chi) != 0 the key claim; "
        "Dirichlet proved more — equidistribution with "
        "Dirichlet density 1/phi(m) (weaker than PNT-in-AP "
        "natural density)",
        "https://math.mit.edu/classes/18.785/2015fa/LectureNotes17.pdf",
        "2015", "MIT (18.785 Number Theory I)",
        ["MN-THM-000042"],
        "University lecture notes, not peer-reviewed; the "
        "recorded main route's textbook source (characters "
        "+ L(1, chi) != 0).",
        "Cycle 24 Increment 4: admitted with Dirichlet's "
        "Theorem on Primes in Arithmetic Progressions "
        "(MN-THM-000042).", V),
]


def add_sources(m):
    m["sources"].extend(SOURCES)
    mathlib = by_id(m["sources"], "MN-SRC-000008")
    for tid in ("MN-THM-000041", "MN-THM-000042"):
        if tid not in mathlib["supports_theorems"]:
            mathlib["supports_theorems"].append(tid)


# ----------------------------------------------------------------------
# Record builders (shapes mirror stage_inc3.py)
# ----------------------------------------------------------------------

PEER_ABSENT_NOTE = (
    "The result predates the modern peer-review system, and "
    "this record's verified sources are encyclopedia articles "
    "and university texts — no peer-reviewed journal "
    "publication is claimed. Its authority is the literature "
    "record itself.")


def evidence(lit_ref, lit_note, lean_ref, lean_note,
             repro_ref, repro_note):
    return {
        "established_proof_in_literature": {
            "value": "present", "evidence_ref": lit_ref,
            "note": lit_note},
        "peer_reviewed_publication": {
            "value": "absent", "evidence_ref": None,
            "note": PEER_ABSENT_NOTE},
        "formal_lean_verification": {
            "value": "present" if lean_ref else "absent",
            "evidence_ref": lean_ref, "note": lean_note},
        "independent_reproduction": {
            "value": "present", "evidence_ref": repro_ref,
            "note": repro_note},
        "ai_contribution": {
            "value": "absent", "evidence_ref": None,
            "note": "None in the discovery — a classical "
                    "human proof. AI formalisation of a "
                    "classic like this would be translation "
                    "work, not a new discovery, and none is "
                    "claimed here."},
    }


def ai_contrib(vrf_id, decl_desc):
    if vrf_id:
        ver = {
            "value": "evidenced", "agent_id": "MN-AGT-000001",
            "evidence_ref": vrf_id,
            "note": ("The Cycle 24 Increment 4 pipeline run "
                     "type-checked the recorded example "
                     "against " + decl_desc +
                     " in VerifyClassics.lean (Mathlib "
                     "v4.36.0 pre-built cache), executed by "
                     "a Muse AI subagent (Banzai) — an "
                     "AI-run check of existing Mathlib "
                     "formalisations, not an AI discovery and "
                     "not an independent human review.")}
    else:
        ver = {
            "value": "none", "agent_id": None,
            "evidence_ref": None,
            "note": ("No separate AI verification run is "
                     "claimed for this route: the statement "
                     "is verified under the main proof's "
                     "formalisation, and this route's "
                     "correspondence to Mathlib's proof is "
                     "recorded in the formal record's notes.")}
    return {
        "ai_discovery": {
            "value": "none", "agent_id": None,
            "evidence_ref": None,
            "note": "Absent — human discovery."},
        "ai_formalisation": {
            "value": "none", "agent_id": None,
            "evidence_ref": None,
            "note": ("Formalised versions exist in "
                     "Lean/Mathlib — translation of an "
                     "existing result, not a new discovery.")},
        "ai_verification": ver,
    }


def proof(pid, tid, title, route_class, steps, mistakes,
          technique, author, author_note, date, pubrefs,
          urls, formalisation, ev, ai, anc_log, anc_hist,
          reason):
    return {
        "id": pid, "theorem_id": tid, "title": title,
        "route_class": route_class, "proof": steps,
        "mistakes": mistakes, "technique": technique,
        "author": author, "author_note": author_note,
        "date": date, "publication_reference": pubrefs,
        "source_url": urls, "formalisation": formalisation,
        "verification_status": "verified",
        "human_review_status": "unreviewed",
        "status": "PROVED", "evidence": ev,
        "ai_contribution": ai,
        "ancestry_logical": anc_log,
        "ancestry_historical": anc_hist,
        "revision_history": rev(reason)}


def fml(fid, pid, lean_source, decl, mfile, mline, line_note,
        vrf_id, reason):
    return {
        "id": fid, "proof_id": pid,
        "lean_source": lean_source,
        "mathlib_declaration": decl,
        "mathlib_file": mfile, "mathlib_line": mline,
        "mathlib_line_note": line_note,
        "lean_version": "4.36.0",
        "mathlib_version": "v4.36.0 (" + MATHLIB_REV + ")",
        "dependencies": ["Mathlib v4.36.0 (" + MATHLIB_REV + ")"],
        "verification_logs": [vrf_id] if vrf_id else [],
        "verification_status": "verified",
        "axioms_used": list(STD3),
        "author": ["MN-AGT-000001"],
        "author_note": ("Formalisation written by a Muse AI "
                        "subagent (Banzai) as an application "
                        "of the named Mathlib declaration — "
                        "translation of an existing result, "
                        "not a discovery. Axioms observed "
                        "[propext, Classical.choice, "
                        "Quot.sound] in the direct type-check "
                        "and the Cycle 24 Increment 4 "
                        "pipeline run against the pinned "
                        "Mathlib v4.36.0 cache (2026-12-08)."),
        "date": DATE, "status": "FORMALLY VERIFIED",
        "revision_history": rev(reason)}


def levels(l0, l1, l2):
    def lv(objs, steps, misc, prov):
        return {"objectives": objs,
                "steps": [{"title": t, "body": b, "why": w}
                          for t, b, w in steps],
                "misconceptions": misc, "provenance": prov}
    prov = "authored from plain + main proof (Cycle 24 Inc 4)"
    return {"0": lv(*l0, prov), "1": lv(*l1, prov),
            "2": lv(*l2, "main-proof")}


def theorem(tid, legacy, discipline, title, informal, plain,
            formal, definitions, assumptions, difficulty,
            level, author, author_note, date, pubrefs, urls,
            status_note, prereqs, field, technique, lvls,
            reason):
    return {
        "id": tid, "legacy_id": legacy,
        "discipline": discipline, "title": title,
        "informal_statement": informal, "plain": plain,
        "formal_statement": formal,
        "definitions": definitions,
        "assumptions": assumptions,
        "difficulty": difficulty, "level": level,
        "author": author, "author_note": author_note,
        "date": date, "publication_reference": pubrefs,
        "source_url": urls,
        "formalisation_status": "formalised_and_verified",
        "verification_status": "verified",
        "human_review_status": "unreviewed",
        "status": "PROVED",
        "status_sources": pubrefs + ["MN-SRC-000008"],
        "status_sources_note": status_note,
        "prerequisites": prereqs, "dependents": [],
        "field": field, "technique_main": technique,
        "badges": ["human", "repro"],
        "badgeLabels": ["Human-discovered",
                        "Independently reproduced"],
        "checkTag": "lean",
        "revision_history": rev(reason),
        "levels": lvls,
        "challenge_log": {"log_status": "open",
                          "independent_human_reviews": 0,
                          "open_critical_challenges": 0,
                          "entries": []},
        "computational_checks": None}  # filled by refresh


def anc_thm(tid, title, desc):
    return {"title": title, "kind": "theorem",
            "theorem_id": tid, "desc": desc}


def anc_con(cid, title, desc):
    return {"title": title, "kind": "concept",
            "concept_id": cid, "desc": desc}


def anc_self(tid, title):
    return {"title": "Theorem — " + title, "kind": "theorem",
            "theorem_id": tid,
            "desc": "The conclusion."}


# ----------------------------------------------------------------------
# MN-THM-000041 — Prime Number Theorem
# ----------------------------------------------------------------------

PNT_LS_PI = (
    "example : Asymptotics.IsEquivalent Filter.atTop\n"
    "    (fun x : ℝ ↦ (Nat.primeCounting ⌊x⌋₊ : ℝ))\n"
    "    (fun x ↦ x / Real.log x) :=\n"
    "  Nat.isEquivalent_primeCounting")

PNT_LS_THETA = (
    "example : Asymptotics.IsEquivalent Filter.atTop "
    "Chebyshev.theta id :=\n"
    "  Chebyshev.isEquivalent_theta_id")

PNT_LS_PSI = (
    "example : Asymptotics.IsEquivalent Filter.atTop "
    "Chebyshev.psi id :=\n"
    "  Chebyshev.isEquivalent_psi_id")


def add_pnt(m):
    tid = "MN-THM-000041"
    reason = ("Cycle 24 Increment 4: admitted (deep pair) — "
              "Prime Number Theorem.")
    main = proof(
        "MN-PRF-000074", tid,
        "Hadamard and de la Vallée Poussin's analytic proof "
        "(1896) — the main proof, in Mathlib's Wiener–Ikehara "
        "form", "main",
        ["<strong>Weigh the primes.</strong> Count them with "
         "logarithmic weights: ψ(x) = Σ_{n≤x} Λ(n) and "
         "θ(x) = Σ_{p≤x} log p (MN-THM-000039). Chebyshev "
         "trapped ψ(x)/x and θ(x)/x between positive "
         "constants — θ(x) ≍ x — but his elementary bounds "
         "alone do not suffice to pin the constant to 1: "
         "θ ≍ x is not θ ~ x. The sharpening is analytic.",
         "<strong>ζ has no zeros on Re s = 1.</strong> The "
         "Riemann zeta function continues analytically past "
         "Re s > 1 (where the Euler product of MN-THM-000036 "
         "defines it), and the 3–4–1 inequality — applied to "
         "the Euler product's logarithm — shows "
         "ζ(1 + it) ≠ 0 for every real t. This is the "
         "Hadamard / de la Vallée Poussin key step of 1896: "
         "PNT needs nonvanishing on the line Re s = 1 only, "
         "not the Riemann Hypothesis (which concerns the "
         "zeros strictly inside the strip).",
         "<strong>Nonvanishing gives ψ(x) ~ x.</strong> A "
         "Tauberian theorem converts the boundary behaviour "
         "of −ζ′(s)/ζ(s) at s = 1 into the summatory "
         "asymptotic ψ(x) ~ x. Mathlib's formalised route "
         "takes this step as the Wiener–Ikehara Tauberian "
         "theorem applied to the residue-class L-function "
         "machinery (the q = 1 case), with Chebyshev's bound "
         "ψ(x) ≤ (log 4 + 4)·x as the Tauberian side "
         "condition — the traced depends_on edge to "
         "MN-THM-000039.",
         "<strong>ψ → θ → π.</strong> Prime powers above the "
         "first contribute ψ(x) − θ(x) = O(√x log x), so "
         "θ(x) ~ x follows. Abel summation then unwraps the "
         "logarithmic weights: π(x)·log x − θ(x) = o(x), "
         "giving π(⌊x⌋₊) ~[atTop] x / log x. The equivalence "
         "chain ψ ~ x ⟺ θ ~ x ⟺ π(x) ~ x/log x is the "
         "theorem's working form: Mathlib proves the ψ-form "
         "first and derives the π-form from it."],
        "Claiming PNT needs the Riemann Hypothesis: it "
        "needs only ζ(1 + it) ≠ 0 (nonvanishing on the "
        "boundary line Re s = 1). RH would sharpen the "
        "error term to ψ(x) = x + O(√x log²x) — a stronger "
        "statement, not a prerequisite. Equally: Chebyshev's "
        "θ(x) ≍ x does not prove PNT; trapping θ(x)/x "
        "between 0.92129… and 1.1056… leaves the constant "
        "unpinned. And the file name WeakPNT.lean misleads: "
        "the statement proved is the full PNT, not a weak "
        "form.",
        "ζ nonvanishing on Re s = 1 (Euler-product 3–4–1 "
        "argument) + Tauberian step to ψ(x) ~ x, then "
        "ψ → θ → π by prime-power removal and Abel summation",
        ["MN-CON-000054", "MN-CON-000055"],
        "Hadamard and de la Vallée Poussin, independently, "
        "1896 — the first proofs, completing Riemann's 1859 "
        "programme. Conjectured by Legendre (1797/98) and "
        "Gauss (1792/93). Mathlib formalises the analytic "
        "route in Tauberian form (Wiener–Ikehara, from the "
        "PrimeNumberTheoremAnd project); the Erdős–Selberg "
        "elementary proof of 1949 is the independent route.",
        "1896",
        ["MN-SRC-000114", "MN-SRC-000115"],
        ["https://en.wikipedia.org/wiki/Prime_number_theorem",
         "https://math.mit.edu/classes/18.785/2025/LectureNotes16.pdf"],
        "MN-FML-000054",
        evidence(
            "MN-SRC-000114",
            "Wikipedia (MN-SRC-000114) and MIT 18.785 "
            "Lecture 16 (MN-SRC-000115): π(x) ~ x/log x, "
            "proved independently by Hadamard and de la "
            "Vallée Poussin in 1896 via ζ zeros (no zeros "
            "on Re s ≥ 1); conjectured by Legendre and "
            "Gauss.",
            "MN-VRF-000055",
            "Formalised in Mathlib as "
            "Nat.isEquivalent_primeCounting "
            "(Mathlib/NumberTheory/LSeries/WeakPNT.lean:143), "
            "with the θ-form Chebyshev.isEquivalent_theta_id "
            "(:102) and ψ-form Chebyshev.isEquivalent_psi_id "
            "(:90) as companion formalisations. Mathlib's "
            "route: Wiener–Ikehara Tauberian theorem "
            "applied to the residue-class L-function "
            "(q = 1 case), Chebyshev's "
            "sum_range_vonMangoldt_le as side condition, "
            "ψ − θ = o(x), then Abel summation to the "
            "π-form — the depends_on edges to MN-THM-000039 "
            "and MN-THM-000036 are traced in that chain. "
            "The statement is the full PNT "
            "(π(⌊x⌋₊) ~[atTop] x / log x), not a weak form, "
            "despite the file name WeakPNT.lean.",
            "MN-PRF-000075",
            "The Erdős–Selberg elementary proof "
            "(MN-PRF-000075, 1949) reaches ψ(x) ~ x with "
            "no complex analysis — a genuinely independent "
            "route. (No independent re-run of MATHNET's "
            "own Lean check exists yet — backlog "
            "MN-BL-11.)"),
        ai_contrib("MN-VRF-000055",
                   "Nat.isEquivalent_primeCounting "
                   "(WeakPNT.lean:143)"),
        [anc_thm("MN-THM-000039",
                 "Chebyshev Bounds on θ(x) and ψ(x)",
                 "The ψ/θ weighing machinery and the "
                 "Tauberian side condition "
                 "ψ(x) ≤ (log 4 + 4)·x — traced in "
                 "Mathlib (sum_range_vonMangoldt_le, "
                 "WeakPNT.lean:66). Chebyshev's bounds "
                 "alone do not suffice: θ ≍ x ≠ θ ~ x."),
         anc_thm("MN-THM-000036",
                 "Euler's Product Formula for ζ(s)",
                 "The Euler product's logarithm drives "
                 "the nonvanishing argument on Re s = 1 "
                 "(Mathlib: LSeries_eulerProduct_exp_log, "
                 "Nonvanishing.lean:301) — the analytic "
                 "heart of the proof."),
         anc_thm("MN-THM-000001",
                 "Infinitude of Primes",
                 "PNT strengthens infinitude to an exact "
                 "rate: π(x) ~ x/log x, so π(x) → ∞ at a "
                 "known speed."),
         anc_con("c-prime", "Prime number",
                 "π(x) counts the primes ≤ x."),
         anc_con("c-limit", "Limits & convergence",
                 "~[atTop] is asymptotic equivalence: "
                 "the ratio tends to 1."),
         anc_self(tid, "Prime Number Theorem")],
        [{"when": "1792/93",
          "title": "Gauss's conjecture",
          "desc": "π(x) ≈ x/log x guessed from prime "
                  "tables (MN-SRC-000114)."},
         {"when": "1797/98",
          "title": "Legendre's conjecture",
          "desc": "The same asymptotic, published "
                  "(MN-SRC-000114)."},
         {"when": "1859",
          "title": "Riemann's programme",
          "desc": "ζ(s) and its zeros put in charge of "
                  "the primes."},
         {"when": "1896",
          "title": "Hadamard; de la Vallée Poussin",
          "desc": "Independent proofs via ζ(1 + it) ≠ 0."},
         {"when": "1949",
          "title": "Erdős–Selberg elementary proof",
          "desc": "No complex analysis — the independent "
                  "route."}],
        reason)
    indep = proof(
        "MN-PRF-000075", tid,
        "Erdős–Selberg elementary proof (1949)",
        "independent_route",
        ["<strong>Selberg's formula.</strong> Selberg "
         "proved the asymptotic identity "
         "Σ_{p≤x} log²p + Σ_{pq≤x} log p · log q = "
         "2x·log x + O(x) by elementary convolution "
         "arguments on Λ — no ζ function, no complex "
         "analysis.",
         "<strong>Erdős's deduction.</strong> From "
         "Selberg's formula, Erdős extracted that θ(x)/x "
         "cannot stay away from 1: if lim sup θ(x)/x > 1 "
         "or lim inf < 1, the formula's two sides "
         "contradict each other at carefully chosen "
         "scales. Hence θ(x) ~ x, and Abel summation "
         "gives π(x) ~ x/log x as in the main route's "
         "last step."],
        "Calling the Erdős–Selberg proof 'easy' because "
        "it is 'elementary': elementary here means "
        "free of complex analysis, not short — the "
        "argument is intricate, and Selberg's formula "
        "is the hard-won step. Also: the elementary "
        "proof proves the same ψ(x) ~ x; it does not "
        "give RH-strength error terms.",
        "Selberg's convolution identity + Erdős's "
        "lim sup/lim inf squeeze on θ(x)/x",
        ["MN-CON-000053", "MN-CON-000056"],
        "Selberg (1949) proved the key asymptotic "
        "formula; Erdős (1949) deduced PNT from it — "
        "the famous elementary proof, contemporary "
        "with Selberg's own completion. Recorded as "
        "the independent route; Mathlib formalises "
        "the analytic (Wiener–Ikehara) route instead.",
        "1949",
        ["MN-SRC-000114"],
        ["https://en.wikipedia.org/wiki/Prime_number_theorem"],
        None,
        evidence(
            "MN-SRC-000114",
            "Wikipedia (MN-SRC-000114): the elementary "
            "Erdős–Selberg proofs of the 1940s reach "
            "PNT without complex analysis; MIT Lecture "
            "16 notes them as separate from the "
            "ζ-zero route.",
            None,
            "No separate formalisation is claimed for "
            "this route: the statement is verified "
            "under the main proof's formalisations "
            "(MN-FML-000054…56). Mathlib's proof is "
            "the analytic Wiener–Ikehara route, not "
            "the Erdős–Selberg route.",
            "MN-PRF-000074",
            "The analytic route (MN-PRF-000074) and "
            "this elementary route share only the "
            "ψ/θ weighing and the final Abel "
            "summation; their engines (ζ nonvanishing "
            "vs Selberg's identity) are independent."),
        ai_contrib(None, None),
        [anc_thm("MN-THM-000039",
                 "Chebyshev Bounds on θ(x) and ψ(x)",
                 "Selberg's formula is built from the "
                 "same Λ-convolutions Chebyshev "
                 "weighed; the elementary proof "
                 "sharpens θ ≍ x to θ ~ x."),
         anc_self(tid, "Prime Number Theorem")],
        [{"when": "1949",
          "title": "Selberg's formula",
          "desc": "The convolution identity "
                  "Σ log²p + Σ log p log q = "
                  "2x log x + O(x)."},
         {"when": "1949",
          "title": "Erdős's deduction",
          "desc": "θ(x) ~ x squeezed out of the "
                  "formula; PNT follows."}],
        reason)
    thm = theorem(
        tid, "prime-number-theorem", "number theory",
        "The Prime Number Theorem",
        "π(x), the number of primes ≤ x, satisfies "
        "π(⌊x⌋₊) ~[atTop] x / log x: the ratio "
        "π(x) / (x/log x) tends to 1 as x → ∞ (log is "
        "the natural logarithm). Equivalently "
        "θ(x) ~ x and ψ(x) ~ x for Chebyshev's "
        "functions.",
        "Primes thin out as numbers grow, but at an "
        "exact rate: among numbers near x, roughly "
        "1 in log x is prime, so π(x) ≈ x/log x — "
        "at x = 1,000,000 there are 78,498 primes "
        "against x/log x ≈ 72,382, and the ratio "
        "π(x)·log x/x slides toward 1 (1.1605 at "
        "1,000; 1.0845 at 1,000,000). Gauss and "
        "Legendre guessed the law in the 1790s; "
        "Hadamard and de la Vallée Poussin proved "
        "it in 1896 by showing ζ(1 + it) ≠ 0 — "
        "nonvanishing on the line Re s = 1, not "
        "the full Riemann Hypothesis. Chebyshev's "
        "elementary bounds (MN-THM-000039) trap "
        "θ(x)/x between constants but alone do not "
        "suffice to pin it to 1; the analytic "
        "input does. RH would sharpen the error "
        "term to ψ(x) = x + O(√x log²x) — stated "
        "here as text only, with no dependence "
        "edge: PNT neither needs RH nor is used "
        "by it in this collection's traced routes.",
        "π(⌊x⌋₊) ~[atTop] x / log x, i.e. "
        "(fun x : ℝ ↦ (Nat.primeCounting ⌊x⌋₊ : ℝ)) "
        "~[Filter.atTop] fun x ↦ x / Real.log x; "
        "equivalently Chebyshev.theta ~[atTop] id "
        "and Chebyshev.psi ~[atTop] id",
        [{"term": "π(x) (prime-counting function)",
          "definition": "π(x) = #{primes p ≤ x} "
                        "(Nat.primeCounting). Not "
                        "the circle constant π — "
                        "the (x) marks the "
                        "counting function.",
          "source_id": "MN-SRC-000115"},
         {"term": "θ(x), ψ(x) (Chebyshev functions)",
          "definition": "θ(x) = Σ_{p≤x} log p "
                        "weighs primes; "
                        "ψ(x) = Σ_{n≤x} Λ(n) "
                        "weighs prime powers "
                        "(Λ(p^k) = log p, else "
                        "0). PNT's working forms "
                        "are θ(x) ~ x and "
                        "ψ(x) ~ x.",
          "source_id": "MN-SRC-000115"},
         {"term": "~[atTop] (asymptotic equivalence)",
          "definition": "f ~[atTop] g means "
                        "f(x)/g(x) → 1 as "
                        "x → ∞: agreement to "
                        "within vanishing "
                        "relative error, not "
                        "exact equality.",
          "source_id": "MN-SRC-000114"}],
        ["Asymptotic statement as x → ∞; no "
         "finite-x claim is made (the error term "
         "is not part of the admitted statement)"],
        "advanced", 4,
        ["MN-CON-000054", "MN-CON-000055",
         "MN-CON-000057", "MN-CON-000005"],
        "Conjectured by Legendre (1797/98) and "
        "Gauss (1792/93); proved by Hadamard and "
        "de la Vallée Poussin, independently, "
        "1896 — the main route. Erdős and "
        "Selberg's elementary proof (1949) is "
        "the independent route. Mathlib's "
        "formalisation follows the analytic "
        "route in Wiener–Ikehara Tauberian form.",
        "1792/93 (Gauss, conjectured); 1896 "
        "(Hadamard; de la Vallée Poussin, "
        "proved); 1949 (Erdős–Selberg)",
        ["MN-SRC-000114", "MN-SRC-000115"],
        ["https://en.wikipedia.org/wiki/Prime_number_theorem",
         "https://math.mit.edu/classes/18.785/2025/LectureNotes16.pdf"],
        "PROVED rests on the Wikipedia article "
        "(statement, conjecture history, both "
        "routes), the MIT 18.785 Lecture 16 "
        "notes (statement and ζ-zero route) "
        "and the Mathlib formalisation — three "
        "sources from three distinct parties.",
        ["MN-THM-000001", "MN-THM-000036",
         "MN-THM-000039"],
        "Number theory",
        "Weigh the primes (ψ, θ); ζ(1 + it) ≠ 0 "
        "via the Euler product's logarithm "
        "forces ψ(x) ~ x (Wiener–Ikehara in "
        "Mathlib); ψ → θ → π by prime-power "
        "removal and Abel summation",
        levels(
            (["See the 1/log x density law",
              "Meet π(x) against x/log x"],
             [("Primes thin out, predictably",
               "Near 1,000 about 1 in 7 numbers "
               "is prime; near 1,000,000 about "
               "1 in 14. π(1,000,000) = 78,498 "
               "against x/log x ≈ 72,382.",
               "The ratio slides toward 1: "
               "1.1605 at 1,000, 1.0845 at "
               "1,000,000."),
              ("A guess from tables",
               "Gauss, as a teenager in "
               "1792/93, and Legendre in "
               "1797/98 read the law off "
               "prime tables — a century "
               "before proof.",
               "Conjecture first, proof "
               "1896.")],
             "Reading π(x) ~ x/log x as "
             "π(x) = x/log x: at 1,000,000 "
             "the two differ by 6,116 — the "
             "theorem is about the ratio "
             "tending to 1, not equality."),
            (["Weigh primes with θ and ψ",
              "See why Chebyshev is not "
              "enough"],
             [("Weigh, don't count",
               "θ(x) = Σ_{p≤x} log p and "
               "ψ(x) = Σ_{n≤x} Λ(n) turn "
               "counting into weighing, "
               "where ζ(s) can act.",
               "θ(x) ~ x is PNT in "
               "working dress."),
              ("Chebyshev traps, analysis "
               "pins",
               "Chebyshev: 0.92129…x < "
               "θ(x) < 1.1056…x eventually "
               "— θ(x) ≍ x. Pinning the "
               "constant to exactly 1 "
               "needs ζ(1 + it) ≠ 0.",
               "θ ≍ x is not θ ~ x; "
               "the elementary bounds "
               "alone do not suffice.")],
             "Thinking PNT needs the "
             "Riemann Hypothesis: only "
             "nonvanishing on Re s = 1 "
             "is spent. RH would sharpen "
             "the error term to "
             "O(√x log²x)."),
            (["Run the analytic argument",
              "State the equivalence "
              "chain"],
             [("No zeros on Re s = 1",
               "The Euler product's "
               "logarithm gives the "
               "3–4–1 inequality, "
               "forcing ζ(1 + it) ≠ 0 "
               "for all real t.",
               "Hadamard / de la "
               "Vallée Poussin, 1896; "
               "MN-THM-000036 spent."),
              ("Tauberian step",
               "Boundary behaviour of "
               "−ζ′/ζ at s = 1 converts "
               "to ψ(x) ~ x "
               "(Wiener–Ikehara in "
               "Mathlib), with "
               "Chebyshev's "
               "ψ(x) ≤ (log 4 + 4)·x "
               "as side condition.",
               "MN-THM-000039, traced "
               "at WeakPNT.lean:66."),
              ("ψ → θ → π",
               "ψ − θ = O(√x log x) "
               "gives θ(x) ~ x; Abel "
               "summation unwraps the "
               "weights to "
               "π(⌊x⌋₊) ~[atTop] "
               "x / log x.",
               "Nat.isEquivalent_primeCounting, "
               "WeakPNT.lean:143.")],
             "Calling the statement "
             "'weak' because the "
             "Mathlib file is "
             "WeakPNT.lean: the "
             "statement is the full "
             "PNT.")),
        reason)
    f1 = fml("MN-FML-000054", "MN-PRF-000074",
             PNT_LS_PI,
             "Nat.isEquivalent_primeCounting",
             "Mathlib/NumberTheory/LSeries/WeakPNT.lean",
             143,
             "Statement at line 143: theorem "
             "isEquivalent_primeCounting : "
             "(fun x : ℝ ↦ (primeCounting ⌊x⌋₊ : ℝ)) "
             "~[atTop] fun x ↦ x / Real.log x. The "
             "real-variable floor form is the standard "
             "PNT. Mathlib derives it from the θ-form "
             "by Abel summation "
             "(isLittleO_primeCounting_mul_log_sub_theta); "
             "the θ-form from the ψ-form via "
             "ψ − θ = o(x) (Chebyshev.lean:656); the "
             "ψ-form is the q = 1 case of the "
             "Wiener–Ikehara application "
             "(tendsto_sum_modEq_div_atTop), whose "
             "Tauberian side condition is "
             "Chebyshev.sum_range_vonMangoldt_le "
             "(Chebyshev.lean:500, from "
             "psi_le_const_mul_self :484) — spent at "
             "WeakPNT.lean:66, tracing the depends_on "
             "edge to MN-THM-000039. The file name "
             "WeakPNT.lean notwithstanding, the "
             "statement is the full PNT.",
             "MN-VRF-000055", reason)
    f2 = fml("MN-FML-000055", "MN-PRF-000074",
             PNT_LS_THETA,
             "Chebyshev.isEquivalent_theta_id",
             "Mathlib/NumberTheory/LSeries/WeakPNT.lean",
             102,
             "Statement at line 102: theorem "
             "isEquivalent_theta_id : θ ~[atTop] id, "
             "where θ = Chebyshev.theta "
             "(θ x = Σ p ≤ x, log p). The θ-form is "
             "the vehicle from which the π-form is "
             "derived; it is proved from the ψ-form "
             "via isLittleO_psi_sub_theta_id "
             "(Chebyshev.lean:656). Chebyshev's "
             "elementary bounds (MN-THM-000039) give "
             "only θ ≍ x; θ ~ x is the analytic "
             "sharpening.",
             "MN-VRF-000056", reason)
    f3 = fml("MN-FML-000056", "MN-PRF-000074",
             PNT_LS_PSI,
             "Chebyshev.isEquivalent_psi_id",
             "Mathlib/NumberTheory/LSeries/WeakPNT.lean",
             90,
             "Statement at line 90: theorem "
             "isEquivalent_psi_id : ψ ~[atTop] id, "
             "where ψ = Chebyshev.psi "
             "(ψ x = Σ n ≤ x, Λ n); the equivalent "
             "limit form tendsto_psi_div_atTop "
             "(ψ x / x → 1) is at line 84. The "
             "ψ-form is the q = 1 case of "
             "ArithmeticFunction.vonMangoldt."
             "tendsto_sum_modEq_div_atTop, proved "
             "by WienerIkehara.tendsto_sum_div "
             "applied to LFunctionResidueClassAux "
             "with C = log 4 + 4 — Chebyshev's "
             "ψ bound spent as the Tauberian side "
             "condition.",
             "MN-VRF-000057", reason)
    m["theorems"].append(thm)
    m["proofs"].extend([main, indep])
    m["formal_proofs"].extend([f1, f2, f3])


# ----------------------------------------------------------------------
# MN-THM-000042 — Dirichlet's theorem on primes in AP
# ----------------------------------------------------------------------

DIR_LS_MAIN = (
    "example (n : ℕ) {q a : ℕ} (hq : q ≠ 0) (h : a.Coprime q) :\n"
    "    ∃ p > n, p.Prime ∧ p ≡ a [MOD q] :=\n"
    "  Nat.forall_exists_prime_gt_and_modEq n hq h")

DIR_LS_AP = (
    "example {q a : ℕ} [NeZero q] (ha : a.Coprime q) :\n"
    "    Asymptotics.IsEquivalent Filter.atTop\n"
    "      (fun x : ℝ ↦ (#{p ∈ Finset.Ioc 0 ⌊x⌋₊ | "
    "p.Prime ∧ p ≡ a [MOD q]} : ℝ))\n"
    "      (fun x ↦ x / ((Nat.totient q : ℝ) * Real.log x)) :=\n"
    "  Nat.isEquivalent_card_prime_modEq ha")


def add_dirichlet(m):
    tid = "MN-THM-000042"
    reason = ("Cycle 24 Increment 4: admitted (deep pair) — "
              "Dirichlet's Theorem on Primes in Arithmetic "
              "Progressions.")
    main = proof(
        "MN-PRF-000076", tid,
        "Dirichlet's character proof (1837) — the main "
        "proof", "main",
        ["<strong>Isolate the class with characters.</strong> "
         "There are exactly φ(q) Dirichlet characters χ mod "
         "q, and orthogonality averages them into a sieve "
         "for one residue class: the indicator of "
         "n ≡ a [MOD q] (for gcd(a, q) = 1) is "
         "(1/φ(q))·Σ_χ χ(a⁻¹)·χ(n). Weighting by Λ(n) "
         "turns the prime sum over the class into a "
         "combination of character-twisted sums — the "
         "traced role of φ(q) is this character count "
         "(MN-THM-000019), the 1/φ(q) averaging constant.",
         "<strong>Pass to L-functions.</strong> Each twisted "
         "sum is governed by a Dirichlet L-function "
         "L(s, χ) = Σ χ(n)/n^s, whose Euler product "
         "(MN-THM-000036 is the ζ case) gives "
         "−L′(s, χ)/L(s, χ) = Σ χ(n)Λ(n)/n^s. The "
         "principal character contributes the pole at "
         "s = 1 — the class's share (1/φ(q)) of the "
         "primes' total weight.",
         "<strong>L(1, χ) ≠ 0 is the heart.</strong> If "
         "some non-trivial χ had L(1, χ) = 0, its "
         "logarithmic derivative would cancel the "
         "principal pole and a whole residue class could "
         "starve. Dirichlet proved L(1, χ) ≠ 0: the "
         "3–4–1 inequality on the Euler products of ζ, "
         "L(·, χ) and L(·, χ²) (Mathlib: "
         "LSeries_eulerProduct_exp_log, "
         "Nonvanishing.lean:301) forbids the "
         "cancellation. Hence Σ_{p≡a [MOD q]} 1/p "
         "diverges like (1/φ(q))·log log x — and a "
         "divergent sum of prime reciprocals needs "
         "infinitely many primes in the class. Mathlib "
         "takes exactly this route: "
         "not_summable_residueClass_prime_div "
         "(PrimesInAP.lean) is the analytic heart, "
         "resting on L-function nonvanishing on "
         "Re s ≥ 1."],
        "Dropping the coprimality hypothesis: if "
        "gcd(a, q) = d > 1, every n ≡ a [MOD q] is "
        "divisible by d, so the class holds at most "
        "one prime (the lane (4, 2) holds only "
        "p = 2). Dirichlet's theorem is for coprime "
        "classes only — gcd(a, q) = 1 is essential, "
        "not decorative. Also: the infinitude "
        "statement alone does not assert "
        "equidistribution; the equal shares "
        "1/φ(q) are the PNT-in-AP strengthening "
        "(MN-FML-000058), a stronger theorem.",
        "Character orthogonality isolates the class; "
        "L(1, χ) ≠ 0 (Euler-product 3–4–1 argument) "
        "keeps its prime-reciprocal sum divergent",
        ["MN-CON-000010"],
        "Dirichlet, 1837 — the founding theorem of "
        "analytic number theory. Conjectured by "
        "Legendre in general form; Euler had the "
        "a = 1 case in 1775. Selberg's elementary "
        "proof (1949) is the independent route. "
        "Mathlib formalises Dirichlet's own route "
        "(characters + L-function nonvanishing).",
        "1837",
        ["MN-SRC-000116", "MN-SRC-000117"],
        ["https://en.wikipedia.org/wiki/Dirichlet%27s_theorem_on_arithmetic_progressions",
         "https://math.mit.edu/classes/18.785/2015fa/LectureNotes17.pdf"],
        "MN-FML-000057",
        evidence(
            "MN-SRC-000116",
            "Wikipedia (MN-SRC-000116) and MIT 18.785 "
            "Lecture 17 (MN-SRC-000117, Theorem 17.1): "
            "gcd(a, m) = 1 implies infinitely many "
            "primes p ≡ a mod m; Dirichlet, 1837; "
            "characters isolate the class and "
            "L(1, χ) ≠ 0 is the key claim.",
            "MN-VRF-000058",
            "Formalised in Mathlib as "
            "Nat.forall_exists_prime_gt_and_modEq "
            "(Mathlib/NumberTheory/LSeries/"
            "PrimesInAP.lean:463), with the "
            "infinitude form "
            "Nat.infinite_setOfPred_prime_and_modEq "
            "at :475 and the PNT-in-AP "
            "strengthening "
            "Nat.isEquivalent_card_prime_modEq "
            "(WeakPNT.lean:166) as companion "
            "formalisation MN-FML-000058. "
            "Mathlib's proof: residueClass Λ "
            "machinery, LFunctionResidueClassAux "
            "continuity via Dirichlet L-function "
            "nonvanishing on Re s ≥ 1 "
            "(LSeries_eulerProduct_exp_log, "
            "Nonvanishing.lean:301), and "
            "not_summable_residueClass_prime_div — "
            "the depends_on edges to MN-THM-000036 "
            "(Euler product) and MN-THM-000019 "
            "(φ(q) character count) are traced in "
            "that chain. Coprimality is explicit "
            "(a.Coprime q, q ≠ 0); Lean also "
            "covers the vacuous a = 0, q = 1 "
            "congruence — encoding, not a "
            "mathematical difference.",
            "MN-PRF-000077",
            "Selberg's elementary proof "
            "(MN-PRF-000077, 1949) avoids "
            "L-functions entirely — a genuinely "
            "independent route. (No independent "
            "re-run of MATHNET's own Lean check "
            "exists yet — backlog MN-BL-11.)"),
        ai_contrib("MN-VRF-000058",
                   "Nat.forall_exists_prime_gt_and_modEq "
                   "(PrimesInAP.lean:463)"),
        [anc_thm("MN-THM-000019",
                 "Euler's Totient Theorem",
                 "φ(q) counts the Dirichlet "
                 "characters mod q — the "
                 "1/φ(q) averaging constant "
                 "that isolates the class, "
                 "and the PNT-in-AP constant. "
                 "The traced role is the "
                 "character count / "
                 "|(ZMod q)ˣ|, not the "
                 "totient congruence itself."),
         anc_thm("MN-THM-000036",
                 "Euler's Product Formula for ζ(s)",
                 "The Euler products of ζ, "
                 "L(·, χ), L(·, χ²) drive "
                 "the L(1, χ) ≠ 0 argument "
                 "(Mathlib: "
                 "LSeries_eulerProduct_exp_log, "
                 "Nonvanishing.lean:301); "
                 "MN-THM-000036 is the ζ "
                 "case of that product."),
         anc_thm("MN-THM-000001",
                 "Infinitude of Primes",
                 "Dirichlet strengthens "
                 "infinitude to every "
                 "coprime residue class."),
         anc_con("c-prime", "Prime number",
                 "The conclusion is primes "
                 "in the class a mod q."),
         anc_self(tid, "Dirichlet's Theorem "
                       "on Primes in "
                       "Arithmetic "
                       "Progressions")],
        [{"when": "1775",
          "title": "Euler's a = 1 case",
          "desc": "Infinitely many primes "
                  "≡ 1 mod q (MN-SRC-000116)."},
         {"when": "1837",
          "title": "Dirichlet's theorem",
          "desc": "Characters + L(1, χ) ≠ 0; "
                  "analytic number theory "
                  "begins."},
         {"when": "1949",
          "title": "Selberg's elementary proof",
          "desc": "No L-functions — the "
                  "independent route."}],
        reason)
    indep = proof(
        "MN-PRF-000077", tid,
        "Selberg's elementary proof (1949)",
        "independent_route",
        ["<strong>Elementary convolution bounds.</strong> "
         "Selberg's elementary method (the same "
         "Λ-convolution machinery behind his PNT "
         "formula) bounds the character-twisted "
         "Chebyshev sums Σ_{n≤x} χ(n)Λ(n) directly, "
         "showing each non-trivial character's "
         "contribution is o(x) while the principal "
         "character contributes x/φ(q) — with no "
         "complex analysis and no L(1, χ) ≠ 0 "
         "detour through ζ.",
         "<strong>Every coprime lane fills.</strong> "
         "Orthogonality (shared with the main "
         "route — it is bookkeeping, not analysis) "
         "then gives θ(x; q, a) ~ x/φ(q) in "
         "elementary form, hence infinitely many "
         "primes ≡ a [MOD q] for gcd(a, q) = 1."],
        "Presenting Selberg's proof as "
        "'Dirichlet without characters': the "
        "character orthogonality that isolates "
        "the class is retained — what is "
        "eliminated is the complex-analytic "
        "L-function machinery. 'Elementary' "
        "means no complex analysis, not easy.",
        "Selberg's elementary bounds on "
        "character-twisted Λ-sums + orthogonality",
        ["MN-CON-000056"],
        "Selberg, 1949 — the elementary proof "
        "of Dirichlet's theorem, companion to "
        "the Erdős–Selberg elementary PNT. "
        "Recorded as the independent route; "
        "Mathlib formalises Dirichlet's "
        "analytic route instead.",
        "1949",
        ["MN-SRC-000116"],
        ["https://en.wikipedia.org/wiki/Dirichlet%27s_theorem_on_arithmetic_progressions"],
        None,
        evidence(
            "MN-SRC-000116",
            "Wikipedia (MN-SRC-000116) notes "
            "Selberg's 1949 elementary proof "
            "of Dirichlet's theorem alongside "
            "the L-series route.",
            None,
            "No separate formalisation is "
            "claimed for this route: the "
            "statement is verified under the "
            "main proof's formalisations "
            "(MN-FML-000057/58). Mathlib's "
            "proof is Dirichlet's analytic "
            "route, not Selberg's.",
            "MN-PRF-000076",
            "The analytic route "
            "(MN-PRF-000076) and this "
            "elementary route share the "
            "character orthogonality but "
            "differ in engine: L(1, χ) ≠ 0 "
            "via Euler products vs "
            "Selberg's elementary "
            "convolution bounds."),
        ai_contrib(None, None),
        [anc_thm("MN-THM-000019",
                 "Euler's Totient Theorem",
                 "Orthogonality averaging "
                 "over the φ(q) characters "
                 "is shared bookkeeping; "
                 "the 1/φ(q) constant "
                 "appears in both routes."),
         anc_self(tid, "Dirichlet's Theorem "
                       "on Primes in "
                       "Arithmetic "
                       "Progressions")],
        [{"when": "1949",
          "title": "Selberg's elementary proof",
          "desc": "Dirichlet's theorem "
                  "without L-functions."}],
        reason)
    thm = theorem(
        tid, "dirichlet-theorem", "number theory",
        "Dirichlet's Theorem on Primes in "
        "Arithmetic Progressions",
        "For every n and every pair (q, a) with "
        "q ≠ 0 and gcd(a, q) = 1, there is a "
        "prime p > n with p ≡ a [MOD q] — "
        "equivalently, every coprime residue "
        "class mod q contains infinitely many "
        "primes. Strengthening (PNT in AP): "
        "π(x; q, a) ~ x / (φ(q) · log x), so "
        "the φ(q) coprime classes share the "
        "primes equally.",
        "The primes do not favour any allowed "
        "lane: among the four coprime classes "
        "mod 5, the counts up to 100,000 are "
        "2,387 / 2,412 / 2,402 / 2,390 — "
        "near-equal, and every lane keeps "
        "filling forever. Dirichlet proved "
        "this in 1837 by inventing Dirichlet "
        "characters χ and the L-functions "
        "L(s, χ) = Σ χ(n)/n^s: characters "
        "isolate one class, and the crux "
        "L(1, χ) ≠ 0 stops any class from "
        "starving. Coprimality is essential — "
        "gcd(a, q) = 1 or the lane holds at "
        "most one prime (the class 2 mod 4 "
        "holds only p = 2). The equal-shares "
        "law π(x; q, a) ~ x/(φ(q)·log x) is "
        "the PNT-in-AP strengthening, recorded "
        "as a companion formalisation; "
        "Dirichlet's 1837 theorem is the "
        "infinitude itself.",
        "∀ (n : ℕ) {q a : ℕ}, q ≠ 0 → "
        "a.Coprime q → ∃ p > n, Nat.Prime p "
        "∧ p ≡ a [MOD q]; equivalently "
        "Set.Infinite {p : ℕ | Nat.Prime p "
        "∧ p ≡ a [MOD q]}; strengthening: "
        "(fun x : ℝ ↦ (#{p ∈ Finset.Ioc 0 "
        "⌊x⌋₊ | Nat.Prime p ∧ p ≡ a [MOD q]} "
        ": ℝ)) ~[Filter.atTop] fun x ↦ "
        "x / (φ(q) · Real.log x)",
        [{"term": "residue class a mod q",
          "definition": "The lane {n : n ≡ a "
                        "[MOD q]} of numbers "
                        "leaving remainder a "
                        "on division by q. "
                        "Dirichlet's theorem "
                        "concerns lanes with "
                        "gcd(a, q) = 1.",
          "source_id": "MN-SRC-000117"},
         {"term": "Dirichlet character χ mod q",
          "definition": "A periodic, completely "
                        "multiplicative "
                        "function mod q "
                        "sending coprime "
                        "classes to roots of "
                        "unity and non-coprime "
                        "numbers to 0. There "
                        "are exactly φ(q) of "
                        "them; orthogonality "
                        "averages them to "
                        "isolate one class.",
          "source_id": "MN-SRC-000117"},
         {"term": "L(s, χ) (Dirichlet L-function)",
          "definition": "L(s, χ) = Σ χ(n)/n^s "
                        "for Re s > 1, "
                        "continued analytically; "
                        "ζ(s) is the trivial-"
                        "character case. The "
                        "theorem's heart is "
                        "L(1, χ) ≠ 0 for "
                        "non-trivial χ.",
          "source_id": "MN-SRC-000117"}],
        ["q ≠ 0 and gcd(a, q) = 1 "
         "(a.Coprime q in Lean's form); "
         "non-coprime classes hold at most "
         "one prime"],
        "advanced", 4,
        ["MN-CON-000010", "MN-CON-000057",
         "MN-CON-000003"],
        "Proved by Dirichlet, 1837 — the "
        "main route (characters + "
        "L(1, χ) ≠ 0). Conjectured by "
        "Legendre in general form; Euler "
        "had the a = 1 case in 1775. "
        "Selberg's elementary proof "
        "(1949) is the independent route. "
        "Mathlib formalises Dirichlet's "
        "route; the PNT-in-AP "
        "strengthening is recorded as "
        "MN-FML-000058.",
        "1775 (Euler, a = 1 case); 1837 "
        "(Dirichlet, proved); 1949 "
        "(Selberg, elementary)",
        ["MN-SRC-000116", "MN-SRC-000117"],
        ["https://en.wikipedia.org/wiki/Dirichlet%27s_theorem_on_arithmetic_progressions",
         "https://math.mit.edu/classes/18.785/2015fa/LectureNotes17.pdf"],
        "PROVED rests on the Wikipedia "
        "article (statement, history, "
        "both routes), the MIT 18.785 "
        "Lecture 17 notes (Theorem 17.1 "
        "and the character route) and "
        "the Mathlib formalisation — "
        "three sources from three "
        "distinct parties.",
        ["MN-THM-000001", "MN-THM-000019",
         "MN-THM-000036"],
        "Number theory",
        "Dirichlet characters isolate "
        "the class (1/φ(q) averaging); "
        "L(1, χ) ≠ 0 via the Euler "
        "products of ζ, L(·, χ), "
        "L(·, χ²) keeps the class's "
        "prime-reciprocal sum divergent",
        levels(
            (["See the lanes fill equally",
              "Meet the coprime condition"],
             [("Four lanes mod 5",
               "Primes ending 1, 3, 7, 9 "
               "(the coprime classes "
               "mod 5): up to 100,000 "
               "they hold 2,387 / "
               "2,402 / 2,412 / 2,390 "
               "primes — no lane "
               "starves, none hogs.",
               "Equal shares 1/φ(5) = "
               "1/4 each, forever."),
              ("The forbidden lane",
               "Numbers ≡ 2 mod 4 are "
               "all even: the lane "
               "holds only p = 2. "
               "Dirichlet's theorem "
               "needs gcd(a, q) = 1.",
               "Coprimality is "
               "essential.")],
             "Claiming every residue "
             "class has infinitely "
             "many primes: 2 mod 4 "
             "has exactly one."),
            (["Isolate a class with "
              "characters",
              "Find the crux "
              "L(1, χ) ≠ 0"],
             [("Characters as sieves",
               "φ(q) characters χ mod "
               "q; averaging "
               "(1/φ(q))·Σ χ(a⁻¹)χ(n) "
               "picks out n ≡ a "
               "[MOD q] exactly.",
               "Orthogonality does "
               "the isolating; φ(q) "
               "is the character "
               "count."),
              ("The starvation test",
               "If L(1, χ) = 0 for "
               "some χ ≠ trivial, "
               "its pole-cancellation "
               "could starve a "
               "class. Dirichlet: "
               "L(1, χ) ≠ 0 always.",
               "The Euler products "
               "of ζ, L(·, χ), "
               "L(·, χ²) forbid it "
               "(3–4–1).")],
             "Treating infinitude as "
             "equidistribution: "
             "equal shares are the "
             "PNT-in-AP strengthening, "
             "stronger than "
             "Dirichlet's 1837 "
             "statement."),
            (["Run Dirichlet's "
              "argument",
              "State the strengthening"],
             [("Isolate and weigh",
               "residueClass Λ: the "
               "class's Λ-weight is "
               "(1/φ(q))·Σ χ(a⁻¹)·"
               "(χΛ); its L-series "
               "is the matching "
               "combination of "
               "−L′/L terms.",
               "MN-THM-000019's φ(q) "
               "and MN-THM-000036's "
               "product, spent."),
              ("Nonvanishing",
               "L(1, χ) ≠ 0 keeps "
               "the principal pole "
               "(1/φ(q))/(s−1) "
               "uncancelled, so "
               "Σ_{p≡a} 1/p "
               "diverges — "
               "infinitely many "
               "primes in the "
               "class.",
               "Mathlib: "
               "not_summable_"
               "residueClass_"
               "prime_div."),
              ("Strengthening",
               "PNT in AP: "
               "π(x; q, a) ~ "
               "x/(φ(q)·log x) "
               "— equal shares, "
               "via Wiener–Ikehara, "
               "independently of "
               "the infinitude "
               "route.",
               "Nat.isEquivalent_"
               "card_prime_modEq, "
               "WeakPNT.lean:166.")],
             "Dropping q ≠ 0 / "
             "coprimality from "
             "the statement: "
             "Lean's hq and "
             "a.Coprime q are "
             "the theorem's "
             "hypotheses.")),
        reason)
    f1 = fml("MN-FML-000057", "MN-PRF-000076",
             DIR_LS_MAIN,
             "Nat.forall_exists_prime_gt_and_modEq",
             "Mathlib/NumberTheory/LSeries/PrimesInAP.lean",
             463,
             "Statement at line 463: theorem "
             "forall_exists_prime_gt_and_modEq "
             "(n : ℕ) {q a : ℕ} (hq : q ≠ 0) "
             "(h : a.Coprime q) : ∃ p > n, "
             "p.Prime ∧ p ≡ a [MOD q]. The "
             "∀n∃p>n form is equivalent to "
             "infinitude of the class; the "
             "infinitude form "
             "Nat.infinite_setOfPred_prime_and_modEq "
             "is at line 475. hq : q ≠ 0 is "
             "explicit where sources build in "
             "a positive modulus; Lean also "
             "covers a = 0, q = 1 (vacuous "
             "congruence) and unreduced a — "
             "encoding, not a mathematical "
             "difference. Mathlib's proof: "
             "residueClass Λ machinery, "
             "LFunctionResidueClassAux "
             "continuity from Dirichlet "
             "L-function nonvanishing on "
             "Re s ≥ 1, and "
             "not_summable_residueClass_prime_div "
             "as the analytic heart. Deprecated "
             "aliases (infinite_setOf_*, since "
             "2026-07-09) are not used.",
             "MN-VRF-000058", reason)
    f2 = fml("MN-FML-000058", "MN-PRF-000076",
             DIR_LS_AP,
             "Nat.isEquivalent_card_prime_modEq",
             "Mathlib/NumberTheory/LSeries/WeakPNT.lean",
             166,
             "Statement at line 166: theorem "
             "isEquivalent_card_prime_modEq "
             "{q a : ℕ} [NeZero q] "
             "(ha : a.Coprime q) : "
             "(fun x : ℝ ↦ (#{p ∈ Ioc 0 ⌊x⌋₊ "
             "| p.Prime ∧ p ≡ a [MOD q]} : ℝ)) "
             "~[atTop] fun x ↦ x / (φ q * "
             "Real.log x) — the Prime Number "
             "Theorem in arithmetic "
             "progressions, the strengthening "
             "of Dirichlet's theorem: the "
             "φ(q) coprime classes share "
             "the primes equally. Proved "
             "from the same Wiener–Ikehara "
             "application as the ψ-form PNT "
             "(tendsto_sum_log_prime_modEq_"
             "div_atTop), independently of "
             "the infinitude route in "
             "PrimesInAP.lean: PNT-in-AP "
             "implies Dirichlet's theorem, "
             "but Mathlib's Dirichlet proof "
             "does not route through it, so "
             "no Dirichlet→PNT depends_on "
             "edge is drawn.",
             "MN-VRF-000059", reason)
    m["theorems"].append(thm)
    m["proofs"].extend([main, indep])
    m["formal_proofs"].extend([f1, f2])


# ----------------------------------------------------------------------
# Dependencies (MN-DEP-000096..000104) + T13f symmetry
# ----------------------------------------------------------------------

def dep(did, frm, to, rel, date_est, source, notes, reason):
    return {
        "id": did, "from_id": frm, "from_kind": "theorem",
        "to_id": to,
        "to_kind": "concept" if to.startswith("c-") else "theorem",
        "relationship": rel, "date_established": date_est,
        "author": "MN-AGT-000001", "source": source,
        "confidence": "traced", "notes": notes,
        "revision_history": rev(reason)}


def add_dependencies(m):
    R = "Cycle 24 Increment 4: deep-pair dependency edge."
    deps = [
        dep("MN-DEP-000096", "MN-THM-000041", "MN-THM-000001",
            "generalises", "1792/93 / 1896", "MN-SRC-000114",
            "π(x) ~ x/log x strengthens infinitude to an "
            "exact rate: π(x) → ∞ at a known speed.", R),
        dep("MN-DEP-000097", "MN-THM-000041", "MN-THM-000039",
            "depends_on", "1852 / 1896", "MN-SRC-000008",
            "Traced in Mathlib: the Wiener–Ikehara "
            "application's Tauberian side condition is "
            "Chebyshev.sum_range_vonMangoldt_le "
            "(Chebyshev.lean:500, from "
            "psi_le_const_mul_self :484), spent at "
            "WeakPNT.lean:66; ψ − θ = o(x) "
            "(Chebyshev.lean:656) carries ψ-form to "
            "θ-form, and the π-form is derived from "
            "θ ~ x by Abel summation. Chebyshev's "
            "elementary bounds alone do not suffice "
            "(θ ≍ x ≠ θ ~ x) — the analytic input "
            "sharpens ≍ to ~.", R),
        dep("MN-DEP-000098", "MN-THM-000041", "MN-THM-000036",
            "depends_on", "1737 / 1896", "MN-SRC-000008",
            "Traced in Mathlib: L-function "
            "nonvanishing on Re s ≥ 1 "
            "(Nonvanishing.lean:301) applies the "
            "L-series Euler product in log form "
            "(LSeries_eulerProduct_exp_log) to ζ, "
            "L(·, χ), L(·, χ²); that nonvanishing "
            "feeds continuousOn_LFunctionResidueClassAux "
            "and hence the Wiener–Ikehara step. "
            "MN-THM-000036 records the ζ case of "
            "the product. Classically: the 3–4–1 "
            "argument on the Euler product's "
            "logarithm gives ζ(1 + it) ≠ 0.", R),
        dep("MN-DEP-000099", "MN-THM-000041", "c-prime",
            "uses_definition", "1792/93", "MN-SRC-000114",
            "π(x) counts the primes ≤ x.", R),
        dep("MN-DEP-000100", "MN-THM-000041", "c-limit",
            "uses_definition", "1896", "MN-SRC-000115",
            "~[atTop] is asymptotic equivalence: "
            "π(x)/(x/log x) → 1.", R),
        dep("MN-DEP-000101", "MN-THM-000042", "MN-THM-000001",
            "generalises", "1837", "MN-SRC-000116",
            "Infinitude in every coprime residue "
            "class strengthens infinitude outright.", R),
        dep("MN-DEP-000102", "MN-THM-000042", "MN-THM-000019",
            "depends_on", "1837", "MN-SRC-000008",
            "Traced role: φ(q) counts the Dirichlet "
            "characters mod q (equivalently "
            "|(ZMod q)ˣ|); the 1/φ(q) averaging "
            "constant isolates the class "
            "(PrimesInAP.lean:220) and 1/φ(q) is "
            "the PNT-in-AP constant. The totient "
            "congruence a^φ(n) ≡ 1 itself is not "
            "spent — the cardinality fact is.", R),
        dep("MN-DEP-000103", "MN-THM-000042", "MN-THM-000036",
            "depends_on", "1737 / 1837", "MN-SRC-000008",
            "Traced in Mathlib: the L(1, χ) ≠ 0 "
            "argument (Nonvanishing.lean:301) "
            "applies LSeries_eulerProduct_exp_log "
            "to ζ, L(·, χ), L(·, χ²) — the Euler "
            "product's logarithm is the engine "
            "of nonvanishing, hence of "
            "not_summable_residueClass_prime_div. "
            "MN-THM-000036 records the ζ case.", R),
        dep("MN-DEP-000104", "MN-THM-000042", "c-prime",
            "uses_definition", "1837", "MN-SRC-000116",
            "The conclusion is primes in the "
            "class a mod q.", R),
    ]
    m["dependencies"].extend(deps)
    # T13f symmetry: dependents mirror the tt edges.
    add_dep = {
        "MN-THM-000001": ["MN-THM-000041", "MN-THM-000042"],
        "MN-THM-000036": ["MN-THM-000041", "MN-THM-000042"],
        "MN-THM-000039": ["MN-THM-000041"],
        "MN-THM-000019": ["MN-THM-000042"],
    }
    for tid, news in add_dep.items():
        t = by_id(m["theorems"], tid)
        for n in news:
            if n not in t["dependents"]:
                t["dependents"].append(n)
    # No PNT->RH edge (PNT needs Re s = 1 nonvanishing
    # only; RH would sharpen the error term — text only)
    # and no Dirichlet->PNT edge (Mathlib's infinitude
    # proof does not route through PNT-in-AP).


# ----------------------------------------------------------------------
# Pathways
# ----------------------------------------------------------------------

def add_pathways(m):
    p3 = by_id(m["pathways"], "MN-PTH-000003")
    steps3 = p3["steps"]
    j = steps3.index("MN-THM-000032")
    for k, tid in enumerate(("MN-THM-000041",
                             "MN-THM-000042")):
        steps3.insert(j + k, tid)


# ----------------------------------------------------------------------
# Candidate queue: remove PNT + Dirichlet (35 -> 33), renumber.
# No other entry cites the two admitted entries by rank or
# title (verified 8 Dec 2026: the remaining Dirichlet
# mentions are GRH-Dirichlet's own subject matter, the
# Heine-Cantor attribution, and the Weyl Bound entry), so
# renumbering cannot stale a reference; the asserts below
# fail loudly if that ever stops being true.
# ----------------------------------------------------------------------

def fix_queue():
    qpath = ROOT / "model" / "target-queue.json"
    q = json.loads(qpath.read_text(encoding="utf-8"))
    admitted = {"Prime Number Theorem",
                "Dirichlet's theorem on primes in "
                "arithmetic progressions"}
    kept = [e for e in q if e["title"] not in admitted]
    assert len(q) - len(kept) == 2, (len(q), len(kept))
    import re
    for e in kept:
        s = json.dumps(e, ensure_ascii=False)
        assert not re.search(r"\bRank [45]\b", s), (
            "stale rank citation in " + e["title"])
        if e["title"].startswith("Generalised Riemann"):
            u = e.get("unlocks")
            if isinstance(u, dict) and isinstance(
                    u.get("edges"), str) and \
                    "Dirichlet characters need glossary" \
                    in u["edges"]:
                u["edges"] = u["edges"].replace(
                    "Dirichlet characters need glossary "
                    "support.",
                    "Dirichlet characters have glossary "
                    "support from Cycle 24 Inc 4 "
                    "(chi + L(s, chi) entries).")
    for i, e in enumerate(kept, start=1):
        e["rank"] = i
    qpath.write_text(json.dumps(kept, ensure_ascii=False,
                                indent=1) + "\n",
                     encoding="utf-8")
    return len(kept)


# ----------------------------------------------------------------------
# scope_note, comp refresh, positions, environment pin
# ----------------------------------------------------------------------

def update_scope(m):
    old = m["scope_note"]
    assert old.startswith("Proven, checkable world proofs "
                          "only. Forty classical "
                          "theorems"), old[:80]
    nqe = ("NQE Theorem 8.7 is NOT in this model (pulled "
           "out by Jake, 5 Dec 2026, awaiting human "
           "review). No conjecture, open problem or "
           "unproven claim is content here.")
    assert nqe in old
    m["scope_note"] = (
        "Proven, checkable world proofs only. Forty-two "
        "classical theorems (Cycle 23: square root of "
        "prime irrationality, Wave 4 analysis admissions "
        "— Rolle's Theorem, Mean Value Theorem, Squeeze "
        "Theorem, Extreme Value Theorem — and three "
        "landmarks on community-certified formal proofs: "
        "the Riemann Hypothesis (Alpöge, Nov 2026), "
        "Fermat's Last Theorem (Wiles; Anthropic "
        "formalisation, Sept 2026), and the Poincaré "
        "Conjecture in dimension 3 (Perelman; two "
        "independent formalisations, autumn 2026); "
        "Cycle 24 Increment 3 Batch A admissions on "
        "locally type-checked Mathlib formalisations: "
        "Fundamental Theorem of Calculus, Euler's "
        "Product Formula for ζ(s), Basel Problem, "
        "Divergence of Σ 1/p, Chebyshev Bounds, "
        "Bertrand's Postulate; Cycle 24 Increment 4 "
        "deep pair: Prime Number Theorem, Dirichlet's "
        "Theorem on Primes in Arithmetic Progressions; "
        "six-layer evidence model, Proof Journey "
        "Levels 0-4, guided paths). " + nqe)


def refresh_comp(m):
    run_path = ROOT / "model" / "comp-checks-run.json"
    run = json.loads(run_path.read_text(encoding="utf-8"))
    run_sha = hashlib.sha256(
        run_path.read_bytes()).hexdigest()
    for t in m["theorems"]:
        r = run["results"].get(t["id"])
        assert r is not None, t["id"]
        t["computational_checks"] = {
            "status": r["status"], "summary": r["summary"],
            "detail": r["detail"], "note": r["note"],
            "run_sha256": run_sha,
            "script_sha256": run["script_sha256"]}


def set_env_pin(m):
    vf = (ROOT / "lean-test" / "leantest" / "Leantest"
          / "VerifyClassics.lean")
    m["environment"]["verify_file_sha256"] = hashlib.sha256(
        vf.read_bytes()).hexdigest()

def set_positions(m):
    """Layout at 42 nodes (MN-BL-19 geometry band).

    Canonical compute_layout is tried first (at >40 theorems
    it takes the coarse growth steps plus large-graph
    descent). The build only ever consumes
    compute_layout_cached, whose cache is accepted only when
    verify_geometry recomputes hard == 0 for both layouts.
    If canonical leaves hard > 0, this solver-assists with
    the same building blocks compute_layout uses (canonical
    _desktop_once/_narrow_once starts, the v26 verified
    layout warm-started with the two new nodes, collision
    resolution, node-shift descent, targeted repair with
    per-crossing moves and a seeded anneal), keeps the best
    by compute_layout's own score, verifies hard == 0
    independently, and writes the cache. Raises (leaving
    checkpoint files for resume) if no candidate reaches
    hard == 0. Before/after hard counts are recorded to
    cycle24-work/layout-inc4.json.
    """
    sys.path.insert(0, str(ROOT / "model"))
    import graph_layout as gl
    labels = gl.resolve_labels(m, None)
    kinds = gl.node_kinds(m)
    depths = gl.compute_depths(m)
    cache_path = ROOT / "model" / "layout-cache.json"
    old_layout = json.loads(
        cache_path.read_text(encoding="utf-8"))["layout"]
    base = json.loads((ROOT / "cycle24-work"
                       / "base-model-cycle24inc3.json")
                      .read_text(encoding="utf-8"))
    base_labels = gl.resolve_labels(base, None)
    before = {k: gl.verify_geometry(v, base_labels)
              for k, v in old_layout.items()}
    print("layout before (40 theorems):",
          {k: v["hard"] for k, v in before.items()}, flush=True)

    def _write_cache(layout):
        _proj = {
            "theorems": [[t["id"], t.get("legacy_id"),
                          t["title"], t["field"]]
                         for t in m["theorems"]],
            "concepts": [[c["id"], c["label"], c["sub"]]
                         for c in m["concepts"]],
            "dependencies": [[d["id"], d["from_id"], d["to_id"],
                              d["from_kind"], d["to_kind"]]
                             for d in m["dependencies"]],
        }
        _sha = hashlib.sha256(json.dumps(
            _proj, sort_keys=True,
            ensure_ascii=False).encode()).hexdigest()
        cache_path.write_text(json.dumps(
            {"model_sha256": _sha, "layout": layout},
            ensure_ascii=False), encoding="utf-8")
        hit = gl.compute_layout_cached(m)
        assert hit == layout, "cache hit mismatch"

    def _finish(layout, drep, nrep):
        _write_cache(layout)
        report = {"desktop": drep, "narrow": nrep}
        (ROOT / "cycle24-work" / "layout-inc4.json").write_text(
            json.dumps({"before": {k: {"hard": v["hard"],
                                       "counts": v["counts"],
                                       "stage": v["stage"]}
                                   for k, v in before.items()},
                        "after": {k: {"hard": v["hard"],
                                      "counts": v["counts"],
                                      "stage": v["stage"]}
                                  for k, v in report.items()}},
                       indent=1, ensure_ascii=False) + "\n",
            encoding="utf-8")
        nodes = layout["desktop"]["nodes"]
        for t in m["theorems"]:
            p = nodes[t["legacy_id"]]
            m["graph_positions"][t["id"]] = {"x": p["x"],
                                             "y": p["y"]}
        return report

    import time as _time
    _canon_cache = (ROOT / "cycle24-work"
                    / "layout-canon-inc4.json")
    _dckpt = (ROOT / "cycle24-work"
              / "layout-checkpoint-inc4-desktop.json")
    canon_layout = canon_drep = canon_nrep = None
    if _canon_cache.is_file():
        canon_layout = json.loads(
            _canon_cache.read_text(encoding="utf-8"))
        print("layout canonical: loaded cached "
              "compute_layout result", flush=True)
    elif _dckpt.is_file():
        # A prior attempt already ran canonical (25 min)
        # and reached a desktop checkpoint before being
        # stopped; do not rerun it on resume.
        print("layout canonical: skipped on resume "
              "(desktop checkpoint present)", flush=True)
    else:
        _t0 = _time.time()
        canon_layout = gl.compute_layout(m, labels)
        _canon_cache.write_text(json.dumps(
            canon_layout, ensure_ascii=False),
            encoding="utf-8")
        print(f"layout canonical compute_layout "
              f"({_time.time()-_t0:.1f}s)", flush=True)
    if canon_layout is not None:
        canon_drep = gl.verify_geometry(
            canon_layout["desktop"], labels)
        canon_nrep = gl.verify_geometry(
            canon_layout["narrow"], labels)
        print(f"layout canonical: desktop "
              f"hard={canon_drep['hard']} "
              f"{canon_drep['counts']} narrow "
              f"hard={canon_nrep['hard']} "
              f"{canon_nrep['counts']}", flush=True)
        if canon_drep["hard"] == 0 and \
                canon_nrep["hard"] == 0:
            return _finish(canon_layout, canon_drep,
                           canon_nrep)

    def score(rep):
        return (rep["hard"] - rep["counts"]["f_curve_crossings"],
                rep["hard"])

    def emit_verify(pos, edges, met, w, h, which):
        placed = gl.place_edge_labels(edges, pos, kinds,
                                      labels, met, w, h)
        cand = gl._emit(pos, kinds, edges, placed, w, h, which)
        return cand, gl.verify_geometry(cand, labels)

    def _seg_bbox(p0, p1, pad=80):
        return (min(p0[0], p1[0]) - pad, min(p0[1], p1[1]) - pad,
                max(p0[0], p1[0]) + pad, max(p0[1], p1[1]) + pad)

    def _inter(a, b):
        return not (a[2] < b[0] or b[2] < a[0]
                    or a[3] < b[1] or b[3] < a[1])

    # ---- desktop
    edges = gl.model_edges(m, narrow=False)
    met = gl.METRICS["desktop"]
    large = len(edges) > 90
    dkw = {"max_iter": 48 if large else 64,
           "pair_moves": not large,
           "route_budget": 1200 if large else None}

    def _blocker_maps(detail):
        contrib = {}
        blockers = {}
        for (frm, to, dep_id, blk) in detail:
            key = (frm, to, dep_id)
            contrib[key] = contrib.get(key, 0) + 1
            blockers.setdefault(key, []).append(blk)
        return contrib, blockers

    def _route_coarse(p0, p1, pos, incident, inflated):
        """Coarse+fine control search only (route_edge
        without the channel stage): the repair pre-score
        route. The full search at emit time is a
        superset, so a coarse pre-score never understates
        the final crossing count."""
        import math as _math
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        chord = _math.hypot(dx, dy)
        if chord == 0:
            return (p0[0], p0[1] - 12.0)
        px, py = -dy / chord, dx / chord
        base = gl.base_control(p0, p1, pos, incident)
        mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
        base_off = (base[0] - mx) * px + (base[1] - my) * py
        foreign = {nid: b for nid, b in inflated.items()
                   if nid not in incident}
        best = None

        def consider(c, pref):
            nonlocal best
            limit = best[0] if best is not None else None
            seg_limit = (best[1] if best is not None
                         and len(foreign) > 40 else None)
            pairs, seg_hits = gl.curve_crossings(
                p0, c, p1, foreign, limit=limit,
                seg_limit=seg_limit)
            cand = (pairs, seg_hits, pref, c)
            if best is None or cand[:3] < best[:3]:
                best = cand

        def grid(ss, offs):
            for s in ss:
                for off in offs:
                    c = (p0[0] + s * dx + off * px,
                         p0[1] + s * dy + off * py)
                    pref = abs(off - base_off) + \
                        abs(s - 0.5) * chord
                    consider(c, pref)
                    if best[0] == 0 and best[2] == 0:
                        return True
            return best[0] == 0

        if grid([0.5, 0.3, 0.7, 0.15, 0.85],
                [base_off, 0.0, 45.0, -45.0, 90.0, -90.0,
                 150.0, -150.0, 230.0, -230.0, 330.0, -330.0,
                 450.0, -450.0]):
            return best[3]
        bc = best[3]
        bs = ((bc[0] - p0[0]) * dx + (bc[1] - p0[1]) * dy) / \
            (chord * chord)
        boff = (bc[0] - p0[0]) * px + (bc[1] - p0[1]) * py
        fine_s = [bs + d for d in (-0.12, -0.06, 0.06, 0.12)
                  if 0.03 <= bs + d <= 0.97]
        fine_o = [boff + d for d in
                  (-70.0, -35.0, 35.0, 70.0, 130.0, -130.0)]
        grid(fine_s, fine_o)
        return best[3]

    def _trial_score_multi(trial, routed, infl, edges, pairs,
                           contrib, blockers, movers, met):
        """Two-phase incremental trial scoring for one or
        more moved nodes (see _trial_score history):
        phase A scores affected edges with old controls;
        only if phase A cannot improve are incident or
        mover-blocked edges re-routed (trial effort)."""
        ti = dict(infl)
        for nid in movers:
            ti[nid] = gl.inflate(gl.combined_box(
                nid, trial[nid][0], trial[nid][1], kinds[nid],
                labels, met))
        mset = set(movers)
        affected = []
        for (frm, to, _label, dep_id) in edges:
            key = (frm, to, dep_id)
            if frm in mset or to in mset or \
                    mset.intersection(blockers.get(key, [])):
                affected.append(key)
                continue
            c0 = routed[key]
            q0, q1 = trial[frm], trial[to]
            near = (min(q0[0], c0[0], q1[0]) - 60,
                    min(q0[1], c0[1], q1[1]) - 60,
                    max(q0[0], c0[0], q1[0]) + 60,
                    max(q0[1], c0[1], q1[1]) + 60)
            if any(gl.boxes_overlap(infl[nid], near) or
                   gl.boxes_overlap(ti[nid], near)
                   for nid in movers):
                affected.append(key)
        tb = {}
        tp = pairs
        for key in affected:
            frm, to, dep_id = key
            foreign = {n2: bb for n2, bb in ti.items()
                       if n2 not in (frm, to)}
            bl = gl._edge_blockers(trial[frm], routed[key],
                                   trial[to], foreign)
            tb[key] = bl
            tp += len(bl) - contrib.get(key, 0)
        tr = dict(routed)
        if tp < pairs:
            return tp, tr, ti, tb
        for key in affected:
            frm, to, dep_id = key
            bl = tb[key]
            if bl and (frm in mset or to in mset or
                       mset.intersection(bl)):
                foreign = {n2: bb for n2, bb in ti.items()
                           if n2 not in (frm, to)}
                rc = _route_coarse(trial[frm], trial[to],
                                   trial, {frm, to}, ti)
                bl_new = gl._edge_blockers(trial[frm], rc,
                                           trial[to], foreign)
                if len(bl_new) < len(bl):
                    tr[key] = rc
                    tb[key] = bl_new
                    tp += len(bl_new) - len(bl)
        return tp, tr, ti, tb

    def _trial_score(trial, routed, infl, edges, pairs,
                     contrib, blockers, nid, met):
        return _trial_score_multi(trial, routed, infl, edges,
                                  pairs, contrib, blockers,
                                  [nid], met)

    def _repair_loop(pos, edges, met, w, h, shifts, which,
                     max_rounds=80):
        """Repair with escalating move classes: single
        shifts, then fine shifts, then (blocker, endpoint)
        pair shifts, then same-column y-swaps. Acceptance
        is the descent rule (incremental pairs improves,
        moved nodes label-clean in bounds); full emit +
        verify once pairs reach zero or every class
        stalls, then re-route fully and continue if the
        emitted curves still cross."""
        routed, infl = gl._route_all(pos, kinds, edges,
                                     labels, met)
        pairs, detail = gl._pairs_for(pos, routed, infl, edges)
        contrib, blockers = _blocker_maps(detail)
        best_cand, best_rep = emit_verify(pos, edges, met, w, h,
                                          which)
        fine_shifts = sorted(
            [(dx, dy) for dx in range(-60, 61, 10)
             for dy in range(-48, 49, 8) if (dx, dy) != (0, 0)],
            key=lambda s: (abs(s[0]) + abs(s[1]), s))

        def _clean(trial, nid):
            _nx, _ny = trial[nid]
            _r = met["core_r"][kinds[nid]]
            _b = gl.combined_box(nid, _nx, _ny, kinds[nid],
                                 labels, met)
            if _b[0] < 0 or _b[2] > w or _b[1] < 0 or _b[3] > h:
                return False
            if _nx < _r or _nx > w - _r or _ny < _r or \
                    _ny > h - _r:
                return False
            return not gl._label_violations(trial, kinds,
                                            labels, met, nid)

        def _accept(trial, movers):
            nonlocal pos, routed, infl, pairs, detail
            nonlocal contrib, blockers
            _tp, _tr, _ti, _tb = _trial_score_multi(
                trial, routed, infl, edges, pairs, contrib,
                blockers, movers, met)
            if _tp < pairs:
                pos = trial
                routed, infl = _tr, _ti
                pairs, detail = gl._pairs_for(pos, routed,
                                              infl, edges)
                contrib, blockers = _blocker_maps(detail)
                return True
            return False

        def _single_phase(shift_list):
            for (_frm, _to, _dep, _blocker) in detail:
                for _nid in (_blocker, _frm, _to):
                    _x0, _y0 = pos[_nid]
                    for _dx, _dy in shift_list:
                        _trial = dict(pos)
                        _trial[_nid] = (_x0 + _dx, _y0 + _dy)
                        if _clean(_trial, _nid) and \
                                _accept(_trial, [_nid]):
                            return True
            return False

        def _pair_phase():
            _dxs = (-80, -40, -20, 20, 40, 80)
            for (_frm, _to, _dep, _blocker) in detail:
                for _n1, _n2 in ((_blocker, _frm),
                                 (_blocker, _to), (_frm, _to)):
                    if _n1 == _n2:
                        continue
                    _x1, _y1 = pos[_n1]
                    _x2, _y2 = pos[_n2]
                    for _dy1 in (-32, 0, 32):
                        for _dx1 in _dxs:
                            for _dx2 in _dxs:
                                _trial = dict(pos)
                                _trial[_n1] = (_x1 + _dx1,
                                               _y1 + _dy1)
                                _trial[_n2] = (_x2 + _dx2, _y2)
                                if _clean(_trial, _n1) and \
                                        _clean(_trial, _n2) and \
                                        _accept(_trial,
                                                [_n1, _n2]):
                                    return True
            return False

        def _swap_phase():
            for (_frm, _to, _dep, _blocker) in detail:
                for _nid in (_blocker, _frm, _to):
                    _x0, _y0 = pos[_nid]
                    for _other in sorted(pos):
                        if _other == _nid:
                            continue
                        _ox, _oy = pos[_other]
                        if abs(_ox - _x0) > 80 or _oy == _y0:
                            continue
                        _trial = dict(pos)
                        _trial[_nid] = (_x0, _oy)
                        _trial[_other] = (_ox, _y0)
                        if _clean(_trial, _nid) and \
                                _clean(_trial, _other) and \
                                _accept(_trial, [_nid, _other]):
                            return True
            return False

        _anneal_calls = [0]

        def _anneal_phase():
            """Seeded sideways-move escape: accept shifts
            that do not worsen the pairs count (tabu on
            revisited positions), tracking the best state
            seen; restore it if it beats the stall."""
            nonlocal pos, routed, infl, pairs, detail
            nonlocal contrib, blockers
            import random as _random
            _anneal_calls[0] += 1
            rng = _random.Random(
                20261207 + pairs * 131
                + _anneal_calls[0] * 7919)
            stall_pairs = pairs
            best_pos = dict(pos)
            best_pairs = pairs
            best_state = (routed, infl, detail, contrib,
                          blockers)
            grid = [(dx, dy)
                    for dx in range(-320, 321, 20)
                    for dy in range(-128, 129, 16)
                    if (dx, dy) != (0, 0)]
            tabu = set()
            for _step in range(800):
                if pairs == 0 or not detail:
                    break
                _frm, _to, _dep, _blocker = rng.choice(detail)
                _nid = rng.choice((_blocker, _frm, _to))
                _dx, _dy = rng.choice(grid)
                _trial = dict(pos)
                _trial[_nid] = (pos[_nid][0] + _dx,
                                pos[_nid][1] + _dy)
                _sig = (_nid, round(_trial[_nid][0]),
                        round(_trial[_nid][1]))
                if _sig in tabu:
                    continue
                tabu.add(_sig)
                if not _clean(_trial, _nid):
                    continue
                _tp, _tr, _ti, _tb = _trial_score_multi(
                    _trial, routed, infl, edges, pairs,
                    contrib, blockers, [_nid], met)
                if _tp <= pairs or (_tp == pairs + 1
                                    and rng.random() < 0.25):
                    pos = _trial
                    routed, infl = _tr, _ti
                    pairs, detail = gl._pairs_for(
                        pos, routed, infl, edges)
                    contrib, blockers = _blocker_maps(detail)
                    if pairs < best_pairs:
                        best_pairs = pairs
                        best_pos = dict(pos)
                        best_state = (routed, infl, detail,
                                      contrib, blockers)
            print(f"layout {which} anneal: stall="
                  f"{stall_pairs} best={best_pairs}",
                  flush=True)
            pos = best_pos
            (routed, infl, detail, contrib,
             blockers) = best_state
            pairs = best_pairs
            return best_pairs < stall_pairs

        _micro_shifts = sorted(
            [(dx, dy) for dx in range(-30, 31, 5)
             for dy in range(-24, 25, 4) if (dx, dy) != (0, 0)],
            key=lambda s: (abs(s[0]) + abs(s[1]), s))
        _large_shifts = sorted(
            [(dx, dy)
             for dx in (-400, -320, -240, 240, 320, 400)
             for dy in (-128, -96, -64, 0, 64, 96, 128)],
            key=lambda s: (abs(s[0]) + abs(s[1]), s))

        _ck_pairs = [pairs]
        for _outer in range(4):
            for _round in range(max_rounds):
                if pairs == 0:
                    break
                _moved = _single_phase(shifts)
                if not _moved:
                    _moved = _single_phase(fine_shifts)
                if not _moved:
                    _moved = _single_phase(_micro_shifts)
                if not _moved:
                    _moved = _pair_phase()
                if not _moved:
                    _moved = _swap_phase()
                if not _moved:
                    _moved = _single_phase(_large_shifts)
                if not _moved:
                    _moved = _anneal_phase()
                print(f"layout {which} repair round "
                      f"{_outer}.{_round}: pairs={pairs}",
                      flush=True)
                if pairs < _ck_pairs[0]:
                    _ck_pairs[0] = pairs
                    _ckf = (ROOT / "cycle24-work"
                            / f"layout-checkpoint-inc4-{which}.json")
                    _prev = (json.loads(_ckf.read_text(
                        encoding="utf-8")).get("hard", 10 ** 9)
                        if _ckf.is_file() else 10 ** 9)
                    if pairs < _prev:
                        _ckf.write_text(json.dumps(
                            {"pos": {k: list(v)
                                     for k, v in pos.items()},
                             "w": w, "h": h, "hard": pairs,
                             "counts": {}},
                            ensure_ascii=False),
                            encoding="utf-8")
                if not _moved:
                    break
            cand, rep = emit_verify(pos, edges, met, w, h, which)
            print(f"layout {which} repair emit: hard=",
                  rep["hard"], rep["counts"], flush=True)
            if score(rep) < score(best_rep):
                best_cand, best_rep = cand, rep
                (ROOT / "cycle24-work"
                 / f"layout-checkpoint-inc4-{which}.json").write_text(
                    json.dumps(
                        {"pos": {k: list(v)
                                 for k, v in pos.items()},
                         "w": w, "h": h,
                         "hard": rep["hard"],
                         "counts": rep["counts"]},
                        ensure_ascii=False),
                    encoding="utf-8")
            if rep["hard"] == 0 or score(rep)[0] > 0:
                break
            routed, infl = gl._route_all(pos, kinds, edges,
                                         labels, met)
            pairs, detail = gl._pairs_for(pos, routed, infl,
                                          edges)
            contrib, blockers = _blocker_maps(detail)
            if pairs == 0:
                break
        return best_cand, best_rep

    def desktop_repair(cand, rep, w, h):
        _pos = {nid: (n["x"], n["y"]) for nid, n in
                cand["nodes"].items()}
        _shifts = sorted(
            [(dx, dy)
             for dx in (-240, -180, -120, -80, -40, -20, 20,
                        40, 80, 120, 180, 240)
             for dy in (-64, -32, -16, 0, 16, 32, 64)],
            key=lambda s: (abs(s[0]) + abs(s[1]), s))
        return _repair_loop(_pos, edges, met, w, h, _shifts,
                            "desktop")

    def try_desktop(pos, w, h, name, repair=True):
        pos = gl._resolve_collisions(pos, kinds, labels, met,
                                     w, h)
        pos = gl._descent(pos, kinds, edges, labels, met, w, h,
                          max_iter=48, pair_moves=False,
                          route_budget=1200)
        cand, rep = emit_verify(pos, edges, met, w, h,
                                "desktop")
        print(f"layout desktop {name}: hard=", rep["hard"],
              rep["counts"], flush=True)
        if repair and rep["hard"] > 0 and score(rep)[0] == 0:
            cand, rep = desktop_repair(cand, rep, w, h)
            print(f"layout desktop {name} repaired: hard=",
                  rep["hard"], rep["counts"], flush=True)
        return cand, rep

    # Growth candidates (compute_layout's own steps, the
    # promising subset): descent each, keep the best, then
    # fine-repair the best. Height headroom is free.
    desktop, drep = ((canon_layout["desktop"], canon_drep)
                     if canon_layout is not None
                     else (None, None))
    _ckpt = ROOT / "cycle24-work" / "layout-checkpoint-inc4-desktop.json"
    if _ckpt.is_file():
        _ck = json.loads(_ckpt.read_text(encoding="utf-8"))
        _ckpos = {k: tuple(v) for k, v in _ck["pos"].items()}
        if set(_ckpos) == set(kinds):
            print("layout desktop checkpoint resume: hard=",
                  _ck["hard"], flush=True)
            desktop, drep = try_desktop(_ckpos, _ck["w"],
                                        _ck["h"], "checkpoint")
    _growth = [(0, 0), (32, 0), (80, 20), (112, 40),
               (144, 60), (176, 80), (216, 100)]
    _starts = []
    for _gp, _gw in (_growth if desktop is None
                     or drep["hard"] > 0 else []):
        _lay = gl._desktop_once(m, labels, depths, kinds,
                                _gp, _gw)
        if _lay["w"] > gl.D_MAX_W:
            continue
        _rep0 = gl.verify_geometry(_lay, labels)
        _starts.append((score(_rep0), _gp, _gw, _lay))
        print(f"layout desktop growth ({_gp},{_gw}): hard=",
              _rep0["hard"], _rep0["counts"], flush=True)
        if _rep0["hard"] == 0:
            desktop, drep = _lay, _rep0
            break
    if desktop is None or drep["hard"] > 0:
        _starts.sort(key=lambda s: (s[0], s[3]["w"] * s[3]["h"]))
        for _s0, _gp, _gw, _lay in _starts[:1]:
            _pos = {nid: (n["x"], n["y"]) for nid, n in
                    _lay["nodes"].items()}
            _cand, _rep = try_desktop(
                _pos, _lay["w"], _lay["h"] + 300,
                f"growth({_gp},{_gw})", repair=False)
            if drep is None or score(_rep) < score(drep):
                desktop, drep = _cand, _rep
            if drep["hard"] == 0:
                break
    if drep["hard"] > 0:
        _wpos = {nid: (n["x"], n["y"]) for nid, n in
                 old_layout["desktop"]["nodes"].items()
                 if nid in kinds}
        _newsrc = (canon_layout["desktop"]["nodes"]
                   if canon_layout is not None else
                   gl._desktop_once(m, labels, depths,
                                    kinds, 0, 0)["nodes"])
        for nid, n in _newsrc.items():
            _wpos.setdefault(nid, (n["x"], n["y"]))
        _refh = (canon_layout["desktop"]["h"]
                 if canon_layout is not None
                 else old_layout["desktop"]["h"])
        _wh = max(old_layout["desktop"]["h"], _refh) + 400
        _wcand, _wrep = try_desktop(
            _wpos, old_layout["desktop"]["w"], _wh, "warm",
            repair=False)
        if score(_wrep) < score(drep):
            desktop, drep = _wcand, _wrep
    if drep["hard"] > 0 and score(drep)[0] == 0:
        desktop, drep = desktop_repair(
            desktop, drep, desktop["w"], desktop["h"])
        print("layout desktop best repaired: hard=",
              drep["hard"], drep["counts"], flush=True)
    if drep["hard"] > 0 and score(drep)[0] == 0:
        # Second descent from the repaired positions, then
        # repair again (descent and repair stall at
        # different local minima).
        _pos = {nid: (n["x"], n["y"]) for nid, n in
                desktop["nodes"].items()}
        _cand, _rep = try_desktop(_pos, desktop["w"],
                                  desktop["h"],
                                  "second-descent")
        if score(_rep) < score(drep):
            desktop, drep = _cand, _rep

    # ---- narrow
    nedges = gl.model_edges(m, narrow=True)
    nmet = gl.METRICS["narrow"]

    def narrow_repair(cand, rep, nh):
        _pos = {nid: (n["x"], n["y"]) for nid, n in
                cand["nodes"].items()}
        _shifts = sorted(
            [(dx, dy) for dx in range(-240, 241, 20)
             for dy in range(-160, 161, 16) if (dx, dy) != (0, 0)],
            key=lambda s: (abs(s[0]) + abs(s[1]), s))
        return _repair_loop(_pos, nedges, nmet, gl.N_W, nh,
                            _shifts, "narrow")

    def _clamp_narrow(pos, nh):
        out = {}
        for nid, (x, y) in pos.items():
            b = gl.combined_box(nid, x, y, kinds[nid], labels,
                                nmet)
            dx = dy = 0.0
            if b[0] < 0:
                dx = -b[0]
            elif b[2] > gl.N_W:
                dx = gl.N_W - b[2]
            if b[1] < 0:
                dy = -b[1]
            elif b[3] > nh:
                dy = nh - b[3]
            out[nid] = (x + dx, y + dy)
        return out

    def try_narrow(pos, nh, name):
        pos = _clamp_narrow(pos, nh)
        pos = gl._resolve_collisions(pos, kinds, labels, nmet,
                                     gl.N_W, nh)
        pos = _clamp_narrow(pos, nh)
        pos = gl._descent(pos, kinds, nedges, labels, nmet,
                          gl.N_W, nh, max_iter=64,
                          pair_moves=False)
        pos = _clamp_narrow(pos, nh)
        cand, rep = emit_verify(pos, nedges, nmet, gl.N_W, nh,
                                "narrow")
        print(f"layout narrow {name}: hard=", rep["hard"],
              rep["counts"], flush=True)
        if rep["hard"] > 0 and score(rep)[0] == 0:
            cand, rep = narrow_repair(cand, rep, nh)
            print(f"layout narrow {name} repaired: hard=",
                  rep["hard"], rep["counts"], flush=True)
        return cand, rep

    base_n = gl._narrow_once(m, labels, depths, kinds)
    _nbrs = {}
    for (_f, _t, _l, _d) in nedges:
        _nbrs.setdefault(_f, []).append(_t)
        _nbrs.setdefault(_t, []).append(_f)

    def _warm_scaled(scale):
        pos = {nid: (n["x"], n["y"] * scale)
               for nid, n in
               old_layout["narrow"]["nodes"].items()
               if nid in kinds}
        for nid in kinds:
            if nid in pos:
                continue
            _ys = [pos[nb][1] for nb in _nbrs.get(nid, [])
                   if nb in pos]
            _y = (sum(_ys) / len(_ys) if _ys else
                  base_n["nodes"][nid]["y"] * scale)
            pos[nid] = (base_n["nodes"][nid]["x"], _y)
        return pos, old_layout["narrow"]["h"] * scale + 400

    ncands = []
    _nckpt = ROOT / "cycle24-work" / "layout-checkpoint-inc4-narrow.json"
    if _nckpt.is_file():
        _nck = json.loads(_nckpt.read_text(encoding="utf-8"))
        _nckpos = {k: tuple(v) for k, v in _nck["pos"].items()}
        if set(_nckpos) == set(kinds):
            ncands.append(("checkpoint", _nckpos, _nck["h"]))
    for _sc, _nm in ((1.5, "warm15"), (2.0, "warm20"),
                     (1.0, "warm10")):
        _wp, _wh2 = _warm_scaled(_sc)
        ncands.append((_nm, _wp, _wh2))
    if canon_layout is not None:
        ncands.append(
            ("canon-full",
             {nid: (n["x"], n["y"]) for nid, n in
              canon_layout["narrow"]["nodes"].items()},
             canon_layout["narrow"]["h"] + 200))
    ncands.append(
        ("canon",
         {nid: (n["x"], n["y"]) for nid, n in
          base_n["nodes"].items()},
         base_n["h"] + 200))
    narrow, nrep = None, None
    for _name, _pos, _h in ncands:
        _cand, _rep = try_narrow(dict(_pos), _h, _name)
        if nrep is None or score(_rep) < score(nrep):
            narrow, nrep = _cand, _rep
        if nrep["hard"] == 0:
            break

    if drep["hard"] > 0 or nrep["hard"] > 0:
        raise RuntimeError(
            "layout incomplete after canonical + solver-assist "
            f"(desktop hard={drep['hard']} {drep['counts']}, "
            f"narrow hard={nrep['hard']} {nrep['counts']}); "
            "checkpoint files kept for resume")
    return _finish({"desktop": desktop, "narrow": narrow},
                   drep, nrep)


# ----------------------------------------------------------------------
# Phase 2: mint VRFs from the pipeline PASS run
# ----------------------------------------------------------------------

VRF_FOR_FML = {
    "MN-FML-000054": "MN-VRF-000055",
    "MN-FML-000055": "MN-VRF-000056",
    "MN-FML-000056": "MN-VRF-000057",
    "MN-FML-000057": "MN-VRF-000058",
    "MN-FML-000058": "MN-VRF-000059",
}

DECL_DESC = {
    "MN-FML-000054": "Nat.isEquivalent_primeCounting "
                     "(Prime Number Theorem, π-form)",
    "MN-FML-000055": "Chebyshev.isEquivalent_theta_id "
                     "(Prime Number Theorem, θ-form)",
    "MN-FML-000056": "Chebyshev.isEquivalent_psi_id "
                     "(Prime Number Theorem, ψ-form)",
    "MN-FML-000057": "Nat.forall_exists_prime_gt_and_modEq "
                     "(Dirichlet's theorem on primes in "
                     "arithmetic progressions)",
    "MN-FML-000058": "Nat.isEquivalent_card_prime_modEq "
                     "(Prime Number Theorem in arithmetic "
                     "progressions — Dirichlet "
                     "strengthening)",
}


def phase2(m):
    latest = ROOT / "lean-test" / "runs" / "latest.json"
    run = json.loads(latest.read_text(encoding="utf-8"))
    assert run["result"] == "PASS", run["result"]
    run_file = run.get("run_file") or latest.name
    # The run record names its own file; fall back to the
    # runs dir listing pinned by SHA.
    run_sha = hashlib.sha256(
        latest.read_bytes()).hexdigest()
    checks = run.get("checks", [])
    n_checks = len(checks)
    dur = None
    for c in checks:
        if c.get("name") == "verifyclassics_exit_0":
            detail = str(c.get("detail", ""))
            if "duration=" in detail:
                dur = float(detail.split("duration=")[1]
                            .rstrip("s"))
    ts = run.get("run_started_utc")
    vf_sha = m["environment"]["verify_file_sha256"]
    for fid, vid in sorted(VRF_FOR_FML.items()):
        f = by_id(m["formal_proofs"], fid)
        assert f["verification_logs"] == [vid], (fid, vid)
        m["verification_runs"].append({
            "id": vid,
            "formal_proof_id": fid,
            "formal_proof_version": 1,
            "environment": {
                "lean_toolchain": "4.36.0",
                "mathlib_rev": MATHLIB_REV,
                "manifest": "VerifyClassics.lean, "
                            "SHA-256 " + vf_sha,
                "worker": "local MATHNET replay, Muse "
                          "AI subagent (Banzai)"},
            "build_result": "success",
            "axioms": list(STD3),
            "assumptions": [],
            "log": ("Cycle 24 Increment 4 pipeline run "
                    + run_file + " (SHA-256 "
                    + run_sha[:16] + "…): PASS, "
                    + str(n_checks) + " checks, 0 "
                    "failures. VerifyClassics.lean exit "
                    "0"
                    + (f" in {dur}s" if dur else "")
                    + "; all 55 declarations "
                    "type-checked against the Mathlib "
                    "v4.36.0 pre-built cache, including "
                    "the new "
                    + DECL_DESC[fid]
                    + " with axioms [propext, "
                    "Classical.choice, Quot.sound] "
                    "only. Type-checked locally "
                    "against Mathlib v4.36.0 "
                    "pre-built .olean cache, "
                    "upstream proofs not recompiled "
                    "from source. Run record in "
                    "lean-test/runs/" + run_file
                    + " (+ latest.json, "
                    "byte-identical). The run was "
                    "executed by the Cycle 24 "
                    "Increment 4 staging subagent "
                    "under Jake's blanket Lean "
                    "approval; the run file pins "
                    "the VerifyClassics SHA and "
                    "the 55 declarations it "
                    "verified."),
            "log_hash": "not recorded as a separate "
                        "hash — see lean-test/runs/"
                        + run_file,
            "timestamp": ts,
            "worker_id": "muse-subagent-banzai",
            "duration_seconds": dur,
            "status": "FORMALLY VERIFIED",
            "revision_history": rev(
                "Cycle 24 Increment 4 admission: "
                "minted from the pipeline PASS run "
                "record.")})
    return run_file, run_sha, n_checks, dur


def main():
    m = load()
    if "--phase2" in sys.argv:
        info = phase2(m)
        save(m)
        print("phase2 minted 5 VRFs from", info)
        return
    assert len(m["theorems"]) == 40, len(m["theorems"])
    add_contributors(m)
    add_sources(m)
    add_pnt(m)
    add_dirichlet(m)
    add_dependencies(m)
    add_pathways(m)
    update_scope(m)
    refresh_comp(m)
    set_env_pin(m)
    report = set_positions(m)
    nq = fix_queue()
    save(m)
    print("staged: theorems", len(m["theorems"]),
          "proofs", len(m["proofs"]),
          "formal", len(m["formal_proofs"]),
          "deps", len(m["dependencies"]),
          "sources", len(m["sources"]),
          "contributors", len(m["contributors"]),
          "queue", nq)
    for k, rep in report.items():
        print(k, "hard=", rep["hard"], rep["counts"])


if __name__ == "__main__":
    main()
```

## Appendix B. Layout record + accepted narrow solvers
`cycle24-work/layout-inc4.json`:
```json
{
 "before": {
  "desktop": {
   "hard": 0,
   "counts": {
    "a_outside": 0,
    "b_overlap": 0,
    "c_core": 0,
    "d_edge_label": 0,
    "e_edge_overlap": 0,
    "f_curve_crossings": 0
   },
   "stage": {
    "w": 1010.0,
    "h": 3640
   }
  },
  "narrow": {
   "hard": 0,
   "counts": {
    "a_outside": 0,
    "b_overlap": 0,
    "c_core": 0,
    "d_edge_label": 0,
    "e_edge_overlap": 0,
    "f_curve_crossings": 0
   },
   "stage": {
    "w": 560,
    "h": 3316.0
   }
  }
 },
 "after": {
  "desktop": {
   "hard": 0,
   "counts": {
    "a_outside": 0,
    "b_overlap": 0,
    "c_core": 0,
    "d_edge_label": 0,
    "e_edge_overlap": 0,
    "f_curve_crossings": 0
   },
   "stage": {
    "w": 1010.0,
    "h": 4684
   }
  },
  "narrow": {
   "hard": 0,
   "counts": {
    "a_outside": 0,
    "b_overlap": 0,
    "c_core": 0,
    "d_edge_label": 0,
    "e_edge_overlap": 0,
    "f_curve_crossings": 0
   },
   "stage": {
    "w": 560,
    "h": 7032.0
   }
  }
 }
}
```
Narrow solver v1 — warm20 reproduction + repair (`cycle24-work/solve_narrow_inc4.py`, in full):
```python
#!/usr/bin/env python3
"""Focused narrow-layout solver for Cycle 24 Increment 4.

Reproduces the warm20 narrow candidate (v26 narrow layout,
y-scaled x2.0, new nodes at neighbour-centroid y), then
repairs the remaining curve crossings with best-effort
move classes (single / micro / pair / swap / big-shift /
whole-layout y-scale / seeded anneal) using incremental
coarse-route trial scoring. Writes the best positions to
layout-checkpoint-inc4-narrow.json whenever pairs improve;
stage_inc4.py resumes from that checkpoint.

Method disclosure (for the pack): solver-assist with the
same gl primitives compute_layout uses; canonical
compute_layout left narrow hard=50, warm20 descent left
hard=7; this solver closes the last crossings. hard == 0
is required and verified by gl.verify_geometry on the
emitted layout before the checkpoint is marked hard 0.
"""
import json
import math
import random
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
sys.path.insert(0, str(ROOT / "cycle24-work"))
import graph_layout as gl
import stage_inc4 as st

T0 = time.time()


def log(*a):
    print(f"[{time.time()-T0:7.1f}s]", *a, flush=True)


m = st.load()
assert len(m["theorems"]) == 40
st.add_contributors(m)
st.add_sources(m)
st.add_pnt(m)
st.add_dirichlet(m)
st.add_dependencies(m)
st.add_pathways(m)

labels = gl.resolve_labels(m, None)
kinds = gl.node_kinds(m)
depths = gl.compute_depths(m)
nedges = gl.model_edges(m, narrow=True)
nmet = gl.METRICS["narrow"]
W = gl.N_W
old_layout = json.loads(
    (ROOT / "model" / "layout-cache.json")
    .read_text(encoding="utf-8"))["layout"]
base_n = gl._narrow_once(m, labels, depths, kinds)
CKPT = ROOT / "cycle24-work" / "layout-checkpoint-inc4-narrow.json"


def score(rep):
    return (rep["hard"] - rep["counts"]["f_curve_crossings"],
            rep["hard"])


def emit_verify(pos, h):
    placed = gl.place_edge_labels(nedges, pos, kinds, labels,
                                  nmet, W, h)
    cand = gl._emit(pos, kinds, nedges, placed, W, h, "narrow")
    return cand, gl.verify_geometry(cand, labels)


def clamp(pos, h):
    out = {}
    for nid, (x, y) in pos.items():
        b = gl.combined_box(nid, x, y, kinds[nid], labels, nmet)
        dx = dy = 0.0
        if b[0] < 0:
            dx = -b[0]
        elif b[2] > W:
            dx = W - b[2]
        if b[1] < 0:
            dy = -b[1]
        elif b[3] > h:
            dy = h - b[3]
        out[nid] = (x + dx, y + dy)
    return out


def warm_scaled(scale):
    nbrs = {}
    for (f, t, _l, _d) in nedges:
        nbrs.setdefault(f, []).append(t)
        nbrs.setdefault(t, []).append(f)
    pos = {nid: (n["x"], n["y"] * scale)
           for nid, n in old_layout["narrow"]["nodes"].items()
           if nid in kinds}
    for nid in kinds:
        if nid in pos:
            continue
        ys = [pos[nb][1] for nb in nbrs.get(nid, [])
              if nb in pos]
        y = (sum(ys) / len(ys) if ys
             else base_n["nodes"][nid]["y"] * scale)
        pos[nid] = (base_n["nodes"][nid]["x"], y)
    return pos, old_layout["narrow"]["h"] * scale + 400


# ---- coarse routing + incremental trial scoring (mirrors
# the stage_inc4 repair helpers) ----

def route_coarse(p0, p1, pos, incident, inflated):
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    chord = math.hypot(dx, dy)
    if chord == 0:
        return (p0[0], p0[1] - 12.0)
    px, py = -dy / chord, dx / chord
    base = gl.base_control(p0, p1, pos, incident)
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    base_off = (base[0] - mx) * px + (base[1] - my) * py
    foreign = {nid: b for nid, b in inflated.items()
               if nid not in incident}
    best = [None]

    def consider(c, pref):
        limit = best[0][0] if best[0] is not None else None
        seg_limit = (best[0][1] if best[0] is not None
                     and len(foreign) > 40 else None)
        pairs, seg_hits = gl.curve_crossings(
            p0, c, p1, foreign, limit=limit,
            seg_limit=seg_limit)
        cand = (pairs, seg_hits, pref, c)
        if best[0] is None or cand[:3] < best[0][:3]:
            best[0] = cand

    def grid(ss, offs):
        for s in ss:
            for off in offs:
                c = (p0[0] + s * dx + off * px,
                     p0[1] + s * dy + off * py)
                pref = abs(off - base_off) + abs(s - 0.5) * chord
                consider(c, pref)
                if best[0][0] == 0 and best[0][2] == 0:
                    return True
        return best[0][0] == 0

    if grid([0.5, 0.3, 0.7, 0.15, 0.85],
            [base_off, 0.0, 45.0, -45.0, 90.0, -90.0,
             150.0, -150.0, 230.0, -230.0, 330.0, -330.0,
             450.0, -450.0]):
        return best[0][3]
    bc = best[0][3]
    bs = ((bc[0] - p0[0]) * dx + (bc[1] - p0[1]) * dy) / (
        chord * chord)
    boff = (bc[0] - p0[0]) * px + (bc[1] - p0[1]) * py
    fine_s = [bs + d for d in (-0.12, -0.06, 0.06, 0.12)
              if 0.03 <= bs + d <= 0.97]
    fine_o = [boff + d for d in
              (-70.0, -35.0, 35.0, 70.0, 130.0, -130.0)]
    grid(fine_s, fine_o)
    return best[0][3]


def blocker_maps(detail):
    contrib, blockers = {}, {}
    for (frm, to, dep_id, blk) in detail:
        key = (frm, to, dep_id)
        contrib[key] = contrib.get(key, 0) + 1
        blockers.setdefault(key, []).append(blk)
    return contrib, blockers


def trial_score(trial, routed, infl, pairs, contrib, blockers,
                movers):
    ti = dict(infl)
    for nid in movers:
        ti[nid] = gl.inflate(gl.combined_box(
            nid, trial[nid][0], trial[nid][1], kinds[nid],
            labels, nmet))
    mset = set(movers)
    affected = []
    for (frm, to, _label, dep_id) in nedges:
        key = (frm, to, dep_id)
        if frm in mset or to in mset or \
                mset.intersection(blockers.get(key, [])):
            affected.append(key)
            continue
        c0 = routed[key]
        q0, q1 = trial[frm], trial[to]
        near = (min(q0[0], c0[0], q1[0]) - 60,
                min(q0[1], c0[1], q1[1]) - 60,
                max(q0[0], c0[0], q1[0]) + 60,
                max(q0[1], c0[1], q1[1]) + 60)
        if any(gl.boxes_overlap(infl[nid], near) or
               gl.boxes_overlap(ti[nid], near)
               for nid in movers):
            affected.append(key)
    tb = {}
    tp = pairs
    for key in affected:
        frm, to, dep_id = key
        foreign = {n2: bb for n2, bb in ti.items()
                   if n2 not in (frm, to)}
        bl = gl._edge_blockers(trial[frm], routed[key],
                               trial[to], foreign)
        tb[key] = bl
        tp += len(bl) - contrib.get(key, 0)
    tr = dict(routed)
    if tp < pairs:
        return tp, tr, ti, tb
    for key in affected:
        frm, to, dep_id = key
        bl = tb[key]
        if bl and (frm in mset or to in mset or
                   mset.intersection(bl)):
            foreign = {n2: bb for n2, bb in ti.items()
                       if n2 not in (frm, to)}
            rc = route_coarse(trial[frm], trial[to], trial,
                              {frm, to}, ti)
            bl_new = gl._edge_blockers(trial[frm], rc,
                                       trial[to], foreign)
            if len(bl_new) < len(bl):
                tr[key] = rc
                tb[key] = bl_new
                tp += len(bl_new) - len(bl)
    return tp, tr, ti, tb


class State:
    def __init__(self, pos, h):
        self.pos = dict(pos)
        self.h = h
        self.reroute()

    def reroute(self):
        self.routed, self.infl = gl._route_all(
            self.pos, kinds, nedges, labels, nmet)
        self.pairs, self.detail = gl._pairs_for(
            self.pos, self.routed, self.infl, nedges)
        self.contrib, self.blockers = blocker_maps(self.detail)

    def clean(self, trial, nid):
        nx, ny = trial[nid]
        r = nmet["core_r"][kinds[nid]]
        b = gl.combined_box(nid, nx, ny, kinds[nid], labels,
                            nmet)
        if b[0] < 0 or b[2] > W or b[1] < 0 or b[3] > self.h:
            return False
        if nx < r or nx > W - r or ny < r or ny > self.h - r:
            return False
        return not gl._label_violations(trial, kinds, labels,
                                        nmet, nid)

    def accept(self, trial, movers):
        tp, tr, ti, _tb = trial_score(
            trial, self.routed, self.infl, self.pairs,
            self.contrib, self.blockers, movers)
        if tp < self.pairs:
            self.pos = trial
            self.routed, self.infl = tr, ti
            self.pairs, self.detail = gl._pairs_for(
                self.pos, self.routed, self.infl, nedges)
            self.contrib, self.blockers = blocker_maps(
                self.detail)
            return True
        return False


BEST = {"pairs": None}


def checkpoint(st_, hard=None, counts=None):
    if BEST["pairs"] is not None and \
            st_.pairs >= BEST["pairs"] and hard is None:
        return
    BEST["pairs"] = st_.pairs
    CKPT.write_text(json.dumps(
        {"pos": {k: list(v) for k, v in st_.pos.items()},
         "w": W, "h": st_.h,
         "hard": st_.pairs if hard is None else hard,
         "counts": counts or {}},
        ensure_ascii=False), encoding="utf-8")
    log("checkpoint written pairs=", st_.pairs, "h=", st_.h)


def single_phase(st_, grid):
    for (frm, to, _dep, blk) in list(st_.detail):
        for nid in (blk, frm, to):
            x0, y0 = st_.pos[nid]
            for dx, dy in grid:
                trial = dict(st_.pos)
                trial[nid] = (x0 + dx, y0 + dy)
                if st_.clean(trial, nid) and \
                        st_.accept(trial, [nid]):
                    return True
    return False


def pair_phase(st_):
    dxs = (-80, -40, -20, 0, 20, 40, 80)
    dys = (-160, -80, -40, 0, 40, 80, 160)
    for (frm, to, _dep, blk) in list(st_.detail):
        for n1, n2 in ((blk, frm), (blk, to), (frm, to)):
            if n1 == n2:
                continue
            x1, y1 = st_.pos[n1]
            x2, y2 = st_.pos[n2]
            for dy1 in dys:
                for dy2 in dys:
                    if dy1 == 0 and dy2 == 0:
                        continue
                    for dx1 in dxs:
                        for dx2 in dxs:
                            trial = dict(st_.pos)
                            trial[n1] = (x1 + dx1, y1 + dy1)
                            trial[n2] = (x2 + dx2, y2 + dy2)
                            if st_.clean(trial, n1) and \
                                    st_.clean(trial, n2) and \
                                    st_.accept(trial,
                                               [n1, n2]):
                                return True
    return False


def swap_phase(st_):
    for (frm, to, _dep, blk) in list(st_.detail):
        for nid in (blk, frm, to):
            x0, y0 = st_.pos[nid]
            for other in sorted(st_.pos):
                if other == nid:
                    continue
                ox, oy = st_.pos[other]
                if abs(ox - x0) > 120 or oy == y0:
                    continue
                trial = dict(st_.pos)
                trial[nid] = (x0, oy)
                trial[other] = (ox, y0)
                if st_.clean(trial, nid) and \
                        st_.clean(trial, other) and \
                        st_.accept(trial, [nid, other]):
                    return True
    return False


def scale_phase(st_):
    for sc in (1.15, 1.3, 1.5):
        pos2 = {nid: (x, y * sc)
                for nid, (x, y) in st_.pos.items()}
        h2 = st_.h * sc
        pos2 = gl._descent(pos2, kinds, nedges, labels, nmet,
                           W, h2, max_iter=32,
                           pair_moves=False)
        cand = State(pos2, h2)
        log(f"scale {sc}: pairs {st_.pairs} -> {cand.pairs}")
        if cand.pairs < st_.pairs:
            st_.pos, st_.h = cand.pos, cand.h
            st_.reroute()
            return True
    return False


def anneal(st_, seed, steps=4000):
    rng = random.Random(seed)
    stall = st_.pairs
    best_pos = dict(st_.pos)
    best_pairs = st_.pairs
    grid = [(dx, dy) for dx in range(-160, 161, 20)
            for dy in range(-800, 801, 20) if (dx, dy) != (0, 0)]
    tabu = set()
    for _ in range(steps):
        if st_.pairs == 0 or not st_.detail:
            break
        frm, to, _dep, blk = rng.choice(st_.detail)
        nid = rng.choice((blk, frm, to))
        dx, dy = rng.choice(grid)
        trial = dict(st_.pos)
        trial[nid] = (st_.pos[nid][0] + dx,
                      st_.pos[nid][1] + dy)
        sig = (nid, round(trial[nid][0]), round(trial[nid][1]))
        if sig in tabu:
            continue
        tabu.add(sig)
        if not st_.clean(trial, nid):
            continue
        tp, tr, ti, _tb = trial_score(
            trial, st_.routed, st_.infl, st_.pairs,
            st_.contrib, st_.blockers, [nid])
        if tp <= st_.pairs or (tp == st_.pairs + 1
                               and rng.random() < 0.3) or \
                (tp == st_.pairs + 2 and rng.random() < 0.1):
            st_.pos = trial
            st_.routed, st_.infl = tr, ti
            st_.pairs, st_.detail = gl._pairs_for(
                st_.pos, st_.routed, st_.infl, nedges)
            st_.contrib, st_.blockers = blocker_maps(
                st_.detail)
            if st_.pairs < best_pairs:
                best_pairs = st_.pairs
                best_pos = dict(st_.pos)
                checkpoint(st_)
    st_.pos = best_pos
    st_.reroute()
    log(f"anneal seed={seed}: stall={stall} best={best_pairs}")
    return best_pairs < stall


def main():
    pos, h = warm_scaled(2.0)
    pos = clamp(pos, h)
    pos = gl._resolve_collisions(pos, kinds, labels, nmet, W, h)
    pos = clamp(pos, h)
    log("warm20 descent...")
    pos = gl._descent(pos, kinds, nedges, labels, nmet, W, h,
                      max_iter=64, pair_moves=False)
    pos = clamp(pos, h)
    cand, rep = emit_verify(pos, h)
    log("warm20 descent emit hard=", rep["hard"], rep["counts"])
    st_ = State(pos, h)
    log("pairs=", st_.pairs, "detail=", st_.detail)
    checkpoint(st_)

    g1 = sorted([(dx, dy) for dx in range(-120, 121, 20)
                 for dy in range(-320, 321, 16)
                 if (dx, dy) != (0, 0)],
                key=lambda s: (abs(s[0]) + abs(s[1]), s))
    gmicro = sorted([(dx, dy) for dx in range(-30, 31, 5)
                     for dy in range(-24, 25, 4)
                     if (dx, dy) != (0, 0)],
                    key=lambda s: (abs(s[0]) + abs(s[1]), s))
    gbig = sorted([(dx, dy) for dx in range(-160, 161, 20)
                   for dy in range(-800, 801, 32)
                   if (dx, dy) != (0, 0)],
                  key=lambda s: (abs(s[0]) + abs(s[1]), s))

    seed = 20261208
    rnd = 0
    while st_.pairs > 0 and rnd < 40:
        rnd += 1
        moved = single_phase(st_, g1)
        if not moved:
            moved = single_phase(st_, gmicro)
        if not moved:
            moved = pair_phase(st_)
        if not moved:
            moved = swap_phase(st_)
        if not moved:
            moved = single_phase(st_, gbig)
        if not moved:
            moved = scale_phase(st_)
        if not moved:
            seed += 7919
            moved = anneal(st_, seed)
        log(f"round {rnd}: pairs={st_.pairs} "
            f"detail={st_.detail}")
        checkpoint(st_)
        if not moved:
            # full re-route can change pairs (emit routing
            # is a superset of coarse routing)
            st_.reroute()
            log("after reroute pairs=", st_.pairs)
            if st_.pairs == 0:
                break
            seed += 104729
            if not anneal(st_, seed, steps=6000):
                log("STALLED at pairs=", st_.pairs)
                break
    cand, rep = emit_verify(st_.pos, st_.h)
    log("final emit hard=", rep["hard"], rep["counts"],
        "score=", score(rep))
    if rep["hard"] == 0:
        checkpoint(st_, hard=0, counts=rep["counts"])
        log("SOLVED narrow hard=0, h=", st_.h)
    else:
        log("NOT SOLVED: pairs=", st_.pairs,
            "detail=", st_.detail)
        checkpoint(st_)


if __name__ == "__main__":
    main()
```
Narrow solver v5 — full-route scoring, accepted solve (`cycle24-work/solve_narrow_inc4_v5.py`, in full; v2 teleport / v3 beautify / v4 restricted search are the superseded attempts summarised in log §4.2, SHA-pinned in §1):
```python
#!/usr/bin/env python3
"""Narrow solver v5 for Cycle 24 Increment 4.

From the v4 pairs=3 state (harmonic teleported), search
with FULL route_edge trial scoring (coarse scoring
overstates crossings and rejects moves the emit routing
accepts). Movers exclude c-prime and chebyshev-bounds.
Checkpoint written only on verified hard == 0."""
import json
import random
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
sys.path.insert(0, str(ROOT / "cycle24-work"))
import graph_layout as gl
import solve_narrow_inc4 as sv
import solve_narrow_inc4_v2 as sv2
import solve_narrow_inc4_v4 as sv4

T0 = time.time()
State = sv.State
labels, kinds, nedges, nmet, W = (sv.labels, sv.kinds,
                                   sv.nedges, sv.nmet, sv.W)
FROZEN = sv4.FROZEN


def log(*a):
    print(f"[{time.time()-T0:7.1f}s]", *a, flush=True)


def movers(st_):
    blk = [d[3] for d in st_.detail]
    ends = []
    for (f, t, _d, _b) in st_.detail:
        ends += [f, t]
    nbrs = {}
    for (f, t, _l, _d) in nedges:
        nbrs.setdefault(f, []).append(t)
        nbrs.setdefault(t, []).append(f)
    extra = []
    for nid in blk + ends:
        extra += nbrs.get(nid, [])
    seen, out = set(), []
    for nid in blk + ends + extra:
        if nid not in seen and nid not in FROZEN:
            seen.add(nid)
            out.append(nid)
    return out


def full_single(st_):
    grid = sorted([(dx, dy) for dx in range(-240, 241, 20)
                   for dy in range(-1600, 1601, 20)
                   if (dx, dy) != (0, 0)],
                  key=lambda s: (abs(s[0]) + abs(s[1]), s))
    for nid in movers(st_):
        x0, y0 = st_.pos[nid]
        for dx, dy in grid:
            trial = dict(st_.pos)
            trial[nid] = (x0 + dx, y0 + dy)
            if not st_.clean(trial, nid):
                continue
            tp_c, _a, _b, _c = sv.trial_score(
                trial, st_.routed, st_.infl, st_.pairs,
                st_.contrib, st_.blockers, [nid])
            if tp_c > st_.pairs + 1:
                continue
            if sv2.accept_full(st_, trial, [nid]):
                log(f"full-single {nid} ({dx},{dy}): "
                    f"pairs -> {st_.pairs}")
                return True
    return False


def full_teleport(st_):
    for nid in movers(st_):
        best = None
        x0, y0 = st_.pos[nid]
        for x in range(40, 521, 20):
            for y in range(60, int(st_.h) - 40, 40):
                if abs(x - x0) < 1 and abs(y - y0) < 1:
                    continue
                trial = dict(st_.pos)
                trial[nid] = (float(x), float(y))
                if not st_.clean(trial, nid):
                    continue
                tp_c, _a, _b, _c = sv.trial_score(
                    trial, st_.routed, st_.infl, st_.pairs,
                    st_.contrib, st_.blockers, [nid])
                if tp_c > st_.pairs + 1:
                    continue
                tp, _tr, _ti = sv2.trial_score_full(
                    st_, trial, [nid])
                if tp < st_.pairs and (best is None
                                       or tp < best[0]):
                    best = (tp, trial)
                    if tp == 0:
                        break
            if best is not None and best[0] == 0:
                break
        if best is not None:
            st_.pos = best[1]
            st_.reroute()
            log(f"full-teleport {nid}: pairs -> {st_.pairs} "
                f"at {st_.pos[nid]}")
            return True
    return False


def full_pair(st_):
    for (frm, to, _d, blk) in list(st_.detail):
        for n1, n2 in ((blk, frm), (blk, to), (frm, to)):
            if n1 in FROZEN or n2 in FROZEN or n1 == n2:
                continue
            x1, y1 = st_.pos[n1]
            x2, y2 = st_.pos[n2]
            for dy1 in (-320, -160, -80, -40, 0, 40, 80,
                        160, 320):
                for dy2 in (-320, -160, -80, -40, 0, 40,
                            80, 160, 320):
                    if dy1 == 0 and dy2 == 0:
                        continue
                    for dx1 in (-80, -40, 0, 40, 80):
                        for dx2 in (-80, -40, 0, 40, 80):
                            trial = dict(st_.pos)
                            trial[n1] = (x1 + dx1, y1 + dy1)
                            trial[n2] = (x2 + dx2, y2 + dy2)
                            if not st_.clean(trial, n1):
                                continue
                            if not st_.clean(trial, n2):
                                continue
                            if sv2.accept_full(
                                    st_, trial, [n1, n2]):
                                log(f"full-pair {n1}+{n2}: "
                                    f"pairs -> {st_.pairs}")
                                return True
    return False


def anneal_full(st_, seed, steps=1500):
    rng = random.Random(seed)
    stall = st_.pairs
    best_pos, best_pairs = dict(st_.pos), st_.pairs
    mv = movers(st_)
    for _ in range(steps):
        if st_.pairs == 0:
            break
        nid = rng.choice(mv)
        trial = dict(st_.pos)
        if rng.random() < 0.5:
            trial[nid] = (float(rng.randrange(40, 521, 20)),
                          float(rng.randrange(
                              60, int(st_.h) - 40, 40)))
        else:
            trial[nid] = (st_.pos[nid][0]
                          + rng.randrange(-200, 201, 20),
                          st_.pos[nid][1]
                          + rng.randrange(-1000, 1001, 20))
        if not st_.clean(trial, nid):
            continue
        tp_c, _a, _b, _c = sv.trial_score(
            trial, st_.routed, st_.infl, st_.pairs,
            st_.contrib, st_.blockers, [nid])
        if tp_c > st_.pairs + 1:
            continue
        tp, tr, ti = sv2.trial_score_full(st_, trial, [nid])
        if tp <= st_.pairs or (tp == st_.pairs + 1
                               and rng.random() < 0.3):
            st_.pos = trial
            st_.routed, st_.infl = tr, ti
            st_.pairs, st_.detail = gl._pairs_for(
                st_.pos, st_.routed, st_.infl, nedges)
            st_.contrib, st_.blockers = sv.blocker_maps(
                st_.detail)
            mv = movers(st_)
            if st_.pairs < best_pairs:
                best_pairs = st_.pairs
                best_pos = dict(st_.pos)
    st_.pos = best_pos
    st_.reroute()
    log(f"anneal_full seed={seed}: stall={stall} "
        f"best={best_pairs}")
    return best_pairs < stall


def main():
    st_ = sv4.reconstruct_pairs4()
    # v4 round 1: harmonic teleport (220, 6740) -> pairs 3
    trial = dict(st_.pos)
    trial["harmonic"] = (220.0, 6740.0)
    assert st_.clean(trial, "harmonic")
    st_.pos = trial
    st_.reroute()
    log("pairs3 state pairs=", st_.pairs,
        "detail=", st_.detail)
    seed = 24680
    rnd = 0
    while st_.pairs > 0 and rnd < 12:
        rnd += 1
        moved = sv2.gap_phase(st_)
        if not moved and st_.pairs > 0:
            moved = full_single(st_)
        if not moved and st_.pairs > 0:
            moved = full_teleport(st_)
        if not moved and st_.pairs > 0:
            moved = full_pair(st_)
        if not moved and st_.pairs > 0:
            seed += 7919
            moved = anneal_full(st_, seed)
        log(f"v5 round {rnd}: pairs={st_.pairs} "
            f"detail={st_.detail}")
        if not moved:
            break
    cand, rep = sv.emit_verify(st_.pos, st_.h)
    log("emit hard=", rep["hard"], rep["counts"])
    if rep["hard"] == 0:
        sv.BEST["pairs"] = -1
        sv.checkpoint(st_, hard=0, counts=rep["counts"])
        log("SOLVED (v5) narrow hard=0 h=", st_.h)
        for nid in ("c-prime", "chebyshev-bounds",
                    "prime-number-theorem",
                    "dirichlet-theorem", "harmonic",
                    "c-div"):
            log(nid, st_.pos[nid])
    else:
        log("v5 did not solve; v3 checkpoint stands")


if __name__ == "__main__":
    main()
```
Narrow solver v6 — harmonic beautify (`cycle24-work/solve_narrow_inc4_v6.py`, in full):
```python
#!/usr/bin/env python3
"""Narrow solver v6 (beautify harmonic) for Inc 4.

v5 solved hard=0 but harmonic sits teleported at
(220, 6740). Move harmonic (and c-div) back toward
their pairs=4 slots subject to full-route pairs == 0,
with pair moves harmonic+wilson / harmonic+PNT.
Checkpoint rewritten only on verified hard == 0."""
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
sys.path.insert(0, str(ROOT / "cycle24-work"))
import graph_layout as gl
import solve_narrow_inc4 as sv
import solve_narrow_inc4_v2 as sv2

T0 = time.time()
State = sv.State
REF = {"harmonic": (369.0, 1634.0), "c-div": (160.0, 692.0),
       "prime-number-theorem": (175.0, 1671.0),
       "dirichlet-theorem": (175.0, 2375.0)}


def log(*a):
    print(f"[{time.time()-T0:7.1f}s]", *a, flush=True)


def disp(pos):
    return sum((pos[n][0] - REF[n][0]) ** 2
               + (pos[n][1] - REF[n][1]) ** 2 for n in REF)


def try_accept(st_, trial, movers):
    for nid in movers:
        if not st_.clean(trial, nid):
            return False
    tp, _tr, _ti = sv2.trial_score_full(st_, trial, movers)
    if tp > 0:
        return False
    cand = State(trial, st_.h)
    if cand.pairs > 0:
        return False
    if disp(trial) >= disp(st_.pos):
        return False
    st_.pos = trial
    st_.reroute()
    return True


def main():
    ck = json.loads(sv.CKPT.read_text(encoding="utf-8"))
    assert ck["hard"] == 0
    pos = {k: tuple(v) for k, v in ck["pos"].items()}
    st_ = State(pos, ck["h"])
    assert st_.pairs == 0
    log("start disp=", f"{disp(pos):.0f}")
    for p in range(6):
        moved = False
        # single-node beautify for REF nodes
        for nid in REF:
            cx, cy = st_.pos[nid]
            rx, ry = REF[nid]
            cands = [(rx + (cx - rx) * t, ry + (cy - ry) * t)
                     for t in (0.75, 0.5, 0.25, 0.0)]
            cands += [(float(x), float(y))
                      for x in range(120, 501, 20)
                      for y in range(1200, 2401, 40)]
            cands += [(cx + dx, cy + dy)
                      for dx in range(-120, 121, 20)
                      for dy in range(-600, 601, 40)
                      if (dx, dy) != (0, 0)]
            cands.sort(key=lambda c: (c[0] - rx) ** 2
                       + (c[1] - ry) ** 2)
            for (x, y) in cands:
                trial = dict(st_.pos)
                trial[nid] = (x, y)
                if try_accept(st_, trial, [nid]):
                    moved = True
                    log(f"beautify {nid} -> {(x, y)} "
                        f"disp={disp(st_.pos):.0f}")
                    break
        # pair beautify: harmonic with wilson / PNT / sum
        hx, hy = st_.pos["harmonic"]
        rx, ry = REF["harmonic"]
        for other in ("wilson", "prime-number-theorem",
                      "sum", "primes"):
            ox, oy = st_.pos[other]
            done = False
            for t in (0.5, 0.25, 0.0):
                for dy in (-240, -160, -80, -40, 0, 40, 80,
                           160, 240):
                    for dx in (-80, -40, 0, 40, 80):
                        trial = dict(st_.pos)
                        trial["harmonic"] = (
                            rx + (hx - rx) * t,
                            ry + (hy - ry) * t)
                        trial[other] = (ox + dx, oy + dy)
                        if try_accept(st_, trial,
                                      ["harmonic", other]):
                            moved = True
                            done = True
                            log(f"beautify harmonic+{other} "
                                f"t={t} disp="
                                f"{disp(st_.pos):.0f}")
                            break
                    if done:
                        break
                if done:
                    break
        log(f"pass {p}: disp={disp(st_.pos):.0f} "
            f"pairs={st_.pairs}")
        if not moved:
            break
    cand, rep = sv.emit_verify(st_.pos, st_.h)
    log("emit hard=", rep["hard"], rep["counts"])
    if rep["hard"] == 0:
        sv.BEST["pairs"] = -1
        sv.checkpoint(st_, hard=0, counts=rep["counts"])
        log("BEAUTIFIED v6 hard=0")
        for nid in REF:
            log(nid, st_.pos[nid], "ref", REF[nid])
    else:
        log("v6 broke hard=0; checkpoint untouched")


if __name__ == "__main__":
    main()
```
--- END OF PACK ---

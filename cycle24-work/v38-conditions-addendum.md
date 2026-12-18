
## v38 evidence conditions addendum — 18 Dec 2026 (Gemini 18:35 verdict items 1-3)
Frozen identity untouched, no rebuild: model/generated-prototype-v38.html 2414549B SHA-256 4dcee8660277820566593b7f4fb61f5498ce8fd50a33bc34e0a7759454d9e154 marker v38-8904f234da14. Counts 63 Established / 49 Research Lab / 25 Breakthroughs. UPLOAD CLEARED: NO pending Gemini re-audit. £0, NQE 8.7 quarantined.

### 1. R59 vs R18 reconciliation + verbatim test diff
RECONCILIATION: there is NO "R59" guard in model/test_prototype.py (grep R59 = 0 hits) and no "PASS R59" line exists or can exist. "R59" in the dispatch prompt was a naming error. The actual guard is the R18 leak guard inside the existing R18 check; its PASS line is the verbatim "PASS R18 ... 25 breakthroughs" line in section 3 below. Verbatim diff -u (pre-fix backup vs current, +28 lines, no other test change):
--- /home/hatch/workspace/commercial/mathnet/cycle24-work/v38-fix1-backup/test_prototype.py	2026-12-18 18:09:15.705737403 +0000
+++ /home/hatch/workspace/commercial/mathnet/model/test_prototype.py	2026-12-18 18:09:19.436378626 +0000
@@ -1817,6 +1817,34 @@
     if re.search(r"MN-(THM|PRF|FML|VRF|SRC|DEP|CON)-\d{6}", _ai_region):
         r18_ok = False
         r18_detail.append("an MN id appears in the Breakthroughs view")
+    # R18 leak guard (v38 Gemini blocking 1, 18 Dec 2026):
+    # internal staging/TODO instructions must never render in
+    # public Breakthroughs copy (AI-020 caveats leak class).
+    _LEAK = re.compile(
+        r"\b(TODO|FIXME|TBD|XXX)\b|must be expanded|"
+        r"at staging|before staging|staging note|"
+        r"placeholder|lorem ipsum", re.I)
+    def _strings(_v):
+        if isinstance(_v, str):
+            yield _v
+        elif isinstance(_v, dict):
+            for _x in _v.values():
+                yield from _strings(_x)
+        elif isinstance(_v, list):
+            for _x in _v:
+                yield from _strings(_x)
+    for _e in _ai_data:
+        for _txt in _strings(_e):
+            _lm = _LEAK.search(_txt)
+            if _lm:
+                r18_ok = False
+                r18_detail.append(
+                    f"{_e.get('id')}: internal leak "
+                    f"{_lm.group(0)!r} in public copy")
+    if _LEAK.search(_ai_region):
+        r18_ok = False
+        r18_detail.append("internal leak text rendered in "
+                          "Breakthroughs view")
     _ai_low = _ai_region.lower()
     for _bad in ("verified proof", "lean-verified", "mathnet-verified"):
         if _bad in _ai_low:

### 2. 65/65 sabotage reconciliation + verbatim stdout
RECONCILIATION: there was NO 65/65 sabotage run; "65/65" in the dispatch prompt was a count error. Actual sabotage: original staging 5/5 CAUGHT (R18 MN-THM, R35 http zenodo, stale count 14, invented Banzai number, NQE 8.7 injection) plus post-fix leak-guard sabotage re-run verbatim below (old AI-020 leak + 5 variants = 6/6):
guard regex extracted from model/test_prototype.py: True
CAUGHT old AI-020 leak: 'must be expanded'
CAUGHT variant TODO: 'TODO'
CAUGHT variant FIXME: 'FIXME'
CAUGHT variant placeholder: 'placeholder'
CAUGHT variant staging note: 'staging note'
CAUGHT variant lorem ipsum: 'Lorem ipsum'
current ai-breakthroughs.json (25 records): leaks=[]
RESULT: 6/6 leak sabotage CAUGHT; current data 0 leaks

### 3. Post-fix preflight on frozen identity — verbatim key stdout
Command: python3 run_all_checks.py --base-model model/mathnet-model-v1.json --base-anchor model/chain-anchor.json (model/anchor byte-unchanged since v37, hence base = current; anchor step reports model_changed=False). Launch loadavg 1.41 clean. Full log cycle24-work/v38-staging/preflight-postfix.log 335895B SHA-256 4cc2d3406ffc65f037f1ad19a3c90498bd5859f5f31c50a5d72d4f5a02ac4a32; key stdout verbatim:
LAUNCH-QUIET load1=1.41 cores=4
LOADSTAMP load1=1.41 cores=4 step=model suite (T1-T19)
MIDRUN-WATCHDOG step=model suite (T1-T19) maxload1=1.41 thresh=12 sustain=180s verdict=clean
[PASS] model suite (T1-T19)
LOADSTAMP load1=1.30 cores=4 step=pipeline unit suite
MIDRUN-WATCHDOG step=pipeline unit suite maxload1=1.30 thresh=12 sustain=180s verdict=clean
[PASS] pipeline unit suite
LOADSTAMP load1=1.20 cores=4 step=generated-HTML suite (R0-R35)
MIDRUN-WATCHDOG step=generated-HTML suite (R0-R35) maxload1=3.93 thresh=12 sustain=180s verdict=clean
PASS R18 AI/SI Breakthroughs guards (schema, two distinct sources, status enum, sourced numbers, Banzai bubbles verbatim, segregation, no proof language) — 25 breakthroughs, bubbles verbatim, sources linked
PASS R35 load-time execution guard (Cycle 24 Theme live-check fix) — page executes clean (0 pageerrors, every card/chip/link lands, filters+Ask+deep links ok); weight 2414549B of 2600000B budget (headroom 185451B); perf settle=569ms firstPaint=235ms tab=71ms detail=141ms frame=4.92ms
PASS R40 performance engine structure (Revamp U1) — islands inert + sections empty; total 2414549B <= 2,450,000B (Gemini GO v33 re-pin); critical-path 1828946B <= 2,150,000B (two methods agree); anchors resolve over DOM+islands; perf medians of 3 inside hard spec {'parseMs': 35, 'evalMs': 108, 'firstPaintMs': 195, 'settleMs': 562, 'tabSwitchMaxMs': 62, 'tabSwitchFirstChunkMs': 62, 'tabSwitchFullMountMs': 62, 'searchLatencyMs': 10, 'detailOpenMaxMs': 303, 'frameAvgMs': 4.283333333333333, 'loadMax1': 3.73}
PASS R51 v35 lossless string interning — table 749 strings, 2361 refs, saving 263845B vs uninterned PROOFS; expansion sentinel-free, counts unchanged
RESULT: ALL CHECKS PASS
[PASS] generated-HTML suite (R0-R35)
LOADSTAMP load1=2.10 cores=4 step=committed HTML freshness
MIDRUN-WATCHDOG step=committed HTML freshness maxload1=2.10 thresh=12 sustain=180s verdict=clean
RESULT: FRESH — generated-prototype-v38.html is byte-identical to a fresh rebuild and matches latest.json.
[PASS] committed HTML freshness
LOADSTAMP load1=2.10 cores=4 step=model query
MIDRUN-WATCHDOG step=model query maxload1=2.10 thresh=12 sustain=180s verdict=clean
[PASS] model query
LOADSTAMP load1=1.93 cores=4 step=chain verify-only
MIDRUN-WATCHDOG step=chain verify-only maxload1=1.93 thresh=12 sustain=180s verdict=clean
[PASS] chain verify-only
LOADSTAMP load1=1.93 cores=4 step=anchor history
MIDRUN-WATCHDOG step=anchor history maxload1=1.93 thresh=12 sustain=180s verdict=clean
RESULT: ANCHOR HISTORY OK — anchor pins the HEAD model, continuity holds, no count decreased
[PASS] anchor history
PRE-FLIGHT OK: all 7 checks passed.
Extra manifest SHAs: model/chain-anchor.json 914f4bfb35888b0d63e58298af748c4ce48b026a03dfd31ea19141ac82e97834; model/check_committed_html.py 347749cc51b5e213bfce9507efcea74320bce170541f9ac74371de235b73623b.
G11/G12/cleanroom/G21e: pre-push gates, not run — no push authorised yet; they run at push-manifest stage after Gemini clearance + Jake taps, as in v36/v37. Not claimed here.
--- END OF ADDENDUM ---

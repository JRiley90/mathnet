#!/usr/bin/env python3
"""Cycle 19 FINAL evidence pack builder (core + integration +
live-fix).

Slim pack convention: full files for new/heavily-rewritten work,
verbatim changed blocks + SHA pins for edited files, real
diff -u output for the integration edits (against the
pre-integration snapshots in cycle19-work/; the diffs now run
pre-integration -> live-fix final, with the live-fix hunks
detailed in §15), suite outputs verbatim fresh
(cycle19-work/pack-outputs-livefix/), break scripts in full,
tail '--- END OF PACK ---'.

Supersedes the final core+integration pack (Doc
16StpLhJoqyquVNf_BxUHkvKu-gM6fUKW3jA3wvoQYoA) and the core-only
pack (Doc 1SK93PNzHJ3cyZZXqspqTFsV27Y_a8WCOP7a4F1HlowY)."""
import difflib
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "cycle-19-evidence-pack.md"


def read(p):
    return (ROOT / p).read_text(encoding="utf-8")


def sha(p):
    return hashlib.sha256((ROOT / p).read_bytes()).hexdigest()


def block(text, start_marker, end_marker=None):
    i = text.index(start_marker)
    if end_marker:
        j = text.index(end_marker, i) + len(end_marker)
        return text[i:j]
    return text[i:]


def fence(lang, text):
    return f"```{lang}\n{text.rstrip()}\n```\n"


def udiff(old_p, new_p):
    old = read(old_p).splitlines(keepends=True)
    new = read(new_p).splitlines(keepends=True)
    return "".join(difflib.unified_diff(
        old, new, fromfile=old_p, tofile=new_p))


parts = []
w = parts.append

w("# MATHNET — Cycle 19 Evidence Pack (final, live-fix)\n")
w("**Date:** 6 Dec 2026. **Workstreams:** CORE (Wave 2 Batch 1 "
  "admissions, graph bug fixes, UX bundle, R13/R16 strengthening) "
  "+ INTEGRATION (repositioning, Research Lab, AI/SI "
  "Breakthroughs, Banzai avatar) + LIVE-FIX (the two defects "
  "found by the parent's live render inspection of v19 — "
  "desktop edge labels under node halos, mobile deep-link "
  "cards under the sticky header — plus Gemini's four small "
  "hardening items; log §14). **Result:** 13 theorems, v19 "
  "rebuilt on disk (448,522 bytes), PRE-FLIGHT OK 7/7, model "
  "FROZEN throughout the live-fix (chain 145). **Disk only** — "
  "no push/deploy by this pass; the parent re-inspects the "
  "render, then uploads/deploys per the loop. This pack "
  "replaces the final core+integration pack Doc "
  "(16StpLhJoqyquVNf_BxUHkvKu-gM6fUKW3jA3wvoQYoA).\n")

m = json.loads(read("model/mathnet-model-v1.json"))
run = json.loads(read("lean-test/runs/run-20261206T134208480376Z.json"))
w("## 0. Pins\n")
w(f"- Model: `model/mathnet-model-v1.json` SHA-256 `{sha('model/mathnet-model-v1.json')}` "
  f"(FROZEN in the integration pass — no regeneration)\n"
  f"- Chain: 145 entries, cumulative `7d0e180b30c7` (Cycle 18 base: 117, `0479abc468f0`)\n"
  f"- v19: `model/generated-prototype-v19.html` "
  f"{(ROOT / 'model/generated-prototype-v19.html').stat().st_size} bytes, "
  f"SHA-256 `{sha('model/generated-prototype-v19.html')}` "
  f"(v18, {(ROOT / 'model/generated-prototype-v18.html').stat().st_size} bytes, "
  f"SHA `{sha('model/generated-prototype-v18.html')}`, superseded on disk, never uploaded)\n"
  f"- Generator: `model/build_prototype.py` SHA-256 `{sha('model/build_prototype.py')}`; "
  f"tests: `model/test_prototype.py` SHA-256 `{sha('model/test_prototype.py')}`\n"
  f"- Lab data: `model/research-preprints.json` SHA-256 `{sha('model/research-preprints.json')}` (39 items)\n"
  f"- Breakthroughs data: `model/ai-breakthroughs.json` SHA-256 `{sha('model/ai-breakthroughs.json')}` (14 entries)\n"
  f"- Avatar: `model/assets/banzai-avatar.webp` SHA-256 `{sha('model/assets/banzai-avatar.webp')}` "
  f"(320x320, {(ROOT / 'model/assets/banzai-avatar.webp').stat().st_size} bytes; embedded once in v19 as a CSS data URI)\n"
  f"- VerifyClassics.lean SHA-256 `{sha('lean-test/leantest/Leantest/VerifyClassics.lean')}`\n"
  f"- Pipeline run: `lean-test/runs/run-20261206T134208480376Z.json` "
  f"SHA-256 `{sha('lean-test/runs/run-20261206T134208480376Z.json')}` — "
  f"{run['result']}, {len(run['checks'])} checks, "
  f"VerifyClassics exit {run['verifyclassics']['exit_code']} in "
  f"{run['verifyclassics']['duration_seconds']}s\n"
  f"- Counts: {len(m['theorems'])} theorems / {len(m['proofs'])} proofs / "
  f"{len(m['formal_proofs'])} formal / {len(m['verification_runs'])} runs / "
  f"{len(m['dependencies'])} deps / {len(m['sources'])} sources / "
  f"{len(m['contributors'])} contributors\n"
  f"- Status bar (derived, R12-asserted): 13 Established Proven Results · "
  f"0 Conjectures · 0 Open Problems · Average Evidence Depth: 4.1 of 5 "
  f"layers ((13+13+13+13+1)/13) · Last formal verification: 6 Dec 2026, "
  f"1:42pm UTC\n")

w("## 1. Cycle log (full — core §§1–12, integration §13, live-fix §14)\n")
w(fence("markdown", read("cycle-19-log.md")))

w("## 2. Core admissions — declarations, sources, records\n")
w("Declarations grepped at Mathlib rev fc4f59e (read-only):\n"
  "- `Fintype.exists_ne_map_eq_of_card_lt`, Mathlib/Data/Fintype/Pigeonhole.lean:47\n"
  "- `add_pow`, Mathlib/Data/Nat/Choose/Sum.lean:76\n"
  "- `Function.cantor_surjective`, Mathlib/Logic/Function/Basic.lean:374\n\n"
  "Sources live-fetched 6 Dec 2026 (quoted in cycle-19-log.md §3): "
  "Wikipedia Pigeonhole principle; Ilioaea §6.3; OpenStax College Algebra 2e §9.6; "
  "Wikipedia Binomial theorem; Wikipedia Cantor's theorem; Dorr NYU Lecture 3; "
  "Cantor 1891 Jahresbericht 1:75–78 (translation read in full).\n\n"
  "The staging script is the record-level evidence (every new record verbatim):\n")
w(fence("python", read("cycle19-work/stage_model.py")))

w("## 3. Lean — VerifyClassics additions + pipeline run\n")
vc = read("lean-test/leantest/Leantest/VerifyClassics.lean")
w("Imports + header (changed lines):\n")
w(fence("lean", "\n".join(l for l in vc.splitlines()
                          if l.startswith("import") or "thirteen" in l)))
for decl in ("Fintype.exists_ne_map_eq_of_card_lt", "add_pow",
             "Function.cantor_surjective"):
    i = vc.index(decl)
    seg = vc[vc.rindex("/--", 0, i):vc.index("\n", vc.index("#print axioms " + decl))]
    w(fence("lean", seg))
w("Pipeline run checks (verbatim from the run file):\n")
w(fence("text", "\n".join(f"  {'PASS' if c['ok'] else 'FAIL'} {c['name']}"
                          for c in run["checks"])))
w(f"Axioms per new declaration (from the run file): "
  f"Fintype.exists_ne_map_eq_of_card_lt={run['verifyclassics']['axioms']['Fintype.exists_ne_map_eq_of_card_lt']}, "
  f"add_pow={run['verifyclassics']['axioms']['add_pow']}, "
  f"Function.cantor_surjective={run['verifyclassics']['axioms']['Function.cantor_surjective']}.\n")
w("Mint script (mints MN-VRF-000013/14/15 from the run file):\n")
w(fence("python", read("cycle19-work/mint_vrf.py")))

w("## 4. Regeneration\n")
w("One regeneration from the Cycle 18 base "
  "(`cycle19-work/base-model-cycle18.json`), reason: \"Cycle 19: Wave 2 Batch 1 "
  "admissions (Pigeonhole Principle, Binomial Theorem, Cantor's Theorem) with "
  "Lean verification, plus pathway steps and the VerifyClassics pin update\". "
  "Output tail (verbatim):\n")
w(fence("text",
        "chain: 117 -> 145 entries; tip 5dda97330319 -> 5dda97330319; "
        "cumulative 0479abc468f0 -> 7d0e180b30c7\n"
        "anchor written: model_sha256=d2bb4695a5e3… chain_length=145\n"
        "chain verify after regeneration: OK — 145 entries verify"))
w("Anchor (`model/chain-anchor.json`, full):\n")
w(fence("json", read("model/chain-anchor.json")))
w("Staging correction (see log §8): a first regeneration attempt wrote "
  "positions into a spurious per-theorem field; the build's R13 caught it; "
  "the model was restored to the base, staging re-run deterministically, "
  "and regenerated once. The shipped chain is a single regeneration. "
  "The integration pass did not touch the model or the chain.\n")

bp = read("model/build_prototype.py")
w("## 5. Generator — core changes (`model/build_prototype.py`)\n")
w("Step 18 (dynamic options, detail chips/formal block, hash "
  "deep-linking, copy buttons), verbatim:\n")
w(fence("python", block(bp, "# ---- 18. Cycle 19:",
                        "# ---- 19. Cycle 19 integration:")))
w("Bug fixes + UX wiring (changed patch blocks, verbatim):\n")
for label, start, end in [
        ("zoomBy (Bug 1)", '"/* Cycle 19 (Bug 1 fix):', '"}\\n"'),
        ("zoom wiring", "# Zoom buttons: Cycle 19 Bug 1 fix",
         '"C19-ZOOM-OUT")'),
        ("pinch guard (Bug 2)", '"  function startPinch(e)',
         'drag=null; }",'),
        ("Bug 3 early return", '"    /* Cycle 19 (Bug 3 fix):',
         '"    if (view.k > defaultView().k + 0.01) e.preventDefault();\\n"'),
        ("panel reset + banner (interactivity JS)",
         "/* Cycle 19: clearing the highlight",
         "  selectProof(id);\n}"),
        ("wheel zoom + Escape", "/* Cycle 19: cursor-centred wheel zoom.",
         "});\n'''"),
        ("keyboard nav (node listeners)",
         "           # Cycle 19 (MN-BL-08): keyboard navigation",
         '\'      grp.addEventListener(\\"blur\\"'),
        ("C18B-CSS (max-height drop + narrow halo)",
         '           "  @media (max-width:860px){\\n"\n'
         '           # Cycle 19: the narrow node-text halo',
         '"C18B-CSS")'),
        ("proof_js Cycle 19 additions",
         "    # Cycle 19 (UX bundle): Builds-on / Used-by chips",
         '    formal = None'),
]:
    try:
        w(f"**{label}:**\n")
        w(fence("python", block(bp, start, end)))
    except ValueError:
        w(f"**{label}:** (block markers not found — see full file SHA in §0)\n")
w("EDGE_POS + NARROW_EDGE_POS (final, verbatim):\n")
w(fence("python", block(bp, "EDGE_POS = {", "}\n# Cycle 19 retune")))
w(fence("python", block(bp, "NARROW_EDGE_POS = {", "\n}\n")))

w("## 6. Generator — integration + live-fix diff (pre-integration → live-fix final)\n")
w("Real `diff -u` of `model/build_prototype.py` against the "
  "pre-integration snapshot (`cycle19-work/build_prototype."
  "pre-integration.py`, SHA-256 "
  f"`{sha('cycle19-work/build_prototype.pre-integration.py')}`) — "
  "the OUT v19 rename, the docstring bullet, step 19 in full, "
  "the regex-based build prints, and the live-fix hunks "
  "(EDGE_POS nudges, ≤640px CSS, step 20 C19LF patches, the "
  "two added `_banned` print patterns; detailed in §15):\n")
w(fence("diff", udiff("cycle19-work/build_prototype.pre-integration.py",
                      "model/build_prototype.py")))

tp = read("model/test_prototype.py")
w("## 7. Tests — core changes (`model/test_prototype.py`)\n")
w("R13 strengthening (glyph boxes, margin, halo assertion):\n")
w(fence("python", block(tp, "        # Cycle 19: glyph-extent boxes",
                        '        _boxes = []  # (kind, id, x0, y0, x1, y1, text)')))
w("R13 new non-incident line-vs-node-label check:\n")
w(fence("python", block(tp, "        # Cycle 19 (iii): no NON-INCIDENT",
                        '                        f"{_b[1]} {_b[6]!r}")')))
w("R15 set-equality tightening:\n")
w(fence("python", block(tp, "    # Cycle 19: set equality",
                        '          f"{len(proofs)} fields, options == model fields {_opts}")')))
w("R16 strengthening (margin helpers, max-height/halo assertions, "
  "crossings bound):\n")
w(fence("python", block(tp, "        # Cycle 19: glyph-extent boxes (baselines:",
                        "        _nboxes = []  # (kind, id, x0, y0, x1, y1, text)")))
w(fence("python", block(tp, "        # Cycle 19: non-incident line-vs-node-label crossings,",
                        '                               f"{_N_CROSSING_BOUND}")')))
w("R14 Cycle 19 fragments + derived buildsOn/usedBy/formal checks: "
  "see the R14 block in the file (fragments list + the derived-check "
  "loop after the edges loop); break-proven in §11.\n")
w("Pipeline unit-test fixture addition "
  "(`lean-test/test_verify_pipeline.py`): the three Wave 2 "
  "declaration lines added to `test_wrapped_output` (incl. the "
  "zero-axiom form for Function.cantor_surjective).\n")

w("## 8. Tests — integration + live-fix diff (pre-integration → live-fix final)\n")
w("Real `diff -u` of `model/test_prototype.py` against the "
  "pre-integration snapshot (SHA-256 "
  f"`{sha('cycle19-work/test_prototype.pre-integration.py')}`) — "
  "R2 regex rescope, R12 status-bar/manifesto/avatar "
  "assertions, R14 integration fragments, R17 + R18 in full, "
  "and the live-fix hunks (raw docstring, R2's two added "
  "patterns, R13 paint-order + incident-core assertions, R14 "
  "mobile CSS assertions, R17 region segregation, R18 "
  "token-set digit check; detailed in §15):\n")
w(fence("diff", udiff("cycle19-work/test_prototype.pre-integration.py",
                      "model/test_prototype.py")))
w("`model/check_committed_html.py` default moved v18 → v19 "
  "(one line); `run_all_checks.py` suite label updated to "
  "R0-R18 (one line).\n")

nl = read("model/narrow_layout.py")
w("## 9. Narrow layout changes (`model/narrow_layout.py`, "
  f"SHA-256 `{sha('model/narrow_layout.py')}`)\n")
w(fence("python", block(nl, 'FIELD_COLUMN = {', '"Set theory & logic": 0}')))
w(fence("python", block(nl, "# Label box extents relative to the node centre",
                        "EDGE_BOX = (-13, 5)")))
w(fence("python", block(nl, "    # --- concepts: first-fit band rows",
                        "    rows = []  # list of concept lists")))

w("## 10. Layout searches\n")
w("Metric source (`cycle19-work/geometry.py`, full):\n")
w(fence("python", read("cycle19-work/geometry.py")))
w("Narrow search that reached hard=0 (`cycle19-work/search_narrow5.py`, full):\n")
w(fence("python", read("cycle19-work/search_narrow5.py")))
w("Desktop search that reached hard=0 (`cycle19-work/search_desktop13.py`, full):\n")
w(fence("python", read("cycle19-work/search_desktop13.py")))
w("Search outcomes (all under the strengthened metric): desktop "
  "v1 descent stalled hard=18; v2 annealing hard=0 (poor quality); "
  "v3 anneal hard=3; v5 descent hard=1; v6 hard=2; v8 anneal "
  "hard=1 (rounding → 4); v9 descent hard=3; v11 anneal hard=3; "
  "v13 quality anneal from v2 + polish **hard=0, line-circle=0** "
  "(shipped). Narrow: v1 hard=2; v2 hard=3; v3 hard=2; v5 grid "
  "descent **hard=0** (shipped). Final layouts:\n")
w(fence("json", read("cycle19-work/desktop_layout.json")))
w(fence("json", read("cycle19-work/narrow_layout.json")))

w("## 11. Integration data files (full)\n")
w("Research Lab spec (`research-lab-spec.md`):\n")
w(fence("markdown", read("research-lab-spec.md")))
w("Lab data (`model/research-preprints.json`, 39 items):\n")
w(fence("json", read("model/research-preprints.json")))
for fn in ("grokking_geometry_proofs.lean",
           "grokking_geometry_proofs.REPAIRED.lean",
           "theorem331_proofs.lean", "mathlib_suite_329_330.lean"):
    w(f"Lab Lean bundle (`model/research-lab-lean/{fn}`, "
      f"SHA-256 `{sha('model/research-lab-lean/' + fn)}`):\n")
    w(fence("lean", read("model/research-lab-lean/" + fn)))
w("AI/SI Breakthroughs spec (`ai-breakthroughs-spec.md`):\n")
w(fence("markdown", read("ai-breakthroughs-spec.md")))
w("Breakthroughs data (`model/ai-breakthroughs.json`, 14 entries):\n")
w(fence("json", read("model/ai-breakthroughs.json")))
w("Avatar: `model/assets/banzai-avatar.webp` (binary; SHA-256 "
  f"`{sha('model/assets/banzai-avatar.webp')}`, "
  f"{(ROOT / 'model/assets/banzai-avatar.webp').stat().st_size} "
  "bytes, 320x320, resized from the active avatar file and "
  "visually verified by the parent; embedded once in v19 as a "
  "CSS data URI — R12 asserts the single embedding).\n")

w("## 12. Suite outputs (verbatim, fresh after the live-fix) + break-proofs\n")
for name, p in [("test_model.py", "cycle19-work/pack-outputs-livefix/test_model.txt"),
                ("test_prototype.py (v19)", "cycle19-work/pack-outputs-livefix/test_prototype.txt"),
                ("Node JS tests (core)", "cycle19-work/pack-outputs-livefix/js_tests_core.txt"),
                ("Node JS tests (integration)", "cycle19-work/pack-outputs-livefix/js_tests_integration.txt"),
                ("Break-proofs (core, vs v19)", "cycle19-work/pack-outputs-livefix/break_tests_core.txt"),
                ("Break-proofs (integration)", "cycle19-work/pack-outputs-livefix/break_tests_integration.txt"),
                ("Break-proofs (live-fix: paint order)", "cycle19-work/pack-outputs-livefix/break_livefix_paintorder.txt"),
                ("Break-proofs (live-fix: mobile)", "cycle19-work/pack-outputs-livefix/break_livefix_mobile.txt"),
                ("Break-proofs (live-fix: R17/R2)", "cycle19-work/pack-outputs-livefix/break_livefix_r17_r2.txt"),
                ("Break-proofs (live-fix: R18)", "cycle19-work/pack-outputs-livefix/break_livefix_r18.txt"),
                ("Geometry verification (live-fix)", "cycle19-work/pack-outputs-livefix/geometry_check.txt"),
                ("Pre-flight (run_all_checks.py)", "cycle19-work/pack-outputs-livefix/preflight.txt")]:
    w(f"**{name}:**\n")
    w(fence("text", read(p)))
w("Break scripts (full):\n")
w(fence("python", read("cycle19-work/break_tests.py")))
w(fence("javascript", read("cycle19-work/test_cycle19_js.js")))
w(fence("python", read("cycle19-work/break_integration.py")))
w(fence("javascript", read("cycle19-work/test_integration_js.js")))
w("Live-fix break scripts (full; outputs above):\n")
for _s in ("break_livefix_paintorder.py", "break_livefix_mobile.py",
           "break_livefix_r17_r2.py", "break_livefix_r18.py"):
    w(fence("python", read("cycle19-work/" + _s)))

w("## 13. Backlog changes\n")
bl = read("backlog.md")
w(fence("markdown", block(bl, "## MN-BL-08", "- **Problem:** No accessibility check")))
w(fence("markdown", block(bl, "- **Cycle 19 update (6 Dec 2026):** Wave 2 Batch 1",
                          "  **13 theorems.**")))
w(fence("markdown", block(bl, "## MN-BL-18")))

w("## 14. Deviations + honest limits\n")
w("Core: see cycle-19-log.md §9 + §12. Integration: §13.6 — "
  "subtitle \"human checked\" held back (not yet true of "
  "MATHNET's curation; human_review_status unreviewed, "
  "MN-BL-11 blocked); Evidence Depth L5 mapped to "
  "peer-reviewed publication (no computational-instances "
  "dimension exists yet; the 6-layer model is Cycle 20); R2 "
  "rescoped to regexes (lawful Jensen content in the Lab); "
  "no DOM/render test on this VM (live 390px/touch/visual "
  "check is the parent's post-upload step); Lab empirical "
  "checks transcribed, not re-run; Lab statements quote the "
  "paper's own PROVED part labels inside the standing "
  "unrefereed qualifier. Live-fix: see log §14.4 — paint-order "
  "verified structurally (emitted-code order + geometry "
  "metrics), sticky height CSS-computed (~168px < 180px "
  "margin), labels over halo rings retained by design with "
  "title/sub + core contact forbidden by R13; the parent's "
  "live re-inspection closes both defects. Nothing "
  "pushed/deployed by this pass.\n")

w("## 15. Live-fix pass — changed blocks (verbatim)\n")
w("Defects, fixes, guards and break-proof results are in log "
  "§14. The changed code, verbatim from the shipped files:\n")
w("**Step 20 paint-order patches (`model/build_prototype.py`):**\n")
w(fence("python", block(bp, "# ---- 20. Cycle 19 live-fix",
                        '"C19LF-LABEL-PE")')))
w("**Mobile CSS (≤640px block, `model/build_prototype.py` "
  "`_css`):**\n")
w(fence("css", block(bp, "    .tabs-inner{flex-wrap:nowrap",
                     ".lab-card,.ai-card{scroll-margin-top:180px}")))
w("**EDGE_POS nudges (before → after):** "
  "`c-contra->cantor` (0.96,0,0) → (0.78,34,-18); "
  "`c-induct->binomial` (0.02,-60,52) → (0.0,-62,88); "
  "`c-induct->sum` (0.96,0,-1) → (1.0,0,-25); "
  "`c-prime->fermat` (0.02,-8,-12) → (0.14,-28,-46); "
  "`c-right->angle-sum` (0.76,-1,1) → (0.76,-27,-2). "
  "Final EDGE_POS verbatim in §5.\n")
w("**R13 paint-order structural assertions "
  "(`model/test_prototype.py`):**\n")
w(fence("python", block(tp, "        # Cycle 19 live-fix: paint order",
                        '"edge clicks)")')))
w("**R13 incident-core clearance:**\n")
w(fence("python", block(tp, "            # Cycle 19 live-fix: an edge label",
                        'f"on incident node core {_c[0]} r={_core_r}")')))
w("**R14 mobile sticky-header assertions:**\n")
w(fence("python", block(tp, "    # Cycle 19 live-fix (Defect 2)",
                        '                          "desktop behaviour)")')))
w("**R17 HTML-region segregation:**\n")
w(fence("python", block(tp, "    # Cycle 19 live-fix (Gemini hardening): HTML-region",
                        '                          "Lab view")')))
w("**R18 exact-token digit check:**\n")
w(fence("python", block(tp, "        # Cycle 19 live-fix (Gemini hardening): exact-token",
                        '                                  "not in key_numbers")')))
w("**R2 added patterns:** `Nonlinear\\s+Quantum\\s+Extensions` "
  "and `\\bThm\\.?\\s*8\\.7\\b` join the `_banned` tuple (suite + "
  "generator print + R17 quarantine tuple); the module "
  "docstring is a raw string. See the §8 diff.\n")
w("**Emitted paint order (from the shipped v19, verbatim):**\n")
_v19 = read("model/generated-prototype-v19.html")
w(fence("javascript", block(_v19, "  var gEdges = document.createElementNS",
                            "g.appendChild(gLabels);")))
w("**Geometry verification:** desktop hard violations 0, "
  "soft line-circle crossings 0, label-vs-title/sub "
  "intersections 0, incident-core inflated hits 0 (22 edge "
  "labels × 36 title boxes) — output in §12. Analysis "
  "scripts: `cycle19-work/livefix_analyze.py`, "
  "`livefix_search.py`, `livefix_search2.py`.\n")

w("--- END OF PACK ---\n")
OUT.write_text("\n".join(parts), encoding="utf-8")
print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")

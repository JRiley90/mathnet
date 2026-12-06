#!/usr/bin/env python3
"""MATHNET Step 1 — build_prototype.py.

Generates the prototype HTML from the relational model
(mathnet-model-v1.json) using the on-disk export
(workspace/your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html)
as the template.

  python3 build_prototype.py

Writes: generated-prototype-v17.html (next to this file)
Rules:
  * The model is the source of truth for PROOFS / CONCEPTS / EDGES / POS /
    SHORT_LABEL / LEVELS. The template HTML is never hand-edited.
  * Re-applies the §19.1 (build v4) back-nav fix, which lives in the
    artifact only — the v3 export does NOT contain it.
  * Every patch must match exactly once, or the build FAILS.
  * Cycle 4: the footer surfaces the latest Lean verification re-run
    from lean-test/runs/latest.json (spec §4.5), and step 13 writes
    to a temp file first — a failed suite never leaves a broken
    output on disk as if shipped.
  * Cycle 6: the latest-run line is load-bearing (spec §3.6/§4.5,
    error-state policy). If latest.json is missing, malformed or
    SHA-mismatched the build FAILS LOUDLY and ships nothing. If the
    latest run is ERROR/FAIL the page renders a prominent top-of-page
    banner and qualifies the footer verification-runs count, so no
    per-proof "Formal Lean verification: present" row stands
    unqualified beside a non-PASS latest run.
  * Cycle 8: ERROR and FAIL are different policies (spec §3.6/§4.5).
    ERROR keeps the banner + qualified footer. FAIL REFUSES the build
    (exit 1, ships nothing) while any formal proof still claims
    verification_status == "verified" in the model — a FAIL build is
    only possible once every affected proof has already been flipped
    to failed, so a refuted proof can never be shipped beside a
    "verified" label. The FAIL banner (reachable only in that
    already-flipped state) reads "verification FAILED", not
    "verification status unconfirmed".
  * Cycle 10: the FAIL refusal (step 12b) also fires when any
    proof with a formalisation still shows dimension 3
    ("Formal Lean verification") as "present" — flipping the
    formal proof's status alone is not enough; the dimension the
    page actually displays must be flipped to "absent" with it.
    And proof_js() derives "checkTag" from dimension 3 ("lean"
    iff present, else "none") instead of hardcoding "lean", so a
    flipped proof no longer appears under the page's Lean filter
    or with a Lean badge.
  * Cycle 12: all data paths resolve from this file's own location
    (CWD-independent — CI runs the generator from the repo root,
    and the bare relative paths used to die there); the footer
    model counts are derived from the model, never hardcoded, so
    admitting theorem #5 does not break the build; and the FAIL
    banner / footer note no longer claim "Formal Lean
    verification: present" rows exist — in the FAIL state there
    are none (step 12b refuses to build until every formalised
    proof's dimension 3 reads "absent"), so the wording now says
    the rows read "absent".
  * Cycle 13: the LEVELS visit arrays are derived from the model's
    pathways (no more hand-edited template for a new theorem), new
    dependency edges fall back to a centred label position, and the
    output is v14 (Euclid's lemma admitted — six theorems).
  * Cycle 15: POS keys are emitted with json.dumps (quoted strings) —
    the old unquoted emission shipped `euclid-lemma:{...}`, invalid
    JavaScript that broke the whole app UI in a browser; and the
    output is v16 (Fermat's Little Theorem admitted — eight theorems).
  * Cycle 17: touch node drag (touchstart/touchmove/touchend drive the
    same drag as the mouse path); R12 accepts the zero-axiom phrasing;
    R14 proofCount is derived from the model; new EDGE_POS entries for
    the two Wave 1 completion edges; output is v17 (code + test work
    for Wave 1 completion — the two theorem admissions land once the
    Lean pipeline re-runs).
  * Cycle 18: the geometric-series field value is corrected in the
    MODEL ("Algebra" -> "Algebra & series", Gemini Cycle 18 verdict)
    and R15 asserts field/filter-option parity so it cannot recur;
    the hover preview card is clamped inside the graph stage (the
    v16 live check found it clipped at the left edge); EDGE_POS is
    retuned so edge labels neither overlap each other nor are
    crossed by other lines, and node labels gain a paint-order halo
    so lines no longer strike through them; mobile graph usability
    (MN-BL-17, all scoped under the 860px breakpoint): larger label
    fonts + a centred initial zoom (titles >=11px at 390px), pinch
    zoom, invisible node tap targets, 1:1 pan tracking, page-scroll
    pass-through at default zoom, and the detail panel scrolls into
    view on node tap. Output stays v17 (rebuilt, new SHA).
  * Cycle 18b: the Cycle 18 centred initial zoom made narrow labels
    readable but silently cropped the graph (11 of 15 nodes
    off-screen at 390px) and letterboxed inside the 520px stage.
    Step 17 replaces it with a portrait re-layout under the 860px
    breakpoint: a narrow viewBox + rule-derived node positions
    (model/narrow_layout.py — columns by field, rows by level,
    concepts packed into a top band), tuned narrow edge-label
    positions, and a stage aspect-ratio matching the narrow
    viewBox, so at 390px every node is visible at load with
    titles >=11px and no letterbox. Desktop layout, positions and
    label sizes are unchanged. R16 verifies the narrow geometry
    the way R13 verifies desktop. Output stays v17 (rebuilt).
"""
import datetime
import hashlib
import json
import os
import re
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
# Cycle 12 (CI observation, runs #1–#4): MODEL / TEMPLATE / OUT used
# to be bare relative paths, so the generator only worked when run
# from model/. They are now resolved from this file's own location,
# so the generator works from ANY working directory.
MODEL = str(_HERE / "mathnet-model-v1.json")
TEMPLATE = str((_HERE / "../../../your_files/mathnet-mathematical-intelligence-network/mathnet-mathematical-intelligence-network.html").resolve())
OUT = "generated-prototype-v17.html"

m = json.load(open(MODEL))
html = open(TEMPLATE).read()

LEGACY = {}  # MN id -> legacy id (prototype keys)
for t in m["theorems"]:
    LEGACY[t["id"]] = t["legacy_id"]

DIM_LABELS = {
    "established_proof_in_literature": "Established literature proof",
    "peer_reviewed_publication": "Peer-reviewed publication",
    "formal_lean_verification": "Formal Lean verification",
    "independent_reproduction": "Independent reproduction",
    "ai_contribution": "AI contribution",
}


def proof_js(t):
    """One prototype PROOFS entry, from the main proof record."""
    main = next(p for p in m["proofs"] if p["theorem_id"] == t["id"] and p["route_class"] == "main")
    alts = [p for p in m["proofs"] if p["theorem_id"] == t["id"] and p["route_class"] != "main"]
    ev = main["evidence"]
    evidence = [[DIM_LABELS[k], v["value"], v["note"]] for k, v in ev.items()]
    logical = [[a["title"], a["kind"], a["desc"]] for a in main["ancestry_logical"]]
    historical = [[a["when"], a["title"], a["desc"]] for a in main["ancestry_historical"]]
    alternatives = []
    for a in alts:
        anc = " → ".join(x["title"] for x in a["ancestry_logical"])
        dims = "; ".join(f"{DIM_LABELS[k]}: {v['value']}" for k, v in a["evidence"].items())
        alternatives.append({
            "name": a["title"],
            "desc": a["proof"][0] if a["proof"] else "",
            "ancestry": anc,
            "evidenceNote": dims,
        })
    ai = main["ai_contribution"]
    ai_detail = {
        "discovery": ai["ai_discovery"]["note"],
        "formalisation": ai["ai_formalisation"]["note"],
        "verification": ai["ai_verification"]["note"],
    }
    contrib = {c["id"]: c["name"] for c in m["contributors"]}
    src_titles = {s["id"]: s["title"] for s in m["sources"]}
    # Cycle 10, Gemini Cycle 9 (c) Gap 2: checkTag is derived from
    # the main proof's dimension 3 ("Formal Lean verification"),
    # never hardcoded. A proof whose formal verification was
    # flipped to "absent" (genuine FAIL lifecycle) gets "none", so
    # it no longer appears under the page's "Has a Lean
    # formalisation" filter. "ai" is a template value for
    # AI-verified-only proofs; no model record carries it today.
    _dim3 = main["evidence"]["formal_lean_verification"]["value"]
    _check_tag = "lean" if _dim3 == "present" else "none"
    if isinstance(t["author"], list):
        author = ", ".join(contrib.get(a, a) for a in t["author"])
    else:
        author = "Unknown" if t["author"] == "unknown" else str(t["author"])
    source = src_titles.get(t["publication_reference"][0], "") if t.get("publication_reference") else ""
    # Cycle 16 (interactivity): how many proof records this theorem
    # has — the hover preview shows it. Data-driven from the model:
    # 1 (the main proof) + every alternative proof record.
    _proof_count = 1 + len(alts)
    obj = {
        "id": t["legacy_id"],
        "mnId": t["id"],
        "title": t["title"],
        "proofCount": _proof_count,
        "field": t["field"],  # display field — must match the filter <option> values exactly ("Number theory", "Geometry", "Algebra & series"); t["discipline"] is the lowercase taxonomy value and would break filtering
        "level": t["level"],
        "statement": t["informal_statement"],
        "plain": t["plain"],
        "technique": main["technique"],
        "source": source,
        "author": author,
        "when": t["date"],
        "badges": t["badges"],
        "badgeLabels": t["badgeLabels"],
        "checkTag": _check_tag,
        "evidence": evidence,
        "logical": logical,
        "historical": historical,
        "alternatives": alternatives,
        "proofSteps": main["proof"],
        "mistakes": main["mistakes"],
        "aiDetail": ai_detail,
    }
    return "  " + json.dumps(obj, ensure_ascii=False) + ","


def _counts_paragraph():
    """The footer Data model paragraph, with counts derived from the
    model — never hardcoded (Cycle 12, Gemini Cycle 11 (e)2). The
    old text said "4 theorems, 12 proof records, 8 dependency edges
    (1 theorem→theorem), 5 formal proofs, 6 verification runs" in
    three places; admitting theorem #5 would have broken the build
    (step 12b asserts the paragraph is present) and the suite (R7
    already derives its expected counts from the model)."""
    _tt = len([d for d in m["dependencies"]
               if d["from_kind"] == "theorem" and d["to_kind"] == "theorem"])
    return (f"<p>Data model: <strong>mathnet-model-v1.json</strong> — "
            f"{len(m['theorems'])} theorems, {len(m['proofs'])} proof records, "
            f"{len(m['dependencies'])} dependency edges ({_tt} theorem→theorem), "
            f"{len(m['formal_proofs'])} formal proofs, "
            f"{len(m['verification_runs'])} verification runs. The model is the source "
            f"of truth; this page is generated from it.</p>")


def patch_once(old, new, label):
    global html
    n = html.count(old)
    assert n == 1, f"PATCH FAIL [{label}]: expected exactly 1 match, found {n} for: {old[:80]!r}"
    html = html.replace(old, new)


def patch_once_idempotent(old, new, label):
    """Apply patch_once, but skip cleanly if the new text is already present
    (re-running the generator against its own earlier output, e.g. the v5
    export as template — steps 5/8/9 were already applied there)."""
    global html
    if new in html:
        assert html.count(new) == 1, f"PATCH CHECK [{label}]: new text present {html.count(new)} times, expected 1"
        print(f"  [skip {label}: already applied]")
        return
    patch_once(old, new, label)


def patch_block(start_re, end_marker, new_text, label):
    """Replace from the regex match of start_re up to (not incl.) end_marker."""
    global html
    mo = re.search(start_re, html)
    assert mo, f"PATCH FAIL [{label}]: start pattern not found: {start_re}"
    end = html.index(end_marker, mo.start())
    html = html[:mo.start()] + new_text + html[end:]


# ---- 1. PROOFS (from the model, main proof + alternatives as records) ----
proofs_js = "var PROOFS = [\n" + "\n".join(proof_js(t) for t in m["theorems"])[:-1] + "\n];"
patch_block(r"var PROOFS = \[", "/* ================= GRAPH ================= */", proofs_js + "\n\n", "PROOFS")

# ---- 2. CONCEPTS ----
concepts_js = "var CONCEPTS = [\n" + ",\n".join(
    "  " + json.dumps({"id": c["id"], "label": c["label"], "sub": c["sub"], "x": c["x"], "y": c["y"]}, ensure_ascii=False)
    for c in m["concepts"]) + "\n];"
patch_block(r"var CONCEPTS = \[", "var EDGES =", concepts_js + "\n", "CONCEPTS")

# ---- 3. EDGES ----
# The model stores dependencies theorem→concept (the theorem depends on the
# concept). The graph renderer needs edges concept→theorem: concept visibility
# is computed as EDGES.some(e => e[0]===concept && visible[e[1]]), so a
# theorem→concept edge would hide the concept node. Flip them on emission.
# The theorem→theorem edge keeps its direction (sqrt2 depends on pythagoras).
EDGE_LABEL = {"depends_on": "depends on", "uses_definition": "uses", "proves_using": "proved by"}
# Label positions carried over from the v3 export (tuned by hand there);
# keyed by (from, to) in emitted direction.
EDGE_POS = {
    ("c-prime", "primes"): (0.55, 0, -10),
    ("c-div", "primes"): (0.45, -30, 0),
    ("c-div", "sqrt2"): (0.6, 15, -10),
    ("c-contra", "sqrt2"): (0.7, 25, -5),
    ("c-contra", "primes"): (0.3, 5, -20),
    ("c-induct", "sum"): (0.6, 20, 0),
    ("c-right", "pythagoras"): (0.55, 20, -10),
    ("sqrt2", "pythagoras"): (0.5, 0, -12),
    ("c-prime", "fta"): (0.55, 10, -10),
    ("c-div", "fta"): (0.4, -5, -10),
    ("sqrt2", "fta"): (0.15, 15, -5),
    ("fta", "euclid-lemma"): (0.5, 0, -10),
    ("euclid-lemma", "bezout"): (0.3, 0, -10),
    ("c-div", "bezout"): (0.5, 0, -10),
    ("fermat", "euclid-lemma"): (0.7, 0, -10),
    ("c-prime", "fermat"): (0.5, -15, -5),
    ("c-div", "fermat"): (0.5, 0, -10),
    ("c-right", "angle-sum"): (0.5, 0, 25),
    ("c-induct", "geom-sum"): (0.5, -25, 15),
}
# Cycle 18 retune (v16 live check: edge labels overlapped each other
# and were crossed by other lines in the crowded centre — the
# "uses/uses" stack at c-div->fta / c-div->bezout, "modern telling
# uses" crossed by four c-div fan lines, the sqrt2->fta label
# crossed by two lines). Positions found by coordinate descent
# (cycle18-work/search_edge_pos.py) minimising hard violations to
# zero under BOTH metric sets — desktop R13 char widths and mobile
# PIL DejaVu sizes rounded up from the Cycle 18 CSS (15/12/13px):
# no edge-label overlaps, no edge-label crossed by another line, no
# edge label on a node box/circle, all inside the viewBox (desktop).
# Verified independently by cycle18-work/analyze_labels.py (0/0
# under PIL and R13 metrics) and asserted by R13 (Cycle 18 (i)/(ii)).
# Notable moves: "modern telling uses" frac 0.65 -> 0.3 (up toward
# c-contra, out of the c-div fan); sqrt2->fta frac 0.85 -> 0.15
# (label near the sqrt2 end, clear of the fermat->euclid-lemma
# line); the two c-div "uses" labels separated along their lines.
# The sqrt2->fta LINE still passes through the bezout circle (the
# Cycle 16 accepted residual — drawn before the nodes, covered by
# the circle); its label now sits clear at the sqrt2 end.
# Cycle 16 (interactivity): each emitted edge also carries its source
# title (element 6) and its spec §3.2.6 relationship value (element 7),
# so an edge click can show what the link is and where it comes from.
# The renderer only indexes e[0..5]; the extra elements are pure
# additions and change no existing behaviour.
_src_titles = {s["id"]: s["title"] for s in m["sources"]}
edge_lines = []
for d in m["dependencies"]:
    frm = LEGACY.get(d["from_id"], d["from_id"])
    to = LEGACY.get(d["to_id"], d["to_id"])
    if d["from_kind"] == "theorem" and d["to_kind"] == "concept":
        frm, to = to, frm  # flip so the concept is the edge source
    # Cycle 15 (own finding, same class as Cycle 13 EDGE_POS): a
    # future edge with a valid spec §3.2.6 relationship outside this
    # map (generalises / specialises / enables) would raise KeyError
    # and break the build on admission. Fall back to the relationship
    # name itself, which is a readable label.
    label = EDGE_LABEL.get(d["relationship"], d["relationship"])
    if d["id"] == "MN-DEP-000005":
        label = "modern telling uses"  # modern re-dressing, not Euclid's wording
    # Cycle 13, Gemini Cycle 13 (d)2: a new dependency edge has no
    # tuned position — .get() falls back to the centred default
    # (0.5, 0, -10) instead of raising KeyError, so admitting a
    # theorem can never break the build here.
    frac, ox, oy = EDGE_POS.get((frm, to), (0.5, 0, -10))
    _src = _src_titles.get(d.get("source", ""), "unknown")
    edge_lines.append(f'  ["{frm}","{to}","{label}",{frac},{ox},{oy},'
                      f'{json.dumps(_src, ensure_ascii=False)},'
                      f'{json.dumps(d.get("relationship", ""), ensure_ascii=False)}],')
edges_js = "var EDGES = [\n" + "\n".join(edge_lines)[:-1] + "\n];"
patch_block(r"var EDGES = \[", "var POS =", edges_js + "\n", "EDGES")

# ---- 4. POS (object form {x,y} — the renderer reads POS[id].x / .y) ----
# Cycle 15, Gemini Cycle 15 (c) — CRITICAL FIX: the old code emitted
# unquoted JS object keys (f'{LEGACY[t["id"]]}:{{x:...,y:...}}'), so
# "euclid-lemma" shipped as euclid-lemma:{x:775,y:430} — invalid
# JavaScript (a hyphen is subtraction in an unquoted key) and the
# whole <script> block failed to parse in a browser, breaking the
# entire app UI. Keys are now emitted with json.dumps, i.e. quoted
# strings, valid JSON/JS for ANY identifier shape (hyphens included).
# test_prototype.py R8 now parses POS with extract_js_array (real
# json.loads) and R11 runs a real JS syntax check, so an unparseable
# emission can never ship again.
pos_obj = {LEGACY[t["id"]]: {"x": m["graph_positions"][t["id"]]["x"],
                             "y": m["graph_positions"][t["id"]]["y"]}
           for t in m["theorems"]}
pos_js = "var POS = " + json.dumps(pos_obj, ensure_ascii=False) + ";"
patch_block(r"var POS = \{", "var SHORT_LABEL", pos_js + "\n", "POS")

# ---- 5. SHORT_LABEL ----
# The v3 prototype only overrides one graph label (the sum theorem's title is
# long); the rest fall back to the title. Derive it from the model title.
short = {}
for t in m["theorems"]:
    if ", by " in t["title"]:
        short[t["legacy_id"]] = t["title"].split(", by ")[0]
short_js = "var SHORT_LABEL = " + json.dumps(short, ensure_ascii=False) + ";"
# SHORT_LABEL is a single line — replace that line only (a block patch to the
# next section header would delete the whole graph-logic section).
# Idempotent: the v5 export already carries the model-generated form.
patch_once_idempotent('var SHORT_LABEL = { sum:"Sum of the First n Numbers" };', short_js, "SHORT_LABEL")

# ---- 6. LEVELS visit lists: derived from model["pathways"] ----
# The template's LEVELS entries carry pedagogical copy (name/lede/
# skills/scaffold) that is NOT in the model — only the visit arrays
# are derived: pathway.steps (MN-THM ids, in order) -> legacy ids,
# matched to the LEVELS entry with the same n. Admitting a theorem
# into a pathway updates the page with no template edit.
# Cycle 13, Gemini Cycle 13 (d)3: the old step only asserted the
# legacy ids were present, so a new theorem needed a hand-edited
# template (the Cycle 12 dummy-5th-theorem break test had to patch
# the scratch template's visit array by hand). A pathway level with
# no LEVELS entry in the template fails loudly here — a genuinely
# new level needs template copy (name/lede/skills/scaffold), which
# is a template concern, not a silent omission.
for _pth in sorted(m["pathways"], key=lambda p: p["level"]):
    _visit = [LEGACY[s] for s in _pth["steps"]]
    _pat = re.compile(r"(\{ n:%d,.*?visit:)\[[^\]]*\]"
                       % _pth["level"], re.S)
    html, _n = _pat.subn(
        lambda _mo: _mo.group(1) + json.dumps(_visit, ensure_ascii=False,
                                              separators=(",", ":")),
        html, count=1)
    assert _n == 1, (f"LEVELS entry n={_pth['level']} not found exactly "
                     f"once in the template")
# Cross-check: every theorem legacy id now appears in some visit array
# (the R8 suite check asserts the same from the built page).
for legacy in LEGACY.values():
    assert f'"{legacy}"' in html, f"LEVELS missing legacy id {legacy}"

# ---- 7. Back-nav fix (§19.1, build v4) ----
# NOTE: the v3 export on disk ALREADY contains the full fix — the summary's
# claim that it does not was wrong. Verify it is present; do not re-apply.
# (openDetail(id, origin), detailOrigin, dynamic backLabel, graph/journey/
# explore call sites, showView 'graph'→'universe' alias.)
def assert_present(needle, label):
    assert needle in html, f"BACK-NAV CHECK FAIL [{label}]: missing from template: {needle[:70]!r}"


assert_present("var detailOrigin = 'explore';", "detailOrigin declaration")
assert_present("function openDetail(id, origin){", "openDetail signature")
assert_present("detailOrigin = origin || 'explore';", "origin stored")
assert_present("var backLabel = detailOrigin === 'graph' ? '← Back to Graph' : (detailOrigin === 'journey' ? '← Back to Proof Journey' : '← Back to Explore');", "dynamic back label")
assert_present("showView(detailOrigin)", "back handler uses detailOrigin")
assert_present("if (name === 'graph') name = 'universe';", "showView graph alias")
assert_present("openDetail(p.id, 'explore')", "explore call site")
assert_present("openDetail(b.getAttribute('data-proof'), 'journey')", "journey call site")
assert_present("btn.onclick=function(){ openDetail(id, 'graph'); };", "graph call site")
print("Back-nav fix (§19.1) confirmed present in template — not re-applied.")

# ---- 8. MN- ID display in cards and detail pages ----
# Idempotent: already applied in the v5 export.
patch_once_idempotent(
    "'<p class=\"meta\">'+p.source+'<br>Author: '+p.author+' · '+p.when+'</p>'+",
    "'<p class=\"meta\">'+p.mnId+' · '+p.source+'<br>Author: '+p.author+' · '+p.when+'</p>'+",
    "card MN id")
patch_once_idempotent(
    "'+p.field+' · Proof Journey Level '+p.level+'</p>'+",
    "'+p.mnId+' · '+p.field+' · Proof Journey Level '+p.level+'</p>'+",
    "detail MN id")

# ---- 9. Footer: model provenance note ----
# Idempotent: already applied in the v5 export.
patch_once_idempotent(
    "<p>Access to browse the proven collection is free — <strong>£0</strong>. No paid tier is on sale in this prototype, and no price is quoted anywhere until pricing is properly researched.</p>",
    "<p>Access to browse the proven collection is free — <strong>£0</strong>. No paid tier is on sale in this prototype, and no price is quoted anywhere until pricing is properly researched.</p>\n    " + _counts_paragraph(),
    "footer model note")

# ---- 10. Scroll restoration on Back (§19.3 fix, build v6) ----
# Defect 1 (live v5 click-through, Q3 FAIL): Back from a detail page always
# returned to the TOP of the list page (Journey Level 3 -> detail -> Back
# landed at Level 1; same for Graph). Cause: showView() scrolls to top on
# every non-detail return. Fix per §19.3: record window.scrollY (and the
# originating Journey level) before openDetail() and restore it on Back.
# Tab clicks still scroll to top — only the Back button restores position.
patch_once_idempotent(
    "var detailOrigin = 'explore';",
    "var detailOrigin = 'explore';\nvar detailReturnScroll = 0;\nvar detailReturnLevel = null;\nvar backFromDetail = false;",
    "scroll-restore state vars")
patch_once_idempotent(
    "  detailOrigin = origin || 'explore';",
    "  detailOrigin = origin || 'explore';\n  detailReturnScroll = window.scrollY;",
    "record scrollY in openDetail")
patch_once_idempotent(
    "b.addEventListener('click',function(){ openDetail(b.getAttribute('data-proof'), 'journey'); });",
    "b.addEventListener('click',function(){ detailReturnLevel = L.n; openDetail(b.getAttribute('data-proof'), 'journey'); });",
    "record originating Journey level")
patch_once_idempotent(
    "document.getElementById('back-btn').addEventListener('click',function(){ showView(detailOrigin); });",
    "document.getElementById('back-btn').addEventListener('click',function(){ backFromDetail = true; showView(detailOrigin); });",
    "Back button sets restore flag")
patch_once_idempotent(
    '  if (name!=="detail") window.scrollTo({top:0});',
    '  if (name!=="detail") { if (backFromDetail) { backFromDetail = false; window.scrollTo({top:detailReturnScroll}); } else { window.scrollTo({top:0}); } }',
    "showView restores scroll on Back only")

# ---- 11. Evidence-cell wrapping at narrow width (§21, build v6) ----
# Defect 2 (live v5 click-through, Q5): on the Pythagoras detail page at
# narrow width the "Formal Lean verification" evidence cell was clipped at
# the right edge — long unbroken Lean identifiers (e.g.
# EuclideanGeometry.dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two,
# Mathlib/Geometry/Euclidean/Angle/Unoriented/RightAngle.lean:326) ran off
# the card/viewport. The note cell had no wrapping rule. Fix: long
# identifiers wrap/break inside the evidence cell. Ancestry timeline
# untouched (it was fine).
patch_once_idempotent(
    "  table.evidence td.note{color:var(--ink-dim)}",
    "  table.evidence td.note{color:var(--ink-dim);overflow-wrap:anywhere;word-break:break-word}",
    "evidence note cell wraps long identifiers")

# ---- 12. Lean code-block wrapping at narrow width (§22, build v7) ----
# Defect (live v6 re-test, 5 Dec 2026): in the Lean Verification Centre the
# Test.lean <pre> block is cut at the card's right edge at narrow width
# ("theorem three_dvd_twelve : 3 ∣ 12 := by d…"). Cause: .term pre relied
# on overflow-x:auto alone — the lines scroll sideways inside the block but
# the visible text is truncated at the card edge with no wrap, unlike the
# evidence cell which §21 made wrap. Fix: same pattern as the §21 evidence
# fix — long lines wrap inside the block at all widths. Applies to every
# .term pre (Test.lean, terminal transcript, VerifyClassics.lean, axiom
# audit): the VerifyClassics lines are far longer than Test.lean's, so the
# same latent cut applies to them at narrow width. overflow-x:auto is kept
# as a fallback for any single unbreakable token wider than the card.
patch_once_idempotent(
    "  .term pre{margin:0;padding:16px;overflow-x:auto;font-family:var(--mono);font-size:.84rem;line-height:1.65;color:#cfe6e9}",
    "  .term pre{margin:0;padding:16px;overflow-x:auto;font-family:var(--mono);font-size:.84rem;line-height:1.65;color:#cfe6e9;white-space:pre-wrap;overflow-wrap:anywhere;word-break:break-word}",
    "lean code block wraps at narrow width")

# Post-generation assertions: both v6 fixes must be present in the output.
for needle, label in [
    ("detailReturnScroll = window.scrollY;", "scroll recorded in openDetail"),
    ("detailReturnLevel = L.n;", "originating level recorded"),
    ("backFromDetail = true; showView(detailOrigin);", "Back sets restore flag"),
    ("window.scrollTo({top:detailReturnScroll});", "scroll restored on Back"),
    ("table.evidence td.note{color:var(--ink-dim);overflow-wrap:anywhere;word-break:break-word}", "evidence cell wrap rule"),
    ("  .term pre{margin:0;padding:16px;overflow-x:auto;font-family:var(--mono);font-size:.84rem;line-height:1.65;color:#cfe6e9;white-space:pre-wrap;overflow-wrap:anywhere;word-break:break-word}", "lean code block wrap rule"),
]:
    assert needle in html, f"V6 FIX CHECK FAIL [{label}]: missing from generated output: {needle[:70]!r}"
print("v6 fixes confirmed in generated output (scroll restoration + evidence wrap).")
print("v7 fix confirmed in generated output (lean code block wrap).")

# ---- 12b. Footer: latest Lean verification re-run (Cycle 4, spec §4.5;
#       Cycle 6 error-state policy, spec §3.6/§4.5; Cycle 8 ERROR/FAIL split) ----
# A page must never show a green "verified" indicator on the strength of
# a stale successful run while the latest re-run is FAIL or ERROR. The
# footer therefore surfaces the latest run from
# lean-test/runs/latest.json (result + run file + run_finished_utc +
# verify_file_sha256 prefix). The latest-run line is LOAD-BEARING:
# if latest.json is missing, malformed, or its SHAs do not match the
# model pins and the Lean files on disk, the build FAILS LOUDLY and
# ships nothing — a build must never silently carry a stale or
# unverifiable latest-run line. ERROR and FAIL are DIFFERENT policies
# (Cycle 8, spec §3.6/§4.5): an ERROR latest run renders a prominent
# top-of-page banner and qualifies the footer verification-runs count,
# so the per-proof "Formal Lean verification: present" rows (which
# record the MN-VRF history) and the footer count do not stand
# unqualified beside a non-PASS latest run; a FAIL latest run REFUSES
# the build while any formal proof still claims verification_status ==
# "verified" in the model — a FAIL build is only possible once every
# affected proof has already been flipped to failed. Idempotent: any
# previous latest-run paragraph is removed first, then the current one
# is inserted after the Data model paragraph. If no run record exists,
# the build fails (it does not imply a run).
_latest_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "..", "lean-test", "runs", "latest.json")
try:
    _latest = json.load(open(_latest_path))
    _res = _latest.get("result")
    _file = _latest.get("run_file")
    _when = _latest.get("run_finished_utc", "")
    _lat_env = _latest.get("environment", {})
    if _res not in ("PASS", "FAIL", "ERROR"):
        raise ValueError(f"latest.json result is {_res!r}, not PASS/FAIL/ERROR")
    if not _file:
        raise ValueError("latest.json has no run_file")
    if not _when:
        raise ValueError("latest.json has no run_finished_utc")
    # SHA cross-check: latest.json environment SHAs must equal the
    # model pins AND the Lean files on disk (same rule as T12).
    _env = m.get("environment", {})
    for _field, _rel in (("verify_file_sha256", _env.get("verify_file")),
                         ("test_file_sha256", _env.get("test_file"))):
        _disk_sha = hashlib.sha256(
            open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              "..", _rel), "rb").read()).hexdigest()
        if not (_lat_env.get(_field) == _env.get(_field) == _disk_sha):
            raise ValueError(
                f"latest.json {_field} mismatch: latest="
                f"{str(_lat_env.get(_field))[:12]} model="
                f"{str(_env.get(_field))[:12]} disk={_disk_sha[:12]}")
    try:
        _date = datetime.datetime.fromisoformat(_when).strftime("%-d %b %Y, %H:%M UTC")
    except (ValueError, TypeError):
        raise ValueError(f"latest.json run_finished_utc is not ISO: {_when!r}")
    _sha_prefix = str(_lat_env.get("verify_file_sha256", ""))[:12]
    _latest_line = (f"<p>Latest Lean verification re-run: <strong>{_res}</strong> — "
                    f"{_file} ({_date}; run_finished_utc {_when}; "
                    f"verify_file_sha256 {_sha_prefix}…). Routine re-runs are "
                    f"logged in <code>lean-test/runs/</code>; formal MN-VRF "
                    f"records are minted only for material events (spec §3.6).</p>")
except (OSError, ValueError) as _exc:
    print(f"GENERATOR FAIL: latest Lean run line is not verifiable: {_exc}",
          file=sys.stderr)
    print("Refusing to ship a build with a stale or unverifiable "
          "latest-run line (spec §3.6/§4.5, Cycle 6 error-state policy).",
          file=sys.stderr)
    sys.exit(1)
if _res == "FAIL":
    # Cycle 8 fail-closed build (c): a FAIL latest run is a refutation.
    # Refuse to ship while ANY formal proof still claims verified —
    # otherwise the page would show "verified" beside a refuted run.
    # The operator must flip the affected proof(s) to failed first
    # (minting an MN-VRF, spec §4.5); only then can a FAIL build
    # proceed, with the FAIL banner below.
    # Cycle 10, Gemini Cycle 9 (c) Gap 2: flipping the formal
    # proof's status alone is NOT enough — the refusal also fires
    # while any proof WITH a formalisation still shows dimension 3
    # ("Formal Lean verification") as "present". That dimension is
    # what the page actually displays per proof; a FAIL build must
    # never ship a "present" row beside a refuted run. The flip
    # (status -> failed AND dimension 3 -> absent) is the one
    # atomic operator step the §4.5 lifecycle requires.
    _still_verified = [f["id"] for f in m.get("formal_proofs", [])
                       if f.get("verification_status") == "verified"]
    _dim3_present = [p["id"] for p in m.get("proofs", [])
                     if p.get("formalisation")
                     and p.get("evidence", {}).get(
                         "formal_lean_verification", {}).get("value")
                     == "present"]
    if _still_verified or _dim3_present:
        print("GENERATOR FAIL: latest Lean run is FAIL but formal "
              f"proof(s) {_still_verified} still claim verified and/or "
              f"formalised proof(s) {_dim3_present} still show Formal "
              "Lean verification as 'present' — refusing to ship a "
              "refuted proof beside a 'verified' label (spec "
              "§3.6/§4.5, Cycle 8 fail-closed build, Cycle 10 dim3 "
              "refinement). Flip the affected proof(s) to failed "
              "(mint an MN-VRF) AND their dimension 3 to 'absent' "
              "first.", file=sys.stderr)
        sys.exit(1)
html = re.sub(r"\n    <p>Latest Lean verification re-run:.*?</p>", "", html,
              flags=re.S)
_data_model_p = _counts_paragraph()
assert _data_model_p in html, "footer Data model paragraph missing — cannot add latest-run line"
if _res != "PASS":
    # Per-result wording (Cycle 8): ERROR is "unconfirmed" (the check
    # did not complete); FAIL is "FAILED" (the proof is refuted) and is
    # only reachable here once every affected formal proof has already
    # been flipped to failed (see the refusal above).
    # Cycle 12, Gemini Cycle 11 (c) Defect 2: the FAIL banner and
    # footer note used to say the per-proof "Formal Lean
    # verification: present" rows record the MN-VRF history — false
    # in the FAIL state, because step 12b refuses to build until
    # every formalised proof's dimension 3 reads "absent", so there
    # ARE no "present" rows on the page. The FAIL wording now says
    # the rows read "absent". The ERROR wording is unchanged — in
    # the ERROR state the proofs still claim verified and the
    # "present" rows really are on the page.
    _n_vrf = len(m['verification_runs'])
    if _res == "FAIL":
        _banner_status = "verification FAILED"
        _banner_tail = (" The per-proof “Formal Lean verification” rows "
                        "below now read “absent” — every affected formal "
                        "proof has already been flipped to failed.")
        _footer_note = (f" <em>Note: the latest re-run FAILED — the {_n_vrf} "
                        "verification runs above are the recorded MN-VRF "
                        "records, not the latest re-run outcome; every "
                        "affected formal proof has already been flipped "
                        "to failed, and the per-proof “Formal Lean "
                        "verification” rows below now read “absent”.</em></p>")
    else:  # ERROR
        _banner_status = "verification status unconfirmed"
        _banner_tail = (" The per-proof “Formal Lean verification: present” "
                        "rows below record the MN-VRF history, not this "
                        "latest re-run.")
        _footer_note = (f" <em>Note: the latest re-run did not pass — the {_n_vrf} "
                        "verification runs above are the recorded MN-VRF "
                        "records, not the latest re-run outcome; per-proof "
                        "“Formal Lean verification: present” rows record "
                        "that same MN-VRF history.</em></p>")
    # Qualify the footer count: the verification runs are the
    # recorded MN-VRF records, not the latest re-run's outcome.
    _data_model_p = _data_model_p.replace("</p>", _footer_note, 1)
    _banner = (f'<div id="lean-check-banner" style="background:#8a1f1f;color:#fff;'
               f'padding:14px 18px;font-weight:bold;font-size:1.05rem;">'
               f"Latest automated Lean check: <strong>{_res}</strong> ({_when}) "
               f"— {_banner_status}.{_banner_tail}</div>")
    assert html.count("<body>") == 1, "expected exactly one <body> tag"
    html = html.replace("<body>", "<body>\n    " + _banner, 1)
# Insert the (possibly qualified) Data model paragraph + latest-run line.
_plain_p = _counts_paragraph()
assert _plain_p in html, "footer Data model paragraph missing — cannot add latest-run line"
html = html.replace(_plain_p, _data_model_p + "\n    " + _latest_line, 1)

# Cycle 15 (own finding): the template's footer carries TWO stale
# hardcoded counts the generator never touched. Step 9 above inserts
# the derived Data model paragraph after "Access to browse", but the
# template's ORIGINAL Data model paragraph (still saying "4 theorems,
# 12 proof records…") stayed in the footer below it — so every shipped
# build from v8 to v14 showed two contradictory Data model lines.
# The template also hardcodes the collection size in two more places:
# the section-sub "Four records: four established proven results"
# and the footer "Credibility first" sentence ("four established
# proven results"). Remove the template-original Data model paragraph
# and derive all three sentences from the model; the shipped page
# must carry exactly one "Data model:" paragraph (asserted in
# test_prototype.py R7).
_STALE_DM = ("<p>Data model: <strong>mathnet-model-v1.json</strong> — "
             "4 theorems, 12 proof records, 8 dependency edges "
             "(1 theorem→theorem), 5 formal proofs, 6 verification "
             "runs. The model is the source of truth; this page is "
             "generated from it.</p>")
assert html.count(_STALE_DM) == 1, (
    "template-original Data model paragraph not found exactly once — "
    "the template changed; update this removal")
html = html.replace(_STALE_DM, "", 1)
_CRED = "Four records: four established proven results"
assert html.count(_CRED) == 1, (
    "section-sub collection-size sentence not found exactly once — "
    "the template changed; update this patch")
html = html.replace(_CRED,
                    f"{len(m['theorems'])} records: "
                    f"{len(m['theorems'])} established proven results", 1)
_CRED2 = "deliberately small: four established proven results"
assert html.count(_CRED2) == 1, (
    "Credibility-first sentence not found exactly once — the template "
    "changed; update this patch")
html = html.replace(_CRED2,
                    f"deliberately small: {len(m['theorems'])} "
                    f"established proven results", 1)
assert html.count("Data model:") == 1, (
    "more than one Data model paragraph remains")

# ---- 14. Hero + Lean Centre: derive stale hardcoded copy from the
#       model / Lean files (Cycle 16, live-page fixes #1 and #2) ----
# The template hardcodes the collection size in the hero (tagline +
# scope-strip pill) and in the Lean Centre (section-sub, replay
# paragraph, "VerifyClassics.lean — the five checks" headings, "What
# this means" paragraph, Run-date ver-box, Axiom-audit headings +
# code). Cycle 15 fixed the footer + two section-subs but MISSED
# these, so the live v15 page said "Four records" / "4 established
# proven results" / "four classical theorems" / "the five checks"
# beside a footer claiming 7 theorems and 8 formal proofs. All of it
# is now derived: counts from the model, the VerifyClassics examples
# from the actual Lean file on disk, the axiom audit from the latest
# run record (_latest, read in step 12b). Nothing here is invented:
# the per-theorem wording stays exactly what the Lean file says.
_n_thm = len(m["theorems"])
_n_formalised = len({p["theorem_id"] for p in m["proofs"]
                     if p.get("formalisation")})
_n_formal = len(m["formal_proofs"])
_NUMWORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five",
             6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
             11: "eleven", 12: "twelve"}


def _nw(n):
    return _NUMWORDS.get(n, str(n))


_lean_ver = _env.get("lean_toolchain", "").split(":v")[-1]
_mathlib_rev = _env.get("mathlib_rev", "")
_run_date = datetime.datetime.fromisoformat(_when).strftime("%-d %b %Y")
# Hero: tagline + scope-strip pill.
patch_once("Four records here are established results with traceable proofs.",
           f"{_nw(_n_thm).capitalize()} records here are established "
           "results with traceable proofs.", "HERO-TAGLINE")
patch_once("<span><b>4</b>&nbsp; established proven results</span>",
           f"<span><b>{_n_thm}</b>&nbsp; established proven results</span>",
           "HERO-PILL")
# Lean Centre: section-sub + replay paragraph. The replay date is
# dropped (the footer carries the current run date) and the tense is
# present — the file is re-run every cycle, so a pinned 5 Dec 2026
# date was stale the moment Cycle 13 ran.
patch_once("type-checks the four classical theorems against the Mathlib library.",
           f"type-checks the {_nw(_n_formalised)} classical theorems "
           "against the Mathlib library.", "LEAN-SUB")
patch_once("each of the four results exists as a formalised theorem in Mathlib",
           f"each of the {_nw(_n_formalised)} results exists as a "
           "formalised theorem in Mathlib", "LEAN-REPLAY-COUNT")
patch_once("on 5 Dec 2026 MATHNET's own file VerifyClassics.lean was type-checked "
           f"locally against the Mathlib v4.36.0 pre-built library (revision "
           "fc4f59e577feb1a4956671bc04ac18aaaf8cd842), Lean 4.36.0, and it passed "
           "with exit code 0.",
           "MATHNET's own file VerifyClassics.lean is type-checked locally "
           f"against the Mathlib v{_lean_ver} pre-built library (revision "
           f"{_mathlib_rev}), Lean {_lean_ver}, and it passes with exit "
           "code 0 — the latest re-run is recorded in the footer below.",
           "LEAN-REPLAY-DATE")
patch_once("the four theorems were type-checked locally against Mathlib "
           "v4.36.0 (fc4f59e) pre-built .olean cache with exit 0 and "
           "standard axiom closure; upstream proofs not recompiled from source.",
           f"the {_nw(_n_formalised)} theorems were type-checked locally "
           f"against Mathlib v{_lean_ver} ({_mathlib_rev[:7]}) pre-built "
           ".olean cache with exit 0 and standard axiom closure; upstream "
           "proofs not recompiled from source.", "LEAN-MEANS")
# Run-date ver-box (the two demonstrations shown are still Test.lean
# + VerifyClassics.lean; only the date was stale).
patch_once('<div class="vv">5 Dec 2026 · two runs</div>',
           f'<div class="vv">{_run_date} · two runs</div>', "LEAN-RUNDATE")
# VerifyClassics examples, read from the actual Lean file on disk.
# An example statement is the lines from "example" to the next blank
# line, joined — the proof term may sit on a continuation line (the
# sum example ends ":=\\n  Finset.sum_range_id (n + 1)"), so a
# "stop at :=" rule would truncate it.
_verify_rel = _env.get("verify_file")
_verify_disk = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "..", _verify_rel)
_verify_lines = open(_verify_disk).read().splitlines()
_examples = []
_cur = None
for _ln in _verify_lines:
    if _ln.startswith("example"):
        _cur = [_ln]
    elif _cur is not None and _ln.strip() == "":
        _examples.append(" ".join(" ".join(_cur).split()))
        _cur = None
    elif _cur is not None:
        _cur.append(_ln)
if _cur is not None:
    _examples.append(" ".join(" ".join(_cur).split()))
_n_checks = len(_examples)
assert _n_checks == _n_formal, (
    f"VerifyClassics.lean has {_n_checks} examples but the model has "
    f"{_n_formal} formal proofs — file and model disagree")
_decl_names = [f["mathlib_declaration"] for f in m["formal_proofs"]]
for _d in _decl_names:
    assert any(_d in _ex for _ex in _examples), (
        f"formal proof declaration {_d} not found in VerifyClassics.lean")
# Axiom audit, from the latest run record (same source as the footer).
_axioms = _latest.get("verifyclassics", {}).get("axioms", {})
assert set(_axioms) == set(_decl_names), (
    "latest run axiom declarations do not match the model formal proofs")
# Cycle 17 (Gemini Cycle 17 (e)1): a declaration with no axioms is
# emitted as "'D' does not depend on any axioms" — the old form
# "'D' depends on axioms: []" was both ugly and a false-fail for
# R12's exact-phrase assertion on an axiom-free theorem.
_axiom_lines = [(f"'{d}' does not depend on any axioms"
                 if not _axioms[d] else
                 f"'{d}' depends on axioms: [{', '.join(_axioms[d])}]")
                for d in _decl_names]
# Headings (each appears twice: section heading + terminal head).
assert html.count("VerifyClassics.lean — the five checks") == 2, (
    "VerifyClassics checks heading not found twice — template changed")
html = html.replace("VerifyClassics.lean — the five checks",
                    f"VerifyClassics.lean — the {_nw(_n_checks)} checks")
assert html.count("Axiom audit — #print axioms, run 5 Dec 2026 ~17:46 UTC, "
                  "exit code 0") == 2, (
    "Axiom audit heading not found twice — template changed")
html = html.replace("Axiom audit — #print axioms, run 5 Dec 2026 ~17:46 UTC, "
                    "exit code 0",
                    f"Axiom audit — #print axioms, latest re-run {_run_date}, "
                    "exit code 0")
# Code blocks (patch_block replaces from the match up to </pre>).
patch_block(r"<pre>example : \{ p : ℕ", "</pre>",
            "<pre>" + "\n".join(_examples), "VERIFYCLASSICS-PRE")
patch_block(r"<pre>'Nat\.infinite_setOfPred_prime' depends on axioms:",
            "</pre>", "<pre>" + "\n".join(_axiom_lines), "AXIOM-PRE")

# ---- 15. Graph interactivity (Cycle 16, Jake's ask ~02:03am) ----
# Node hover preview, dependency-path highlight, edge click, drag
# nodes. All data-driven from the emitted PROOFS / CONCEPTS / EDGES /
# POS — the generator only patches the template; no data, copy or
# spec changes. No sound, no autoplay, nothing moves on its own.
# CSS: preview card + edge-info panel + invisible edge hit-lines.
patch_once("  .node.dim{opacity:.18}",
           "  .node.dim{opacity:.18}\n"
           "  .edge-hit{stroke:rgba(0,0,0,0);stroke-width:14;pointer-events:stroke;cursor:pointer}\n"
           "  #node-preview{position:absolute;z-index:5;width:280px;background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:10px 12px;box-shadow:0 6px 24px rgba(0,0,0,.45);pointer-events:none}\n"
           "  #node-preview .npv-title{font-family:var(--serif);font-weight:500;font-size:1rem;line-height:1.25}\n"
           "  #node-preview .npv-plain{color:var(--ink-dim);font-size:.85rem;margin-top:4px}\n"
           "  #node-preview .npv-count{color:var(--ink-faint);font-family:var(--mono);font-size:.68rem;letter-spacing:.1em;text-transform:uppercase;margin-top:6px}\n"
           "  #edge-info{margin-top:14px;border-top:1px solid var(--line);padding-top:12px}\n"
           "  #edge-info .ei-title{font-family:var(--serif);font-size:1rem;line-height:1.3}\n"
           "  #edge-info .ei-rel,#edge-info .ei-src{color:var(--ink-dim);font-size:.85rem;margin-top:4px}",
           "INTERACT-CSS")
# HTML: preview card inside the graph stage; edge-info in the side panel.
patch_once('          <svg id="graph-svg" viewBox="0 0 900 520" role="img" aria-label="Knowledge graph of proven theorems and the concepts they depend on"></svg>',
           '          <svg id="graph-svg" viewBox="0 0 900 520" role="img" aria-label="Knowledge graph of proven theorems and the concepts they depend on"></svg>\n'
           '          <div id="node-preview" class="hidden"><div class="npv-title" id="npv-title"></div><div class="npv-plain" id="npv-plain"></div><div class="npv-count" id="npv-count"></div></div>',
           "INTERACT-PREVIEW-DIV")
patch_once('        <button class="btn hidden" id="np-open">Open full proof page →</button>',
           '        <button class="btn hidden" id="np-open">Open full proof page →</button>\n'
           '        <div id="edge-info" class="hidden"><div class="ei-title" id="ei-title"></div><div class="ei-rel" id="ei-rel"></div><div class="ei-src" id="ei-src"></div></div>',
           "INTERACT-EDGE-DIV")
# renderGraph: apply the highlight (chain computed once per render).
patch_once("  var visible = {};",
           "  highlightChain = highlightId ? dependencyChain(highlightId) : null;\n"
           "  var visible = {};", "INTERACT-HIGHLIGHT-CHAIN")
patch_once('    if (fCheck!=="all" && p.checkTag!==fCheck) return false;',
           '    if (fCheck!=="all" && p.checkTag!==fCheck) return false;\n'
           '    if (highlightChain && highlightChain.indexOf(p.id) === -1) return false;',
           "INTERACT-PROOFVISIBLE")
# Edge hit-lines (the visible line is stroke-width 1 — too thin to
# click reliably). Appended after the label, so a click on the label
# itself also lands on the hit-line; node groups are drawn after the
# edges, so a node label on top of a line still wins the click.
patch_once("    t.textContent=e[2]; g.appendChild(t);",
           "    t.textContent=e[2]; g.appendChild(t);\n"
           "    var hit=document.createElementNS(NS,\"line\");\n"
           "    hit.setAttribute(\"x1\",a.x); hit.setAttribute(\"y1\",a.y);\n"
           "    hit.setAttribute(\"x2\",b.x); hit.setAttribute(\"y2\",b.y);\n"
           "    hit.setAttribute(\"class\",\"edge-hit\");\n"
           "    hit.addEventListener(\"click\",function(ev){ ev.stopPropagation(); showEdgeInfo(e); });\n"
           "    g.appendChild(hit);",
           "INTERACT-EDGE-HIT")
# Node listeners: click becomes the highlight toggle; theorems gain
# hover preview + drag (mousedown stops propagation so the stage pan
# never starts on a node drag).
patch_once('    grp.addEventListener("click",function(ev){ ev.stopPropagation(); if(isTheorem) selectProof(id); });',
           '    grp.addEventListener("click",function(ev){ ev.stopPropagation(); onNodeClick(id, isTheorem); });\n'
           '    if (isTheorem){\n'
           '      grp.addEventListener("mouseenter",function(){ showNodePreview(id, grp); });\n'
           '      grp.addEventListener("mouseleave",function(){ hideNodePreview(); });\n'
           '      grp.addEventListener("mousedown",function(ev){ ev.stopPropagation(); startNodeDrag(ev, id); });\n'
           # Cycle 17: touch node drag — a Touch has clientX/clientY
           # but no preventDefault, so startNodeDrag guards that call
           # (see below); the touchstart is non-passive and stops
           # propagation so the stage pan never starts on a node drag.
           '      grp.addEventListener("touchstart",function(ev){ if(ev.touches && ev.touches[0]){ ev.stopPropagation(); startNodeDrag(ev.touches[0], id); } },{passive:false});\n'
           '    }',
           "INTERACT-NODE-LISTENERS")
# Stage pan: record the press point so a click after a pan does not
# clear the highlight (a plain click on empty space does clear it).
patch_once("  stage.addEventListener('mousedown',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; });",
           "  stage.addEventListener('mousedown',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; stage._downPt=pt(e); });",
           "INTERACT-PAN-DOWN")
patch_once("  stage.addEventListener('touchstart',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; },{passive:true});",
           "  stage.addEventListener('touchstart',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; stage._downPt=pt(e); },{passive:true});",
           "INTERACT-PAN-TOUCHSTART")
patch_once("  window.addEventListener('mouseup',function(){ drag=null; });",
           "  window.addEventListener('mouseup',function(e){ if(drag && stage._downPt){ var p=pt(e), dx=p.x-stage._downPt.x, dy=p.y-stage._downPt.y; if(dx*dx+dy*dy>25) svg._panned=true; } drag=null; });",
           "INTERACT-PAN-UP")
patch_once("  window.addEventListener('touchend',function(){ drag=null; });",
           "  window.addEventListener('touchend',function(e){ if(drag && stage._downPt && e.changedTouches && e.changedTouches[0]){ var dx=e.changedTouches[0].clientX-stage._downPt.x, dy=e.changedTouches[0].clientY-stage._downPt.y; if(dx*dx+dy*dy>25) svg._panned=true; } drag=null; });",
           "INTERACT-PAN-TOUCHEND")
# The interactivity functions themselves, before the first renderGraph() call.
_INTERACT_JS = '''
/* ================= GRAPH INTERACTIVITY (Cycle 16; touch drag Cycle 17) ================= */
/* Hover preview, dependency-path highlight, edge click, drag nodes.
   All data-driven from the emitted PROOFS / CONCEPTS / EDGES / POS.
   No sound, no autoplay, nothing moves on its own. */
var highlightId = null;      /* theorem whose dependency chain is highlighted */
var highlightChain = null;   /* array of theorem ids in the chain, or null */
var dragState = null;        /* {id, startX, startY, origX, origY, moved} */
var suppressClick = false;   /* set when a drag ends, consumed by the next click */
function dependencyChain(id){
  var thmIds = {};
  PROOFS.forEach(function(p){ thmIds[p.id] = true; });
  var out = {}; out[id] = true;
  function walk(start, dir){
    var st = [start];
    while (st.length){
      var cur = st.pop();
      for (var i = 0; i < EDGES.length; i++){
        var e = EDGES[i], nxt = null;
        if (dir === 'pre' && e[0] === cur && thmIds[e[1]]) nxt = e[1];
        if (dir === 'dep' && e[1] === cur && thmIds[e[0]]) nxt = e[0];
        if (nxt && !out[nxt]){ out[nxt] = true; st.push(nxt); }
      }
    }
  }
  walk(id, 'pre'); walk(id, 'dep');
  var arr = []; for (var k in out) arr.push(k); return arr;
}
function nodeTitle(id){
  var t = null;
  PROOFS.forEach(function(p){ if (p.id === id) t = p.title; });
  if (t) return t;
  CONCEPTS.forEach(function(c){ if (c.id === id) t = c.label; });
  return id;
}
function showNodePreview(id, grp){
  if (dragState) return;
  var p = null; PROOFS.forEach(function(q){ if (q.id === id) p = q; });
  if (!p) return;
  var el = document.getElementById('node-preview');
  document.getElementById('npv-title').textContent = p.title;
  document.getElementById('npv-plain').textContent = p.plain;
  var n = p.proofCount || 1;
  document.getElementById('npv-count').textContent =
    n + (n === 1 ? ' proof record' : ' proof records');
  var r = grp.getBoundingClientRect();
  var st = document.getElementById('graph-stage').getBoundingClientRect();
  var left = r.left - st.left + 24, top = r.top - st.top - 8;
  if (left + 280 > st.width) left = r.left - st.left - 280 - 24;
  if (top + 130 > st.height) top = st.height - 130;
  if (top < 0) top = 0;
  el.style.left = left + 'px'; el.style.top = top + 'px';
  el.classList.remove('hidden');
}
function hideNodePreview(){
  document.getElementById('node-preview').classList.add('hidden');
}
function showEdgeInfo(e){
  var el = document.getElementById('edge-info');
  document.getElementById('ei-title').textContent =
    nodeTitle(e[0]) + ' \\u2014 ' + e[2] + ' \\u2014 ' + nodeTitle(e[1]);
  document.getElementById('ei-rel').textContent =
    'Relationship: ' + e[2] + ' (' + (e[7] || e[2]) + ')';
  document.getElementById('ei-src').textContent =
    'Source: ' + (e[6] || 'unknown');
  el.classList.remove('hidden');
}
function hideEdgeInfo(){
  document.getElementById('edge-info').classList.add('hidden');
}
function clearHighlight(){
  highlightId = null; hideEdgeInfo(); renderGraph();
}
function onNodeClick(id, isTheorem){
  if (!isTheorem) return;
  if (suppressClick){ suppressClick = false; return; }
  hideNodePreview();
  highlightId = (highlightId === id) ? null : id;
  hideEdgeInfo();
  selectProof(id);
}
function startNodeDrag(ev, id){
  var pt0 = POS[id]; if (!pt0) return;
  dragState = {id: id, startX: ev.clientX, startY: ev.clientY,
               origX: pt0.x, origY: pt0.y, moved: false};
  hideNodePreview();
  /* Cycle 17: a Touch has clientX/clientY but no preventDefault —
     guard it so a touchstart can hand a Touch straight in. Mouse
     behaviour is identical (MouseEvent always has preventDefault). */
  if (ev.preventDefault) ev.preventDefault();
}
/* Shared by the mouse and touch paths (Cycle 17): the drag math runs
   on client coordinates, whatever produced them. */
function moveNodeDrag(clientX, clientY){
  if (!dragState) return;
  var dx = clientX - dragState.startX, dy = clientY - dragState.startY;
  if (Math.abs(dx) + Math.abs(dy) > 4) dragState.moved = true;
  if (!dragState.moved) return;
  /* client px -> graph units: the svg scales 900 viewBox units across
     its displayed width, and the inner <g> adds the zoom factor. */
  var ctm = svg.getScreenCTM(), scale = 0;
  if (ctm && ctm.a) scale = ctm.a * view.k;
  if (!scale){
    var r = svg.getBoundingClientRect();
    if (r.width) scale = (r.width / 900) * view.k;
  }
  if (!scale) return;
  var nx = Math.max(20, Math.min(880, dragState.origX + dx / scale));
  var ny = Math.max(20, Math.min(500, dragState.origY + dy / scale));
  POS[dragState.id] = {x: Math.round(nx), y: Math.round(ny)};
  renderGraph();
}
function endNodeDrag(){
  if (dragState && dragState.moved) suppressClick = true;
  dragState = null;
}
window.addEventListener('mousemove', function(ev){
  moveNodeDrag(ev.clientX, ev.clientY);
});
window.addEventListener('mouseup', function(){
  endNodeDrag();
});
/* Touch drag (Cycle 17): the same node drag on mobile. The touchmove
   listener is non-passive so it can preventDefault (stop the page
   scrolling while a node is dragged); the node touchstart stops
   propagation so the stage pan never starts on a node drag. */
window.addEventListener('touchmove', function(ev){
  if (!dragState || !ev.touches || !ev.touches[0]) return;
  ev.preventDefault();
  moveNodeDrag(ev.touches[0].clientX, ev.touches[0].clientY);
}, {passive:false});
window.addEventListener('touchend', function(){
  endNodeDrag();
});
svg.addEventListener('click', function(ev){
  if (svg._panned){ svg._panned = false; return; }
  if (suppressClick){ suppressClick = false; return; }
  if (ev.target === svg) clearHighlight();
});
'''
patch_once("renderGraph();\n\n/* ================= EXPLORE CARDS ================= */",
           _INTERACT_JS + "\nrenderGraph();\n\n/* ================= EXPLORE CARDS ================= */",
           "INTERACT-JS")

# ---- 16. Cycle 18: preview clamp + label halo + mobile graph (MN-BL-17) ----
# (a) The v16 live check found the hover preview card clipped at the
#     graph's left edge: the old placement flipped the card left when
#     it would overflow the right edge but never clamped the flipped
#     position, so at narrow widths it ran off-stage. The card width
#     now shrinks to fit a narrow stage, its real rendered size is
#     measured, and the pure previewPlacement() clamps it fully
#     inside the stage on both axes.
# (b) Node labels gain the same paint-order halo the edge labels
#     already had, so edge lines no longer strike through node
#     titles/subs (the live check's third defect); EDGE_POS (step 3)
#     is retuned so edge labels neither overlap each other nor are
#     crossed by other lines (R13 now asserts both).
# (c) MN-BL-17 mobile graph usability, scoped under the existing
#     860px breakpoint so desktop presentation/behaviour is
#     unchanged: larger label fonts + a centred initial zoom
#     (titles >=11px at 390px without zooming), two-finger pinch
#     zoom about the pinch midpoint, invisible node tap targets
#     (theorem cores render ~15px at 390px default zoom), 1:1 pan
#     tracking (client delta divided by the CTM scale — the same
#     convention moveNodeDrag already used), page-scroll
#     pass-through at default zoom (touch-action:pan-y, lifted to
#     none while zoomed via the .graph-zoomed class; node groups
#     keep touch-action:none so touch node-drag still works), and
#     the stacked detail panel scrolls into view on node tap.
#     Honest limit: no DOM interaction test exists on this VM —
#     previewPlacement/pinchView/svgPointFromRect are pure and
#     node-tested in cycle18-break-scripts/; the live touch check
#     is the parent's post-upload step (MN-BL-17 stays "implemented,
#     live re-verify pending" until then).
patch_once("  #edge-info .ei-rel,#edge-info .ei-src{color:var(--ink-dim);font-size:.85rem;margin-top:4px}",
           "  #edge-info .ei-rel,#edge-info .ei-src{color:var(--ink-dim);font-size:.85rem;margin-top:4px}\n"
           "  .node text{paint-order:stroke;stroke:#020304;stroke-width:3.5px;stroke-linejoin:round}\n"
           "  .node .hit{fill:rgba(0,0,0,0);pointer-events:all}\n"
           "  @media (max-width:860px){\n"
           "    .node text{font-size:15px}\n"
           "    .node .sub{font-size:12px}\n"
           "    .edge-label{font-size:13px}\n"
           "    .graph-stage{touch-action:pan-y}\n"
           "    .graph-stage.graph-zoomed{touch-action:none}\n"
           "    .node{touch-action:none}\n"
           "  }",
           "C18-CSS")
# Narrow-width view defaults + pure pinch/point helpers, replacing
# the fixed initial view. Desktop defaultView() is the exact old
# {0,0,1}; narrow starts centred at k=1.95 so 15px titles render
# at ~11px on a 390px phone (15 x 348/900 x 1.95).
patch_once("var view = {x:0,y:0,k:1};",
           "/* Cycle 18 (MN-BL-17): narrow-width graph defaults. At 390px the\n"
           "   900-unit viewBox renders at ~0.39x, so 12.5px node titles land\n"
           "   at ~5px — present but unreadable. Under the 860px breakpoint\n"
           "   the CSS raises label sizes (15/12/13px) and the initial view\n"
           "   starts zoomed to k=1.95 about the graph centre, so titles\n"
           "   render at ~11px without zooming. Desktop keeps {0,0,1}. */\n"
           "function narrowGraph(){\n"
           "  return !!(window.matchMedia && window.matchMedia('(max-width:860px)').matches);\n"
           "}\n"
           "function defaultView(){\n"
           "  if (!narrowGraph()) return {x:0, y:0, k:1};\n"
           "  var k = 1.95;\n"
           "  return {x: 450*(1-k), y: 260*(1-k), k: k};\n"
           "}\n"
           "function maxZoom(){ return narrowGraph() ? 3.0 : 2.2; }\n"
           "function ctmScale(){\n"
           "  var c = svg.getScreenCTM();\n"
           "  return (c && c.a) ? c.a : 1;\n"
           "}\n"
           "/* Client point -> viewBox point from the svg rect and the\n"
           "   viewBox meet-letterbox maths (pure; svgPoint prefers the\n"
           "   CTM inverse where available). */\n"
           "function svgPointFromRect(rect, cx, cy){\n"
           "  var s = Math.min(rect.width/900, rect.height/520);\n"
           "  var ox = (rect.width - 900*s)/2, oy = (rect.height - 520*s)/2;\n"
           "  return {x: (cx - rect.left - ox)/s, y: (cy - rect.top - oy)/s};\n"
           "}\n"
           "function svgPoint(cx, cy){\n"
           "  var c = svg.getScreenCTM();\n"
           "  if (c && window.DOMPoint){\n"
           "    var p = new DOMPoint(cx, cy).matrixTransform(c.inverse());\n"
           "    return {x: p.x, y: p.y};\n"
           "  }\n"
           "  return svgPointFromRect(svg.getBoundingClientRect(), cx, cy);\n"
           "}\n"
           "/* Pinch zoom (pure): given the view at pinch start (v0,k0), the\n"
           "   viewBox point under the initial midpoint (u0), the viewBox\n"
           "   point under the current midpoint (u) and the finger-distance\n"
           "   ratio, return the new view keeping the anchored content\n"
           "   point under the moving midpoint. */\n"
           "function pinchView(v0, k0, u0, u, ratio, kMin, kMax){\n"
           "  var k = Math.max(kMin, Math.min(kMax, k0*ratio));\n"
           "  var ax = (u0.x - v0.x)/k0, ay = (u0.y - v0.y)/k0;\n"
           "  return {x: u.x - k*ax, y: u.y - k*ay, k: k};\n"
           "}\n"
           "var view = defaultView();\n"
           "var _wasNarrow = narrowGraph();\n"
           "window.addEventListener('resize', function(){\n"
           "  var n = narrowGraph();\n"
           "  if (n !== _wasNarrow){ _wasNarrow = n; view = defaultView(); renderGraph(); }\n"
           "});",
           "C18-VIEW")
# Zoom buttons: narrow cap 3.0 (desktop 2.2 unchanged); reset
# returns to the width's default view (desktop {0,0,1} unchanged).
patch_once("view.k=Math.min(2.2,view.k*1.2)",
           "view.k=Math.min(maxZoom(),view.k*1.2)", "C18-ZOOM-CAP")
patch_once("view={x:0,y:0,k:1}",
           "view=defaultView()", "C18-ZOOM-RESET")
# Scroll pass-through state: while zoomed beyond the default the
# stage locks touch scrolling (CSS .graph-zoomed); at default zoom
# vertical page scroll passes through (touch-action:pan-y).
patch_once('  g.setAttribute("transform","translate("+view.x+","+view.y+") scale("+view.k+")");',
           '  g.setAttribute("transform","translate("+view.x+","+view.y+") scale("+view.k+")");\n'
           "  document.getElementById('graph-stage').classList.toggle('graph-zoomed', view.k > defaultView().k + 0.01);",
           "C18-ZOOMED-CLASS")
# Invisible tap targets: theorem cores render ~15px across at 390px
# default zoom (concept cores ~9px) — well under the ~44px touch
# guideline. A transparent r=34 (theorem) / r=26 (concept) circle
# makes the whole node area tappable; it paints nothing.
patch_once('    var c=document.createElementNS(NS,"circle");\n'
           '    c.setAttribute("r",isTheorem?19:11); c.setAttribute("class","core"); grp.appendChild(c);',
           '    var hit=document.createElementNS(NS,"circle");\n'
           '    hit.setAttribute("r",isTheorem?34:26); hit.setAttribute("class","hit"); grp.appendChild(hit);\n'
           '    var c=document.createElementNS(NS,"circle");\n'
           '    c.setAttribute("r",isTheorem?19:11); c.setAttribute("class","core"); grp.appendChild(c);',
           "C18-HIT-CIRCLE")
# Pan: 1:1 tracking (divide the client delta by the CTM scale —
# the old code added client px straight into viewBox units, so at
# 390px the graph moved at ~0.39x finger speed; moveNodeDrag
# already divided, the pan now matches). Touch: two-finger pinch
# about the midpoint; one-finger pan locks page scroll only while
# zoomed (at default zoom the CSS pan-y lets the page scroll).
patch_once("  var stage=document.getElementById('graph-stage'), drag=null;",
           "  var stage=document.getElementById('graph-stage'), drag=null, pinch=null;\n"
           "  function midPt(e){ return {x:(e.touches[0].clientX+e.touches[1].clientX)/2, y:(e.touches[0].clientY+e.touches[1].clientY)/2}; }\n"
           "  function pinchDist(e){ var dx=e.touches[0].clientX-e.touches[1].clientX, dy=e.touches[0].clientY-e.touches[1].clientY; return Math.sqrt(dx*dx+dy*dy); }\n"
           "  function startPinch(e){ var mp=midPt(e); pinch={d0:pinchDist(e), k0:view.k, v0:{x:view.x,y:view.y}, u0:svgPoint(mp.x,mp.y)}; drag=null; }",
           "C18-PINCH-STATE")
patch_once("  stage.addEventListener('touchstart',function(e){ drag={s:pt(e),v:{x:view.x,y:view.y}}; stage._downPt=pt(e); },{passive:true});",
           "  stage.addEventListener('touchstart',function(e){ if(e.touches && e.touches.length===2){ startPinch(e); return; } drag={s:pt(e),v:{x:view.x,y:view.y}}; stage._downPt=pt(e); },{passive:true});",
           "C18-PINCH-START")
patch_once("  window.addEventListener('mousemove',function(e){ if(!drag) return; var p=pt(e); view.x=drag.v.x+(p.x-drag.s.x); view.y=drag.v.y+(p.y-drag.s.y); renderGraph(); });",
           "  window.addEventListener('mousemove',function(e){ if(!drag) return; var p=pt(e), s=ctmScale(); view.x=drag.v.x+(p.x-drag.s.x)/s; view.y=drag.v.y+(p.y-drag.s.y)/s; renderGraph(); });",
           "C18-PAN-1TO1-MOUSE")
patch_once("  window.addEventListener('touchmove',function(e){ if(!drag) return; var p=pt(e); view.x=drag.v.x+(p.x-drag.s.x); view.y=drag.v.y+(p.y-drag.s.y); renderGraph(); },{passive:true});",
           "  window.addEventListener('touchmove',function(e){\n"
           "    if (pinch && e.touches && e.touches.length===2){\n"
           "      e.preventDefault();\n"
           "      var mp=midPt(e), u=svgPoint(mp.x,mp.y);\n"
           "      view = pinchView(pinch.v0, pinch.k0, pinch.u0, u, pinchDist(e)/pinch.d0, 0.5, maxZoom());\n"
           "      renderGraph(); return;\n"
           "    }\n"
           "    if(!drag) return;\n"
           "    if (view.k > defaultView().k + 0.01) e.preventDefault();\n"
           "    var p=pt(e), s=ctmScale(); view.x=drag.v.x+(p.x-drag.s.x)/s; view.y=drag.v.y+(p.y-drag.s.y)/s; renderGraph();\n"
           "  },{passive:false});",
           "C18-PINCH-MOVE")
patch_once("  window.addEventListener('touchend',function(e){ if(drag && stage._downPt && e.changedTouches && e.changedTouches[0]){ var dx=e.changedTouches[0].clientX-stage._downPt.x, dy=e.changedTouches[0].clientY-stage._downPt.y; if(dx*dx+dy*dy>25) svg._panned=true; } drag=null; });",
           "  window.addEventListener('touchend',function(e){\n"
           "    if (pinch){\n"
           "      if (e.touches && e.touches.length===1){ pinch=null; drag={s:pt(e),v:{x:view.x,y:view.y}}; stage._downPt=pt(e); return; }\n"
           "      pinch=null; drag=null; return;\n"
           "    }\n"
           "    if(drag && stage._downPt && e.changedTouches && e.changedTouches[0]){ var dx=e.changedTouches[0].clientX-stage._downPt.x, dy=e.changedTouches[0].clientY-stage._downPt.y; if(dx*dx+dy*dy>25) svg._panned=true; } drag=null;\n"
           "  });\n"
           "  window.addEventListener('touchcancel',function(){ pinch=null; drag=null; });",
           "C18-PINCH-END")
# Hover preview: pure clamped placement (see (a) above).
patch_once("function showNodePreview(id, grp){",
           "/* Hover-preview placement (pure, Cycle 18): prefer right of\n"
           "   the node, flip to its left when the card would overflow the\n"
           "   stage's right edge, then clamp fully inside the stage on\n"
           "   both axes. r/st are {left, top, width, height} rects (node\n"
           "   group / stage); cw/ch the card's measured size. Returns\n"
           "   {left, top} in stage coordinates. */\n"
           "function previewPlacement(r, st, cw, ch){\n"
           "  var margin = 8, gap = 14;\n"
           "  var left = r.left - st.left + r.width + gap;\n"
           "  if (left + cw > st.width - margin) left = r.left - st.left - cw - gap;\n"
           "  if (left < margin) left = margin;\n"
           "  if (left + cw > st.width - margin) left = Math.max(margin, st.width - margin - cw);\n"
           "  var top = r.top - st.top - 8;\n"
           "  if (top + ch > st.height - margin) top = st.height - margin - ch;\n"
           "  if (top < margin) top = margin;\n"
           "  return {left: left, top: top};\n"
           "}\n"
           "function showNodePreview(id, grp){",
           "C18-PREVIEW-PLACEMENT")
patch_once("  var r = grp.getBoundingClientRect();\n"
           "  var st = document.getElementById('graph-stage').getBoundingClientRect();\n"
           "  var left = r.left - st.left + 24, top = r.top - st.top - 8;\n"
           "  if (left + 280 > st.width) left = r.left - st.left - 280 - 24;\n"
           "  if (top + 130 > st.height) top = st.height - 130;\n"
           "  if (top < 0) top = 0;\n"
           "  el.style.left = left + 'px'; el.style.top = top + 'px';\n"
           "  el.classList.remove('hidden');",
           "  var r = grp.getBoundingClientRect();\n"
           "  var st = document.getElementById('graph-stage').getBoundingClientRect();\n"
           "  /* Cycle 18: shrink the card to fit a narrow stage, measure\n"
           "     its real rendered size, then clamp it fully inside the\n"
           "     stage (the old flip-without-clamp ran off the left edge\n"
           "     at narrow widths — v16 live check). */\n"
           "  el.style.width = Math.min(280, Math.max(160, st.width - 16)) + 'px';\n"
           "  el.classList.remove('hidden');\n"
           "  var pl = previewPlacement(r, st, el.offsetWidth, el.offsetHeight);\n"
           "  el.style.left = pl.left + 'px'; el.style.top = pl.top + 'px';",
           "C18-PREVIEW-CLAMP")
# Node tap at narrow widths: scroll the stacked detail panel into
# view so the tap's result is visible without hunting.
patch_once("  highlightId = (highlightId === id) ? null : id;\n"
           "  hideEdgeInfo();\n"
           "  selectProof(id);",
           "  highlightId = (highlightId === id) ? null : id;\n"
           "  hideEdgeInfo();\n"
           "  selectProof(id);\n"
           "  /* Cycle 18 (MN-BL-17): at narrow widths the detail panel\n"
           "     stacks below the graph, so a tap's result can sit\n"
           "     off-screen — scroll it into view. Desktop (panel beside\n"
           "     the graph) is untouched. */\n"
           "  if (narrowGraph()){\n"
           "    var panel = document.getElementById('node-panel');\n"
           "    if (panel && panel.scrollIntoView) panel.scrollIntoView({behavior:'smooth', block:'nearest'});\n"
           "  }",
           "C18-PANEL-SCROLL")

# ---- 17. Cycle 18b: narrow portrait re-layout (MN-BL-17 follow-up) ----
# The 390px inspection of the Cycle 18 build found the centred
# initial zoom (k=1.95) crops the graph: 11 of 15 nodes start
# off-screen at 390px (including both Cycle 17 theorems) and the
# ~201px graph band letterboxes inside the fixed 520px stage.
# Step 17 gives the narrow breakpoint its own portrait layout:
#   * positions + viewBox computed by model/narrow_layout.py from
#     the model (columns by field, rows by (level, model order),
#     concepts packed first-fit into a top band; a field outside
#     the column map falls to the shorter column, so Wave 2
#     theorems land by rule, not by a hand-maintained copy);
#   * NARROW_EDGE_POS tuned by cycle18b-work/
#     search_narrow_edge_pos.py to zero hard violations under R16
#     char widths AND PIL DejaVu at rounded-up narrow sizes;
#   * the stage aspect-ratio is emitted from the same viewBox
#     numbers, so the stage matches the viewBox at every narrow
#     width (no letterbox, no crop);
#   * layoutFor()/graphLayout() select the layout; nodePos,
#     renderGraph (viewBox + edge labels), svgPointFromRect and
#     the node drag all read the active layout. Desktop keeps
#     {0,0,1}, POS/CONCEPTS and the emitted edge positions —
#     byte-identical behaviour above 860px.
# The build fails loudly if the narrow node geometry has any hard
# violation (a future title too wide for its column stops the
# build instead of shipping a clipped phone graph).
sys.path.insert(0, str(_HERE))
import narrow_layout as _NL
_narrow = _NL.compute_narrow_layout(m, short)
_narrow_bad = _NL.verify_node_geometry(m, _narrow, short)
assert not _narrow_bad, "NARROW LAYOUT FAIL: " + "; ".join(_narrow_bad)
# Tuned by cycle18b-work/search_narrow_edge_pos.py (coordinate
# descent; zero hard violations under R16 + PIL metrics; see
# cycle-18-log.md §14). Keyed by (from, to) in emitted direction,
# like EDGE_POS; an untuned future edge falls back to (0.5,0,-10)
# in the renderer and R16 catches a bad fallback on admission.
NARROW_EDGE_POS = {
    ('c-prime', 'primes'): (0.02, 0, -25),  # MN-DEP-000001 'depends on'
    ('c-div', 'primes'): (0.5, 0, -10),  # MN-DEP-000002 'uses'
    ('c-div', 'sqrt2'): (0.555, -3, -10),  # MN-DEP-000003 'uses'
    ('c-contra', 'sqrt2'): (0.98, -80, 21),  # MN-DEP-000004 'proved by'
    ('c-contra', 'primes'): (0.77, -100, 51),  # MN-DEP-000005 'modern uses'
    ('c-induct', 'sum'): (0.02, 0, -31),  # MN-DEP-000006 'proved by'
    ('c-right', 'pythagoras'): (0.03, -5, -26),  # MN-DEP-000007 'depends on'
    ('sqrt2', 'pythagoras'): (0.64, 0, -10),  # MN-DEP-000008 'depends on'
    ('c-prime', 'fta'): (0.2, -60, -20),  # MN-DEP-000009 'depends on'
    ('c-div', 'fta'): (0.95, 16, -10),  # MN-DEP-000010 'uses'
    ('sqrt2', 'fta'): (0.85, -80, -10),  # MN-DEP-000011 'depends on'
    ('fta', 'euclid-lemma'): (0.945, -68, 34),  # MN-DEP-000012 'depends on'
    ('euclid-lemma', 'bezout'): (0.885, -55, 41),  # MN-DEP-000013 'proved by'
    ('c-div', 'bezout'): (0.13, 27, -12),  # MN-DEP-000014 'uses'
    ('fermat', 'euclid-lemma'): (0.1, -51, -9),  # MN-DEP-000015 'proved by'
    ('c-prime', 'fermat'): (0.235, -45, -7),  # MN-DEP-000016 'depends on'
    ('c-div', 'fermat'): (0.445, 16, -11),  # MN-DEP-000017 'uses'
    ('c-right', 'angle-sum'): (0.9, -3, -4),  # MN-DEP-000018 'uses'
    ('c-induct', 'geom-sum'): (0.965, 0, -10),  # MN-DEP-000019 'proved by'
}
# Narrow label abbreviations (narrow_layout.NARROW_LABEL_OVERRIDES),
# keyed by emitted edge direction like NARROW_EDGE_POS.
_narrow_labels = {}
for _d in m["dependencies"]:
    if _d["id"] in _NL.NARROW_LABEL_OVERRIDES:
        _f = LEGACY.get(_d["from_id"], _d["from_id"])
        _t = LEGACY.get(_d["to_id"], _d["to_id"])
        if _d["from_kind"] == "theorem" and _d["to_kind"] == "concept":
            _f, _t = _t, _f
        _narrow_labels[f"{_f}->{_t}"] = _NL.NARROW_LABEL_OVERRIDES[_d["id"]]
_narrow_js = (
    "/* Cycle 18b (MN-BL-17): narrow portrait layout data, computed\n"
    "   by model/narrow_layout.py from the model (columns by field,\n"
    "   rows by level + model order, concepts packed into a top\n"
    "   band). Under the 860px breakpoint the graph uses this\n"
    "   viewBox + positions so every node is visible at load on a\n"
    "   phone; desktop keeps POS/CONCEPTS and the 900x520 viewBox.\n"
    "   NARROW_EDGE_LABEL carries narrow-only label abbreviations\n"
    "   (full labels stay on desktop). */\n"
    "var NARROW_VIEWBOX = " + json.dumps(
        {"w": _narrow["vb_w"], "h": _narrow["vb_h"]}) + ";\n"
    "var NARROW_POS = " + json.dumps(_narrow["pos"],
                                     ensure_ascii=False) + ";\n"
    "var NARROW_EDGE_POS = " + json.dumps(
        {f"{k[0]}->{k[1]}": list(v)
         for k, v in NARROW_EDGE_POS.items()},
        ensure_ascii=False) + ";\n"
    "var NARROW_EDGE_LABEL = " + json.dumps(_narrow_labels,
                                            ensure_ascii=False) + ";\n"
)
patch_once("var svg = document.getElementById('graph-svg');",
           _narrow_js + "var svg = document.getElementById('graph-svg');",
           "C18B-DATA")
# Layout selection + nodePos consults the active layout. Desktop
# (L.pos null) falls through to the exact old CONCEPTS/POS logic.
patch_once("function nodePos(id){\n"
           "  for (var i=0;i<CONCEPTS.length;i++) if (CONCEPTS[i].id===id) return CONCEPTS[i];\n"
           "  return POS[id];\n"
           "}",
           "/* Cycle 18b: layout selection (pure). Desktop keeps the\n"
           "   900x520 viewBox, POS/CONCEPTS positions and the emitted\n"
           "   edge-label positions (e[3..5]); narrow switches to the\n"
           "   portrait viewBox, NARROW_POS and NARROW_EDGE_POS so\n"
           "   every node is visible at load on a phone. */\n"
           "function layoutFor(narrow){\n"
           "  if (narrow) return {vbW: NARROW_VIEWBOX.w, vbH: NARROW_VIEWBOX.h, pos: NARROW_POS, edgePos: NARROW_EDGE_POS};\n"
           "  return {vbW: 900, vbH: 520, pos: null, edgePos: null};\n"
           "}\n"
           "function graphLayout(){ return layoutFor(narrowGraph()); }\n"
           "function nodePos(id){\n"
           "  var L = graphLayout();\n"
           "  if (L.pos && L.pos[id]) return L.pos[id];\n"
           "  for (var i=0;i<CONCEPTS.length;i++) if (CONCEPTS[i].id===id) return CONCEPTS[i];\n"
           "  return POS[id];\n"
           "}",
           "C18B-LAYOUT")
# Default view: fit-all on both layouts (the Cycle 18 centred
# k=1.95 crop is gone; the narrow viewBox fits the stage exactly).
patch_once("/* Cycle 18 (MN-BL-17): narrow-width graph defaults. At 390px the\n"
           "   900-unit viewBox renders at ~0.39x, so 12.5px node titles land\n"
           "   at ~5px — present but unreadable. Under the 860px breakpoint\n"
           "   the CSS raises label sizes (15/12/13px) and the initial view\n"
           "   starts zoomed to k=1.95 about the graph centre, so titles\n"
           "   render at ~11px without zooming. Desktop keeps {0,0,1}. */",
           "/* Cycle 18b (MN-BL-17): narrow-width graph defaults. The\n"
           "   portrait layout (NARROW_POS above) fits its whole\n"
           "   viewBox at k=1 with titles rendering >=11px at 390px,\n"
           "   so both layouts start fit-all at {0,0,1}; zoom, pinch\n"
           "   and pan work from there. */",
           "C18B-VIEW-COMMENT")
patch_once("function defaultView(){\n"
           "  if (!narrowGraph()) return {x:0, y:0, k:1};\n"
           "  var k = 1.95;\n"
           "  return {x: 450*(1-k), y: 260*(1-k), k: k};\n"
           "}",
           "function defaultView(){\n"
           "  /* Fit-all on both layouts: desktop 900x520, narrow the\n"
           "     portrait viewBox (the stage aspect-ratio matches it,\n"
           "     so nothing is cropped or letterboxed). */\n"
           "  return {x:0, y:0, k:1};\n"
           "}",
           "C18B-DEFAULTVIEW")
# Client->viewBox mapping reads the active viewBox dimensions
# (the pure helper keeps its 900x520 default for the desktop
# contract; svgPoint passes the active layout's dimensions).
patch_once("function svgPointFromRect(rect, cx, cy){\n"
           "  var s = Math.min(rect.width/900, rect.height/520);\n"
           "  var ox = (rect.width - 900*s)/2, oy = (rect.height - 520*s)/2;\n"
           "  return {x: (cx - rect.left - ox)/s, y: (cy - rect.top - oy)/s};\n"
           "}",
           "function svgPointFromRect(rect, cx, cy, vb){\n"
           "  var W = vb ? vb.w : 900, H = vb ? vb.h : 520;\n"
           "  var s = Math.min(rect.width/W, rect.height/H);\n"
           "  var ox = (rect.width - W*s)/2, oy = (rect.height - H*s)/2;\n"
           "  return {x: (cx - rect.left - ox)/s, y: (cy - rect.top - oy)/s};\n"
           "}",
           "C18B-SVGPOINT-RECT")
patch_once("  return svgPointFromRect(svg.getBoundingClientRect(), cx, cy);",
           "  var L = graphLayout();\n"
           "  return svgPointFromRect(svg.getBoundingClientRect(), cx, cy, {w: L.vbW, h: L.vbH});",
           "C18B-SVGPOINT")
# renderGraph: set the viewBox from the active layout and place
# edge labels from the layout's edge positions.
patch_once("function renderGraph(){\n"
           "  svg.innerHTML = \"\";",
           "function renderGraph(){\n"
           "  var L = graphLayout();\n"
           "  svg.setAttribute(\"viewBox\", \"0 0 \" + L.vbW + \" \" + L.vbH);\n"
           "  svg.innerHTML = \"\";",
           "C18B-RENDER-VIEWBOX")
patch_once("    var t=document.createElementNS(NS,\"text\");\n"
           "    var frac=(typeof e[3]===\"number\")?e[3]:0.5, ox=e[4]||0, oy=(typeof e[5]===\"number\")?e[5]:-6;",
           "    var t=document.createElementNS(NS,\"text\");\n"
           "    var ep = L.edgePos ? (L.edgePos[e[0]+\"->\"+e[1]] || [0.5,0,-10]) : [e[3],e[4],e[5]];\n"
           "    var frac=(typeof ep[0]===\"number\")?ep[0]:0.5, ox=ep[1]||0, oy=(typeof ep[2]===\"number\")?ep[2]:-6;",
           "C18B-RENDER-EDGEPOS")
# Narrow label abbreviations: the portrait layout cannot place the
# 201-unit "modern telling uses" label anywhere near its line
# (search-proven), so narrow draws the shorthand from
# NARROW_EDGE_LABEL; desktop keeps the full e[2] text.
patch_once("    t.textContent=e[2]; g.appendChild(t);",
           "    t.textContent = (L.edgePos && NARROW_EDGE_LABEL[e[0]+\"->\"+e[1]]) || e[2]; g.appendChild(t);",
           "C18B-RENDER-LABEL")
# Node drag: read/write the active layout's positions, clamp to
# the active viewBox (desktop: POS, [20,880]x[20,500] — identical
# to the old hardcoded bounds).
patch_once("  var pt0 = POS[id]; if (!pt0) return;",
           "  var pt0 = nodePos(id); if (!pt0) return;",
           "C18B-DRAG-READ")
patch_once("  /* client px -> graph units: the svg scales 900 viewBox units across\n"
           "     its displayed width, and the inner <g> adds the zoom factor. */\n"
           "  var ctm = svg.getScreenCTM(), scale = 0;\n"
           "  if (ctm && ctm.a) scale = ctm.a * view.k;\n"
           "  if (!scale){\n"
           "    var r = svg.getBoundingClientRect();\n"
           "    if (r.width) scale = (r.width / 900) * view.k;\n"
           "  }\n"
           "  if (!scale) return;\n"
           "  var nx = Math.max(20, Math.min(880, dragState.origX + dx / scale));\n"
           "  var ny = Math.max(20, Math.min(500, dragState.origY + dy / scale));\n"
           "  POS[dragState.id] = {x: Math.round(nx), y: Math.round(ny)};",
           "  /* client px -> graph units: the svg scales the active\n"
           "     viewBox units across its displayed width, and the\n"
           "     inner <g> adds the zoom factor. */\n"
           "  var ctm = svg.getScreenCTM(), scale = 0;\n"
           "  if (ctm && ctm.a) scale = ctm.a * view.k;\n"
           "  if (!scale){\n"
           "    var r = svg.getBoundingClientRect();\n"
           "    if (r.width) scale = (r.width / graphLayout().vbW) * view.k;\n"
           "  }\n"
           "  if (!scale) return;\n"
           "  var L = graphLayout();\n"
           "  var nx = Math.max(20, Math.min(L.vbW - 20, dragState.origX + dx / scale));\n"
           "  var ny = Math.max(20, Math.min(L.vbH - 20, dragState.origY + dy / scale));\n"
           "  (L.pos || POS)[dragState.id] = {x: Math.round(nx), y: Math.round(ny)};",
           "C18B-DRAG-WRITE")
# CSS: narrow label sizes for the portrait scale (titles render
# 18 x 348/560 = 11.19px at 390px; subs/edge 16.5 -> 10.25px)
# and a stage aspect-ratio matching the narrow viewBox (emitted
# from the same numbers, so the stage can never letterbox the
# portrait graph inside the old fixed 520px height).
patch_once("  @media (max-width:860px){\n"
           "    .node text{font-size:15px}\n"
           "    .node .sub{font-size:12px}\n"
           "    .edge-label{font-size:13px}\n"
           "    .graph-stage{touch-action:pan-y}",
           "  @media (max-width:860px){\n"
           "    .node text{font-size:18px}\n"
           "    .node .sub{font-size:16.5px}\n"
           "    .edge-label{font-size:16.5px}\n"
           f"    .graph-stage{{height:auto;aspect-ratio:{_narrow['vb_w']}/{_narrow['vb_h']};max-height:92vh}}\n"
           "    .graph-stage{touch-action:pan-y}",
           "C18B-CSS")

open(_HERE / (OUT + ".tmp"), "w").write(html)
print(f"WROTE {OUT}.tmp ({len(html.encode('utf-8'))} bytes; {len(html)} chars)")
print("Checks:")
print("  MN ids present:", sum(1 for t in m['theorems'] if t['id'] in html), f"/ {len(m['theorems'])}")
print("  theorem->theorem edge present:", '["sqrt2","pythagoras","depends on"' in html)
print("  'NQE' mentions:", html.count("NQE"), "| 'Theorem 8.7' mentions:", html.count("Theorem 8.7"))
print("  back-nav fix present:", "detailOrigin" in html and "Back to Graph" in html)
print("  detailOrigin occurrences:", html.count("detailOrigin"))

# ---- 13. Generated-HTML test suite (MN-BL-02, Cycle 4) ----
# A generator regression in the HTML users actually see must fail the
# build, not ship silently. Run test_prototype.py on the just-written
# TEMP output; only on PASS is it moved into place as the shipped
# output. A failure leaves the previous shipped output untouched and
# removes the broken temp file — a broken build never sits on disk
# as if shipped. (CI / pre-commit wiring is a future item, MN-BL-13,
# not claimed done.)
import subprocess as _subprocess
# Cycle 12: run the suite from this file's directory, so the
# generator works from ANY working directory (CI runs it from the
# repo root, where a bare "test_prototype.py" would not resolve).
_suite = _subprocess.run([sys.executable, "test_prototype.py", OUT + ".tmp"],
                         capture_output=True, text=True, cwd=str(_HERE))
print(_suite.stdout, end="")
if _suite.returncode != 0:
    print(_suite.stderr, end="", file=sys.stderr)
    try:
        os.remove(_HERE / (OUT + ".tmp"))
    except OSError:
        pass
    print("GENERATOR FAIL: generated-HTML test suite (MN-BL-02) failed — broken output NOT shipped; previous output untouched.")
    sys.exit(1)
os.replace(_HERE / (OUT + ".tmp"), _HERE / OUT)
print(f"SHIPPED {OUT}")
print("Generated-HTML test suite (MN-BL-02) PASS on generated output.")

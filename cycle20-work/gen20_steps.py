# ==== Cycle 20 generator steps — splice into build_prototype.py ====
# PART 1: module-level, after `m = json.load(...)` and before
# proof_js. Computes six-layer stats, REFUSES the build if any
# theorem is NOT_ESTABLISHED (Gemini Part 2(a) gate), loads the
# comp-checks run with SHA verification, derives foundational
# depths and View-in-Lean URLs.

# ---- Cycle 20: six-layer evidence model (Gemini audit Part 2(a)) ----
import evidence_layers as _el

_COMP_RUN = json.loads((_HERE / "comp-checks-run.json")
                       .read_text(encoding="utf-8"))
_COMP_SCRIPT_SHA = hashlib.sha256(
    (_HERE / "run_comp_checks.py").read_bytes()).hexdigest()
assert _COMP_RUN.get("script_sha256") == _COMP_SCRIPT_SHA, (
    "comp-checks-run.json is stale: its script_sha256 does not "
    "match model/run_comp_checks.py — re-run the checks")
_STATS = _el.compute_all(m, _COMP_RUN)
_not_est = [tid for tid, s in _STATS.items()
            if s["gate"] == "NOT_ESTABLISHED"]
assert not _not_est, (
    "ESTABLISHED GATE REFUSAL (Cycle 20): theorem(s) "
    + ", ".join(_not_est)
    + " fail the L1+L2+L3 gate and must not render as "
      "Established. Fix the record or withdraw the theorem; "
      "the build refuses to ship it.")
_MEAN_DEPTH = sum(s["depth"] for s in _STATS.values()) / len(_STATS)
_MEAN_STRENGTH = _el._round_half_up(
    sum(s["strength"] for s in _STATS.values()) / len(_STATS))
_EST_COUNT = sum(1 for s in _STATS.values()
                 if s["gate"] == "ESTABLISHED")
_CHALLENGED = sum(1 for s in _STATS.values()
                  if s["gate"] == "UNDER_CHALLENGE")

# Foundational depth: longest prerequisite chain (concepts = 0).
_DEPTHS = {}
def _fdepth(tid):
    if tid in _DEPTHS:
        return _DEPTHS[tid]
    _DEPTHS[tid] = 1  # cycle guard; T13f forbids cycles anyway
    prereqs = [d["to_id"] for d in m["dependencies"]
               if d["from_id"] == tid and d["to_kind"] == "theorem"]
    _DEPTHS[tid] = 1 + max((_fdepth(p) for p in prereqs),
                           default=0)
    return _DEPTHS[tid]
for _t in m["theorems"]:
    _fdepth(_t["id"])

_MATHLIB_REV = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
def _github_url(f):
    return ("https://github.com/leanprover-community/mathlib4/"
            f"blob/{_MATHLIB_REV}/{f['mathlib_file']}"
            f"#L{f['mathlib_line']}")
def _docs_url(f):
    _p = f["mathlib_file"][:-5].replace("/", ".")
    return ("https://leanprover-community.github.io/mathlib4_docs/"
            f"{_p}.html#{f['mathlib_declaration']}")

# Pilot L3 corrections (WS-C verified against fc4f59e; Gemini's
# sqrt2 multiplicity claim was false — see cycle-20-log).
_PILOT_L3 = {
    "sqrt2": ("<code>irrational_sqrt_two</code> "
              "(Mathlib/NumberTheory/Real/Irrational.lean:139) is "
              "proved via <code>Nat.prime_two.irrational_sqrt</code> "
              "→ <code>irrational_sqrt_natCast_iff</code>: a "
              "natural number's square root is irrational iff the "
              "number is not a square, and 2 is not a square. "
              "(Mathlib also has the more general "
              "<code>irrational_sqrt_of_multiplicity_odd</code> at "
              ":91 — the valuation route of Level 2 — but that is "
              "not the proof of <code>irrational_sqrt_two</code> "
              "itself.)"),
    "fta": ("The Mathlib statement has no <code>n ≠ 0</code> "
            "hypothesis — a list of primes has positive product "
            "(the empty list has product 1), so it is implied. "
            "Uniqueness is stated as list permutation "
            "(<code>l ~ Nat.primeFactorsList n</code>), because "
            "the canonical factorisation is the sorted list "
            "(<code>primeFactorsList_sorted</code>, Factors.lean:110)."),
}
_PILOT_L3_MISC = {
    "sqrt2": ("<code>Irrational</code> is a proposition about a "
              "real number (x ∉ range of the rationals, "
              "Irrational.lean:34), not a separate type of "
              "number."),
    "fta": ("Expecting literal list equality "
            "(<code>l = n.primeFactorsList</code>): an unsorted "
            "factorisation refutes it — permutation is the "
            "correct uniqueness statement."),
}

def _derive_levels(t, main, fml):
    """Levels 0-4 for the page: 0-2 from the model record
    (WS-C authored/templated), 3-4 derived from the formal
    record (never hand-authored)."""
    out = {}
    for k in ("0", "1", "2"):
        lv = (t.get("levels") or {}).get(k)
        if lv:
            out[k] = lv
    if fml is not None:
        axioms = fml.get("axioms_used") or []
        ax_text = (", ".join(f"<code>{a}</code>" for a in axioms)
                   if axioms else
                   "<strong>none — zero-axiom (constructive)</strong>")
        l3_steps = [
            {"title": "The statement in Lean's terms",
             "body": f"<span class=\"math\">{_esc(t['formal_statement'])}</span>",
             "why": "The formal statement is what the machine "
                    "actually checks — compare it with the plain "
                    "English statement to see the formalisation "
                    "bridge."},
            {"title": "The Mathlib declaration",
             "body": (f"<code>{fml['mathlib_declaration']}</code> "
                      f"at {fml['mathlib_file']}:{fml['mathlib_line']} "
                      f"(Mathlib v4.36.0, rev {_MATHLIB_REV[:8]}…). "
                      "The View-in-Lean links in the Formal tab "
                      "open the pinned source and the "
                      "documentation."),
             "why": "MATHNET does not re-prove Mathlib's theorems; "
                    "it verifies that this declaration says what "
                    "the record claims and type-checks."},
        ]
        pilot = _PILOT_L3.get(t["legacy_id"])
        if pilot:
            l3_steps.append(
                {"title": "How Mathlib actually proves it",
                 "body": pilot,
                 "why": "Checked against the pinned Mathlib "
                        "source for this cycle — the record "
                        "describes the real proof route, not a "
                        "plausible one."})
        l3_steps.append(
            {"title": "The axioms it rests on",
             "body": f"Axioms used: {ax_text}. No <code>sorry</code>, "
                     "no custom axioms. Type-checked locally "
                     "against Mathlib v4.36.0 pre-built .olean "
                     "cache, upstream proofs not recompiled from "
                     "source.",
             "why": "The axiom list is the fine print of the "
                    "verification: standard axioms only, or the "
                    "record would say so."})
        out["3"] = {
            "objectives": [
                "State the theorem in Lean's exact terms",
                "Locate the Mathlib declaration and read its "
                "axiom footprint",
            ],
            "steps": l3_steps,
            "misconceptions": _PILOT_L3_MISC.get(
                t["legacy_id"],
                "A Lean proof checks the formal statement, not "
                "the English one — the bridge between them is "
                "the formalisation, which is why MATHNET shows "
                "both side by side."),
            "provenance": "derived-from-formal-record",
        }
        latest = m["verification_runs"][-1]
        out["4"] = {
            "objectives": [
                "Read the Lean code that carries the verification",
                "Reproduce the check from the repository",
            ],
            "steps": [
                {"title": "The Lean code",
                 "body": f"<pre class=\"lvl-code\">{_esc(fml['lean_source'])}</pre>",
                 "why": "This is the exact code the pipeline "
                        "type-checked — nothing is paraphrased."},
                {"title": "The axiom check",
                 "body": (f"<code>#print axioms "
                          f"{fml['mathlib_declaration']}</code> "
                          f"reports: {ax_text}."),
                 "why": "If a hidden assumption crept in, it "
                        "would show up here."},
                {"title": "Run it yourself",
                 "body": ("The example lives in "
                          "<code>lean-test/leantest/"
                          "VerifyClassics.lean</code> in the "
                          "MATHNET repository; "
                          "<code>lean-test/verify_pipeline.py</code> "
                          "type-checks it against Mathlib v4.36.0 "
                          f"and records the run. Latest recorded "
                          f"run: {latest['id']}, "
                          f"{latest.get('timestamp', '')}."),
                 "why": "Verification you cannot re-run is a "
                        "claim, not a check."},
            ],
            "misconceptions": "",
            "provenance": "derived-from-formal-record",
        }
    return out

def _esc(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;"))

# PART 2: inside proof_js, after `formal = {...}` — extend the
# formal dict and the obj dict. Replace the formal block with:

    formal = None
    if _fml is not None:
        formal = {"leanSource": _fml["lean_source"],
                  "declaration": _fml["mathlib_declaration"],
                  "file": _fml["mathlib_file"],
                  "line": _fml["mathlib_line"],
                  "axioms": _fml.get("axioms_used") or [],
                  "githubUrl": _github_url(_fml),
                  "docsUrl": _docs_url(_fml)}
    # Cycle 20: six-layer evidence + journey + computation.
    _st = _STATS[t["id"]]
    _layers_js = {}
    for _k in ("L1", "L2", "L3", "L4", "L5", "L6"):
        _L = _st["layers"][_k]
        _entry = {"status": _L["status"], "note": _L["note"]}
        if _k == "L1":
            _entry["parties"] = _L["parties"]
            _entry["peerReviewed"] = _L["peer_reviewed"]
        if _k == "L6":
            _entry["reviews"] = _L["reviews"]
            _entry["challenges"] = _L["challenges"]
        _layers_js[_k] = _entry
    _gate_reason = ""
    if _st["gate"] == "NOT_ESTABLISHED":
        _missing = [k for k in ("L1", "L2", "L3")
                    if _st["layers"][k]["status"] != "present"]
        _gate_reason = "missing " + ", ".join(_missing)
    _badges = list(t["badges"])
    _badge_labels = list(t["badgeLabels"])
    if _st["gate"] == "UNDER_CHALLENGE":
        _badges = ["challenge"] + _badges[1:]
        _badge_labels = ["Under challenge"] + _badge_labels[1:]
    _comp_res = _COMP_RUN["results"].get(t["id"], {})
    _comp_js = {
        "status": _comp_res.get("status", "absent"),
        "summary": _comp_res.get("summary", ""),
        "detail": _comp_res.get("detail", ""),
        "honesty": _comp_res.get("honesty", ""),
        "note": _comp_res.get("note", ""),
        "scriptShaShort": _COMP_SCRIPT_SHA[:12],
        "runUtc": _COMP_RUN.get("generated_utc", ""),
    }
    _vrf_hist = []
    _fml_id = main.get("formalisation")
    for _v in m["verification_runs"]:
        if _v.get("formal_proof_id") == _fml_id:
            _vrf_hist.append({
                "id": _v["id"],
                "result": ("PASS" if _v.get("build_result")
                           == "success" else _v.get("build_result",
                                                     "")),
                "when": (_v.get("timestamp") or "")[:10],
                "duration": (f"{_v['duration_seconds']}s"
                             if _v.get("duration_seconds")
                             else "—"),
            })
    _src_by_id = {s["id"]: s for s in m["sources"]}
    _sources_js = [{
        "id": s, "title": _src_by_id[s]["title"],
        "party": _src_by_id[s]["source_party"],
        "url": _src_by_id[s].get("source_url", ""),
        "peerReviewed": bool(_src_by_id[s].get("peer_reviewed")),
    } for s in t["status_sources"] if s in _src_by_id]
    _widget = {"geom-sum": "geom", "cantor": "cantor",
               "primes": "sieve"}.get(t["legacy_id"])

# ... and in obj: "badges": _badges, "badgeLabels": _badge_labels,
# plus new keys:
#   "techniqueBucket": _el.TECHNIQUE_BUCKETS[t["legacy_id"]],
#   "foundationalDepth": _DEPTHS[t["id"]],
#   "layers": _layers_js, "strength": _st["strength"],
#   "depth": _st["depth"], "gate": _st["gate"],
#   "gateReason": _gate_reason,
#   "levels": _derive_levels(t, main, _fml),
#   "compCheck": _comp_js, "vrfHistory": _vrf_hist,
#   "sources": _sources_js, "widget": _widget,

# PART 3: steps appended before the tmp write (step 21).

# ---- 21. Cycle 20: six-layer app (Gemini audit Part 2) ----
# 21.1 CSS + theme
_c20_css = (_HERE / "cycle20.css").read_text(encoding="utf-8")
patch_once("</style>", _c20_css + "\n</style>", "C20-CSS")
patch_once('<meta name="color-scheme" content="dark" />',
           '<meta name="color-scheme" content="dark light" />\n'
           '<script>(function(){try{var t=localStorage.getItem('
           '"mathnet-theme");if(t!=="light"&&t!=="dark"){'
           't=(window.matchMedia&&window.matchMedia('
           '"(prefers-color-scheme: light)").matches)?"light":'
           '"dark";}document.documentElement.setAttribute('
           '"data-theme",t);}catch(e){}})();</script>',
           "C20-THEME-INIT")

# 21.2 Status bar: six-layer derivation.
_status20 = (
    f'<div class="status-bar"><div class="status-inner">'
    f'<span><b>{_EST_COUNT}</b> Established Proven Results</span>'
    + (f'<span><b>{_CHALLENGED}</b> Under Challenge</span>'
       if _CHALLENGED else '')
    + f'<span><b>0</b> Conjectures</span>'
    f'<span><b>0</b> Open Problems</span>'
    f'<span>Average Evidence Depth: <b>{_MEAN_DEPTH:.1f} of 6 '
    f'layers</b></span>'
    f'<span>Mean Strength: <b>{_MEAN_STRENGTH}/100</b></span>'
    f'<span>Last formal verification: <b>'
    f'{_last_vrf_s}</b></span>'
    f'</div></div>')
html = re.sub(r'<div class="status-bar".*?</div></div>',
              lambda _mm: _status20, html, count=1, flags=re.S)
assert _status20 in html, "C20-STATUS: replacement failed"
# (_last_vrf_text: the Cycle 19 derivation variable — reuse it.)

# 21.3 Universe toolbar + stage + legend + labels section.
_fields_order = []
for _t in m["theorems"]:
    if _t["field"] not in _fields_order:
        _fields_order.append(_t["field"])
_field_opts = "".join(
    f'<option value="{_f}">{_f.replace("&", "&amp;")}</option>'
    for _f in _fields_order)
_buckets_present = []
for _t in m["theorems"]:
    _b = _el.TECHNIQUE_BUCKETS[_t["legacy_id"]]
    if _b not in _buckets_present:
        _buckets_present.append(_b)
_bucket_opts = "".join(f'<option value="{_b}">{_b}</option>'
                       for _b in _buckets_present)
_toolbar20 = (
    '<div class="graph-toolbar">\n'
    '          <span class="graph-search">'
    '<input type="search" id="graph-search" '
    'placeholder="Search theorems, people, ideas…" '
    'aria-label="Search the graph" /></span>\n'
    f'          <select id="filter-field" aria-label="Filter by '
    f'area of maths">\n            <option value="all">All '
    f'areas</option>\n            {_field_opts}\n          </select>\n'
    f'          <select id="filter-technique" aria-label="Filter '
    f'by proof technique">\n            <option value="all">Any '
    f'technique</option>\n            {_bucket_opts}\n          '
    f'</select>\n'
    '          <select id="filter-strength" aria-label="Filter '
    'by evidence strength">\n'
    '            <option value="all">Any evidence strength</option>\n'
    '            <option value="ge60">Strength ≥ 60</option>\n'
    '            <option value="ge75">Strength ≥ 75</option>\n'
    '            <option value="ge90">Strength ≥ 90</option>\n'
    '            <option value="hasl5">Has computational checks '
    '(L5)</option>\n'
    '            <option value="hasl4">Has independent '
    're-verification (L4)</option>\n'
    '          </select>\n'
    '          <select id="filter-formal" aria-label="Filter by '
    'formalisation status">\n'
    '            <option value="all">Any formalisation '
    'status</option>\n'
    '            <option value="lean">Lean verified</option>\n'
    '            <option value="zeroaxiom">Zero-axiom '
    'constructive</option>\n'
    '            <option value="queued">Formalisation '
    'queued</option>\n'
    '          </select>\n'
    '          <select id="filter-depth" aria-label="Filter by '
    'foundational depth">\n'
    '            <option value="all">Any foundational '
    'depth</option>\n'
    '            <option value="d1">Depth 1</option>\n'
    '            <option value="d2">Depth 2</option>\n'
    '            <option value="d3p">Depth 3+</option>\n'
    '          </select>\n'
    '          <button id="zoom-in" aria-label="Zoom in">'
    '+ Zoom</button>\n'
    '          <button id="zoom-out" aria-label="Zoom out">'
    '− Zoom</button>\n'
    '          <button id="zoom-reset">Reset view</button>\n'
    '          <button id="pin-tree" disabled>Pin proof '
    'tree</button>\n'
    '          <span class="graph-count" id="graph-count" '
    'aria-live="polite"></span>\n'
    '        </div>\n        ')
patch_block(r'<div class="graph-toolbar">',
            '<div id="chain-banner"',
            _toolbar20, "C20-TOOLBAR")
patch_once('<svg id="graph-svg" viewBox="0 0 900 520" role="img" '
           'aria-label="Knowledge graph of proven theorems and '
           'the concepts they depend on"></svg>',
           '<canvas id="graph-canvas" role="img" '
           'aria-label="Knowledge graph of proven theorems and '
           'the concepts they depend on"></canvas>\n'
           '          <div id="graph-mirror" class="sr-only" '
           'role="list" aria-label="Graph nodes (keyboard '
           'accessible list)"></div>',
           "C20-STAGE")
patch_once('        <div class="graph-legend">\n'
           '          <span><i style="background:var(--cyan)"></i>'
           'Established proven result</span>\n'
           '          <span><i style="background:var(--silver)">'
           '</i>Supporting idea / definition</span>\n'
           '          <span>Line label = the real relationship'
           '</span>\n        </div>',
           '        <div class="pin-path" id="pin-path"></div>\n'
           '        <div class="graph-legend">\n'
           '          <span><i style="background:var(--cyan)"></i>'
           'Established proven result</span>\n'
           '          <span><i style="background:var(--silver)">'
           '</i>Supporting idea / definition</span>\n'
           '          <span class="legend-cone-prereq">Bright '
           'cone = prerequisites (what it rests on)</span>\n'
           '          <span class="legend-cone-dep">Pale cone = '
           'dependents (what rests on it)</span>\n'
           '          <span>Edge labels appear on hover, when a '
           'chain is highlighted, or when zoomed in</span>\n'
           '        </div>',
           "C20-LEGEND")
patch_block(r'<aside class="side-panel" id="node-panel"',
            '</aside>',
            '<aside class="side-panel" id="node-panel" '
            'aria-live="polite">\n'
            '        <div id="inspector"></div>\n'
            '        <div id="edge-info" class="hidden">'
            '<div class="ei-title" id="ei-title"></div>'
            '<div class="ei-rel" id="ei-rel"></div>'
            '<div class="ei-src" id="ei-src"></div></div>\n'
            '      ',
            "C20-PANEL")
# "How to read the checking labels" — six-layer copy, numbers
# derived from _STATS (R19 recomputes).
_l4_empty = sum(1 for s in _STATS.values()
                if s["layers"]["L4"]["status"] != "present")
_strengths = sorted({s["strength"] for s in _STATS.values()})
_labels20 = (
    '<h3 class="block">How to read the checking labels</h3>\n'
    '    <div class="grid-2">\n'
    '      <div class="prose">\n'
    '        <p><strong>Proved is not one single thing.</strong> '
    'Every result here carries <strong>six separate evidence '
    'layers</strong>, never merged into one green tick: '
    '<strong>L1</strong> a classical proof in the literature '
    '(at least two independent sources), <strong>L2</strong> a '
    'structured modern proof you can read step by step, '
    '<strong>L3</strong> machine verification in Lean, '
    '<strong>L4</strong> independent re-verification by someone '
    'else, <strong>L5</strong> computational checks on concrete '
    'instances, and <strong>L6</strong> an open challenge log '
    'where anyone can dispute the proof. A theorem only glows '
    'as Established when L1, L2 and L3 are all present and no '
    'critical challenge is open.</p>\n'
    '      </div>\n'
    '      <div class="prose">\n'
    f'        <p><strong>The gaps are shown, not hidden.</strong> '
    f'Right now every theorem scores '
    f'{" or ".join(str(s) for s in _strengths)} out of 100, and '
    f'L4 is empty for {_l4_empty} of {len(_STATS)} theorems: '
    f'nobody independent has re-verified this collection yet. '
    f'That is exactly why the subtitle does not yet say “human '
    f'checked” — and why every proof page carries an '
    f'“Offer independent verification” button. AI help is '
    f'scored separately too: discovering, formalising and '
    f'verifying are three different achievements, and MATHNET '
    f'never presents one as another.</p>\n'
    '      </div>\n'
    '    </div>\n'
    '    <div class="ask-box" id="ask-box">\n'
    '      <h3 class="block" style="margin-top:0">Ask MATHNET</h3>\n'
    '      <p class="prose">Answers are computed from the '
    'recorded graph only — no generation, no guessing. Every '
    'answer names the records it came from.</p>\n'
    '      <div class="ask-row">\n'
    '        <input type="text" id="ask-input" '
    'placeholder="e.g. What does the Fundamental Theorem of '
    'Arithmetic depend on?" aria-label="Ask MATHNET a question '
    'about the recorded graph" />\n'
    '        <button class="btn" id="ask-btn">Ask</button>\n'
    '      </div>\n'
    '      <div class="ask-examples">\n'
    '        <button data-ask-example="Explain Cantor\'s '
    'Theorem at level 1">Explain Cantor\'s Theorem at level 1'
    '</button>\n'
    '        <button data-ask-example="Shortest path from '
    'Pythagoras to the Fundamental Theorem of Arithmetic">'
    'Shortest path: Pythagoras → FTA</button>\n'
    '        <button data-ask-example="Which theorems are '
    'most foundational?">Most foundational?</button>\n'
    '        <button data-ask-example="Which theorems have '
    'the weakest evidence?">Weakest evidence?</button>\n'
    '        <button data-ask-example="Which theorems are '
    'zero-axiom?">Zero-axiom proofs?</button>\n'
    '        <button data-ask-example="What are the '
    'highest-value missing theorems?">Highest-value missing '
    'theorems?</button>\n'
    '      </div>\n'
    '      <div class="ask-answer" id="ask-answer" '
    'aria-live="polite"></div>\n'
    '    </div>\n  ')
patch_block(r'<h3 class="block">How to read the checking labels</h3>',
            '</section>',
            _labels20, "C20-LABELS")

# 21.4 Graph JS replacement.
_layout = _graph_layout.compute_layout(m)
_layout_js = json.dumps(_layout, ensure_ascii=False)
_graph_js = (_HERE / "graph_v2.js").read_text(encoding="utf-8")
patch_block(r"/\* =+ GRAPH =+ \*/",
            "/* ================= EXPLORE CARDS ================= */",
            _graph_block(_layout_js, _graph_js) + "\n\n",
            "C20-GRAPH")

# 21.5 Detail replacement + widgets.
_widgets_js = (_HERE / "widgets.js").read_text(encoding="utf-8")
_detail_js = (_HERE / "detail_v20.js").read_text(encoding="utf-8")
patch_block(r"function openDetail\(id, origin\)\{",
            "/* ================= JOURNEY ================= */",
            _widgets_js + "\n" + _detail_js + "\n\n",
            "C20-DETAIL")

# 21.6 Explore card strength line.
patch_once("'<p class=\"meta\">'+p.mnId+' · '+p.source+'<br>Author: '+p.author+' · '+p.when+'</p>'+",
           "'<p class=\"meta\">'+p.mnId+' · '+p.source+'<br>Author: '+p.author+' · '+p.when+'<br>Evidence Strength '+p.strength+'/100 · Layer Depth '+p.depth+' of 6</p>'+",
           "C20-EXPLORE-STRENGTH")

# 21.7 Journey: Level 4 entry + guided paths.
# NOTE: the n=4 LEVELS insertion splices BEFORE step 6 (the
# visit-derivation asserts an entry per pathway level):
_l4copy = json.loads((_HERE / "level4-copy.json")
                     .read_text(encoding="utf-8"))
_l4_entry = (" { n:%d, name:%s, lede:%s,\n"
             "   skills:%s,\n"
             "   scaffold:%s,\n"
             "   visit:%s }" % (
                 _l4copy["n"],
                 json.dumps(_l4copy["name"], ensure_ascii=False),
                 json.dumps(_l4copy["lede"], ensure_ascii=False),
                 json.dumps(_l4copy["skills"],
                            ensure_ascii=False),
                 json.dumps(_l4copy["scaffold"],
                            ensure_ascii=False),
                 json.dumps(_l4copy.get("visit", []),
                            ensure_ascii=False)))
html, _n4 = re.subn(r"(visit:\[[^\]]*\] \})\n\];",
                    lambda _mo: _mo.group(1) + ",\n" + _l4_entry
                    + "\n];", html, count=1)
assert _n4 == 1, "C20-LEVEL4: LEVELS array end not found"
# (in step 21 proper:)
patch_once("Proof Journey — Levels 1 to 3",
           "Proof Journey — Levels 1 to 4", "C20-JOURNEY-H")
def _path_step_html(_s, _i):
    _node = _s.get("node", "")
    _thm = next((t for t in m["theorems"]
                 if t["id"] == _node or t["legacy_id"] == _node),
                None)
    _cpt = next((c for c in m["concepts"] if c["id"] == _node),
                None)
    if _thm is not None:
        _head = (f'<button class="tl-link" data-path-goto="'
                 f'{_thm["legacy_id"]}">'
                 f'{_esc(_thm["title"].split(" — ")[0])}</button>')
    elif _cpt is not None:
        _head = (f'<strong>{_esc(_cpt["label"])}</strong> '
                 f'<span class="src-party">({_esc(_cpt["sub"])})'
                 f'</span>')
    else:
        _head = f'<strong>{_esc(_node)}</strong>'
    _prf = _s.get("proof", "")
    _prf_txt = (f' <span class="src-party">via {_prf}</span>'
                if _prf else "")
    return (f'<li><span class="path-num">{_i + 1}</span>'
            f'<div class="path-step-body">{_head}{_prf_txt}'
            f'<p>{_esc(_s.get("note", ""))}</p></div></li>')
_gp_html = ['<h3 class="block">Guided paths</h3>']
for _g in m.get("guided_paths", []):
    _gp_html.append(
        f'<div class="guided-path" id="path-{_g["id"]}">'
        f'<p class="field">{_g["id"]} · guided path</p>'
        f'<h3>{_esc(_g["title"])}</h3>'
        f'<p class="prose">{_esc(_g["lede"])}</p>'
        '<ol class="path-steps">'
        + "".join(_path_step_html(_s, _i)
                  for _i, _s in enumerate(_g["steps"]))
        + '</ol>')
    for _b in _g.get("branches", []):
        _gp_html.append(
            f'<div class="path-branch">'
            f'<h4 class="sub-block">{_esc(_b["title"])}</h4>'
            f'<p class="prose">{_esc(_b["note"])}</p>'
            '<ol class="path-steps">'
            + "".join(_path_step_html(_s, _i)
                      for _i, _s in enumerate(_b["steps"]))
            + '</ol></div>')
    _gp_html.append(
        f'<p class="prose">{_esc(_g["closing"])}</p></div>')
patch_once('<div id="levels"></div>',
           '<div id="levels"></div>\n    ' + "\n    ".join(_gp_html),
           "C20-GUIDED-PATHS")

# 21.8 Lean Centre queue (appended to view-lean).
_queue_rows = []
for _t in m["theorems"]:
    _main_t = next(p for p in m["proofs"]
                   if p["theorem_id"] == _t["id"]
                   and p["route_class"] == "main")
    _f = next((f for f in m["formal_proofs"]
               if f["id"] == _main_t.get("formalisation")), None)
    if _f is None:
        _queue_rows.append(
            f'<tr class="queue-row"><td>{_esc(_t["title"].split(" — ")[0])}</td>'
            f'<td colspan="4">Formalisation queued</td></tr>')
        continue
    _ax = _f.get("axioms_used") or []
    _ax_txt = (", ".join(_ax) if _ax else "none (zero-axiom)")
    _state = ("Zero-axiom constructive" if not _ax
              else "Lean verified")
    _runs = [v for v in m["verification_runs"]
             if v.get("formal_proof_id") == _f["id"]]
    _latest = _runs[-1] if _runs else None
    _run_txt = (f'{_latest["id"]} · '
                f'{(_latest.get("timestamp") or "")[:10]}'
                if _latest else "no run on record")
    _queue_rows.append(
        f'<tr class="queue-row"><td><button class="tl-link" '
        f'data-queue-goto="{_t["legacy_id"]}">'
        f'{_esc(_t["title"].split(" — ")[0])}</button></td>'
        f'<td><code>{_esc(_f["mathlib_declaration"])}</code><br>'
        f'<span class="src-party">{_esc(_f["mathlib_file"])}:'
        f'{_f["mathlib_line"]}</span></td>'
        f'<td>{_esc(_ax_txt)}</td><td>{_esc(_run_txt)}</td>'
        f'<td>{_state}<br><a href="{_github_url(_f)}" '
        f'target="_blank" rel="noopener">View in Lean</a> · '
        f'<a href="{_docs_url(_f)}" target="_blank" '
        f'rel="noopener">Docs</a></td></tr>')
_tq_rows = "".join(
    f'<tr><td>{_e["rank"]}</td><td>{_esc(_e["title"])}</td>'
    f'<td>{_esc(_e.get("declaration") or "candidate — '
    f'declaration not yet verified")}</td>'
    f'<td>{_esc(_e.get("unlocks", ""))}</td></tr>'
    for _e in _tq_entries)
_queue_html = (
    '<h3 class="block">Formalisation queue — every theorem, '
    'its declaration, its latest run</h3>'
    '<div class="prose" style="max-width:760px"><p>One row per '
    'theorem in the collection. “View in Lean” opens the exact '
    'Mathlib declaration at the pinned revision MATHNET '
    'verified against (fc4f59e…); “Docs” opens its '
    'documentation page.</p></div>'
    '<table class="queue-table"><thead><tr><th>Theorem</th>'
    '<th>Mathlib declaration</th><th>Axioms</th>'
    '<th>Latest run</th><th>State</th></tr></thead><tbody>'
    + "".join(_queue_rows) + '</tbody></table>'
    '<h3 class="block">Admission queue — highest-value missing '
    'theorems</h3>'
    '<div class="prose" style="max-width:760px"><p>The ranked '
    'queue of theorems MATHNET does not yet host, ordered by '
    'what each would unlock. Nothing here is claimed as '
    'proven by MATHNET until it passes the full admission '
    'checklist.</p></div>'
    '<table class="queue-table"><thead><tr><th>#</th>'
    '<th>Theorem</th><th>Candidate declaration</th>'
    '<th>Unlocks</th></tr></thead><tbody>'
    + _tq_rows + '</tbody></table>')
patch_once('<h3 class="block">What a Lean tick does — and '
           'doesn\'t — mean</h3>',
           _queue_html + '\n    <h3 class="block">What a Lean '
           'tick does — and doesn\'t — mean</h3>',
           "C20-LEAN-QUEUE")

# 21.9 Contribute view + nav tab + hash regex.
patch_once("#view=(universe|explore|journey|lean|lab|ai)",
           "#view=(universe|explore|journey|lean|lab|ai|contribute)",
           "C20-HASH-CONTRIBUTE")
# Nav tab (anchor: the AI tab button added in Cycle 19):
patch_once('<button class="tab" role="tab" aria-selected="false" '
           'data-view="ai">AI/SI Breakthroughs</button>',
           '<button class="tab" role="tab" aria-selected="false" '
           'data-view="ai">AI/SI Breakthroughs</button>\n'
           '    <button class="tab" role="tab" '
           'aria-selected="false" data-view="contribute">'
           'Contribute</button>',
           "C20-NAV-CONTRIBUTE")
patch_once("Proof Journey · Levels 1–3",
           "Proof Journey · Levels 1–4", "C20-NAV-JOURNEY")
# Section HTML (built from WS-C contribution-copy.md content;
# standards paragraph verbatim; 4 templates with data-copy;
# pipeline states; honest channel note). Anchored before the
# DETAIL view section.
def _contrib_card(_cid, _title, _desc, _template):
    return (f'<div class="contrib-card" id="contrib-{_cid}">'
            f'<h3>{_title}</h3><p>{_desc}</p>'
            f'<pre id="tmpl-{_cid}">{_esc(_template)}</pre>'
            f'<button class="copy-btn" data-copy="tmpl-{_cid}">'
            f'Copy template</button></div>')
_contribute_html = (
    '<!-- ============ CONTRIBUTE ============ -->\n'
    '  <section class="view" id="view-contribute" '
    'aria-label="Contribute to MATHNET">\n'
    '    <h2 class="section">Contribute</h2>\n'
    '    <p class="section-sub">MATHNET Contribution '
    'Standards — High Bar, Public Trail.</p>\n'
    '    <div class="prose" style="max-width:760px"><p>Anyone '
    'may propose a theorem, submit an alternative proof, '
    'challenge an existing proof, or offer independent '
    're-verification. Every submission is evaluated against '
    'the same non-negotiable bar: (1) ≥2 independent, '
    'live-verifiable literature sources; (2) honest historical '
    'attribution (or “unknown” plainly); (3) a machine-checked '
    'formal proof in Lean 4 / Mathlib (or Isabelle/Coq) with '
    'zero sorryAx and standard axioms only; and (4) complete '
    'disclosure of any AI involvement. Conjectures, open '
    'problems, and unrefereed personal preprints do not enter '
    'the Established collection.</p></div>\n'
    '    <h3 class="block">Four ways to contribute</h3>\n'
    '    <div class="contrib-grid">\n'
    + _contrib_card(
        "propose", "Propose a theorem",
        "A new established result for the collection, with its "
        "sources and formalisation identified.",
        "MATHNET — Propose Theorem\n"
        "Statement:\n"
        "Independent source 1 (URL):\n"
        "Independent source 2 (URL):\n"
        "Mathlib declaration + commit:\n"
        "Proposed dependencies (MN-THM / concept ids):\n"
        "Historical attribution (or \"unknown\"):\n"
        "AI involvement disclosure:\n")
    + _contrib_card(
        "alt", "Submit an alternative proof",
        "A genuinely distinct route to a theorem already in "
        "the collection. Alternatives keep their own ancestry "
        "and evidence.",
        "MATHNET — Submit Alternative Proof\n"
        "Target theorem (MN-THM id):\n"
        "What makes this route distinct:\n"
        "Literature source (URL):\n"
        "Step-by-step outline:\n"
        "AI involvement disclosure:\n")
    + _contrib_card(
        "challenge", "Challenge a proof",
        "A specific logical gap or counterexample, pinned to "
        "an exact step. A filed challenge moves the theorem "
        "to amber UNDER CHALLENGE until resolved.",
        "MATHNET — Challenge a Proof\n"
        "Target (MN-THM / MN-PRF id):\n"
        "Exact step or line challenged:\n"
        "The specific logical gap or counterexample:\n"
        "AI involvement disclosure:\n")
    + _contrib_card(
        "verify", "Offer independent verification",
        "The collection's biggest open gap: L4 is empty for "
        "every theorem. An independent re-run or a second "
        "proof assistant fills it.",
        "MATHNET — Offer Independent Verification\n"
        "Target formal proof (MN-FML id):\n"
        "Verifier identity:\n"
        "Toolchain / second proof assistant used:\n"
        "Machine log or file (attach):\n"
        "AI involvement disclosure:\n")
    + '    </div>\n'
    '    <h3 class="block">How a submission travels</h3>\n'
    '    <ul class="pipeline-states">\n'
    '      <li><b>PROPOSED</b> — Initial submission logged; '
    'never shown in Established counts or the cyan graph.</li>\n'
    '      <li><b>UNDER_REVIEW</b> — Sources and statement '
    'checked against the Two-Source Rule and scope rules.</li>\n'
    '      <li><b>EVIDENCE_BUILDING</b> — Lean 4 formalisation '
    '(L3), computational checks (L5), and ancestry wiring in '
    'progress.</li>\n'
    '      <li><b>ESTABLISHED</b> — Generator-enforced gate '
    'passed (L1 + L2 + L3 green, open_critical_challenges == '
    '0); earns the cyan glow.</li>\n'
    '      <li class="amber-state"><b>UNDER_CHALLENGE</b> — '
    'Open critical challenge filed in L6; theorem shifts to '
    'amber warning state until resolved.</li>\n'
    '      <li><b>REJECTED</b> — Fails the bar; reason '
    'recorded permanently (no silent deletion).</li>\n'
    '    </ul>\n'
    '    <div class="prose" style="max-width:760px"><p>'
    '<strong>Submitting today:</strong> copy a template above '
    'and fill it in. MATHNET’s public submission channel '
    'opens with its public repository — until then nothing is '
    'lost by preparing your submission now, and every '
    'submission is judged against the standards above '
    'whenever it arrives.</p></div>\n'
    '  </section>\n\n  ')
patch_once('<!-- ============ DETAIL ============ -->',
           _contribute_html + '\n  <!-- ============ DETAIL '
           '============ -->',
           "C20-CONTRIBUTE-VIEW")
# 21.10 Query engine embed + theme toggle wiring.
_theme_js = (
    "(function(){var b=document.getElementById('theme-toggle');"
    "if(!b)return;function label(){b.textContent="
    "document.documentElement.getAttribute('data-theme')"
    "==='light'?'Dark mode':'Light mode';}label();"
    "b.addEventListener('click',function(){var cur="
    "document.documentElement.getAttribute('data-theme')"
    "==='light'?'dark':'light';"
    "document.documentElement.setAttribute('data-theme',cur);"
    "try{localStorage.setItem('mathnet-theme',cur);}catch(e){}"
    "label();if(window.MathnetGraph)MathnetGraph.redraw();});})();")
_query_js = (_HERE / "query_engine.js").read_text(encoding="utf-8")
_query_ui = (_HERE / "query_ui.js").read_text(encoding="utf-8")
_tq = json.loads((_HERE / "target-queue.json")
                 .read_text(encoding="utf-8"))
_tq_entries = _tq.get("entries", _tq)
patch_once("labFilter();",
           "labFilter();\nvar TARGET_QUEUE = "
           + json.dumps(_tq_entries, ensure_ascii=False)
           + ";\n" + _query_js + "\n" + _query_ui + "\n"
           + _theme_js,
           "C20-QUERY-EMBED")
# Guided-path + queue button wiring (data-path-goto /
# data-queue-goto → openDetail with the right origin):
patch_once("labFilter();\nvar TARGET_QUEUE",
           "document.querySelectorAll('[data-path-goto]')"
           ".forEach(function(b){b.addEventListener('click',"
           "function(){openDetail(b.getAttribute("
           "'data-path-goto'),'journey');});});\n"
           "document.querySelectorAll('[data-queue-goto]')"
           ".forEach(function(b){b.addEventListener('click',"
           "function(){openDetail(b.getAttribute("
           "'data-queue-goto'),'lean');});});\n"
           "labFilter();\nvar TARGET_QUEUE",
           "C20-PATH-QUEUE-WIRING")

# 21.1b Theme toggle button in the header.
patch_once('<p class="subtitle">The Mathematical Intelligence '
           'Network</p></div></div>',
           '<p class="subtitle">The Mathematical Intelligence '
           'Network</p></div><button class="theme-toggle" '
           'id="theme-toggle" aria-label="Toggle light/dark '
           'theme">Light mode</button></div>',
           "C20-THEME-BUTTON")

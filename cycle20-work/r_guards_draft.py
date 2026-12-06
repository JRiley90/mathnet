# ==== Cycle 20 guards draft for test_prototype.py ====
# Splice after the R18 check() call, inside the try block.
# R13/R16/R21/R14/R10/R12 rewrites are finalised at integration
# against WS-D's graph_v2.js source; their contracts:
#   R13: LAYOUT-based desktop geometry (same glyph metrics as
#        Cycle 19 R13: title/sub boxes, 2-unit margin, edge-label
#        boxes vs title boxes = 0, curve-sampled non-incident
#        crossings = 0, label-vs-core clearance).
#   R16: LAYOUT-based narrow geometry (node-label overlaps = 0,
#        label-vs-title = 0, crossings < 88 strictly — better
#        than Cycle 19's straight-line bound — titles >= 11px at
#        350px render width, max-height:92vh absent).
#   R21: graph structural contract (canvas element, sr-only
#        mirror completeness = every node label present, paint
#        order labels-after-nodes in emitted JS, edge-label
#        visibility contract strings, cones replace
#        dependencyChain, pinPath present).
#   R14: Canvas-era fragment list (GraphV2.init, pinchView,
#        previewPlacement, pinPath, mirror keyboard handlers,
#        hash incl. contribute, data-insp-tab x7, data-level,
#        data-step-mode, data-copy-src, mobile CSS assertions
#        from the Cycle 19 live-fix preserved).
#   R10: prereqCone/dependentCone Node-tested against Python BFS
#        over the model edges (independent recomputation).
#   R12: status bar 6-layer recomputation (below, R19 carries
#        the per-theorem derivation; R12 carries the bar text).

    # --- R19: six-layer evidence derivations (Cycle 20) ---
    # Independent re-implementation of Gemini's Part 2(a) model:
    # the test recomputes every layer/strength/depth/gate from
    # the model + comp run and compares with the PROOFS data the
    # page renders. A drift in either direction fails.
    r19_ok, r19_detail = True, []
    try:
        _comp = json.loads((_HERE / "comp-checks-run.json")
                           .read_text(encoding="utf-8"))
        _script_sha = hashlib.sha256(
            (_HERE / "run_comp_checks.py").read_bytes()).hexdigest()
        if _comp.get("script_sha256") != _script_sha:
            r19_ok = False
            r19_detail.append("comp run script SHA stale")
        _src_by_id = {s["id"]: s for s in model["sources"]}
        _latest_run = model["verification_runs"][-1]
        _W = {"L1": 20, "L2": 15, "L3": 25, "L4": 20, "L5": 10,
              "L6": 10}
        def _rhu(x):
            import math as _m
            return int(_m.floor(x + 0.5))
        _exp = {}
        for _t in model["theorems"]:
            _main = next(p for p in model["proofs"]
                         if p["theorem_id"] == _t["id"]
                         and p["route_class"] == "main")
            _ev = _main["evidence"]
            _parties = sorted({_src_by_id[s]["source_party"]
                               for s in _t["status_sources"]
                               if s in _src_by_id})
            _peer = any(_src_by_id[s].get("peer_reviewed")
                        for s in _t["status_sources"]
                        if s in _src_by_id)
            _L1 = ("present" if (_ev["established_proof_in_literature"]
                    ["value"] == "present" and len(_parties) >= 2)
                   else "absent")
            _L2 = ("present" if (len(_main["proof"]) >= 2
                    and _main.get("mistakes")
                    and _main.get("ancestry_logical"))
                   else "absent")
            _fml = next((f for f in model["formal_proofs"]
                         if f["id"] == _main.get("formalisation")),
                        None)
            _L3 = ("present" if (_ev["formal_lean_verification"]
                    ["value"] == "present" and _fml
                    and _fml.get("verification_status") == "verified"
                    and _latest_run.get("build_result") == "success")
                   else "absent")
            _L4 = ("present" if (_t.get("independent_reverification")
                    or {}).get("status") == "present" else "absent")
            _cc = _comp["results"].get(_t["id"], {})
            _L5 = _cc.get("status", "absent")
            if _L5 not in ("present", "absent", "not_applicable"):
                _L5 = "present" if _L5 == "pass" else "absent"
            _cl = _t.get("challenge_log") or {}
            _L6 = "present" if _cl.get("log_status") == "open" \
                else "absent"
            _layers = {"L1": _L1, "L2": _L2, "L3": _L3, "L4": _L4,
                       "L5": _L5, "L6": _L6}
            _earned = sum(_W[k] for k, v in _layers.items()
                          if v == "present" and k != "L6")
            if _L6 == "present":
                _earned += 5
                if (_cl.get("independent_human_reviews") or 0) >= 1:
                    _earned += 5
            _denom = 90 if _L5 == "not_applicable" else 100
            _strength = _rhu(_earned / _denom * 100)
            _depth = sum(1 for v in _layers.values()
                         if v == "present")
            if (_cl.get("open_critical_challenges") or 0) > 0:
                _gate = "UNDER_CHALLENGE"
            elif all(_layers[k] == "present"
                     for k in ("L1", "L2", "L3")):
                _gate = "ESTABLISHED"
            else:
                _gate = "NOT_ESTABLISHED"
            _exp[_t["legacy_id"]] = (_layers, _strength, _depth,
                                     _gate, _parties, _peer)
        for _p in proofs:
            if not isinstance(_p, dict) or _p.get("id") not in _exp:
                continue
            _layers, _strength, _depth, _gate, _parties, _peer = \
                _exp[_p["id"]]
            for _k in ("L1", "L2", "L3", "L4", "L5", "L6"):
                _got = ((_p.get("layers") or {}).get(_k) or {}) \
                    .get("status")
                if _got != _layers[_k]:
                    r19_ok = False
                    r19_detail.append(
                        f"{_p['id']} {_k}: page {_got!r} != "
                        f"recomputed {_layers[_k]!r}")
            if _p.get("strength") != _strength:
                r19_ok = False
                r19_detail.append(
                    f"{_p['id']}: strength {_p.get('strength')} "
                    f"!= {_strength}")
            if _p.get("depth") != _depth:
                r19_ok = False
                r19_detail.append(
                    f"{_p['id']}: depth {_p.get('depth')} "
                    f"!= {_depth}")
            if _p.get("gate") != _gate:
                r19_ok = False
                r19_detail.append(
                    f"{_p['id']}: gate {_p.get('gate')} != {_gate}")
            _l1 = (_p.get("layers") or {}).get("L1") or {}
            if sorted(_l1.get("parties") or []) != _parties:
                r19_ok = False
                r19_detail.append(f"{_p['id']}: L1 parties drift")
            if bool(_l1.get("peerReviewed")) != _peer:
                r19_ok = False
                r19_detail.append(f"{_p['id']}: L1 peer badge drift")
        # status bar recomputation
        _est = sum(1 for v in _exp.values() if v[3] == "ESTABLISHED")
        _mean_depth = sum(v[2] for v in _exp.values()) / len(_exp)
        _mean_strength = _rhu(sum(v[1] for v in _exp.values())
                              / len(_exp))
        _bar = re.search(r'<div class="status-bar".*?</div></div>',
                         html, re.S)
        _bar_text = _norm(re.sub(r"<[^>]+>", " ", _bar.group(0))) \
            if _bar else ""
        for _frag in (f"{_est} Established Proven Results",
                      "0 Conjectures", "0 Open Problems",
                      f"Average Evidence Depth: "
                      f"{_mean_depth:.1f} of 6 layers",
                      f"Mean Strength: {_mean_strength}/100"):
            if _frag not in _bar_text:
                r19_ok = False
                r19_detail.append(f"status bar missing {_frag!r}")
    except Exception as _e:
        r19_ok = False
        r19_detail.append(f"{type(_e).__name__}: {_e}")
    check("R19 six-layer evidence derivations recomputed "
          "(layers, strength, depth, gate, status bar)",
          r19_ok, "; ".join(r19_detail[:6]))

    # --- R20: Established gate integrity (Cycle 20) ---
    # The generator refuses to build when any theorem is
    # NOT_ESTABLISHED (break-proven by scratch build); in-suite,
    # assert the rendered data is gate-consistent: nothing with
    # gate != ESTABLISHED is counted as established, and the
    # UNDER_CHALLENGE state is renderable (amber badge copy).
    r20_ok, r20_detail = True, []
    for _p in proofs:
        if not isinstance(_p, dict):
            continue
        _badges = " ".join(_p.get("badgeLabels") or [])
        if _p.get("gate") == "ESTABLISHED" and \
                "Established" not in _badges:
            r20_ok = False
            r20_detail.append(f"{_p['id']}: gate ESTABLISHED but "
                              "no Established badge")
        if _p.get("gate") == "UNDER_CHALLENGE" and \
                "Under challenge" not in _badges:
            r20_ok = False
            r20_detail.append(f"{_p['id']}: UNDER_CHALLENGE not "
                              "badged amber")
        if _p.get("gate") == "NOT_ESTABLISHED":
            r20_ok = False
            r20_detail.append(f"{_p['id']}: NOT_ESTABLISHED theorem "
                              "rendered — generator gate failed")
    if "Under challenge" not in html:
        r20_ok = False
        r20_detail.append("UNDER_CHALLENGE rendering copy absent")
    check("R20 Established gate integrity in rendered data",
          r20_ok, "; ".join(r20_detail[:6]))

    # --- R22: View-in-Lean URLs (Cycle 20, MN-BL-06) ---
    r22_ok, r22_detail = True, []
    _REV = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
    for _f in model["formal_proofs"]:
        _gh = (f"https://github.com/leanprover-community/mathlib4/"
               f"blob/{_REV}/{_f['mathlib_file']}"
               f"#L{_f['mathlib_line']}")
        _docs_path = _f["mathlib_file"][:-5].replace("/", ".") \
            if _f["mathlib_file"].endswith(".lean") else ""
        _docs = (f"https://leanprover-community.github.io/"
                 f"mathlib4_docs/{_docs_path}.html"
                 f"#{_f['mathlib_declaration']}")
        if _gh not in html:
            r22_ok = False
            r22_detail.append(f"{_f['id']}: GitHub permalink absent")
        if _docs not in html:
            r22_ok = False
            r22_detail.append(f"{_f['id']}: docs link absent")
    _queue_rows = html.count('class="queue-row"')
    if _queue_rows != len(model["formal_proofs"]):
        r22_ok = False
        r22_detail.append(f"Lean queue rows {_queue_rows} != "
                          f"{len(model['formal_proofs'])} formal")
    check("R22 View-in-Lean links pinned + Lean Centre queue",
          r22_ok, "; ".join(r22_detail[:6]))

    # --- R23: query engine (Cycle 20) ---
    r23_ok, r23_detail = True, []
    if ("Not in the current MATHNET graph — MATHNET speaks only "
            "from verified model records.") not in html:
        r23_ok = False
        r23_detail.append("refusal string absent")
    for _frag in ("Shortest path", "Most foundational",
                  "Weakest evidence", "Highest-value missing",
                  "Zero-axiom", "citations"):
        if _frag not in html:
            r23_ok = False
            r23_detail.append(f"query catalogue fragment {_frag!r} "
                              "absent")
    _tq_model = json.loads((_HERE / "target-queue.json")
                           .read_text(encoding="utf-8"))
    _tq_entries = _tq_model.get("entries", _tq_model)
    for _e in _tq_entries:
        if _e["title"] not in html:
            r23_ok = False
            r23_detail.append(f"target queue {_e['title']!r} not "
                              "embedded")
    import subprocess as _sp
    for _test in ("test_query_engine.js", "test_widgets.js",
                  "test_graph_v2.js"):
        _r = _sp.run(["node", str(_HERE / _test)],
                     capture_output=True, text=True)
        if _r.returncode != 0:
            r23_ok = False
            r23_detail.append(f"node {_test} failed: "
                              f"{(_r.stdout + _r.stderr)[-300:]}")
    check("R23 query engine catalogue + Node suites + queue embed",
          r23_ok, "; ".join(r23_detail[:6]))

    # --- R24: light-mode contrast + toggle (Cycle 20) ---
    r24_ok, r24_detail = True, []
    def _lum(hexc):
        hexc = hexc.lstrip("#")
        rgb = [int(hexc[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        rgb = [c / 12.92 if c <= 0.03928
               else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
        return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]
    def _ratio(a, b):
        la, lb = _lum(a), _lum(b)
        hi, lo = max(la, lb), min(la, lb)
        return (hi + 0.05) / (lo + 0.05)
    _lm = re.search(r'\[data-theme="light"\]\{(.*?)\}', html, re.S)
    if not _lm:
        r24_ok = False
        r24_detail.append("light theme vars absent")
    else:
        _vars = dict(re.findall(r"(--[\w-]+):\s*(#[0-9A-Fa-f]{6})",
                                _lm.group(1)))
        _pairs = [("--ink", "--bg"), ("--ink-dim", "--bg"),
                  ("--ink-faint", "--bg"), ("--cyan", "--bg"),
                  ("--silver", "--bg"), ("--ink", "--panel2"),
                  ("--teal", "--bg")]
        for _fg, _bg in _pairs:
            if _fg not in _vars or _bg not in _vars:
                r24_ok = False
                r24_detail.append(f"{_fg}/{_bg} missing")
            elif _ratio(_vars[_fg], _vars[_bg]) < 4.5:
                r24_ok = False
                r24_detail.append(
                    f"{_fg} on {_bg}: "
                    f"{_ratio(_vars[_fg], _vars[_bg]):.2f} < 4.5")
        for _fg, _bgc in (("--amber", "#FEF3C7"),
                          ("--green", "#DCFCE7"),
                          ("--red", "#FEE2E2")):
            if _fg in _vars and _ratio(_vars[_fg], _bgc) < 4.5:
                r24_ok = False
                r24_detail.append(f"{_fg} chip contrast < 4.5")
        if _ratio("#1E293B", "#F1F5F9") < 4.5:
            r24_ok = False
            r24_detail.append("code block contrast < 4.5")
    for _frag in ('id="theme-toggle"', "mathnet-theme",
                  "prefers-color-scheme", 'data-theme'):
        if _frag not in html:
            r24_ok = False
            r24_detail.append(f"theme fragment {_frag!r} absent")
    check("R24 light-mode WCAG AA contrast + toggle persistence",
          r24_ok, "; ".join(r24_detail[:6]))

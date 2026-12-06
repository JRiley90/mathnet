#!/usr/bin/env python3
"""MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4, Step 3a).

Checks the GENERATED HTML FILE's data and code presence — it is NOT a
browser/rendered-page check: it cannot see 390px layout, scroll
restoration behaviour, or how the page renders (the 390px layout was
verified live under MN-BL-03, done 6 Dec 2026; the mobile graph
usability fixes of MN-BL-17 are verified live by the parent after
upload). R5/R6/R6b are code-presence
checks, honestly labelled as such. Run against a generated prototype:

  python3 test_prototype.py [generated-prototype-v17.html] [mathnet-model-v1.json]

Exit 0 only if every check passes; exit 1 otherwise, with the failing
check named. No model file, prototype HTML or GitHub state is changed
by this script — it only reads them. The suite never crashes: a
malformed input fails with a named check, never a traceback.

Checks (backlog MN-BL-02):
  R1  Theorem count matches the model, with MN- IDs matching the model.
  R2  0 quarantine matches in the page (case-insensitive):
      /\bNQE\b/, /Theorem\s+8\.7\b/, /Jensen\s+stability/,
      /Theorem\s+8\b/. Cycle 19 integration: regex-scoped, not
      bare substrings — the Research Lab lawfully contains
      classical "Jensen's inequality" and measured values like
      "78.7%", which the old substring scan would false-fail.
  R3  Dependency edges: count derived from the model, every endpoint
      resolving to a theorem (legacy id) or concept id; the
      theorem->theorem edge sqrt2 -> pythagoras is present.
  R4  Evidence "tables" have 5 rows per proof: each PROOFS entry's
      evidence array is exactly the 5 dimension labels, values in
      {present, absent, unknown}, and the values match the model
      main proof's evidence for that theorem.
  R5  Back-nav + scroll-restoration CODE present (detailOrigin,
      openDetail(id, origin), dynamic back label, showView
      (detailOrigin), detailReturnScroll / detailReturnLevel /
      backFromDetail) — code-presence only, not a rendering check.
  R6  Wrapping CSS code present: `.term pre` wraps
      (white-space:pre-wrap, overflow-wrap:anywhere,
      word-break:break-word) and `td.note` wraps
      (overflow-wrap:anywhere, word-break:break-word) —
      code-presence only, not a rendering check.
  R7  Footer model counts match the model (theorems, proof records,
      dependency edges + theorem->theorem count, formal proofs,
      verification runs).
  R8  LEVELS visit arrays and POS (actually parsed, not substring
      search) contain all theorem legacy ids; no duplicate MN- IDs
      or proof ids in PROOFS. POS is parsed with extract_js_array
      (real json.loads) — Cycle 15: the Cycle 14 regex only masked
      the unquoted-key generator bug; a regex can "see" a key that
      JavaScript cannot parse.
  R9  Footer surfaces the latest Lean verification re-run from
      lean-test/runs/latest.json — result, run file, run_finished_utc
      and verify_file_sha256 prefix must match latest.json EXACTLY.
      If the latest run is ERROR, the page must also carry the
      prominent top-of-page banner with the wording "verification
      status unconfirmed" (and must not carry one when the latest run
      is PASS). If the latest run is FAIL, the page must carry the
      banner with the wording "verification FAILED" — and a FAIL
      banner is only lawful when NO formal proof in the model still
      claims verification_status == "verified" AND no proof with a
      formalisation still shows dimension 3 as "present" (the
      generator refuses a FAIL build otherwise — see
      build_prototype.py step 12b, Cycle 8 fail-closed build,
      Cycle 10 dim3 refinement). The banner's result group must
      equal the run result and its timestamp group must equal
      run_finished_utc (Cycle 10 — the Cycle 8 tightening claimed
      this but only ever checked the wording group). The footer
      qualification note must be present iff the latest run is not
      PASS. In the FAIL state the banner and the footer note must
      say the per-proof "Formal Lean verification" rows read
      "absent" and must NOT claim "present" rows exist (Cycle 12 —
      there are none: the generator refuses a FAIL build until every
      formalised proof's dimension 3 is "absent"). If latest.json
      is missing, malformed or SHA-mismatched, R9 FAILS (the
      generator refuses to ship in that case — see
      build_prototype.py step 12b).
  R12 Hero + Lean Centre copy derived from the model (counts, the
      VerifyClassics examples from the Lean file, the axiom audit
      from the latest run, the run-date ver-box) — the v15 page said
      "Four records" / "four classical theorems" / "the five checks"
      beside a footer claiming 7 theorems and 8 formal proofs.
      Cycle 19 integration: the permanent status bar (established
      count, 0 conjectures, 0 open problems, Average Evidence
      Depth over the five mapped layers, last formal verification
      timestamp), the title/subtitle, Jake's manifesto verbatim,
      and the Banzai avatar (embedded exactly once) are all
      asserted derived/verbatim here.
  R13 Graph geometry at default zoom, with a conservative char-width
      estimate (no PIL in the suite): every label box inside the
      900x520 viewBox, no label-box overlap, no label on another
      node's circle, every edge label inside the viewBox and clear of
      node labels/circles. Cycle 18 (v16 live check): edge labels
      must also not overlap EACH OTHER and must not be crossed by a
      different edge's line — the two classes the live check found
      ("uses/uses" stacked, labels struck through in the crowded
      centre). (Line-vs-circle crossings are still not asserted:
      the one remaining crossing, sqrt2->fta through the bezout
      circle, is a known accepted residual — the line is drawn
      before the nodes, so the circle covers it; node-label
      line crossings are masked visually by the paint-order halo,
      Cycle 18.)
  R14 Graph interactivity present: hover-preview data (proofCount)
      + div, edge source + relationship on every EDGES entry,
      drag/highlight handlers. Cycle 18: the hover-preview
      placement clamp, the mobile graph handlers (pinch zoom,
      1:1 pan, scroll pass-through class, panel scroll-into-view),
      the node tap-target hit circles and the label halo CSS.
      Code/data presence only — the interaction logic is exercised
      by the node tests in the cycle break scripts. Cycle 19
      integration fragments: the lab/ai hash patterns, the Lab
      filter function and the data-copy wiring.
  R15 Field-filter parity (Cycle 18, Gemini Cycle 18 (d)1): every
      PROOFS entry's field equals the model theorem's field AND is
      one of the field-filter <option> values emitted in the page,
      and the Explore and Graph filter selects carry the same
      option set. The geometric-series theorem shipped with field
      "Algebra" beside an "Algebra & series" option, so the filter
      hid it — no check compared fields to options.
  R16 Narrow portrait layout (Cycle 18b): the <=860px graph layout
      (NARROW_VIEWBOX / NARROW_POS / NARROW_EDGE_POS) verified the
      way R13 verifies desktop, with narrow metrics — every node
      and label inside the narrow viewBox (the all-nodes-visible
      proof at the fit-all default), no label overlaps, edge
      labels clear of labels/circles/lines, the stage
      aspect-ratio equal to the viewBox ratio, and rendered label
      sizes >=11px titles / >=10px subs+edge at 390px. The Cycle
      18 centred zoom cropped 11 of 15 nodes off a phone screen;
      R16 is the guard that cannot recur silently.
  R17 Research Lab segregation + honesty (Cycle 19 integration):
      RL ids disjoint from MN ids (neither dataset references the
      other's ids); the Lab strip counts derive from
      research-preprints.json alone; the banner is verbatim; every
      card carries its paper_ref, the mapped Lean chip, the
      derived empirical chip, "Human peer review: None yet", the
      full statement, and its Lean code block where a bundle
      exists; RL-036 states its compile failure; the quarantine
      regexes match nowhere in Lab data or region; the Lab
      filters' options equal the derived sets.
  R18 AI/SI Breakthroughs guards (Cycle 19 integration): schema
      complete; primary + corroborating source URLs present,
      http(s) and distinct; status in the enum; every key number
      resolves its source_ref; ids/years well-formed and
      chronological; no AI ids in the canonical model or outside
      the Breakthroughs view and no MN ids inside it; no
      "verified proof" / "Lean-verified" / "MATHNET-verified"
      language; the intro disclaimer present; every Banzai line
      is <= 25 words with no unsourced digits and renders
      verbatim in its speech bubble; status chips, caveats and
      source links render on every card.
  R10 checkTag matches the model (Cycle 10): a PROOFS entry's
      checkTag is "lean" iff its main proof's dimension 3
      ("Formal Lean verification") is "present", else "none" —
      the generator derives it, never hardcodes it.
  R11 emitted JavaScript parses (Cycle 15): node --check on the
      page's <script> block when node is on PATH, and always a
      real JSON parse of every emitted data block (PROOFS,
      CONCEPTS, EDGES, POS, SHORT_LABEL). Either mechanism failing
      fails R11, and the generator refuses to ship (step 13).
      v14 shipped an unquoted `euclid-lemma` key — a JS
      SyntaxError that broke the whole app UI — because no check
      ever parsed the emitted JavaScript.
"""
import json
import re
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
# Cycle 12 (CI observation, runs #1–#4): the defaults used to be
# bare relative paths, so the suite only worked when run from
# model/ — CI runs `python3 model/test_prototype.py` from the repo
# root and died with "cannot read html/model". The defaults are now
# resolved from this file's own location, so the suite works from
# ANY working directory.
HTML = sys.argv[1] if len(sys.argv) > 1 else str(_HERE / "generated-prototype-v19.html")
MODEL = sys.argv[2] if len(sys.argv) > 2 else str(_HERE / "mathnet-model-v1.json")

DIM_LABELS = [
    "Established literature proof",
    "Peer-reviewed publication",
    "Formal Lean verification",
    "Independent reproduction",
    "AI contribution",
]
DIM_KEYS = [
    "established_proof_in_literature",
    "peer_reviewed_publication",
    "formal_lean_verification",
    "independent_reproduction",
    "ai_contribution",
]
VALUES = {"present", "absent", "unknown"}

fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f" — {detail}" if detail else ""))
    if not ok:
        fails.append(name)


def extract_js_array(html, var):
    """Return the parsed JSON value of `var NAME = [...];` in the HTML.

    Returns None if the declaration is absent or unparseable — the
    caller fails a named check instead of crashing.
    """
    m = re.search(r"var " + re.escape(var) + r" = (\[.*?\]|\{.*?\});",
                  html, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(1))
    except (ValueError, json.JSONDecodeError):
        return None


print(f"MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4)")
print(f"  html={HTML} model={MODEL}")

try:
    html = open(HTML, encoding="utf-8").read()
except OSError as e:
    print(f"FAIL cannot read html: {e}")
    sys.exit(1)
try:
    model = json.load(open(MODEL, encoding="utf-8"))
except (OSError, ValueError) as e:
    print(f"FAIL cannot read model: {e}")
    sys.exit(1)

try:
    proofs = extract_js_array(html, "PROOFS")
    concepts = extract_js_array(html, "CONCEPTS")
    edges = extract_js_array(html, "EDGES")
    check("R0 PROOFS/CONCEPTS/EDGES parse as JSON",
          isinstance(proofs, list) and isinstance(concepts, list)
          and isinstance(edges, list),
          f"proofs={type(proofs).__name__} concepts={type(concepts).__name__} "
          f"edges={type(edges).__name__}")
    if not isinstance(proofs, list):
        proofs = []
    if not isinstance(concepts, list):
        concepts = []
    if not isinstance(edges, list):
        edges = []

    model_thm_ids = [t["id"] for t in model["theorems"]]
    legacy = {t["id"]: t["legacy_id"] for t in model["theorems"]}
    legacy_ids = set(legacy.values())
    concept_ids = {c["id"] for c in concepts if isinstance(c, dict)}

    # --- R1: theorem count matches the model, MN- IDs match the model ---
    # Cycle 12: the count is derived from the model, never hardcoded
    # (the old `len(proofs) == 4` would break the suite the day
    # theorem #5 is admitted).
    mn_ids = [p.get("mnId") if isinstance(p, dict) else None for p in proofs]
    check("R1 theorem count matches the model, MN- IDs match the model",
          len(proofs) == len(model["theorems"])
          and sorted(mn_ids) == sorted(model_thm_ids),
          f"{len(proofs)} proofs, mnIds={mn_ids}, model={model_thm_ids}")

    # --- R2: quarantine regexes absent (case-insensitive) ---
    # Cycle 19 integration: regex-scoped (see docstring). The Lab
    # lawfully contains classical "Jensen's inequality" and
    # measured values like "78.7%"; the banned things are the NQE
    # label, Theorem 8.7 / Theorem 8, and Jensen *stability*.
    _banned = {p: len(re.findall(p, html, re.I)) for p in
               (r"\bNQE\b", r"Theorem\s+8\.7\b", r"Jensen\s+stability",
                r"Theorem\s+8\b")}
    check("R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen "
          "stability / Theorem 8, regex-scoped)",
          all(v == 0 for v in _banned.values()), f"counts={_banned}")

    # --- R3: edges resolve, count derived from the model ---
    tt_model = [d for d in model["dependencies"]
                if d["from_kind"] == "theorem" and d["to_kind"] == "theorem"]

    def edge_endpoints(e):
        """(source, target) of an edge, None for any missing element.

        A short or non-list edge must fail R3 as unresolved — never
        crash the suite with IndexError (Cycle 4 break test caught
        the first fix missing this: the unresolved comprehension
        itself indexed e[1]).
        """
        if isinstance(e, (list, tuple)):
            return (e[0] if len(e) > 0 else None,
                    e[1] if len(e) > 1 else None)
        return (None, None)

    unresolved = []
    for e in edges:
        a, b = edge_endpoints(e)
        if a not in legacy_ids | concept_ids or b not in legacy_ids | concept_ids:
            unresolved.append((a, b))
    tt_present = any(isinstance(e, (list, tuple)) and len(e) >= 2
                     and e[0] == "sqrt2" and e[1] == "pythagoras"
                     for e in edges)
    check("R3 edges count matches model, all endpoints resolve",
          len(edges) == len(model["dependencies"]) and not unresolved,
          f"{len(edges)} edges in page, {len(model['dependencies'])} in model, "
          f"unresolved={unresolved}")
    # Cycle 13, Gemini Cycle 13 (d)1: the count was `== 1` until
    # Cycle 13 — but admitting FTA adds a second theorem→theorem
    # edge (sqrt2 -> fta), so the count is now 2 and the old
    # equality would fail the suite on a lawful admission. The
    # Cycle 12 log §1 Finding 6 wrongly claimed this had already
    # been changed to >= 1; the file still had == 1 — the log was
    # wrong, the file is the truth, and this is the correction.
    check("R3b theorem->theorem edge sqrt2 -> pythagoras present",
          tt_present and len(tt_model) >= 1,
          f"model theorem->theorem edges={len(tt_model)}")

    # --- R4: evidence 5 rows per proof, labels + values match the model ---
    main_proof = {}
    for t in model["theorems"]:
        main = next((p for p in model["proofs"]
                     if p["theorem_id"] == t["id"]
                     and p["route_class"] == "main"), None)
        if main is None:
            check("R4 model main proof exists for every theorem", False,
                  f"no main proof for {t['id']}")
        else:
            main_proof[t["id"]] = main
    r4_ok = True
    r4_detail = []
    for p in proofs:
        if not isinstance(p, dict):
            r4_ok = False
            r4_detail.append(f"non-object PROOFS entry: {p!r}")
            continue
        ev = p.get("evidence")
        if not isinstance(ev, list) or len(ev) != 5:
            r4_ok = False
            r4_detail.append(f"{p.get('mnId')}: {len(ev) if isinstance(ev, list) else 'not-a-list'} rows")
            continue
        labels = [row[0] for row in ev if isinstance(row, list) and len(row) >= 2]
        values = [row[1] for row in ev if isinstance(row, list) and len(row) >= 2]
        if labels != DIM_LABELS or any(v not in VALUES for v in values):
            r4_ok = False
            r4_detail.append(f"{p.get('mnId')}: labels/values wrong: {labels} {values}")
            continue
        # values must match the model main proof's evidence, in DIM_KEYS order
        if p.get("mnId") not in main_proof:
            r4_ok = False
            r4_detail.append(f"{p.get('mnId')}: no such theorem in the model")
            continue
        expected = [main_proof[p["mnId"]]["evidence"][k]["value"] for k in DIM_KEYS]
        if values != expected:
            r4_ok = False
            r4_detail.append(f"{p.get('mnId')}: page values {values} != model {expected}")
    check("R4 evidence 5 rows per proof, labels + values match model",
          r4_ok and len(proofs) == len(model["theorems"]),
          "; ".join(r4_detail) if r4_detail else
          f"{len(proofs)} proofs x 5 rows, values match model")

    # --- R5: back-nav + scroll-restoration CODE present (code-presence only) ---
    needles = [
        "var detailOrigin = 'explore';",
        "function openDetail(id, origin){",
        "detailOrigin = origin || 'explore';",
        "showView(detailOrigin)",
        "backFromDetail",
        "detailReturnScroll = window.scrollY;",
        "detailReturnLevel = L.n;",
        "window.scrollTo({top:detailReturnScroll});",
        "Back to Graph",
        "Back to Proof Journey",
        "Back to Explore",
    ]
    missing = [n for n in needles if n not in html]
    check("R5 back-nav + scroll-restoration code present (code-presence only, not a rendering check)",
          not missing, f"missing={missing}" if missing else f"{len(needles)} needles present")

    # --- R6: wrapping CSS code present (code-presence only) ---
    term = re.search(r"\.term pre\{([^}]*)\}", html)
    note = re.search(r"table\.evidence td\.note\{([^}]*)\}", html)
    term_ok = bool(term) and all(s in term.group(1) for s in
                                 ("white-space:pre-wrap", "overflow-wrap:anywhere",
                                  "word-break:break-word"))
    note_ok = bool(note) and all(s in note.group(1) for s in
                                 ("overflow-wrap:anywhere", "word-break:break-word"))
    check("R6 lean code-block wrapping CSS present (.term pre) (code-presence only)",
          term_ok, f"rule={'found' if term else 'MISSING'}")
    check("R6b evidence-cell wrapping CSS present (td.note) (code-presence only)",
          note_ok, f"rule={'found' if note else 'MISSING'}")

    # --- R7: footer model counts match the model ---
    fm = re.search(
        r"Data model:.*?(\d+) theorems, (\d+) proof records, "
        r"(\d+) dependency edges \((\d+) theorem→theorem\), "
        r"(\d+) formal proofs, (\d+) verification runs\.", html)
    expected = (len(model["theorems"]), len(model["proofs"]),
                len(model["dependencies"]), len(tt_model),
                len(model["formal_proofs"]), len(model["verification_runs"]))
    # Cycle 15 (own finding): the template's original Data model
    # paragraph (stale "4 theorems…") used to survive alongside the
    # derived one, so the page showed two contradictory counts. The
    # generator now removes it — exactly one "Data model:" paragraph
    # may remain.
    _dm_count = html.count("Data model:")
    check("R7 footer model counts match the model",
          bool(fm) and tuple(int(x) for x in fm.groups()) == expected
          and _dm_count == 1,
          f"footer={fm.groups() if fm else 'NOT FOUND'} expected={expected}; "
          f"'Data model:' paragraphs={_dm_count} (must be 1)")

    # --- R8: LEVELS visit arrays + POS actually parsed (no substring search) ---
    # Cycle 15, Gemini Cycle 15 (c): the Cycle 14 regex
    # ([\w-]+):\{x: only masked the generator bug — it could "see"
    # the hyphenated key but never checked the JavaScript was valid.
    # POS is now parsed with extract_js_array (real json.loads):
    # unquoted keys (euclid-lemma:{...}) fail to parse, so R8 fails
    # on the exact bug that shipped in v14.
    pos_obj = extract_js_array(html, "POS")
    pos_ids = set(pos_obj.keys()) if isinstance(pos_obj, dict) else set()
    pos_ok = isinstance(pos_obj, dict) and pos_ids == legacy_ids
    levels_m = re.search(r"var LEVELS = \[(.*?)\n\];", html, re.S)
    visit_ids = set()
    levels_ok = False
    if levels_m:
        for visit in re.findall(r"visit:\[([^\]]*)\]", levels_m.group(1)):
            visit_ids |= set(re.findall(r'"([^"]+)"', visit))
        levels_ok = legacy_ids <= visit_ids
    check("R8 LEVELS visit arrays + POS (parsed) contain all theorem legacy ids",
          levels_ok and pos_ok,
          f"POS ids={sorted(pos_ids)} visit ids={sorted(visit_ids)} "
          f"legacy={sorted(legacy_ids)}")
    check("R8b no duplicate MN- IDs or proof ids",
          len(mn_ids) == len(set(mn_ids)) and
          len({p.get("id") if isinstance(p, dict) else None for p in proofs}) == len(proofs),
          f"mnIds={mn_ids}")

    # --- R9: footer surfaces the latest Lean verification re-run ---
    # Exact equality with latest.json: result, run file,
    # run_finished_utc and verify_file_sha256 prefix. Banner
    # presence AND wording must match the result (Cycle 8): ERROR
    # -> banner "verification status unconfirmed"; FAIL -> banner
    # "verification FAILED", lawful only when no formal proof still
    # claims verified; PASS -> no banner. The footer qualification
    # note must be present iff the latest run is not PASS. Missing /
    # malformed / SHA-mismatched latest.json FAILS R9 (the generator
    # refuses to ship in that case, so a committed page that fails R9
    # here is stale or hand-edited).
    latest_path = (Path(MODEL).resolve().parent.parent / "lean-test"
                   / "runs" / "latest.json")
    r9_ok = False
    r9_detail = ""
    try:
        latest = json.loads(latest_path.read_text(encoding="utf-8"))
        run_result = latest.get("result")
        run_file = latest.get("run_file")
        run_when = latest.get("run_finished_utc")
        lat_env = latest.get("environment", {})
        lat_sha = str(lat_env.get("verify_file_sha256", ""))
        model_env = model.get("environment", {})
        disk_sha = ""
        for _field, _rel in (("verify_file_sha256",
                              model_env.get("verify_file")),
                             ("test_file_sha256",
                              model_env.get("test_file"))):
            if _rel:
                import hashlib as _hl
                disk_sha = _hl.sha256(
                    (Path(MODEL).resolve().parent.parent / _rel
                     ).read_bytes()).hexdigest()
                if not (lat_env.get(_field) == model_env.get(_field)
                        == disk_sha):
                    raise ValueError(
                        f"latest.json {_field} mismatch: latest="
                        f"{str(lat_env.get(_field))[:12]} model="
                        f"{str(model_env.get(_field))[:12]} "
                        f"disk={disk_sha[:12]}")
        fm9 = re.search(
            r"Latest Lean verification re-run: <strong>(PASS|FAIL|ERROR)</strong>"
            r" — (\S+) \([^;]+; run_finished_utc ([^;]+); "
            r"verify_file_sha256 ([0-9a-f]{12})",
            html)
        banner_m = re.search(
            r'<div id="lean-check-banner"[^>]*>.*?Latest automated Lean '
            r"check: <strong>(PASS|FAIL|ERROR)</strong> \(([^)]+)\)"
            r" — (verification status unconfirmed|verification FAILED)\.",
            html, re.S)
        # Banner group(1) must equal the run result; group(2) must
        # equal run_finished_utc; the wording must match the result.
        # Cycle 10, Gemini Cycle 9 (c) Gap 3 / (a): the Cycle 8
        # code only ever checked group(3) — a banner claiming the
        # wrong result or the wrong timestamp passed. All three
        # groups are asserted now.
        expected_wording = {"ERROR": "verification status unconfirmed",
                            "FAIL": "verification FAILED"}.get(run_result)
        # PASS expects no banner at all, so there is no wording to
        # check; ERROR/FAIL require the banner with the exact wording.
        banner_wording_ok = (True if run_result == "PASS" else
                             bool(banner_m) and bool(expected_wording)
                             and banner_m.group(1) == run_result
                             and banner_m.group(2) == run_when
                             and banner_m.group(3) == expected_wording)
        # A FAIL banner is only lawful when no formal proof still
        # claims verified (Cycle 8 fail-closed build) AND no proof
        # with a formalisation still shows dimension 3 as "present"
        # (Cycle 10, Gemini Cycle 9 (c) Gap 2 — the generator
        # refuses a FAIL build on either condition, so R9 must
        # mirror both).
        still_verified = [f["id"] for f in model.get("formal_proofs", [])
                          if f.get("verification_status") == "verified"]
        dim3_present = [p["id"] for p in model.get("proofs", [])
                        if p.get("formalisation")
                        and p.get("evidence", {}).get(
                            "formal_lean_verification", {}).get("value")
                        == "present"]
        fail_banner_lawful = (run_result != "FAIL"
                              or (not still_verified
                                  and not dim3_present))
        banner_ok = ((run_result in ("FAIL", "ERROR")) == bool(banner_m)
                     and banner_wording_ok and fail_banner_lawful)
        # Footer qualification note present iff result != PASS.
        note_m = re.search(
            r"Note: the latest re-run (did not pass|FAILED) —",
            html)
        note_ok = (run_result != "PASS") == bool(note_m)
        if note_m and run_result != "PASS":
            note_ok = note_ok and (
                (run_result == "ERROR"
                 and note_m.group(1) == "did not pass")
                or (run_result == "FAIL"
                    and note_m.group(1) == "FAILED"))
        # Cycle 12, Gemini Cycle 11 (c) Defect 2: in the FAIL state
        # the banner and the footer note must say the per-proof
        # "Formal Lean verification" rows read "absent" and must NOT
        # claim "present" rows exist — there are none (the generator
        # refuses a FAIL build until every formalised proof's
        # dimension 3 is "absent"). The ERROR wording keeps its
        # "present" rows claim: in the ERROR state the proofs still
        # claim verified and the rows really are on the page.
        fail_text_ok = True
        fail_text_detail = ""
        if run_result == "FAIL":
            banner_full_m = re.search(
                r'<div id="lean-check-banner"[^>]*>(.*?)</div>',
                html, re.S)
            banner_full = banner_full_m.group(1) if banner_full_m else ""
            note_full_m = re.search(
                r"Note: the latest re-run FAILED —(.*?)</em>",
                html, re.S)
            note_full = note_full_m.group(0) if note_full_m else ""
            fail_text_ok = ("absent" in banner_full
                            and "present" not in banner_full
                            and "absent" in note_full
                            and "present" not in note_full)
            fail_text_detail = (f"FAIL banner text={'OK' if ('absent' in banner_full and 'present' not in banner_full) else 'WRONG'}; "
                                f"FAIL footer note text={'OK' if ('absent' in note_full and 'present' not in note_full) else 'WRONG'}")
        if (fm9 and fm9.group(1) == run_result
                and fm9.group(2) == run_file
                and fm9.group(3) == run_when
                and lat_sha.startswith(fm9.group(4))
                and banner_ok and note_ok and fail_text_ok):
            r9_ok = True
            r9_detail = (f"footer shows {run_result} — {run_file} "
                         f"({run_when}, sha {fm9.group(4)}…); "
                         f"banner {'present' if banner_m else 'absent'} "
                         f"with result wording; footer note "
                         f"{'present' if note_m else 'absent'} "
                         f"as required for {run_result}")
        else:
            r9_detail = (f"latest.json result={run_result} file={run_file} "
                         f"when={run_when} sha={lat_sha[:12]}; footer="
                         f"{fm9.groups() if fm9 else 'NOT FOUND'}; "
                         f"banner={'present' if banner_m else 'absent'} "
                         f"(required iff FAIL/ERROR, result + timestamp "
                         f"+ wording must match latest.json); banner "
                         f"groups={banner_m.groups() if banner_m else 'NONE'}; "
                         f"footer note={'present' if note_m else 'absent'} "
                         f"(required iff not PASS); still-verified proofs="
                         f"{still_verified}; dim3 still present="
                         f"{dim3_present}"
                         + (f"; {fail_text_detail}" if fail_text_detail else ""))
    except (OSError, ValueError) as e:
        r9_detail = f"latest.json unreadable or mismatched ({latest_path}): {e}"
    check("R9 footer latest Lean re-run matches latest.json exactly "
          "(result + run file + run_finished_utc + sha prefix; banner "
          "iff FAIL/ERROR with result + timestamp + wording; FAIL banner "
          "only when no proof still claims verified and no formalised "
          "proof's dim3 is still present; footer note iff not PASS)",
          r9_ok, r9_detail)

    # --- R10: checkTag matches the model (Cycle 10, (c) Gap 2) ---
    # The generator derives checkTag from the main proof's dimension
    # 3: "lean" iff "Formal Lean verification" is "present", else
    # "none". A hardcoded "lean" would keep a flipped proof under
    # the page's Lean filter.
    r10_ok = True
    r10_detail = []
    for p in proofs:
        if not isinstance(p, dict):
            continue
        main = main_proof.get(p.get("mnId"))
        if main is None:
            continue
        expected_tag = ("lean" if main["evidence"]
                        ["formal_lean_verification"]["value"] == "present"
                        else "none")
        if p.get("checkTag") != expected_tag:
            r10_ok = False
            r10_detail.append(
                f"{p.get('mnId')}: checkTag={p.get('checkTag')!r} "
                f"expected {expected_tag!r} (dim3="
                f"{main['evidence']['formal_lean_verification']['value']})")
    check("R10 checkTag matches the model (lean iff formal Lean "
          "verification present, else none)",
          r10_ok and len(proofs) == len(model["theorems"]),
          "; ".join(r10_detail) if r10_detail else
          f"{len(proofs)} proofs, checkTag derived from dim3")

    # --- R11: emitted JavaScript parses (Cycle 15, Gemini Cycle 15 (c)) ---
    # v14 shipped `euclid-lemma:{x:775,y:430}` — a JS SyntaxError
    # that broke the entire app UI in a browser — because no check
    # ever parsed the emitted JavaScript; the R8 regex only masked
    # it. Two mechanisms, both recorded in the detail:
    #   (1) if `node` is on PATH, node --check on the page's whole
    #       <script> block — a real JS parse of everything the
    #       browser will execute;
    #   (2) ALWAYS: json.loads of every emitted JSON data block
    #       (PROOFS, CONCEPTS, EDGES, POS, SHORT_LABEL) via
    #       extract_js_array — the data blocks are JSON by
    #       construction, so an unquoted key or a truncated block
    #       fails here even where node is unavailable (e.g. a minimal
    #       CI image). Either mechanism failing fails R11, and the
    #       generator refuses to ship (step 13 runs this suite).
    import shutil as _shutil
    import subprocess as _subprocess
    import tempfile as _tempfile
    r11_detail = []
    r11_ok = True
    _script_ms = re.findall(r"<script>(.*?)</script>", html, re.S)
    _node = _shutil.which("node")
    _tf_path = None
    if _node:
        try:
            with _tempfile.NamedTemporaryFile("w", suffix=".js",
                                              delete=False,
                                              encoding="utf-8") as _tf:
                _tf.write("\n".join(_script_ms))
                _tf_path = _tf.name
            _node_run = _subprocess.run([_node, "--check", _tf_path],
                                        capture_output=True, text=True)
            if _node_run.returncode != 0:
                r11_ok = False
                _err_lines = _node_run.stderr.strip().splitlines()
                r11_detail.append("node --check FAILED: "
                                  + (_err_lines[0] if _err_lines else ""))
            else:
                r11_detail.append(f"node --check OK "
                                  f"({len(_script_ms)} script block(s))")
        except OSError as _e:
            r11_ok = False
            r11_detail.append(f"node --check could not run: {_e}")
        finally:
            if _tf_path:
                try:
                    Path(_tf_path).unlink()
                except OSError:
                    pass
    else:
        r11_detail.append("node not on PATH — JS syntax check falls "
                          "back to JSON data-block parse only")
    for _var in ("PROOFS", "CONCEPTS", "EDGES", "POS", "SHORT_LABEL"):
        if extract_js_array(html, _var) is None:
            r11_ok = False
            r11_detail.append(f"{_var} block does not parse as JSON")
    check("R11 emitted JavaScript parses (node --check on <script> "
          "+ JSON parse of data blocks)",
          r11_ok and len(_script_ms) >= 1,
          "; ".join(r11_detail) if r11_detail else "no script block found")

    # --- R12: hero + Lean Centre copy derived from the model (Cycle 16,
    #       live-page fixes #1 and #2) ---
    # v15 shipped a hero saying "Four records" / "4 established proven
    # results" and a Lean Centre saying "the four classical theorems" /
    # "the five checks" beside a footer claiming 7 theorems and 8
    # formal proofs. The generator now derives all of it: hero counts
    # from len(theorems), Lean Centre counts from the formalised
    # theorems / formal proofs, the VerifyClassics examples from the
    # Lean file, the axiom audit from the latest run record. Assert the
    # derived strings are present and the four known-stale strings are
    # gone; the old v15 HTML fails this check.
    import datetime as _dt
    _NUMWORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five",
                 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
                 11: "eleven", 12: "twelve"}
    _nw = lambda n: _NUMWORDS.get(n, str(n))
    _n_thm = len(model["theorems"])
    _n_form = len({p["theorem_id"] for p in model["proofs"]
                   if p.get("formalisation")})
    _n_fml = len(model["formal_proofs"])
    r12_detail = []
    r12_ok = True
    if f"{_nw(_n_thm).capitalize()} records here are established results" not in html:
        r12_ok = False
        r12_detail.append("hero tagline does not carry the model theorem count")
    # Cycle 19 integration: the hero scope-strip is replaced by
    # the permanent status bar inside the sticky nav; title,
    # subtitle, manifesto and avatar are asserted here too.
    import html as _htmlmod12
    _norm12 = lambda _s: " ".join(_htmlmod12.unescape(_s).split())
    _html_norm = _norm12(re.sub(r"<[^>]+>", " ", html))
    if "<title>MATHNET — Mathematical Intelligence Network</title>" not in html:
        r12_ok = False
        r12_detail.append("page title is not MATHNET — Mathematical Intelligence Network")
    if '<h1 class="title">MATHNET</h1>' not in html:
        r12_ok = False
        r12_detail.append("hero H1 is not MATHNET")
    if "The Mathematical Intelligence Network" not in html:
        r12_ok = False
        r12_detail.append("hero subtitle line missing")
    if "A living map of only what has been proven." not in html:
        r12_ok = False
        r12_detail.append("subtitle 'A living map of only what has been proven.' missing")
    if 'class="scope-strip"' in html:
        r12_ok = False
        r12_detail.append("old hero scope-strip still present beside the status bar")
    # Status-bar derivations, recomputed from the model exactly as
    # the generator computes them (layer mapping documented in
    # build_prototype.py step 19 + the cycle log).
    def _layers12(t):
        _main = next(p for p in model["proofs"]
                     if p["theorem_id"] == t["id"]
                     and p["route_class"] == "main")
        _ev = _main["evidence"]
        return [_ev["established_proof_in_literature"]["value"] == "present",
                len(_main.get("proof") or []) >= 2,
                _ev["formal_lean_verification"]["value"] == "present",
                _ev["independent_reproduction"]["value"] == "present",
                _ev["peer_reviewed_publication"]["value"] == "present"]
    _depth12 = sum(sum(_layers12(t)) for t in model["theorems"]) / len(model["theorems"])
    _last12 = max(_dt.datetime.fromisoformat(
        v["timestamp"].replace("Z", "+00:00"))
        for v in model["verification_runs"])
    _last12_s = (f"{_last12:%-d %b %Y}, {_last12:%-I}:{_last12:%M}"
                 f"{'am' if _last12.hour < 12 else 'pm'} UTC")
    for _need in (f"<b>{_n_thm}</b> Established Proven Results",
                  "<b>0</b> Conjectures", "<b>0</b> Open Problems",
                  f"Average Evidence Depth: <b>{_depth12:.1f} of 5 layers</b>",
                  f"Last formal verification: <b>{_last12_s}</b>"):
        if _need not in html:
            r12_ok = False
            r12_detail.append(f"status bar missing derived item {_need!r}")
    _nav_a = html.find("<nav")
    _nav_b = html.find("</nav>", _nav_a)
    _sb = html.find('class="status-bar"')
    if not (_nav_a != -1 and _nav_a < _sb < _nav_b):
        r12_ok = False
        r12_detail.append("status bar is not inside the sticky nav")
    _manifesto = ("We do not host conjectures. We do not host open "
                  "problems. We do not host results that are "
                  "‘almost proven’ or ‘accepted by experts’. Every "
                  "node here has a complete, inspectable evidence "
                  "trail. Proposed frameworks stay proposed until "
                  "they earn the right to glow.")
    if _manifesto not in _html_norm:
        r12_ok = False
        r12_detail.append("manifesto text missing or altered")
    if html.count("data:image/webp;base64,") != 1:
        r12_ok = False
        r12_detail.append(f"avatar data URI embedded {html.count('data:image/webp;base64,')} times, expected exactly 1")
    _head_region = html[:html.find("<nav")] if "<nav" in html else ""
    if 'class="banzai-avatar"' not in _head_region \
            or 'aria-label="Banzai, the MATHNET mascot"' not in _head_region:
        r12_ok = False
        r12_detail.append("Banzai avatar missing from the header")
    if f"the {_nw(_n_form)} classical theorems" not in html:
        r12_ok = False
        r12_detail.append("Lean section-sub does not carry the formalised-theorem count")
    if f"VerifyClassics.lean — the {_nw(_n_fml)} checks" not in html:
        r12_ok = False
        r12_detail.append("VerifyClassics heading does not carry the formal-proof count")
    for _stale in ("four classical theorems", "the five checks",
                   "four results exists", "four theorems were type-checked",
                   "Four records here are established results",
                   "<b>4</b>&nbsp; established proven results"):
        if _stale in html:
            r12_ok = False
            r12_detail.append(f"stale copy still present: {_stale!r}")
    # The VerifyClassics <pre> must show every formal proof's
    # declaration, and the axiom audit <pre> every declaration's axiom
    # line — both derived from the Lean file / latest run, not from a
    # stale 5-example excerpt.
    _vc_m = re.search(r"VerifyClassics\.lean — the .*? checks</span></div>\s*<pre>(.*?)</pre>",
                      html, re.S)
    _ax_m = re.search(r"Axiom audit — #print axioms.*?</span></div>\s*<pre>(.*?)</pre>",
                      html, re.S)
    _decls = [f["mathlib_declaration"] for f in model["formal_proofs"]]
    if not _vc_m:
        r12_ok = False
        r12_detail.append("VerifyClassics code block not found")
    else:
        for _d in _decls:
            if _d not in _vc_m.group(1):
                r12_ok = False
                r12_detail.append(f"VerifyClassics block missing declaration {_d}")
    if not _ax_m:
        r12_ok = False
        r12_detail.append("axiom audit block not found")
    else:
        for _d in _decls:
            # Cycle 17 (Gemini Cycle 17 (e)1): a declaration with no
            # axioms is emitted as "'D' does not depend on any axioms"
            # (build_prototype.py step 14) — either phrasing proves the
            # declaration is audited; the old exact "depends on axioms:"
            # assertion falsely failed an axiom-free theorem.
            if (f"'{_d}' depends on axioms:" not in _ax_m.group(1)
                    and f"'{_d}' does not depend on any axioms" not in _ax_m.group(1)):
                r12_ok = False
                r12_detail.append(f"axiom audit missing declaration {_d}")
    # Run-date ver-box carries the latest run's date (same source as R9).
    try:
        _latest12 = json.loads(latest_path.read_text(encoding="utf-8"))
        _run_date12 = _dt.datetime.fromisoformat(
            _latest12.get("run_finished_utc", "")).strftime("%-d %b %Y")
        if f"{_run_date12} · two runs" not in html:
            r12_ok = False
            r12_detail.append(f"Run-date ver-box does not say {_run_date12}")
    except (OSError, ValueError) as _e:
        r12_ok = False
        r12_detail.append(f"latest.json unreadable for run date: {_e}")
    check("R12 hero + Lean Centre + status-bar copy derived from "
          "the model (counts, evidence depth, last verification, "
          "manifesto verbatim, avatar once, VerifyClassics "
          "examples, axiom audit, run date)",
          r12_ok,
          "; ".join(r12_detail) if r12_detail else
          f"{_n_thm} theorems, {_n_form} formalised, {_n_fml} formal proofs")

    # --- R13: graph geometry at default zoom (Cycle 16, live-page
    #       fix #3; Cycle 18 extension) ---
    # The v15 layout had the sqrt2 label + sub sitting on the bezout
    # node circle. The suite cannot use PIL (CI runs on ubuntu-latest
    # with no font files guaranteed), so widths are estimated with
    # font-realistic margins: 7.0px/char for 12.5px proportional sans
    # (the widest label measures 6.74px/char in DejaVu Sans 13px);
    # 6.1px/char for 10px mono and 6.7px/char for 10.5px mono —
    # monospace advance is 0.6em by definition (DejaVu Sans Mono
    # measures 6.02px at 10px, 6.62px at 11px). (The first R13 draft
    # used 6.5px/char for both mono sizes and false-positived on a
    # 0.75 x 0.5px corner graze between the euclid-lemma->bezout
    # "proved by" label and the sum sub — the PIL checker measures a
    # real 2.6px gap there.) The offline checker (cycle16-work/
    # verify_layout.py) measured the same layout with real DejaVu
    # metrics and found 0 problems. Assert: every label box inside
    # the 900x520 viewBox, no two label boxes from different nodes
    # overlap, no label box on another node's circle, every edge label
    # inside the viewBox and clear of node labels/circles. Cycle 18
    # (v16 live check found edge labels overlapping each other and
    # crossed by other lines in the crowded centre): edge-label
    # boxes must also not overlap each other, and no edge-label box
    # may be crossed by a DIFFERENT edge's line segment (slab-method
    # segment/AABB test; a label's own line passes behind its halo
    # by design and is excluded). Line-vs-circle crossings are still
    # NOT asserted: the one remaining crossing (sqrt2->fta through
    # bezout) is a known accepted residual — the line is drawn before
    # the nodes, so the bezout circle covers it.
    # Cycle 19 strengthening (the v17 live test found edge labels
    # struck through by lines and stacked on node titles that the
    # old metric called clean — a metric-vs-render gap): label
    # boxes move to glyph extents (baseline -0.8em .. +0.3em)
    # instead of the old centred approximations; every overlap /
    # crossing test inflates boxes by a 2-unit clearance margin;
    # and a NON-INCIDENT edge line crossing a node label/sub box
    # is now a hard violation (lines incident to the box's own
    # node are excluded — they necessarily pass its label zone,
    # where the paint-order halo masks them by design). The
    # edge-label halo CSS is asserted present.
    _pos = extract_js_array(html, "POS")
    _short = extract_js_array(html, "SHORT_LABEL") or {}
    _r13_detail = []
    _r13_ok = True
    if not isinstance(_pos, dict) or not _pos:
        _r13_ok = False
        _r13_detail.append("POS block missing or not a dict")
    else:
        _W_LBL, _W_SUB, _W_EDGE = 7.0, 6.1, 6.7
        # Cycle 19: glyph-extent boxes (renderer baselines: thm
        # title y+48 @12.5px, thm sub y+63 @10px, cpt title y+30
        # @12.5px, cpt sub y+44 @10px; extents baseline -0.8em ..
        # +0.3em, rounded outward) + a 2-unit clearance margin
        # on every overlap/crossing test.
        _M = 2.0

        def _ib(_b):
            return (_b[2] - _M, _b[3] - _M, _b[4] + _M, _b[5] + _M)

        def _ov(_a, _b):
            return (_a[0] < _b[2] and _b[0] < _a[2]
                    and _a[1] < _b[3] and _b[1] < _a[3])

        if "paint-order:stroke;stroke:#020304;stroke-width:4px" not in html:
            _r13_ok = False
            _r13_detail.append("edge-label halo CSS missing "
                               "(paint-order:stroke;stroke:#020304;"
                               "stroke-width:4px)")
        _boxes = []  # (kind, id, x0, y0, x1, y1, text)
        _circs = []  # (id, x, y, r)
        for _p in proofs:
            if not isinstance(_p, dict):
                continue
            _pid = _p["id"]
            _pt = _pos.get(_pid)
            if _pt is None:
                _r13_ok = False
                _r13_detail.append(f"POS missing theorem {_pid}")
                continue
            _lab = _short.get(_pid) or _p["title"].split(" — ")[0]
            _lw = len(_lab) * _W_LBL
            _boxes.append(("thm-label", _pid, _pt["x"] - _lw / 2, _pt["y"] + 38,
                           _pt["x"] + _lw / 2, _pt["y"] + 52, _lab))
            _sw = len(_p.get("field", "")) * _W_SUB
            _boxes.append(("thm-sub", _pid, _pt["x"] - _sw / 2, _pt["y"] + 55,
                           _pt["x"] + _sw / 2, _pt["y"] + 66, _p.get("field", "")))
            _circs.append((_pid, _pt["x"], _pt["y"], 30))
        for _c in concepts:
            if not isinstance(_c, dict):
                continue
            _lw = len(_c.get("label", "")) * _W_LBL
            _boxes.append(("cpt-label", _c["id"], _c["x"] - _lw / 2, _c["y"] + 20,
                           _c["x"] + _lw / 2, _c["y"] + 34, _c.get("label", "")))
            _sw = len(_c.get("sub", "")) * _W_SUB
            _boxes.append(("cpt-sub", _c["id"], _c["x"] - _sw / 2, _c["y"] + 36,
                           _c["x"] + _sw / 2, _c["y"] + 47, _c.get("sub", "")))
            _circs.append((_c["id"], _c["x"], _c["y"], 11))
        for _b in _boxes:
            if _b[2] < 0 or _b[4] > 900 or _b[3] < 0 or _b[5] > 520:
                _r13_ok = False
                _r13_detail.append(f"label out of viewBox: {_b[0]} {_b[1]} {_b[6]!r} "
                                   f"x[{_b[2]:.0f},{_b[4]:.0f}] y[{_b[3]:.0f},{_b[5]:.0f}]")
        for _i in range(len(_boxes)):
            for _j in range(_i + 1, len(_boxes)):
                _a, _b = _boxes[_i], _boxes[_j]
                if _a[1] == _b[1]:
                    continue
                if _ov(_ib(_a), (_b[2], _b[3], _b[4], _b[5])):
                    _r13_ok = False
                    _r13_detail.append(f"label overlap: {_a[0]} {_a[1]} {_a[6]!r} vs "
                                       f"{_b[0]} {_b[1]} {_b[6]!r}")
        def _box_circle(_b, _c):
            _cx = max(_b[0], min(_c[1], _b[2]))
            _cy = max(_b[1], min(_c[2], _b[3]))
            return (_cx - _c[1]) ** 2 + (_cy - _c[2]) ** 2 < _c[3] ** 2
        for _b in _boxes:
            for _c in _circs:
                if _c[0] == _b[1]:
                    continue
                if _box_circle(_ib(_b), _c):
                    _r13_ok = False
                    _r13_detail.append(f"label on node: {_b[0]} {_b[1]} {_b[6]!r} "
                                       f"overlaps node {_c[0]} r={_c[3]}")
        # Edge labels: position from POS + e[3..5] with the renderer's
        # defaults (frac 0.5, ox 0, oy -6); label text is e[2].
        def _node_xy(_eid):
            for _c in concepts:
                if isinstance(_c, dict) and _c["id"] == _eid:
                    return _c["x"], _c["y"]
            _pt = _pos.get(_eid)
            return (_pt["x"], _pt["y"]) if _pt else None
        _edge_boxes = []  # (edge, x0, y0, x1, y1) — Cycle 18 (i)/(ii)
        for _e in edges:
            if not isinstance(_e, list) or len(_e) < 6:
                continue
            _a_xy = _node_xy(_e[0])
            _b_xy = _node_xy(_e[1])
            if _a_xy is None or _b_xy is None:
                continue
            _frac = _e[3] if isinstance(_e[3], (int, float)) else 0.5
            _ox = _e[4] or 0
            _oy = _e[5] if isinstance(_e[5], (int, float)) else -6
            _lx = _a_xy[0] + (_b_xy[0] - _a_xy[0]) * _frac + _ox
            _ly = _a_xy[1] + (_b_xy[1] - _a_xy[1]) * _frac + _oy
            _lw = len(str(_e[2])) * _W_EDGE
            # Glyph extents for the 10.5px edge font: baseline
            # -0.8em .. +0.3em (Cycle 19; was +/-6 centred).
            _eb = (_lx - _lw / 2, _ly - 9, _lx + _lw / 2, _ly + 4)
            _edge_boxes.append((_e, _eb))
            if _eb[0] < 0 or _eb[2] > 900 or _eb[1] < 0 or _eb[3] > 520:
                _r13_ok = False
                _r13_detail.append(f"edge label out of viewBox: {_e[2]!r} at ({_lx:.0f},{_ly:.0f})")
            _ieb = (_eb[0] - _M, _eb[1] - _M, _eb[2] + _M, _eb[3] + _M)
            for _b in _boxes:
                if _ov(_ieb, (_b[2], _b[3], _b[4], _b[5])):
                    _r13_ok = False
                    _r13_detail.append(f"edge label {_e[2]!r} overlaps {_b[0]} {_b[1]} {_b[6]!r}")
            for _c in _circs:
                if _c[0] in (_e[0], _e[1]):
                    continue
                if _box_circle(_ieb, _c):
                    _r13_ok = False
                    _r13_detail.append(f"edge label {_e[2]!r} on node {_c[0]} r={_c[3]}")
        # Cycle 18 (i): no two edge-label boxes overlap (the v16 live
        # check's "uses/uses" stack — R13 never compared edge labels
        # to each other).
        for _i in range(len(_edge_boxes)):
            for _j in range(_i + 1, len(_edge_boxes)):
                _ei, _bi = _edge_boxes[_i]
                _ej, _bj = _edge_boxes[_j]
                if _ov((_bi[0] - _M, _bi[1] - _M, _bi[2] + _M, _bi[3] + _M), _bj):
                    _r13_ok = False
                    _r13_detail.append(
                        f"edge labels overlap: {_ei[2]!r} ({_ei[0]}->{_ei[1]}) "
                        f"vs {_ej[2]!r} ({_ej[0]}->{_ej[1]})")
        # Cycle 18 (ii): no edge-label box is crossed by a DIFFERENT
        # edge's line segment (slab-method segment/AABB test). The
        # label's own line is excluded — it passes behind the label's
        # halo by design.
        def _seg_hits_box(_x1, _y1, _x2, _y2, _bx0, _by0, _bx1, _by1):
            _dx, _dy = _x2 - _x1, _y2 - _y1
            _t0, _t1 = 0.0, 1.0
            for _p, _q in ((-_dx, _x1 - _bx0), (_dx, _bx1 - _x1),
                           (-_dy, _y1 - _by0), (_dy, _by1 - _y1)):
                if _p == 0:
                    if _q < 0:
                        return False
                else:
                    _t = _q / _p
                    if _p < 0:
                        _t0 = max(_t0, _t)
                    else:
                        _t1 = min(_t1, _t)
                    if _t0 > _t1:
                        return False
            return True
        for _e, _eb in _edge_boxes:
            for _o in edges:
                if not isinstance(_o, list) or len(_o) < 2 or _o is _e:
                    continue
                _oa = _node_xy(_o[0])
                _ob = _node_xy(_o[1])
                if _oa is None or _ob is None:
                    continue
                if _seg_hits_box(_oa[0], _oa[1], _ob[0], _ob[1],
                                 _eb[0] - _M, _eb[1] - _M,
                                 _eb[2] + _M, _eb[3] + _M):
                    _r13_ok = False
                    _r13_detail.append(
                        f"edge label {_e[2]!r} ({_e[0]}->{_e[1]}) crossed "
                        f"by line {_o[0]}->{_o[1]}")
        # Cycle 19 (iii): no NON-INCIDENT edge line may cross a
        # node label/sub box. Lines incident to the box's own
        # node are excluded (they necessarily pass its label
        # zone; the halo masks them by design). This is the
        # check whose absence let the v17 live test find lines
        # striking through node titles the old metric called
        # clean.
        for _b in _boxes:
            _ibx = _ib(_b)
            for _o in edges:
                if not isinstance(_o, list) or len(_o) < 2:
                    continue
                if _b[1] in (_o[0], _o[1]):
                    continue
                _oa = _node_xy(_o[0])
                _ob = _node_xy(_o[1])
                if _oa is None or _ob is None:
                    continue
                if _seg_hits_box(_oa[0], _oa[1], _ob[0], _ob[1],
                                 _ibx[0], _ibx[1], _ibx[2], _ibx[3]):
                    _r13_ok = False
                    _r13_detail.append(
                        f"line {_o[0]}->{_o[1]} crosses {_b[0]} "
                        f"{_b[1]} {_b[6]!r}")
    check("R13 graph geometry at default zoom (glyph-extent boxes + "
          "2-unit margin: labels in viewBox, no label overlap, no "
          "label on node, edge labels clear of nodes, each other "
          "and other lines, no non-incident line through a node "
          "label, edge-label halo present)",
          _r13_ok,
          "; ".join(_r13_detail) if _r13_detail else
          f"{len(_boxes) if isinstance(_pos, dict) and _pos else 0} label boxes, "
          f"{len(edges) if isinstance(edges, list) else 0} edge labels")

    # --- R14: graph interactivity present (Cycle 16, Jake's ask) ---
    # The old v15 HTML has none of these features, so it fails R14:
    # hover preview data + div, edge relationship labels + sources,
    # drag/highlight handlers. This is a code/data-presence check, not
    # a DOM interaction test — no headless browser exists on the
    # build VM, so the interaction logic itself is exercised by the
    # node test in cycle16-break-scripts/break_interactivity.py,
    # which runs the emitted dependencyChain against the real emitted
    # EDGES/PROOFS data.
    _TT_RELS = {"depends_on", "uses_definition", "proves_using",
                "generalises", "specialises", "enables"}
    r14_detail = []
    r14_ok = True
    for _frag in ('id="node-preview"', 'id="npv-title"', 'id="npv-plain"',
                  'id="npv-count"', 'id="edge-info"', 'id="ei-title"',
                  'id="ei-rel"', 'id="ei-src"',
                  "function dependencyChain", "function showNodePreview",
                  "function showEdgeInfo", "function startNodeDrag",
                  "function onNodeClick", "function clearHighlight",
                  "function hideNodePreview", "function hideEdgeInfo",
                  "edge-hit", "getScreenCTM", "suppressClick",
                  "mouseenter", "highlightChain",
                  # Cycle 17: touch node drag (mouse-only drag was the
                  # Cycle 17 verdict's honest limit) — the node
                  # touchstart hands a Touch to startNodeDrag and the
                  # window touchmove drives the same moveNodeDrag as
                  # the mouse path.
                  "startNodeDrag(ev.touches[0]",
                  "moveNodeDrag(ev.touches[0].clientX",
                  # Cycle 18: hover-preview placement clamp (the v16
                  # live check found the card clipped at the graph's
                  # left edge), mobile graph usability (MN-BL-17:
                  # narrow default view, pinch zoom, 1:1 pan,
                  # scroll pass-through class, panel scroll-into-
                  # view), node tap-target hit circles, and the
                  # node-label paint-order halo (STEP 4).
                  "function previewPlacement",
                  "function defaultView",
                  "function narrowGraph",
                  "function pinchView",
                  "function svgPointFromRect",
                  "graph-zoomed",
                  "scrollIntoView",
                  'setAttribute("class","hit")',
                  "paint-order:stroke;stroke:#020304;stroke-width:3.5px",
                  ".graph-stage{touch-action:pan-y}",
                  ".graph-stage.graph-zoomed{touch-action:none}",
                  ".node{touch-action:none}",
                  # Cycle 18b: narrow portrait re-layout — layout
                  # selection, narrow data blocks, viewBox switch,
                  # stage aspect-ratio (geometry itself is R16).
                  "function layoutFor",
                  "function graphLayout",
                  "var NARROW_VIEWBOX",
                  "var NARROW_POS",
                  "var NARROW_EDGE_POS",
                  "var NARROW_EDGE_LABEL",
                  'setAttribute("viewBox"',
                  ".graph-stage{height:auto;aspect-ratio:",
                  # Cycle 19: the three graph bugs + UX bundle.
                  # Bug 1: zoom buttons route through zoomBy
                  # (pinchView about the layout centre). Bug 2:
                  # pinch divide-by-zero guards. Bug 3: narrow
                  # default-zoom scroll no longer pans the graph.
                  "function zoomBy",
                  "zoomBy(1.2)",
                  "zoomBy(1/1.2)",
                  "pinch.d0>1",
                  "narrowGraph() && view.k <= defaultView().k + 0.01",
                  # Chain banner + stronger chain edges + panel
                  # reset + wider edge hit lines.
                  'id="chain-banner"',
                  'id="chain-clear"',
                  "function updateChainBanner",
                  "Highlighting ",
                  ".edge.chain",
                  "stroke-width:26",
                  "function resetPanel",
                  # Cursor-centred wheel zoom.
                  "addEventListener('wheel'",
                  # Explore counter.
                  'id="explore-count"',
                  "'Showing '",
                  # MN-BL-08 keyboard navigation.
                  'setAttribute("tabindex","0")',
                  'setAttribute("role","button")',
                  'setAttribute("aria-label"',
                  "'Escape'",
                  "_focusedNodeId",
                  # URL hash deep-linking.
                  "function parseHash",
                  "function applyHash",
                  "history.replaceState",
                  "hashchange",
                  "#proof=",
                  "#view=",
                  # Copy buttons + formal statement block.
                  "function copyText",
                  "navigator.clipboard",
                  "copy-btn",
                  'id="copy-formal"',
                  "Copy Lean statement",
                  "formal-lean",
                  # Builds-on / Used-by chips + ancestry links.
                  "Builds on",
                  "Used by",
                  "data-goto",
                  '"buildsOn"',
                  '"usedBy"',
                  "keepReturnScroll",
                  # Cycle 19 integration: lab/ai hash patterns,
                  # Lab filters, data-copy wiring.
                  "#view=(universe|explore|journey|lean|lab|ai)",
                  "#lab=(RL-",
                  "#ai=(AI-",
                  "function labFilter(",
                  "lab-filter-part",
                  "lab-filter-lean",
                  "data-copy",
                  "aria-current"):
        if _frag not in html:
            r14_ok = False
            r14_detail.append(f"missing: {_frag}")
    # Cycle 17 (Gemini Cycle 17 (e)2): proofCount is derived from the
    # model for EVERY theorem — expected_count = the number of proof
    # records whose theorem_id is this theorem. The old hardcoded
    # pythagoras == 3 check drifted silently the day a theorem gained
    # or lost an alternative proof.
    _expected_counts = {t["legacy_id"]: sum(1 for p in model["proofs"]
                                            if p["theorem_id"] == t["id"])
                        for t in model["theorems"]}
    for _p in proofs:
        if not isinstance(_p, dict):
            continue
        _pc = _p.get("proofCount")
        if not isinstance(_pc, int) or _pc < 1:
            r14_ok = False
            r14_detail.append(f"{_p.get('id')}: proofCount missing or < 1")
        elif _pc != _expected_counts.get(_p.get("id")):
            r14_ok = False
            r14_detail.append(f"{_p.get('id')}: proofCount={_pc}, expected "
                              f"{_expected_counts.get(_p.get('id'))} from the model")
    for _e in edges:
        if not isinstance(_e, list) or len(_e) != 8:
            r14_ok = False
            r14_detail.append(f"edge {_e} does not carry source + relationship (8 elements)")
            continue
        if not _e[6]:
            r14_ok = False
            r14_detail.append(f"edge {_e[0]}->{_e[1]}: source title empty")
        if _e[7] not in _TT_RELS:
            r14_ok = False
            r14_detail.append(f"edge {_e[0]}->{_e[1]}: relationship {_e[7]!r} not in §3.2.6 set")
    # Cycle 19: Builds-on / Used-by chip data and the formal
    # statement block are derived from the model — assert them
    # against the model for every theorem (a chip pointing at the
    # wrong theorem, or a stale Lean declaration, must fail here,
    # not in front of a reader).
    _legacy_of = {t["id"]: t["legacy_id"] for t in model["theorems"]}
    _main_of = {t["id"]: next(p for p in model["proofs"]
                              if p["theorem_id"] == t["id"]
                              and p["route_class"] == "main")
                for t in model["theorems"]}
    _fml_of = {f["id"]: f for f in model["formal_proofs"]}
    for _p in proofs:
        if not isinstance(_p, dict):
            continue
        _tid = _p.get("mnId")
        _exp_builds = sorted(
            _legacy_of[d["to_id"]] for d in model["dependencies"]
            if d["from_id"] == _tid and d["to_kind"] == "theorem")
        _got_builds = sorted(c.get("id") for c in _p.get("buildsOn", [])
                             if not c.get("concept"))
        if _got_builds != _exp_builds:
            r14_ok = False
            r14_detail.append(f"{_p.get('id')}: buildsOn theorems "
                              f"{_got_builds} != model {_exp_builds}")
        _exp_used = sorted(
            _legacy_of[d["from_id"]] for d in model["dependencies"]
            if d["to_id"] == _tid and d["from_kind"] == "theorem")
        _got_used = sorted(c.get("id") for c in _p.get("usedBy", []))
        if _got_used != _exp_used:
            r14_ok = False
            r14_detail.append(f"{_p.get('id')}: usedBy {_got_used} "
                              f"!= model {_exp_used}")
        _fml = _fml_of.get(_main_of[_tid].get("formalisation")) \
            if _tid in _main_of else None
        _formal = _p.get("formal")
        if _fml is None:
            if _formal is not None:
                r14_ok = False
                r14_detail.append(f"{_p.get('id')}: formal block "
                                  "present but the model has no "
                                  "formal proof for the main proof")
        elif not isinstance(_formal, dict) \
                or _formal.get("declaration") != _fml["mathlib_declaration"] \
                or _formal.get("leanSource") != _fml["lean_source"] \
                or _formal.get("file") != _fml["mathlib_file"] \
                or _formal.get("line") != _fml["mathlib_line"]:
            r14_ok = False
            r14_detail.append(f"{_p.get('id')}: formal block does "
                              "not match the model formal proof")
    check("R14 graph interactivity present (hover preview data + div, "
          "edge source + relationship, drag/highlight handlers)",
          r14_ok,
          "; ".join(r14_detail) if r14_detail else
          f"{len(proofs)} PROOFS with proofCount, {len(edges)} EDGES with source + relationship")

    # --- R15: field-filter parity (Cycle 18, Gemini Cycle 18 (d)1) ---
    # The geometric-series theorem shipped with field "Algebra"
    # beside an "Algebra & series" filter <option>: the filter uses
    # exact string equality, so selecting "Algebra & series" hid it,
    # and no check compared fields to options (363 model checks and
    # 15 prototype checks all passed). Assert the full chain:
    # model field == emitted PROOFS field, emitted field is one of
    # the page's filter <option> values, and the Explore
    # (#search-field) and Graph (#filter-field) selects carry the
    # SAME option set (drift between them would hide a theorem in
    # one view only). Option values are HTML-unescaped (&amp; -> &)
    # before comparison.
    # Cycle 19: the options are now DERIVED from the model's
    # fields by the generator, so the parity tightens to set
    # equality — set(options) == set(model fields) — and an
    # option no theorem uses FAILS (it can only be a stale or
    # hand-edited option now; the "added ahead of its first
    # theorem" allowance died with derivation). "All areas"
    # (value "all") must come first.
    def _select_options(_sel_id):
        _m = re.search(r'<select id="' + re.escape(_sel_id) +
                       r'"[^>]*>(.*?)</select>', html, re.S)
        if not _m:
            return None
        return [v.replace("&amp;", "&") for v in
                re.findall(r'<option value="([^"]*)"', _m.group(1))]
    _graph_opts = _select_options("filter-field")
    _explore_opts = _select_options("search-field")
    r15_detail = []
    r15_ok = True
    if _graph_opts is None or _explore_opts is None:
        r15_ok = False
        r15_detail.append(f"filter select missing: graph={_graph_opts} "
                          f"explore={_explore_opts}")
        _opts = []
    else:
        _opts = [o for o in _graph_opts if o != "all"]
        if sorted(_graph_opts) != sorted(_explore_opts):
            r15_ok = False
            r15_detail.append(f"filter option sets differ: graph="
                              f"{_graph_opts} explore={_explore_opts}")
    _model_fields = {t["legacy_id"]: t.get("field")
                     for t in model["theorems"]}
    for _p in proofs:
        if not isinstance(_p, dict):
            continue
        _f = _p.get("field")
        if _f != _model_fields.get(_p.get("id")):
            r15_ok = False
            r15_detail.append(f"{_p.get('id')}: page field {_f!r} != "
                              f"model field "
                              f"{_model_fields.get(_p.get('id'))!r}")
        if _f not in _opts:
            r15_ok = False
            r15_detail.append(f"{_p.get('id')} ({_p.get('mnId')}): field "
                              f"{_f!r} is not a filter option {_opts} — "
                              "the area filter would hide this theorem")
    _used = {_p.get("field") for _p in proofs if isinstance(_p, dict)}
    _unused = [o for o in _opts if o not in _used]
    # Cycle 19: set equality (options are derived from the model).
    _model_field_set = {t.get("field") for t in model["theorems"]}
    if set(_opts) != _model_field_set:
        r15_ok = False
        r15_detail.append(f"option set {sorted(_opts)} != model "
                          f"field set {sorted(_model_field_set)} — "
                          "options must be derived from the model")
    if _graph_opts and _graph_opts[0] != "all":
        r15_ok = False
        r15_detail.append(f"first filter option is "
                          f"{_graph_opts[0]!r}, expected 'all' "
                          "(\"All areas\" first)")
    check("R15 field-filter parity (options derived from the model: "
          "set equality, \"All areas\" first, model == page, both "
          "selects agree)",
          r15_ok,
          "; ".join(r15_detail) if r15_detail else
          f"{len(proofs)} fields, options == model fields {_opts}")

    # --- R16: narrow portrait layout geometry (Cycle 18b) ---
    # The Cycle 18 narrow view (k=1.95 centred on the desktop
    # layout) made labels readable but cropped 11 of 15 nodes off
    # a 390px screen. Cycle 18b gives the <=860px breakpoint its
    # own portrait viewBox + positions (model/narrow_layout.py).
    # R16 verifies the shipped narrow geometry the way R13
    # verifies desktop, with narrow metrics: conservative char
    # widths scaled from R13's (title 7.0px/char at 12.5px ->
    # 10.1 at 18px; sub 6.1 at 10px -> 10.1 at 16.5px; edge 6.7
    # at 10.5px -> 10.6 at 16.5px), label boxes at the narrow
    # baselines' extents, hit circles (r=34/26) as the
    # label-clearance circles (stricter than R13's halo radii —
    # a label inside another node's tap target would steal its
    # taps). Assert: every node positioned, every label box and
    # hit circle inside the narrow viewBox (with the fit-all
    # default view that is the all-nodes-visible proof), no
    # label overlap, no label on another node's hit circle, edge
    # labels inside the viewBox and clear of node labels, hit
    # circles, endpoint cores (r=19/11), each other and other
    # lines. Plus the shipped-CSS contract: the stage
    # aspect-ratio equals the narrow viewBox ratio (no letterbox)
    # and the narrow font sizes render at >=11px titles / >=10px
    # subs and edge labels on a 390px phone (stage 348px =
    # 390 - 40 wrap padding - 2 graph-box border). Line-vs-circle
    # crossings are NOT asserted (the accepted residual class —
    # lines draw before nodes, circles cover them; the Cycle 18b
    # search reports them for the record).
    # Cycle 19 strengthening (same metric-vs-render repair as
    # R13): glyph-extent boxes + 2-unit margin on every overlap /
    # crossing test; the narrow stage must NOT carry
    # max-height:92vh (dropped so the page scrolls naturally —
    # with the cap gone, 348/_NW is the honest rendered scale);
    # the edge-label halo and the widened narrow node-text halo
    # (5px) are asserted; and non-incident line-vs-node-label
    # crossings are BOUNDED (<= 88, the verified count at 13
    # theorems) rather than zero — in the two-column portrait
    # layout straight edges from lower rows to the concept band
    # must pass upper label zones, so zero is geometrically
    # impossible; the bound is a no-regression guard and the 5px
    # halo masks the glyphs (Cycle 20's elbow routing is the
    # structural cure).
    _npos = extract_js_array(html, "NARROW_POS")
    _nvb = extract_js_array(html, "NARROW_VIEWBOX")
    _nep = extract_js_array(html, "NARROW_EDGE_POS") or {}
    _nlab = extract_js_array(html, "NARROW_EDGE_LABEL") or {}
    _r16_detail = []
    _r16_ok = True
    if not isinstance(_npos, dict) or not _npos \
            or not isinstance(_nvb, dict) \
            or not isinstance(_nvb.get("w"), (int, float)) \
            or not isinstance(_nvb.get("h"), (int, float)):
        _r16_ok = False
        _r16_detail.append("NARROW_POS / NARROW_VIEWBOX missing or malformed")
    else:
        _NW, _NH = _nvb["w"], _nvb["h"]
        if not _NH > _NW:
            _r16_ok = False
            _r16_detail.append(f"narrow viewBox {_NW}x{_NH} is not portrait")
        _W_LBL_N, _W_SUB_N, _W_EDGE_N = 10.1, 10.1, 10.6
        # Cycle 19: glyph-extent boxes (baselines: thm title
        # y+48 @18px, thm sub y+63 @16.5px, cpt title y+30
        # @18px, cpt sub y+44 @16.5px; extents -0.8em..+0.3em)
        # + 2-unit margin, mirroring narrow_layout.py.
        _NM = 2.0
        _N_CROSSING_BOUND = 88

        def _nib(_b):
            return (_b[2] - _NM, _b[3] - _NM, _b[4] + _NM, _b[5] + _NM)

        def _nov(_a, _b):
            return (_a[0] < _b[2] and _b[0] < _a[2]
                    and _a[1] < _b[3] and _b[1] < _a[3])

        if "max-height:92vh" in html:
            _r16_ok = False
            _r16_detail.append("narrow stage still carries "
                               "max-height:92vh (Cycle 19 drops "
                               "the cap; the rendered-size maths "
                               "assumes it absent)")
        if "paint-order:stroke;stroke:#020304;stroke-width:4px" not in html:
            _r16_ok = False
            _r16_detail.append("edge-label halo CSS missing")
        if "font-size:18px;stroke-width:5px" not in html:
            _r16_ok = False
            _r16_detail.append("narrow node-text halo (5px) missing")
        _nboxes = []  # (kind, id, x0, y0, x1, y1, text)
        _ncircs = []  # (id, x, y, hit_r, core_r)
        for _p in proofs:
            if not isinstance(_p, dict):
                continue
            _pid = _p["id"]
            _pt = _npos.get(_pid)
            if _pt is None:
                _r16_ok = False
                _r16_detail.append(f"NARROW_POS missing theorem {_pid}")
                continue
            _lab = _short.get(_pid) or _p["title"].split(" — ")[0]
            _lw = len(_lab) * _W_LBL_N
            _nboxes.append(("thm-label", _pid, _pt["x"] - _lw / 2,
                            _pt["y"] + 33, _pt["x"] + _lw / 2,
                            _pt["y"] + 54, _lab))
            _sw = len(_p.get("field", "")) * _W_SUB_N
            _nboxes.append(("thm-sub", _pid, _pt["x"] - _sw / 2,
                            _pt["y"] + 49, _pt["x"] + _sw / 2,
                            _pt["y"] + 68, _p.get("field", "")))
            _ncircs.append((_pid, _pt["x"], _pt["y"], 34, 19))
        for _c in concepts:
            if not isinstance(_c, dict):
                continue
            _pt = _npos.get(_c["id"])
            if _pt is None:
                _r16_ok = False
                _r16_detail.append(f"NARROW_POS missing concept {_c['id']}")
                continue
            _lw = len(_c.get("label", "")) * _W_LBL_N
            _nboxes.append(("cpt-label", _c["id"], _pt["x"] - _lw / 2,
                            _pt["y"] + 15, _pt["x"] + _lw / 2,
                            _pt["y"] + 36, _c.get("label", "")))
            _sw = len(_c.get("sub", "")) * _W_SUB_N
            _nboxes.append(("cpt-sub", _c["id"], _pt["x"] - _sw / 2,
                            _pt["y"] + 30, _pt["x"] + _sw / 2,
                            _pt["y"] + 49, _c.get("sub", "")))
            _ncircs.append((_c["id"], _pt["x"], _pt["y"], 26, 11))
        for (_cid, _cx, _cy, _hr, _cr) in _ncircs:
            if _cx - _hr < 0 or _cx + _hr > _NW \
                    or _cy - _hr < 0 or _cy + _hr > _NH:
                _r16_ok = False
                _r16_detail.append(f"narrow node circle out of viewBox: "
                                   f"{_cid} at ({_cx},{_cy}) r={_hr}")
        for _b in _nboxes:
            if _b[2] < 0 or _b[4] > _NW or _b[3] < 0 or _b[5] > _NH:
                _r16_ok = False
                _r16_detail.append(f"narrow label out of viewBox: {_b[0]} "
                                   f"{_b[1]} {_b[6]!r} x[{_b[2]:.0f},{_b[4]:.0f}] "
                                   f"y[{_b[3]:.0f},{_b[5]:.0f}]")
        for _i in range(len(_nboxes)):
            for _j in range(_i + 1, len(_nboxes)):
                _a, _b = _nboxes[_i], _nboxes[_j]
                if _a[1] == _b[1]:
                    continue
                if _nov(_nib(_a), (_b[2], _b[3], _b[4], _b[5])):
                    _r16_ok = False
                    _r16_detail.append(f"narrow label overlap: {_a[0]} "
                                       f"{_a[1]} {_a[6]!r} vs {_b[0]} "
                                       f"{_b[1]} {_b[6]!r}")
        def _nbox_circle(_b, _cx, _cy, _r):
            _nx = max(_b[0], min(_cx, _b[2]))
            _ny = max(_b[1], min(_cy, _b[3]))
            return (_nx - _cx) ** 2 + (_ny - _cy) ** 2 < _r ** 2
        for _b in _nboxes:
            for (_cid, _cx, _cy, _hr, _cr) in _ncircs:
                if _cid == _b[1]:
                    continue
                if _nbox_circle(_nib(_b), _cx, _cy, _hr):
                    _r16_ok = False
                    _r16_detail.append(f"narrow label on node: {_b[0]} "
                                       f"{_b[1]} {_b[6]!r} overlaps node "
                                       f"{_cid} hit r={_hr}")
        def _nseg_hits_box(_x1, _y1, _x2, _y2, _bx0, _by0, _bx1, _by1):
            _dx, _dy = _x2 - _x1, _y2 - _y1
            _t0, _t1 = 0.0, 1.0
            for _p, _q in ((-_dx, _x1 - _bx0), (_dx, _bx1 - _x1),
                           (-_dy, _y1 - _by0), (_dy, _by1 - _y1)):
                if _p == 0:
                    if _q < 0:
                        return False
                else:
                    _t = _q / _p
                    if _p < 0:
                        _t0 = max(_t0, _t)
                    else:
                        _t1 = min(_t1, _t)
                    if _t0 > _t1:
                        return False
            return True
        _nedge_boxes = []
        for _e in edges:
            if not isinstance(_e, list) or len(_e) < 6:
                continue
            _a = _npos.get(_e[0])
            _b = _npos.get(_e[1])
            if _a is None or _b is None:
                continue
            _ep = _nep.get(f"{_e[0]}->{_e[1]}") or [0.5, 0, -10]
            _frac = _ep[0] if isinstance(_ep[0], (int, float)) else 0.5
            _ox = _ep[1] or 0
            _oy = _ep[2] if isinstance(_ep[2], (int, float)) else -10
            _lx = _a["x"] + (_b["x"] - _a["x"]) * _frac + _ox
            _ly = _a["y"] + (_b["y"] - _a["y"]) * _frac + _oy
            # Narrow label text: the NARROW_EDGE_LABEL abbreviation
            # where the generator emitted one (the 201-unit
            # "modern telling uses" has no valid portrait
            # placement), else the desktop e[2] text.
            _ltxt = _nlab.get(f"{_e[0]}->{_e[1]}") or str(_e[2])
            _lw = len(_ltxt) * _W_EDGE_N
            # Glyph extents for the 16.5px narrow edge font:
            # baseline -0.8em .. +0.3em (Cycle 19; was +/-10).
            _eb = (_lx - _lw / 2, _ly - 13, _lx + _lw / 2, _ly + 5)
            _nedge_boxes.append((_e, _eb))
            if _eb[0] < 0 or _eb[2] > _NW or _eb[1] < 0 or _eb[3] > _NH:
                _r16_ok = False
                _r16_detail.append(f"narrow edge label out of viewBox: "
                                   f"{_e[2]!r} ({_e[0]}->{_e[1]}) at "
                                   f"({_lx:.0f},{_ly:.0f})")
            _nieb = (_eb[0] - _NM, _eb[1] - _NM, _eb[2] + _NM, _eb[3] + _NM)
            for _b in _nboxes:
                if _nov(_nieb, (_b[2], _b[3], _b[4], _b[5])):
                    _r16_ok = False
                    _r16_detail.append(f"narrow edge label {_e[2]!r} "
                                       f"({_e[0]}->{_e[1]}) overlaps "
                                       f"{_b[0]} {_b[1]} {_b[6]!r}")
            for (_cid, _cx, _cy, _hr, _cr) in _ncircs:
                _r = _cr if _cid in (_e[0], _e[1]) else _hr
                if _nbox_circle(_nieb, _cx, _cy, _r):
                    _r16_ok = False
                    _r16_detail.append(f"narrow edge label {_e[2]!r} "
                                       f"({_e[0]}->{_e[1]}) on node "
                                       f"{_cid} r={_r}")
        for _i in range(len(_nedge_boxes)):
            for _j in range(_i + 1, len(_nedge_boxes)):
                _ei, _bi = _nedge_boxes[_i]
                _ej, _bj = _nedge_boxes[_j]
                if _nov((_bi[0] - _NM, _bi[1] - _NM,
                         _bi[2] + _NM, _bi[3] + _NM), _bj):
                    _r16_ok = False
                    _r16_detail.append(f"narrow edge labels overlap: "
                                       f"{_ei[2]!r} ({_ei[0]}->{_ei[1]}) "
                                       f"vs {_ej[2]!r} "
                                       f"({_ej[0]}->{_ej[1]})")
        for _e, _eb in _nedge_boxes:
            for _o in edges:
                if not isinstance(_o, list) or len(_o) < 2 or _o is _e:
                    continue
                _oa = _npos.get(_o[0])
                _ob = _npos.get(_o[1])
                if _oa is None or _ob is None:
                    continue
                if _nseg_hits_box(_oa["x"], _oa["y"], _ob["x"], _ob["y"],
                                  _eb[0] - _NM, _eb[1] - _NM,
                                  _eb[2] + _NM, _eb[3] + _NM):
                    _r16_ok = False
                    _r16_detail.append(f"narrow edge label {_e[2]!r} "
                                       f"({_e[0]}->{_e[1]}) crossed by "
                                       f"line {_o[0]}->{_o[1]}")
        # Cycle 19: non-incident line-vs-node-label crossings,
        # bounded (see the header note — zero is geometrically
        # impossible with straight portrait edges; the bound is
        # the no-regression guard, the 5px halo masks glyphs).
        _ncross = 0
        for _b in _nboxes:
            _ibx = _nib(_b)
            for _o in edges:
                if not isinstance(_o, list) or len(_o) < 2:
                    continue
                if _b[1] in (_o[0], _o[1]):
                    continue
                _oa = _npos.get(_o[0])
                _ob = _npos.get(_o[1])
                if _oa is None or _ob is None:
                    continue
                if _nseg_hits_box(_oa["x"], _oa["y"], _ob["x"], _ob["y"],
                                  _ibx[0], _ibx[1], _ibx[2], _ibx[3]):
                    _ncross += 1
        if _ncross > _N_CROSSING_BOUND:
            _r16_ok = False
            _r16_detail.append(f"narrow line-vs-node-label crossings "
                               f"{_ncross} exceed the Cycle 19 bound "
                               f"{_N_CROSSING_BOUND}")
        # Shipped-CSS contract: stage aspect-ratio == viewBox
        # ratio (no letterbox) and rendered sizes at 390px.
        _ar = re.search(r"\.graph-stage\{height:auto;aspect-ratio:"
                        r"(\d+)/(\d+)[;}]", html)
        if not _ar:
            _r16_ok = False
            _r16_detail.append("narrow .graph-stage aspect-ratio rule missing")
        elif (int(_ar.group(1)), int(_ar.group(2))) != (_NW, _NH):
            _r16_ok = False
            _r16_detail.append(f"stage aspect-ratio {_ar.group(1)}/"
                               f"{_ar.group(2)} != narrow viewBox "
                               f"{_NW}/{_NH} — the stage would letterbox")
        _css = re.search(r"@media \(max-width:860px\)\{\s*"
                         r"\.node text\{font-size:([\d.]+)px[^}]*\}\s*"
                         r"\.node \.sub\{font-size:([\d.]+)px\}\s*"
                         r"\.edge-label\{font-size:([\d.]+)px\}", html)
        if not _css:
            _r16_ok = False
            _r16_detail.append("narrow label font-size rules missing")
        else:
            _s390 = 348 / _NW
            _rt = float(_css.group(1)) * _s390
            _rs = float(_css.group(2)) * _s390
            _re = float(_css.group(3)) * _s390
            if _rt < 11 or _rs < 10 or _re < 10:
                _r16_ok = False
                _r16_detail.append(f"rendered sizes at 390px below "
                                   f"target: titles {_rt:.2f}px "
                                   f"(>=11), subs {_rs:.2f}px (>=10), "
                                   f"edge labels {_re:.2f}px (>=10)")
    check("R16 narrow portrait layout (glyph-extent boxes + 2-unit "
          "margin: all nodes + labels in the narrow viewBox, no "
          "overlaps, edge labels clear, line-vs-label crossings "
          "within bound, no max-height cap, halos present, stage "
          "aspect-ratio matches, rendered sizes at 390px)",
          _r16_ok,
          "; ".join(_r16_detail) if _r16_detail else
          f"{len(_npos) if isinstance(_npos, dict) else 0} narrow "
          f"positions, viewBox "
          f"{_nvb.get('w') if isinstance(_nvb, dict) else '?'}x"
          f"{_nvb.get('h') if isinstance(_nvb, dict) else '?'}, "
          f"line-vs-label crossings {_ncross if isinstance(_npos, dict) and _npos else '?'}"
          f" (bound 88)")
    # --- R17: Research Lab segregation + honesty (Cycle 19
    #       integration) ---
    # The Lab publishes Jake's own unrefereed preprints beside the
    # established collection; the segregation is the truth bar.
    # Assert: RL ids and MN ids never reference each other; the
    # Lab strip counts derive from research-preprints.json alone;
    # the banner is verbatim; every card carries its paper_ref,
    # mapped Lean chip, derived empirical chip, "Human peer
    # review: None yet", the full statement, and its Lean code
    # block where a bundle exists; RL-036 states its compile
    # failure; the quarantine regexes match nowhere in Lab data
    # or region; Lab filter options equal the derived sets.
    import html as _htmlmod
    _norm = lambda _s: " ".join(_htmlmod.unescape(_s).split())

    def _region(_start, _end):
        _a = html.find(_start)
        if _a == -1:
            return ""
        _b = html.find(_end, _a)
        return html[_a:_b if _b != -1 else len(html)]

    _lab_region = _region('id="view-lab"', 'id="view-ai"')
    _ai_region = _region('id="view-ai"', "<footer>")
    _model_text = Path(MODEL).read_text(encoding="utf-8")
    _lab_path = Path(MODEL).resolve().parent / "research-preprints.json"
    _ai_path = Path(MODEL).resolve().parent / "ai-breakthroughs.json"
    r17_detail = []
    r17_ok = True
    try:
        _lab_data = json.loads(_lab_path.read_text(encoding="utf-8"))
        _lab_items = _lab_data["items"]
        _lab_text = _lab_path.read_text(encoding="utf-8")
    except (OSError, ValueError, KeyError) as _e:
        _lab_items, _lab_text = [], ""
        r17_ok = False
        r17_detail.append(f"research-preprints.json unreadable: {_e}")
    if not _lab_region:
        r17_ok = False
        r17_detail.append("Research Lab view missing from the page")
    if re.search(r"RL-\d{3}", _model_text):
        r17_ok = False
        r17_detail.append("canonical model references an RL id")
    if re.search(r"MN-(THM|PRF|FML|VRF|SRC|DEP|CON)-\d{6}", _lab_text):
        r17_ok = False
        r17_detail.append("lab data references an MN id")
    _lab_ids = [i.get("id") for i in _lab_items]
    if len(_lab_ids) != len(set(_lab_ids)) or any(
            not re.fullmatch(r"RL-\d{3}", x or "") for x in _lab_ids):
        r17_ok = False
        r17_detail.append(f"lab ids malformed/duplicate: {_lab_ids}")
    _n_lab_lean = sum(1 for i in _lab_items
                      if i["verification"]["lean_bundle"] != "none")
    _lab_norm = _norm(re.sub(r"<[^>]+>", " ", _lab_region))
    for _need in (f"{len(_lab_items)} preprints",
                  f"{_n_lab_lean} with Lean bundles",
                  "0 human-refereed"):
        if _need not in _lab_norm:
            r17_ok = False
            r17_detail.append(f"lab strip missing {_need!r}")
    _banner = ("AUTHOR'S RESEARCH PREPRINTS — NOT HUMAN-REFEREED. "
               "These results are from Jake Riley's working manuscript "
               "'From Grokking to Geometry'. They are strictly "
               "separated from MATHNET's established classical "
               "collection and have NOT undergone independent human "
               "peer review. They are published here so anyone can "
               "check them.")
    if _banner not in _lab_norm:
        r17_ok = False
        r17_detail.append("lab banner text missing/altered")
    if "Research Lab (Unrefereed)" not in html:
        r17_ok = False
        r17_detail.append("nav label 'Research Lab (Unrefereed)' missing")
    for _pat in (r"\bNQE\b", r"Theorem\s+8\.7\b",
                 r"Jensen\s+stability", r"Theorem\s+8\b"):
        if re.search(_pat, _lab_region, re.I) \
                or re.search(_pat, _lab_text, re.I):
            r17_ok = False
            r17_detail.append(f"quarantine regex {_pat} matched in "
                              "lab data/region")

    def _lean_chip(i):
        _b = i["verification"]["lean_bundle"]
        if _b == "compiled":
            return "Compiled" if i["id"] == "RL-039" \
                else "Compiled — algebraic core"
        if _b == "present_not_compiled":
            return "Present — does not compile as published"
        return "None"

    def _emp_chip(t):
        t = str(t or "")
        _head = t[:80]
        if t.startswith("No dedicated check"):
            return "No dedicated check"
        if "FALSIFIED" in t:
            return "Falsified in part"
        if "falsifier TRIGGERED" in t:
            return "Refined — falsifier triggered"
        if "(OPEN)" in t:
            return "Open in part"
        if "REFINED" in _head:
            return "Refined"
        if "CONFIRMED" in _head:
            return "Confirmed"
        if "MEASURED" in _head or t.startswith("Measured"):
            return "Measured"
        if "verified" in t[:160]:
            return "Confirmed"
        return "See detail"

    _card_by_id = {}
    for _c in re.split(r'(?=<article class="lab-card" id="lab-)',
                       _lab_region):
        _m = re.search(r'id="lab-(RL-\d{3})"', _c)
        if _m:
            _card_by_id[_m.group(1)] = _c
    if len(_card_by_id) != len(_lab_items):
        r17_ok = False
        r17_detail.append(f"{len(_card_by_id)} lab cards rendered, "
                          f"{len(_lab_items)} items in data")
    for _i in _lab_items:
        _c = _card_by_id.get(_i["id"], "")
        _cn = _norm(re.sub(r"<[^>]+>", " ", _c))
        if _i["verification"]["human_refereed"] is not False:
            r17_ok = False
            r17_detail.append(f"{_i['id']}: human_refereed is not false")
        for _need in (_i["paper_ref"], "Human peer review: None yet",
                      f"Lean bundle: {_lean_chip(_i)}",
                      "Empirical checks: "
                      + _emp_chip(_i["verification"]["empirical_checks"]),
                      _norm(_i["statement_plain"]),
                      _norm(_i["statement"])):
            if _need not in _cn:
                r17_ok = False
                r17_detail.append(f"{_i['id']}: card missing "
                                  f"{_need[:60]!r}")
        if _i["id"] == "RL-036" \
                and "does not compile as published" not in _cn:
            r17_ok = False
            r17_detail.append("RL-036 card does not state the "
                              "compile failure")
        if _i["verification"]["lean_bundle"] != "none" \
                and ("data-copy=" not in _c or "<pre" not in _c):
            r17_ok = False
            r17_detail.append(f"{_i['id']}: Lean code block/copy "
                              "missing")
    _lab_parts = sorted({re.search(r"(\d+)\.", i["paper_ref"]).group(1)
                         for i in _lab_items})
    _part_opts = _select_options("lab-filter-part")
    if _part_opts is None \
            or [o for o in _part_opts if o != "all"] != _lab_parts:
        r17_ok = False
        r17_detail.append(f"lab part filter options {_part_opts} "
                          f"!= derived {_lab_parts}")
    _lean_opts = _select_options("lab-filter-lean")
    _lean_vals = sorted({i["verification"]["lean_bundle"]
                         for i in _lab_items})
    if _lean_opts is None \
            or sorted(o for o in _lean_opts if o != "all") != _lean_vals:
        r17_ok = False
        r17_detail.append(f"lab lean filter options {_lean_opts} "
                          f"!= derived {_lean_vals}")
    check("R17 Research Lab segregation + honesty (disjoint ids, "
          "counts exclude preprints, banner verbatim, per-item "
          "chips + statements, quarantine regexes, RL-036 "
          "failure stated)",
          r17_ok,
          "; ".join(r17_detail) if r17_detail else
          f"{len(_lab_items)} preprints, {_n_lab_lean} with Lean "
          "bundles, 0 human-refereed")

    # --- R18: AI/SI Breakthroughs guards (Cycle 19 integration) ---
    # Breakthroughs are documented milestones, not proofs: schema
    # complete, two distinct sources, honest status, sourced
    # numbers only, Banzai bubbles verbatim and claim-free,
    # segregation from the proof surfaces, no proof language.
    r18_detail = []
    r18_ok = True
    try:
        _ai_data = json.loads(_ai_path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as _e:
        _ai_data = []
        r18_ok = False
        r18_detail.append(f"ai-breakthroughs.json unreadable: {_e}")
    if not _ai_region:
        r18_ok = False
        r18_detail.append("AI/SI Breakthroughs view missing")
    _STATUSES = {"peer-reviewed", "preprint", "industry report",
                 "competition result"}
    _STATUS_LABEL = {"peer-reviewed": "Peer-reviewed",
                     "preprint": "Preprint",
                     "industry report": "Industry report",
                     "competition result": "Competition result"}
    _REQ = ("id", "year", "title", "people", "organisation",
            "what_happened", "why_it_matters", "banzai_line",
            "key_numbers", "status", "primary_source",
            "corroborating_source", "caveats")
    _ai_ids = []
    _years = []
    for _e in _ai_data:
        _eid = _e.get("id", "?")
        _ai_ids.append(_eid)
        _years.append(_e.get("year"))
        for _f in _REQ:
            if _f not in _e or (_f != "caveats" and not _e[_f]):
                r18_ok = False
                r18_detail.append(f"{_eid}: field {_f} missing/empty")
        _pu = (_e.get("primary_source") or {}).get("url", "")
        _cu = (_e.get("corroborating_source") or {}).get("url", "")
        if not (_pu.startswith("http") and _cu.startswith("http")) \
                or _pu == _cu:
            r18_ok = False
            r18_detail.append(f"{_eid}: source URLs missing/not "
                              "distinct")
        if _e.get("status") not in _STATUSES:
            r18_ok = False
            r18_detail.append(f"{_eid}: status {_e.get('status')!r} "
                              "not in enum")
        for _k in _e.get("key_numbers") or []:
            _ref = _k.get("source_ref", "")
            _am = re.fullmatch(r"additional_sources\[(\d+)\]", _ref or "")
            _ok_ref = _ref in ("primary_source", "corroborating_source") \
                or (_am and int(_am.group(1))
                    < len(_e.get("additional_sources") or []))
            if not _k.get("label") or not _k.get("value") or not _ok_ref:
                r18_ok = False
                r18_detail.append(f"{_eid}: key number {_k} unresolved")
        _line = _e.get("banzai_line") or ""
        if not _line or len(_line.split()) > 25:
            r18_ok = False
            r18_detail.append(f"{_eid}: banzai_line empty or >25 words")
        _kn_text = " ".join(str(_k.get("label", "")) + " "
                            + str(_k.get("value", ""))
                            for _k in _e.get("key_numbers") or [])
        for _num in re.findall(r"\d[\d,.]*", _line):
            if _num not in _kn_text:
                r18_ok = False
                r18_detail.append(f"{_eid}: banzai_line digit {_num} "
                                  "not in key_numbers")
    if len(_ai_ids) != len(set(_ai_ids)) or any(
            not re.fullmatch(r"AI-\d{3}", x or "") for x in _ai_ids):
        r18_ok = False
        r18_detail.append(f"ai ids malformed/duplicate: {_ai_ids}")
    if _years != sorted(_years) or any(
            not isinstance(y, int) or not (1900 <= y <= 2100)
            for y in _years):
        r18_ok = False
        r18_detail.append(f"ai years not chronological/in-range: "
                          f"{_years}")
    if re.search(r"AI-\d{3}", _model_text):
        r18_ok = False
        r18_detail.append("canonical model references an AI id")
    _outside_ai = html.replace(_ai_region, "", 1) if _ai_region else html
    if re.search(r"AI-\d{3}", _outside_ai):
        r18_ok = False
        r18_detail.append("an AI id appears outside the "
                          "Breakthroughs view")
    if re.search(r"MN-(THM|PRF|FML|VRF|SRC|DEP|CON)-\d{6}", _ai_region):
        r18_ok = False
        r18_detail.append("an MN id appears in the Breakthroughs view")
    _ai_low = _ai_region.lower()
    for _bad in ("verified proof", "lean-verified", "mathnet-verified"):
        if _bad in _ai_low:
            r18_ok = False
            r18_detail.append(f"breakthrough section contains "
                              f"{_bad!r}")
    if "documented milestones, not proofs" not in _ai_low:
        r18_ok = False
        r18_detail.append("breakthrough intro disclaimer missing")
    _ai_by_id = {}
    for _c in re.split(r'(?=<article class="ai-card" id="ai-)',
                       _ai_region):
        _m = re.search(r'id="ai-(AI-\d{3})"', _c)
        if _m:
            _ai_by_id[_m.group(1)] = _c
    if len(_ai_by_id) != len(_ai_data):
        r18_ok = False
        r18_detail.append(f"{len(_ai_by_id)} breakthrough cards "
                          f"rendered, {len(_ai_data)} entries in data")
    for _e in _ai_data:
        _c = _ai_by_id.get(_e["id"], "")
        _cn = _norm(re.sub(r"<[^>]+>", " ", _c))
        _bm = re.search(r'<div class="speech-bubble"><p>(.*?)</p></div>',
                        _c, re.S)
        if not _bm or _norm(_bm.group(1)) != _norm(_e["banzai_line"]):
            r18_ok = False
            r18_detail.append(f"{_e['id']}: rendered bubble != "
                              "banzai_line")
        if 'class="banzai-avatar"' not in _c:
            r18_ok = False
            r18_detail.append(f"{_e['id']}: Banzai avatar missing "
                              "on card")
        if _STATUS_LABEL.get(_e["status"], "") not in _cn:
            r18_ok = False
            r18_detail.append(f"{_e['id']}: status chip missing")
        if _e.get("caveats") and _norm(_e["caveats"]) not in _cn:
            r18_ok = False
            r18_detail.append(f"{_e['id']}: caveats not rendered")
        for _u in (_e["primary_source"]["url"],
                   _e["corroborating_source"]["url"]):
            if f'href="{_u}"' not in _c:
                r18_ok = False
                r18_detail.append(f"{_e['id']}: source link {_u} "
                                  "missing")
    check("R18 AI/SI Breakthroughs guards (schema, two distinct "
          "sources, status enum, sourced numbers, Banzai bubbles "
          "verbatim, segregation, no proof language)",
          r18_ok,
          "; ".join(r18_detail) if r18_detail else
          f"{len(_ai_data)} breakthroughs, bubbles verbatim, "
          "sources linked")

except Exception as exc:  # the suite fails with a named check, never crashes
    check("suite_error", False, f"{type(exc).__name__}: {exc}")

print()
if fails:
    print(f"RESULT: {len(fails)} FAILING CHECK(S): {fails}")
    sys.exit(1)
print("RESULT: ALL CHECKS PASS")

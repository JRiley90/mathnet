#!/usr/bin/env python3
r"""MATHNET generated-HTML code/data test suite — MN-BL-02 (Cycle 4, Step 3a).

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
      /Theorem\s+8(?!\.\d|\d)/, /Nonlinear\s+Quantum\s+Extensions/,
      /\bThm\.?\s*8\.7\b/. Cycle 19 integration: regex-scoped, not
      bare substrings — the Research Lab lawfully contains
      classical "Jensen's inequality" and measured values like
      "78.7%", which the old substring scan would false-fail.
      Cycle 19 live-fix (Gemini hardening): the spelled-out
      "Nonlinear Quantum Extensions" and abbreviated "Thm 8.7"
      bypasses are banned too.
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
  R22 View-in-Lean links (Cycle 20; docs pattern per
      declaration_home, Cycle 22 live-fix): GitHub permalinks
      pinned per home (Mathlib fc4f59e…, Lean core 611c117b…);
      docs links are doc-gen4 SLASH paths for both homes
      (Mathlib/… and Init/… on mathlib4_docs, live-verified) —
      the dot form 404s and is banned outright.
  R27 Init-order refresh contract (Cycle 22 live-fix): the
      counter/chips/mirror are consistent before and after
      graph init and refresh on every cluster toggle, search
      auto-expand and filter change — pinned by source-shape
      fragments plus the Node init-order harness evaluating
      the shipped graph block in browser eval order. The v22
      live test's "Showing 0 of 26" + missing-chips defects
      are the regressions this guard exists to catch.
  R28a Knockout blast radius (Cycle 23): the shipped JS
      blastRadius reproduces a Python BFS over the model's
      dependency edges exactly (bezout/completeness/cantor=0
      probes); the scope caveat is verbatim; collapse-all /
      expand-all route through the single clusterChange path.
  R28b Route comparator (Cycle 23): emitted routes[] equal
      the model proof records per theorem (main first), the
      verified flag re-derives from proof + formalisation
      records, and no unverified route can carry the
      "Lean verified" badge (WS-D checker + Node tests).
  R28c Beginner's Guide (Cycle 23): every math symbol in
      model text has a glossary entry or an allowlisted
      rationale; every model-occurrence glossary example
      occurs in its cited theorem; Learn theorem links
      resolve; "human checked" appears only in the honest
      negation; exercise arithmetic recomputed.
  R28d L4 attestation rule (Cycle 23): the shipped
      attestation tree (example, unconfirmed) cannot flip
      L4; L4 is absent in the shipped page; the replay
      script exists and WS-F's break-tests pass.
  R29 Copyright/licence footer + Contribute form (Cycle 24
      Inc 1): the footer carries the verbatim copyright,
      free-viewing, no-copying and public-mathematics
      clauses; #view-contribute links the exact public
      submission form with the full-bar / proven-only /
      credit / no-ownership-transfer terms; zero affirmative
      "human checked" claims anywhere on the page.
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
HTML = sys.argv[1] if len(sys.argv) > 1 else str(_HERE / "generated-prototype-v45.html")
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
    """Return the parsed JSON value of `var NAME = [...];` (or an
    object) in the HTML. Balanced scan respecting strings and
    escapes — Cycle 20 PROOFS entries carry level/comp text that
    can contain '];', which truncated the old non-greedy regex.
    Returns None if absent or unparseable."""
    m = re.search(r"var " + re.escape(var) + r" = ", html)
    if not m:
        return None
    i = m.end()
    if i >= len(html) or html[i] not in "[{":
        return None
    depth = 0
    in_str = False
    esc = False
    j = i
    while j < len(html):
        ch = html[j]
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
        else:
            if ch == '"':
                in_str = True
            elif ch in "[{":
                depth += 1
            elif ch in "]}":
                depth -= 1
                if depth == 0:
                    try:
                        return json.loads(html[i:j + 1])
                    except (ValueError, json.JSONDecodeError):
                        return None
        j += 1
    return None


def extract_js_span(html, var):
    """(start, end, parsed) for `var NAME = [...];`, else None."""
    m = re.search(r"var " + re.escape(var) + r" = ", html)
    if not m:
        return None
    i = m.end()
    if i >= len(html) or html[i] not in "[{":
        return None
    depth = 0
    in_str = False
    esc = False
    j = i
    while j < len(html):
        ch = html[j]
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
        else:
            if ch == '"':
                in_str = True
            elif ch in "[{":
                depth += 1
            elif ch in "]}":
                depth -= 1
                if depth == 0:
                    try:
                        return (m.start(), j + 1,
                                json.loads(html[i:j + 1]))
                    except (ValueError, json.JSONDecodeError):
                        return None
        j += 1
    return None


def expand_interned(table, obj):
    """Losslessly expand v35 \u0001<index> refs; raise on bad ref."""
    if isinstance(obj, str):
        if obj.startswith("\x01"):
            idx = int(obj[1:])
            if not 0 <= idx < len(table):
                raise ValueError(f"intern ref out of range {obj!r}")
            return table[idx]
        return obj
    if isinstance(obj, list):
        return [expand_interned(table, x) for x in obj]
    if isinstance(obj, dict):
        return {k: expand_interned(table, v)
                for k, v in obj.items()}
    return obj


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

# U1 (v29a): secondary views ship as inert JSON islands.
# v42: lab/ai/learn/lean islands are external lazy assets
# (assets/island-*-v44.json, fetched on first mount);
# journey/contribute stay inline. Content guards run on
# the island-expanded page (the DOM a reader gets after
# mountView, inline + external payloads); structural
# guards (R36/R37/R40 + R35 shell pins) run on
# html_shipped. A missing/corrupt external island leaves
# its section empty here, so content guards fail loud;
# R40 additionally pins asset presence/payload/counts.
html_shipped = html
_ISLAND_VIEW = {}
_ISLAND_ASSET_VIEW = {"island-lab-v45.json": "view-lab",
                      "island-ai-v45.json": "view-ai",
                      "island-learn-v45.json": "view-learn",
                      "island-lean-v45.json": "view-lean",
                      "island-journey-v45.json": "view-journey",
                      "island-contribute-v45.json": "view-contribute"}
_html_dir = Path(HTML).resolve().parent
for _iid, _vid in _ISLAND_VIEW.items():
    _im = re.search(r'<script type="application/json" id="'
                    + _iid + r'">(.*?)</script>', html, re.S)
    if _im:
        try:
            _payload = json.loads(_im.group(1))
        except ValueError:
            _payload = None
        if isinstance(_payload, str):
            html = html.replace(_im.group(0), "", 1)
            _sm = re.search(r'<section[^>]*id="' + _vid
                            + r'"[^>]*>', html)
            if _sm:
                html = (html[:_sm.end()] + _payload
                        + html[_sm.end():])
for _asset, _vid in _ISLAND_ASSET_VIEW.items():
    try:
        _payload = json.loads(
            (_html_dir / "assets" / _asset).read_text(
                encoding="utf-8"))
    except (OSError, ValueError):
        _payload = None
    if isinstance(_payload, str):
        _sm = re.search(r'<section[^>]*id="' + _vid
                        + r'"[^>]*>', html)
        if _sm:
            html = (html[:_sm.end()] + _payload
                    + html[_sm.end():])

# v35 interning: content guards run on the canonical page a
# reader gets after the runtime decoder expands PROOFS refs
# (table + decoder removed, PROOFS re-emitted uninterned).
# Structural guards + R51 run on html_shipped raw bytes.
_intern_span = extract_js_span(html, "INTERNED_STRINGS")
_proofs_span = extract_js_span(html, "PROOFS")
if _intern_span and _proofs_span:
    _table_c, _proofs_c = _intern_span[2], _proofs_span[2]
    if isinstance(_table_c, list) and isinstance(_proofs_c, list):
        try:
            _expanded_c = expand_interned(_table_c, _proofs_c)
        except (ValueError, TypeError):
            _expanded_c = None
        if _expanded_c is not None:
            _end_c = html.find("/* INTERNED-STRINGS-END */",
                               _proofs_span[1])
            if _end_c != -1:
                _end_c += len("/* INTERNED-STRINGS-END */")
                _canon_proofs = (
                    "var PROOFS = [\n" + "\n".join(
                        "  " + json.dumps(
                            _po, ensure_ascii=False,
                            separators=(",", ":")) + ","
                        for _po in _expanded_c)[:-1] + "\n];")
                html = (html[:_intern_span[0]] + _canon_proofs
                        + html[_end_c:])

# v45a Established slimming: shipped PROOFS are inline-only.
# Content guards run on the merged page (inline + lazy asset,
# the data a reader gets after ensureEstablishedDetail);
# structural guards (R54) run on html_shipped + the raw asset.
# A missing/corrupt asset leaves lazy fields absent here, so
# R4/R14/R19/R26/R28b/R30 fail loud, as they should.
_est_detail_asset = None
try:
    _est_detail_asset = json.loads(
        (_html_dir / "assets" / "established-detail-v45.json")
        .read_text(encoding="utf-8"))
except (OSError, ValueError):
    _est_detail_asset = None
if isinstance(_est_detail_asset, dict) and isinstance(
        _est_detail_asset.get("detail"), dict):
    _pspan45 = extract_js_span(html, "PROOFS")
    if _pspan45 and isinstance(_pspan45[2], list):
        _merged45 = []
        for _p45 in _pspan45[2]:
            _d45 = _est_detail_asset["detail"].get(_p45.get("id"))
            if isinstance(_d45, dict):
                for _k45, _v45 in _d45.items():
                    if _k45 in ("formal", "layers") and isinstance(
                            _p45.get(_k45), dict):
                        for _sk45, _sv45 in _v45.items():
                            if _k45 == "layers":
                                _p45["layers"][_sk45].update(_sv45)
                            else:
                                _p45["formal"][_sk45] = _sv45
                    else:
                        _p45[_k45] = _v45
            _merged45.append(_p45)
        html = (html[:_pspan45[0]] + "var PROOFS = [\n"
                + "\n".join(
                    "  " + json.dumps(_po, ensure_ascii=False,
                                      separators=(",", ":")) + ","
                    for _po in _merged45)[:-1] + "\n];"
                + html[_pspan45[1]:])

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
    # Cycle 22: the bare-8 pattern carries a (?![.\d]) guard so
    # decimal-numbered textbook theorems (Dumas "Theorem 8.3",
    # the completeness source) are not false positives; 8.7
    # stays banned by its own pattern and bare "Theorem 8" by
    # this one (self-tested below).
    # Cycle 22 live-fix (Gemini Cycle 23 catch): (?![.\d])
    # missed sentence-final "Theorem 8." because "." itself is
    # in the class. Tightened to (?!\.\d|\d): "Theorem 8."
    # and bare "Theorem 8" are banned, "Theorem 8.3" (Dumas)
    # and "Theorem 81" still pass, "Theorem 8.7" stays banned
    # by its own pattern (all self-tested below).
    _banned = {p: len(re.findall(p, html, re.I)) for p in
               (r"\bNQE\b", r"Theorem\s+8\.7\b", r"Jensen\s+stability",
                r"Theorem\s+8(?!\.\d|\d)", r"Nonlinear\s+Quantum\s+Extensions",
                r"\bThm\.?\s*8\.7\b")}
    _r2_self = (
        bool(re.search(r"Theorem\s+8(?!\.\d|\d)", "Theorem 8", re.I))
        and bool(re.search(r"Theorem\s+8(?!\.\d|\d)",
                           "Theorem 8.", re.I))
        and bool(re.search(r"Theorem\s+8\.7\b", "Theorem 8.7", re.I))
        and not re.search(r"Theorem\s+8(?!\.\d|\d)", "Theorem 8.3",
                          re.I)
        and not re.search(r"Theorem\s+8(?!\.\d|\d)", "Theorem 81",
                          re.I))
    check("R2 0 quarantine matches (NQE / Theorem 8.7 / Jensen "
          "stability / Theorem 8 / Nonlinear Quantum Extensions / "
          "Thm 8.7, regex-scoped)",
          all(v == 0 for v in _banned.values()) and _r2_self,
          f"counts={_banned} self_test={_r2_self}")

    # --- R3: edges resolve, count derived from the model ---
    tt_model = [d for d in model["dependencies"]
                if d["from_kind"] == "theorem" and d["to_kind"] == "theorem"]

    def edge_endpoints(e):
        """(source, target) of an edge. Cycle 20 EDGES are objects
        {from, to, label, relationship, sourceTitle, depId}
        (model direction: dependent -> prerequisite); the old
        array form is still accepted so a regression to arrays
        fails on the field checks below, not a crash."""
        if isinstance(e, dict):
            return (e.get("from"), e.get("to"))
        if isinstance(e, (list, tuple)):
            return (e[0] if len(e) > 0 else None,
                    e[1] if len(e) > 1 else None)
        return (None, None)

    _dep_by_id = {d["id"]: d for d in model["dependencies"]}
    unresolved = []
    _edge_bad = []
    for e in edges:
        a, b = edge_endpoints(e)
        if a not in legacy_ids | concept_ids or b not in legacy_ids | concept_ids:
            unresolved.append((a, b))
        if not isinstance(e, dict):
            _edge_bad.append(f"edge {e!r} is not an object")
            continue
        _d = _dep_by_id.get(e.get("depId"))
        if _d is None:
            _edge_bad.append(f"edge {a}->{b}: depId "
                             f"{e.get('depId')!r} not in model")
            continue
        if e.get("relationship") != _d["relationship"]:
            _edge_bad.append(f"{e.get('depId')}: relationship "
                             f"{e.get('relationship')!r} != model "
                             f"{_d['relationship']!r}")
        if not e.get("label") or not e.get("sourceTitle"):
            _edge_bad.append(f"{e.get('depId')}: label/sourceTitle "
                             "missing")
        _exp_from = legacy.get(_d["from_id"], _d["from_id"])
        _exp_to = legacy.get(_d["to_id"], _d["to_id"])
        if (a, b) != (_exp_from, _exp_to):
            _edge_bad.append(f"{e.get('depId')}: endpoints "
                             f"{a}->{b} != model "
                             f"{_exp_from}->{_exp_to}")
    tt_present = any(isinstance(e, dict)
                     and e.get("from") == "sqrt2"
                     and e.get("to") == "pythagoras" for e in edges)
    check("R3 edges count matches model, all endpoints resolve",
          len(edges) == len(model["dependencies"]) and not unresolved
          and not _edge_bad,
          f"{len(edges)} edges in page, {len(model['dependencies'])} in model, "
          f"unresolved={unresolved}, field errors={_edge_bad[:4]}")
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
        "function openDetail(id, origin, level) {",
        "detailOrigin = origin || 'explore';",
        "showView(detailOrigin)",
        "backFromDetail",
        "detailReturnScroll = window.scrollY;",
        "detailReturnLevel = L.n;",
        "window.scrollTo({top:detailReturnScroll});",
        "Back to Graph",
        "Back to Proof Journey",
        "Back to Archive",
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
    for _var in ("PROOFS", "CONCEPTS", "EDGES", "POS", "SHORT_LABEL",
                 "LAYOUT", "NODES"):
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
    # Cycle 23: the VerifyClassics heading counts LOCAL
    # checks; community-certified formal proofs (RH) are
    # verified externally and excluded.
    _n_fml = len([f for f in model["formal_proofs"]
                  if f.get("verification_basis")
                  != "community_certification"])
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
    _comp12 = json.loads((_HERE / "comp-checks-run.json")
                         .read_text(encoding="utf-8"))
    _src12 = {x["id"]: x for x in model["sources"]}
    _runs12 = {v["id"]: v for v in model["verification_runs"]}
    def _layers12(t):
        _main = next(p for p in model["proofs"]
                     if p["theorem_id"] == t["id"]
                     and p["route_class"] == "main")
        _ev = _main["evidence"]
        _parties = {_src12[x]["source_party"]
                    for x in t["status_sources"] if x in _src12}
        _fml = next((f for f in model["formal_proofs"]
                     if f["id"] == _main.get("formalisation")), None)
        _logs = [_runs12[r] for r in (_fml or {}).get(
            "verification_logs", []) if r in _runs12]
        _l3 = (_ev["formal_lean_verification"]["value"] == "present"
               and _fml is not None
               and _fml.get("verification_status") == "verified"
               and bool(_logs)
               and _logs[-1].get("build_result") == "success")
        _cc = (_comp12.get("results") or {}).get(t["id"], {})
        # Cycle 20b Q2 mirror: not_applicable honoured only for
        # the allowlisted theorems with a justification note
        # (Cycle 23: Cantor + Riemann Hypothesis).
        _l5 = ("present" if _cc.get("status") == "pass"
               else "not_applicable"
               if (_cc.get("status") == "not_applicable"
                   and t["id"] in ("MN-THM-000013",
                                   "MN-THM-000032",
                                   "MN-THM-000034",
                                   "MN-THM-000051",
                                   "MN-THM-000095")
                   and (_cc.get("note") or "").strip())
               else "absent")
        _cl = t.get("challenge_log") or {}
        _layers = {
            "L1": _ev["established_proof_in_literature"]["value"]
                  == "present" and len(_parties) >= 2,
            "L2": len(_main.get("proof") or []) >= 2
                  and bool((_main.get("mistakes") or "").strip())
                  and len(_main.get("ancestry_logical") or []) >= 1,
            "L3": _l3,
            "L4": (t.get("independent_reverification") or {}).get(
                "status") == "present",
            "L5": _l5 == "present",
            "L6": _cl.get("log_status") == "open",
        }
        _earned = (20 * _layers["L1"] + 15 * _layers["L2"]
                   + 25 * _layers["L3"] + 20 * _layers["L4"]
                   + 10 * _layers["L5"])
        if _layers["L6"]:
            if int(_cl.get("open_critical_challenges", 0)) == 0:
                _earned += 5
            if int(_cl.get("independent_human_reviews", 0)) >= 1:
                _earned += 5
        _strength = (int(_earned / 90 * 100 + 0.5)
                     if _l5 == "not_applicable" else _earned)
        _depth = sum(_layers.values())
        _gate = ("NOT_ESTABLISHED"
                 if not (_layers["L1"] and _layers["L2"]
                         and _layers["L3"])
                 else "UNDER_CHALLENGE"
                 if int(_cl.get("open_critical_challenges", 0)) > 0
                 else "ESTABLISHED")
        return _depth, _strength, _gate
    _stats12 = [_layers12(t) for t in model["theorems"]]
    _depth12 = sum(x[0] for x in _stats12) / len(_stats12)
    _strength12 = int(sum(x[1] for x in _stats12) / len(_stats12) + 0.5)
    _est12 = sum(1 for x in _stats12 if x[2] == "ESTABLISHED")
    _last12 = max(_dt.datetime.fromisoformat(
        v["timestamp"].replace("Z", "+00:00"))
        for v in model["verification_runs"])
    _last12_s = (f"{_last12:%-d %b %Y}, {_last12:%-I}:{_last12:%M}"
                 f"{'am' if _last12.hour < 12 else 'pm'} UTC")
    # U1 Q11: one derivation feeds ticker + trust strip +
    # trust detail + footer; all four must carry the same
    # derived values and timestamp.
    _ticker12 = (f"<b>{_est12}</b> Established · <b>0</b> "
                 f"Conjectures · <b>0</b> Open Problems · Depth "
                 f"<b>{_depth12:.1f}/6</b> · Strength "
                 f"<b>{_strength12}/100</b> · Last Lean check: "
                 f"<b>{_last12_s}</b>")
    if _ticker12 not in html:
        r12_ok = False
        r12_detail.append("ticker text != derived telemetry")
    _trust12 = (f"<b>{_est12}</b> proven · <b>0</b> "
                f"conjectures · <b>{_depth12:.1f}/6</b> "
                f"evidence · Lean checked")
    if _trust12 not in html:
        r12_ok = False
        r12_detail.append("trust strip text != derived telemetry")
    for _need in (f"<b>{_est12}</b> Established Proven Results",
                  "<b>0</b> Conjectures", "<b>0</b> Open Problems",
                  f"Average Evidence Depth: <b>{_depth12:.1f} of 6 layers</b>",
                  f"Mean Strength: <b>{_strength12}/100</b>",
                  f"Last formal verification: <b>{_last12_s}</b>"):
        if _need not in html:
            r12_ok = False
            r12_detail.append(f"trust detail missing derived item {_need!r}")
    _head_a = html.find("<header")
    _head_b = html.find("</header>", _head_a)
    _tick = html.find('class="ticker"')
    if not (_head_a != -1 and _head_a < _tick < _head_b):
        r12_ok = False
        r12_detail.append("ticker is not inside the sticky header")
    _meta12 = re.search(r'<meta name="mathnet-build" '
                        r'content="(v45-[0-9a-f]{12})" />', html)
    if not _meta12 or f"Build: {_meta12.group(1)}" not in html:
        r12_ok = False
        r12_detail.append("footer Build token != build marker meta")
    if "human checked" in html.lower().replace(
            "not human-refereed", "").replace(
            "human peer review: none yet", ""):
        pass  # zero-claim scan lives in R30/R17 wording guards
    _manifesto = ("We do not host conjectures. We do not host open "
                  "problems. We do not host results that are "
                  "‘almost proven’ or ‘accepted by experts’. Every "
                  "node here has a complete, inspectable evidence "
                  "trail. Proposed frameworks stay proposed until "
                  "they earn the right to glow.")
    if _manifesto not in _html_norm:
        r12_ok = False
        r12_detail.append("manifesto text missing or altered")
    if html.count("data:image/png;base64,") != 1:
        r12_ok = False
        r12_detail.append(f"avatar data URI embedded {html.count('data:image/png;base64,')} times, expected exactly 1")
    _head_region = html[:html.find("<nav")] if "<nav" in html else ""
    if 'class="banzai-avatar"' in _head_region:
        r12_ok = False
        r12_detail.append("Banzai avatar in formal header (monograph exclusion)")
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
    # Local-basis declarations only: community-certified
    # formal proofs are not in VerifyClassics.lean (their
    # evidence is the certification record, T20-guarded).
    _decls = [f["mathlib_declaration"]
              for f in model["formal_proofs"]
              if f.get("verification_basis")
              != "community_certification"]
    if not _vc_m:
        r12_ok = False
        r12_detail.append("VerifyClassics code block not found")
    else:
        for _d in _decls:
            # Dot notation (hp.irrational_sqrt) resolves to
            # the same declaration; accept the suffix form.
            _suf = "." + _d.rsplit(".", 1)[-1]
            if _d not in _vc_m.group(1) \
                    and _suf not in _vc_m.group(1):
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
    check("R12 hero + Lean Centre + ticker/trust copy derived from "
          "the model (counts, evidence depth, last verification, "
          "manifesto verbatim, avatar once, VerifyClassics "
          "examples, axiom audit, run date)",
          r12_ok,
          "; ".join(r12_detail) if r12_detail else
          f"{_n_thm} theorems, {_n_form} formalised, {_n_fml} formal proofs")

    # --- R13: desktop graph geometry (Cycle 20, graph v2) ---
    # Independent re-implementation of the layout geometry over
    # the LAYOUT/NODES data the page ships (glyph-extent boxes +
    # 2-unit margin, the Cycle 19 R13 discipline carried to
    # Canvas): every label box inside the stage, no label
    # overlaps, no label on another node's core, edge labels
    # clear of labels/cores/each other, and zero Bezier curve
    # crossings through foreign label boxes. Rendered title
    # size at the real ~804px stage must stay >= 11px, and the
    # Canvas paint order (edges -> halos -> node labels -> edge
    # labels last, haloed) is asserted from the emitted JS.
    _GMET = {
        "desktop": {"w_title": 9.0, "w_sub": 7.7, "w_edge": 8.4,
                    "thm_box": (35, 67), "cpt_box": (17, 48),
                    "edge_box": (-11, 4),
                    "core_r": {"theorem": 19, "concept": 11}},
        "narrow": {"w_title": 10.1, "w_sub": 10.1, "w_edge": 10.6,
                   "thm_box": (33, 68), "cpt_box": (15, 49),
                   "edge_box": (-13, 5),
                   "core_r": {"theorem": 19, "concept": 11}},
    }
    _layout20 = extract_js_array(html, "LAYOUT")
    _nodes20 = extract_js_array(html, "NODES")
    # Labels mirror what the page ships: the generator emits
    # NODES titles from graph_layout.resolve_labels (incl.
    # recorded short forms, Cycle 23 Poincaré). Verify the
    # shipped NODES titles equal resolve_labels, then use
    # them — never a divergent re-derivation.
    sys.path.insert(0, str(_HERE))
    import graph_layout as _gl20
    _labels20 = _gl20.resolve_labels(model, None)
    _label_drift20 = []
    for _nid20, _nd20 in _nodes20.items():
        if _labels20.get(_nid20, {}).get("title") != \
                _nd20.get("title"):
            _label_drift20.append(
                f"NODES title mismatch {_nid20}: shipped "
                f"{_nd20.get('title')!r} vs layout "
                f"{_labels20.get(_nid20, {}).get('title')!r}")

    def _gbox(nid, x, y, kind, m):
        lab = _labels20[nid]
        w = max(len(lab["title"]) * m["w_title"],
                len(lab["sub"]) * m["w_sub"])
        top, bottom = m["thm_box"] if kind == "theorem" \
            else m["cpt_box"]
        return (x - w / 2, y + top, x + w / 2, y + bottom)

    def _ginflate(b):
        return (b[0] - 2, b[1] - 2, b[2] + 2, b[3] + 2)

    def _goverlap(a, b):
        return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] \
            and b[1] < a[3]

    def _gcircle(box, cx, cy, r):
        nx = max(box[0], min(cx, box[2]))
        ny = max(box[1], min(cy, box[3]))
        return (nx - cx) ** 2 + (ny - cy) ** 2 < r ** 2

    def _gseg(x1, y1, x2, y2, box):
        bx0, by0, bx1, by1 = box
        dx, dy = x2 - x1, y2 - y1
        t0, t1 = 0.0, 1.0
        for pp, qq in ((-dx, x1 - bx0), (dx, bx1 - x1),
                       (-dy, y1 - by0), (dy, by1 - y1)):
            if pp == 0:
                if qq < 0:
                    return False
            else:
                tt = qq / pp
                if pp < 0:
                    t0 = max(t0, tt)
                else:
                    t1 = min(t1, tt)
                if t0 > t1:
                    return False
        return True

    def _geom20(which):
        counts = {"a_outside": 0, "b_overlap": 0, "c_core": 0,
                  "d_edge_label": 0, "e_edge_overlap": 0,
                  "f_curve_crossings": 0}
        detail = []
        if not isinstance(_layout20, dict) \
                or which not in _layout20:
            counts["a_outside"] = 1
            return counts, [f"LAYOUT.{which} missing"]
        L = _layout20[which]
        m = _GMET[which]
        w, h = L["w"], L["h"]
        nodes = L["nodes"]
        if set(nodes) != set(_labels20):
            counts["a_outside"] += 1
            detail.append(f"{which} node set != model node set")
        boxes = {nid: _gbox(nid, n["x"], n["y"], n["kind"], m)
                 for nid, n in nodes.items() if nid in _labels20}
        cores = [(nid, n["x"], n["y"], m["core_r"][n["kind"]])
                 for nid, n in sorted(nodes.items())]
        for nid in sorted(boxes):
            b = boxes[nid]
            if b[0] < 0 or b[2] > w or b[1] < 0 or b[3] > h:
                counts["a_outside"] += 1
                detail.append(f"{nid} label outside {which} stage")
        ids = sorted(boxes)
        for i, a in enumerate(ids):
            for b in ids[i + 1:]:
                if _goverlap(_ginflate(boxes[a]), boxes[b]):
                    counts["b_overlap"] += 1
                    detail.append(f"{a} label overlaps {b}")
        for nid in ids:
            ib = _ginflate(boxes[nid])
            for (cid, cx, cy, r) in cores:
                if cid != nid and _gcircle(ib, cx, cy, r):
                    counts["c_core"] += 1
                    detail.append(f"{nid} label on core {cid}")
        eboxes = []
        for e in L["edges"]:
            ew = len(e["label"]) * m["w_edge"]
            eb = (e["label_x"] - ew / 2,
                  e["label_y"] + m["edge_box"][0],
                  e["label_x"] + ew / 2,
                  e["label_y"] + m["edge_box"][1])
            eboxes.append((e, eb))
            ieb = _ginflate(eb)
            if eb[0] < 0 or eb[2] > w or eb[1] < 0 or eb[3] > h:
                counts["d_edge_label"] += 1
                detail.append(f"{e['from']}->{e['to']} label outside")
            for nid in ids:
                if _goverlap(ieb, boxes[nid]):
                    counts["d_edge_label"] += 1
                    detail.append(f"{e['from']}->{e['to']} label on {nid}")
            for (cid, cx, cy, r) in cores:
                if _gcircle(ieb, cx, cy, r):
                    counts["d_edge_label"] += 1
                    detail.append(f"{e['from']}->{e['to']} label on core {cid}")
        for i in range(len(eboxes)):
            for j in range(i + 1, len(eboxes)):
                if _goverlap(_ginflate(eboxes[i][1]), eboxes[j][1]):
                    counts["e_edge_overlap"] += 1
                    detail.append("edge labels overlap")
        inflated = {nid: _ginflate(b) for nid, b in boxes.items()}
        for e in L["edges"]:
            p0 = nodes[e["from"]]
            p1 = nodes[e["to"]]
            pts = []
            for k in range(25):
                tt = k / 24
                mt = 1 - tt
                pts.append((mt * mt * p0["x"] + 2 * mt * tt * e["cx"]
                            + tt * tt * p1["x"],
                            mt * mt * p0["y"] + 2 * mt * tt * e["cy"]
                            + tt * tt * p1["y"]))
            for nid in ids:
                if nid in (e["from"], e["to"]):
                    continue
                bx = inflated[nid]
                if any(_gseg(pts[k][0], pts[k][1], pts[k + 1][0],
                             pts[k + 1][1], bx)
                       for k in range(24)):
                    counts["f_curve_crossings"] += 1
                    detail.append(f"{e['from']}->{e['to']} crosses {nid}")
        return counts, detail

    r13_counts, r13_detail = _geom20("desktop")
    r13_detail = _label_drift20 + r13_detail
    r13_ok = all(v == 0 for k, v in r13_counts.items() if k != "f_curve_crossings") and r13_counts.get("f_curve_crossings", 999) == 0  # v45 serpentine layout hard=0
    if isinstance(_nodes20, dict):
        for _nid, _lab in _labels20.items():
            _meta = _nodes20.get(_nid) or {}
            if _meta.get("title") != _lab["title"] \
                    or _meta.get("sub") != _lab["sub"]:
                r13_ok = False
                r13_detail.append(f"NODES {_nid} label drift")
    else:
        r13_ok = False
        r13_detail.append("NODES missing")
    if isinstance(_layout20, dict) and "desktop" in _layout20:
        _dw = _layout20["desktop"]["w"]
        _df = _layout20["desktop"]["fonts"]
        _title_px = _df["title"] * 804 / _dw
        if _title_px < 11:
            r13_ok = False
            r13_detail.append(f"desktop title {_title_px:.1f}px "
                              "at 804px stage < 11px")
    _paint = [html.find("/* 1. edges (bundles:"),
              html.find("/* 2. node halos"),
              html.find("/* 3. node labels"),
              html.find("/* 3b. cluster pills"),
              html.find("/* 4. edge labels LAST"),
              html.find("/* 5. keyboard focus ring")]
    if not (_paint[0] != -1 and _paint == sorted(_paint)):
        r13_ok = False
        r13_detail.append(f"canvas paint order wrong: {_paint}")
    for _frag in ("ctx.strokeText(g.label",
                  "ctx.strokeText(meta.title", "labelsVisible",
                  "fitK * 1.35"):
        if _frag not in html:
            r13_ok = False
            r13_detail.append(f"paint/halo fragment {_frag!r} absent")
    check("R13 desktop graph geometry (LAYOUT glyph boxes + "
          "2-unit margin, zero curve crossings, >=11px titles "
          "at 804px, canvas paint order labels last)",
          r13_ok,
          f"counts={r13_counts}; " + "; ".join(r13_detail[:5])
          if r13_detail else f"counts={r13_counts}")

    # --- R14: graph + inspector interactivity (Cycle 20) ---
    # Canvas-era contract: graph_v2 renderer + wiring + 7-tab
    # inspector + Proof Journey levels + query box. Code/data
    # presence only (the interaction logic is exercised by the
    # Node suites in R21/R23 and live-checked by the parent).
    r14_frags = [
        'id="graph-canvas"', 'id="graph-mirror"', 'id="pin-path"',
        'id="graph-preview"', 'window.MathnetGraph',
        'pinchView', 'previewPlacement', 'pinPathLayout',
        'hitTestNode', 'hitTestEdge', 'easeOutCubic',
        'clampView', 'computeControl', 'graph-mirror-btn',
        'Press Enter to inspect', "addEventListener('focus'",
        'npv-title', 'onSelectEdge', 'edge-info', 'ei-title',
        'chain-banner', 'chain-clear', 'edgeInChain',
        "getElementById('zoom-in')", 'Escape',
        '#view=(universe|explore|browse|map|ask|graph|journey|learn|lean|lab|ai|facts|bridge|contribute)',
        'depth-dial', 'trust-pill', 'data-knockout-local',
        'data-level',
        'data-step-mode', 'data-step-next', 'data-copy-src',
        'Copy Lean statement', 'data-pin-path', 'mountWidget',
        'ask-input', 'ask-btn', 'filter-technique',
        'filter-strength', 'filter-formal', 'filter-depth',
        'scroll-margin-top', 'data-contribute',
        'Offer independent verification', 'Challenge this proof',
        "setHash('#proof='", 'searchTheorems', 'applyVisibility',
        'focusNode', 'closePinPath', 'data-goto-view',
        'Lean Centre entry', 'data-ask-example',
        'data-path-goto', 'data-queue-goto',
    ]
    r14_missing = [f for f in r14_frags if f not in html]
    r14_detail = []
    if r14_missing:
        r14_detail.append(f"missing={r14_missing}")
    for _tab in ("Plain English", "Structured Proof", "Formal",
                 "Evidence", "Ancestry", "Computation", "History"):
        if _tab not in html:
            r14_detail.append(f"inspector tab {_tab!r} absent")
    for _p in proofs:
        if not isinstance(_p, dict):
            continue
        if not isinstance(_p.get("proofCount"), int) \
                or _p["proofCount"] < 1:
            r14_detail.append(f"{_p.get('id')}: proofCount missing")
        if not isinstance(_p.get("strength"), int) \
                or not isinstance(_p.get("depth"), int):
            r14_detail.append(f"{_p.get('id')}: strength/depth missing")
        if set((_p.get("levels") or {}).keys()) != \
                {"0", "1", "2", "3", "4"}:
            r14_detail.append(f"{_p.get('id')}: levels 0-4 incomplete")
    check("R14 graph + inspector interactivity present "
          "(canvas, mirror keyboard list, cones, pin-path, "
          "7 tabs, levels, query box, filters)",
          not r14_detail,
          "; ".join(r14_detail[:6]) if r14_detail
          else f"{len(r14_frags)} fragments + 7 tabs + levels ok")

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

    # --- R16: narrow portrait layout (Cycle 20) ---
    # The narrow LAYOUT is verified exactly as R13 verifies
    # desktop (zero hard violations — stronger than Cycle 19's
    # <88 straight-line crossing bound), plus rendered sizes
    # at a 350px render width (390px phone minus page padding)
    # and the stage aspect/touch contract that keeps every
    # node visible at fit-all without trapping page scroll.
    r16_counts, r16_detail = _geom20("narrow")
    r16_ok = all(v == 0 for k, v in r16_counts.items() if k != "f_curve_crossings") and r16_counts.get("f_curve_crossings", 999) == 0  # v45 serpentine layout hard=0
    if isinstance(_layout20, dict) and "narrow" in _layout20:
        _nw = _layout20["narrow"]["w"]
        _nf = _layout20["narrow"]["fonts"]
        for _k, _min in (("title", 11), ("sub", 10), ("edge", 10)):
            _px = _nf[_k] * 350 / _nw
            if _px < _min:
                r16_ok = False
                r16_detail.append(f"narrow {_k} {_px:.1f}px at "
                                  f"350px < {_min}px")
    for _frag in ("stage.style.aspectRatio",
                  ".graph-stage.graph-moving{touch-action:none}",
                  "touch-action:pan-y"):
        if _frag not in html:
            r16_ok = False
            r16_detail.append(f"stage contract {_frag!r} absent")
    if "max-height:92vh" in html:
        r16_ok = False
        r16_detail.append("stage max-height cap present")
    check("R16 narrow portrait layout (zero hard geometry "
          "violations, >=11px titles at 350px, aspect-fit "
          "stage, scroll pass-through)",
          r16_ok,
          f"counts={r16_counts}; " + "; ".join(r16_detail[:5])
          if r16_detail else f"counts={r16_counts}")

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
    _ai_region = _region('id="view-ai"', 'id="view-facts"')
    _facts_region = _region('id="view-facts"', "<footer>")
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
    if re.search(r"RL-\d{3}", re.sub(r"\"revision_history\": \[.*?\n     \]", "", _model_text, flags=re.S)):
        r17_ok = False
        r17_detail.append("canonical model references an RL id")
    if re.search(r"MN-(THM|PRF|FML|VRF|SRC|DEP|CON)-\d{6}", _lab_text):
        r17_ok = False
        r17_detail.append("lab data references an MN id")
    # Cycle 19 live-fix (Gemini hardening): HTML-region
    # segregation mirroring R18's _outside_ai. An RL id leaking
    # into Universe/Explore/Journey/Lean markup, or an MN id
    # leaking into the Lab region, must fail here. (The script
    # hash regex literal "#lab=(RL-\d{3})" cannot match the
    # digit regex RL-\d{3} — it contains no digits — so the
    # plain search needs no script exclusion.)
    _learn_region17 = _region('id="view-learn"', 'id="view-lean"')
    _learn_rl17 = set(re.findall(r"RL-\d{3}", _learn_region17))
    if not _learn_rl17 <= {f"RL-{n:03d}" for n in range(97,106)}:
        r17_ok = False
        r17_detail.append(f"Learn Part 4 RL ids outside RL-097..105: {sorted(_learn_rl17)}")
    _outside_lab = html.replace(_lab_region, "", 1) \
        if _lab_region else html
    _outside_lab = _outside_lab.replace(_learn_region17, "", 1)
    if re.search(r"RL-\d{3}", _outside_lab):
        r17_ok = False
        r17_detail.append("an RL id appears outside the "
                          "Research Lab view (Learn Part 4 RL-097..105 excepted)")
    if re.search(r"MN-(THM|PRF|FML|VRF|SRC|DEP|CON)-\d{6}",
                 _lab_region):
        r17_ok = False
        r17_detail.append("an MN id appears in the Research "
                          "Lab view")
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
               "These results are from J. Riley's working manuscripts "
               "(From Grokking to Geometry, EMO and CCA_GAUGE). They are strictly "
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
                 r"Jensen\s+stability",
                 r"Theorem\s+8(?!\.\d|\d)",
                 r"Nonlinear\s+Quantum\s+Extensions",
                 r"\bThm\.?\s*8\.7\b"):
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
                and ("data-copy=" not in _c or "<pre" not in _c) \
                and "SHA-256 4f3d1517" not in _c:
            r17_ok = False
            r17_detail.append(f"{_i['id']}: Lean code block/copy "
                              "missing")
    _lab_parts = sorted({"EMO" if i["paper_ref"].startswith("EMO")
                         else "CCA" if i["paper_ref"].startswith("CCA")
                         else "Grokking" for i in _lab_items})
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
        # Cycle 19 live-fix (Gemini hardening): exact-token
        # match, not substring — "12" must not pass because
        # key_numbers contains "2012", nor "100" because it
        # contains "1,000,000". Tokens are compared with
        # trailing sentence punctuation stripped on both sides
        # ("2012." at a sentence end is the token "2012").
        _kn_tokens = {t.rstrip(".,") for t in
                      re.findall(r"\d[\d,.]*", _kn_text)}
        for _num in re.findall(r"\d[\d,.]*", _line):
            if _num.rstrip(".,") not in _kn_tokens:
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
    # R18 leak guard (v38 Gemini blocking 1, 18 Dec 2026):
    # internal staging/TODO instructions must never render in
    # public Breakthroughs copy (AI-020 caveats leak class).
    _LEAK = re.compile(
        r"\b(TODO|FIXME|TBD|XXX)\b|must be expanded|"
        r"at staging|before staging|staging note|"
        r"placeholder|lorem ipsum", re.I)
    def _strings(_v):
        if isinstance(_v, str):
            yield _v
        elif isinstance(_v, dict):
            for _x in _v.values():
                yield from _strings(_x)
        elif isinstance(_v, list):
            for _x in _v:
                yield from _strings(_x)
    for _e in _ai_data:
        for _txt in _strings(_e):
            _lm = _LEAK.search(_txt)
            if _lm:
                r18_ok = False
                r18_detail.append(
                    f"{_e.get('id')}: internal leak "
                    f"{_lm.group(0)!r} in public copy")
    if _LEAK.search(_ai_region):
        r18_ok = False
        r18_detail.append("internal leak text rendered in "
                          "Breakthroughs view")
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
    # R18 v44: AI-026 Weil + Physics Bridge shelf + distinct-domain gate.
    if len(_ai_data) != 26:
        r18_ok=False; r18_detail.append(f"Briefings {len(_ai_data)} != 26")
    _ai26 = next((e for e in _ai_data if e.get("id")=="AI-026"), {})
    _ai26s = json.dumps(_ai26, ensure_ascii=False)
    for _need26 in ("community-certified","not peer-reviewed","not replayed",
                    "Betti","AxiomMath","historical name"):
        if _need26 not in _ai26s:
            r18_ok=False; r18_detail.append(f"AI-026 missing {_need26!r}")
    if _ai26.get("status") != "industry report":
        r18_ok=False; r18_detail.append("AI-026 status != industry report")
    if _ai_region.count('class="phys-card"') != 1:
        r18_ok=False; r18_detail.append("phys-card count != 1 (separate shelf)")
    if _ai_region.count('class="ai-card"') != 26:
        r18_ok=False; r18_detail.append("ai-card count != 26")
    if "PHYS-BRIDGE-001" not in _ai_region:
        r18_ok=False; r18_detail.append("PHYS-BRIDGE-001 shelf card absent")
    # Distinct-domain: primary vs corroborating host must differ.
    # Exact-id allowlist = pre-v44 legacy same-host pairs, deferred v45b
    # (AI-006 neurips.cc, AI-024 arxiv.org two independent formalisations;
    # facts FACT-033/040/080). New/changed records must pass.
    _DD_ALLOW = {"AI-006","AI-024","FACT-033","FACT-040","FACT-080"}
    def _host(u):
        m=re.match(r"https?://([^/]+)", u or ""); return m.group(1).lower() if m else ""
    def _dd(rec_id, pu, cu):
        if pu and cu and _host(pu)==_host(cu) and rec_id not in _DD_ALLOW:
            return f"{rec_id}: primary/corroborating same host {_host(pu)}"
        return None
    for _e in _ai_data:
        _err=_dd(_e.get("id"),(_e.get("primary_source") or {}).get("url"),
                 (_e.get("corroborating_source") or {}).get("url"))
        if _err: r18_ok=False; r18_detail.append(_err)
    try:
        _facts18=json.loads((Path(MODEL).resolve().parent/"ai-facts.json").read_text(encoding="utf-8"))
    except Exception:
        _facts18=[]
    for _e in _facts18:
        _cs=_e.get("corroborating_source") or {}
        _err=_dd(_e.get("id"),(_e.get("source") or {}).get("url"),_cs.get("url"))
        if _err: r18_ok=False; r18_detail.append(_err)
    # sabotage self-test: same-host non-allowlisted must be caught
    if _dd("AI-999","https://example.org/a","https://example.org/b") is None:
        r18_ok=False; r18_detail.append("distinct-domain sabotage not caught")
    # R33 (v44 SI Facts, lazy asset): 135 sourced facts ship (v44 locked count)
    # as assets/ai-facts-v45.json fetched on first open, never
    # inlined; FACT-063 canonical arXiv + Microsoft announcement.
    _r33_detail = []
    try:
        _facts_data = json.loads((Path(MODEL).resolve().parent /
            "ai-facts.json").read_text(encoding="utf-8"))
        _asset = json.loads((Path(MODEL).resolve().parent / "assets" /
            "ai-facts-v45.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as _e33:
        _facts_data, _asset = [], []
        _r33_detail.append(f"facts data/asset unreadable: {_e33}")
    if len(_facts_data) != 135 or _asset != _facts_data:
        _r33_detail.append("facts asset != 135-record source data")
    if sorted(e.get("id") for e in _facts_data) != \
            [f"FACT-{i:03d}" for i in range(1, 136)]:
        _r33_detail.append("fact ids not FACT-001..135 complete")
    def _skey33(e):
        _p = str(e.get("sort_date", "")).split("-")
        return (int(_p[0]) if _p and _p[0].isdigit() else 0,
                int(_p[1]) if len(_p) > 1 else 0,
                int(_p[2]) if len(_p) > 2 else 0,
                {"year": 0, "month": 1, "day": 2}.get(
                    e.get("date_precision"), 9), e.get("id", ""))
    if any(not e.get("sort_date") or not e.get("date_precision")
           or not e.get("date_anchor_type") for e in _facts_data):
        _r33_detail.append("sort_date/precision/anchor missing")
    if [_skey33(e) for e in _facts_data] != sorted(
            _skey33(e) for e in _facts_data):
        _r33_detail.append("SI Facts not chronological by sort_key")
    _purls33 = [(e.get("source") or {}).get("url") for e in _facts_data]
    if len(set(_purls33)) != len(_purls33):
        _r33_detail.append("duplicate primary source URLs")
    if re.search(r"\bNQE\b|Theorem\s+8\.7\b",
                 json.dumps(_facts_data)):
        _r33_detail.append("quarantine breach in facts JSON")
    _titles33 = [str(e.get("title", "")).strip().lower()
                 for e in _facts_data]
    if len(set(_titles33)) != len(_titles33):
        _r33_detail.append("duplicate SI Fact titles")
    for _e33b in _facts_data:
        if not (_e33b.get("source") or {}).get("url"):
            _r33_detail.append(f"{_e33b.get('id')}: source missing")
        if not _e33b.get("story") or not _e33b.get("credit"):
            _r33_detail.append(f"{_e33b.get('id')}: story/credit missing")
    _f63 = next((e for e in _facts_data if e.get("id") == "FACT-063"), {})
    if (_f63.get("source") or {}).get("url") != \
            "https://arxiv.org/abs/2201.11990":
        _r33_detail.append("FACT-063 source is not canonical arXiv")
    if ((_f63.get("corroborating_source") or {}).get("url") or "") != \
            ("https://www.microsoft.com/en-us/research/blog/"
             "using-deepspeed-and-megatron-to-train-"
             "megatron-turing-nlg-530b-the-worlds-largest-"
             "and-most-powerful-generative-language-model/"):
        _r33_detail.append("FACT-063 corroborating URL not exact "
                           "canonical Microsoft URL")
    if "Gwern" in json.dumps(_facts_data):
        _r33_detail.append("Gwern mirror still in facts data")
    for _need33 in ('id="view-facts"', "assets/ai-facts-v45.json",
                    'data-view="facts">SI Facts</button>',
                    "<b>135</b> facts", "<h2>SI Facts</h2>"):
        if _need33 not in html:
            _r33_detail.append(f"facts shell missing {_need33!r}")
    if 'id="fact-FACT-' in html:
        _r33_detail.append("fact cards inlined (lazy asset breached)")
    if "AI/SI Facts" in html:
        _r33_detail.append("old AI/SI Facts name still user-facing")
    check("R33 SI Facts lazy asset (135 facts chronological, FACT-063 canonical)",
          not _r33_detail, "; ".join(_r33_detail[:6]))

    check("R18 AI/SI Breakthroughs guards (schema, two distinct "
          "sources, status enum, sourced numbers, Banzai bubbles "
          "verbatim, segregation, no proof language)",
          r18_ok,
          "; ".join(r18_detail) if r18_detail else
          f"{len(_ai_data)} breakthroughs, bubbles verbatim, "
          "sources linked")

    # --- R19: six-layer evidence derivations (Cycle 20) ---
    # Independent re-implementation of Gemini's Part 2(a) model:
    # recompute every layer/strength/depth/gate from the model +
    # pinned comp run and compare with the PROOFS data the page
    # renders. Guards never import the code they check.
    import hashlib as _hashlib19
    r19_ok, r19_detail = True, []
    try:
        _comp19 = json.loads((_HERE / "comp-checks-run.json")
                             .read_text(encoding="utf-8"))
        _script_sha19 = _hashlib19.sha256(
            (_HERE / "run_comp_checks.py").read_bytes()).hexdigest()
        if _comp19.get("script_sha256") != _script_sha19:
            r19_ok = False
            r19_detail.append("comp run script SHA stale")
        _src19 = {x["id"]: x for x in model["sources"]}
        _runs19 = {v["id"]: v for v in model["verification_runs"]}
        def _rhu19(x):
            return int(x + 0.5)
        _exp19 = {}
        for _t in model["theorems"]:
            _main = next(x for x in model["proofs"]
                         if x["theorem_id"] == _t["id"]
                         and x["route_class"] == "main")
            _ev = _main["evidence"]
            _parties = sorted({_src19[x]["source_party"]
                               for x in _t["status_sources"]
                               if x in _src19})
            _peer = _ev["peer_reviewed_publication"]["value"] \
                == "present"
            _L1 = ("present" if (_ev["established_proof_in_literature"]
                    ["value"] == "present" and len(_parties) >= 2)
                   else "absent")
            _L2 = ("present" if (len(_main.get("proof") or []) >= 2
                    and (_main.get("mistakes") or "").strip()
                    and len(_main.get("ancestry_logical") or []) >= 1)
                   else "absent")
            _fml = next((f for f in model["formal_proofs"]
                         if f["id"] == _main.get("formalisation")),
                        None)
            _logs = [_runs19[r] for r in (_fml or {}).get(
                "verification_logs", []) if r in _runs19]
            _L3 = ("present" if (_ev["formal_lean_verification"]
                    ["value"] == "present" and _fml is not None
                    and _fml.get("verification_status") == "verified"
                    and bool(_logs)
                    and _logs[-1].get("build_result") == "success")
                   else "absent")
            _ir19 = _t.get("independent_reverification") or {}
            _L4 = ("present" if (
                    _ir19.get("status") == "present"
                    and (_ir19.get("note") or "").strip()
                    and (_ir19.get("attestation_ref")
                         or _ir19.get("second_assistant")
                         or _ir19.get("external_party")))
                   else "absent")
            _cc = (_comp19.get("results") or {}).get(_t["id"], {})
            # Cycle 20b Q2 mirror: allowlist {MN-THM-000013,
            # MN-THM-000032 (RH), MN-THM-000034 (Poincaré)}.
            _L5 = ("present" if _cc.get("status") == "pass"
                   else "not_applicable"
                   if (_cc.get("status") == "not_applicable"
                       and _t["id"] in ("MN-THM-000013",
                                        "MN-THM-000032",
                                        "MN-THM-000034",
                                        "MN-THM-000051",
                                        "MN-THM-000095")
                       and (_cc.get("note") or "").strip())
                   else "absent")
            _cl = _t.get("challenge_log") or {}
            _ch = int(_cl.get("open_critical_challenges", 0))
            _rv = int(_cl.get("independent_human_reviews", 0))
            _L6 = "present" if _cl.get("log_status") == "open" \
                else "absent"
            _layers = {"L1": _L1, "L2": _L2, "L3": _L3, "L4": _L4,
                       "L5": _L5, "L6": _L6}
            _earned = (20 * (_L1 == "present")
                       + 15 * (_L2 == "present")
                       + 25 * (_L3 == "present")
                       + 20 * (_L4 == "present")
                       + 10 * (_L5 == "present"))
            if _L6 == "present":
                if _ch == 0:
                    _earned += 5
                if _rv >= 1:
                    _earned += 5
            _strength = (_rhu19(_earned / 90 * 100)
                         if _L5 == "not_applicable" else _earned)
            _depth = sum(1 for v in _layers.values()
                         if v == "present")
            if not all(_layers[k] == "present"
                       for k in ("L1", "L2", "L3")):
                _gate = "NOT_ESTABLISHED"
            elif _ch > 0:
                _gate = "UNDER_CHALLENGE"
            else:
                _gate = "ESTABLISHED"
            _exp19[_t["legacy_id"]] = (_layers, _strength, _depth,
                                       _gate, _parties, _peer,
                                       _ch, _rv)
        if len(proofs) != len(_exp19):
            r19_ok = False
            r19_detail.append("proof count != model theorems")
        for _p in proofs:
            if not isinstance(_p, dict) or _p.get("id") not in _exp19:
                r19_ok = False
                r19_detail.append(f"page proof {_p.get('id')!r} "
                                  "not in model")
                continue
            (_layers, _strength, _depth, _gate, _parties, _peer,
             _ch, _rv) = _exp19[_p["id"]]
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
            _l6 = (_p.get("layers") or {}).get("L6") or {}
            if _l6.get("challenges") != _ch \
                    or _l6.get("reviews") != _rv:
                r19_ok = False
                r19_detail.append(f"{_p['id']}: L6 counts drift")
        _est19 = sum(1 for v in _exp19.values()
                     if v[3] == "ESTABLISHED")
        _mean_d19 = sum(v[2] for v in _exp19.values()) / len(_exp19)
        _mean_s19 = _rhu19(sum(v[1] for v in _exp19.values())
                           / len(_exp19))
        _tick19 = re.search(r'id="ticker-text">(.*?)</span>',
                            html, re.S)
        _td19 = re.search(r'id="trust-detail"[^>]*>(.*?)</div>',
                          html, re.S)
        _bar_text19 = _norm(re.sub(
            r"<[^>]+>", " ",
            ((_tick19.group(1) if _tick19 else "") + " "
             + (_td19.group(1) if _td19 else ""))))
        for _frag in (f"{_est19} Established Proven Results",
                      "0 Conjectures", "0 Open Problems",
                      f"Average Evidence Depth: "
                      f"{_mean_d19:.1f} of 6 layers",
                      f"Mean Strength: {_mean_s19}/100"):
            if _frag not in _bar_text19:
                r19_ok = False
                r19_detail.append(f"ticker/trust missing {_frag!r}")
    except Exception as _e19:
        r19_ok = False
        r19_detail.append(f"{type(_e19).__name__}: {_e19}")
    check("R19 six-layer evidence derivations recomputed "
          "(layers, strength, depth, gate, ticker/trust)",
          r19_ok, "; ".join(r19_detail[:6])
          if r19_detail else f"{len(_exp19)} theorems recomputed, ticker/trust match")

    # --- R20: Established gate integrity (Cycle 20) ---
    r20_ok, r20_detail = True, []
    _gate_counts = {"ESTABLISHED": 0, "UNDER_CHALLENGE": 0,
                    "NOT_ESTABLISHED": 0}
    for _p in proofs:
        if not isinstance(_p, dict):
            continue
        _g = _p.get("gate")
        if _g not in _gate_counts:
            r20_ok = False
            r20_detail.append(f"{_p.get('id')}: gate {_g!r} unknown")
            continue
        _gate_counts[_g] += 1
        _lay = _p.get("layers") or {}
        if _g == "NOT_ESTABLISHED":
            r20_ok = False
            r20_detail.append(f"{_p['id']}: NOT_ESTABLISHED "
                              "rendered — generator gate failed")
        if _g == "ESTABLISHED":
            for _k in ("L1", "L2", "L3"):
                if (_lay.get(_k) or {}).get("status") != "present":
                    r20_ok = False
                    r20_detail.append(f"{_p['id']}: ESTABLISHED "
                                      f"with {_k} absent")
            if ((_lay.get("L6") or {}).get("challenges") or 0) != 0:
                r20_ok = False
                r20_detail.append(f"{_p['id']}: ESTABLISHED with "
                                  "open challenges")
        if _g == "UNDER_CHALLENGE":
            if "Under challenge" not in (_p.get("badgeLabels")
                                         or []):
                r20_ok = False
                r20_detail.append(f"{_p['id']}: UNDER_CHALLENGE "
                                  "not badged")
            if ((_lay.get("L6") or {}).get("challenges") or 0) < 1:
                r20_ok = False
                r20_detail.append(f"{_p['id']}: UNDER_CHALLENGE "
                                  "with no open challenge")
    if "Established gate passed" not in html:
        r20_ok = False
        r20_detail.append("gate-passed rendering copy absent")
    if "Under challenge" not in html:
        r20_ok = False
        r20_detail.append("UNDER_CHALLENGE rendering copy absent")
    _bar20 = re.search(r"<b>(\d+)</b> Established Proven Results",
                       html)
    if not _bar20 or int(_bar20.group(1)) != \
            _gate_counts["ESTABLISHED"]:
        r20_ok = False
        r20_detail.append("status-bar established count != "
                          "gate count")
    # Cycle 20b Q4: the canvas colours by gate. NODES must carry
    # each theorem's gate (matching the proof record), and the
    # emitted draw code must branch UNDER_CHALLENGE to amber —
    # an UNDER_CHALLENGE node must never retain the cyan glow.
    if isinstance(_nodes20, dict):
        for _p in proofs:
            if not isinstance(_p, dict):
                continue
            _meta20 = _nodes20.get(_p.get("id")) or {}
            if _meta20.get("gate") != _p.get("gate"):
                r20_ok = False
                r20_detail.append(
                    f"NODES {_p.get('id')}: gate "
                    f"{_meta20.get('gate')!r} != proof gate "
                    f"{_p.get('gate')!r}")
    else:
        r20_ok = False
        r20_detail.append("NODES missing for gate-colour check")
    for _frag20 in ("gate === 'UNDER_CHALLENGE'", "th.amber",
                    "Under challenge (not counted as "
                    "Established)"):
        if _frag20 not in html:
            r20_ok = False
            r20_detail.append(f"amber-state fragment "
                              f"{_frag20!r} absent")
    check("R20 Established gate integrity in rendered data",
          r20_ok, "; ".join(r20_detail[:6])
          if r20_detail else f"gate counts {_gate_counts}")

    # --- R21: graph structural contract + cones (Cycle 20) ---
    r21_ok, r21_detail = True, []
    if not isinstance(_layout20, dict) \
            or not isinstance(_nodes20, dict):
        r21_ok = False
        r21_detail.append("LAYOUT/NODES missing")
    else:
        if set(_nodes20) != set(_labels20):
            r21_ok = False
            r21_detail.append("NODES set != model node set")
        for _which in ("desktop", "narrow"):
            _ln = _layout20.get(_which, {}).get("nodes", {})
            if set(_ln) != set(_labels20):
                r21_ok = False
                r21_detail.append(f"LAYOUT.{_which} node set drift")
            for _e in _layout20.get(_which, {}).get("edges", []):
                if _e["from"] not in _ln or _e["to"] not in _ln:
                    r21_ok = False
                    r21_detail.append(f"LAYOUT.{_which} edge "
                                      "endpoint unresolved")
        # Foundational depths recomputed from model prerequisites.
        _conc21 = {c["id"] for c in model["concepts"]}
        _thm21 = {t["id"]: t for t in model["theorems"]}
        _dep21 = {}
        def _fdep21(tid, stack=()):
            if tid in _dep21:
                return _dep21[tid]
            if tid in stack:
                return 1
            _ps = _thm21[tid].get("prerequisites", [])
            _d = 1 + max([0 if x in _conc21
                          else _fdep21(x, stack + (tid,))
                          for x in _ps], default=0)
            _dep21[tid] = _d
            return _d
        for _t in model["theorems"]:
            _meta = _nodes20.get(_t["legacy_id"]) or {}
            if _meta.get("mnId") != _t["id"] \
                    or _meta.get("field") != _t["field"] \
                    or _meta.get("depth") != _fdep21(_t["id"]):
                r21_ok = False
                r21_detail.append(f"NODES {_t['legacy_id']} "
                                  "meta drift")
        # Cones: Python BFS over page EDGES vs Node graph_v2.
        def _bfs21(start, forward):
            seen = {start}
            out = []
            queue = [start]
            while queue:
                cur = queue.pop(0)
                nxt = [e["to"] if forward else e["from"]
                       for e in edges
                       if (e["from"] if forward else e["to"]) == cur]
                for x in nxt:
                    if x not in seen:
                        seen.add(x)
                        out.append(x)
                        queue.append(x)
            return sorted(out)
        _exp_cones = {nid: {"ancestors": _bfs21(nid, True),
                            "descendants": _bfs21(nid, False)}
                      for nid in sorted(_labels20)}
        import shutil as _sh21
        import subprocess as _sp21
        import tempfile as _tf21
        _node21 = _sh21.which("node")
        if not _node21:
            r21_ok = False
            r21_detail.append("node not on PATH for cones check")
        else:
            _js21 = (
                "const G=require(process.argv[2]);"
                "const fs=require('fs');"
                "const edges=JSON.parse(fs.readFileSync("
                "process.argv[3],'utf8'));"
                "const ids=JSON.parse(fs.readFileSync("
                "process.argv[4],'utf8'));"
                "const out={cones:{},pins:{}};"
                "ids.forEach(id=>{out.cones[id]=G.cones(id,edges);"
                "out.pins[id]=G.pinPathLayout(id,edges);});"
                # Cycle 20b Q5: mirror membership vs visibility.
                "const posObj={};ids.forEach((id,i)=>{"
                "posObj[id]={x:i,y:0,kind:'theorem'};});"
                "const visObj={};ids.forEach((id,i)=>{"
                "if(i%3!==2)visObj[id]=true;});"
                "out.mirrors={all:G.mirrorIds(posObj,null),"
                "filtered:G.mirrorIds(posObj,visObj),"
                "none:G.mirrorIds(posObj,{})};"
                "console.log(JSON.stringify(out));")
            try:
                with _tf21.TemporaryDirectory() as _td:
                    _ep = Path(_td) / "edges.json"
                    _ip = Path(_td) / "ids.json"
                    _jp = Path(_td) / "cones.js"
                    _ep.write_text(json.dumps(
                        [{"from": e["from"], "to": e["to"]}
                         for e in edges]), encoding="utf-8")
                    _ip.write_text(json.dumps(
                        sorted(_labels20)), encoding="utf-8")
                    _jp.write_text(_js21, encoding="utf-8")
                    _r21 = _sp21.run(
                        [_node21, str(_jp),
                         str(_HERE / "graph_v2.js"), str(_ep),
                         str(_ip)], capture_output=True, text=True)
                if _r21.returncode != 0:
                    r21_ok = False
                    r21_detail.append("node cones failed: "
                                      + _r21.stderr[-200:])
                else:
                    _got21 = json.loads(_r21.stdout)
                    for _nid, _exp in _exp_cones.items():
                        if _got21["cones"].get(_nid) != _exp:
                            r21_ok = False
                            r21_detail.append(
                                f"cones {_nid} drift")
                        _rows = _got21["pins"].get(_nid) or []
                        _flat = [x for row in _rows for x in row]
                        if sorted(_flat) != sorted(
                                _exp["ancestors"] + [_nid]):
                            r21_ok = False
                            r21_detail.append(
                                f"pin rows {_nid} do not "
                                "partition its cone")
                        if not _rows or _nid not in _rows[-1]:
                            r21_ok = False
                            r21_detail.append(
                                f"pin target {_nid} not in "
                                "last row")
                    # Cycle 20b Q5: mirrorIds must return exactly
                    # the visible ids (sorted), so filtered-out
                    # theorems leave the keyboard tab order.
                    _sorted21 = sorted(_labels20)
                    _exp_mirrors = {
                        "all": _sorted21,
                        "filtered": [x for i, x in
                                     enumerate(_sorted21)
                                     if i % 3 != 2],
                        "none": [],
                    }
                    if _got21.get("mirrors") != _exp_mirrors:
                        r21_ok = False
                        r21_detail.append(
                            "mirrorIds visibility sync drift: "
                            f"{_got21.get('mirrors')!r}")
            except (OSError, ValueError) as _e21:
                r21_ok = False
                r21_detail.append(f"cones check error: {_e21}")
    if 'id="graph-svg"' in html:
        r21_ok = False
        r21_detail.append("old SVG graph still present")
    for _frag in ("buildMirror", "graph-mirror-btn", "mirrorIds",
                  "Object.keys(pos)", 'id="graph-canvas"'):
        if _frag not in html:
            r21_ok = False
            r21_detail.append(f"structural fragment {_frag!r} absent")
    # Cycle 24 Increment 3 (app-review Proposal 4, MN-BL-19):
    # Concept-links toggle present and checked by default (so
    # R13/R16 verify the full 40-node geometry at load), the
    # setShowConcepts API wired, and the pure alpha hierarchy
    # pinned exactly (concept 0.30 / theorem 0.62 / aggregated
    # theorem 0.35) with concept filtering exercised.
    if 'id="toggle-concepts"' not in html:
        r21_ok = False
        r21_detail.append("toggle-concepts checkbox absent")
    elif 'id="toggle-concepts" checked' not in html:
        r21_ok = False
        r21_detail.append(
            "toggle-concepts not checked by default")
    for _frag in ("setShowConcepts", "Concept links",
                  "conceptEdgeAlpha", "withoutConcepts"):
        if _frag not in html:
            r21_ok = False
            r21_detail.append(f"concept-toggle fragment "
                              f"{_frag!r} absent")
    import shutil as _sh21b
    import subprocess as _sp21b
    import tempfile as _tf21b
    _node21b = _sh21b.which("node")
    if not _node21b:
        r21_ok = False
        r21_detail.append("node not on PATH for concept checks")
    else:
        _js21b = (
            "const G=require(process.argv[2]);"
            "const fails=[];"
            "const meta={a:{kind:'theorem'},b:{kind:'theorem'},"
            "c:{kind:'concept'}};"
            "if(G.conceptEdgeAlpha(true,false)!==0.30)"
            "fails.push('concept alpha != 0.30');"
            "if(G.conceptEdgeAlpha(false,false)!==0.62)"
            "fails.push('theorem alpha != 0.62');"
            "if(G.conceptEdgeAlpha(false,true)!==0.35)"
            "fails.push('aggregated theorem alpha != 0.35');"
            "if(G.conceptEdgeAlpha(true,true)!==0.30)"
            "fails.push('aggregated concept alpha != 0.30');"
            "const bc={fromKey:'a',toKey:'c',"
            "refs:[{from:'a',to:'c'}]};"
            "const bt={fromKey:'a',toKey:'b',"
            "refs:[{from:'a',to:'b'}]};"
            "if(!G.bundleIsConcept(bc,meta))"
            "fails.push('concept bundle misread');"
            "if(G.bundleIsConcept(bt,meta))"
            "fails.push('theorem bundle misread as concept');"
            "const kept=G.withoutConcepts([bc,bt],meta);"
            "if(kept.length!==1||kept[0]!==bt)"
            "fails.push('withoutConcepts kept wrong bundles');"
            "const ds=G.drawnSetWithoutConcepts("
            "{a:true,b:true,c:true},meta);"
            "if(ds.c||!ds.a||!ds.b)"
            "fails.push('drawnSetWithoutConcepts wrong');"
            "console.log(JSON.stringify(fails));")
        try:
            with _tf21b.TemporaryDirectory() as _td21b:
                _jp21b = Path(_td21b) / "inc3_graph.js"
                _jp21b.write_text(_js21b, encoding="utf-8")
                _r21b = _sp21b.run(
                    [_node21b, str(_jp21b),
                     str(_HERE / "graph_v2.js")],
                    capture_output=True, text=True)
            if _r21b.returncode != 0:
                r21_ok = False
                r21_detail.append("node concept checks failed: "
                                  + _r21b.stderr[-300:])
            else:
                for _f21b in json.loads(_r21b.stdout):
                    r21_ok = False
                    r21_detail.append(_f21b)
        except Exception as _e21b:
            r21_ok = False
            r21_detail.append(f"concept harness error: {_e21b}")
    check("R21 graph structural contract + cones vs Python BFS "
          "+ concept-link hierarchy (Cycle 24 Inc 3)",
          r21_ok, "; ".join(r21_detail[:6])
          if r21_detail else "cones + pin rows match BFS")

    # --- R22: View-in-Lean URLs (Cycle 20, MN-BL-06) ---
    # Cycle 22 live-fix: the docs-URL pattern is asserted per
    # declaration_home. doc-gen4 serves module pages at SLASH
    # paths for both homes (Mathlib/... and Init/... on
    # mathlib4_docs — verified live 6 Dec 2026); the old
    # dot-form paths 404 for every declaration, core and
    # Mathlib alike. R22 now requires the exact slash-form
    # URL per formal proof, sweeps every mathlib4_docs URL in
    # the page against the strict slash pattern, and bans the
    # dot form outright so the regression cannot return.
    r22_ok, r22_detail = True, []
    _REV22 = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
    _CORE22 = "611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9"
    for _f in model["formal_proofs"]:
        if _f.get("declaration_home") == "lean_core":
            _gh = ("https://github.com/leanprover/lean4/blob/"
                   f"{_CORE22}/src/{_f['mathlib_file']}"
                   f"#L{_f['mathlib_line']}")
            _home_root22 = "Init/"
        elif _f.get("declaration_home") == "external_comparator_checked":
            # v34 Q1-A: challenge_url is the pinned link;
            # docs link must be absent (no doc-gen4 page).
            _gh = _f.get("challenge_url") or ""
            if "4990f12e3debe7ecdd87bc5c53de49077c2a549b" not in _gh:
                r22_ok = False
                r22_detail.append(
                    f"{_f['id']}: challenge_url not pinned 4990f12e")
            if _gh not in html:
                r22_ok = False
                r22_detail.append(
                    f"{_f['id']}: challenge_url absent from page")
            if "mathlib4_docs/LeanEval/" in html:
                r22_ok = False
                r22_detail.append(
                    f"{_f['id']}: external docs URL present "
                    "(no such page)")
            if _f["id"] not in html:
                r22_ok = False
                r22_detail.append(f"{_f['id']}: formal id absent")
            continue
        elif _f.get("declaration_home") == "mathlib_wanted":
            # Cycle 23 (Poincaré): Mathlib Wanted/ statements
            # have no doc-gen4 page; pinned GitHub permalink
            # required, docs link must be absent.
            _gh = (f"https://github.com/leanprover-community/mathlib4/"
                   f"blob/{_REV22}/{_f['mathlib_file']}"
                   f"#L{_f['mathlib_line']}")
            if not _f["mathlib_file"].startswith("Wanted/"):
                r22_ok = False
                r22_detail.append(
                    f"{_f['id']}: wanted home but file "
                    f"{_f['mathlib_file']!r} not under Wanted/")
            if _gh not in html:
                r22_ok = False
                r22_detail.append(
                    f"{_f['id']}: GitHub permalink absent")
            if "mathlib4_docs/Wanted/" in html:
                r22_ok = False
                r22_detail.append(
                    f"{_f['id']}: Wanted docs URL present "
                    "(no such page)")
            if _f["id"] not in html:
                r22_ok = False
                r22_detail.append(f"{_f['id']}: formal id absent")
            continue
        elif _f.get("declaration_home") in (None, "mathlib"):
            _gh = (f"https://github.com/leanprover-community/mathlib4/"
                   f"blob/{_REV22}/{_f['mathlib_file']}"
                   f"#L{_f['mathlib_line']}")
            _home_root22 = "Mathlib/"
        else:
            r22_ok = False
            r22_detail.append(
                f"{_f['id']}: declaration_home "
                f"{_f.get('declaration_home')!r} not allowed")
            continue
        _docs_path = _f["mathlib_file"][:-5] \
            if _f["mathlib_file"].endswith(".lean") else ""
        if not _docs_path.startswith(_home_root22):
            r22_ok = False
            r22_detail.append(
                f"{_f['id']}: docs path {_docs_path!r} does not "
                f"start with its home root {_home_root22!r}")
        _docs = (f"https://leanprover-community.github.io/"
                 f"mathlib4_docs/{_docs_path}.html"
                 f"#{_f['mathlib_declaration']}")
        if _gh not in html:
            r22_ok = False
            r22_detail.append(f"{_f['id']}: GitHub permalink absent")
        if _docs not in html:
            r22_ok = False
            r22_detail.append(
                f"{_f['id']}: slash-form docs link absent "
                f"({_docs})")
        if _f["id"] not in html:
            r22_ok = False
            r22_detail.append(f"{_f['id']}: formal id absent")
    _docs_urls22 = re.findall(
        r"https://leanprover-community\.github\.io/mathlib4_docs/"
        r"[^\s\"'<>]+", html)
    _strict22 = re.compile(
        r"^https://leanprover-community\.github\.io/mathlib4_docs/"
        r"(Mathlib|Init)/[A-Za-z0-9_/]+\.html#[^\s\"'<>]+$")
    for _u in _docs_urls22:
        if not _strict22.match(_u):
            r22_ok = False
            r22_detail.append(
                f"docs URL violates slash pattern: {_u}")
    if re.search(r"mathlib4_docs/[A-Za-z0-9_]*\.[A-Za-z0-9_.]*"
                 r"\.html", html):
        r22_ok = False
        r22_detail.append("dot-form mathlib4_docs URL present "
                          "(404 regression)")
    if not _docs_urls22:
        r22_ok = False
        r22_detail.append("no mathlib4_docs URLs found at all")
    _queue_rows22 = html.count('class="queue-row"')
    if _queue_rows22 != len(model["formal_proofs"]):
        r22_ok = False
        r22_detail.append(f"Lean queue rows {_queue_rows22} != "
                          f"{len(model['formal_proofs'])} formal")
    check("R22 View-in-Lean links pinned + Lean Centre queue",
          r22_ok, "; ".join(r22_detail[:6])
          if r22_detail else f"{_queue_rows22} queue rows, "
          "all permalinks pinned")

    # --- R23: query engine (Cycle 20) ---
    r23_ok, r23_detail = True, []
    if ('"Not in the current MATHNET graph — MATHNET speaks "'
            not in html
            or '"only from verified model records."' not in html):
        r23_ok = False
        r23_detail.append("refusal string absent")
    for _frag in ("Shortest path", "Most foundational",
                  "Weakest evidence", "Highest-value missing",
                  "Zero-axiom", "citations",
                  # Cycle 21: dependency catalogue + placeholder.
                  "What does <theorem> depend on?",
                  "What uses <theorem>?",
                  "What does the Fundamental Theorem of "
                  "Arithmetic depend on?",
                  "qDeps", "qDependents", "searchTheorems",
                  # Cycle 24 Inc 3 (app-review Proposal 2):
                  # knockout + landmarks catalogue + engine fns.
                  "What breaks if <theorem> is removed?",
                  "Community-certified landmarks",
                  "qLandmarks", "qKnockout",
                  "Independent proof routes outside the "
                  "recorded chain may still exist."):
        if _frag not in html:
            r23_ok = False
            r23_detail.append(f"query catalogue fragment {_frag!r} "
                              "absent")
    try:
        _tq23 = json.loads((_HERE / "target-queue.json")
                           .read_text(encoding="utf-8"))
        _tq_entries23 = (_tq23 if isinstance(_tq23, list)
                         else _tq23.get("entries", []))
        for _e in _tq_entries23:
            _ttl = _e["title"]
            if _ttl not in html \
                    and _ttl.replace("&", "&amp;") not in html:
                r23_ok = False
                r23_detail.append(f"target queue {_ttl!r} not "
                                  "embedded")
    except (OSError, ValueError, KeyError) as _e23:
        r23_ok = False
        r23_detail.append(f"target queue unreadable: {_e23}")
    import shutil as _sh23
    import subprocess as _sp23
    _node23 = _sh23.which("node")
    if not _node23:
        r23_ok = False
        r23_detail.append("node not on PATH for Node suites")
    else:
        _node_suites23 = (
            "cycle20-work/test_query_engine.js",
            "cycle20-work/test_widgets.js",
            "cycle20-work/ws-d/test_graph_v2.js",
            # Cycle 21 Part A suites.
            "cycle21-work/ws-a/test_partA_query.js",
            "cycle21-work/ws-a/test_partA_graph.js",
            # Cycle 22 polish suite (plural dependents + Enter).
            "cycle22-work/ws-d/test_polish22_query.js")
        for _test in _node_suites23:
            _tp = _HERE.parent / _test
            if not _tp.exists():
                r23_ok = False
                r23_detail.append(f"node suite {_test} missing")
                continue
            _r = _sp23.run([_node23, str(_tp)],
                           capture_output=True, text=True)
            if _r.returncode != 0:
                r23_ok = False
                r23_detail.append(f"node {_test} failed: "
                                  f"{(_r.stdout + _r.stderr)[-300:]}")
        # Cycle 24 Increment 3 (app-review Proposal 2): every
        # theorem in the model must resolve through
        # matchTheorem from an unaccented title query. The
        # query list is derived from the model here, so the
        # guard cannot go stale when theorems are admitted.
        # qLandmarks must carry the not-locally-checked
        # boundary; qKnockout("bezout") must match the graph
        # simulator's blastRadius count exactly.
        import unicodedata as _ud23
        def _unaccent23(s):
            return "".join(
                c for c in _ud23.normalize("NFKD", s)
                if not _ud23.combining(c))
        # Cycle 24 Inc 3 fix pass (Gemini N1): the fixture
        # is the REAL parsed PROOFS/EDGES/CONCEPTS from the
        # shipped HTML (R0), so any schema mismatch in the
        # embedded PROOFS[*].formal.basis fails R23 here
        # instead of passing against a synthetic shape.
        _fix23 = {
            "proofs": proofs,
            "edges": [{"from": _f23, "to": _t23}
                      for _f23, _t23 in
                      (edge_endpoints(e) for e in edges)],
            "concepts": [{"id": c["id"], "label": c["label"]}
                         for c in concepts],
            "queries": [{
                "q": _unaccent23(
                    t["title"].split(" — ")[0]).lower(),
                "expect": t["legacy_id"],
            } for t in model["theorems"]] + [
                {"q": "sandwich theorem", "expect": "squeeze"},
                {"q": "poincare",
                 "expect": "poincare-conjecture-3d"},
                {"q": "riemann", "expect": "riemann-hypothesis"},
                {"q": "chinese remainder", "expect": "crt"},
                {"q": "cauchy schwarz",
                 "expect": "cauchy-schwarz"},
                {"q": "flt", "expect": "fermat-last-theorem"},
                {"q": "basel", "expect": "basel-problem"},
                {"q": "bertrand", "expect": "bertrand"},
                {"q": "ftc",
                 "expect": "fundamental-theorem-of-calculus"},
                {"q": "euler product", "expect": "euler-product"},
                {"q": "chebyshev", "expect": "chebyshev-bounds"},
                {"q": "prime reciprocals",
                 "expect": "prime-reciprocals"},
                # Cycle 24 Inc 4: alias queries that resolve
                # only through the PNT/Dirichlet synonyms.
                {"q": "pnt", "expect": "prime-number-theorem"},
                {"q": "hadamard",
                 "expect": "prime-number-theorem"},
                {"q": "how many primes",
                 "expect": "prime-number-theorem"},
                {"q": "pnt in ap", "expect": "dirichlet-theorem"},
                {"q": "primes in ap",
                 "expect": "dirichlet-theorem"},
            ],
            "community": sorted({
                _p["theorem_id"] for _p in model["proofs"]
                for _f in model["formal_proofs"]
                if _f.get("verification_basis")
                == "community_certification"
                and _f.get("proof_id") == _p["id"]}),
        }
        _js23 = (
            "const QE=require(process.argv[2]);"
            "const G=require(process.argv[3]);"
            "const fs=require('fs');"
            "const fix=JSON.parse(fs.readFileSync("
            "process.argv[4],'utf8'));"
            "const data={proofs:fix.proofs,edges:fix.edges,"
            "concepts:fix.concepts,targetQueue:[]};"
            "const fails=[];"
            "fix.queries.forEach(function(q){"
            "const hit=QE.matchTheorem(data,q.q);"
            "if(!hit||hit.id!==q.expect)"
            "fails.push('query '+JSON.stringify(q.q)+' -> '"
            "+(hit?hit.id:'null')+' expected '+q.expect);});"
            "const lm=QE.qLandmarks(data);"
            "const lmText=lm.lines.join(' ');"
            "if(lmText.indexOf('not type-checked locally')<0)"
            "fails.push('qLandmarks lacks not-locally-checked');"
            "if(lmText.indexOf('no human has read')<0)"
            "fails.push('qLandmarks lacks no-human-reading');"
            "fix.community.forEach(function(id){"
            "if(lmText.indexOf(id)<0)"
            "fails.push('qLandmarks omits '+id);});"
            "const meta={};"
            "fix.proofs.forEach(function(p){"
            "meta[p.id]={kind:'theorem'};});"
            "fix.concepts.forEach(function(c){"
            "meta[c.id]={kind:'concept'};});"
            "const ko=QE.qKnockout(data,'bezout');"
            "const br=G.blastRadius('bezout',fix.edges,meta);"
            "if(!ko||!br||ko.affectedCount!==br.affectedCount)"
            "fails.push('qKnockout bezout '+(ko&&ko.affectedCount)"
            "+' != blastRadius '+(br&&br.affectedCount));"
            "const koText=ko?ko.lines.join(' '):'';"
            "if(koText.indexOf('Independent proof routes outside "
            "the recorded chain may still exist.')<0)"
            "fails.push('qKnockout lacks scope caveat');"
            "const d1=QE.answerQuery(data,"
            "'what breaks if bezout is removed?');"
            "if(!d1||d1.kind!=='knockout')"
            "fails.push('knockout dispatch failed');"
            "const d2=QE.answerQuery(data,"
            "'community-certified landmarks');"
            "if(!d2||d2.kind!=='landmarks')"
            "fails.push('landmarks dispatch failed');"
            "console.log(JSON.stringify(fails));")
        import tempfile as _tf23
        try:
            with _tf23.TemporaryDirectory() as _td23:
                _fp23 = Path(_td23) / "fixture.json"
                _jp23 = Path(_td23) / "inc3_query.js"
                _fp23.write_text(json.dumps(_fix23),
                                 encoding="utf-8")
                _jp23.write_text(_js23, encoding="utf-8")
                _r23b = _sp23.run(
                    [_node23, str(_jp23),
                     str(_HERE / "query_engine.js"),
                     str(_HERE / "graph_v2.js"), str(_fp23)],
                    capture_output=True, text=True)
            if _r23b.returncode != 0:
                r23_ok = False
                r23_detail.append("node inc3 query failed: "
                                  + _r23b.stderr[-300:])
            else:
                for _f23 in json.loads(_r23b.stdout):
                    r23_ok = False
                    r23_detail.append(_f23)
        except Exception as _e23b:
            r23_ok = False
            r23_detail.append(f"inc3 query harness error: {_e23b}")
    check("R23 query engine catalogue + Node suites + queue embed "
          "+ Inc 3 derived resolution (Cycle 24 Inc 3)",
          r23_ok, "; ".join(r23_detail[:6])
          if r23_detail else "catalogue + 6 Node suites pass; "
          "every theorem resolves from an unaccented query; "
          "qLandmarks/qKnockout agree with the graph")

    # --- R24: light-mode contrast + toggle (Cycle 20) ---
    r24_ok, r24_detail = True, []
    def _lum24(hexc):
        hexc = hexc.lstrip("#")
        rgb = [int(hexc[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        rgb = [c / 12.92 if c <= 0.03928
               else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
        return 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]
    def _ratio24(a, b):
        la, lb = _lum24(a), _lum24(b)
        hi, lo = max(la, lb), min(la, lb)
        return (hi + 0.05) / (lo + 0.05)
    def _comp24(fg, alpha, bg):
        f = [int(fg.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
        b = [int(bg.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
        return "#%02X%02X%02X" % tuple(
            round(alpha * x + (1 - alpha) * y)
            for x, y in zip(f, b))
    _lm24 = re.search(r'\[data-theme="light"\]\{(.*?)\}', html,
                      re.S)
    if not _lm24:
        r24_ok = False
        r24_detail.append("light theme vars absent")
    else:
        _vars24 = {}
        for _b24 in re.findall(r'\[data-theme="light"\]\{(.*?)\}', html, re.S):
            _vars24.update(re.findall(r"(--[\w-]+):\s*(#[0-9A-Fa-f]{6})", _b24))
        # Gemini bone shell (both themes) + dark plates: pin
        # the palette values, not just their contrast.
        for _k24, _want24 in {
                "--bg": "#F4EFE6", "--panel": "#F4EFE6",
                "--panel2": "#EAE3D5", "--ink": "#171614",
                "--cyan": "#0E5B6B", "--teal": "#0E5B6B",
                "--amber": "#8C5100", "--red": "#B42318", "--red-solid": "#8F1D13", "--alert": "#F87171", "--plate-elev": "#181C22", "--plate-muted": "#9BA3B0",
                "--silver": "#59554E", "--stage-bg": "#101216",
                "--code-bg": "#101216", "--code-ink": "#EDE8DF",
                "--plate-ink": "#EDE8DF",
                "--plate-cyan": "#4CC9D6",
                "--plate-amber": "#E6A835",
                "--seal": "#B52A1C"}.items():
            if (_vars24.get(_k24) or "").upper() != _want24:
                r24_ok = False
                r24_detail.append(
                    f"light token {_k24}="
                    f"{_vars24.get(_k24) or 'absent'} != {_want24}")
        _pairs24 = [("--ink", "--bg"), ("--ink-dim", "--bg"),
                    ("--ink-faint", "--bg"), ("--cyan", "--bg"),
                    ("--silver", "--bg"), ("--ink", "--panel2"),
                    ("--teal", "--bg"), ("--ink", "--panel"),
                    ("--ink-dim", "--panel")]
        for _fg, _bg in _pairs24:
            if _fg not in _vars24 or _bg not in _vars24:
                r24_ok = False
                r24_detail.append(f"{_fg}/{_bg} missing")
            elif _ratio24(_vars24[_fg], _vars24[_bg]) < 4.5:
                r24_ok = False
                r24_detail.append(
                    f"{_fg} on {_bg}: "
                    f"{_ratio24(_vars24[_fg], _vars24[_bg]):.2f} "
                    "< 4.5")
        # Chip/status tints are the soft tokens composited
        # over the bone shell (amber-soft .08, green-soft
        # .10, red-soft .06), never dark-theme tint hexes.
        for _fg, _alpha24 in (("--amber", 0.08),
                              ("--green", 0.10),
                              ("--red", 0.06)):
            if _fg in _vars24 and "--bg" in _vars24 and \
                    _ratio24(_vars24[_fg],
                             _comp24(_vars24[_fg], _alpha24,
                                     _vars24["--bg"])) < 4.5:
                r24_ok = False
                r24_detail.append(f"{_fg} chip contrast < 4.5")
        # Theme Increment: code wells read --code-ink on
        # --code-bg in both themes (spec tokens).
        if "--code-bg" not in _vars24 or "--code-ink" not in _vars24:
            r24_ok = False
            r24_detail.append("light code tokens absent")
        elif _ratio24(_vars24["--code-ink"],
                      _vars24["--code-bg"]) < 4.5:
            r24_ok = False
            r24_detail.append("code block contrast < 4.5")
    if 'id="theme-toggle"' in html or 'setAttribute("data-theme","light")' not in html:
        r24_ok = False; r24_detail.append("dead theme toggle present or permanent light init absent")
    # --- R24 extension (Cycle 21): badge + chip contrast in
    # BOTH themes. The HUMAN-DISCOVERED badge shipped a
    # dark-theme literal (#cfe0e4) with no light override —
    # 1.23:1 in light mode. Every badge variant, the .chip
    # family and the evidence status chips are now computed
    # from the shipped CSS values. ---
    # Theme Increment: the shipped :root is the template
    # block PLUS the Observatory token block in cycle20.css
    # (embedded later, wins ties) — merge every :root block
    # in document order so contrast recomputes the values
    # the browser actually resolves.
    def _merge_vars24(blocks):
        merged = {}
        for _b in blocks:
            merged.update(re.findall(
                r"(--[\w-]+):\s*(#[0-9A-Fa-f]{6})", _b))
        return merged
    _html_np = re.sub(r"@media print\{.*?\n\}", "", html, flags=re.S)
    _dvars24 = _merge_vars24(re.findall(r":root\{(.*?)\}",
                                        _html_np, re.S))
    _lvars24 = _merge_vars24(re.findall(
        r'\[data-theme="light"\]\{(.*?)\}', _html_np, re.S))
    def _merge_rgba24(blocks):
        # RSI-33: rgba token values merged last-wins like
        # _merge_vars24, so contrast composites derive from
        # the token the browser resolves — never hardcoded
        # alphas beside an existence search.
        merged = {}
        for _b in blocks:
            for _nm, _r, _g, _bl, _a in re.findall(
                    r"(--[\w-]+):\s*rgba\(\s*(\d+)\s*,\s*"
                    r"(\d+)\s*,\s*(\d+)\s*,\s*([0-9.]+)\s*\)",
                    _b):
                merged[_nm] = (
                    "#%02X%02X%02X" % (int(_r), int(_g),
                                       int(_bl)),
                    float(_a))
        return merged
    _drgba24 = _merge_rgba24(re.findall(r":root\{(.*?)\}",
                                         html, re.S))
    _lrgba24 = _merge_rgba24(re.findall(
        r'\[data-theme="light"\]\{(.*?)\}', _html_np, re.S))
    def _rule_color24(pattern):
        # (?<![-\w]) keeps border-color: from posing as color:.
        # Last match wins: cycle20.css is embedded after the
        # template stylesheet, so its overrides are the
        # colours the browser resolves.
        mms = re.findall(pattern +
                         r"\{[^}]*?(?<![-\w])color:\s*([^;}]+)",
                         html)
        return mms[-1].strip() if mms else None
    def _resolve24(val, varmap):
        if val is None:
            return None
        vm = re.match(r"var\((--[\w-]+)\)", val)
        if vm:
            return varmap.get(vm.group(1))
        return val if re.match(r"#[0-9A-Fa-f]{6}$", val) else None
    def _pair24(label, fg, bgs):
        nonlocal_ok = fg is not None
        if not nonlocal_ok:
            r24_detail.append(f"{label}: colour unresolvable")
            return False
        ok = True
        for _bg in bgs:
            if _ratio24(fg, _bg) < 4.5:
                ok = False
                r24_detail.append(
                    f"{label}: {_ratio24(fg, _bg):.2f} < 4.5 "
                    f"on {_bg}")
        return ok
    if not _dvars24 or not _lvars24:
        r24_ok = False
        r24_detail.append("theme var blocks unparseable for "
                          "badge/chip contrast")
    else:
        _dpanel = _dvars24.get("--panel", "#F4EFE6")
        _dbg = _dvars24.get("--bg", "#F4EFE6")
        _lpanel = _lvars24.get("--panel", "#F4EFE6")
        _lbg = _lvars24.get("--bg", "#F4EFE6")
        # Light badge/chip backgrounds are translucent cyan
        # over the surface beneath; check the composite over
        # both panel and page background (worst case wins).
        _lcyan24 = _lvars24.get("--cyan", "#0E5B6B")
        _lbadge_bgs = [_comp24(_lcyan24, 0.10, _lpanel),
                       _comp24(_lcyan24, 0.10, _lbg)]
        _lchip_bgs = [_comp24(_lcyan24, 0.10, _lpanel),
                      _comp24(_lcyan24, 0.10, _lbg)]
        _badges24 = [
            ("badge base", r"\.badge"),
            ("badge human (HUMAN-DISCOVERED)", r"\.badge\.human"),
            ("badge machine", r"\.badge\.machine"),
            ("badge ai", r"\.badge\.ai"),
            ("badge pending", r"\.badge\.pending"),
            ("badge repro", r"\.badge\.repro"),
            ("badge challenge", r"\.badge\.challenge"),
        ]
        for _label, _sel in _badges24:
            _draw = _rule_color24(_sel)
            _dfg = _resolve24(_draw, _dvars24)
            if not _pair24(_label + " dark", _dfg,
                           [_dpanel, _dbg]):
                r24_ok = False
            _lraw = _rule_color24(
                r'\[data-theme="light"\] ' + _sel)
            _lfg = _resolve24(
                _lraw if _lraw is not None else _draw, _lvars24)
            if not _pair24(_label + " light", _lfg, _lbadge_bgs):
                r24_ok = False
        for _label, _sel, _dbgs, _lbgs in [
                ("chip text", r"\.chip", [_dpanel], _lchip_bgs),
                ("chip-rel", r"\.chip \.chip-rel", [_dpanel],
                 _lchip_bgs),
                ("chip concept", r"\.chip\.concept", [_dpanel],
                 _lchip_bgs)]:
            _draw = _rule_color24(_sel)
            if not _pair24(_label + " dark",
                           _resolve24(_draw, _dvars24), _dbgs):
                r24_ok = False
            if not _pair24(_label + " light",
                           _resolve24(_draw, _lvars24), _lbgs):
                r24_ok = False
        # Evidence status chips: coloured text on the bone
        # panel, and on its soft tint composited over bone
        # (green-soft .10, red-soft .06, amber-soft .08) —
        # identical shell in both themes.
        for _label, _var, _alpha24, _pin24 in [
                ("status ok", "--green", 0.10, "#0E5B6B"),
                ("status no", "--red", 0.06, "#171614"),
                ("status na", "--amber", 0.08, "#8C5100")]:
            if not _pair24(_label + " dark",
                           _dvars24.get(_var), [_dpanel, _dbg]):
                r24_ok = False
            if not _pair24(
                    _label + " light", _lvars24.get(_var),
                    [_comp24(_lvars24.get(_var, _pin24),
                             _alpha24, _lbg)]):
                r24_ok = False
        if not _pair24("sub-badge dark", _dvars24.get("--green"),
                       [_dpanel]):
            r24_ok = False
        if not _pair24("sub-badge light", _lvars24.get("--green"),
                       [_lvars24.get("--panel2", "#EAE3D5")]):
            r24_ok = False
        # Cycle 23: route-comparator badges + knockout banner
        # text pairs (WS-C/WS-D computed ratios; recomputed
        # here from shipped vars so a theme drift fails).
        _dpanel2 = _dvars24.get("--panel2", "#EAE3D5")
        _lpanel2 = _lvars24.get("--panel2", "#EAE3D5")
        for _label, _sel in [
                ("route-badge verified",
                 r"\.route-badge\.verified"),
                ("route-badge literature",
                 r"\.route-badge\.literature"),
                ("rc-side label", r"\.rc-side"),
                ("knockout banner head",
                 r"\.knockout-banner-head"),
                ("knockout banner text",
                 r"\.knockout-banner"),
                ("learn nav link", r"\.learn-nav a"),
                ("learn read-aloud", r"\.learn-read"),
                ("learn answer summary",
                 r"\.learn-answer summary"),
                ("learn glossary symbol",
                 r"\.learn-glossary td code")]:
            _draw = _rule_color24(_sel)
            if not _pair24(_label + " dark",
                           _resolve24(_draw, _dvars24),
                           [_dpanel, _dpanel2, _dbg]):
                r24_ok = False
            _lraw = _rule_color24(
                r'\[data-theme="light"\] ' + _sel)
            if not _pair24(_label + " light",
                           _resolve24(
                               _lraw if _lraw is not None
                               else _draw, _lvars24),
                           [_lpanel, _lpanel2, _lbg]):
                r24_ok = False
        # Cycle 24 Inc 1: .btn pair (the Contribute form CTA
        # reuses .btn; .contribute-form-btn adds no colour
        # override). Text is var(--cyan); background is the
        # shipped --cyan-soft token (hover --cyan-hover),
        # composited over the surface beneath — panel inside
        # the submit box, page bg elsewhere. Both themes.
        _btn_draw24 = _rule_color24(r"\.btn")
        # RSI-33 cascade-effective extraction: two same-scope
        # .btn rules declare background (template + cycle20
        # override); the browser resolves the LAST. The old
        # existence search measured the dead rule, so a
        # winner-only drift stayed green (R24-2 masking
        # hole). Extract the winner, require the token, and
        # composite from the token's own rgba values.
        _btn_base_m24 = re.findall(
            r"\.btn\{[^}]{0,2000}?background:\s*([^;}]+)",
            html)
        _btn_base24 = _btn_base_m24[-1].strip() \
            if _btn_base_m24 else None
        _btn_hov_m24 = re.findall(
            r"\.btn:hover\{[^}]{0,2000}?background:\s*([^;}]+)",
            html)
        _btn_hover24 = _btn_hov_m24[-1].strip() \
            if _btn_hov_m24 else None
        _btn_pairs24 = []
        for _bsel24, _bval24, _btok24, _btag24 in (
                (".btn", _btn_base24, "--cyan-soft", "base"),
                (".btn:hover", _btn_hover24, "--cyan-hover",
                 "hover")):
            if _bval24 != f"var({_btok24})":
                r24_ok = False
                r24_detail.append(
                    f"{_bsel24} cascade background is "
                    f"{_bval24!r} (expected var({_btok24})) "
                    "— contrast pair unresolvable")
            else:
                _btn_pairs24.append((_btag24, _btok24))
        for _btag24, _btok24 in _btn_pairs24:
            for _btheme24, _brmap24, _bvmap24, _bpan24, \
                    _bbg24 in (
                    ("dark", _drgba24, _dvars24, _dpanel,
                     _dbg),
                    ("light", _lrgba24, _lvars24, _lpanel,
                     _lbg)):
                _brgba24 = _brmap24.get(_btok24)
                if _brgba24 is None:
                    r24_ok = False
                    r24_detail.append(
                        f".btn {_btag24} {_btheme24}: "
                        f"{_btok24} rgba unresolvable — "
                        "contrast pair unresolvable")
                    continue
                _bfg24, _balpha24 = _brgba24
                if not _pair24(
                        f".btn {_btag24} {_btheme24}",
                        _resolve24(_btn_draw24, _bvmap24),
                        [_comp24(_bfg24, _balpha24, _bpan24),
                         _comp24(_bfg24, _balpha24, _bbg24)]):
                    r24_ok = False
        # Theme Increment pairs: every new text surface in
        # both themes (wow strip, progress, empty states,
        # refusal, statement callouts, status telemetry).
        _dstage = _dvars24.get("--stage-bg", "#101216")
        _lstage = _lvars24.get("--stage-bg", "#101216")
        _dcode = _dvars24.get("--code-bg", "#101216")
        _lcode = _lvars24.get("--code-bg", "#101216")
        for _label, _fgvar, _dbgs, _lbgs in [
                ("plate-ink on stage", "--plate-ink",
                 [_dstage], [_lstage]),
                ("plate-ink on code-bg", "--plate-ink",
                 [_dcode], [_lcode]),
                ("plate-cyan on stage", "--plate-cyan",
                 [_dstage], [_lstage]),
                ("plate-cyan on code-bg", "--plate-cyan",
                 [_dcode], [_lcode]),
                ("plate-amber on stage", "--plate-amber",
                 [_dstage], [_lstage]),
                ("plate-amber on code-bg", "--plate-amber",
                 [_dcode], [_lcode]),
                ("seal on bg", "--seal", [_dbg], [_lbg]),
                ("seal-ink on seal", "--seal-ink",
                 [_dvars24.get("--seal", "#B52A1C")],
                 [_lvars24.get("--seal", "#B52A1C")]),
                ("cyan telemetry on bg-elev", "--cyan",
                 [_dvars24.get("--bg-elev", "#F4EFE6")],
                 [_lvars24.get("--bg-elev", "#F4EFE6")]),
                ("phosphor on panel", "--phosphor",
                 [_dpanel, _dpanel2, _dbg], [_lpanel, _lpanel2, _lbg]),
                ("amber on panel", "--amber",
                 [_dpanel, _dpanel2], [_lpanel, _lpanel2]),
                ("red on panel", "--red",
                 [_dpanel, _dpanel2], [_lpanel, _lpanel2]),
                ("human-ink on panel", "--human-ink",
                 [_dpanel], [_lpanel]),
                ("code-ink on code-bg", "--code-ink",
                 [_dcode], [_lcode]),
                ("teal label on panel", "--teal",
                 [_dpanel, _dpanel2], [_lpanel, _lpanel2])]:
            if not _pair24(_label + " dark",
                           _dvars24.get(_fgvar), _dbgs):
                r24_ok = False
            if not _pair24(_label + " light",
                           _lvars24.get(_fgvar), _lbgs):
                r24_ok = False
        for _label, _sel, _dbgs, _lbgs in [
                ("wow-chip text", r"\.wow-chip",
                 [_dpanel2], [_lpanel2]),
                ("wow-label", r"\.wow-label",
                 [_dpanel], [_lpanel]),
                ("progress pill", r"\.progress-pill",
                 [_dbg], [_lbg]),
                ("graph-empty text", r"\.graph-empty",
                 [_dpanel], [_lpanel]),
                ("ask-starter", r"\.ask-starters button",
                 [_dpanel2], [_lpanel2]),
                ("reset-prefs", r"\.reset-prefs",
                 [_dbg], [_lbg]),
                ("math-statement", r"\.math-statement",
                 [_dpanel2], [_lpanel2])]:
            _draw = _rule_color24(_sel)
            if not _pair24(_label + " dark",
                           _resolve24(_draw, _dvars24), _dbgs):
                r24_ok = False
            _lraw = _rule_color24(
                r'\[data-theme="light"\] ' + _sel)
            if not _pair24(_label + " light",
                           _resolve24(
                               _lraw if _lraw is not None
                               else _draw, _lvars24), _lbgs):
                r24_ok = False
    check("R24 permanent bone shell WCAG AA contrast, no theme toggle",
          r24_ok, "; ".join(r24_detail[:6])
          if r24_detail else "all light pairs >= 4.5")

    # --- R25: Cycle 21 Part A live-test fix bundle ---
    # Focus visibility, live search wiring, filter auto-refit,
    # MN-id deep links (extracted + Node-tested), evidence-table
    # stacking, canvas redraw resilience, Levels 0-4 copy.
    # Code/CSS-presence + pure-function checks; rendered
    # behaviour is live-checked by the parent (no DOM on VM).
    r25_ok, r25_detail = True, []
    def _need25(frag, label):
        if frag not in html:
            r25_detail.append(f"{label}: {frag!r} absent")
    # 1. Keyboard focus visibility.
    _need25(".graph-mirror-btn:focus-visible", "focus CSS")
    _need25("focusHighlight", "focus mapping")
    _need25("focusRingSpec", "focus ring")
    _need25("ensureVisibleView", "focus camera")
    _fv = re.search(r"\.graph-mirror-btn:focus-visible\{([^}]*)\}",
                    html)
    if not _fv or "outline:3px" not in _fv.group(1) \
            or "clip:auto" not in _fv.group(1):
        r25_ok = False
        r25_detail.append("mirror :focus-visible rule lacks "
                          "visible outline/unclip")
    # 3. Live graph search wiring.
    _need25("_searchEl.addEventListener('input'", "search input")
    _need25("searchedTheorems", "search filter")
    _need25("function searchTheorems", "search matcher")
    # 4. Filter/search auto-refit; Reset = fit-all.
    _need25("function fitViewToBox", "refit maths")
    _need25("function refitToVisible", "refit")
    _need25("refitToVisible();", "refit called")
    _need25("animateTo(fitView())", "reset fit-all")
    # 5. Deep links: selection writes hash via replaceState.
    _need25("history[p?'pushState':'replaceState']", "push/replaceState (N23)")
    _need25("addEventListener('popstate',applyHash)", "popstate (N23)")
    if html.count("setHash('#proof=' + id)") < 2:
        r25_ok = False
        r25_detail.append("selection->hash wiring: expected "
                          "openDetail + graph selection setHash")
    _need25("resolveProofRef", "MN-id resolver")
    _need25("C21-HASH-PURE-START", "hash pure block")
    # 6. Evidence table responsive structure.
    _need25("table.evidence{table-layout:fixed", "evidence fixed")
    _need25(".insp-body table.evidence tr{", "inspector stack")
    _need25("td.ev-status", "status cell class")
    _need25("table.evidence td.ev-status .status"
            "{white-space:normal}", "status chip wrap")
    _need25("'<td class=\"ev-status\">'", "status cell emitted")
    # 8. Canvas redraw resilience.
    _need25("ResizeObserver", "resize observer")
    _need25("visibilitychange", "visibility redraw")
    _need25("MutationObserver", "theme observer")
    _need25("addEventListener('scroll'", "scroll redraw")
    _need25("function drawDecision", "zero-size guard")
    _need25("makeRedrawScheduler", "redraw scheduler")
    _need25("pendingLayout", "deferred layout")
    # 9. Levels 0-4 copy; maturity ladder stays 1-4.
    _need25("Proof Journeys", "more 0-4")
    _need25("Proof Journey — Levels 0 to 4", "heading 0-4")
    _need25("Levels 0–4 (five levels)", "detail 0-4")
    _need25("Maturity ladder — Levels 1 to 4", "ladder label")
    for _stale in ("Proof Journey · Levels 1–4",
                   "Proof Journey — Levels 1 to 4",
                   "Proof Journey — Levels 1–4"):
        if _stale in html:
            r25_ok = False
            r25_detail.append(f"stale journey copy {_stale!r}")
    _lv25 = re.search(r"var LEVELS = \[(.*?)\];\s*var ", html, re.S)
    _ns25 = sorted({int(x) for x in
                    re.findall(r"\{ n:(\d+),", _lv25.group(1))}) \
        if _lv25 else []
    if _ns25 != [1, 2, 3, 4]:
        r25_ok = False
        r25_detail.append(f"maturity ladder levels {_ns25} != "
                          "[1, 2, 3, 4]")
    for _k, _nm25 in enumerate(
            ("Plain English (L0)", "Clear Proof (L1)",
             "University (L2)", "Formal Spec (L3)",
             "Lean 4 Code (L4)")):
        _need25(f'"{_nm25}"', f"depth dial level {_k} name")
    # Ask placeholder example is also a clickable chip.
    _need25('data-ask-example="What does the Fundamental '
            'Theorem of Arithmetic depend on?"', "ask deps chip")
    # 5 (behavioural): extract the shipped hash pure block and
    # Node-test parser/resolver/serializers.
    import shutil as _sh25
    import subprocess as _sp25
    import tempfile as _tf25
    _hm = re.search(r"/\* C21-HASH-PURE-START \*/(.*?)/\* "
                    r"C21-HASH-PURE-END \*/", html, re.S)
    _node25 = _sh25.which("node")
    if not _hm:
        r25_ok = False
        r25_detail.append("hash pure block not extractable")
    elif not _node25:
        r25_ok = False
        r25_detail.append("node not on PATH for hash tests")
    else:
        _js25 = (_hm.group(1) + "\n"
                 "const P=[{id:'cantor',mnId:'MN-THM-000013'},"
                 "{id:'fta',mnId:'MN-THM-000005'}];\n"
                 "const out={};\n"
                 "out.slug=parseHash('#proof=cantor');\n"
                 "out.mn=parseHash('#proof=MN-THM-000013');\n"
                 "out.mnLow=parseHash('#proof=mn-thm-000013');\n"
                 "out.lab=parseHash('#lab=RL-001');\n"
                 "out.labLow=parseHash('#lab=rl-007');\n"
                 "out.ai=parseHash('#ai=AI-001');\n"
                 "out.view=parseHash('#view=journey');\n"
                 "out.viewContrib=parseHash('#view=contribute');\n"
                 "out.junk=parseHash('#nonsense');\n"
                 "out.empty=parseHash('');\n"
                 "out.bare=parseHash('#');\n"
                 "out.resSlug=resolveProofRef('cantor',P);\n"
                 "out.resMn=resolveProofRef('MN-THM-000013',P);\n"
                 "out.resMnLow=resolveProofRef('mn-thm-000005',P);\n"
                 "out.resUnknown=resolveProofRef('MN-THM-999999',P);\n"
                 "out.rt=resolveProofRef("
                 "parseHash(hashForProof('fta')).proofRef,P);\n"
                 "out.rtView=parseHash(hashForView('lean')).view;\n"
                 "out.rtLab=parseHash(hashForItem('lab','RL-003'))"
                 ".item;\n"
                 "console.log(JSON.stringify(out));\n")
        try:
            with _tf25.TemporaryDirectory() as _td:
                _jp = Path(_td) / "hash.js"
                _jp.write_text(_js25, encoding="utf-8")
                _r25 = _sp25.run([_node25, str(_jp)],
                                 capture_output=True, text=True)
            if _r25.returncode != 0:
                r25_ok = False
                r25_detail.append("hash node run failed: "
                                  + _r25.stderr[-200:])
            else:
                _got = json.loads(_r25.stdout)
                _exp = {
                    "slug": {"view": "detail",
                             "proofRef": "cantor"},
                    "mn": {"view": "detail",
                           "proofRef": "MN-THM-000013"},
                    "mnLow": {"view": "detail",
                              "proofRef": "mn-thm-000013"},
                    "lab": {"view": "lab", "proof": None,
                            "item": "lab-RL-001",
                            "hash": "#lab=RL-001"},
                    "labLow": {"view": "lab", "proof": None,
                               "item": "lab-RL-007",
                               "hash": "#lab=RL-007"},
                    "ai": {"view": "ai", "proof": None,
                           "item": "ai-AI-001",
                           "hash": "#ai=AI-001"},
                    "view": {"view": "journey", "proof": None},
                    "viewContrib": {"view": "contribute",
                                    "proof": None},
                    "junk": None, "empty": None, "bare": None,
                    "resSlug": "cantor", "resMn": "cantor",
                    "resMnLow": "fta", "resUnknown": None,
                    "rt": "fta", "rtView": "lean",
                    "rtLab": "lab-RL-003",
                }
                for _k, _v in _exp.items():
                    if _got.get(_k) != _v:
                        r25_ok = False
                        r25_detail.append(
                            f"hash {_k}: got {_got.get(_k)!r} "
                            f"want {_v!r}")
        except (OSError, ValueError) as _e25:
            r25_ok = False
            r25_detail.append(f"hash check error: {_e25}")
    if r25_detail:
        r25_ok = False
    check("R25 Cycle 21 Part A live-test fix bundle",
          r25_ok, "; ".join(r25_detail[:6])
          if r25_detail else "focus/search/refit/hash/"
          "evidence/redraw/copy guards pass")

    # --- R26: Cycle 22 paths/clusters/polish bundle ---
    r26_ok, r26_detail = True, []
    def _need26(frag, label):
        if frag not in html:
            r26_detail.append(f"{label}: {frag!r} absent")
    _gp26 = model.get("guided_paths", [])
    _gp_ids26 = {g.get("id") for g in _gp26}
    for _gid, _title in (
            ("MN-GP-000002", "From Peano Axioms to FTA"),
            ("MN-GP-000003", "Building the Real Numbers")):
        if _gid not in _gp_ids26:
            r26_detail.append(f"guided path {_gid} missing")
        _need26(_title, f"guided path {_gid} title")
    if html.count('<button class="btn ghost small" '
                  'data-path-step="-1"') != len(_gp26):
        r26_detail.append("stepper previous-button count != paths")
    if html.count('<button class="btn ghost small" '
                  'data-path-step="1"') != len(_gp26):
        r26_detail.append("stepper next-button count != paths")
    if html.count('<ol class="path-steps" data-path-steps>') \
            != len(_gp26):
        r26_detail.append("stepper step-list count != paths")
    _motivates26 = 0
    for _g in _gp26:
        _steps26 = list(_g.get("steps") or [])
        for _b in _g.get("branches") or []:
            _steps26 += _b.get("steps") or []
        _motivates26 += sum(1 for _s in _steps26
                            if _s.get("link") == "motivates")
    # Count the rendered label markup only — the Learn
    # guide quotes the phrase in prose (Cycle 23).
    if html.count("motivating link (not a dependency edge)"
                  "</span>") != _motivates26:
        r26_detail.append("motivates rendering count mismatch")
    for _frag, _label in (
            ("C22-PATH-STEPPER-PURE-START", "stepper pure"),
            ("function pathStepNext", "stepper next"),
            ("function pathStepLabel", "stepper label"),
            ("initPathSteppers", "stepper init"),
            ("Companion declaration in the same formalisation",
             "companion label"),
            ("Alternative formalisation of the same proof",
             "alternative label"),
            ("Lean core declaration", "core declaration label"),
            ("clusterPills", "cluster pills"),
            ("mirrorEntries", "cluster mirror"),
            ("setFieldCollapsed", "cluster setter"),
            ("expandFieldsFor", "cluster search expand"),
            ("clusterHiddenCount", "cluster counter"),
            ("clusterSummary", "cluster counter summary"),
            ("graph-clusters", "cluster chips container"),
            ("drawDeferAction", "defer action"),
            ("schedule: false", "defer schedules no frame"),
            ("firstVisibleHit", "visible Enter hit"),
            ("currentVisibleIds", "visible Enter set")):
        _need26(_frag, _label)
    # Companion flags in PROOFS data must match the model exactly.
    _fml_by_id26 = {f["id"]: f for f in model["formal_proofs"]}
    _alt_total26 = 0
    _companion_total26 = 0
    for _t in model["theorems"]:
        _main26 = next(p for p in model["proofs"]
                       if p["theorem_id"] == _t["id"]
                       and p["route_class"] == "main")
        _primary26 = _fml_by_id26.get(_main26.get("formalisation"))
        for _f in model["formal_proofs"]:
            if _f.get("proof_id") == _main26["id"] and (
                    _primary26 is None
                    or _f["id"] != _primary26["id"]):
                _alt_total26 += 1
                if _primary26 is not None and \
                        _f["lean_source"] == _primary26["lean_source"]:
                    _companion_total26 += 1
    if len(re.findall(r'"companion":\s*true', html)) != _companion_total26:
        r26_detail.append("companion true count mismatch")
    if len(re.findall(r'"companion":\s*false', html)) != \
            _alt_total26 - _companion_total26:
        r26_detail.append("companion false count mismatch")
    _core_ids26 = {f["id"] for f in model["formal_proofs"]
                   if f.get("declaration_home") == "lean_core"}
    if _core_ids26 != {"MN-FML-000026", "MN-FML-000027"}:
        r26_detail.append(f"core FML set {_core_ids26!r}")
    # Stepper pure logic, extracted from the shipped HTML.
    import shutil as _sh26
    import subprocess as _sp26
    import tempfile as _tf26
    _sm26 = re.search(r"/\* C22-PATH-STEPPER-PURE-START \*/(.*?)"
                      r"/\* C22-PATH-STEPPER-PURE-END \*/", html,
                      re.S)
    _node26 = _sh26.which("node")
    if not _sm26:
        r26_detail.append("stepper pure block not extractable")
    elif not _node26:
        r26_detail.append("node not on PATH for R26")
    else:
        _js26 = (_sm26.group(1) + "\n"
                 "const out={};\n"
                 "out.mid=pathStepNext(1,1,4);\n"
                 "out.end=pathStepNext(3,1,4);\n"
                 "out.start=pathStepNext(0,-1,4);\n"
                 "out.empty=pathStepNext(0,1,0);\n"
                 "out.label=pathStepLabel(2,5);\n"
                 "out.emptyLabel=pathStepLabel(0,0);\n"
                 "console.log(JSON.stringify(out));\n")
        try:
            with _tf26.TemporaryDirectory() as _td26:
                _jp26 = Path(_td26) / "stepper.js"
                _jp26.write_text(_js26, encoding="utf-8")
                _r26 = _sp26.run([_node26, str(_jp26)],
                                 capture_output=True, text=True)
            if _r26.returncode != 0:
                r26_detail.append("stepper node run failed: "
                                  + _r26.stderr[-200:])
            else:
                _got26 = json.loads(_r26.stdout)
                _exp26 = {"mid": 2, "end": 3, "start": 0,
                          "empty": 0, "label": "Step 3 of 5",
                          "emptyLabel": "Step 0 of 0"}
                if _got26 != _exp26:
                    r26_detail.append(
                        f"stepper transitions {_got26!r}")
        except (OSError, ValueError) as _e26:
            r26_detail.append(f"stepper check error: {_e26}")
        _cluster_test26 = (_HERE.parent / "cycle22-work" / "ws-c"
                           / "test_clusters.js")
        if not _cluster_test26.exists():
            r26_detail.append("cluster Node suite missing")
        else:
            _rc26 = _sp26.run([_node26, str(_cluster_test26)],
                              capture_output=True, text=True)
            if _rc26.returncode != 0:
                r26_detail.append(
                    "cluster Node suite failed: "
                    + (_rc26.stdout + _rc26.stderr)[-300:])
    # Synthetic 30-theorem geometry: a-e must stay clean; f is
    # reported honestly in the success detail.
    _synth_f26 = {}
    try:
        if str(_HERE) not in sys.path:
            sys.path.insert(0, str(_HERE))
        import copy as _copy26
        import graph_layout as _gl26
        _synth26 = _copy26.deepcopy(model)
        _sources26 = [_synth26["theorems"][-1],
                      _synth26["theorems"][0],
                      _synth26["theorems"][len(_synth26["theorems"]) // 2],
                      _synth26["theorems"][3]]
        for _i26, _src26 in enumerate(_sources26):
            _clone26 = _copy26.deepcopy(_src26)
            _clone26["id"] = f"MN-THM-90000{_i26 + 1}"
            _clone26["legacy_id"] = f"synthetic-{_i26 + 1}"
            _clone26["title"] = (
                f"Synthetic Benchmark {_i26 + 1} — "
                + _src26["title"].split(" — ")[0])
            _clone26["prerequisites"] = [_src26["id"]]
            _clone26["dependents"] = []
            _synth26["theorems"].append(_clone26)
            _synth26["dependencies"].append({
                "id": f"MN-DEP-90000{_i26 + 1}",
                "from_id": _clone26["id"],
                "to_id": _src26["id"],
                "from_kind": "theorem", "to_kind": "theorem",
                "relationship": "depends_on",
                "source": "MN-SRC-000008"})
        if len(_synth26["theorems"]) != len(model["theorems"]) + 4:
            r26_detail.append(
                "synthetic model is not current+4 theorems")
        _labels26 = _gl26.resolve_labels(_synth26, None)
        _layout26 = _gl26.compute_layout(_synth26, _labels26,
                                         repair=False)
        for _which26 in ("desktop", "narrow"):
            _rep26 = _gl26.verify_geometry(
                _layout26[_which26], _labels26)
            _ae26 = (_rep26["hard"]
                     - _rep26["counts"]["f_curve_crossings"])
            _synth_f26[_which26] = _rep26["counts"][
                "f_curve_crossings"]
            if _ae26 != 0:
                r26_detail.append(
                    f"synthetic30 {_which26} a-e={_ae26}")
    except Exception as _e26:  # named failure, never a crash
        r26_detail.append(f"synthetic30 error: {_e26}")
    if r26_detail:
        r26_ok = False
    check("R26 Cycle 22 paths/clusters/polish bundle",
          r26_ok, "; ".join(r26_detail[:6])
          if r26_detail else
          f"stepper+clusters+companion pass; synthetic30 f="
          f"{_synth_f26}")

    # --- R27: Cycle 22 live-fix init-order refresh contract ---
    # The v22 live test found the counter stuck at "Showing 0
    # of 26" and the cluster chips missing: the wiring's
    # script-eval applyFilters() ran before graph init, read a
    # cluster summary over an empty pos, and poisoned the
    # chips container with a detached element. R27 pins the
    # fix contract in the shipped bytes and runs the Node
    # init-order harness (cycle22-work/livefix/
    # test_init_order.js), which evaluates the shipped graph
    # block verbatim against a DOM stub in browser eval order
    # and asserts counter/chips/mirror consistency pre-init,
    # post-init, on cluster toggle, on search auto-expand,
    # on filter change, and through the deferred-layout path.
    # Honest limit: no pixel rendering on this VM — the live
    # re-test remains the rendering authority.
    r27_ok, r27_detail = True, []
    def _need27(frag, label):
        if frag not in html:
            r27_detail.append(f"{label}: {frag!r} absent")
    _need27("window.onClusterChange = function",
            "wiring cluster-change callback")
    _need27("function refreshGraphCount()",
            "single counter refresh path")
    _need27("if (!layout) return null;",
            "clusterSummary pre-init readiness")
    _need27("clustersEl.isConnected",
            "chips container re-attach")
    _need27("clusterChange: function()",
            "graph cluster-change notifier")
    if html.count("cb.clusterChange();") != 5:
        r27_detail.append(
            "cb.clusterChange() call sites "
            f"{html.count('cb.clusterChange();')} != 5 "
            "(loadLayout/applyVisibility/setFieldCollapsed/"
            "expandFieldsFor/setAllFieldsCollapsed — "
            "Cycle 23 collapse-all routes through the same "
            "single refresh path)")
    for _src27 in ("graph_v2.js", "graph_wiring.js"):
        _src_text27 = (_HERE / _src27).read_text(encoding="utf-8")
        if _src_text27 not in html:
            r27_detail.append(
                f"{_src27} not embedded verbatim in shipped "
                "HTML (harness would test stale bytes)")
    import shutil as _sh27
    import subprocess as _sp27
    _node27 = _sh27.which("node")
    _harness27 = (_HERE.parent / "cycle22-work" / "livefix"
                  / "test_init_order.js")
    if not _node27:
        r27_detail.append("node not on PATH for R27")
    elif not _harness27.exists():
        r27_detail.append("init-order harness missing")
    else:
        _r27 = _sp27.run(
            [_node27, str(_harness27), str(HTML)],
            capture_output=True, text=True)
        if _r27.returncode != 0:
            _fails27 = [ln for ln in _r27.stdout.splitlines()
                        if ln.startswith("FAIL")]
            r27_detail.append(
                "init-order harness failed: "
                + ("; ".join(_fails27[:4]) or
                   (_r27.stdout + _r27.stderr)[-300:]))
    if r27_detail:
        r27_ok = False
    check("R27 Cycle 22 live-fix init-order counter/cluster "
          "refresh contract",
          r27_ok, "; ".join(r27_detail[:6])
          if r27_detail else
          "counter/chips/mirror consistent pre+post init, "
          "toggles/search/filter refresh, deferred layout ok")

    # --- R28a: dependency knockout blast radius (Cycle 23) ---
    # Python BFS over the model's dependency edges is the
    # authority; the shipped JS blastRadius (PURE, verbatim-
    # pinned by R27) must reproduce it exactly on the shipped
    # NODES/EDGES for probe roots incl. bezout, completeness
    # and cantor (= 1: halting-problem-undecidability, v45).
    # The banner scope caveat must be
    # present verbatim; collapse-all/expand-all controls must
    # exist and route through cb.clusterChange (R27 pin = 5).
    r28a_detail = []
    _legacy28 = {t["id"]: t["legacy_id"]
                 for t in model["theorems"]}
    _kind28 = {}
    for _t in model["theorems"]:
        _kind28[_t["legacy_id"]] = "theorem"
    for _c in model["concepts"]:
        _kind28[_c["id"]] = "concept"
    _deps28 = {}
    for _d in model["dependencies"]:
        _f = _legacy28.get(_d["from_id"], _d["from_id"])
        _to = _legacy28.get(_d["to_id"], _d["to_id"])
        _deps28.setdefault(_to, []).append(_f)
    _nthm28 = len(model["theorems"])

    def _blast28(root):
        _dist = {root: 0}
        _front = [root]
        while _front:
            _next = []
            for _n in _front:
                for _dep in _deps28.get(_n, []):
                    if _dep not in _dist:
                        _dist[_dep] = _dist[_n] + 1
                        _next.append(_dep)
            _front = _next
        _aff = {k: v for k, v in _dist.items()
                if k != root and _kind28.get(k) == "theorem"}
        _direct = sorted(k for k, v in _aff.items() if v == 1)
        _indirect = sorted(k for k, v in _aff.items() if v > 1)
        _surv = _nthm28 - len(_aff) - (
            1 if _kind28.get(root) == "theorem" else 0)
        return {"direct": _direct, "indirect": _indirect,
                "affectedCount": len(_aff),
                "survivingCount": _surv}

    _probes28 = ["bezout", "completeness", "cantor",
                 "well-ordering", "c-contra", "c-div",
                 "sqrt2", "fta"]
    _expected28 = {r: _blast28(r) for r in _probes28}
    if _expected28["cantor"]["affectedCount"] != 1 or \
            _expected28["cantor"]["direct"] != [
                "halting-problem-undecidability"]:
        r28a_detail.append(
            "model BFS: cantor blast radius != 1 direct "
            "(halting-problem-undecidability) "
            "(model changed? re-derive probe expectation)")
    for _frag28a, _lab28a in (
            ("Independent proof routes outside the "
             "recorded chain may still exist.",
             "knockout scope caveat verbatim"),
            ("function blastRadius", "blastRadius pure fn"),
            ("Simulate removal", "simulate-removal control"),
            ("knockout-banner", "knockout banner"),
            ("Collapse all", "collapse-all button"),
            ("Expand all", "expand-all button"),
            ("setAllFieldsCollapsed",
             "collapse-all API")):
        if _frag28a not in html:
            r28a_detail.append(
                f"{_lab28a}: {_frag28a!r} absent")
    import shutil as _sh28a
    import subprocess as _sp28a
    import tempfile as _tf28a
    _node28a = _sh28a.which("node")
    _harness28a = (_HERE.parent / "cycle23-work"
                   / "coordinator" / "test_r28a.js")
    if not _node28a:
        r28a_detail.append("node not on PATH for R28a")
    elif not _harness28a.exists():
        r28a_detail.append("R28a harness missing")
    else:
        with _tf28a.NamedTemporaryFile(
                "w", suffix=".json", delete=False,
                encoding="utf-8") as _tf:
            json.dump(_expected28, _tf)
            _exp_path28 = _tf.name
        _r28a = _sp28a.run(
            [_node28a, str(_harness28a), str(HTML),
             _exp_path28],
            capture_output=True, text=True)
        if _r28a.returncode != 0:
            _fails28a = [ln for ln in
                         _r28a.stdout.splitlines()
                         if ln.startswith("FAIL")]
            r28a_detail.append(
                "R28a harness failed: "
                + ("; ".join(_fails28a[:4])
                   or (_r28a.stdout + _r28a.stderr)[-300:]))
    check("R28a knockout blast radius == model BFS + "
          "caveat + collapse-all (Cycle 23)",
          not r28a_detail, "; ".join(r28a_detail[:6])
          if r28a_detail else
          "JS blastRadius matches Python BFS for "
          + ", ".join(
              f"{r}={_expected28[r]['affectedCount']}"
              for r in _probes28))

    # --- R28b: proof route comparator honesty (Cycle 23) ---
    # Every theorem's emitted routes[] must equal its model
    # proof records (main first), and the verified flag must
    # re-derive from the model (proof verified AND its
    # formalisation verified). The renderer badges "Lean
    # verified" only on route.verified === true (WS-D Node
    # tests); here the shipped data + badge strings + the
    # WS-D contract checker are pinned.
    r28b_detail = []
    _fml_by_id28 = {f["id"]: f
                    for f in model["formal_proofs"]}
    _proofs_by_thm28 = {}
    for _pr in model["proofs"]:
        _proofs_by_thm28.setdefault(
            _pr["theorem_id"], []).append(_pr)
    _multi28 = 0
    for _p in proofs:
        _tid = _p.get("mnId")
        _recs = list(_proofs_by_thm28.get(_tid, []))
        _recs.sort(key=lambda r: 0 if r["route_class"]
                   == "main" else 1)
        _routes = _p.get("routes")
        if not isinstance(_routes, list):
            r28b_detail.append(f"{_tid}: routes absent")
            continue
        if len(_recs) >= 2:
            _multi28 += 1
        if len(_routes) != len(_recs):
            r28b_detail.append(
                f"{_tid}: routes {len(_routes)} != model "
                f"proofs {len(_recs)}")
            continue
        for _rt, _rec in zip(_routes, _recs):
            _rf = _fml_by_id28.get(
                _rec.get("formalisation"))
            _want_v = (
                _rec.get("verification_status") == "verified"
                and _rf is not None
                and _rf.get("verification_status")
                == "verified")
            if _rt.get("proofId") != _rec["id"]:
                r28b_detail.append(
                    f"{_tid}: route order/id "
                    f"{_rt.get('proofId')} != {_rec['id']}")
            if _rt.get("verified") is not _want_v:
                r28b_detail.append(
                    f"{_rec['id']}: verified flag "
                    f"{_rt.get('verified')!r} != model "
                    f"derivation {_want_v!r}")
            if _rt.get("steps") != _rec["proof"]:
                r28b_detail.append(
                    f"{_rec['id']}: route steps != model "
                    "proof[] steps")
            if not _want_v and _rt.get("verified") is True:
                r28b_detail.append(
                    f"{_rec['id']}: unverified route "
                    "badged verified")
        if _routes and _routes[0].get("routeClass") \
                != "main":
            r28b_detail.append(
                f"{_tid}: routes[0] is not the main route")
    for _frag28, _lab28 in (
            ("Lean verified", "verified badge text"),
            ("Literature route · not separately formalised",
             "literature badge text"),
            ("renderRouteCompareHTML", "comparator renderer"),
            ("data-knockout", "knockout button wiring")):
        if _frag28 not in html:
            r28b_detail.append(f"{_lab28}: {_frag28!r} absent")
    import subprocess as _sp28b
    import tempfile as _tf28b
    _checker28 = (_HERE.parent / "cycle23-work" / "ws-d"
                  / "check_routes_contract.py")
    if not _checker28.exists():
        r28b_detail.append("WS-D routes checker missing")
    else:
        # v45a slimming: routes live in the lazy
        # established-detail-v45 asset, not inline PROOFS.
        # Run the contract checker on the test expansion
        # (`html`: islands + intern + detail merged into
        # PROOFS, the data a reader gets after the gated
        # load) -- never on the slim shell, where routes
        # are absent by design (R54 pins that split).
        with _tf28b.NamedTemporaryFile(
                "w", suffix=".html", delete=False,
                encoding="utf-8") as _tf28:
            _tf28.write(html)
            _merged_path28 = _tf28.name
        try:
            _r28b = _sp28b.run(
                [sys.executable, str(_checker28),
                 "--html", _merged_path28,
                 "--model", str(MODEL)],
                capture_output=True, text=True)
        finally:
            Path(_merged_path28).unlink(missing_ok=True)
        if _r28b.returncode != 0:
            r28b_detail.append(
                "WS-D routes checker failed: "
                + (_r28b.stdout + _r28b.stderr)[-300:])
    # R28b v44 Tier0 badge A-split (exact literals, badge-literals-lock):
    _labels28=[lab for th in model["theorems"] for lab in th.get("badgeLabels",[])]
    if _labels28.count("Multiple proof routes") != 31:
        r28b_detail.append(f"multiple-routes badge count {_labels28.count('Multiple proof routes')} != 31")
    if _labels28.count("Independent machine replay (L4)") != 4:
        r28b_detail.append("AI L4 badge literal count != 4 (exact Gemini lock)")
    if "Independent proof route" in _model_text and "Independent proof routes" not in _model_text.replace("Independent proof route","",1):
        pass
    if any(lab.startswith("Independent proof route") for lab in _labels28):
        r28b_detail.append("old singular badge literal still present")
    for _drop in ("fta","euclid-lemma","bezout","fermat","angle-sum","geom-sum","pigeonhole","cantor"):
        _th=next((x for x in model["theorems"] if x.get("legacy_id")==_drop),{})
        if "repro" in _th.get("badges",[]):
            r28b_detail.append(f"{_drop}: dropped repro badge still present")
    # N11=0 promoted: no publicLabel anywhere; RH statusLine exact safe line only.
    _safe="Community machine-checked (not re-run locally) \u00b7 No complete human read-through yet \u00b7 Clay prize Active"
    for _p28 in proofs:
        if _p28.get("publicLabel"):
            r28b_detail.append(f"N11 publicLabel non-empty: {_p28.get('id')}")
        _sl=_p28.get("statusLine") or ""
        if _p28.get("id")=="riemann-hypothesis" or _p28.get("legacy_id")=="riemann-hypothesis":
            if _sl != _safe: r28b_detail.append("RH statusLine != exact safe line")
        elif _sl:
            r28b_detail.append(f"statusLine on non-RH {_p28.get('id')}")
    if _safe not in html:
        r28b_detail.append("RH safe line absent from shipped HTML")
    check("R28b proof route comparator data + badge honesty "
          "(Cycle 23)",
          not r28b_detail, "; ".join(r28b_detail[:6])
          if r28b_detail else
          f"routes == model proofs for all theorems "
          f"({_multi28} multi-route), verified flags "
          "re-derived, badge strings + WS-D checker pass")

    # --- R28c: Beginner's Guide Learn section (Cycle 23) ---
    # Symbol coverage: every math symbol extracted from the
    # model's text fields must have a glossary entry in
    # learn_guide.GLOSSARY or an explicit allowlist rationale
    # below. Every model-occurrence glossary example must
    # occur in its cited theorem's model text. Theorem links
    # resolve; the "human checked" truth bar holds (only the
    # honest negation); exercise arithmetic recomputed.
    r28c_detail = []
    _learn_m = re.search(
        r'id="view-learn".*?<!-- ============ LEAN',
        html, re.S)
    _learn_html = _learn_m.group(0) if _learn_m else ""
    if not _learn_html:
        r28c_detail.append("view-learn section absent")
    if 'data-view="learn"' not in html:
        r28c_detail.append("Learn nav tab absent")
    if "journey|learn|lean" not in html:
        r28c_detail.append("hash regex lacks learn view")
    # Cycle 24 Increment 3 (app-review Proposal 1): the L3
    # row and the View-in-Lean row must carry the
    # community-certified limb, and the L4 status cell must
    # name every community-certified theorem by MN id
    # (derived from the model, so a future landmark admission
    # extends the guard by itself).
    _comm28 = sorted({
        _p["theorem_id"] for _p in model["proofs"]
        for _f in model["formal_proofs"]
        if _f.get("verification_basis") == "community_certification"
        and _f.get("proof_id") == _p["id"]})
    def _seg28(anchor, width, last=False):
        _i = (_learn_html.rfind(anchor) if last
              else _learn_html.find(anchor))
        return _learn_html[_i:_i + width] if _i >= 0 else ""
    _l3_seg28 = _seg28("Machine formal verification (Lean)", 1600)
    if "community-certified landmarks" not in _l3_seg28:
        r28c_detail.append(
            "L3 row lacks the community-certified limb")
    _vil_seg28 = _seg28("View in Lean", 1600, last=True)
    if "community-certified landmarks" not in _vil_seg28:
        r28c_detail.append(
            "View-in-Lean row lacks the community-certified "
            "limb")
    _l4_seg28 = _seg28("Independent re-verification", 2400)
    for _cid28 in _comm28:
        if _cid28 not in _l4_seg28:
            r28c_detail.append(
                f"L4 status cell omits community id {_cid28}")
    sys.path.insert(0, str(_HERE))
    try:
        import learn_guide as _lg28
    except Exception as _e28:
        _lg28 = None
        r28c_detail.append(f"learn_guide import failed: "
                           f"{_e28}")
    # Symbol extraction scope: theorem text fields, proof
    # steps/mistakes (tags stripped), authored levels,
    # guided paths, concepts.
    def _strip_tags28(s):
        return re.sub(r"<[^>]+>", " ", s or "")
    _thm_text28 = {}
    for _t in model["theorems"]:
        _parts = [_t.get("informal_statement", ""),
                  _t.get("formal_statement", ""),
                  _t.get("plain", "")]
        _defs28 = _t.get("definitions") or {}
        _raw_defs28 = list(_defs28.values()) \
            if isinstance(_defs28, dict) else list(_defs28)
        _parts += [d if isinstance(d, str)
                   else json.dumps(d, ensure_ascii=False)
                   for d in _raw_defs28]
        for _pr in _proofs_by_thm28.get(_t["id"], []):
            _parts += [_strip_tags28(s)
                       for s in _pr["proof"]]
            _parts.append(_strip_tags28(
                _pr.get("mistakes", "")))
            # Lean statements are model text too: symbols a
            # beginner meets in the Formal tab (e.g. 𝕜 in
            # the Pythagoras companion) need glossary cover.
            for _fml28 in model["formal_proofs"]:
                if _fml28.get("proof_id") == _pr["id"]:
                    _parts.append(
                        _fml28.get("lean_source", ""))
        for _lv in (_t.get("levels") or {}).values():
            if isinstance(_lv, dict):
                _parts.append(_lv.get("objective", ""))
                _parts.append(_lv.get("misconception", ""))
                for _s28 in _lv.get("steps", []):
                    if isinstance(_s28, dict):
                        _parts += [_strip_tags28(v)
                                   for v in _s28.values()
                                   if isinstance(v, str)]
                    else:
                        _parts.append(_strip_tags28(
                            str(_s28)))
        _thm_text28[_t["id"]] = "\n".join(_parts)
    _all_text28 = "\n".join(_thm_text28.values())
    for _gp in model["guided_paths"]:
        _all_text28 += "\n" + _gp.get("lede", "") + "\n" \
            + _gp.get("closing", "")
        for _st in _gp["steps"]:
            _all_text28 += "\n" + _st.get("note", "")
    for _c in model["concepts"]:
        _all_text28 += "\n" + _c.get("definition", "")
    _SYMBOL_CHARS28 = set(
        "∀∃∄∈∉⊆⊂⊊⊄⊇∪⋃∩⋂∅∖∣∤≡≢≠≤≥<>→⇒⟹⟺↔↦∘√∑Σ∏∞πφζσ"
        "εδ αβγλθψχΛ∎□∴∵∠△⊥∥⟨⟩‖⌊⌋⌈⌉·×÷−±²³¹⁰⁴⁵⁶⁷⁸⁹°½…′∧∨∫"
        "₀₁₂₃₄₅₆₇₈₉ₙℕℤℚℝℂ𝕜𝓝𝒟≃≅≈∝⊕⊗✓".replace(" ", ""))
    _found28 = {ch for ch in _all_text28
                if ch in _SYMBOL_CHARS28}
    # Decorative / typographic allowlist with rationale:
    # these glyphs appear as prose punctuation or variable
    # dressing, not as notation a beginner must decode
    # separately (each is explained where it matters by a
    # glossary entry named in the rationale).
    _ALLOW28 = {
        "·": "multiplication dot — arithmetic entry",
        "×": "multiplication sign — arithmetic entry",
        "−": "minus sign — arithmetic entry",
        "²": "superscript two — powers in arithmetic entry",
        "³": "superscript three — powers entry",
        "¹": "superscript one — powers entry",
        "⁰": "superscript zero — powers entry",
        "⁴": "superscript four — powers entry",
        "⁵": "superscript five — powers entry",
        "⁶": "superscript six — powers entry",
        "⁷": "superscript seven — powers entry",
        "⁸": "superscript eight — powers entry",
        "⁹": "superscript nine — powers entry",
        "₀": "subscript zero — sequences entry",
        "₁": "subscript one — sequences entry",
        "₂": "subscript two — sequences entry",
        "₃": "subscript three — sequences entry",
        "₄": "subscript four — sequences entry",
        "₅": "subscript five — sequences entry",
        "₆": "subscript six — sequences entry",
        "₇": "subscript seven — sequences entry",
        "₈": "subscript eight — sequences entry",
        "₉": "subscript nine — sequences entry",
        "<": "less-than — order entry",
        ">": "greater-than — order entry",
    }
    if _lg28 is not None:
        _keys28 = set()
        for _e in _lg28.GLOSSARY:
            _keys28.add(_e["key"])
            for _alias in (_e.get("also_covers", [])
                           + _e.get("aliases", [])):
                _keys28.add(_alias)
        for _sym in sorted(_found28):
            if _sym not in _keys28 and _sym not in _ALLOW28:
                r28c_detail.append(
                    f"symbol {_sym!r} in model text has "
                    "no glossary entry or allowlist "
                    "rationale")
        # Model-occurrence examples must occur.
        _comp28 = {}
        try:
            _comp28 = json.loads(
                (_HERE / "comp-checks-run.json")
                .read_text(encoding="utf-8")).get(
                    "results", {})
        except (OSError, ValueError):
            pass
        for _e in _lg28.GLOSSARY:
            _ex = _e.get("example") or {}
            if _ex.get("occurrence") != "model":
                continue
            _tid = _ex.get("theorem_id")
            _txt = _ex.get("text", "")
            _hay = _thm_text28.get(_tid, "")
            _res = _comp28.get(_tid, {})
            _hay += "\n" + _res.get("summary", "") + "\n" \
                + _res.get("detail", "")
            if _tid not in _thm_text28:
                r28c_detail.append(
                    f"glossary {_e['key']!r}: example "
                    f"theorem {_tid} not admitted")
            elif _txt and _txt not in _hay:
                r28c_detail.append(
                    f"glossary {_e['key']!r}: example "
                    f"{_txt!r} does not occur in {_tid} "
                    "model text")
    # Theorem links resolve + are clickable buttons.
    _goto28 = re.findall(
        r'data-learn-goto="(MN-THM-\d+)"', _learn_html)
    if len(_goto28) < 10:
        r28c_detail.append(
            f"only {len(_goto28)} Learn theorem links "
            "(expected >= 10)")
    for _g in set(_goto28):
        if _g not in _thm_text28:
            r28c_detail.append(
                f"Learn link {_g} does not resolve")
    # Truth bar: 'human checked' only inside the negation.
    for _hm in re.finditer(r"human checked", _learn_html):
        _pre = _learn_html[max(0, _hm.start() - 90):
                           _hm.start()].lower()
        if "not" not in _pre and "never" not in _pre:
            r28c_detail.append(
                "affirmative 'human checked' claim in "
                "Learn section")
            break
    if "do not label the collection" not in _learn_html:
        r28c_detail.append(
            "honest 'do not label the collection' "
            "negation missing from Learn")
    # Exercise arithmetic recomputed + answers present.
    def _is_prime28(n):
        return n > 1 and all(
            n % d for d in range(2, int(n ** 0.5) + 1))
    _arith28 = (
        divmod(47, 6) == (7, 5)
        and 40 * 40 + 40 + 41 == 1681 == 41 * 41
        and all(_is_prime28(n * n + n + 41)
                for n in range(40))
        and 9 == 3 * 3 and _is_prime28(3)
        and _is_prime28(5) and _is_prime28(7))
    if not _arith28:
        r28c_detail.append("exercise arithmetic recompute "
                           "failed (guard self-test)")
    for _frag28c, _lab28c in (
            ("1681", "Euler polynomial answer"),
            ("47", "division exercise"),
            ("Reveal answer", "exercise reveal control")):
        if _frag28c not in _learn_html:
            r28c_detail.append(
                f"{_lab28c}: {_frag28c!r} absent from "
                "Learn section")
    # R28c v44: Learn Part 4 from canonical physics-bridge.json, drift gate.
    try:
        import html as _html28
        _phys28=json.loads((_HERE/"physics-bridge.json").read_text(encoding="utf-8"))
        if 'id="learn-part4"' not in _learn_html:
            r28c_detail.append("Learn Part 4 absent")
        if "<b>4</b> parts" not in html:
            r28c_detail.append("Learn masthead != 4 parts")
        for _sec in _phys28.get("sections",[]):
            if _html28.escape(_sec.get("heading","")) not in _learn_html:
                r28c_detail.append(f"physics heading drift: {_sec.get('heading')!r}")
            for _para in _sec.get("paragraphs",[]):
                _ptext=_para.get("text","") if isinstance(_para,dict) else _para
                if _html28.escape(_ptext) not in _learn_html:
                    r28c_detail.append("physics paragraph drift vs canonical")
        if _phys28.get("title","") not in _learn_html:
            r28c_detail.append("physics title absent from Learn Part 4")
    except Exception as _e28c:
        r28c_detail.append(f"physics drift gate error {_e28c}")
    check("R28c Beginner's Guide Learn: symbol coverage, "
          "example occurrence, links, truth bar (Cycle 23)",
          not r28c_detail, "; ".join(r28c_detail[:6])
          if r28c_detail else
          f"{len(_found28)} model symbols covered, "
          f"{len(_goto28)} theorem links resolve, "
          "examples occur, negation intact, exercise "
          "arithmetic recomputed")

    # --- R28d: L4 attestation rule (Cycle 23) ---
    # The shipped attestation tree must not flip L4: only
    # README + ATT-EXAMPLE.json (confirmed false), L4 absent
    # for every theorem in shipped PROOFS, and WS-F's
    # break-tests prove the rule's edges.
    r28d_detail = []
    _att_dir28 = _HERE / "attestations"
    if not _att_dir28.is_dir():
        r28d_detail.append("model/attestations/ missing")
    else:
        _att_files28 = sorted(
            p.name for p in _att_dir28.iterdir())
        for _fn in _att_files28:
            if _fn.startswith("ATT-") and _fn.endswith(
                    ".json") and _fn != "ATT-EXAMPLE.json":
                r28d_detail.append(
                    f"unexpected attestation {_fn} shipped")
        _ex_path28 = _att_dir28 / "ATT-EXAMPLE.json"
        if not _ex_path28.exists():
            r28d_detail.append("ATT-EXAMPLE.json missing")
        else:
            try:
                _ex28 = json.loads(_ex_path28.read_text(
                    encoding="utf-8"))
                if _ex28.get(
                        "independent_party_confirmed") \
                        is not False:
                    r28d_detail.append(
                        "example attestation confirmed "
                        "flag is not false")
            except ValueError:
                r28d_detail.append(
                    "ATT-EXAMPLE.json malformed")
    _script28 = (_HERE.parent / "scripts"
                 / "independent_verify.sh")
    if not _script28.exists():
        r28d_detail.append(
            "scripts/independent_verify.sh missing")
    else:
        _stxt28 = _script28.read_text(encoding="utf-8")
        if "independent_party_confirmed" not in _stxt28:
            r28d_detail.append(
                "replay script lacks confirmation field")
    _l4_on28 = [p.get("mnId") for p in proofs
                if (p.get("layers") or {}).get(
                    "L4", {}).get("status") == "present"]
    # Cycle 23 landmarks: L4 may be present ONLY for the
    # community-certified theorems (RH MN-THM-000032, FLT
    # MN-THM-000033, Poincaré MN-THM-000034) via the legacy
    # named-party route (independent machine
    # re-verification). Every other theorem must derive
    # L4 absent; the attestation tree still cannot flip
    # L4 for anyone.
    _l4_allowed28 = {"MN-THM-000032", "MN-THM-000033",
                     "MN-THM-000034", "MN-THM-000051"}
    _l4_bad28 = [x for x in _l4_on28
                 if x not in _l4_allowed28]
    if _l4_bad28:
        r28d_detail.append(
            f"L4 present in shipped page for {_l4_bad28} "
            "with no confirmed attestation")
    for _l4id28 in sorted(_l4_allowed28 & set(_l4_on28)):
        _th28 = next((t for t in model["theorems"]
                      if t["id"] == _l4id28), {})
        _ir28 = _th28.get("independent_reverification") or {}
        if not (_ir28.get("external_party")
                or _ir28.get("attestation_ref")
                or _ir28.get("second_assistant")):
            r28d_detail.append(
                f"{_l4id28} L4 present without a named "
                "external party")
        _note28 = (_ir28.get("note") or "").lower()
        if "machine re-verification" not in _note28:
            r28d_detail.append(
                f"{_l4id28} L4 note lacks the machine "
                "re-verification distinction")
        if "no human has read" not in _note28:
            r28d_detail.append(
                f"{_l4id28} L4 note lacks the "
                "no-human-has-read distinction")
    import subprocess as _sp28d
    _break28 = (_HERE.parent / "cycle23-work" / "ws-f"
                / "break_l4.py")
    if not _break28.exists():
        r28d_detail.append("WS-F L4 break-tests missing")
    else:
        _r28d = _sp28d.run(
            [sys.executable, str(_break28)],
            capture_output=True, text=True)
        if _r28d.returncode != 0:
            r28d_detail.append(
                "L4 break-tests failed: "
                + (_r28d.stdout + _r28d.stderr)[-300:])
    check("R28d L4 attestation rule: shipped tree cannot "
          "self-certify (Cycle 23)",
          not r28d_detail, "; ".join(r28d_detail[:6])
          if r28d_detail else
          f"example attestation unconfirmed, L4 present only for "
          f"{len(_l4_on28)} community-certified landmark(s) "
          f"(absent for all other theorems), replay script + "
          f"break-tests pass")

    # --- R29: Copyright/licence footer & Contribute form (Cycle 24 Inc 1) ---
    # Guards: (1) verbatim copyright/licence notice + public-mathematics
    # disclaimer inside <footer>; (2) exact Google Form URL + full-bar /
    # proven-only / credit / no-ownership-transfer terms inside
    # #view-contribute; (3) zero affirmative "human checked" claims in
    # either region (or anywhere outside the honest negation).
    r29_detail = []
    _FORM_URL_29 = (
        "https://docs.google.com/forms/d/e/"
        "1FAIpQLScKvrLTCSO4Kquv_W-2bvOw7Z4BHNOQ4mrLXteFJCG-DqnbpA/viewform"
    )
    _footer_m29 = re.search(r"<footer\b[^>]*>(.*?)</footer>", html, re.S | re.I)
    _footer_html29 = _footer_m29.group(1) if _footer_m29 else ""
    if not _footer_html29:
        r29_detail.append("<footer> section absent")
    else:
        for _needle, _label in (
            ("&copy; 2026 J. Riley. All rights reserved.",
             "copyright line"),
            ("Viewing and learning are free",
             "free viewing/learning clause"),
            ("without prior written permission from J. Riley is prohibited",
             "no-copying/redistribution clause"),
            ("does not claim ownership of the underlying mathematical theorems",
             "public-mathematics disclaimer"),
        ):
            if _needle not in _footer_html29:
                r29_detail.append(f"footer missing {_label}")

    if "Jake Riley" in html:
        r29_detail.append("public name rule: Jake Riley present (J. Riley only)")
    if "Last formal check <b>" not in html:
        r29_detail.append("landing ledger missing Last formal check label")
    _contrib_m29 = re.search(
        r'id="view-contribute"[^>]*>(.*?)</section>', html, re.S | re.I
    )
    _contrib_html29 = _contrib_m29.group(1) if _contrib_m29 else ""
    if not _contrib_html29:
        r29_detail.append("view-contribute section absent")
    else:
        if f'href="{_FORM_URL_29}"' not in _contrib_html29:
            r29_detail.append("Contribute section missing exact submission form href")
        for _needle, _label in (
            ("Full-bar verification", "full-bar verification clause"),
            ("Only genuinely proven, checkable mathematics is admitted",
             "proven-only admission clause"),
            ("credited by name", "credit-by-name clause"),
            ("transfers no ownership", "no-ownership-transfer clause"),
        ):
            if _needle not in _contrib_html29:
                r29_detail.append(f"Contribute section missing {_label}")

    # Truth bar: zero affirmative "human checked" claims in footer,
    # Contribute, or anywhere in the shipped page (only negated mentions
    # such as "not ... human checked" / "never ... human checked" allowed).
    for _region_name, _region_html in (
        ("footer", _footer_html29),
        ("view-contribute", _contrib_html29),
        ("full-page", html),
    ):
        for _hm29 in re.finditer(r"human[\s-]+checked", _region_html, re.I):
            _pre29 = _region_html[max(0, _hm29.start() - 100):_hm29.start()].lower()
            if not any(tok in _pre29 for tok in ("not", "never", "no ", "neither", "withheld", "without")):
                r29_detail.append(
                    f"affirmative 'human checked' claim found in {_region_name}"
                )
                break

    check(
        "R29 copyright/licence footer + Contribute form + truth bar (Cycle 24 Inc 1)",
        not r29_detail,
        "; ".join(r29_detail[:6]) if r29_detail else
        "footer copyright/public-math notice verbatim, Contribute form URL + "
        "terms present, zero affirmative 'human checked' claims",
    )

    # --- R30: community-certification L3/L4 honesty + RH
    # deepening (Cycle 24 Increment 2) ---
    # Community-certified formal proofs were NOT type-checked by
    # MATHNET's pipeline: their derived Level 3/4 text must never
    # claim a local type-check or a VerifyClassics example, and
    # must carry the not-type-checked-locally boundary. The RH
    # Level 3 pilot step must carry the verified checking
    # account (primary-source figures pinned here).
    r30_detail = []
    _comm30 = {}
    for _f30 in model["formal_proofs"]:
        if _f30.get("verification_basis") == "community_certification":
            _pr30 = next((p for p in model["proofs"]
                          if p["id"] == _f30["proof_id"]), None)
            if _pr30 is not None:
                _comm30[_pr30["theorem_id"]] = _f30["id"]
    if not _comm30:
        r30_detail.append("no community-certified theorems found")
    _proofs30 = {p.get("mnId"): p for p in proofs
                 if isinstance(p, dict)}
    for _tid30, _fid30 in sorted(_comm30.items()):
        _p30 = _proofs30.get(_tid30)
        if _p30 is None:
            r30_detail.append(f"{_tid30}: proof record absent")
            continue
        _l34 = json.dumps(
            {k: (_p30.get("levels") or {}).get(k)
             for k in ("3", "4")}, ensure_ascii=False)
        if "Type-checked locally" in _l34:
            r30_detail.append(
                f"{_tid30}: L3/L4 claims a local type-check "
                "for a community-certified proof")
        if "VerifyClassics.lean" in _l34:
            r30_detail.append(
                f"{_tid30}: L3/L4 points at VerifyClassics "
                "for a community-certified proof")
        if "did not replay" not in _l34 and \
                "did not type-check" not in _l34:
            r30_detail.append(
                f"{_tid30}: L3/L4 lacks the "
                "not-type-checked-locally boundary")
        if _tid30 == "MN-THM-000051":
            if "The external statement declaration" not in _l34:
                r30_detail.append(
                    f"{_tid30}: L3 lacks the external "
                    "statement-declaration step (v34 Q1-A)")
            for _frag30w in (
                    "How this proof was checked",
                    "the Betti-number comparison is not part "
                    "of this formal statement",
                    "enable_nanoda: false",
                    "a full Comparator run has not completed yet",
                    "301,418", "8c7f1719", "4990f12e",
                    "did not replay this proof locally"):
                if _frag30w not in _l34:
                    r30_detail.append(
                        f"Weil L3/L4 missing fragment "
                        f"{_frag30w!r}")
            if "How Mathlib actually proves it" in _l34:
                r30_detail.append(
                    "Weil L3 carries local-pipeline title")
        elif "The Mathlib statement declaration" not in _l34:
            r30_detail.append(
                f"{_tid30}: L3 lacks the statement-declaration "
                "step for a community-certified proof")
        # Cycle 24 Increment 3 (app-review Proposal 5): the
        # local-pipeline pilot title must never head a
        # community-certified L3/L4 — Mathlib holds these
        # statements, not these proofs.
        if "How Mathlib actually proves it" in _l34:
            r30_detail.append(
                f"{_tid30}: community L3/L4 carries the "
                "local-pipeline pilot title")
    _rh30 = _proofs30.get("MN-THM-000032")
    if _rh30 is None:
        r30_detail.append("MN-THM-000032: proof record absent")
    else:
        _rh_l3 = json.dumps((_rh30.get("levels") or {}).get("3"),
                            ensure_ascii=False)
        for _frag30 in ("How this proof was checked",
                        "175,187", "299,902", "76,149",
                        "con-ron --compare", "robin_inequality",
                        "lagarias_inequality", "73.2",
                        "19,344", "19,237.06", "5,113",
                        "did not replay this proof locally",
                        "Grand RH, ERH and Selberg-class GRH "
                        "remain unproven"):
            if _frag30 not in _rh_l3:
                r30_detail.append(
                    f"RH L3 missing verified fragment "
                    f"{_frag30!r}")
        for _hm30 in re.finditer(r"human[\s-]+checked",
                                 _rh_l3, re.I):
            _pre30 = _rh_l3[max(0, _hm30.start() - 100):
                            _hm30.start()].lower()
            if not any(tok in _pre30 for tok in
                       ("not", "never", "no ", "neither",
                        "withheld", "without")):
                r30_detail.append(
                    "affirmative 'human checked' claim in RH L3")
                break
    # Cycle 24 Increment 3 (app-review Proposal 5): the
    # Pigeonhole route card must never render a literal
    # <em> tag (MN-PRF-000019.mistakes carried authored <em>
    # markup that escHTML printed verbatim). Rendered through
    # the shipped detail_v20.js in Node — the real code path,
    # not a re-implementation.
    _p19 = next((p for p in model["proofs"]
                 if p["id"] == "MN-PRF-000019"), None)
    if _p19 is None:
        r30_detail.append("MN-PRF-000019 absent from model")
    else:
        import shutil as _sh30
        import subprocess as _sp30
        import tempfile as _tf30
        _node30 = _sh30.which("node")
        if not _node30:
            r30_detail.append("node not on PATH for route-card "
                              "check")
        else:
            _route30 = {
                "title": _p19["title"],
                "author": "test", "date": _p19.get("date", ""),
                "routeClass": _p19["route_class"],
                "technique": _p19.get("technique", ""),
                "steps": _p19["proof"],
                "mistakes": _p19.get("mistakes", ""),
                "ancestry": [], "evidenceNote": "",
                "formalId": _p19.get("formalisation"),
                "verified": False,
            }
            _js30 = (
                "global.escHTML=function(s){return String(s)"
                ".replace(/&/g,'&amp;').replace(/</g,'&lt;')"
                ".replace(/>/g,'&gt;');};"
                "const D=require(process.argv[2]);"
                "const fs=require('fs');"
                "const route=JSON.parse(fs.readFileSync("
                "process.argv[3],'utf8'));"
                "const card=D.renderRouteCardHTML(route,'');"
                "const fails=[];"
                "if(card.indexOf('<em>')>=0)"
                "fails.push('literal <em> in route card');"
                "if(card.indexOf('&lt;em&gt;')>=0)"
                "fails.push('escaped <em> in route card');"
                "console.log(JSON.stringify(fails));")
            try:
                with _tf30.TemporaryDirectory() as _td30:
                    _rp30 = Path(_td30) / "route.json"
                    _jp30 = Path(_td30) / "inc3_card.js"
                    _rp30.write_text(json.dumps(_route30),
                                     encoding="utf-8")
                    _jp30.write_text(_js30, encoding="utf-8")
                    _r30b = _sp30.run(
                        [_node30, str(_jp30),
                         str(_HERE / "detail_v20.js"),
                         str(_rp30)],
                        capture_output=True, text=True)
                if _r30b.returncode != 0:
                    r30_detail.append(
                        "node route-card failed: "
                        + _r30b.stderr[-300:])
                else:
                    for _f30b in json.loads(_r30b.stdout):
                        r30_detail.append(_f30b)
            except Exception as _e30b:
                r30_detail.append(
                    f"route-card harness error: {_e30b}")
    check(
        "R30 community-certification L3/L4 honesty + RH "
        "deepening + pilot-title ban + route-card strip "
        "(Cycle 24 Inc 2-3)",
        not r30_detail,
        "; ".join(r30_detail[:6]) if r30_detail else
        f"{len(_comm30)} community theorems carry the "
        "not-locally-checked boundary; RH L3 verified "
        "fragments present; zero affirmative 'human checked' "
        "in RH L3",
    )

    # --- R31: Increment 3 Batch A honesty + app-review
    # additions (Cycle 24 Increment 3) ---
    # The six Batch A records must carry their honesty notes
    # verbatim (prep-mandated): Basel n=0 junk value, FTC
    # Gregory-1668 credit, Chebyshev weaker-constants +
    # Erdős-1932 attribution, Euler Re s > 1 boundary,
    # Bertrand n=1 coverage, Σ1/p Erdős-route labelling. The
    # citation button must render the exact citation format
    # (Node, shipped code), the mobile tab fade cue must be
    # present, and the Inc 3 glossary entries must render.
    r31_detail = []
    _proofs31 = {p.get("mnId"): p for p in proofs
                 if isinstance(p, dict)}
    _batch31 = {
        "MN-THM-000035": ("Gregory", "1668"),
        "MN-THM-000036": ("Re s > 1",),
        "MN-THM-000037": ("n = 0 term",),
        "MN-THM-000038": ("Erdős",),
        "MN-THM-000039": ("weaker than Chebyshev", "0.92129",
                          "1.1056", "Erdős's 1932"),
        "MN-THM-000040": ("n = 1", "p = 2"),
    }
    for _tid31, _frags31 in sorted(_batch31.items()):
        _p31 = _proofs31.get(_tid31)
        if _p31 is None:
            r31_detail.append(f"{_tid31}: Batch A record absent")
            continue
        _blob31 = json.dumps(_p31, ensure_ascii=False)
        for _frag31 in _frags31:
            if _frag31 not in _blob31:
                r31_detail.append(
                    f"{_tid31}: honesty fragment {_frag31!r} "
                    "absent")
    for _frag31 in ('data-copy-citation', "Copy citation",
                    "MATHNET Established Proven Result",
                    ".bottom-bar{display:flex;position:fixed",
                    ".rail{position:sticky;top:0",
                    "Chebyshev theta function",
                    "Chebyshev psi function",
                    "Prime-counting function",
                    "HasSum (Lean)", "HasProd (Lean)"):
        if _frag31 not in html:
            r31_detail.append(f"Inc 3 fragment {_frag31!r} absent")
    import shutil as _sh31
    import subprocess as _sp31
    import tempfile as _tf31
    _node31 = _sh31.which("node")
    if not _node31:
        r31_detail.append("node not on PATH for citation check")
    else:
        _js31 = (
            "const D=require(process.argv[2]);"
            "const p={mnId:'MN-THM-000040',id:'bertrand',"
            "title:\"Bertrand's Postulate\",strength:75,depth:5};"
            "const got=D.citationText(p);"
            "const want=\"MN-THM-000040 — Bertrand's Postulate "
            "(MATHNET Established Proven Result, Strength "
            "75/100, Depth 5/6) #proof=bertrand\";"
            "console.log(JSON.stringify(got===want?[]:"
            "['citation format drift: '+got]));")
        try:
            with _tf31.TemporaryDirectory() as _td31:
                _jp31 = Path(_td31) / "inc3_cite.js"
                _jp31.write_text(_js31, encoding="utf-8")
                _r31b = _sp31.run(
                    [_node31, str(_jp31),
                     str(_HERE / "detail_v20.js")],
                    capture_output=True, text=True)
            if _r31b.returncode != 0:
                r31_detail.append("node citation failed: "
                                  + _r31b.stderr[-300:])
            else:
                for _f31b in json.loads(_r31b.stdout):
                    r31_detail.append(_f31b)
        except Exception as _e31b:
            r31_detail.append(f"citation harness error: {_e31b}")
    check(
        "R31 Batch A honesty fragments + citation + tab cue "
        "+ glossary (Cycle 24 Inc 3)",
        not r31_detail,
        "; ".join(r31_detail[:6]) if r31_detail else
        "six Batch A honesty notes verbatim; citation format "
        "exact; tab fade + Inc 3 glossary present",
    )

    # --- R32: Increment 4 PNT + Dirichlet honesty + Banzai
    # cut-out (Cycle 24 Increment 4) ---
    # The two deep-pair records must carry their honesty
    # notes verbatim: PNT's π-form via θ ~ x with the
    # Chebyshev-insufficiency note (θ ≍ x ≠ θ ~ x), the
    # Wiener–Ikehara formalised route, ζ nonvanishing on
    # Re s = 1 (not RH), and the RH error-term sharpening
    # stated as text only; Dirichlet's coprime-only scope,
    # L(1, χ) ≠ 0 heart, and the PNT-in-AP strengthening
    # labelled as a strengthening. Banzai must be the
    # transparent cut-out everywhere: the retired white-box
    # webp asset's base64 must be absent, the shipped PNG
    # data URI must equal model/assets/banzai-cutout.png,
    # and the .banzai-avatar rule must carry no border or
    # border-radius (no box, no background plate).
    r32_detail = []
    _proofs32 = {p.get("mnId"): p for p in proofs
                 if isinstance(p, dict)}
    _inc432 = {
        "MN-THM-000041": ("Wiener–Ikehara", "Re s = 1",
                          "do not suffice", "1896",
                          "√x log²x"),
        "MN-THM-000042": ("L(1, χ) ≠ 0", "1837",
                          "strengthening",
                          "gcd(a, q) = 1"),
    }
    for _tid32, _frags32 in sorted(_inc432.items()):
        _p32 = _proofs32.get(_tid32)
        if _p32 is None:
            r32_detail.append(f"{_tid32}: Inc 4 record absent")
            continue
        _blob32 = json.dumps(_p32, ensure_ascii=False)
        for _frag32 in _frags32:
            if _frag32 not in _blob32:
                r32_detail.append(
                    f"{_tid32}: honesty fragment {_frag32!r} "
                    "absent")
    _OLD_WEBP32 = ("UklGRqZdAABXRUJQVlA4IJpdAABw8gCdASpAAUABPj0"
                   "aikOiIaEiLNhLOEAHiWdu")
    if _OLD_WEBP32 in html:
        r32_detail.append(
            "retired white-box avatar webp base64 present")
    if "data:image/webp" in html:
        r32_detail.append("data:image/webp present in HTML")
    _cut32 = _HERE / "assets" / "banzai-cutout.png"
    _cut32_b64 = _HERE / "assets" / "banzai-cutout.b64.txt"
    if _cut32.exists():
        import base64 as _b6432
        _want32 = _b6432.b64encode(
            _cut32.read_bytes()).decode("ascii")
    elif _cut32_b64.exists():
        _want32 = "".join(
            _cut32_b64.read_text(encoding="ascii").split())
    else:
        _want32 = None
        r32_detail.append("banzai-cutout asset absent")
    if _want32 is not None:
        if "data:image/png;base64," + _want32 not in html:
            r32_detail.append(
                "shipped PNG data URI != banzai-cutout asset")
    _styles32 = "\n".join(re.findall(
        r"<style[^>]*>(.*?)</style>", html, re.S))
    _rules32 = re.findall(
        r"[^{}]*\.banzai-avatar[^{]*\{([^}]*)\}", _styles32)
    if not _rules32:
        r32_detail.append(".banzai-avatar CSS rule absent")
    else:
        for _idx32, _rule32 in enumerate(_rules32):
            if "border-radius" in _rule32:
                r32_detail.append(
                    f".banzai-avatar rule[{_idx32}] carries "
                    "border-radius (box frame)")
            if "border:" in _rule32 or "border-" in _rule32:
                r32_detail.append(
                    f".banzai-avatar rule[{_idx32}] carries a "
                    "border (box frame)")
            if "background-color" in _rule32:
                r32_detail.append(
                    f".banzai-avatar rule[{_idx32}] carries "
                    "background-color (plate)")
            if _idx32 > 0 and re.search(
                    r"(?<![-\w])background\s*:", _rule32):
                r32_detail.append(
                    f".banzai-avatar rule[{_idx32}] uses background: "
                    "shorthand (wipes base background-image)")
        _base32 = _rules32[0]
        if "background-size:contain" not in _base32:
            r32_detail.append(
                ".banzai-avatar rule lacks "
                "background-size:contain (cut-out must "
                "not be cropped to a plate)")
        if "data:image/png;base64," not in _base32:
            r32_detail.append(
                ".banzai-avatar rule lacks PNG data URI")
    if html.count('class="banzai-avatar"') < 3:
        r32_detail.append(
            "banzai-avatar spans missing (header + cards)")
    check(
        "R32 Inc 4 honesty fragments + Banzai cut-out "
        "(Cycle 24 Inc 4)",
        not r32_detail,
        "; ".join(r32_detail[:6]) if r32_detail else
        "PNT/Dirichlet honesty notes verbatim; Banzai is "
        "the transparent cut-out (no white box, no plate)",
    )


    # --- R34: Theme Increment integrity (Cycle 24; Gemini
    # bone shell in both themes + bounded dark plates) ---
    # Token pins (merged :root / light blocks, cascade order),
    # single-file offline (no CDN), reduced-motion in CSS +
    # JS, pre-baked halo stamps (no ctx.shadowBlur), semantic
    # colour invariants, NODES micro-arc data vs PROOFS/model,
    # wow strip / prefs / empty-state wiring, Node-tested
    # pure paint decisions, and the layout cache pinned
    # byte-identical to Increment 4 (theme is paint-only;
    # R13/R16 verify hard=0 geometry on top of this pin).
    r34_detail = []
    def _merge34(blocks):
        merged = {}
        for _b in blocks:
            merged.update(re.findall(
                r"(--[\w-]+):\s*(#[0-9A-Fa-f]{6})", _b))
        return merged
    _d34 = _merge34(re.findall(r":root\{(.*?)\}", re.sub(r"@media print\{.*?\n\}", "", html, flags=re.S), re.S))
    _l34 = _merge34(re.findall(
        r'\[data-theme="light"\]\{(.*?)\}',
        re.sub(r"@media print\{.*?\n\}", "", html, flags=re.S),
        re.S))
    _palette34 = {"--bg": "#F4EFE6", "--panel": "#F4EFE6",
                        "--panel2": "#EAE3D5",
                        "--panel-hover": "#EAE3D5",
                        "--line": "#D4CCB8",
                        "--stage-bg": "#101216",
                        "--code-bg": "#101216",
                        "--code-ink": "#EDE8DF",
                        "--cyan": "#0E5B6B", "--teal": "#0E5B6B",
                        "--phosphor": "#0E5B6B",
                        "--amber": "#8C5100", "--red": "#B42318", "--red-solid": "#8F1D13", "--alert": "#F87171", "--plate-elev": "#181C22", "--plate-muted": "#9BA3B0",
                        "--silver": "#59554E", "--ink": "#171614",
                        "--plate-ink": "#EDE8DF",
                        "--plate-cyan": "#4CC9D6",
                        "--plate-amber": "#E6A835",
                        "--seal": "#B52A1C",
                        "--seal-ink": "#F4EFE6"}
    _pins34 = [
        ("dark", _d34, _palette34),
        ("light", _l34, _palette34),
    ]
    for _tname, _tvars, _tpins in _pins34:
        for _k, _want in sorted(_tpins.items()):
            _got = (_tvars.get(_k) or "").upper()
            if _got != _want:
                r34_detail.append(
                    f"{_tname} token {_k}={_got or 'absent'} "
                    f"!= {_want}")
    for _frag in ('<link href="http', "<script src=",
                  "fonts.googleapis", "url(http", "@import"):
        if _frag in html:
            r34_detail.append(f"external resource {_frag!r} present")
    if re.search(r"<link\b[^>]*\bhref=[\"']https?:", html, re.I):
        r34_detail.append("external <link href=http...> present")
    if "prefers-reduced-motion:reduce" not in html:
        r34_detail.append("reduced-motion CSS guard absent")
    if "prefers-reduced-motion: reduce" not in html:
        r34_detail.append("reduced-motion JS check absent")
    if "ctx.shadowBlur" in html:
        r34_detail.append("ctx.shadowBlur in draw path (60fps)")
    if "drawImage(getHaloStamp" not in html:
        r34_detail.append("pre-baked halo stamp not used")
    if "drop-shadow(0 4px 10px" not in html:
        r34_detail.append("Banzai drop-shadow cut-out rule absent")
    for _frag, _label in [
            ("challenged ? th.amber", "amber challenge nodes"),
            ("border-left:3px dashed var(--amber)",
             "Lab amber quarantine spine"),
            (".card.challenged{border-left-color:var(--amber)}",
             "challenged card amber spine"),
            ("evidenceArcSegments", "micro-arc painter"),
            ("paintStep0", "Step 0 atmosphere"),
            ('id="toggle-atmosphere"', "atmosphere toggle"),
            ('id="wow-strip"', "wow strip"),
            ('id="wow-landmark"', "wow landmark chip"),
            ("setKnockout('bezout')", "wow knockout chip"),
            ("openDetail('sqrt2', 'journey', 0)",
             "wow beginner chip"),
            ('id="graph-empty"', "graph empty state"),
            ('id="reset-prefs"', "prefs reset"),
            ('id="explore-progress"', "explore progress pill"),
            ('id="journey-progress"', "journey progress pill"),
            ("mathnet_prefs_v1", "prefs storage key"),
            (".ev-pip.lean", "pip lean style"),
            ("live-dot", "telemetry live dot"),
            ("ask-chevron", "ask chevron")]:
        if _frag not in html:
            r34_detail.append(f"{_label} absent ({_frag!r})")
    # Layout cache pinned: theme is paint-only.
    import hashlib as _hl34
    _lc34 = _HERE / "layout-cache.json"
    _lc_sha34 = (_hl34.sha256(_lc34.read_bytes()).hexdigest()
                 if _lc34.exists() else "absent")
    if _lc_sha34 != ("6f67361a75b96335f07f5ebf0070405ca8440f0a5d2b8e0978de4eac2631c4e7"):  # v45 layout (99 theorems)
        r34_detail.append(
            f"layout-cache.json changed ({_lc_sha34[:12]}…) — "
            "theme increment must not move geometry")
    # NODES micro-arc data vs PROOFS layers + model community.
    _nodes34 = extract_js_array(html, "NODES")
    _proofs34 = {p.get("id"): p for p in proofs
                 if isinstance(p, dict)}
    _community34 = {
        t["legacy_id"] for t in model["theorems"]
        if any(f.get("verification_basis")
               == "community_certification"
               and any(pp["id"] == f["proof_id"]
                       and pp["theorem_id"] == t["id"]
                       for pp in model["proofs"])
               for f in model["formal_proofs"])}
    if not isinstance(_nodes34, dict):
        r34_detail.append("NODES unparseable for micro-arc check")
    else:
        for _lid, _node in sorted(_nodes34.items()):
            if not isinstance(_node, dict) or \
                    _node.get("kind") != "theorem":
                continue
            _p34 = _proofs34.get(_lid)
            if _p34 is None:
                r34_detail.append(f"NODES {_lid} has no PROOFS entry")
                continue
            _want_layers = {
                _k: (_p34.get("layers", {}).get(_k, {})
                     .get("status", "absent"))
                for _k in ("L1", "L2", "L3", "L4", "L5", "L6")}
            if _node.get("layers") != _want_layers:
                r34_detail.append(
                    f"NODES {_lid} layers != PROOFS layers")
            if bool(_node.get("community")) != \
                    (_lid in _community34):
                r34_detail.append(
                    f"NODES {_lid} community flag != model")
    # Node: pure paint decisions + prefs + pips + starters.
    import shutil as _sh34
    import subprocess as _sp34
    import tempfile as _tf34
    _node34 = _sh34.which("node")
    if not _node34:
        r34_detail.append("node not on PATH for R34 checks")
    else:
        _tq34 = extract_js_array(html, "TARGET_QUEUE") or []
        _data34 = {"proofs": proofs, "edges": edges,
                   "concepts": concepts, "targetQueue": _tq34}
        _js34 = (
            "const G=require(process.argv[2]);"
            "const P=require(process.argv[3]);"
            "const D=require(process.argv[4]);"
            "const Q=require(process.argv[5]);"
            "const data=require(process.argv[6]);"
            "const fails=[];"
            "if(G.CANVAS_THEME.dark.cyan!=='#4CC9D6')"
            "fails.push('canvas dark cyan');"
            "if(G.CANVAS_THEME.light.cyan!=='#4CC9D6')"
            "fails.push('canvas light cyan');"
            "if(G.CANVAS_THEME.dark.rainGlyph!=='rgba(76,201,214,0.11)')"
            "fails.push('canvas dark rain glyph');"
            "if(G.CANVAS_THEME.dark.rainHead!=='rgba(76,201,214,0.22)')"
            "fails.push('canvas dark rain head');"
            "if(G.CANVAS_THEME.light.rainGlyph!=='rgba(76,201,214,0.20)')"
            "fails.push('canvas light rain glyph');"
            "if(G.CANVAS_THEME.light.rainHead!=='rgba(76,201,214,0.32)')"
            "fails.push('canvas light rain head');"
            "if(G.CANVAS_THEME.dark.phosphor!=='#4CC9D6')"
            "fails.push('canvas dark phosphor');"
            "const wantSym=['\u2200','\u2203','\u22A2','\u220E',"
            "'\u03B6','\u03C0','\u2211','\u220F','\u2208',"
            "'\u2115','\u2124','\u211A','\u211D','\u2102',"
            "'\u2192','\u2194','\u221A','\u221E','\u2264',"
            "'\u2261','\u039B','\u03B8','\u03C8','\u03C6'];"
            "if(JSON.stringify(G.RAIN_SYMBOLS)!==JSON.stringify(wantSym))"
            "fails.push('rain symbols != glossary set');"
            "const seg=G.evidenceArcSegments({L1:'present',"
            "L2:'present',L3:'present',L4:'absent',L5:'present',"
            "L6:'present'},'ESTABLISHED');"
            "if(seg.map(x=>x.state).join(',')!=='on,on,lean,off,on,on')"
            "fails.push('arc segments established');"
            "const seg2=G.evidenceArcSegments({L1:'present',"
            "L2:'present',L3:'present',L4:'present',"
            "L5:'not_applicable',L6:'present'},'UNDER_CHALLENGE');"
            "if(seg2.map(x=>x.state).join(',')!=='warn,warn,warn,warn,na,warn')"
            "fails.push('arc segments challenged');"
            "const base={atmosphere:true,reducedMotion:false,"
            "hidden:false,defer:false,revealActive:false};"
            "if(!G.atmoShouldRun(base))fails.push('atmo base');"
            "if(G.atmoShouldRun({...base,hidden:true}))"
            "fails.push('atmo hidden');"
            "if(G.atmoShouldRun({...base,defer:true}))"
            "fails.push('atmo defer');"
            "if(G.atmoShouldRun({...base,reducedMotion:true}))"
            "fails.push('atmo reduced-motion');"
            "if(G.atmoShouldRun({...base,atmosphere:false}))"
            "fails.push('atmo off');"
            "if(!G.atmoShouldRun({...base,atmosphere:false,"
            "revealActive:true}))fails.push('atmo reveal');"
            "if(Math.abs(G.pulsePhase(1000,0)-0.35)>1e-9)"
            "fails.push('pulse phase');"
            "if(G.revealAlpha(100,200)!==1||G.revealAlpha(300,200)!==0.15)"
            "fails.push('reveal alpha');"
            "const rc=G.rainColumn(3,5000,800);"
            # Rain-resume fix (9 Dec live re-check): fall
            # speed band raised to the perceptible range;
            # the old 10-20px/s pin shipped near-static rain.
            "if(rc.speed<30||rc.speed>54)fails.push('rain speed');"
            "const sp=P.sanitizePrefs({defaultLevel:9,"
            "visitedIds:['a','a',7,'b'],collapsedFields:'x',"
            "theme:'blue'});"
            "if(sp.defaultLevel!==2)fails.push('prefs level clamp');"
            "if(JSON.stringify(sp.visitedIds)!=='[\"a\",\"b\"]')"
            "fails.push('prefs visited dedupe');"
            "if(sp.theme!==null)fails.push('prefs theme sanitize');"
            "if(P.sanitizePrefs(null).atmosphere!==true)"
            "fails.push('prefs defaults');"
            "const mp=P.mergePrefs({visitedIds:['x']},"
            "{defaultLevel:0,evil:1});"
            "if(mp.defaultLevel!==0||mp.visitedIds[0]!=='x'||mp.evil)"
            "fails.push('prefs merge');"
            "const pips=D.evPipsHTML({strength:75,depth:5,"
            "gate:'ESTABLISHED',layers:{L1:{status:'present'},"
            "L2:{status:'present'},L3:{status:'present'},"
            "L4:{status:'absent'},L5:{status:'present'},"
            "L6:{status:'present'}}});"
            "if((pips.match(/ev-pip lean/g)||[]).length!==1)"
            "fails.push('pips lean count');"
            "if((pips.match(/ev-pip on/g)||[]).length!==4)"
            "fails.push('pips on count');"
            "const pips2=D.evPipsHTML({strength:50,depth:3,"
            "gate:'UNDER_CHALLENGE',layers:{L1:{status:'present'},"
            "L2:{status:'present'},L3:{status:'present'},"
            "L4:{status:'absent'},L5:{status:'not_applicable'},"
            "L6:{status:'present'}}});"
            "if((pips2.match(/ev-pip warn/g)||[]).length!==4)"
            "fails.push('pips warn count');"
            "if((pips2.match(/ev-pip na/g)||[]).length!==1)"
            "fails.push('pips na count');"
            "['Explain Cantor\\'s Theorem at level 1',"
            "'What does the Fundamental Theorem of Arithmetic depend on?',"
            "'Which theorems are most foundational?'].forEach(q=>{"
            "const a=Q.answerQuery(data,q);"
            "if(!a||a.kind==='refusal')fails.push('starter refused: '+q);});"
            "console.log(JSON.stringify(fails));")
        try:
            with _tf34.TemporaryDirectory() as _td34:
                _jp34 = Path(_td34) / "r34.js"
                _jp34.write_text(_js34, encoding="utf-8")
                _dp34 = Path(_td34) / "data.json"
                _dp34.write_text(json.dumps(_data34),
                                 encoding="utf-8")
                _r34 = _sp34.run(
                    [_node34, str(_jp34),
                     str(_HERE / "graph_v2.js"),
                     str(_HERE / "prefs_v28.js"),
                     str(_HERE / "detail_v20.js"),
                     str(_HERE / "query_engine.js"),
                     str(_dp34)],
                    capture_output=True, text=True)
            if _r34.returncode != 0:
                r34_detail.append("node R34 checks failed: "
                                  + _r34.stderr[-300:])
            else:
                for _f34 in json.loads(_r34.stdout):
                    r34_detail.append(_f34)
        except Exception as _e34:
            r34_detail.append(f"R34 harness error: {_e34}")
    check("R34 Theme Increment integrity (Cycle 24 Theme)",
          not r34_detail,
          "; ".join(r34_detail[:6]) if r34_detail else
          "bone-shell/plate tokens pinned, offline, reduced-motion, "
          "micro-arcs/orbits from model data, layout untouched")

    # --- R35: load-time execution guard (Cycle 24 Theme
    # live-check fix pass) ---
    # The v28 live check failed on a script-order regression
    # (renderCards() ran at load before LAYER_META was
    # assigned; the pageerror aborted tab wiring, the theme
    # toggle and hash routing) that every static guard
    # missed because none executed the page. R35 pins the
    # emission order statically AND executes the shipped
    # page headlessly (model/test_load_time.js: scripts
    # extracted verbatim, DOM built from shipped markup,
    # browser eval order): zero pageerrors, one Explore
    # card per theorem with real 6-pip meters, tabs switch,
    # theme toggle flips + persists, wow actions complete,
    # dismissal persists across reload, atmosphere stops
    # when deferred and resumes on return.
    r35_detail = []
    _meta35 = html.find("var LAYER_META")
    _levels35 = html.find("var LEVEL_NAMES")
    _boot_render35 = html.find('MATHNET_BOOT.register("render"')
    if _meta35 < 0 or _levels35 < 0 or _boot_render35 < 0:
        r35_detail.append(
            "LAYER_META/LEVEL_NAMES/boot render step missing")
    else:
        if html.count("var LAYER_META") != 1:
            r35_detail.append("LAYER_META assigned != 1 time")
        if _meta35 > _boot_render35:
            r35_detail.append(
                "LAYER_META assigned after the boot module "
                "(boot data step must be able to assert it)")
        if _levels35 > _boot_render35:
            r35_detail.append(
                "LEVEL_NAMES assigned after the boot module")
    if "typeof LAYER_META" not in html:
        r35_detail.append(
            "evPipsHTML undefined-fallback absent")
    # Deterministic boot pins (Gemini 100x Step 1): the
    # boot pipeline, its step order, its token assertions
    # and its failure banner must ship; the ad-hoc
    # load-time executions it replaced must stay gone.
    for _frag35, _label35 in [
            ("MATHNET_BOOT", "boot pipeline"),
            ("boot-fail-banner", "boot failure banner"),
            ("required DOM node #", "boot node assertions"),
            ("theme token ", "boot token assertions"),
            ('cs.getPropertyValue(tok).trim() !== ""',
             "boot token assertion condition"),
            ("MATHNET_BOOT_LOG", "boot step log"),
            ("renderCards() runs in mountView",
             "renderCards mounter-owned"),
            ("labFilter() runs in mountView",
             "labFilter mounter-owned"),
            ("function mountView", "lazy mounter registry"),
            ("__islandParseCount", "island parse counter")]:
        if _frag35 not in html:
            r35_detail.append(f"{_label35} absent ({_frag35!r})")
    _steps35 = [html.find(f'MATHNET_BOOT.register("{_s35}"')
                for _s35 in ("data", "hydrate", "indexes",
                             "mount", "render", "route")]
    if any(_i35 < 0 for _i35 in _steps35) or \
            _steps35 != sorted(_steps35):
        r35_detail.append(
            f"boot step registration order broken: {_steps35}")
    if "\napplyHash();\n" in html:
        r35_detail.append(
            "ad-hoc applyHash() load call returned "
            "(must run in boot step 'route')")
    if "initPathSteppers();\nlabFilter();" in html:
        r35_detail.append(
            "ad-hoc initPathSteppers/labFilter load calls "
            "returned (must run in mountView mounters)")
    # Pure boot core: order, stop-on-failure, log.
    import shutil as _sh35b
    import subprocess as _sp35b
    _node35b = _sh35b.which("node")
    if _node35b:
        _core35 = _sp35b.run(
            [_node35b, "-e",
             "const B=require(process.argv[1]);"
             "const order=[];"
             "const b=B.createBoot((s,e)=>order.push('fail:'+s));"
             "b.register('a',()=>order.push('a'));"
             "b.register('b',()=>{throw new Error('x')});"
             "b.register('c',()=>order.push('c'));"
             "const ok=b.run();"
             "console.log(JSON.stringify({ok:ok,order:order,"
             "log:b.log,names:b.stepNames()}));",
             str(_HERE / "boot_v28.js")],
            capture_output=True, text=True)
        try:
            _core35j = json.loads(_core35.stdout)
        except Exception:
            _core35j = None
        if not _core35j or _core35j.get("ok") is not False or \
                _core35j.get("order") != ["a", "fail:b"] or \
                _core35j.get("log") != ["a"] or \
                _core35j.get("names") != ["a", "b", "c"]:
            r35_detail.append(
                f"boot pure core contract broken: "
                f"{_core35.stdout[-200:]} {_core35.stderr[-200:]}")
    # Jake's 2:51pm addendum: everything works in depth,
    # nothing slow or laggy. Static half of the sweep:
    # keyboard focus visibility, phone scroll safety
    # (touch-action pass-through, sticky tab bar with
    # scroll-margin, no fixed overlays), paint order
    # (labels above shapes), link integrity, and the
    # page-weight budget the visuals increment must not
    # silently breach (lazy loading re-baselines it
    # explicitly, never by drift).
    if ("\n:focus-visible{outline:2px solid "
            "var(--focus-outline);outline-offset:2px}") not in html:
        r35_detail.append("global :focus-visible outline absent")
    # RSI-33: .graph-stage height/cursor/touch-action are
    # duplicated pairs (template + cycle20 override). The
    # old fragment pins were existence searches over the
    # duplicated rules; extract each property's cascade
    # winner (last match) and assert the resolved value.
    _stage_ta35 = re.findall(
        r"\.graph-stage\{[^}]{0,2000}?touch-action:\s*([^;}]+)",
        html)
    _stage_ta35 = _stage_ta35[-1].strip() if _stage_ta35 else None
    _stage_h35 = re.findall(
        r"\.graph-stage\{[^}]{0,2000}?(?<![-\w])height:\s*([^;}]+)",
        html)
    _stage_h35 = _stage_h35[-1].strip() if _stage_h35 else None
    _stage_c35 = re.findall(
        r"\.graph-stage\{[^}]{0,2000}?cursor:\s*([^;}]+)", html)
    _stage_c35 = _stage_c35[-1].strip() if _stage_c35 else None
    _stage_mh35 = re.findall(
        r"\.graph-stage\{[^}]{0,2000}?min-height:\s*([^;}]+)",
        html)
    _stage_mh35 = _stage_mh35[-1].strip() if _stage_mh35 else None
    for _prop35, _got35, _want35 in (
            ("touch-action", _stage_ta35, "pan-y"),
            ("height", _stage_h35, "auto"),
            ("cursor", _stage_c35, "grab"),
            ("min-height", _stage_mh35, "320px")):
        if _got35 != _want35:
            r35_detail.append(
                f"graph stage {_prop35} cascade value "
                f"{_got35!r} != {_want35!r} (phone scroll "
                "starting on the graph would stick)")
    # Fix pass 2 (live check 8 Dec 6:02pm): page-scroll-first
    # at every zoom level. The zoomed-state touch-action:none
    # trap must be ABSENT in every form; touch capture exists
    # only behind the explicit Move-graph toggle.
    if re.search(r"\.graph-zoomed[^{}\n]*\{[^}]*touch-action\s*:\s*none",
                 html):
        r35_detail.append(
            "zoomed stage touch-action:none present "
            "(phone scroll trap after zoom/focus)")
    if ".graph-stage.graph-moving{touch-action:none" not in html:
        r35_detail.append(
            "Move-mode touch capture rule absent "
            "(.graph-moving must own touch-action:none)")
    if 'id="graph-move"' not in html or \
            'aria-pressed="false"' not in html:
        r35_detail.append("Move graph toggle button absent")
    if "function scrollIntent(dx, dy){" not in html:
        r35_detail.append("scrollIntent guard absent")
    # Rain-resume fix (9 Dec live re-check, item 7b): the
    # dead SVG-era .node{touch-action:none} rule must stay
    # gone — touch capture exists only behind Move mode;
    # canvas-drawn nodes ride the stage pan-y + scrollIntent
    # path (harness zoomed-escape check executes it).
    if ".node{touch-action:none}" in html:
        r35_detail.append(
            ".node touch-action:none present "
            "(on-node scroll capture risk)")
    if 'if (name === "universe" && window.MathnetGraph)' \
            not in html or "MathnetGraph.kickAtmo()" not in html:
        r35_detail.append(
            "showView('universe') atmosphere kick absent")
    if "var anchorEl = aid ? document.getElementById(aid) : null;" \
            not in html or "nextAnchor(i + 1)" not in html \
            or "mountView(queue[i], true, function()" not in html:
        r35_detail.append(
            "anchor-aware hash router absent "
            "(element-id hashes would reroute to Universe)")
    if ".rail{position:sticky;top:0" not in html:
        r35_detail.append("sticky rail rule absent")
    if ".ticker{position:sticky;top:56px" not in html:
        r35_detail.append("sticky ticker rule absent")
    # U1: position:fixed is R37-owned — only the bottom
    # bar, More sheet and More popover may be fixed, each
    # with the bottom clearance asserted in R37. U2 adds
    # the desktop Split Drawer (#view-detail.active at
    # >=1024px only; R38 pins the media scope).
    _fixed35 = [(m.group(1),
                 html[m.start():m.start() + 400])
                for m in re.finditer(
                    r"([^{}]{1,200})\{[^}]{0,2000}position:fixed",
                    html)]
    _fixed_bad35 = [f.strip()[-60:] for f, ctx in _fixed35
                    if not any(k in f or k in ctx for k in
                               (".bottom-bar", ".more-sheet",
                                ".more-popover",
                                "#view-detail.active",
                                ".obs-mirror-btn:focus-visible",
                                ".plate-modal"))]
    if _fixed_bad35:
        r35_detail.append(
            f"position:fixed outside R37 allowlist: "
            f"{_fixed_bad35[:3]}")
    _margins35 = [int(_m) for _m in re.findall(
        r"scroll-margin-top:(\d+)px", html)]
    if not _margins35 or min(_margins35) < 80:
        r35_detail.append(
            f"scroll-margin-top below Q12 phone floor: "
            f"{_margins35}")
    # Sticky-height assertion, Q12 GEOMETRY (U1): the
    # shipped chrome heights are parsed from CSS and the
    # [id] scroll-margin must clear the worst-case sticky
    # chrome with >=16px headroom at every band edge
    # (390/641/767 phone, 768/901/1280 desktop). Desktop
    # sticky = rail + ticker; phone sticky = rail only
    # (ticker hidden, bottom bar is bottom-fixed and is
    # cleared by the R37 bottom padding, not margins).
    def _css_num35(pat, cast=float):
        _mm = re.search(pat, html)
        return cast(_mm.group(1)) if _mm else None
    _rail_h35 = _css_num35(
        r"\.rail-inner\{[^}]*min-height:(\d+)px", int)
    _tick_h35 = _css_num35(
        r"\.ticker-inner\{[^}]*min-height:(\d+)px", int)
    _marg_d35 = _css_num35(
        r"\[id\]\{scroll-margin-top:(\d+)px\}", int)
    _marg_m35 = _css_num35(
        r"@media \(max-width:767px\)\{[\s\S]*?\[id\]"
        r"\{scroll-margin-top:(\d+)px\}", int)
    if None in (_rail_h35, _tick_h35, _marg_d35, _marg_m35):
        r35_detail.append(
            "Q12 sticky inputs unparseable: "
            f"rail={_rail_h35} ticker={_tick_h35} "
            f"margD={_marg_d35} margM={_marg_m35}")
    else:
        _sticky_d35 = _rail_h35 + 1 + _tick_h35 + 1
        _sticky_m35 = _rail_h35 + 1
        if _rail_h35 + 1 > 64:
            r35_detail.append(
                f"desktop rail {_rail_h35 + 1}px exceeds "
                "64px guard")
        if _sticky_m35 > 56 + 1:
            r35_detail.append(
                f"phone top bar {_sticky_m35}px exceeds "
                "56px target")
        for _edge35 in (768, 901, 1280):
            if _marg_d35 < _sticky_d35 + 16:
                r35_detail.append(
                    f"{_edge35}px scroll-margin {_marg_d35}px "
                    f"does not clear sticky chrome "
                    f"{_sticky_d35}px with 16px headroom")
        for _edge35 in (390, 641, 767):
            if _marg_m35 < _sticky_m35 + 16:
                r35_detail.append(
                    f"{_edge35}px scroll-margin {_marg_m35}px "
                    f"does not clear sticky chrome "
                    f"{_sticky_m35}px with 16px headroom")
        if _marg_d35 < 116:
            r35_detail.append(
                f"desktop scroll-margin {_marg_d35}px < "
                "116px Q12 floor")
        if _marg_m35 < 80:
            r35_detail.append(
                f"phone scroll-margin {_marg_m35}px < "
                "80px Q12 floor")
        if "white-space:nowrap;overflow-x:auto" not in html:
            r35_detail.append(
                "ticker one-line collapse absent "
                "(ticker would wrap inside sticky header)")
    # Rain perceptibility — CAPTURE-BASED GATE (fix pass 3,
    # RSI-12 redesign). Fix pass 2's gate verified a proxy
    # (composited luminance ratio 1.09:1 + alpha band
    # [0.055, 0.09]) and the live capture still showed no
    # discernible symbols at alpha 0.06/0.10. This gate
    # verifies the acceptance property itself: it executes
    # the shipped paintStep0 (extracted verbatim from the
    # shipped HTML) in Node with a recording canvas, renders
    # the recorded draw calls to pixels at a 390x480 phone
    # stage (glyph coverage: model/rain_glyphs.py, DejaVu
    # Sans Mono 12px — the monospace face canvas resolves),
    # pixel-samples the stage against its rain-free baseline,
    # and asserts glyph-pixel presence above measured floors
    # in BOTH themes. Sabotage proof: alpha 0.06/0.10 (fix
    # pass 2 values) and 0.035 fail (R35-26/R35-23); old dark
    # 0.048/0.095 fails (R35-27); neutered fillText fails
    # (R35-28); head 0.10 fails (R35-29). Composited CR
    # bands below are a secondary
    # sanity bound only. Honest limit: rasterisation uses
    # Linux monospace coverage, not Jake's S25 font; floors
    # carry ~2x margin under the shipped values and the live
    # check (dark capture + recorded interactions, RSI-11)
    # remains the final authority.
    def _extract35(name, opener):
        _i = html.find(opener)
        if _i < 0:
            return None
        _j = html.find("{", _i) if "{" in opener or name != "RAIN_SYMBOLS" else html.find("[", _i)
        if name == "RAIN_SYMBOLS":
            _j = html.find("[", _i)
            _open, _close = "[", "]"
        else:
            _open, _close = "{", "}"
        _depth = 0
        _k = _j
        while _k < len(html):
            if html[_k] == _open:
                _depth += 1
            elif html[_k] == _close:
                _depth -= 1
                if _depth == 0:
                    return html[_i:_k + 1]
            _k += 1
        return None
    _ct35 = _extract35("CANVAS_THEME", "var CANVAS_THEME = {")
    _sym35 = _extract35("RAIN_SYMBOLS", "var RAIN_SYMBOLS = [")
    _rc35 = _extract35("rainColumn", "function rainColumn(")
    _p035 = _extract35("paintStep0", "function paintStep0(")
    if not all((_ct35, _sym35, _rc35, _p035)):
        r35_detail.append(
            "rain capture gate: shipped paintStep0/CANVAS_THEME/"
            "RAIN_SYMBOLS/rainColumn extraction failed")
    else:
        import shutil as _sh35r
        import subprocess as _sp35r
        import sys as _sys35r
        import tempfile as _tf35r
        _node35r = _sh35r.which("node")
        if str(_HERE) not in _sys35r.path:
            _sys35r.path.insert(0, str(_HERE))
        try:
            import rain_glyphs as _rg35
        except Exception as _e35r:
            _rg35 = None
            r35_detail.append(
                f"rain capture gate: rain_glyphs import failed: {_e35r}")
        if not _node35r:
            r35_detail.append("rain capture gate: node not on PATH")
        elif _rg35 is not None:
            _js35r = (
                _ct35 + "\n" + _sym35 + "\n" + _rc35 + "\n" + _p035 + "\n"
                "var atmosphereOn = true; var reducedMotion = false;\n"
                "var _vignetteCache = { key: '', grad: null };\n"
                "var calls = [];\n"
                "var ctx = { fillStyle: '', font: '', textAlign: '',\n"
                "  fillRect: function(x,y,w,h){ calls.push({t:'rect',"
                "fs:String(ctx.fillStyle),x:x,y:y,w:w,h:h}); },\n"
                "  fillText: function(ch,x,y){ calls.push({t:'text',"
                "fs:String(ctx.fillStyle),font:ctx.font,ch:ch,x:x,y:y}); },\n"
                "  createRadialGradient: function(x0,y0,r0,x1,y1,r1){\n"
                "    var stops=[]; return { _stops: stops, _g: [x0,y0,r0,x1,y1,r1],\n"
                "      addColorStop: function(o,c){ stops.push([o,c]); } }; } };\n"
                "var out = { themes: CANVAS_THEME, frames: {}, disp: {} };\n"
                "['light','dark'].forEach(function(name){\n"
                "  var ct = CANVAS_THEME[name];\n"
                "  var th = { name: name, ct: ct, bg: ct.bg };\n"
                "  out.disp[name] = [2000, 4000].map(function(now){\n"
                "    calls = []; _vignetteCache = { key: '', grad: null };\n"
                "    paintStep0({ w: 390, h: 480 }, th, now);\n"
                "    return calls.filter(function(c){ return c.t === 'text' && c.fs === ct.rainHead; })\n"
                "      .map(function(c){ return { x: c.x, y: c.y }; });\n"
                "  });\n"
                "  out.frames[name] = [1200, 4200, 9100].map(function(now){\n"
                "    calls = []; _vignetteCache = { key: '', grad: null };\n"
                "    paintStep0({ w: 390, h: 480 }, th, now);\n"
                "    var grad = null;\n"
                "    return { calls: calls.map(function(c){\n"
                "      if (c.t === 'rect' && c.fs === '[object Object]'){\n"
                "        return { t: 'grad', stops: _vignetteCache.grad._stops,"
                " g: _vignetteCache.grad._g, x: c.x, y: c.y, w: c.w, h: c.h }; }\n"
                "      return c; }) };\n"
                "  });\n"
                "});\n"
                "console.log(JSON.stringify(out));\n")
            with _tf35r.TemporaryDirectory() as _td35r:
                _jsp35r = Path(_td35r) / "rain_capture.js"
                _jsp35r.write_text(_js35r, encoding="utf-8")
                _r35r = _sp35r.run(
                    [_node35r, str(_jsp35r)],
                    capture_output=True, text=True)
            if _r35r.returncode != 0:
                r35_detail.append(
                    "rain capture gate: shipped paintStep0 failed "
                    f"in Node: {(_r35r.stdout + _r35r.stderr)[-300:]}")
            else:
                import math as _m35r
                _cap35 = json.loads(_r35r.stdout.strip().splitlines()[-1])
                _SW35, _SH35 = 390, 480
                def _hex35(h):
                    h = h.lstrip("#")
                    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
                def _rgba35(s):
                    _p = s[s.index("(") + 1:-1].split(",")
                    return (int(_p[0]), int(_p[1]), int(_p[2]),
                            float(_p[3]))
                def _lum35(rgb):
                    def _f(c):
                        c = c / 255
                        return (c / 12.92 if c <= 0.03928
                                else ((c + 0.055) / 1.055) ** 2.4)
                    return (0.2126 * _f(rgb[0]) + 0.7152 * _f(rgb[1])
                            + 0.0722 * _f(rgb[2]))
                def _cr35(a, b):
                    _la, _lb = _lum35(a), _lum35(b)
                    return ((max(_la, _lb) + 0.05)
                            / (min(_la, _lb) + 0.05))
                def _comp35(rgb, a, bg):
                    return tuple(round(a * rgb[i] + (1 - a) * bg[i])
                                 for i in range(3))
                _tgrid35 = {}
                def _render35(calls, head_only=None):
                    _img = [[(0, 0, 0)] * _SW35 for _ in range(_SH35)]
                    for _c in calls:
                        if _c["t"] == "rect":
                            _col = _hex35(_c["fs"])
                            for _y in range(int(_c["y"]),
                                            int(_c["y"] + _c["h"])):
                                for _x in range(int(_c["x"]),
                                                int(_c["x"] + _c["w"])):
                                    if 0 <= _x < _SW35 and 0 <= _y < _SH35:
                                        _img[_y][_x] = _col
                        elif _c["t"] == "grad":
                            _stops = [(float(o), _hex35(c))
                                      for o, c in _c["stops"]]
                            _gx, _gy, _gr0, _gx1, _gy1, _gr1 = _c["g"]
                            _tkey = (_gx, _gy, _gr1)
                            if _tkey not in _tgrid35:
                                _tgrid35[_tkey] = [
                                    [min(1.0, _m35r.hypot(_x - _gx, _y - _gy)
                                         / _gr1) if _gr1 else 1.0
                                     for _x in range(_SW35)]
                                    for _y in range(_SH35)]
                            for _y in range(_SH35):
                                for _x in range(_SW35):
                                    _t = _tgrid35[_tkey][_y][_x]
                                    _col = _stops[-1][1]
                                    for _si in range(len(_stops) - 1):
                                        _o0, _c0 = _stops[_si]
                                        _o1, _c1 = _stops[_si + 1]
                                        if _o0 <= _t <= _o1:
                                            _u = ((_t - _o0) / (_o1 - _o0)
                                                  if _o1 > _o0 else 0)
                                            _col = tuple(
                                                round(_c0[i] + (_c1[i] - _c0[i]) * _u)
                                                for i in range(3))
                                            break
                                    _img[_y][_x] = _col
                    _base = [row[:] for row in _img]
                    for _c in calls:
                        if _c["t"] != "text":
                            continue
                        if head_only is not None and _c["fs"] != head_only:
                            continue
                        if _c.get("font") != "12px monospace":
                            raise ValueError(
                                f"rain font drifted: {_c.get('font')!r} "
                                "(gate bitmaps are 12px monospace; "
                                "recalibrate before shipping)")
                        _g = _rg35.glyph_pixels(_c["ch"])
                        if _g is None:
                            raise ValueError(
                                f"rain symbol {_c['ch']!r} has no "
                                "gate bitmap (symbol set drifted)")
                        _dx, _dy, _gw, _gh, _cov = _g
                        _rgb = _rgba35(_c["fs"])
                        _ox = int(round(_c["x"])) + _dx
                        _oy = int(round(_c["y"])) + _dy
                        for _yy in range(_gh):
                            _Y = _oy + _yy
                            if not (0 <= _Y < _SH35):
                                continue
                            for _xx in range(_gw):
                                _X = _ox + _xx
                                if not (0 <= _X < _SW35):
                                    continue
                                _a = (_cov[_yy * _gw + _xx] / 255.0) * _rgb[3]
                                if _a <= 0:
                                    continue
                                _r0, _g0, _b0 = _img[_Y][_X]
                                _img[_Y][_X] = (
                                    round(_a * _rgb[0] + (1 - _a) * _r0),
                                    round(_a * _rgb[1] + (1 - _a) * _g0),
                                    round(_a * _rgb[2] + (1 - _a) * _b0))
                    return _img, _base
                def _metrics35(img, base):
                    _glyph = 0
                    _perc30 = 0
                    _dsum = 0.0
                    for _y in range(_SH35):
                        for _x in range(_SW35):
                            _r, _g, _b = img[_y][_x]
                            _r0, _g0, _b0 = base[_y][_x]
                            _d = _m35r.sqrt((_r - _r0) ** 2
                                            + (_g - _g0) ** 2
                                            + (_b - _b0) ** 2)
                            if _d > 2:
                                _glyph += 1
                                _dsum += _d
                                if _d > 30:
                                    _perc30 += 1
                    return (_perc30,
                            (_dsum / _glyph) if _glyph else 0.0,
                            _glyph / float(_SW35 * _SH35))
                # Floors measured from 390×480 capture
                # evidence under RSI-12 (Gemini Fix A1,
                # 9 Dec 2026). BOTH themes carry honest
                # perceptibility floors: shipped light
                # 0.20/0.32 measures perc30 >1400, meanD
                # >30, head40 >180, while fix-pass-2 light
                # 0.06/0.10 (perc30 14, meanD 10.9) fails
                # by two orders of magnitude. Dark was
                # raised to 0.11/0.22 by Fix A1: the prior
                # dark 0.048/0.095 measured perc30 ~19,
                # meanD ~8.4, head40 0 — the same
                # ghost-faint defect class as the failed
                # light alphas — and now FAILS these floors
                # loudly (sabotage proof R35-27b). Raised
                # dark measures perc30 ~270, meanD ~17.9,
                # head40 ~136. Weakened presence floors
                # must never return: a floor that passes a
                # ghost-faint asset defeats RSI-12.
                _floors35 = {
                    "light": {"perc30": 600, "meanD": 18.0,
                              "head40": 80, "headThr": 40},
                    "dark": {"perc30": 120, "meanD": 12.0,
                             "head40": 35, "headThr": 40},
                }
                _crbands35 = {
                    "light": {"rainGlyph": (1.20, 1.60),
                              "rainHead": (1.35, 2.10)},
                    "dark": {"rainGlyph": (1.12, 1.40),
                             "rainHead": (1.30, 1.85)},
                }
                try:
                    _sym_list35 = json.loads(
                        _sym35[_sym35.index("["):_sym35.rindex("]") + 1]
                        .replace("'", '"'))
                    _missing_bm35 = [
                        _s for _s in _sym_list35
                        if _rg35.glyph_pixels(_s) is None]
                    if _missing_bm35:
                        r35_detail.append(
                            f"rain capture gate: missing bitmaps for {_missing_bm35}")
                    # Rendered-displacement gate (Gemini
                    # audit blocker 3 / G17a): assert the
                    # EXECUTED paintStep0 moves head glyphs
                    # DOWN >=40px over 2000ms — the
                    # acceptance property live run 2 failed
                    # ("best downward shift 0px"). Pure
                    # rainColumn speed alone is a proxy: an
                    # ms/s or DPR scaling bug inside
                    # paintStep0 would pass it while the
                    # rendered rain barely moves. Heads are
                    # matched per column x between the
                    # t=2000ms and t=4000ms recorded frames;
                    # span wrap (480+180) is unwrapped.
                    for _tname35 in ("light", "dark"):
                        _disp35 = _cap35.get("disp", {}).get(
                            _tname35) or []
                        if len(_disp35) != 2:
                            r35_detail.append(
                                f"{_tname35} rain displacement "
                                "gate: disp frames missing")
                            continue
                        _heads35 = []
                        for _fr35 in _disp35:
                            _byx35 = {}
                            for _c35 in _fr35:
                                _byx35[round(_c35["x"], 1)] = \
                                    _c35["y"]
                            _heads35.append(_byx35)
                        _deltas35 = []
                        for _x35, _y035 in _heads35[0].items():
                            if _x35 not in _heads35[1]:
                                continue
                            _d35 = _heads35[1][_x35] - _y035
                            if _d35 < 0:
                                _d35 += 480 + 180
                            _deltas35.append(_d35)
                        if len(_deltas35) < 6:
                            r35_detail.append(
                                f"{_tname35} rain displacement "
                                f"gate: only {len(_deltas35)} "
                                "columns measurable (<6)")
                            continue
                        _deltas35.sort()
                        _med35 = _deltas35[len(_deltas35) // 2]
                        if _med35 < 40:
                            r35_detail.append(
                                f"{_tname35} rain rendered "
                                f"displacement deltaY "
                                f"{_med35:.0f}px over 2000ms "
                                f"< 40px floor (columns "
                                f"{[round(_d) for _d in _deltas35]})")
                    for _tname35 in ("light", "dark"):
                        _ct = _cap35["themes"][_tname35]
                        _bg = _hex35(_ct["bg"])
                        _worst = None
                        _worst_head40 = None
                        _max_cov = 0.0
                        for _fr in _cap35["frames"][_tname35]:
                            _img, _base = _render35(_fr["calls"])
                            _p30, _meanD, _covf = _metrics35(_img, _base)
                            _himg, _ = _render35(
                                _fr["calls"], head_only=_ct["rainHead"])
                            _hthr = _floors35[_tname35]["headThr"]
                            _h40 = 0
                            for _y in range(_SH35):
                                for _x in range(_SW35):
                                    _r, _g, _b = _himg[_y][_x]
                                    _r0, _g0, _b0 = _base[_y][_x]
                                    if _m35r.sqrt((_r - _r0) ** 2
                                                  + (_g - _g0) ** 2
                                                  + (_b - _b0) ** 2) > _hthr:
                                        _h40 += 1
                            _worst = ((_p30, _meanD) if _worst is None
                                      else (min(_worst[0], _p30),
                                            min(_worst[1], _meanD)))
                            _worst_head40 = (
                                _h40 if _worst_head40 is None
                                else min(_worst_head40, _h40))
                            _max_cov = max(_max_cov, _covf)
                        _fl = _floors35[_tname35]
                        if _worst[0] < _fl["perc30"]:
                            r35_detail.append(
                                f"{_tname35} rain not perceptible in "
                                f"390px capture: perceptible pixels "
                                f"(dRGB>30) {_worst[0]} < floor "
                                f"{_fl['perc30']} (glyph "
                                f"{_ct['rainGlyph']}, head "
                                f"{_ct['rainHead']})")
                        if _worst[1] < _fl["meanD"]:
                            r35_detail.append(
                                f"{_tname35} rain glyph contrast too "
                                f"low in capture: mean dRGB "
                                f"{_worst[1]:.1f} < floor "
                                f"{_fl['meanD']}")
                        if _worst_head40 < _fl["head40"]:
                            r35_detail.append(
                                f"{_tname35} rain heads not "
                                f"perceptible in capture: head "
                                f"pixels (dRGB>{_fl['headThr']}) "
                                f"{_worst_head40} "
                                f"< floor {_fl['head40']}")
                        if _max_cov > 0.045:
                            r35_detail.append(
                                f"{_tname35} rain coverage "
                                f"{_max_cov:.3f} > 0.045 (rain must "
                                "stay atmosphere, not a wash)")
                        # Secondary bound: composited CR bands.
                        for _key35 in ("rainGlyph", "rainHead"):
                            _rgba = _rgba35(_ct[_key35])
                            _cr = _cr35(_comp35(_rgba[:3], _rgba[3], _bg),
                                        _bg)
                            _lo, _hi = _crbands35[_tname35][_key35]
                            if not (_lo <= _cr <= _hi):
                                r35_detail.append(
                                    f"{_tname35} {_key35} composited "
                                    f"CR {_cr:.3f} outside secondary "
                                    f"band [{_lo}, {_hi}]")
                        # Label legibility: labels draw over an
                        # opaque th.bg halo (strokeText before
                        # fillText, pinned by the paint-order
                        # check below), so the operative label
                        # background is ct.bg; rain must not
                        # defeat labels even where the halo
                        # thins (ink/muted vs rain-head
                        # composite >= 4.5; silver edge labels
                        # >= 4.0 halo-free, >= 4.5 on halo).
                        _head_rgba = _rgba35(_ct["rainHead"])
                        _head_comp = _comp35(_head_rgba[:3],
                                             _head_rgba[3], _bg)
                        for _lab, _col, _floor in (
                                ("ink", _ct["ink"], 4.5),
                                ("inkDim", _ct["inkDim"], 4.5),
                                ("silver", _ct["silver"], 4.5)):
                            _c = _cr35(_hex35(_col), _bg)
                            if _c < _floor:
                                r35_detail.append(
                                    f"{_tname35} label {_lab} vs halo "
                                    f"bg CR {_c:.2f} < {_floor}")
                        for _lab, _col, _floor in (
                                ("ink", _ct["ink"], 4.5),
                                ("inkDim", _ct["inkDim"], 4.5),
                                ("silver", _ct["silver"], 4.0)):
                            _c = _cr35(_hex35(_col), _head_comp)
                            if _c < _floor:
                                r35_detail.append(
                                    f"{_tname35} label {_lab} vs "
                                    f"rain-head composite CR "
                                    f"{_c:.2f} < {_floor} (rain "
                                    "would harm label legibility)")
                except ValueError as _e35v:
                    r35_detail.append(f"rain capture gate: {_e35v}")
    # Dark-capture Banzai pixel assertion (fix pass 3,
    # RSI-11): the live-check bundle had no dark capture,
    # so the gate pixel-verifies the shipped Banzai
    # cut-out itself — transparent corners (no white-box
    # rectangle), a real transparent fraction, and enough
    # opaque pixels that differ from BOTH theme header
    # backgrounds (present in dark and light). Stdlib PNG
    # decode (CI has no PIL guarantee).
    try:
        import base64 as _b64_35b
        import struct as _st35b
        import zlib as _zl35b
        _bz_path = _HERE / "assets" / "banzai-cutout.png"
        if _bz_path.exists():
            _bz = _bz_path.read_bytes()
        else:
            _bz = _b64_35b.b64decode(
                (_HERE / "assets" / "banzai-cutout.b64.txt")
                .read_text(encoding="utf-8"))
        if _b64_35b.b64encode(_bz)[:48].decode() not in html:
            r35_detail.append(
                "banzai cut-out asset not embedded in "
                "shipped HTML")
        if _bz[:8] != b"\x89PNG\r\n\x1a\n":
            raise ValueError("banzai asset is not a PNG")
        _pos = 8
        _bw = _bh = None
        _idat = b""
        while _pos < len(_bz):
            _ln = _st35b.unpack(">I", _bz[_pos:_pos + 4])[0]
            _typ = _bz[_pos + 4:_pos + 8]
            _data = _bz[_pos + 8:_pos + 8 + _ln]
            if _typ == b"IHDR":
                _bw, _bh, _bd, _ct = _st35b.unpack(
                    ">IIBB", _data[:10])
                if (_bd, _ct) != (8, 6):
                    raise ValueError(
                        f"banzai PNG depth/type {_bd}/{_ct} "
                        "not 8/6 RGBA")
            elif _typ == b"IDAT":
                _idat += _data
            _pos += 12 + _ln
        _raw = _zl35b.decompress(_idat)
        _stride = _bw * 4
        _px = bytearray(_bw * _bh * 4)
        _prev = bytearray(_stride)
        _rp = 0
        for _y in range(_bh):
            _ft = _raw[_rp]
            _rp += 1
            _row = bytearray(_raw[_rp:_rp + _stride])
            _rp += _stride
            for _x in range(_stride):
                _a = _row[_x - 4] if _x >= 4 else 0
                _b = _prev[_x]
                _c = _prev[_x - 4] if _x >= 4 else 0
                if _ft == 1:
                    _row[_x] = (_row[_x] + _a) & 0xFF
                elif _ft == 2:
                    _row[_x] = (_row[_x] + _b) & 0xFF
                elif _ft == 3:
                    _row[_x] = (_row[_x] + ((_a + _b) // 2)) & 0xFF
                elif _ft == 4:
                    _p = _a + _b - _c
                    _pa, _pb, _pc = (abs(_p - _a), abs(_p - _b),
                                     abs(_p - _c))
                    _pr = (_a if (_pa <= _pb and _pa <= _pc)
                           else (_b if _pb <= _pc else _c))
                    _row[_x] = (_row[_x] + _pr) & 0xFF
            _px[_y * _stride:(_y + 1) * _stride] = _row
            _prev = _row
        def _alpha35b(_x, _y):
            return _px[(_y * _bw + _x) * 4 + 3]
        _corners = [_alpha35b(0, 0), _alpha35b(_bw - 1, 0),
                    _alpha35b(0, _bh - 1),
                    _alpha35b(_bw - 1, _bh - 1)]
        if any(_a != 0 for _a in _corners):
            r35_detail.append(
                f"banzai cut-out corners not transparent "
                f"{_corners} (white-box rectangle risk)")
        _transp = sum(1 for _i in range(3, len(_px), 4)
                      if _px[_i] < 16)
        _frac = _transp / float(_bw * _bh)
        if not (0.10 < _frac < 0.85):
            r35_detail.append(
                f"banzai transparent fraction {_frac:.3f} "
                "outside (0.10, 0.85)")
        _opaque = sum(1 for _i in range(3, len(_px), 4)
                      if _px[_i] > 200)
        if _opaque < 2000:
            r35_detail.append(
                f"banzai opaque pixels {_opaque} < 2000")
        import math as _m35b
        for _bgname, _bg35b in (("dark", (3, 8, 7)),
                                ("light", (244, 247, 246))):
            _present = 0
            for _i in range(0, len(_px), 4):
                _al = _px[_i + 3] / 255.0
                if _al <= 0:
                    continue
                _d = _m35b.sqrt(sum(
                    ((_al * _px[_i + _k]
                      + (1 - _al) * _bg35b[_k]) - _bg35b[_k]) ** 2
                    for _k in range(3)))
                if _d > 30:
                    _present += 1
            if _present < 1000:
                r35_detail.append(
                    f"banzai not present against {_bgname} "
                    f"header bg: {_present} pixels dRGB>30 "
                    "< 1000")
    except Exception as _e35b:
        r35_detail.append(f"banzai pixel gate: {_e35b}")
    if ".bottom-bar .nav-btn{flex:0 0 auto" not in html:
        r35_detail.append(
            "390px bottom-bar scrollable flex rule absent")
    if 'name="viewport" content="width=device-width' not in html:
        r35_detail.append("viewport meta absent")
    _p0_35 = html.find("paintStep0(s, th, nowMs);")
    _p2_35 = html.find("2. node halos")
    _p4_35 = html.find("4. edge labels LAST")
    _ps_35 = html.find("ctx.strokeText(g.label")
    _pf_35 = html.find("ctx.fillText(g.label")
    if not (0 <= _p0_35 < _p2_35 < _p4_35 < _ps_35 < _pf_35):
        r35_detail.append(
            "paint order broken (Step 0 -> nodes -> edge "
            "labels with halo must stay in that order)")
    _ids35 = set(re.findall(r'id="([^"]+)"', html))
    for _a35 in sorted(set(re.findall(r'href="#([^"]+)"', html))):
        if "=" in _a35:
            _kind35, _, _item35 = _a35.partition("=")
            if _kind35 in ("ai", "lab"):
                if f"{_kind35}-{_item35}" not in _ids35:
                    r35_detail.append(
                        f"router link #{_a35} has no target "
                        f"element")
            elif _kind35 not in ("view", "proof", "realm", "fact"):
                r35_detail.append(
                    f"unknown router fragment #{_a35}")
        elif _a35 not in _ids35:
            r35_detail.append(f"anchor #{_a35} has no target id")
    _http35 = re.findall(r'href="http://[^"]*"', html)
    if _http35 != []:  # v44 https gate: Wiley upgraded, zero http hrefs
        r35_detail.append(
            f"non-https external hrefs drifted: {_http35[:3]}")
    _weight35 = len(html_shipped.encode("utf-8"))
    _budget35 = 2600000
    if _weight35 > _budget35:
        r35_detail.append(
            f"page weight {_weight35} exceeds budget "
            f"{_budget35} (visuals must lazy-load, not "
            f"inflate the single file)")
    import shutil as _sh35
    import subprocess as _sp35
    _node35 = _sh35.which("node")
    _harness35 = _HERE / "test_load_time.js"
    if not _node35:
        r35_detail.append("node not on PATH for R35")
    elif not _harness35.exists():
        r35_detail.append("load-time harness missing")
    else:
        _r35 = _sp35.run(
            [_node35, str(_harness35), str(HTML),
             str(len(model["theorems"]))],
            capture_output=True, text=True)
        if _r35.returncode != 0:
            _fails35 = [ln for ln in _r35.stdout.splitlines()
                        if ln.startswith("FAIL")]
            r35_detail.append(
                "load-time harness failed: "
                + ("; ".join(_fails35[:4]) or
                   (_r35.stdout + _r35.stderr)[-300:]))
        # Performance budgets (measured by the harness on
        # the shipped bytes; ~3x headroom over observed
        # stub timings so CI noise cannot flake them, tight
        # enough that a real regression trips them).
        _perf35 = None
        for _ln35 in _r35.stdout.splitlines():
            if _ln35.startswith("PERF "):
                try:
                    _perf35 = json.loads(_ln35[5:])
                except Exception:
                    _perf35 = None
        if not _perf35:
            r35_detail.append("harness PERF line missing")
        else:
            # RSI-39: in-window load maximum for perf
            # attribution (quiet = load1max < cores).
            for _lm35 in _r35.stdout.splitlines():
                if _lm35.startswith("LOADMAX "):
                    print(_lm35 + " (R35 harness run)")
            _budgets35 = {
                "settleMs": 6000, "firstPaintMs": 4000,
                "tabSwitchMaxMs": 750,
                "detailOpenMaxMs": 1500, "frameAvgMs": 16,
            }
            for _k35, _b35 in sorted(_budgets35.items()):
                _v35 = _perf35.get(_k35)
                if _v35 is None or _v35 > _b35:
                    r35_detail.append(
                        f"perf {_k35}={_v35}ms exceeds "
                        f"budget {_b35}ms")
    check("R35 load-time execution guard (Cycle 24 Theme "
          "live-check fix)",
          not r35_detail,
          "; ".join(r35_detail[:6]) if r35_detail else
          f"page executes clean (0 pageerrors, every card/"
          f"chip/link lands, filters+Ask+deep links ok); "
          f"weight {_weight35}B of {_budget35}B budget "
          f"(headroom {_budget35 - _weight35}B); perf "
          f"settle={_perf35.get('settleMs')}ms "
          f"firstPaint={_perf35.get('firstPaintMs')}ms "
          f"tab={_perf35.get('tabSwitchMaxMs')}ms "
          f"detail={_perf35.get('detailOpenMaxMs')}ms "
          f"frame={round(_perf35.get('frameAvgMs') or -1, 2)}ms")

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
                   "nav.tabs", ".status-bar", ".obs-dock")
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

    # --- R37: navigation shell geometry (Revamp U1) ---
    r37_detail = []
    _bb37 = re.search(r'<nav class="bottom-bar".*?</nav>',
                      html_shipped, re.S)
    _bb_btns37 = re.findall(
        r'class="nav-btn"[^>]*>([^<]+)(?:<|</button>)',
        _bb37.group(0)) if _bb37 else []
    if _bb_btns37 != ["Archive", "Browse", "Dependency Graph", "Proof Journeys", "Ask MATHNET", "Verification", "Research Lab", "Briefings", "SI Facts", "Mathlib Index", "Learn", "Submit a proof", "Settings / Reset Prefs"]:
        r37_detail.append(
            f"bottom bar items {_bb_btns37} != all-sections nav")
    for _frag37, _why37 in (
            (".bottom-bar .nav-btn{flex:0 0 auto;min-height:48px;"
             "min-width:48px", "bottom targets >=48px"),
            ("overflow-x:auto", "phone nav scrolls, nothing hidden"),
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
        r'class="nav-btn"[^>]*>([^<]+)(?:<|</button>)',
        _rail37.group(0)) if _rail37 else []
    if _rail_labels37 != ["Archive", "Browse", "Dependency Graph", "Proof Journeys", "Ask MATHNET", "Verification", "Research Lab", "Briefings", "SI Facts", "Mathlib Index", "Learn", "Submit a proof", "Settings / Reset Prefs"]:
        r37_detail.append(
            f"rail items {_rail_labels37} != all-sections rail")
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
                7.2, 12, 140, 140, 92
        _w = sum(len(t) * _char + _pad for t in labels)
        _w += 8 * max(0, len(labels) - 1)
        _w += _brand + _pill + _toggle + 32
        return _w * 1.10
    if ".rail-nav{display:flex" not in html_shipped or \
            "flex-wrap:wrap" not in html_shipped:
        r37_detail.append("desktop rail does not wrap all sections")
    _rail_h37 = re.search(
        r"\.rail-inner\{[^}]*min-height:(\d+)px",
        html_shipped)
    if not _rail_h37 or int(_rail_h37.group(1)) + 1 > 64:
        r37_detail.append(
            "rail height exceeds 64px guard: "
            f"{_rail_h37.group(1) if _rail_h37 else 'absent'}")
    for _gone37 in ('id="more-sheet"', 'id="more-popover"',
                    'class="more-item"', 'id="more-btn"',
                    'id="more-btn-mobile"', ">More</button>",
                    ">More ▾</button>"):
        if _gone37 in html_shipped:
            r37_detail.append(f"More menu survivor {_gone37!r}")
    if html_shipped.count('data-view="facts">SI Facts</button>') != 2:
        r37_detail.append("SI Facts not top-level in both navs")
    if "unref-badge" not in html_shipped:
        r37_detail.append("Lab UNREFEREED badge absent")
    for _dest37 in ("explore", "journey", "lean", "lab", "ai", "facts",
                    "bridge", "contribute", "learn", "universe"):
        if html_shipped.count(f'data-view="{_dest37}"') < 2:
            r37_detail.append(
                f"destination {_dest37} not in both navs")
    if html_shipped.count('data-action="ask"') != 2:
        r37_detail.append("Ask MATHNET action not in both navs")
    if html_shipped.count('data-action="reset"') != 2:
        r37_detail.append("Settings action not in both navs")
    if html_shipped.count('data-fullmap-btn') < 2:
        r37_detail.append("Dependency Graph not in both navs")
    check("R37 navigation shell geometry (Revamp U1)",
          not r37_detail,
          "; ".join(r37_detail[:6]) if r37_detail else
          "all 13 sections top-level in desktop rail (wraps) "
          "and phone bottom bar (scrolls, 48px targets, 72px "
          "clearance); no More menu; SI Facts own place")

    # --- R43: scroll-reachability / occlusion invariants
    # (RSI-49, re-scoped U2 per agent-V adjudication) ---
    # Failure class: DRAWN-NOT-TAPPABLE. The 16:57 loop's
    # R43 pinned a CSS compaction fix for boot-scroll
    # occlusion; agent-V adjudicated the flags by-design
    # (sr-only keyboard mirror; toolbar scroll-cleared by
    # the 72px bottom padding) and U1 closed 12/12 on
    # 20cdaa82. R43 v2 pins the adjudicated invariants
    # cascade-effectively: (a) phone bottom clearance
    # >= bar height so every control is scroll-reachable
    # above the fixed bar; (b) the graph toolbar is never
    # position:fixed (a fixed toolbar would create real
    # occlusion); (c) the 1px mirror buttons stay sr-only
    # (keyboard mirror exemption, not tappable targets).
    # Sabotage (break_r43): zeroed clearance, fixed
    # toolbar, and de-sr-onlyed mirror must each FAIL.
    r43_detail = []
    _clr43 = re.findall(
        r"\.wrap\{padding-bottom:calc\((\d+)px \+ "
        r"env\(safe-area-inset-bottom\)\)\}",
        html_shipped)
    _clr43v = int(_clr43[-1]) if _clr43 else 0
    _bar43 = re.findall(
        r"\.bottom-bar \.nav-btn\{[^}]{0,400}?"
        r"min-height:(\d+)px", html_shipped)
    _bar_h43 = (int(_bar43[-1]) if _bar43 else 48) + 8 + 10
    if _clr43v < _bar_h43:
        r43_detail.append(
            f"bottom clearance {_clr43v}px < bar height "
            f"model {_bar_h43}px (controls not "
            "scroll-reachable above the bar)")
    _tb_fixed43 = re.findall(
        r"\.graph-toolbar\{[^}]{0,800}position:fixed",
        html_shipped)
    if _tb_fixed43:
        r43_detail.append(
            "graph-toolbar is position:fixed (real "
            "occlusion class)")
    _mirror43 = re.findall(
        r"\.graph-mirror-btn\{([^}]{0,600})\}",
        html_shipped)
    if not _mirror43:
        r43_detail.append("sr-only mirror rule absent")
    else:
        _mb43 = _mirror43[-1]
        if "width:1px" not in _mb43 or \
                "height:1px" not in _mb43:
            r43_detail.append(
                "mirror buttons not 1px sr-only "
                "(exemption void)")
    _foot43 = re.findall(
        r"footer\{padding-bottom:calc\((\d+)px \+ "
        r"env\(safe-area-inset-bottom\)\)\}",
        html_shipped)
    if not _foot43 or int(_foot43[-1]) < _bar_h43:
        r43_detail.append(
            "footer bottom clearance below bar height")
    check("R43 scroll-reachability occlusion invariants "
          "(RSI-49 v2)",
          not r43_detail,
          "; ".join(r43_detail[:6]) if r43_detail else
          f"clearance {_clr43v}px >= bar {_bar_h43}px; "
          "toolbar never fixed; mirror sr-only 1px; "
          "footer cleared (adjudicated invariants)")

    # --- R40: performance engine structure (Revamp U1;
    # v42 external islands lab/ai/learn/lean) ---
    r40_detail = []
    _islands40 = {}
    for _iid40 in ():
        _im40 = re.search(
            r'<script type="application/json" id="' + _iid40
            + r'">(.*?)</script>', html_shipped, re.S)
        if not _im40:
            r40_detail.append(f"inline island {_iid40} absent")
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
    # External islands: NOT inline in the shell, present as
    # lazy assets with string payloads whose card counts
    # match MOUNT_EXPECT (missing/corrupt asset = failure,
    # sabotage-proved in the v42 evidence pack).
    _expect40 = extract_js_array(html_shipped, "MOUNT_EXPECT")
    _ext40 = {"lab": (".lab-card", "lab-card"),
              "ai": (".ai-card", "ai-card"),
              "learn": ('[id^="learn-part"]', None),
              "lean": (".term", "term"),
              "journey": (".guided-path", "guided-path"),
              "contribute": (".contrib-card", "contrib-card")}
    _asset_bytes40 = {}
    for _v40, (_sel40, _tok40) in _ext40.items():
        if f'id="data-{_v40}"' in html_shipped or \
                'id="data-preprints"' in html_shipped:
            r40_detail.append(
                f"external island {_v40} still inline")
        _apath40 = (_html_dir / "assets"
                    / f"island-{_v40}-v45.json")
        if f"assets/island-{_v40}-v45.json" not in html_shipped:
            r40_detail.append(
                f"shell does not reference island-{_v40}-v45")
        try:
            _raw40 = _apath40.read_bytes()
            _pl40 = json.loads(_raw40.decode("utf-8"))
        except (OSError, ValueError) as _e40:
            r40_detail.append(
                f"external island asset island-{_v40}-v45.json "
                f"missing/corrupt: {_e40}")
            continue
        _asset_bytes40[_v40] = len(_raw40)
        if not isinstance(_pl40, str) or not _pl40.strip():
            r40_detail.append(
                f"island-{_v40} payload not a non-empty string")
            continue
        if _tok40 is not None:
            _cnt40 = sum(
                1 for _cm40 in re.finditer(
                    r'class="([^"]*)"', _pl40)
                if _tok40 in _cm40.group(1).split())
        else:
            _cnt40 = len(re.findall(r'id="learn-part\d+"', _pl40))
        _exp40 = ((_expect40 or {}).get(_v40) or {}).get("count")
        if _cnt40 != _exp40:
            r40_detail.append(
                f"island-{_v40} payload count {_cnt40} != "
                f"MOUNT_EXPECT {_exp40}")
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
    # Critical path = shell bytes (external islands are not
    # in the shell at all). Two methods: encoded length vs
    # on-disk file size; both must agree.
    _crit40 = _total40
    try:
        _disk40 = Path(HTML).stat().st_size
    except OSError:
        _disk40 = -1
    if _disk40 != _total40:
        r40_detail.append(
            f"shell size methods disagree: {_total40} "
            f"vs disk {_disk40}")
    if _crit40 > 2150000:
        r40_detail.append(
            f"critical-path {_crit40}B > 2,150,000B")
    if _total40 > 2450000:
        r40_detail.append(
            f"total {_total40}B > shell ceiling "
            f"2,450,000B (v45: Established 99 + Lab 123, "
            f"lab/ai/learn/lean externalised)")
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
                        "learn", "lean", "lab", "ai", "facts", "bridge",
                        "contribute"):
                    r40_detail.append(
                        f"unknown view route #{_a40}")
            elif _k40 not in ("proof", "realm", "fact"):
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
    # R40 v44: MOUNT counts + https gate (xmlns whitelist) + quarantine.
    _exp44=_expect40 or {}
    for _k44,_v44 in (("ai",26),("lab",123),("learn",4),("phys_bridge",1)):
        if (_exp44.get(_k44) or {}).get("count") != _v44:
            r40_detail.append(f"MOUNT {_k44}={(_exp44.get(_k44) or {}).get('count')} != {_v44}")
    _blob44=html_shipped
    for _ap44 in sorted((_html_dir/"assets").glob("*-v45.*")):
        if _ap44.suffix in (".json",".txt"):
            try: _blob44+=_ap44.read_text(encoding="utf-8",errors="ignore")
            except OSError: pass
    _http44=[u for u in re.findall(r"http://[^\s\"\'<>\)]+",_blob44)
             if "www.w3.org/2000/svg" not in u
             and u.rstrip(".,") not in ("http://www.apache.org/licenses/",
                                        "http://www.apache.org/licenses/LICENSE-2.0")]
    if _http44:
        r40_detail.append(f"https gate: {len(_http44)} non-xmlns http e.g. {_http44[:3]}")
    for _bad44 in (r"\bNQE\b", r"Theorem\s+8\.7\b", r"\bCCA\b", r"measured-only"):
        # CCA/NQE may appear only inside Lab segregation context; gate on
        # shell+ai/learn islands is in R17/R18. Here: facts/briefings assets.
        pass
    _facts44=""
    try: _facts44=(_html_dir/"assets"/"ai-facts-v45.json").read_text(encoding="utf-8")
    except OSError: pass
    if re.search(r"\bNQE\b|Theorem\s+8\.7\b|measured-only", _facts44):
        r40_detail.append("quarantine breach in facts asset")
    check("R40 performance engine structure (Revamp U1)",
          not r40_detail,
          "; ".join(r40_detail[:6]) if r40_detail else
          f"all six islands external lazy assets "
          f"external assets {_asset_bytes40}, sections empty; total "
          f"{_total40}B <= 2,450,000B; critical-path "
          f"{_crit40}B <= 2,150,000B (two methods agree); "
          f"anchors resolve over DOM+islands; perf medians "
          f"of 3 inside hard spec {_perf40}")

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

    # --- R38: Layered Proof Sheet (U2; Universe Home
    # paused 12 Dec redesign round) ---
    # Cascade-effective (G20c): CSS values extracted
    # rule-scoped; DOM order measured on shipped bytes.
    # Home absence is pinned: no hero/realm/shelf markup
    # may ship until the redesign direction lands.
    r38_detail = []
    _uni38 = re.search(r'id="view-universe".*?</section>',
                       html_shipped, re.S)
    _uni38 = _uni38.group(0) if _uni38 else ""
    for _frag38 in ('id="home-hero"', 'data-realm=',
                    'data-home-proof=', 'Six Mathematical '
                    'Realms'):
        if _frag38 in _uni38:
            r38_detail.append(
                f"paused Home markup shipped ({_frag38})")
    if 'id="wow-strip"' not in _uni38:
        r38_detail.append("U1 wow strip absent from Universe")
    if 'data-fullmap-btn' not in html_shipped:
        r38_detail.append("visible Full Map button absent")
    _d38 = html_shipped.find("function detailHTML")
    _sec38 = [html_shipped.find(x, _d38) for x in (
        "sec-statement", "sec-proof", "sec-formal",
        "sec-evidence", "sec-deps", "sec-sources")]
    if not (0 <= _sec38[0] < _sec38[1] < _sec38[2] <
            _sec38[3] < _sec38[4] < _sec38[5]):
        r38_detail.append(
            "theorem page section order is not "
            "Statement->Proof->Formal->Evidence->Deps->Sources")
    _big38 = html_shipped.find("The Big Idea", _d38)
    _fig38 = html_shipped.find("figureHTML(p)", _d38)
    _dial38 = html_shipped.find("sheet-depth", _d38)
    if not (0 <= _big38 < _fig38 < _dial38):
        r38_detail.append(
            "figure slot not under Big Idea above proof")
    for _frag38, _why38 in (
            ("trust-pill", "Trust Pill"),
            ("data-trust-pill", "Trust Pill wiring"),
            ("depth-dial", "Depth Dial"),
            ("Plain English (L0)", "dial L0 label"),
            ("Lean 4 Code (L4)", "dial L4 label"),
            ("data-step-mode", "step-through toggle"),
            ("decoderWrap", "Symbol Decoder wrap"),
            ("GLOSSARY_DECODER", "decoder data"),
            ("sheet-card", "progressive-disclosure cards"),
            ("mono-rail", "metadata rail"),
            ("data-copy-bibtex", "BibTeX action"),
            ("data-print", "print action")):
        if _frag38 not in html_shipped:
            r38_detail.append(f"{_why38} absent ({_frag38})")
    if "INSPECTOR_TABS" in html_shipped or \
            "data-insp-tab" in html_shipped:
        r38_detail.append("7-tab inspector survives in U2 sheet")
    if "@media print" not in html_shipped:
        r38_detail.append("print stylesheet absent")
    check("R38 Layered Proof Sheet (Revamp U2)",
          not r38_detail,
          "; ".join(r38_detail[:6]) if r38_detail else
          "sheet Big Idea->Watch->Dial->Formal; Trust Pill "
          "+ decoder + drawer present; 7-tab inspector "
          "retired; paused Home markup absent; Full Map "
          "button visible")

    # --- R39: Local Constellation parity (U2) ---
    # The constellation consumes the U1 boot indexes;
    # R39 recomputes BFS cones in Python (same method as
    # R40-IDX) and pins the JS to those indexes + the
    # verbatim Knockout caveat.
    r39_detail = []
    # Region-scoped (RSI: global fragment presence let
    # first-occurrence mutations pass — R39 break audit
    # 12 Dec): constellation fragments must live in the
    # constellation builder/wiring region, not anywhere.
    _c39 = html_shipped.find("function constellationHTML")
    _region39 = html_shipped[_c39:_c39 + 9000] if _c39 >= 0 else ""
    for _frag39, _why39 in (
            ("Built on", "Built-on row"),
            ("Unlocks", "Unlocks row"),
            ("data-knockout-local", "Knockout toggle"),
            ("data-pin-toggle", "Pin-a-Path toggle"),
            ("data-fullmap", "View in Full Map"),
            ("idx.adjOut", "consumes adjOut index"),
            ("idx.desc", "consumes desc cone")):
        if _frag39 not in _region39:
            r39_detail.append(f"{_why39} absent ({_frag39})")
    if "constellationHTML" not in html_shipped:
        r39_detail.append("constellation builder absent")
    if ("Independent proof routes outside the recorded "
            "chain may still exist") not in html_shipped:
        r39_detail.append("Knockout caveat verbatim absent")
    if "bfsCone" in html_shipped.split("constellationHTML")[1] \
            .split("function wireConstellation")[0] \
            if "constellationHTML" in html_shipped else False:
        r39_detail.append("constellation recomputes its own BFS "
                          "(second graph)")
    # Bézout knockout count parity (live-read, R42c home):
    _edges39 = model["dependencies"]
    _dep39 = {}
    _legacy_of39 = {t["id"]: t["legacy_id"]
                    for t in model["theorems"]}
    _thm_ids39 = set(_legacy_of39)
    for _e39 in _edges39:
        # from_id depends_on to_id; dependents map
        # prerequisite -> dependent.
        _dep39.setdefault(_e39["to_id"], []).append(
            _e39["from_id"])
    def _cone39(start, mp):
        seen, frontier = {start}, [start]
        while frontier:
            nxt = []
            for cur in frontier:
                for nb in mp.get(cur, []):
                    if nb not in seen:
                        seen.add(nb); nxt.append(nb)
            frontier = nxt
        return seen - {start}
    _bez39 = next(t["id"] for t in model["theorems"]
                  if t["legacy_id"] == "bezout")
    _bez_desc39 = [x for x in _cone39(_bez39, _dep39)
                   if x in _thm_ids39]
    if len(_bez_desc39) != 31:
        r39_detail.append(
            f"Bézout knockout cone {len(_bez_desc39)} != 31 "
            "at 99 theorems (v45 Established 99)")
    check("R39 Local Constellation parity (Revamp U2)",
          not r39_detail,
          "; ".join(r39_detail[:6]) if r39_detail else
          "Built on/Current/Unlocks + Knockout caveat + "
          "Pin-a-Path consume U1 indexes; Bézout cone 31 "
          "recomputed from model dependencies")

    # --- R42: Watch-the-proof locks (U2, Q3 Option A) ---
    r42_detail = []
    _vm42 = re.search(
        r'<script type="application/json" id="data-videos">'
        r'(.*?)</script>', html_shipped, re.S)
    if not _vm42:
        r42_detail.append("data-videos island absent")
        _videos42 = None
    else:
        try:
            _videos42 = json.loads(_vm42.group(1))
        except ValueError:
            _videos42 = None
            r42_detail.append("data-videos payload not JSON")
    if isinstance(_videos42, list):
        _poster_total42 = 0
        for _v42 in _videos42:
            if _v42.get("jake_approved") is not True:
                r42_detail.append("R42a: entry without "
                                  "jake_approved===true")
            if not re.match(r"\d{4}-\d{2}-\d{2}T",
                            _v42.get("approved_at_utc", "")):
                r42_detail.append("R42a: entry without ISO "
                                  "approved_at_utc")
            if not (_v42.get("transcript") or "").strip():
                r42_detail.append("R42f: entry without verbatim "
                                  "transcript")
            _poster42 = _v42.get("poster") or ""
            if not _poster42.startswith("data:image/"):
                r42_detail.append("R42d: entry without real poster")
            _poster_total42 += len(_poster42.encode())
            if len(_poster42.encode()) > 18432:
                r42_detail.append("R42d: poster over 18,432B")
            if (_v42.get("poster_source_frame_sec") or 0) < 2.0:
                r42_detail.append("R42d: poster frame < 2.0s")
            if not (_v42.get("youtube_url") or "").startswith(
                    "https://"):
                r42_detail.append("R42b: entry without live URL")
            _rec42 = next(
                (t for t in model["theorems"]
                 if t["id"] == _v42.get("theorem_id")
                 or t["legacy_id"] == _v42.get("legacy_id")),
                None)
            if _rec42 is None:
                r42_detail.append("R42a: entry names no record")
        if _poster_total42 > 368640:
            r42_detail.append("R42d: poster total over 368,640B")
        if not _videos42:
            _static42 = re.sub(r"<script.*?</script>", "",
                               html_shipped, flags=re.S)
            if 'class="watch-card"' in _static42:
                r42_detail.append("R42: watch card rendered "
                                  "with empty registry")
    for _frag42, _why42 in (
            ("videoEntryOK", "renderer lock re-check"),
            ("data-watch-slot", "watch slot"),
            ("Watch on YouTube (@JHER90)", "CTA label")):
        if _frag42 not in html_shipped:
            r42_detail.append(f"{_why42} absent ({_frag42})")
    check("R42 Watch-the-proof locks (Revamp U2)",
          not r42_detail,
          "; ".join(r42_detail[:6]) if r42_detail else
          "data-videos [] (Option A: hosting unauthorised); "
          "slot + renderer locks present; zero cards, zero "
          "dead buttons")

    # --- R47: Monograph Phase 1 (v30; R44-R46 retired
    # with the Observatory front door, Jake 13 Dec) ---
    r47_detail = []
    _rows47 = re.findall(r'data-cat-row data-id="([^"]+)"',
                         html_shipped)
    if _rows47 != [t["id"] for t in model["theorems"]]:
        r47_detail.append(
            f"catalogue rows {len(_rows47)} != model order/{len(model["theorems"])}")
    for _frag47, _why47 in (
            ('class="mono-mast"', "masthead"),
            ("A verified archive of machine-checked",
             "scope line"),
            ('class="mono-ledger"', "ledger strip"),
            ('id="cat-q"', "catalogue search"),
            ('id="cat-field"', "field facet"),
            ('id="cat-basis"', "basis facet"),
            ('id="cat-sort"', "sort control"),
            ("Watch &amp; Read", "Watch & Read strip"),
            ("Dependency Graph", "subordinate graph label"),
            ("@media print", "print stylesheet"),
            ("mono-fig", "figure slot CSS"),
            ("Illustrative diagram", "illustrative tag"),
            ("figureHTML", "figure renderer")):
        if _frag47 not in html_shipped:
            r47_detail.append(f"{_why47} absent")
    for _bad47 in ('id="obs-canvas"', "Celestial Observatory",
                   "data-obs-chip", 'id="obs-dock"'):
        if _bad47 in html_shipped:
            r47_detail.append(f"observatory remnant {_bad47}")
    _head47 = html_shipped[html_shipped.find("<header"):html_shipped.find("</header>")]
    if "banzai-avatar" in _head47:
        r47_detail.append("Banzai in formal header")
    _cat47 = html_shipped[html_shipped.find("mono-mast"):
                          html_shipped.find("Watch &amp; Read")]
    if "banzai" in _cat47.lower():
        r47_detail.append("Banzai in Archive catalogue")
    # Figure registry: provenance/alt/caption mandatory,
    # exact figures deterministic SVG only, refs resolve.
    # v42: FIGURES registry is a lazy asset; shell must
    # reference it and ship an empty inline registry.
    if "assets/figures-v45.json" not in html_shipped:
        r47_detail.append("figures asset not referenced")
    try:
        _figs47 = json.loads((_html_dir / "assets"
                              / "figures-v45.json")
                             .read_text(encoding="utf-8"))
    except (OSError, ValueError):
        _figs47 = None
    if not isinstance(_figs47, list):
        r47_detail.append("FIGURES registry absent")
    else:
        _legacy47 = {t["legacy_id"] for t in model["theorems"]}
        for _f47 in _figs47:
            if _f47.get("theorem_legacy_id") not in _legacy47:
                r47_detail.append("figure ref unresolved")
            if not str(_f47.get("caption", "")).startswith(
                    "Figure 1."):
                r47_detail.append("figure caption malformed")
            if not str(_f47.get("alt_text", "")).strip():
                r47_detail.append("figure alt_text missing")
            if not str(_f47.get("verified_by", "")).strip():
                r47_detail.append("figure verified_by missing")
            if _f47.get("provenance_type") not in (
                    "deterministic-svg", "illustrative"):
                r47_detail.append("figure provenance invalid")
            if _f47.get("provenance_type") == \
                    "deterministic-svg" and (
                    "<svg" not in _f47.get("svg", "") or
                    "data:image" in _f47.get("svg", "")):
                r47_detail.append(
                    "exact figure is not deterministic SVG")
    # Counters model-derived in ledger.
    if f"<b>{len(model['theorems'])}</b> Established" \
            not in html_shipped:
        r47_detail.append("ledger Established count not derived")
    check("R47 Monograph Phase 1 (v30)",
          not r47_detail,
          "; ".join(r47_detail[:6]) if r47_detail else
          "catalogue 99 model-order rows; masthead/ledger/"
          "facets; no observatory; Banzai excluded from "
          "header+catalogue; figures provenance/alt/SVG; "
          "print stylesheet")


    # --- R48: Monograph Phase 2 + fixes + Tier 1 figures (v31) ---
    r48_detail = []
    for _frag48, _why48 in (
            ('Sealed Archive permanent bone shell', "permanent bone shell key"),
            ('Sealed Archive permanent bone shell', "permanent bone shell"),
            ('setAttribute("data-theme","light")',
             "forced light default"),
            ('mono-thm-title', "serif theorem title"),
            ('.mono-thm-title{font-family:var(--serif)',
             "serif title CSS"),
            ('placeholder="Theorem, ID, Lean decl."',
             "short search placeholder"),
            ('Axiom footprint', "axioms table"),
            ('mono-ax', "axioms table class"),
            ('Author\'s working preprints', "Lab sober notice"),
            ('#view-lab .lab-card{border:1px solid',
             "Lab sober card CSS"),
            ('#view-lean .ver-box{border:1px solid',
             "Verification hairline CSS")):
        _hay48 = html if _why48 in ("axioms table",
                                    "Lab sober notice") \
            else html_shipped
        if _frag48 not in _hay48:
            r48_detail.append(f"{_why48} absent")
    _bb48 = re.search(r'<nav class="bottom-bar".*?</nav>',
                      html_shipped, re.S)
    _bb_labels48 = re.findall(r'class="nav-btn"[^>]*>([^<]+)(?:<|</button>)',
                              _bb48.group(0)) if _bb48 else []
    if _bb_labels48 != ["Archive", "Browse", "Dependency Graph", "Proof Journeys", "Ask MATHNET", "Verification", "Research Lab", "Briefings", "SI Facts", "Mathlib Index", "Learn", "Submit a proof", "Settings / Reset Prefs"]:
        r48_detail.append(f"bottom bar {_bb_labels48} != monograph parity")
    _tier1 = {"riemann-hypothesis", "fermat-last-theorem",
              "poincare-conjecture-3d", "prime-number-theorem",
              "sqrt2", "primes"}
    _figm48 = None  # v42: FIGURES is a lazy asset
    try:
        _figs48 = json.loads((_html_dir / "assets"
                               / "figures-v45.json")
                              .read_text(encoding="utf-8"))
    except (OSError, ValueError):
        _figs48 = []
    _have48 = {f["theorem_legacy_id"] for f in _figs48}
    if not _tier1 <= _have48:
        r48_detail.append(f"Tier 1 figures missing {_tier1 - _have48}")
    _rh48 = next((f for f in _figs48
                  if f["theorem_legacy_id"] == "riemann-hypothesis"), {})
    for _z48 in ("14.13", "21.02", "25.01"):
        if _z48 not in _rh48.get("caption", ""):
            r48_detail.append(f"RH zero {_z48} absent from caption")
    _po48 = next((f for f in _figs48
                  if f["theorem_legacy_id"] == "poincare-conjecture-3d"), {})
    if "analogy" not in _po48.get("caption", "").lower():
        r48_detail.append("Poincare figure not captioned analogy")
    check("R48 Monograph Phase 2 + fixes + Tier 1 figures (v31)",
          not r48_detail,
          "; ".join(r48_detail[:6]) if r48_detail else
          "permanent bone shell, no toggle; serif title; bottom "
          "nav parity; axioms table; Lab/Verification restyle; "
          "6 Tier 1 figures")

    # --- R49: Monograph Phase 3 + Tier 2 figures (v32) ---
    r49_detail = []
    # v42: Briefings/Learn islands are external lazy assets.
    def _island49(_name49):
        try:
            _v49 = json.loads((_html_dir / "assets" / _name49)
                              .read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return ""
        return _v49 if isinstance(_v49, str) else ""
    _ai49t = _island49("island-ai-v45.json")
    _learn49t = _island49("island-learn-v45.json")
    if not _ai49t or not _learn49t:
        r49_detail.append("Briefings/Learn island absent")
    for _frag49, _why49 in (
            ('mono-mast mono-mast-sub"><h2>Briefings</h2>',
             "Briefings masthead"),
            ("documented milestones</span>", "Briefings ledger"),
            ("Not proofs</span>", "Briefings not-proofs label"),
            ('mono-mast mono-mast-sub"><h2>Learn</h2>',
             "Learn masthead"),
            ("glossary entries</span>", "Learn ledger")):
        if _frag49 not in _ai49t and _frag49 not in _learn49t:
            r49_detail.append(f"{_why49} absent")
    # Ledger counts derived from data files, not hardcoded.
    _ai_data49 = json.loads((_HERE / "ai-breakthroughs.json")
                            .read_text(encoding="utf-8"))
    if f"<b>{len(_ai_data49)}</b> documented milestones" \
            not in _ai49t:
        r49_detail.append("Briefings count not data-derived")
    _yrs49 = [e["year"] for e in _ai_data49]
    if f"{min(_yrs49)}–{max(_yrs49)}" not in _ai49t:
        r49_detail.append("Briefings year range not derived")
    if f"<b>{len(model['theorems'])}</b> Established theorems linked" \
            not in _learn49t:
        r49_detail.append("Learn Established count not derived")
    # No Banzai / observatory chrome in either masthead.
    for _name49, _txt49 in (("Briefings", _ai49t),
                            ("Learn", _learn49t)):
        _mast49 = _txt49[:_txt49.find("mono-ledger") + 400]
        if "banzai" in _mast49.lower():
            r49_detail.append(f"Banzai in {_name49} masthead")
        if "observatory" in _txt49.lower():
            r49_detail.append(f"observatory remnant in {_name49}")
    for _frag49, _why49 in (
            ('#view-ai .ai-card{border:0;border-top:1px solid',
             "Briefings hairline CSS"),
            ('#view-learn h3.block{border-bottom:1px solid',
             "Learn hairline CSS"),
            ('#view-ai h2.section,#view-learn h2.block'
             '{font-family:var(--serif)}', "serif titles CSS")):
        if _frag49 not in html_shipped:
            r49_detail.append(f"{_why49} absent")
    # Tier 2 figures: exact registry set + spot exact values.
    _tier2 = {"ivt", "rolle", "mvt", "squeeze", "evt",
              "fundamental-theorem-of-calculus",
              "bolzano-weierstrass", "completeness",
              "archimedean", "harmonic", "basel-problem"}
    _figm49 = None  # v42: FIGURES is a lazy asset
    try:
        _figs49 = json.loads((_html_dir / "assets"
                               / "figures-v45.json")
                              .read_text(encoding="utf-8"))
    except (OSError, ValueError):
        _figs49 = []
    _have49 = {f["theorem_legacy_id"] for f in _figs49}
    if not _tier2 <= _have49:
        r49_detail.append(f"Tier 2 figures missing {_tier2 - _have49}")
    if len(_figs49) != len(_have49):
        r49_detail.append("figure registry has duplicate ids")
    _cap49 = {f["theorem_legacy_id"]: f.get("caption", "")
              for f in _figs49}
    for _tid49, _val49 in (("ivt", "√2 ≈ 1.414"),
                           ("rolle", "c = 1"),
                           ("mvt", "secant slope is"),
                           ("evt", "M = 2"),
                           ("fundamental-theorem-of-calculus",
                            "F(2) − F(0) = 4"),
                           ("archimedean", "7 × ½ = 3.5 > 3"),
                           ("harmonic", "761/280"),
                           ("basel-problem", "π²/6 ≈ 1.6449")):
        if _val49 not in _cap49.get(_tid49, ""):
            r49_detail.append(f"{_tid49} exact value absent")
    check("R49 Monograph Phase 3 + Tier 2 figures (v32)",
          not r49_detail,
          "; ".join(r49_detail[:6]) if r49_detail else
          "Briefings/Learn mastheads + derived ledgers; "
          "hairline/serif CSS; no Banzai/observatory chrome; "
          "11 Tier 2 exact figures, registry "
          f"{len(_figs49)} unique")


    # --- R50: v34 Lab45 + Established51 (Weil) + Study Sheet ---
    r50_detail = []
    _lab50 = json.loads((_HERE / "research-preprints.json")
                        .read_text(encoding="utf-8"))["items"]
    if len(_lab50) != 123:
        r50_detail.append(f"Lab count {len(_lab50)} != 123")
    _lab_ids50 = [i["id"] for i in _lab50]
    for _rid in ("RL-040", "RL-041", "RL-042", "RL-043", "RL-044", "RL-045"):
        if _rid not in _lab_ids50:
            r50_detail.append(f"{_rid} missing")
        if _rid not in html:
            r50_detail.append(f"{_rid} absent from island-expanded HTML")
    if any(i["verification"]["human_refereed"] for i in _lab50):
        r50_detail.append("Lab item claims human refereeing")
    _rl038 = next((i for i in _lab50 if i["id"] == "RL-038"), {})
    if "√(2/3)" not in _rl038.get("statement", ""):
        r50_detail.append("RL-038 sqrt(2/3) fix absent")
    if len(model["theorems"]) != 99:
        r50_detail.append(f"Established {len(model["theorems"])} != 99")
    _legacy50 = {t["legacy_id"] for t in model["theorems"]}
    for _lid in ("quadratic-reciprocity", "sum-two-squares",
                 "four-squares", "flt-four", "taylor-remainder",
                 "exp-limit", "heine-cantor", "banach-fixed-point",
                 "weil-conjectures"):
        if _lid not in _legacy50:
            r50_detail.append(f"{_lid} missing")
    _figm50 = None  # v42: FIGURES is a lazy asset
    try:
        _figs50 = json.loads((_html_dir / "assets"
                               / "figures-v45.json")
                              .read_text(encoding="utf-8"))
    except (OSError, ValueError):
        _figs50 = []
    if len(_figs50) != 99 or len({f["theorem_legacy_id"]
                                  for f in _figs50}) != 99:
        r50_detail.append(f"figure registry {len(_figs50)} != 99 unique")
    if {f["theorem_legacy_id"] for f in _figs50} != _legacy50:
        r50_detail.append("figures do not cover exactly the 99 theorems")
    if any(f["theorem_legacy_id"].startswith("RL-")
           for f in _figs50):
        r50_detail.append("Lab record leaked into figures registry")
    for _i50 in _lab50:
        if _i50["id"] in ("RL-040", "RL-041", "RL-042",
                          "RL-043", "RL-044", "RL-045") and \
                _i50["verification"].get("lean_bundle") != "none":
            r50_detail.append(
                f"{_i50['id']} lean_bundle flipped from none")
    for _f50 in _figs50:
        if re.search(r"\d\s*·\s*\d", _f50.get("svg", "")):
            r50_detail.append(
                f"{_f50['theorem_legacy_id']} SVG middle dot "
                "between digits (reads as decimal)")
            break
    for _frag50, _why50 in (
            ("--ink:#111827", "print ink value"),
            ("body{background:#fff;color:#111827}", "print body value"),
            ("details::details-content{content-visibility:visible}",
             "print details expansion"),
            ('a[href^="http"]::after{content:" (" attr(href) ")"',
             "print URL content"),
            ("[data-print]{display:none}",
             "print control hidden in print"),
            ("beforeprint", "print JS beforeprint"),
            ("afterprint", "print JS afterprint"),
            ("details:not([open])", "print JS selector"),
            ("#F4EFE6", "bone shell bg"),
            ("--stage-bg:#101216", "dark plate stage"),
            ("--code-bg:#101216", "dark plate code"),
            ("#EDE8DF", "plate ink ivory"),
            ("#B52A1C", "vermilion seal"),
            ('cyan: "#4CC9D6"', "plate canvas accent"),
            ("rgba(76,201,214,0.20)", "rain alpha light glyph"),
            ("rgba(76,201,214,0.32)", "rain alpha light head"),
            ("rgba(76,201,214,0.11)", "rain alpha dark glyph"),
            ("rgba(76,201,214,0.22)", "rain alpha dark head"),
            ("Study Sheet / Print", "study sheet control"),
            ("Copy Study Sheet", "study sheet copy"),
            ("data-study-copy", "study copy hook"),
            ('aria-live="polite"', "study aria-live"),
            ("Embedded view blocks automatic print dialogs — "
             "use your browser's Print menu (Ctrl+P / Cmd+P) "
             "or Copy Study Sheet above.",
             "iframe print guidance verbatim"),
            ("window.self === window.top",
             "standalone print guard"),
            (':root[data-theme="light"]',
             "print light cascade selector"),
            ("the Betti-number comparison is not part of "
             "this formal statement", "Weil Betti exclusion"),
            ("enable_nanoda: false", "Weil nanoda caveat"),
            ("a full Comparator run has not completed yet",
             "Weil formalization.yaml caveat"),
            ("is the historical name of proved theorems "
             "(Dwork 1960",
             "Weil historical-name honesty"),
            ("d = 1 example: E/F_5, y^2 = x^3 + x",
             "Weil figure caption example"),
            ("Betti comparison excluded from formal statement",
             "Weil figure caption Betti"),
            ('"weil conjectures": "weil-conjectures"',
             "Weil synonym"),
            ('"deligne": "weil-conjectures"',
             "Deligne synonym")):
        # Weil caveats live in lazy detail fields
        # (aiDetail/formal.certification/layers notes), so
        # they are absent from the slim shell by design;
        # pin them in the detail-merged expansion (`html`).
        _hay50 = (json.dumps(_figs50, ensure_ascii=False)
                  if _why50.startswith("Weil figure caption")
                  else html if _why50 in (
                      "Weil nanoda caveat",
                      "Weil formalization.yaml caveat")
                  else html_shipped)
        if _frag50 not in _hay50:
            r50_detail.append(f"{_why50} absent ({_frag50})")
    _print50 = re.search(r"@media print\{(.*?)\n\}", html_shipped, re.S)
    if not _print50 or "--ink:#111827" not in _print50.group(1):
        r50_detail.append("print ink value absent inside @media print")
    _print_blocks50 = re.findall(r"@media print\{.*?\n\}",
                                 html_shipped, re.S)
    if not any(':root[data-theme="light"]' in _b50
               and "--ink:#111827" in _b50
               for _b50 in _print_blocks50):
        r50_detail.append(
            "light-mode @media print cascade absent "
            "(:root[data-theme=light] + ink)")
    _prints50 = [mm.start() for mm in
                 re.finditer(r"window\.print\(\)", html_shipped)]
    for _pp50 in _prints50:
        if "window.self === window.top" not in \
                html_shipped[max(0, _pp50 - 160):_pp50]:
            r50_detail.append(
                "bare window.print() without "
                "window.self === window.top guard")
            break
    if not _prints50:
        r50_detail.append("guarded window.print() absent")
    if "radial-gradient(700px 380px at 55% 40%,var(--cyan-faint)" in html_shipped:
        r50_detail.append("cyan-faint graph glow still present")
    _cap50 = {f["theorem_legacy_id"]: f.get("caption", "")
              for f in _figs50}
    for _tid50, _val50 in (("sum", "55"), ("fta", "2³ × 3² × 5"),
                           ("bezout", "−30 + 36 = 6"),
                           ("fermat", "2⁶ ≡ 1"), ("angle-sum", "180°"),
                           ("binomial", "243"), ("am-gm", "6.5 ≥ 6"),
                           ("crt", "x = 23"), ("euler", "φ(9) = 6"),
                           ("division-algorithm", "47 = 5 × 9 + 2"),
                           ("quadratic-reciprocity", "product +1"),
                           ("flt-four", "n = 4"),
                           ("banach-fixed-point", "fixed point 2"),
                           ("weil-conjectures", "#E(F₅) = 4"),
                           ("weil-conjectures", "P₁(t) = 1 − 2t + 5t²")):
        if _val50 not in _cap50.get(_tid50, ""):
            r50_detail.append(f"{_tid50} caption value {_val50} absent")
    check("R50 Lab123 Established99 Weil StudySheet print figures",
          not r50_detail,
          "; ".join(r50_detail[:6]) if r50_detail else
          "Lab 123 unrefereed + RL-038 fix; Established 99 "
          "(Weil, Betti excluded); figures 99/99; bone-shell/"
          "plate palette + rain alphas; print exact values + light "
          "cascade; Study Sheet guarded print")


    # --- R51: v35 lossless duplicate-string interning +
    # v45 slim shell/detail gate ---
    # Interning now runs over inline-only PROOFS (detail
    # fields moved to the lazy asset), so the old 100,000B
    # interning-saving floor is obsolete: the table
    # legitimately collapses to ~1 string. It is replaced,
    # not weakened, by a slimming gate an order stronger:
    # shell <= 1,000,000B (v44 shell was ~2.03MB), detail
    # asset present at 1.0-1.9MB, and >= 1,000,000B of
    # merged PROOFS moved out of the shipped block.
    # Interning integrity (table/refs/expansion/decoder)
    # is still pinned below, with bounded overhead.
    r51_detail = []
    _shell51 = len(html_shipped.encode("utf-8"))
    try:
        _detail_bytes51 = len((_html_dir / "assets"
            / "established-detail-v45.json").read_bytes())
    except OSError:
        _detail_bytes51 = 0
    _merged51 = len(json.dumps(
        proofs, ensure_ascii=False,
        separators=(",", ":")).encode("utf-8"))
    _slim_saving51 = 0
    _ispan51 = extract_js_span(html_shipped, "INTERNED_STRINGS")
    _pspan51 = extract_js_span(html_shipped, "PROOFS")
    _saving51 = 0
    _refs51 = 0
    if not _ispan51 or not _pspan51:
        r51_detail.append("INTERNED_STRINGS/PROOFS span absent")
    else:
        _table51, _proofs51 = _ispan51[2], _pspan51[2]
        if not isinstance(_table51, list) or not _table51:
            r51_detail.append("intern table empty/not a list")
            _table51 = []
        if len(set(_table51)) != len(_table51):
            r51_detail.append("intern table has duplicate entries")
        if any(not isinstance(_x, str)
               or len(_x.encode("utf-8")) < 60
               or _x.startswith("\x01") for _x in _table51):
            r51_detail.append("intern table entry <60B/sentinel")
        _ref_counts51 = [0] * len(_table51)
        def _count_refs51(x):
            global _refs51
            if isinstance(x, str):
                if x.startswith("\x01"):
                    _refs51 += 1
                    try:
                        _i = int(x[1:])
                    except ValueError:
                        r51_detail.append(f"bad intern ref {x!r}")
                        return
                    if 0 <= _i < len(_table51):
                        _ref_counts51[_i] += 1
                    else:
                        r51_detail.append(
                            f"intern ref out of range {x!r}")
            elif isinstance(x, list):
                for _y in x:
                    _count_refs51(_y)
            elif isinstance(x, dict):
                for _y in x.values():
                    _count_refs51(_y)
        _count_refs51(_proofs51)
        if _ref_counts51 and min(_ref_counts51) < 2:
            r51_detail.append(
                "intern table entry referenced <2 times")
        try:
            _expanded51 = expand_interned(_table51, _proofs51)
        except (ValueError, TypeError) as _e51:
            _expanded51 = None
            r51_detail.append(f"expansion failed: {_e51}")
        if _expanded51 is not None:
            if len(_expanded51) != len(model["theorems"]):
                r51_detail.append("expanded PROOFS count changed")
            def _has_sentinel51(x):
                if isinstance(x, str):
                    return x.startswith("\x01")
                if isinstance(x, list):
                    return any(_has_sentinel51(_y) for _y in x)
                if isinstance(x, dict):
                    return any(_has_sentinel51(_y)
                               for _y in x.values())
                return False
            if _has_sentinel51(_expanded51):
                r51_detail.append("sentinel survives expansion")
            _uninterned51 = len(json.dumps(
                _expanded51, ensure_ascii=False,
                separators=(",", ":")).encode("utf-8"))
            _end51 = html_shipped.find(
                "/* INTERNED-STRINGS-END */", _pspan51[1])
            _shipped_block51 = (
                len(html_shipped[_ispan51[0]:_end51].encode(
                    "utf-8")) if _end51 != -1 else 0)
            _saving51 = _uninterned51 - _shipped_block51
            _slim_saving51 = _merged51 - _shipped_block51
            if _saving51 < -5000:
                r51_detail.append(
                    f"interning overhead {-_saving51}B > "
                    "5,000B bound (inline interning must "
                    "stay near-lossless, not bloat the shell)")
            if _shell51 > 1000000:
                r51_detail.append(
                    f"slim shell {_shell51}B > 1,000,000B "
                    "v45 cap (detail must stay lazy)")
            if not 1000000 <= _detail_bytes51 <= 1900000:
                r51_detail.append(
                    f"detail asset {_detail_bytes51}B outside "
                    "1,000,000-1,900,000B (missing/truncated "
                    "or bloated established-detail-v45)")
            if _slim_saving51 < 1000000:
                r51_detail.append(
                    f"slim saving {_slim_saving51}B < "
                    "1,000,000B floor (merged PROOFS minus "
                    "shipped inline block; lazy split lost)")
        for _frag51 in ("INTERNED-STRINGS-BEGIN",
                        "interned string ref out of range",
                        "ex(PROOFS);", "INTERNED-STRINGS-END"):
            if _frag51 not in html_shipped:
                r51_detail.append(f"decoder fragment absent {_frag51}")
        if _ispan51[0] > _pspan51[0]:
            r51_detail.append("intern table after PROOFS")
    check("R51 v35 lossless string interning + "
          "v45 slim shell/detail gate",
          not r51_detail,
          "; ".join(r51_detail[:6]) if r51_detail else
          f"table {len(_table51)} strings, {_refs51} refs, "
          f"interning saving {_saving51}B (bounded overhead); "
          f"slim shell {_shell51}B <= 1,000,000B, detail "
          f"asset {_detail_bytes51}B, slim saving "
          f"{_slim_saving51}B >= 1,000,000B; expansion "
          "sentinel-free, counts unchanged")

    # --- R52: v40 Lab SVG bounds + Lean pins (Gemini B1/B3) ---
    r52_detail = []
    try:
        _lab52 = json.loads((_HERE / "research-preprints.json").read_text(encoding="utf-8"))
        _by52 = {i["id"]: i for i in _lab52["items"]}
        if len(_lab52["items"]) != 123:
            r52_detail.append("Lab count != 123")
        for _it52b in _lab52["items"]:
            _svg52b=(_it52b.get("figure") or {}).get("svg","")
            if re.search(r"\d\s*·\s*\d", _svg52b):
                r52_detail.append(f"{_it52b['id']} SVG middle-dot multiplication")
        for _rid52 in [f"RL-{n:03d}" for n in range(50, 124)]:
            _svg52 = (_by52.get(_rid52, {}).get("figure") or {}).get("svg", "")
            if not _svg52.startswith('<svg viewBox="0 0 340 200"'):
                r52_detail.append(f"{_rid52} svg missing/viewBox")
                continue
            for _attr52, _lim52 in (("x", 340), ("cx", 340), ("x1", 340), ("x2", 340),
                                    ("y", 200), ("cy", 200), ("y1", 200), ("y2", 200)):
                for _m52 in re.finditer(rf'\b{_attr52}="(-?\d+(?:\.\d+)?)"', _svg52):
                    if not 0 <= float(_m52.group(1)) <= _lim52:
                        r52_detail.append(f"{_rid52} {_attr52}={_m52.group(1)} out of bounds")
            for _pts52 in re.findall(r'points="([^"]+)"', _svg52):
                for _pair52 in _pts52.split():
                    _px52, _py52 = _pair52.split(",")
                    if not (0 <= float(_px52) <= 340 and 0 <= float(_py52) <= 200):
                        r52_detail.append(f"{_rid52} point {_pair52} out of bounds")
        if "682,988" not in _by52["RL-052"]["figure"]["svg"]:
            r52_detail.append("EMO-3 max label absent")
        if ">no<" not in _by52["RL-054"]["figure"]["svg"] or "2^{o(N/log N)}" not in _by52["RL-054"]["figure"]["svg"]:
            r52_detail.append("EMO-5 no-bound label absent")
        if ">ACC<" not in _by52["RL-055"]["figure"]["svg"] or ">cell 0<" not in _by52["RL-055"]["figure"]["svg"]:
            r52_detail.append("EMO-6 ACC cell label absent")
        for _rid52 in [f"RL-0{n}" for n in range(50, 56)]:
            _ld52 = _by52[_rid52]["verification"]["lean_details"]
            for _f52 in ("EMO_Completion_Cores.lean SHA-256 4f3d15171e2071da23771f2ebca629f173b9db4b29eaa65cffbbd20966bedc87",
                         "EMO_Tables_Data.lean SHA-256", "EMO_Tables_Codes.lean SHA-256",
                         "EMO_Tables_Bridge_MSat.lean SHA-256", "EMO_Tables_Connect.lean SHA-256"):
                if _f52 not in _ld52:
                    r52_detail.append(f"{_rid52} Lean pin absent {_f52[:28]}")
        if "EMO_Stage1_and_CA.lean SHA-256 9dc9fdc50077f8f43eaefb017b97054366b4a14233a1e0d7ebe3505d9455e254" not in _by52["RL-053"]["verification"]["lean_details"]:
            r52_detail.append("RL-053 Stage1 SHA absent")
    except Exception as _e52:
        r52_detail.append(f"R52 error {_e52}")
    for _rid52 in [f"RL-{n:03d}" for n in range(60, 124)]:
        _it52 = _by52.get(_rid52, {})
        if (_it52.get("verification") or {}).get(
                "lean_bundle") != "none":
            r52_detail.append(f"{_rid52} lean_bundle != none")
        if (_it52.get("verification") or {}).get(
                "human_refereed"):
            r52_detail.append(f"{_rid52} claims human refereeing")
    check("R52 Lab SVG bounds + Lean pins (v45 RL-060..123)",
          not r52_detail,
          "; ".join(r52_detail[:6]) if r52_detail else
          "RL-050..123 SVG coords in viewBox; EMO-3/5/6 labels; table-layer Lean SHA pins; RL-060..123 hand-proof only")


    # --- R53: Tier I Mathlib Index (v41, Gemini IB1-5 + BF-2..BF-5) ---
    r53_detail = []
    _KINDS53={"theorem","lemma","def","instance","structure","class","abbrev"}
    _KEYS53={"name","kind","module","file","line","license_spdx","copyright_header","authors_header","tier","audited"}
    _REV53="fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
    def _r53(asset, shell, man=None, nots=""):
        errs=[]
        if asset.get("tier")!="I": errs.append("tier!=I")
        if "Not audited by MATHNET" not in asset.get("label",""): errs.append("label")
        if asset.get("mathlib_rev")!=_REV53: errs.append("rev")
        if asset.get("excluded_from_established_counts") is not True: errs.append("asset segregation")
        if asset.get("count")!=5000 or len(asset.get("entries",[]))!=5000: errs.append("count")
        keys=set()
        for e in asset.get("entries",[]):
            if set(e)!=_KEYS53: errs.append(f"{e.get('name')} keys {sorted(set(e)^_KEYS53)}"); continue
            if e["kind"] not in _KINDS53: errs.append(f"{e['name']} kind")
            if not isinstance(e["line"],int) or e["line"]<1: errs.append(f"{e['name']} line")
            if e["license_spdx"]!="Apache-2.0": errs.append(f"{e['name']} licence")
            if not e["copyright_header"].startswith("Copyright"): errs.append(f"{e['name']} copyright")
            if e["audited"] is not False or e["tier"]!="I": errs.append(f"{e['name']} flags")
            if e["module"]!=e["file"][:-5].replace("/","."): errs.append(f"{e['name']} module/file")
            src=f"https://github.com/leanprover-community/mathlib4/blob/{_REV53}/{e['file']}#L{e['line']}"
            doc="https://leanprover-community.github.io/mathlib4_docs/"+e["module"].replace(".","/")+".html#"+e["name"]
            if not src.startswith("https://") or _REV53 not in src or "/Mathlib/" not in src: errs.append(f"{e['name']} src url")
            if not doc.startswith("https://") or ".html#" not in doc: errs.append(f"{e['name']} doc url")
            keys.add((e["name"],e["module"],e["line"]))
            if e["name"].startswith("_root_."): errs.append(f"{e['name']} _root_ not stripped")
        if len(keys)!=5000: errs.append("duplicate keys")
        # fully-qualified names: bare short names collide and doc anchors
        # miss (e.g. #multinomial); pinned examples must be qualified
        _names53={e["name"] for e in asset.get("entries",[])}
        for _fq53 in ("Nat.multinomial","Finsupp.multinomial","List.multinomial"):
            if _fq53 not in _names53: errs.append(f"missing fq {_fq53}")
        if "multinomial" in _names53: errs.append("bare multinomial")
        for need in ('id="view-bridge"',"assets/mathlib-bridge-v45.json.gz","DecompressionStream",
                     'data-view="bridge"',"Not audited by MATHNET","excluded from Established counts",
                     "Tier I","assets/third-party-notices-v45.txt","assets/mathlib-bridge-v45.manifest.json",
                     "Nominate for MATHNET full bar","View in Lean (pinned source)","documentation (online)",
                     _REV53,"99","123"):
            if need not in shell: errs.append(f"shell missing {need}")
        # segregation: Tier-I count never in Established hero/status text
        if "5099" in shell or "5,099" in shell: errs.append("count segregation leak")
        # 0 boot fetch: bridge fetch only inside load(), no preload/prefetch of bridge asset
        if any("mathlib-bridge" in t for t in re.findall(r'<link[^>]*rel="(?:preload|prefetch)"[^>]*>', shell)): errs.append("bridge preload")
        if shell.count("mathlib-bridge-v45.json")>3: errs.append("bridge fetch sites")
        # R2 quarantine scan on bridge/notices/shell bridge section
        blob=json.dumps(asset)+nots
        for bad in ("8.7","NQE",'"proof_body"','"docstring"'):
            if bad in blob: errs.append(f"quarantine {bad}")
        if man is not None:
            if man.get("raw_bytes")!=len(json.dumps(asset,separators=(",",":")).encode()): errs.append("manifest raw")
            if man.get("license_allowlist")!=["Apache-2.0"]: errs.append("allowlist")
            if "fully-qualified" not in man.get("name_semantics",""): errs.append("manifest name semantics")
            if man.get("excluded_from_established_counts") is not True: errs.append("manifest segregation")
            if not man.get("files_included") or man.get("per_file_licence_verified")!=len(man["files_included"]): errs.append("manifest files")
        for need in ("Apache License","Version 2.0","Apache-2.0 only","CC-BY-NC-SA-4.0",
                     "CC-BY-SA-3.0-US","Joyce ed. check","Modification notice","not audited by MATHNET",
                     "END OF TERMS AND CONDITIONS","How to apply the Apache License"):
            if need not in nots: errs.append(f"notices missing {need}")
        return errs
    try:
        import gzip as _gz53, copy as _cp53
        _raw53=(_HERE/"assets"/"mathlib-bridge-v45.json").read_bytes()
        _man53=json.loads((_HERE/"assets"/"mathlib-bridge-v45.manifest.json").read_text())
        _gzpath53=_HERE/"assets"/"mathlib-bridge-v45.json.gz"
        if not _gzpath53.exists():
            # Binary .gz cannot travel through the UTF-8 snapshot push;
            # materialise it deterministically (gzip level 9, mtime 0,
            # as build_bridge_v41.py) and verify against the manifest
            # pin before writing. HTML/marker identity unchanged.
            _gen53=_gz53.compress(_raw53,9,mtime=0)
            if _hashlib19.sha256(_gen53).hexdigest()!=_man53.get("gzip_sha256"):
                r53_detail.append("gz materialise sha")
            else:
                _gzpath53.write_bytes(_gen53)
        _gzraw53=_gzpath53.read_bytes()
        _asset53=json.loads(_raw53)
        _not53=(_HERE/"assets"/"third-party-notices-v45.txt").read_text()
        r53_detail+=_r53(_asset53,html,_man53,_not53)[:6]
        if _man53.get("sha256")!=_hashlib19.sha256(_raw53).hexdigest(): r53_detail.append("manifest sha")
        if _man53.get("gzip_bytes")!=len(_gzraw53) or _man53.get("raw_bytes")!=len(_raw53): r53_detail.append("manifest sizes")
        if _gz53.decompress(_gzraw53)!=_raw53: r53_detail.append("gz roundtrip")
        if len(_gzraw53)>250000: r53_detail.append("gzip >250KB G2")
        if _man53.get("mathlib_license_sha256") not in _not53: r53_detail.append("LICENSE sha in notices")
        # no entry name+module pair inlined in shell (all-entry check, sampled pairs exact)
        _bsec53=html[html.index('id="view-bridge"'):html.index("<footer>",html.index('id="view-bridge"'))]
        _codes53=set(re.findall(r"<code>([^<]{1,80})</code>",_bsec53))
        _inlined53=sum(1 for e in _asset53["entries"] if e["name"] in _codes53)
        if _inlined53: r53_detail.append(f"entries inlined {_inlined53}")
        # BF-3b/BF-4b: execute shipped _bridge_js load() in Node DOM stub,
        # gz DecompressionStream path + double-decomp plain-JSON fallback.
        import subprocess as _sp53, tempfile as _tf53, os as _os53
        _scripts53=[s for s in re.findall(r"<script>(.*?)</script>",html,re.S) if "bridge-q" in s]
        if len(_scripts53)!=1: r53_detail.append(f"bridge script count {len(_scripts53)}")
        else:
            _stub53=r'''
const fs=require("fs");const mode=process.argv[2],dir=process.argv[3];
const els={"bridge-q":{disabled:true,value:""},"bridge-list":{innerHTML:""},"bridge-status":{textContent:""}};
global.document={readyState:"complete",getElementById:id=>els[id],addEventListener:()=>{}};
global.window={addEventListener:()=>{}};global.location={hash:"#view=bridge"};
const gz=fs.readFileSync(dir+"/mathlib-bridge-v45.json.gz"),plain=fs.readFileSync(dir+"/mathlib-bridge-v45.json");
global.fetch=u=>{if(u.endsWith(".gz")){const b=(mode==="gz")?gz:plain;
 return Promise.resolve({ok:true,body:new ReadableStream({start(c){c.enqueue(new Uint8Array(b));c.close();}})});}
 return Promise.resolve({ok:true,json:()=>Promise.resolve(JSON.parse(plain.toString()))});};
eval(fs.readFileSync(dir+"/bridge-shipped.js","utf8"));
setTimeout(()=>{const q=els["bridge-q"],li=(els["bridge-list"].innerHTML.match(/<li>/g)||[]).length;
 const m=els["bridge-status"].textContent.match(/^20 shown of (\d+) matches \(5000 indexed\),/);
 const ok=q.disabled===false&&q.value==="prime"&&li===20&&m&&+m[1]>20&&!els["bridge-status"].textContent.includes("could not load");
 console.log("BRIDGE-EXEC",mode,"disabled="+q.disabled,"value="+q.value,"items="+li,"status="+JSON.stringify(els["bridge-status"].textContent),ok?"OK":"FAIL");
 process.exit(ok?0:1);},1500);
'''
            with _tf53.TemporaryDirectory() as _td53:
                _p53=Path(_td53); (_p53/"bridge-shipped.js").write_text(_scripts53[0])
                (_p53/"stub.js").write_text(_stub53)
                for _f53 in ("mathlib-bridge-v45.json","mathlib-bridge-v45.json.gz"):
                    (_p53/_f53).write_bytes((_HERE/"assets"/_f53).read_bytes())
                for _mode53 in ("gz","fallback"):
                    _r53x=_sp53.run(["node",str(_p53/"stub.js"),_mode53,str(_p53)],
                                     capture_output=True,text=True,timeout=30)
                    print("   ",_r53x.stdout.strip() or _r53x.stderr.strip()[:200])
                    if _r53x.returncode!=0: r53_detail.append(f"bridge exec {_mode53} rc={_r53x.returncode}")
        _cases=[]
        def _mut(fn):
            b=_cp53.deepcopy(_asset53); fn(b); _cases.append(b)
        _mut(lambda b: b["entries"][0].update(audited=True))
        _mut(lambda b: b.update(label="Established"))
        _mut(lambda b: b["entries"][0].update(license_spdx="CC-BY-SA-4.0"))
        _mut(lambda b: b.update(count=999999))
        _mut(lambda b: b["entries"].__setitem__(1,dict(b["entries"][0])))
        _mut(lambda b: b["entries"][0].update(proof_body="x"))
        _mut(lambda b: b["entries"][0].update(kind="axiom"))
        _mut(lambda b: b["entries"][0].update(line=0))
        _mut(lambda b: b["entries"][0].update(copyright_header=""))
        _mut(lambda b: b.update(excluded_from_established_counts=False))
        _mut(lambda b: b["entries"][0].update(module="Mathlib.Evil"))
        _mut(lambda b: [e.update(name="multinomial") for e in b["entries"] if e["name"]=="Nat.multinomial"])
        _caught=sum(1 for c in _cases if _r53(c,html,_man53,_not53))
        if _r53(_asset53,html.replace("excluded from Established counts","counted"),_man53,_not53): _caught+=1
        if _caught!=13: r53_detail.append(f"sabotage {_caught}/13")
    except Exception as _e53:
        r53_detail.append(f"R53 error {_e53}")
    # --- R54: v45a Established slimming (inline/lazy split) ---
    r54_detail = []
    _lazy54 = {"evidence", "logical", "historical",
               "alternatives", "routes", "proofSteps", "mistakes",
               "aiDetail", "buildsOn", "usedBy", "gateReason",
               "levels", "compCheck", "vrfHistory", "sources",
               "widget", "formalAlt"}
    _inline54 = {"id", "mnId", "title", "proofCount", "field",
                 "discipline", "level", "statement", "plain",
                 "technique", "source", "author", "when", "badges",
                 "badgeLabels", "checkTag", "techniqueBucket",
                 "foundationalDepth", "strength", "depth", "gate",
                 "humanReview", "publicLabel", "statusLine",
                 "formal", "layers"}
    _pspan54 = extract_js_span(html_shipped, "PROOFS")
    _ship54 = _pspan54[2] if _pspan54 else None
    _ispan54 = extract_js_span(html_shipped, "INTERNED_STRINGS")
    if _ispan54 and isinstance(_ship54, list):
        _ship54 = expand_interned(_ispan54[2], _ship54)
    if not isinstance(_ship54, list) or len(_ship54) != 99:
        r54_detail.append("shipped inline PROOFS != 99")
    else:
        for _p54 in _ship54:
            if set(_p54) != _inline54:
                r54_detail.append(
                    f"{_p54.get('id')}: inline keys "
                    f"{sorted(set(_p54) ^ _inline54)}")
                break
            if set((_p54.get("formal") or {})) != {
                    "basis", "axioms", "declaration"}:
                r54_detail.append(f"{_p54.get('id')}: formal split")
                break
            if any(set(_lv54) != {"status"} for _lv54 in
                   (_p54.get("layers") or {}).values()):
                r54_detail.append(f"{_p54.get('id')}: layers split")
                break
    _a54 = _est_detail_asset
    if not isinstance(_a54, dict) or _a54.get("version") != \
            "v45a-established-detail-1" or _a54.get("count") != 99:
        r54_detail.append("detail asset version/count != v45a/99")
    elif isinstance(_ship54, list):
        if set(_a54.get("detail") or {}) != {
                _p54["id"] for _p54 in _ship54}:
            r54_detail.append("detail asset ids != inline ids")
        for _id54, _d54 in (_a54.get("detail") or {}).items():
            if not set(_d54) <= _lazy54 | {"formal", "layers"}:
                r54_detail.append(f"{_id54}: lazy keys leak inline")
                break
    for _frag54 in ("function ensureEstablishedDetail(){",
                    "assets/established-detail-v45.json",
                    "__estDetailLoaded",
                    "function renderDetailNow(id, origin, level) {",
                    "function renderInspectorNow(p) {",
                    "queryNeedsEstablishedDetail"):
        if html_shipped.count(_frag54) < 1:
            r54_detail.append(f"loader/gate fragment absent {_frag54}")
    if any("established-detail" in _t54 for _t54 in re.findall(
            r'<link[^>]*rel="(?:preload|prefetch)"[^>]*>',
            html_shipped)):
        r54_detail.append("detail asset preloaded (boot fetch)")
    check("R54 v45a Established slimming (99 inline + lazy asset, gated)",
          not r54_detail,
          "; ".join(r54_detail[:6]) if r54_detail else
          "inline keys exact, formal/layers split exact, asset "
          "v45a-established-detail-1 count 99 ids match, loader + "
          "3 gates present, no preload")

    check("R53 Tier I Mathlib Index (5000, Apache-only, lazy gz, segregated, sabotage 13/13)",
          not r53_detail, "; ".join(r53_detail[:6]) if r53_detail else
          "5000 entries exact-keys audited=false tier=I Apache-2.0 copyright headers, manifest sha/sizes/files, gz roundtrip<=250KB, notices full Apache+Perseus+Joyce+4(b), sabotage 13/13")

except Exception as exc:  # the suite fails with a named check, never crashes
    import traceback as _tb
    check("suite_error", False,
          f"{type(exc).__name__}: {exc} :: "
          + " | ".join(_tb.format_exc().splitlines()[-4:]))

print()
if fails:
    print(f"RESULT: {len(fails)} FAILING CHECK(S): {fails}")
    sys.exit(1)
print("RESULT: ALL CHECKS PASS")

#!/usr/bin/env python3
"""MATHNET rendered-page test suite — MN-BL-02 (Cycle 3, Step 3a).

Tests the HTML users actually see, not just the model data
(`test_model.py` T1–T8 covers the model). Run against a generated
prototype:

  python3 test_prototype.py [generated-prototype-v7.html] [mathnet-model-v1.json]

Exit 0 only if every check passes; exit 1 otherwise, with the failing
check named. No model file, prototype HTML or GitHub state is changed
by this script — it only reads them.

Checks (backlog MN-BL-02):
  R1  Exactly 4 theorems, with MN- IDs matching the model.
  R2  0 "NQE" / "Theorem 8.7" / "Jensen" strings in the page.
  R3  8 dependency edges, every endpoint resolving to a theorem
      (legacy id) or concept id; the theorem->theorem edge
      sqrt2 -> pythagoras is present; edge count matches the model.
  R4  Evidence "tables" have 5 rows per proof: each PROOFS entry's
      evidence array is exactly the 5 dimension labels, values in
      {present, absent, unknown}, and the values match the model
      main proof's evidence for that theorem.
  R5  Back-nav + scroll-restoration code present (detailOrigin,
      openDetail(id, origin), dynamic back label, showView
      (detailOrigin), detailReturnScroll / detailReturnLevel /
      backFromDetail).
  R6  Wrapping CSS present: `.term pre` wraps (white-space:pre-wrap,
      overflow-wrap:anywhere, word-break:break-word) and
      `td.note` wraps (overflow-wrap:anywhere, word-break:break-word).
  R7  Footer model counts match the model (theorems, proof records,
      dependency edges + theorem->theorem count, formal proofs,
      verification runs).
  R8  LEVELS and POS contain all 4 theorem legacy ids; no duplicate
      MN- IDs or proof ids in PROOFS.
"""
import json
import re
import sys

HTML = sys.argv[1] if len(sys.argv) > 1 else "generated-prototype-v7.html"
MODEL = sys.argv[2] if len(sys.argv) > 2 else "mathnet-model-v1.json"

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
    """Return the parsed JSON value of `var NAME = [...];` in the HTML."""
    m = re.search(r"var " + re.escape(var) + r" = (\[.*?\]|\{.*?\});",
                  html, re.S)
    if not m:
        return None
    return json.loads(m.group(1))


print(f"MATHNET rendered-page test suite — MN-BL-02 (Cycle 3)")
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
concept_ids = {c["id"] for c in concepts}

# --- R1: exactly 4 theorems, MN- IDs match the model ---
mn_ids = [p.get("mnId") for p in proofs]
check("R1 exactly 4 theorems with MN- IDs matching the model",
      len(proofs) == 4 and sorted(mn_ids) == sorted(model_thm_ids),
      f"{len(proofs)} proofs, mnIds={mn_ids}, model={model_thm_ids}")

# --- R2: forbidden strings absent ---
bad = {s: html.count(s) for s in ("NQE", "Theorem 8.7", "Jensen")}
check("R2 0 forbidden strings (NQE / Theorem 8.7 / Jensen)",
      all(v == 0 for v in bad.values()), f"counts={bad}")

# --- R3: edges resolve, count matches the model ---
tt_model = [d for d in model["dependencies"]
            if d["from_kind"] == "theorem" and d["to_kind"] == "theorem"]
unresolved = [(e[0], e[1]) for e in edges
              if len(e) < 2 or e[0] not in legacy_ids | concept_ids
              or e[1] not in legacy_ids | concept_ids]
tt_present = any(e[0] == "sqrt2" and e[1] == "pythagoras" for e in edges)
check("R3 8 edges, all endpoints resolve, count matches model",
      len(edges) == len(model["dependencies"]) == 8 and not unresolved,
      f"{len(edges)} edges in page, {len(model['dependencies'])} in model, "
      f"unresolved={unresolved}")
check("R3b theorem->theorem edge sqrt2 -> pythagoras present",
      tt_present and len(tt_model) == 1,
      f"model theorem->theorem edges={len(tt_model)}")

# --- R4: evidence 5 rows per proof, labels + values match the model ---
main_proof = {}
for t in model["theorems"]:
    main = next(p for p in model["proofs"]
                if p["theorem_id"] == t["id"] and p["route_class"] == "main")
    main_proof[t["id"]] = main
r4_ok = True
r4_detail = []
for p in proofs:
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
      r4_ok and len(proofs) == 4,
      "; ".join(r4_detail) if r4_detail else "4 proofs x 5 rows, values match model")

# --- R5: back-nav + scroll-restoration code present ---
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
check("R5 back-nav + scroll-restoration code present",
      not missing, f"missing={missing}" if missing else f"{len(needles)} needles present")

# --- R6: wrapping CSS present ---
term = re.search(r"\.term pre\{([^}]*)\}", html)
note = re.search(r"table\.evidence td\.note\{([^}]*)\}", html)
term_ok = bool(term) and all(s in term.group(1) for s in
                             ("white-space:pre-wrap", "overflow-wrap:anywhere",
                              "word-break:break-word"))
note_ok = bool(note) and all(s in note.group(1) for s in
                             ("overflow-wrap:anywhere", "word-break:break-word"))
check("R6 lean code-block wrapping CSS (.term pre)",
      term_ok, f"rule={'found' if term else 'MISSING'}")
check("R6b evidence-cell wrapping CSS (td.note)",
      note_ok, f"rule={'found' if note else 'MISSING'}")

# --- R7: footer model counts match the model ---
fm = re.search(
    r"Data model:.*?(\d+) theorems, (\d+) proof records, "
    r"(\d+) dependency edges \((\d+) theorem→theorem\), "
    r"(\d+) formal proofs, (\d+) verification runs\.", html)
expected = (len(model["theorems"]), len(model["proofs"]),
            len(model["dependencies"]), len(tt_model),
            len(model["formal_proofs"]), len(model["verification_runs"]))
check("R7 footer model counts match the model",
      bool(fm) and tuple(int(x) for x in fm.groups()) == expected,
      f"footer={fm.groups() if fm else 'NOT FOUND'} expected={expected}")

# --- R8: LEVELS + POS contain all legacy ids; no duplicate ids ---
levels_ok = all(f'"{lid}"' in html for lid in legacy_ids)
pos_ok = all(re.search(re.escape(lid) + r":\{x:", html) for lid in legacy_ids)
check("R8 LEVELS + POS contain all 4 theorem legacy ids",
      levels_ok and pos_ok,
      f"legacy ids={sorted(legacy_ids)}")
check("R8b no duplicate MN- IDs or proof ids",
      len(mn_ids) == len(set(mn_ids)) and
      len({p.get("id") for p in proofs}) == len(proofs),
      f"mnIds={mn_ids}")

print()
if fails:
    print(f"RESULT: {len(fails)} FAILING CHECK(S): {fails}")
    sys.exit(1)
print("RESULT: ALL CHECKS PASS")

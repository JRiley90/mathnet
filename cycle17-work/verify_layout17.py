#!/usr/bin/env python3
"""MATHNET Cycle 17 — verify the Wave 1 completion graph layout BEFORE
the model admissions land (the Lean admissions are blocked — see
cycle-17-log.md §9). Builds the would-be 10-theorem model in memory
(current model + the two staged theorems/deps at their planned
positions) and checks, with real PIL font metrics:
  (1) node labels inside the viewBox, no label-box overlap, no label
      on another node's circle (graph_geometry.check logic, with
      EDGE_POS + EDGE_LABEL read from build_prototype.py);
  (2) edge segments vs node circles (graph_geometry.edge_crossings);
  (3) edge-label boxes vs node label boxes AND node circles (the
      check graph_geometry.check does NOT cover).
Positions under test: angle-sum (105,210), geom-sum (740,185);
EDGE_POS (c-right, angle-sum) (0.5, 0, 25), (c-induct, geom-sum)
(0.5, -55, -10) — both read from build_prototype.py, so this tests
the real generator data. (geom-sum at (775,185) failed this check:
the c-induct->sum vertical passed through the node and its label
sat on the circle; (740,185) is the searched fix — see
cycle17-work/search_geom_layout.py.) Exit 0 only if all three are clean
(excluding the one known pre-existing residual: MN-DEP-000011
sqrt2->fta passes through the bezout circle, accepted in Cycle 16 —
the line is drawn before the nodes so the circle covers it, and its
label sits clear).
"""
import ast, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "cycle16-work"))
import graph_geometry as gg

bp = (HERE.parent / "model" / "build_prototype.py").read_text()
EDGE_POS = ast.literal_eval(re.search(r"EDGE_POS = (\{.*?\n\})", bp, re.S).group(1))
EDGE_LABEL = ast.literal_eval(re.search(r"EDGE_LABEL = (\{.*\})", bp).group(1))

m = json.loads((HERE.parent / "model" / "mathnet-model-v1.json").read_text())
# The would-be Cycle 17 model: + 2 theorems, + 2 dependencies.
m["theorems"] += [
    {"id": "MN-THM-000009", "legacy_id": "angle-sum",
     "title": "Sum of Angles of a Triangle", "field": "Geometry"},
    {"id": "MN-THM-000010", "legacy_id": "geom-sum",
     "title": "Sum of a Geometric Series", "field": "Algebra"},
]
m["dependencies"] += [
    {"id": "MN-DEP-000018", "from_id": "MN-THM-000009", "from_kind": "theorem",
     "to_id": "c-right", "to_kind": "concept", "relationship": "uses_definition"},
    {"id": "MN-DEP-000019", "from_id": "MN-THM-000010", "from_kind": "theorem",
     "to_id": "c-induct", "to_kind": "concept", "relationship": "proves_using"},
]
pos = {t["id"]: dict(m["graph_positions"][t["id"]]) for t in m["theorems"][:8]}
pos["MN-THM-000009"] = {"x": 105, "y": 210}
pos["MN-THM-000010"] = {"x": 740, "y": 185}
for c in m["concepts"]:
    pos[c["id"]] = {"x": c["x"], "y": c["y"]}

LEGACY = {t["id"]: t["legacy_id"] for t in m["theorems"]}
INV = {v: k for k, v in LEGACY.items()}

# (1) label boxes: inside viewBox, no overlap, no label-on-node
boxes = gg.label_boxes(m, pos)
circs = gg.circles(m, pos)
probs = []
for b in boxes:
    if b[2] < 0 or b[4] > 900 or b[3] < 0 or b[5] > 520:
        probs.append(f"OUT-OF-VIEWBOX {b[0]} {b[1]} {b[6]!r}: x [{b[2]:.0f},{b[4]:.0f}] y [{b[3]:.0f},{b[5]:.0f}]")
for i in range(len(boxes)):
    for j in range(i + 1, len(boxes)):
        a, b = boxes[i], boxes[j]
        if a[1] == b[1]:
            continue
        if a[2] < b[4] and b[2] < a[4] and a[3] < b[5] and b[3] < a[5]:
            probs.append(f"LABEL-OVERLAP {a[0]} {a[1]} {a[6]!r} x [{a[2]:.0f},{a[4]:.0f}] y [{a[3]:.0f},{a[5]:.0f}] vs {b[0]} {b[1]} {b[6]!r} x [{b[2]:.0f},{b[4]:.0f}] y [{b[3]:.0f},{b[5]:.0f}]")
for b in boxes:
    for c in circs:
        if c[0] == b[1]:
            continue
        if gg.box_circle_overlap(b, c):
            probs.append(f"LABEL-ON-NODE {b[0]} {b[1]} {b[6]!r} overlaps node {c[0]} circle r={c[3]} at ({c[1]},{c[2]})")
for p in probs:
    print("  " + p)
print(f"LABEL PROBLEMS: {len(probs)} ({len(boxes)} label boxes, {len(circs)} nodes)")

# (2) edge crossings
cross = gg.edge_crossings(m, pos)
known = [c for c in cross if c.startswith("EDGE-CROSS MN-DEP-000011")]
other = [c for c in cross if not c.startswith("EDGE-CROSS MN-DEP-000011")]
for c in other:
    print("  " + c)
if known:
    print("KNOWN RESIDUAL (accepted, pre-existing): " + known[0])
print(f"EDGE CROSSINGS (excl. known residual): {len(other)}")

# (3) edge-label boxes vs node label boxes + node circles
edge_probs = []
for d in m["dependencies"]:
    frm = LEGACY.get(d["from_id"], d["from_id"])
    to = LEGACY.get(d["to_id"], d["to_id"])
    if d["from_kind"] == "theorem" and d["to_kind"] == "concept":
        frm, to = to, frm
    a = pos[INV.get(frm, frm)] if INV.get(frm, frm) in pos else pos.get(frm)
    b = pos[INV.get(to, to)] if INV.get(to, to) in pos else pos.get(to)
    frac, ox, oy = EDGE_POS.get((frm, to), (0.5, 0, -10))
    lx = a["x"] + (b["x"] - a["x"]) * frac + ox
    ly = a["y"] + (b["y"] - a["y"]) * frac + oy
    lab = EDGE_LABEL.get(d["relationship"], d["relationship"])
    if d["id"] == "MN-DEP-000005":
        lab = "modern telling uses"
    lw = gg.w(gg.F_EDGE, lab)
    box = (lx - lw / 2, ly - 6, lx + lw / 2, ly + 6)
    if box[0] < 0 or box[2] > 900 or box[1] < 0 or box[3] > 520:
        edge_probs.append(f"EDGE-LABEL-OUT {d['id']} {lab!r} at ({lx:.0f},{ly:.0f}) x[{box[0]:.0f},{box[2]:.0f}] y[{box[1]:.0f},{box[3]:.0f}]")
    for (kind, bid, x0, y0, x1, y1, text) in boxes:
        if box[0] < x1 and x0 < box[2] and box[1] < y1 and y0 < box[3]:
            edge_probs.append(
                f"EDGE-LABEL-ON-LABEL {d['id']} {lab!r} at ({lx:.0f},{ly:.0f}) "
                f"overlaps {kind} {bid} {text!r} x[{x0:.0f},{x1:.0f}] y[{y0:.0f},{y1:.0f}]")
    for (cid, cx, cy, r) in circs:
        if cid in (frm, to):
            continue
        if gg.box_circle_overlap((None, None, box[0], box[1], box[2], box[3], None),
                                 (cid, cx, cy, r)):
            edge_probs.append(
                f"EDGE-LABEL-ON-NODE {d['id']} {lab!r} at ({lx:.0f},{ly:.0f}) "
                f"overlaps node {cid} circle r={r} at ({cx},{cy})")
for p in edge_probs:
    print("  " + p)
print(f"EDGE-LABEL PROBLEMS: {len(edge_probs)}")

total = len(probs) + len(other) + len(edge_probs)
print(f"GRAND TOTAL (excl. known residual): {total} problems")
sys.exit(1 if total else 0)

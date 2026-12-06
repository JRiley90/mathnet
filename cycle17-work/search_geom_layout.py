#!/usr/bin/env python3
"""MATHNET Cycle 17 — search a clean geom-sum position + EDGE_POS.

The first candidate, geom-sum (775,185), failed the PIL verifier:
the existing c-induct->sum vertical (x=775) passes through the
geom-sum node, and its 'proved by' label (815,192) sits on the
geom-sum circle. This search sweeps geom-sum positions off the
x=775 column and (c-induct, geom-sum) EDGE_POS values, scoring with
the same checks as verify_layout17.py (label boxes, edge crossings,
edge-label boxes), and prints every zero-problem combination
(excluding the known pre-existing sqrt2->fta residual).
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
base_pos = {t["id"]: dict(m["graph_positions"][t["id"]]) for t in m["theorems"][:8]}
base_pos["MN-THM-000009"] = {"x": 105, "y": 210}
for c in m["concepts"]:
    base_pos[c["id"]] = {"x": c["x"], "y": c["y"]}

LEGACY = {t["id"]: t["legacy_id"] for t in m["theorems"]}
INV = {v: k for k, v in LEGACY.items()}


def score(pos, ep):
    """Return (label_problems, crossings, edge_label_problems)."""
    boxes = gg.label_boxes(m, pos)
    circs = gg.circles(m, pos)
    probs = 0
    for b in boxes:
        if b[2] < 0 or b[4] > 900 or b[3] < 0 or b[5] > 520:
            probs += 1
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            if a[1] == b[1]:
                continue
            if a[2] < b[4] and b[2] < a[4] and a[3] < b[5] and b[3] < a[5]:
                probs += 1
    for b in boxes:
        for c in circs:
            if c[0] == b[1]:
                continue
            if gg.box_circle_overlap(b, c):
                probs += 1
    cross = [c for c in gg.edge_crossings(m, pos)
             if not c.startswith("EDGE-CROSS MN-DEP-000011")]
    edge_probs = 0
    for d in m["dependencies"]:
        frm = LEGACY.get(d["from_id"], d["from_id"])
        to = LEGACY.get(d["to_id"], d["to_id"])
        if d["from_kind"] == "theorem" and d["to_kind"] == "concept":
            frm, to = to, frm
        a = pos[INV.get(frm, frm)] if INV.get(frm, frm) in pos else pos.get(frm)
        b = pos[INV.get(to, to)] if INV.get(to, to) in pos else pos.get(to)
        frac, ox, oy = ep.get((frm, to), (0.5, 0, -10))
        lx = a["x"] + (b["x"] - a["x"]) * frac + ox
        ly = a["y"] + (b["y"] - a["y"]) * frac + oy
        lab = EDGE_LABEL.get(d["relationship"], d["relationship"])
        if d["id"] == "MN-DEP-000005":
            lab = "modern telling uses"
        lw = gg.w(gg.F_EDGE, lab)
        box = (lx - lw / 2, ly - 6, lx + lw / 2, ly + 6)
        if box[0] < 0 or box[2] > 900 or box[1] < 0 or box[3] > 520:
            edge_probs += 1
        for (kind, bid, x0, y0, x1, y1, text) in boxes:
            if box[0] < x1 and x0 < box[2] and box[1] < y1 and y0 < box[3]:
                edge_probs += 1
        for (cid, cx, cy, r) in circs:
            if cid in (frm, to):
                continue
            if gg.box_circle_overlap((None, None, box[0], box[1], box[2], box[3], None),
                                     (cid, cx, cy, r)):
                edge_probs += 1
    return probs, len(cross), edge_probs


clean = []
for gx in range(640, 845, 5):
    for gy in range(165, 235, 5):
        pos = dict(base_pos)
        pos["MN-THM-000010"] = {"x": gx, "y": gy}
        # label problems + crossings don't depend on EDGE_POS
        lp, cr, _ = score(pos, EDGE_POS)
        if lp or cr:
            continue
        for ox in (-90, -70, -50, -30, -15, 0, 15, 30, 50, 70, 90):
            for oy in (-20, -15, -10, -5, 0, 5, 10, 15, 20, 25):
                ep = dict(EDGE_POS)
                ep[("c-induct", "geom-sum")] = (0.5, ox, oy)
                _, _, el = score(pos, ep)
                if el == 0:
                    clean.append((gx, gy, ox, oy))
print(f"clean combinations: {len(clean)}")
for c in clean[:60]:
    print(f"  geom-sum ({c[0]},{c[1]}) EDGE_POS (0.5, {c[2]}, {c[3]})")

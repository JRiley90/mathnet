#!/usr/bin/env python3
"""MATHNET Cycle 18 — edge-label crowding analysis (STEP 4).

The v16 live check found edge labels overlapping each other/lines in
the crowded centre ("uses/uses" stacked near sqrt2/divisibility;
"proved by/proved by" overlap near Bezout-Euclid; "Number theory"
sub-labels struck through by edge lines). R13 asserts node-label
geometry and edge labels vs node boxes/circles, but NOT:
  (i)  edge-label vs edge-label overlaps,
  (ii) edge-label boxes crossed by a DIFFERENT edge's line,
  (iii) node label/sub boxes crossed by edge lines.
This script measures all three classes on the current layout with
BOTH metric sets: PIL DejaVu (real font metrics) and R13's
conservative char-width estimates (7.0 / 6.1 / 6.7 px per char).
It reads EDGE_POS / EDGE_LABEL from build_prototype.py so it always
tests the real generator data. An EDGE_POS override can be passed
as JSON on argv[1] ({"from,to": [frac, ox, oy]}) to test candidate
retunes before editing the generator.

Exit 0 only if classes (i) and (ii) are empty under BOTH metric
sets. Class (iii) is reported for the record (the halo fix masks
those visually; lines incident to a node necessarily pass its
label zone).
"""
import ast
import json
import re
import sys
from pathlib import Path

from PIL import ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
F_LABEL = ImageFont.truetype(SANS, 13)
F_SUB = ImageFont.truetype(MONO, 10)
F_EDGE = ImageFont.truetype(MONO, 11)

bp = (ROOT / "model" / "build_prototype.py").read_text()
EDGE_POS = ast.literal_eval(
    re.search(r"EDGE_POS = (\{.*?\n\})", bp, re.S).group(1))
EDGE_LABEL = ast.literal_eval(re.search(r"EDGE_LABEL = (\{.*\})", bp).group(1))
if len(sys.argv) > 1:
    for k, v in json.loads(sys.argv[1]).items():
        f, t = k.split(",")
        EDGE_POS[(f, t)] = tuple(v)

m = json.loads((ROOT / "model" / "mathnet-model-v1.json").read_text())
LEGACY = {t["id"]: t["legacy_id"] for t in m["theorems"]}
pos = {}
for t in m["theorems"]:
    pos[t["legacy_id"]] = dict(m["graph_positions"][t["id"]])
for c in m["concepts"]:
    pos[c["id"]] = {"x": c["x"], "y": c["y"]}

# Emitted edges, exactly as build_prototype.py step 3 emits them.
edges = []
for d in m["dependencies"]:
    frm = LEGACY.get(d["from_id"], d["from_id"])
    to = LEGACY.get(d["to_id"], d["to_id"])
    if d["from_kind"] == "theorem" and d["to_kind"] == "concept":
        frm, to = to, frm
    label = EDGE_LABEL.get(d["relationship"], d["relationship"])
    if d["id"] == "MN-DEP-000005":
        label = "modern telling uses"
    frac, ox, oy = EDGE_POS.get((frm, to), (0.5, 0, -10))
    edges.append({"id": d["id"], "frm": frm, "to": to, "label": label,
                  "frac": frac, "ox": ox, "oy": oy})


def seg_hits_box(x1, y1, x2, y2, bx0, by0, bx1, by1):
    """Slab-method segment vs AABB intersection (inclusive)."""
    dx, dy = x2 - x1, y2 - y1
    t0, t1 = 0.0, 1.0
    for p, q in ((-dx, x1 - bx0), (dx, bx1 - x1),
                 (-dy, y1 - by0), (dy, by1 - y1)):
        if p == 0:
            if q < 0:
                return False
        else:
            t = q / p
            if p < 0:
                t0 = max(t0, t)
            else:
                t1 = min(t1, t)
            if t0 > t1:
                return False
    return True


def boxes_overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def analyze(metric):
    """metric: 'pil' or 'r13'. Returns (class_i, class_ii, class_iii)."""
    def w_lbl(s):
        return F_LABEL.getlength(s) if metric == "pil" else len(s) * 7.0

    def w_sub(s):
        return F_SUB.getlength(s) if metric == "pil" else len(s) * 6.1

    def w_edge(s):
        return F_EDGE.getlength(s) if metric == "pil" else len(s) * 6.7

    node_boxes = []  # (kind, id, x0, y0, x1, y1, text)
    for t in m["theorems"]:
        p = pos[t["legacy_id"]]
        lab = t["title"].split(", by ")[0]
        lw = w_lbl(lab)
        node_boxes.append(("thm-label", t["legacy_id"],
                           p["x"] - lw / 2, p["y"] + 41,
                           p["x"] + lw / 2, p["y"] + 55, lab))
        sw = w_sub(t["field"])
        node_boxes.append(("thm-sub", t["legacy_id"],
                           p["x"] - sw / 2, p["y"] + 57,
                           p["x"] + sw / 2, p["y"] + 69, t["field"]))
    for c in m["concepts"]:
        p = pos[c["id"]]
        lw = w_lbl(c["label"])
        node_boxes.append(("cpt-label", c["id"],
                           p["x"] - lw / 2, p["y"] + 23,
                           p["x"] + lw / 2, p["y"] + 37, c["label"]))
        sw = w_sub(c["sub"])
        node_boxes.append(("cpt-sub", c["id"],
                           p["x"] - sw / 2, p["y"] + 38,
                           p["x"] + sw / 2, p["y"] + 50, c["sub"]))

    edge_boxes = []  # (edge dict, x0, y0, x1, y1)
    for e in edges:
        a, b = pos[e["frm"]], pos[e["to"]]
        lx = a["x"] + (b["x"] - a["x"]) * e["frac"] + e["ox"]
        ly = a["y"] + (b["y"] - a["y"]) * e["frac"] + e["oy"]
        lw = w_edge(e["label"])
        edge_boxes.append((e, lx - lw / 2, ly - 6, lx + lw / 2, ly + 6))

    ci, cii, ciii = [], [], []
    # (i) edge-label vs edge-label
    for i in range(len(edge_boxes)):
        for j in range(i + 1, len(edge_boxes)):
            ei, ej = edge_boxes[i], edge_boxes[j]
            if boxes_overlap(ei[1:], ej[1:]):
                ci.append(f"{ei[0]['id']} {ei[0]['label']!r} "
                          f"({ei[0]['frm']}->{ei[0]['to']}) x "
                          f"[{ei[1]:.0f},{ei[3]:.0f}] y [{ei[2]:.0f},{ei[4]:.0f}]"
                          f" vs {ej[0]['id']} {ej[0]['label']!r} "
                          f"({ej[0]['frm']}->{ej[0]['to']}) x "
                          f"[{ej[1]:.0f},{ej[3]:.0f}] y [{ej[2]:.0f},{ej[4]:.0f}]")
    # (ii) edge-label crossed by a different edge's line
    for eb in edge_boxes:
        e = eb[0]
        for o in edges:
            if o["id"] == e["id"]:
                continue
            a, b = pos[o["frm"]], pos[o["to"]]
            if seg_hits_box(a["x"], a["y"], b["x"], b["y"],
                            eb[1], eb[2], eb[3], eb[4]):
                cii.append(f"{e['id']} {e['label']!r} "
                           f"({e['frm']}->{e['to']}) crossed by line "
                           f"{o['id']} ({o['frm']}->{o['to']})")
    # (iii) node label/sub crossed by any line (record only)
    for nb in node_boxes:
        for o in edges:
            a, b = pos[o["frm"]], pos[o["to"]]
            if seg_hits_box(a["x"], a["y"], b["x"], b["y"],
                            nb[2], nb[3], nb[4], nb[5]):
                incident = nb[1] in (o["frm"], o["to"])
                ciii.append(f"{nb[0]} {nb[1]} {nb[6]!r} crossed by "
                            f"{o['id']} ({o['frm']}->{o['to']})"
                            + (" [incident]" if incident else ""))
    return ci, cii, ciii


ok = True
for metric in ("pil", "r13"):
    ci, cii, ciii = analyze(metric)
    print(f"== metrics: {metric} ==")
    print(f"(i) edge-label vs edge-label overlaps: {len(ci)}")
    for s in ci:
        print("   " + s)
    print(f"(ii) edge-label crossed by other lines: {len(cii)}")
    for s in cii:
        print("   " + s)
    print(f"(iii) node label/sub crossed by lines (record only): {len(ciii)}")
    for s in ciii:
        print("   " + s)
    if ci or cii:
        ok = False
print("RESULT:", "CLEAN (i+ii empty under both metrics)" if ok
      else "PROBLEMS in (i)/(ii)")
sys.exit(0 if ok else 1)
